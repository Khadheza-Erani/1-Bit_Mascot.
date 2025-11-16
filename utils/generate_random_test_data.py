import fetch from 'node-fetch';
import fs from 'fs/promises';
import path from 'path';

const FAKE_API_URL = 'https://fakerapi.it/api/v2/products';
const DEFAULT_QUANTITY = 1;
const DEFAULT_OUTPUT_FILE = 'test_data/product_data.json';

function getProjectRoot() {
  return path.resolve(new URL(import.meta.url).pathname, '../../');
}

async function fetchFakeProducts(quantity = DEFAULT_QUANTITY) {
  const response = await fetch(`${FAKE_API_URL}?quantity=${quantity}`);

  if (!response.ok) {
    throw new Error('Failed to fetch fake products');
  }

  const json = await response.json();
  const products = json.data || [];

  const formattedProducts = products.map(product => ({
    product_id: product.id,
    product_name: product.name,
    product_price: product.price,
    product_image: product.image,
  }));

  return formattedProducts;
}

async function saveToJson(data, filename = DEFAULT_OUTPUT_FILE) {
  const fullPath = path.resolve(process.cwd(), filename);
  await fs.mkdir(path.dirname(fullPath), { recursive: true });
  await fs.writeFile(fullPath, JSON.stringify(data, null, 2), 'utf-8');
  console.log(`Data saved to ${fullPath}`);
}

// Main execution
async function main() {
  const numberOfProducts = DEFAULT_QUANTITY;
  try {
    const testData = await fetchFakeProducts(numberOfProducts);
    console.log(testData);
    await saveToJson(testData);
  } catch (err) {
    console.error(err);
  }
}

if (import.meta.url === `file://${process.argv[1]}`) {
  main();
}

// Placeholder for fetchFakeUsers (like in your Python code)
async function fetchFakeUsers() {
  return null;
}

export { fetchFakeProducts, saveToJson, fetchFakeUsers };
