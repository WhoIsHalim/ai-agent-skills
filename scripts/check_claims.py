#!/usr/bin/env python3
"""Fail when a claim in CLAIMS.md is past its re-check date.

Usage:
  python3 scripts/check_claims.py            # dates only, no network
  python3 scripts/check_claims.py --urls     # also report sources that stopped answering

Sources are free text, so the URL check picks up anything that looks like a bare domain
or an http(s) link inside the Source column. A source that fails is a warning, not an
error: many documentation sites block automated requests.
"""
import datetime
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAIMS = ROOT / "CLAIMS.md"
TODAY = datetime.date.today()
errors, warnings = [], []


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


rows = []
section = ""
for line in CLAIMS.read_text(encoding="utf-8").split("\n"):
    if line.startswith("## "):
        section = line[3:].strip().lower()
    if not line.startswith("|") or set(line.replace("|", "").strip()) <= set("-: "):
        continue
    parts = cells(line)
    if len(parts) < 6 or parts[3] == "Checked":
        continue
    rows.append((section, parts))

for section, parts in rows:
    claim, where, source, checked, recheck, status = parts[:6]
    if section.startswith("retired"):
        continue
    try:
        due = datetime.date.fromisoformat(recheck)
        datetime.date.fromisoformat(checked)
    except ValueError:
        errors.append(f"bad date in claim row: {claim[:60]} ({checked!r}, {recheck!r})")
        continue
    if due < TODAY:
        errors.append(f"overdue re-check ({due}): {claim[:70]} -> {where}")

if "--urls" in sys.argv:
    for section, parts in rows:
        if section.startswith("retired"):
            continue
        source = parts[2]
        for url in re.findall(r"https?://[^\s,)]+", source):
            try:
                req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "claims-check"})
                urllib.request.urlopen(req, timeout=10).close()
            except Exception as exc:  # noqa: BLE001 - any failure is worth reporting
                warnings.append(f"source did not answer ({exc.__class__.__name__}): {url}")

for msg in errors:
    print("ERROR " + msg)
for msg in warnings:
    print("WARN  " + msg)
print(f"\n{len(rows)} claim rows, {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
