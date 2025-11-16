import { expect } from '@playwright/test';
import path from 'path';
import fs from 'fs';
import { BasePage } from './BasePage.js'; // your base page with common utils
import { takeScreenshot } from '../utils/helpers.js'; // your screenshot helper

export class ProductPage extends BasePage {
  constructor(page) {
    super(page);
    // Locators
    this.selectors = {
      usernameInput: '#user-name',
      passwordInput: '#password',
      loginButton: '#login-button',
      inventoryItemName: '.inventory_item_name',
      addToCartButton: '.btn_inventory',
      shoppingCartLink: '#shopping_cart_container',
      cartItemName: '.inventory_item_name',
      menuButton: '#react-burger-menu-btn',
      logoutLink: '#logout_sidebar_link',
    };
  }

  async open(url) {
    this.logger.info('Opening login page...');
    await this.page.goto(url, { waitUntil: 'domcontentloaded' });
    const screenshotPath = await takeScreenshot(this.page, 'login_page_opened');
    await this.attachScreenshot(screenshotPath, 'login_page_opened');
  }

  async login(username, password) {
    this.logger.info('Logging in...');
    await this.page.fill(this.selectors.USERNAME, standard_user);
    await this.page.fill(this.selectors.PASSWORD, password);
    await this.page.click(this.selectors.LOGIN_BUTTON);
    await this.page.waitForURL(/inventory/);
    const screenshotPath = await takeScreenshot(this.page, 'logged_in');
    await this.attachScreenshot(screenshotPath, 'logged_in');
  }

  async addFirstProductToCart() {
    this.logger.info('Adding first product to cart...');
    this.productName = await this.page.locator(this.selectors.inventoryItemName).first().textContent();
    await this.page.locator(this.selectors.ADD_TO_CART_BUTTON).first().click();
    const screenshotPath = await takeScreenshot(this.page, 'product_added_to_cart');
    await this.attachScreenshot(screenshotPath, 'product_added_to_cart');
  }



  async verifyProductInCart() {
    this.logger.info('Verifying product is in the cart...');
    const cartProductName = await this.page.locator(this.selectors.CART_PRODUCT_NAME).textContent();
    expect(cartProductName.trim()).toBe(this.CART_PRODUCT_NAME.trim());
    const screenshotPath = await takeScreenshot(this.page, 'product_verified_in_cart');
    await this.attachScreenshot(screenshotPath, 'product_verified_in_cart');
  }

  async logout() {
    this.logger.info('Logging out...');
    await this.page.click(this.selectors.menuButton);
    await this.page.click(this.selectors.LOGOUT);
    await this.page.waitForURL(/saucedemo\.com$/);
    const screenshotPath = await takeScreenshot(this.page, 'logged_out');
    await this.attachScreenshot(screenshotPath, 'logged_out');
  }

  // Helper method to attach screenshots to reports (if you use allure or other)
  async attachScreenshot(filePath, name) {
    if (this.page.context()._browser._isTracing) {

    }
  }
}





