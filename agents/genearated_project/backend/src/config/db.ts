import mongoose from 'mongoose';

/**
 * Connect to MongoDB using Mongoose.
 * Reads the connection string from the environment variable `MONGODB_URI`.
 * Logs success or failure and attempts reconnection on error.
 */
export async function connectDB(): Promise<void> {
  const mongoURI = process.env.MONGODB_URI;
  if (!mongoURI) {
    throw new Error('MONGODB_URI environment variable not set');
  }

  const connectWithRetry = async () => {
    try {
      await mongoose.connect(mongoURI, {
        // Mongoose 6+ no longer requires these flags, but they are harmless.
        // Keeping them for explicitness and compatibility.
        // @ts-ignore
        useNewUrlParser: true,
        // @ts-ignore
        useUnifiedTopology: true,
      });
      console.log('✅ Connected to MongoDB');
    } catch (err) {
      console.error('❌ MongoDB connection error:', err);
      console.log('⏳ Retrying MongoDB connection in 5 seconds...');
      // Wait 5 seconds before retrying
      await new Promise((resolve) => setTimeout(resolve, 5000));
      await connectWithRetry();
    }
  };

  // Initial connection attempt
  await connectWithRetry();

  // Listen for future disconnections and attempt reconnection
  mongoose.connection.on('disconnected', () => {
    console.warn('⚠️ MongoDB disconnected. Attempting reconnection...');
    connectWithRetry().catch((e) => console.error('Reconnection attempt failed:', e));
  });

  mongoose.connection.on('error', (err) => {
    console.error('MongoDB connection error event:', err);
  });
}
