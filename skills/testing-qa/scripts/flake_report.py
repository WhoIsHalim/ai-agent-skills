#!/usr/bin/env python3
"""Find the tests that flip between runs. Works on JUnit XML or Playwright JSON.

    python3 flake_report.py run1.xml run2.xml run3.xml
    python3 flake_report.py --min-runs 3 test-results/*.json

A test that passes in one run and fails in another is a flake until proven
otherwise, and it costs more trust than a missing test: it teaches the team to
ignore red. Ranking by flip rate puts the worst offenders first.
"""
import argparse
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

results = {}  # test id -> list of "pass"/"fail"


def record(test_id, ok):
    results.setdefault(test_id, []).append("pass" if ok else "fail")


def junit(path):
    root = ET.parse(path).getroot()
    for case in root.iter("testcase"):
        name = f"{case.get('classname', '')}::{case.get('name', '')}"
        failed = any(child.tag in ("failure", "error") for child in case)
        skipped = any(child.tag == "skipped" for child in case)
        if not skipped:
            record(name, not failed)


def playwright(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))

    def walk(suite):
        for spec in suite.get("specs", []):
            title = "::".join(filter(None, [suite.get("title", ""), spec.get("title", "")]))
            for test in spec.get("tests", []):
                status = test.get("status") or (test.get("results") or [{}])[-1].get("status")
                if status in ("expected", "passed"):
                    record(title, True)
                elif status in ("unexpected", "failed", "timedOut"):
                    record(title, False)
        for child in suite.get("suites", []):
            walk(child)

    for suite in data.get("suites", []):
        walk(suite)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--min-runs", type=int, default=2)
    args = ap.parse_args()
    for f in args.files:
        text = pathlib.Path(f).read_text(encoding="utf-8", errors="replace").lstrip()
        if text.startswith("{"):
            playwright(f)
        elif text.startswith("<"):
            junit(f)
        else:
            print(f"skip {f}: not JUnit XML or Playwright JSON")
    flaky = []
    for test, runs in results.items():
        if len(runs) < args.min_runs:
            continue
        fails = runs.count("fail")
        if 0 < fails < len(runs):
            flaky.append((fails / len(runs), fails, len(runs), test))
    flaky.sort(reverse=True)
    for rate, fails, total, test in flaky:
        print(f"{rate:5.0%}  {fails}/{total} failed  {test}")
    print(f"\n{len(flaky)} flaky of {len(results)} tests across {len(args.files)} files")
    return 1 if flaky else 0


if __name__ == "__main__":
    sys.exit(main())
