from dotenv import load_dotenv
from langchain.globals import set_verbose ,set_debug
from langchain_groq.chat_models import ChatGroq
from langgraph.constants import END
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent
import sys


import pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parent.parent))
load_dotenv()

from prompts.prompt import *
from states.state import *
from tools.tools import *

class Planner:
    def __init__(self, llm):
        self.llm = llm
        
    def plan_action(self, state:dict) -> dict:
        user_prompt=state['user_prompt']
        response= self.llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))

        if response is None:
            raise ValueError("Planner could not generate a plan.")
        
        return {"plan": response}
    

class Architect:
    def __init__(self, llm):

        self.llm = llm
    
    def architect_agent(self, state:dict) -> dict:
        plan: Plan = state['plan']
        response=self.llm.with_structured_output(TaskPlan).invoke(architect_prompt(plan=plan.model_dump_json()))
        
        if response is None:
            raise ValueError("Architect could not generate an agent.")
        response.plan=plan
        print(f"response:{response.model_dump_json()}")

        return {"task_plan": response}
    
class Coder:
    def __init__(self, llm):
        self.llm = llm
        self.tool = [read_file, write_file,list_file,get_current_directory]
    def code_agent(self, state:dict) -> dict:
        coder_state: CoderState = state.get("coder_state")
       
        if coder_state is None:
            coder_state= CoderState(task_plan=state["task_plan"],current_step_idx=0)

        steps= coder_state.task_plan.implementaion_step
        if coder_state.current_step_idx >= len(steps):
            return {"coder_state": coder_state, "Status": "Done"}
        
        current_task= steps[coder_state.current_step_idx]
        existing_content= read_file.run(current_task.filepath)


        system_prompt = coder_system_prompt()
        user_prompt=(
            f"Task :{current_task.task_description}\n"
            f"File : {current_task.filepath}\n"
            f"Existing Content : {existing_content}\n"
            "Use write_file(path, content) to save your changes."

        )

        

        react_agent=create_react_agent(model=self.llm, tools=self.tool)
        react_agent.invoke({
            "messages":[
                {"role":"system","content": system_prompt},
                {"role":"user","content": user_prompt}
            ]
        })

        coder_state.current_step_idx += 1
        return {"coder_state": coder_state}









class Agent_Orchestrator:
    def __init__(self):
        load_dotenv()
        set_verbose(True)
        set_debug(True)

        self.llm= ChatGroq(model="openai/gpt-oss-120b")
        self.planner=Planner(self.llm)
        self.architect=Architect(self.llm)
        self.coder=Coder(self.llm)
        self.state_graph=StateGraph(dict)

        self._confrigure_graph()

    def _confrigure_graph(self):
        self.state_graph.add_node("planner", self.planner.plan_action)
        self.state_graph.add_node("architect", self.architect.architect_agent)
        self.state_graph.add_node("coder", self.coder.code_agent)

        self.state_graph.add_edge("planner", "architect")
        self.state_graph.add_edge("architect", "coder")
        self.state_graph.add_conditional_edges("coder",
                                               lambda s: "END" if s.get("Status") == "Done" else "coder",
                                               {"END":END, "coder":"coder"},
                                               )
        self.state_graph.set_entry_point("planner")
        self.agent= self.state_graph.compile()

    
    def run(self, user_prompt: str, recursion_limit: int = 100):
        initial_state = {"user_prompt": user_prompt}
        result= self.agent.invoke(initial_state, {"recursion_limit": recursion_limit})
        print(f"Final Result: {result}")
        return result
    

if __name__ == "__main__":
    orchestrator = Agent_Orchestrator()
    orchestrator.run("I want to create a Ecommerce website WITH HTML and want it to be in latest trend like zara, h&m .")