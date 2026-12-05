# Test architecture and web application testing

## 1. Strategy: what runs where

| Layer | Share | Runs | Examples |
|---|---|---|---|
| Static analysis (types, lint) | always | every save and commit | TypeScript, mypy, ESLint, Ruff |
| Unit | most tests | every commit, seconds | Vitest, Jest, pytest, JUnit |
| Component | many | every PR | Testing Library, Storybook interaction tests |
| Integration (real DB, real queue) | moderate | every PR, minutes | Testcontainers, docker compose |
| Contract | per service boundary | every PR | Pact, Schemathesis |
| End to end | few, critical journeys | PR (smoke) and nightly (full) | Playwright, Cypress |
| Non-functional | scheduled | nightly or pre-release | k6, Lighthouse CI, axe, ZAP |
| Production checks | continuous | always | synthetic monitoring, canary, SLO alerts |

Test the trophy as well as the pyramid: for UI apps, integration-style component tests that exercise behavior give the best value. Decide the shape from where your bugs occur.

## 2. Design for testability
- Pure functions for logic, thin I/O edges. Inject clocks, random sources, HTTP clients, and ids.
- Use real dependencies in integration tests (a throwaway Postgres in a container) instead of mocking the database. Mock only what you do not own and cannot run (third-party APIs), and keep one contract test against their sandbox.
- Seed data with factories or builders, not shared fixtures. Each test creates what it needs and cleans up (transaction rollback or unique tenant per test).
- Make tests parallel-safe: no shared files, ports, or global state.

## 3. Playwright patterns (web end-to-end)
Recon, then act: load the page, wait for the app to be ready, inspect the rendered DOM or a screenshot, pick stable selectors, then script actions.

Selector priority: role and accessible name (`getByRole('button', {name: 'Save'})`), label, text, test id (`data-testid`), CSS last. Role-based locators also validate accessibility.

```ts
import { test, expect } from '@playwright/test';

test('user can check out', async ({ page }) => {
  await page.goto('/cart');
  await page.getByRole('button', { name: 'Checkout' }).click();
  await page.getByLabel('Email').fill('buyer@example.com');
  await page.getByRole('button', { name: 'Pay' }).click();
  await expect(page.getByRole('heading', { name: 'Order confirmed' })).toBeVisible();
});
```
Habits:
- Rely on auto-waiting and web-first assertions (`expect(locator).toBeVisible()`). Never `waitForTimeout` as synchronization. Wait for a condition: element state, network response (`page.waitForResponse`), or URL.
- Login once and reuse storage state (`storageState`), do not repeat UI login in every test.
- Control the network: `page.route` to stub third parties and to force errors and slow responses.
- Run headless in CI, headed to debug. Record traces on first retry (`trace: 'on-first-retry'`) and open them with the Trace Viewer.
- Visual regression: `expect(page).toHaveScreenshot()` with fixed viewport, disabled animations, and masked dynamic regions. Review diffs deliberately.
- Cross-browser projects: Chromium, Firefox, WebKit, plus mobile emulation.
- Accessibility checks in the same run with `@axe-core/playwright`, then fix findings (automated tools catch only part of issues).
- Start the app for tests with the `webServer` option or a helper script, and wait for its port.
- Shard long suites across CI workers with `--shard=x/y`. With `fullyParallel: true` Playwright balances individual tests across shards; without it, whole files are assigned, so one large spec file can leave a shard nearly empty.

## 4. API and contract testing
- Test endpoints with the real framework test client against a real database. Cover happy path, validation, authorization matrix (each role by each endpoint, plus other-tenant object access), idempotency replays, pagination boundaries, and rate limit responses.
- Property-based tests (Hypothesis, fast-check) for parsers, serializers, and invariants: round trip, idempotence, ordering.
- Schema fuzzing from the OpenAPI spec (Schemathesis) to find 500s.
- Consumer-driven contracts (Pact) when teams deploy independently.

## 5. Database and migration testing
Run migrations up and down in CI against an empty database and against a snapshot with realistic volume. Check query plans for key queries in tests (assert no sequential scan on large tables). Test backfills for resumability and idempotence.

## 6. Performance testing
- Define SLOs first (for example p95 under 300 ms at 200 requests per second).
- Load test with k6, Gatling, or Locust using realistic data and think times. Ramp up, hold, spike, and soak (hours) to find leaks.
- Test the first bottleneck: usually database or an external call. Profile before changing code.
- Frontend: Lighthouse CI with budgets, field data from `web-vitals`.
- Run in an environment that resembles production, report percentiles, not averages.

## 7. Flaky test triage
Classify with data: rerun history, failure clustering. Common causes and fixes:
| Cause | Fix |
|---|---|
| Fixed sleeps | Wait for conditions |
| Shared state or order dependence | Isolate data, randomize order to expose it |
| Real clocks, timezones, DST | Inject the clock |
| Network and third parties | Stub or contain with contract tests |
| Animations and layout shifts | Disable animations in test mode |
| Async races in the app | Fix the app (a flaky test often reveals a real race) |
| Resource limits in CI | Right-size runners, reduce parallelism |
Quarantine with an owner and a deadline, track the flake rate, and delete tests that nobody can make stable and that guard nothing important.

## 8. Test quality
- Mutation testing (Stryker, mutmut, PIT) finds tests that execute code but assert nothing.
- Review test names as specifications. A failing test name should explain the broken behavior.
- Coverage by risk area, not a global percentage. Require tests for changed lines (diff coverage).
- Keep the suite fast: unit under a minute, PR checks under about ten minutes. Slow suites get skipped.

## 9. Exploratory and manual testing
Charters (mission, area, time box 60 to 90 minutes), heuristics (SFDIPOT, CRUD, boundaries, interruptions, permissions, locale and RTL, offline), session notes with bugs, questions, and ideas. Bug report: title, environment and build, steps, expected, actual, evidence (screenshot, video, HAR, logs), severity and impact.

## 10. Release gates
Define "ready": all gate tests green, no open blockers, migration rehearsed, rollback tested, monitoring and alerts in place, canary plan with automatic rollback criteria, feature flags for risky parts.
