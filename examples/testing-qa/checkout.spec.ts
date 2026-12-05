import { test, expect, type Page } from '@playwright/test';

/**
 * Example end-to-end suite. Read the comments: each block is a decision, not
 * just syntax. Nothing here waits with a fixed sleep or asserts on a CSS class.
 *
 * Run: npx playwright test checkout.spec.ts
 */

const CART = '/cart';
const CHECKOUT = '/checkout';

/** Small page object. Keep it thin: locators and actions, no assertions inside. */
class CartPage {
  constructor(private readonly page: Page) {}

  async open() {
    await this.page.goto(CART);
  }

  row(productName: string) {
    // A row is found by its accessible name, so a redesign cannot silently
    // make the test pass against the wrong element.
    return this.page.getByRole('row', { name: new RegExp(productName, 'i') });
  }

  async setQuantity(productName: string, quantity: number) {
    const row = this.row(productName);
    await row.getByRole('spinbutton', { name: /quantity/i }).fill(String(quantity));
    await row.getByRole('button', { name: /update/i }).click();
  }

  async checkout() {
    await this.page.getByRole('link', { name: /checkout/i }).click();
    await expect(this.page).toHaveURL(new RegExp(CHECKOUT));
  }
}

test.describe('cart and checkout', () => {
  test.beforeEach(async ({ page }) => {
    // Sign in once through the API and reuse the cookie: faster and less
    // brittle than driving the login form in every test.
    await page.request.post('/api/test/session', { data: { user: 'buyer@example.com' } });
    await page.context().addCookies([
      { name: 'session', value: process.env.TEST_SESSION ?? 'test-session', url: 'http://127.0.0.1:3000' },
    ]);
  });

  test('quantity change updates the line total and the order total', async ({ page }) => {
    const cart = new CartPage(page);
    await cart.open();

    // Pin the price so the assertion is about arithmetic, not about the catalog.
    await page.route('**/api/cart', async (route) => {
      const response = await route.fetch();
      const body = await response.json();
      body.items = body.items.map((item: { sku: string; unit_price: number }) => ({
        ...item,
        unit_price: 25000, // minor units: 250.00 EGP
      }));
      await route.fulfill({ response, json: body });
    });

    await page.reload();
    await cart.setQuantity('Olive oil', 3);

    const row = cart.row('Olive oil');
    await expect(row.getByTestId('line-total')).toHaveText('750.00'); // web-first: retries until it matches
    await expect(page.getByTestId('order-total')).toHaveText('750.00');
  });

  test('out-of-stock item blocks checkout with a specific message', async ({ page }) => {
    const cart = new CartPage(page);
    await cart.open();
    await cart.setQuantity('Sea salt', 99);

    // The failure path is the test that earns its keep.
    await expect(page.getByRole('alert')).toContainText(/only \d+ left/i);
    await expect(page.getByRole('link', { name: /checkout/i })).toHaveAttribute('aria-disabled', 'true');
  });

  test('checkout completes and the confirmation is reachable from the order id', async ({ page }) => {
    const cart = new CartPage(page);
    await cart.open();
    await cart.checkout();

    await page.getByLabel(/card number/i).fill('4242 4242 4242 4242');
    await page.getByLabel(/expiry/i).fill('12/34');
    await page.getByLabel(/cvc/i).fill('123');
    await page.getByRole('button', { name: /pay/i }).click();

    await expect(page.getByRole('heading', { name: /order confirmed/i })).toBeVisible();
    const orderId = await page.getByTestId('order-id').innerText();

    // Verify through the API as well: the UI can show success while the write failed.
    const response = await page.request.get(`/api/orders/${orderId}`);
    expect(response.status()).toBe(200);
    expect((await response.json()).status).toBe('paid');
  });

  test('mobile layout keeps the pay button reachable without horizontal scroll @mobile', async ({ page }) => {
    await page.setViewportSize({ width: 360, height: 780 });
    await new CartPage(page).open();
    const box = await page.getByRole('link', { name: /checkout/i }).boundingBox();
    expect(box).not.toBeNull();
    expect(box!.x + box!.width).toBeLessThanOrEqual(360);
  });
});

test.describe('visual check', () => {
  test('cart page matches the approved snapshot', async ({ page }, testInfo) => {
    // Snapshots are for layout regressions on stable pages, not for everything.
    // Generate the baseline on the CI engine only, or it will differ by font.
    test.skip(testInfo.project.name !== 'chromium', 'baseline generated on chromium');
    await new CartPage(page).open();
    await expect(page).toHaveScreenshot('cart.png', { maxDiffPixelRatio: 0.01 });
  });
});
