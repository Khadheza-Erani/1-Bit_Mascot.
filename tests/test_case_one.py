import { test, expect } from '@playwright/test';
import { ProductPage } from '../pages/ProductPage.js';

test.describe('Test Playwright - POM', () => {
  let productPage;

  test.beforeEach(async ({ page }) => {
    productPage = new ProductPage(page);
  });

  test('Open URL', async ({}, testInfo) => {
    await test.step('Open the URL', async () => {
      await productPage.open('https://www.saucedemo.com/');
    });
  });

  test('Verify Home Page Visible', async ({}, testInfo) => {
    await test.step('Verify home page visible', async () => {
      await productPage.verifyHomePageVisible(); // Implement this in ProductPage
    });
  });

  test('Verify Product Page Visible', async ({}, testInfo) => {
    await test.step('Click Products button and verify product page visible', async () => {
      await productPage.clickProductsButton();  // Implement in ProductPage
    });
  });

  test('Navigate to All Products Page', async ({}, testInfo) => {
    await test.step('Verify navigation to ALL PRODUCTS page', async () => {
      await productPage.verifyAllProductsPage();  // Implement in ProductPage
    });
  });

  test('Search Product', async ({}, testInfo) => {
    await test.step('Enter product name and click search', async () => {
      await productPage.searchProduct('WOMEN');
    });
  });

  test('Verify Searched Products Visible', async ({}, testInfo) => {
    await test.step("Verify 'SEARCHED PRODUCTS' section is visible", async () => {
      await productPage.verifySearchedProductsVisible();
    });
  });

  test('Verify All Searched Products Visible', async ({}, testInfo) => {
    await test.step('Verify all searched products are visible', async () => {
      await productPage.verifyAllSearchedProductsVisible();
    });
  });

});
