import { test, expect } from '@playwright/test';

let orderId: string;

test.describe.serial('checkout', () => {
  test('creates an order', async ({ page }) => {
    await page.goto('http://localhost:3000/checkout');
    await page.locator('.product-card').first().click();
    await page.waitForTimeout(2000);
    await page.locator('#add-to-cart').click();
    await page.locator('.checkout-button').click();
    await page.fill('#email', 'test@example.com');
    await page.fill('#card', '4242424242424242');
    await page.click('.pay-now');
    await page.waitForTimeout(3000);
    const url = page.url();
    expect(url.includes('/confirmation')).toBe(true);
    orderId = url.split('/').pop()!;
  });

  test('shows the order in history', async ({ page }) => {
    await page.goto('http://localhost:3000/orders');
    await page.waitForTimeout(1500);
    const text = await page.textContent('.order-row');
    expect(text).toContain(orderId);
  });
});
