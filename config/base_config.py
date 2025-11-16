import path from "path";
import { fileURLToPath } from "url";
import dotenv from "dotenv";

// Resolve base directory
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Load environment variables
dotenv.config({ path: path.join(__dirname, "../.env") });

export class BaseConfig {
  static BASE_DIR = path.resolve(__dirname, "..");

  static SCREENSHOT_DIR = path.join(this.BASE_DIR, "reports", "screenshots");
  static LOGS_DIR = path.join(this.BASE_DIR, "logs");
  static ENV_CONFIG_DIR = path.join(this.BASE_DIR, "config", "environments");
  static REPORT_DIR = path.join(this.BASE_DIR, "reports", "allure-results");
  static RECORD_VIDEO_DIR = path.join(this.BASE_DIR, "reports", "videos");

  static ENV = process.env.ENV || "staging";
  static HEADLESS =
    (process.env.HEADLESS || "true").toLowerCase() === "true" ||
    process.env.HEADLESS === "1" ||
    process.env.HEADLESS === "yes";

  static BROWSER = (process.env.BROWSER || "chromium").toLowerCase();
}