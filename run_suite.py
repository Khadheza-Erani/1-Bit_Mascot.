import { execSync } from 'child_process';
import fs from 'fs';
import path from 'path';

// Clean previous Allure results directory
const reportDir = path.resolve('reports', 'allure-results');

if (fs.existsSync(reportDir)) {
  fs.rmSync(reportDir, { recursive: true, force: true });
}
fs.mkdirSync(reportDir, { recursive: true });

// List of test files in desired order (relative to project root)
const testFiles = [
  'tests/test_product_test_case_one.spec.js' // Use your JS test file here
];

// Build Playwright CLI args
const playwrightArgs = [
  ...testFiles,
  '--reporter=allure-playwright',
  `--output=${reportDir}`,
  '--project=chromium',
  '--headed' // use --headed to simulate headless=False in pytest
];

// Run Playwright tests programmatically via CLI
try {
  const command = `npx playwright test ${playwrightArgs.join(' ')}`;
  console.log(`Running command: ${command}`);
  execSync(command, { stdio: 'inherit' });
  process.exit(0);
} catch (error) {
  console.error('Test run failed:', error);
  process.exit(1);
}
