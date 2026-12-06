#!/usr/bin/env python3
"""Capture console output and failed requests while a Playwright script runs.

    python3 examples/testing-qa/console_and_network.py https://example.com

A failing end-to-end test tells you the assertion failed. It rarely tells you that
the API returned 500 and the console threw a hydration error, which is usually the
actual cause. This is the smallest version of that instrumentation: attach the
listeners before navigation, print everything after.
"""
import sys


def main(url: str) -> int:
    from playwright.sync_api import sync_playwright

    console, failed = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.on("console", lambda msg: console.append((msg.type, msg.text[:300])))
        page.on("pageerror", lambda exc: console.append(("pageerror", str(exc)[:300])))
        page.on("requestfailed", lambda req: failed.append((req.method, req.url[:200], req.failure)))
        page.on("response", lambda r: failed.append((r.request.method, r.url[:200], f"HTTP {r.status}")) if r.status >= 400 else None)
        page.goto(url, wait_until="networkidle")
        browser.close()

    print(f"# console ({len(console)} events)")
    for kind, text in console:
        print(f"  [{kind}] {text}")
    print(f"# failures ({len(failed)})")
    for method, url_, why in failed:
        print(f"  {method} {url_} -> {why}")
    return 1 if any(kind in ("error", "pageerror") for kind, _ in console) or failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
