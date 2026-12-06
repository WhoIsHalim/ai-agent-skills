import { test, expect } from '@playwright/test';

// One reason to fail per test, its own data, its own browser context. No shared module state.
test.use({ trace: 'on-first-retry', screenshot: 'only-on-failure' });

const BASE = process.env.BASE_URL ?? 'http://localhost:3000';

async function seedCart(page: import('@playwright/test').Page) {
  await page.route('**/api/cart', (route) =>
    route.fulfill({ json: { items: [{ sku: 'SKU-1', qty: 1, price_cents: 2500 }] } }),
  );
}

test('a paid order appears in the order history', async ({ page }) => {
  await seedCart(page);
  // The payment provider is a third party: stub the hosted form, never drive it in CI.
  await page.route('https://pay.example.com/**', (route) =>
    route.fulfill({ status: 200, body: 'stubbed-provider' }),
  );

  await page.goto(`${BASE}/checkout`);
  await page.getByRole('button', { name: 'Add to cart' }).click();
  await expect(page.getByRole('heading', { name: 'Checkout' })).toBeVisible();
  await page.getByLabel('Email').fill('buyer@example.test');
  await page.getByRole('button', { name: 'Pay now' }).click();

  // Web-first assertion: retries until the URL matches, no sleep.
  await expect(page).toHaveURL(/\/confirmation\/[a-z0-9_]+$/);
  const orderId = new URL(page.url()).pathname.split('/').pop()!;

  await page.goto(`${BASE}/orders`);
  await expect(page.getByRole('row', { name: new RegExp(orderId) })).toBeVisible();
});
