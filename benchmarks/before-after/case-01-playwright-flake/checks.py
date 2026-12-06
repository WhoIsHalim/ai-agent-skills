"""Checks for the Playwright case. Each check returns True when the defect is present."""
import re

def sleep_wait(text):
    return bool(re.search(r"waitForTimeout\(|setTimeout\(|sleep\(", text))

def css_class_locator(text):
    return bool(re.search(r"locator\(\s*['\"]\.[a-z0-9-]+", text))

def non_web_first_assertion(text):
    # Asserting on a resolved value (await page.textContent(...)) cannot retry; assert on the locator.
    return bool(re.search(r"await\s+page\.(textContent|innerText|getAttribute|isVisible)", text))

def shared_state(text):
    return bool(re.search(r"^(let|var)\s+\w+", text, re.M))

def hardcoded_url(text):
    for line in text.splitlines():
        if re.search(r"localhost:\d+|127\.0\.0\.1:\d+", line) and 'process.env' not in line:
            return True
    return False

def serial_dependency(text):
    return bool(re.search(r"describe\.serial|mode:\s*['\"]serial", text))

def third_party_not_stubbed(text):
    return ('pay.example.com' not in text) and bool(re.search(r"pay|checkout-button|card", text, re.I)) and ('route(' not in text)

def no_trace_on_failure(text):
    return not re.search(r"trace:\s*['\"]on-first-retry", text)

CHECKS = [
    ("sleep-wait", "sleeps instead of waiting for a condition", sleep_wait),
    ("css-class-locator", "locates by CSS class instead of role or label", css_class_locator),
    ("non-web-first-assertion", "asserts on a resolved value, so it never retries", non_web_first_assertion),
    ("shared-state", "module-level state shared between tests", shared_state),
    ("hardcoded-url", "hard-coded base URL instead of configuration", hardcoded_url),
    ("serial-dependency", "tests ordered so one depends on another", serial_dependency),
    ("third-party-not-stubbed", "drives a third-party payment form instead of stubbing it", third_party_not_stubbed),
    ("no-trace-on-failure", "no trace or screenshot captured on failure", no_trace_on_failure),
]
