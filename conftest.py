import { test as baseTest } from '@playwright/test';
import path from 'path';
import { cleanDirectory } from './utils/cleanDirectory.js';
import { BaseConfig } from './config/BaseConfig.js'; // your BaseConfig.js
import { takeScreenshot } from './utils/helpers.js'; // your screenshot helper
import allure from 'allure-playwright';

// Custom test with fixtures and hooks
export const test = baseTest.extend({
  // Override browser options for headless and browser name from env
  browserName: process.env.TEST_BROWSER || 'chromium',
  headless: (process.env.HEADLESS || 'true').toLowerCase() === 'true',

  // Clean directories before test session
  _cleanup: [async ({}, use) => {
    await cleanDirectory(BaseConfig.REPORT_DIR);
    await cleanDirectory(BaseConfig.SCREENSHOT_DIR);
    await cleanDirectory(BaseConfig.RECORD_VIDEO_DIR);
    await cleanDirectory(BaseConfig.LOGS_DIR);
    console.log('✅ Cleaned report, screenshot, video, and log folders.');
    await use();
  }, { scope: 'worker' }],

  // Setup browser context with video recording
  context: async ({ browserName, headless, browser }, use) => {
    const context = await browser.newContext({
      recordVideo: {
        dir: BaseConfig.RECORD_VIDEO_DIR,
        size: { width: 1920, height: 1080 }
      },
      viewport: { width: 1920, height: 1080 },
      recordVideoSize: { width: 1920, height: 1080 }
    });

    await use(context);

    await context.close();
  },

  page: async ({ context }, use, testInfo) => {
    const page = await context.newPage();
    await use(page);

    // Attach video to Allure report
    const videoPath = await page.video().path();
    if (videoPath) {
      await testInfo.attach(`${testInfo.title}_video`, {
        path: videoPath,
        contentType: 'video/mp4'
      });
    }

    // Take screenshot after test
    const screenshotPath = await takeScreenshot(page, testInfo.title.replace(/\s+/g, '_'));
    if (screenshotPath) {
      await testInfo.attach(`${testInfo.title}_screenshot`, {
        path: screenshotPath,
        contentType: 'image/png'
      });
    }
  }
});
