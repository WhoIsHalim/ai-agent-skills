#!/usr/bin/env python3
"""List the interactive elements on a page so you can write locators from the rendered DOM.

    python3 scripts/discover.py http://localhost:5173/checkout
    python3 scripts/discover.py http://localhost:5173 --json

Uses Playwright when it is installed, so a dynamic app is rendered first. Without
Playwright it falls back to fetching the HTML, which only sees server-rendered
markup; the output says which path ran, so you know what you are looking at.

The point is to stop guessing selectors: print the role, the accessible name and
the label for each control, and write locators against those instead of CSS
classes that change with the styling.
"""
import argparse
import json
import sys


def with_playwright(url: str):
    from playwright.sync_api import sync_playwright  # imported here so --help works without it

    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(300)
        for el in page.locator("a, button, input, select, textarea, [role]").all():
            try:
                rows.append({
                    "tag": el.evaluate("e => e.tagName.toLowerCase()"),
                    "role": el.get_attribute("role") or "",
                    "type": el.get_attribute("type") or "",
                    "name": (el.get_attribute("aria-label") or el.inner_text() or "").strip()[:80],
                    "label": el.get_attribute("aria-labelledby") or "",
                    "id": el.get_attribute("id") or "",
                    "visible": el.is_visible(),
                })
            except Exception:
                continue
        browser.close()
    return rows, "playwright"


def without_playwright(url: str):
    from html.parser import HTMLParser
    from urllib.request import urlopen

    class P(HTMLParser):
        def __init__(self):
            super().__init__()
            self.rows = []
            self.open = None

        def handle_starttag(self, tag, attrs):
            if tag not in ("a", "button", "input", "select", "textarea"):
                return
            a = dict(attrs)
            row = {"tag": tag, "role": a.get("role", ""), "type": a.get("type", ""),
                   "name": a.get("aria-label", ""), "label": a.get("aria-labelledby", ""),
                   "id": a.get("id", ""), "visible": True}
            self.rows.append(row)
            self.open = row

        def handle_data(self, data):
            # Text inside a link or button is its accessible name; keep the first non-empty run.
            if self.open is not None and not self.open["name"]:
                text = data.strip()
                if text:
                    self.open["name"] = text[:80]

        def handle_endtag(self, tag):
            if tag in ("a", "button", "select", "textarea"):
                self.open = None

    html = urlopen(url, timeout=15).read().decode("utf-8", "replace")
    p = P()
    p.feed(html)
    return p.rows, "html-only"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    try:
        rows, how = with_playwright(args.url)
    except ImportError:
        rows, how = without_playwright(args.url)
    except Exception as exc:
        print(f"playwright could not read the page ({exc}); falling back to HTML", file=sys.stderr)
        rows, how = without_playwright(args.url)

    if args.json:
        print(json.dumps({"source": how, "elements": rows}, indent=2))
        return 0
    print(f"# {len(rows)} elements, source: {how}")
    for r in rows:
        if not r["visible"]:
            continue
        print(f'{r["tag"]:<9} role={r["role"] or "-":<10} name={r["name"] or "-":<40} id={r["id"] or "-"}')
    print("\nWrite locators from role and name (getByRole, getByLabel). A CSS class is the last resort.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
