import fs from "fs";
import path from "path";
import yaml from "js-yaml";
import { BaseConfig } from "./BaseConfig.js";

const ENV = BaseConfig.ENV;
const HEADLESS = BaseConfig.HEADLESS;
const BROWSER = BaseConfig.BROWSER;

let BASE_URL = null;

try {
  const yamlPath = path.join(BaseConfig.ENV_CONFIG_DIR, `${ENV}.yaml`);

  if (!fs.existsSync(yamlPath)) {
    console.error(`[ERROR] ${ENV}.yaml file not found in config/environments.`);
  } else {
    const fileContents = fs.readFileSync(yamlPath, "utf8");
    const configData = yaml.load(fileContents);
    BASE_URL = configData?.home_page_url;

    console.log(`[INFO] Loaded BASE_URL from ${yamlPath}: ${BASE_URL}`);
  }
} catch (err) {
  console.error(`[ERROR] Failed to load YAML config: ${err.message}`);
}

export { ENV, HEADLESS, BROWSER, BASE_URL };