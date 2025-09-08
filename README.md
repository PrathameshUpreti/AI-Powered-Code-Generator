Agentic AI Code Generation System
An agentic AI project that automates the software development lifecycle using Large Language Models (LLMs). This system interprets user requirements, plans solutions, architects code structure, and generates code files autonomously from natural language prompts.

Features
Agentic Workflow: Modular agents (Planner, Architect, Coder) handle planning, architecture, and code generation.
LLM-Powered: Utilizes Groq LLMs via LangChain for intelligent reasoning and code synthesis.
State Management: Employs LangGraph for orchestrating agent interactions and managing state transitions.
File Operations: Integrates custom tools for reading, writing, and listing files.
Verbose Debugging: Built-in debugging and verbose logging for transparency and troubleshooting.
Architecture
Planner Agent:
Analyzes user prompts and generates a high-level plan.
Architect Agent:
Converts the plan into detailed implementation steps and file structures.
Coder Agent:
Executes each implementation step, generating and updating code files as needed.
Agents communicate and pass state using a directed graph managed by LangGraph.

Tech Stack
Python 3.8+
LangChain
LangGraph
Groq LLMs
python-dotenv
Getting Started
Prerequisites
Python 3.8 or higher
API access to Groq LLMs (or compatible LLM)
pip
Installation
Clone the repository:

Install dependencies:

Set up environment variables:

Create a .env file in the project root.
Add your API keys and configuration as needed.
Usage
Run the orchestrator with a user prompt:

You can modify the prompt in the if __name__ == "__main__": block of garph.py:

Project Structure
How It Works
User Prompt:
The user provides a natural language description of the desired project.
Planning:
The Planner agent creates a structured plan.
Architecture:
The Architect agent breaks the plan into actionable coding steps.
Coding:
The Coder agent generates or updates code files step-by-step, using file tools.
Completion:
The process repeats until all steps are complete.
Example
The system will generate a plan, architect the solution, and create the necessary HTML files automatically.

Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

License
MIT

Note:

Replace <your-repo-url> with your actual repository URL.
Add more details to the .env section as per your API requirements.
Update the License section if you use a different license.
Let me know if you want to include usage examples, screenshots, or more details!

