import path from 'path';
import fs from 'fs';
import { fileURLToPath } from 'url';
import winston from 'winston';

// Resolve base directory (assuming BaseConfig.LOGS_DIR is relative to project root)
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Example BaseConfig.LOGS_DIR, replace with your actual config import or value
const LOGS_DIR = path.resolve(__dirname, '../logs');

export function setupLogger(name = 'app', level = 'info') {
  // Create logs directory if it doesn't exist
  if (!fs.existsSync(LOGS_DIR)) {
    fs.mkdirSync(LOGS_DIR, { recursive: true });
  }

  const timestamp = new Date().toISOString().replace(/:/g, '-');

  // Define log file path
  const logFilePath = path.join(LOGS_DIR, `${name}_${timestamp}.log`);

  // Create Winston logger instance
  const logger = winston.createLogger({
    level: level,
    format: winston.format.combine(
      winston.format.timestamp({ format: 'YYYY-MM-DD HH:mm:ss' }),
      winston.format.printf(({ timestamp, level, message }) => {
        return `${timestamp} - ${name} - ${level.toUpperCase()} - ${message}`;
      })
    ),
    transports: [
      new winston.transports.Console(),
      new winston.transports.File({ filename: logFilePath }),
    ],
  });

  return logger;
}

