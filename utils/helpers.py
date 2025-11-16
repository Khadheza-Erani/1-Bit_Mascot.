import path from 'path';
import fs from 'fs/promises';

/**
 * Take a screenshot with error handling and stability checks.
 * @param {import('@playwright/test').Page} page
 * @param {string} name
 * @returns {Promise<string|null>} Path to saved screenshot or null on failure
 */
export async function takeScreenshot(page, name) {
  try {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const screenshotDir = path.resolve(process.cwd(), 'reports', 'screenshots');

    await fs.mkdir(screenshotDir, { recursive: true });
    const filePath = path.join(screenshotDir, `${name}_${timestamp}.png`);

    // Wait for network to be idle before screenshot (max 10s)
    await page.waitForLoadState('networkidle', { timeout: 10000 });

    // Take screenshot with 60s timeout
    await page.screenshot({ path: filePath, timeout: 60000 });

    return filePath;
  } catch (e) {
    console.error(`❌ Failed to take screenshot: ${e}`);
    return null;
  }
}

/**
 * Temporarily highlight an element by adding a colored border.
 * @param {import('@playwright/test').Page} page
 * @param {string} selector - CSS selector of the element
 * @param {string} color - Border color (default: yellow)
 * @param {number} duration - Duration in seconds (default: 0.5)
 */
export async function highlightElement(page, selector, color = 'yellow', duration = 0.5) {
  await page.$eval(selector, (el, { color, duration }) => {
    const originalBorder = el.style.border;
    el.style.border = `2px solid ${color}`;
    setTimeout(() => {
      el.style.border = originalBorder;
    }, duration * 1000);
  }, { color, duration });
}
