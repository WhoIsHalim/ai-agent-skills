import { defineConfig, devices } from '@playwright/test';

/**
 * Playwright config for the example suite.
 *
 * Run:  npm i -D @playwright/test && npx playwright install --with-deps chromium
 *       npx playwright test
 *
 * Choices worth copying:
 *  - one project per engine that actually differs in behaviour, not five for symmetry
 *  - retries only in CI, so a flaky test shows up locally instead of hiding
 *  - trace and video on first retry, which is where the debugging value is
 *  - a webServer block so the suite starts what it needs and fails loudly if it cannot
 *  - fullyParallel true, which is also what makes --shard distribute evenly
 */
export default defineConfig({
  testDir: '.',
  testMatch: '**/*.spec.ts',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 4 : undefined,
  reporter: process.env.CI
    ? [['github'], ['html', { open: 'never' }], ['list']]
    : [['list']],

  use: {
    baseURL: process.env.BASE_URL ?? 'http://127.0.0.1:3000',
    trace: 'on-first-retry',
    video: 'on-first-retry',
    screenshot: 'only-on-failure',
    actionTimeout: 10_000,
    navigationTimeout: 15_000,
  },

  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'mobile-chrome', use: { ...devices['Pixel 7'] } },
  ],

  webServer: {
    command: 'npm run start:test',
    url: 'http://127.0.0.1:3000/health',
    reuseExistingServer: !process.env.CI,
    timeout: 120_000,
  },
});
