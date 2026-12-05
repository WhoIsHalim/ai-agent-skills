# Testing and QA examples

Two layers, two files.

## The unit and contract layer (runs now)

```bash
python3 -m unittest discover -v
```

Nine tests, no installs, no network, finished in about a millisecond. What to look at:

- **`FakeClock`.** Time is injected, so the expiry test does not sleep and does not flake at midnight. If a test needs `sleep`, the design is hiding a dependency.
- **`InventoryRepository`.** The only IO seam. Tests use the in-memory version; production swaps in SQL without touching the service.
- **`DiscountTableTests`.** One test body over a table of boundaries (1, 2, 4, 5, 9, 10, 500). Adding a case is one line of data, not one new test.
- **`QuoteContractTests`.** These pin the *shape* of the success and error payloads. When a consumer depends on a field name, a change to it should break a test, not a client.
- **`SlowExampleTests`.** Skipped unless `RUN_SLOW=1`. Keeping the slow lane marked means the fast lane stays fast enough to run on every save.

## The end-to-end layer (needs install)

```bash
npm i -D @playwright/test
npx playwright install --with-deps chromium
npx playwright test checkout.spec.ts
```

`checkout.spec.ts` and `playwright.config.ts` are written for a real app, so they will not run against this repo. They are there for the patterns:

- role and label locators, never CSS classes
- web-first assertions (`await expect(locator).toHaveText(...)`) instead of `waitForTimeout`
- `page.route` to pin a price, so the assertion tests arithmetic rather than the catalog
- `page.request` to verify a write through the API after the UI claims success
- a thin page object with locators and actions only, no assertions inside
- `trace: 'on-first-retry'`, retries only in CI, `fullyParallel: true`
- `--shard=x/y` for splitting across machines; with `fullyParallel` off, Playwright shards by file and uneven files unbalance the shards
- a visual snapshot limited to one engine, because fonts differ across them

## What is not here

- No coverage number as a target. Coverage tells you what ran, not what is asserted.
- No page object per page in the app. Page objects earn their place when a flow is reused, and become a maintenance tax when they mirror every screen.
- No fixtures for the API layer beyond one helper. Real suites usually need a seeding strategy; that is app-specific.
