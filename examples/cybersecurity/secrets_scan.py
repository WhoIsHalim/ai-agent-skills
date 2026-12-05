#!/usr/bin/env python3
"""A small secret scanner you can read in one sitting.

Usage:
    python3 secrets_scan.py .                 # scan the current tree
    python3 secrets_scan.py src --json        # machine-readable output
    python3 secrets_scan.py . --entropy 4.0   # stricter randomness threshold

Design notes:
  * Patterns catch known shapes; the entropy check catches the rest.
  * Values are redacted in output. A scanner that prints the secret to a log
    has moved the leak, not found it.
  * A line containing `secretscan:allow` is skipped, so a false positive costs
    one comment, not a rewrite.
  * Exit code 1 on high-severity findings, so CI can gate on it.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".venv", "venv",
             "__pycache__", ".mypy_cache", ".next", "target", "coverage"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip",
                 ".gz", ".tar", ".mp4", ".mp3", ".wav", ".woff", ".woff2", ".ttf",
                 ".lock", ".min.js", ".map", ".snap"}
MAX_BYTES = 1_500_000

RULES = [
    ("private-key", "high", re.compile(r"-----BEGIN (RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("aws-access-key", "high", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", "high", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("slack-token", "high", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("stripe-key", "high", re.compile(r"\b(sk|rk)_(live|test)_[A-Za-z0-9]{16,}\b")),
    ("google-api-key", "high", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt", "medium", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("assigned-secret", "medium", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|password|passwd|client[_-]?secret)\b\s*[:=]\s*"
        r"['\"]([^'\"\s]{8,})['\"]")),
    ("connection-string", "medium", re.compile(
        r"(?i)\b(postgres|postgresql|mysql|mongodb|redis|amqp)://[^\s:/]+:[^\s@]+@")),
]

QUOTED = re.compile(r"['\"]([A-Za-z0-9+/=_-]{20,})['\"]")


def shannon_entropy(value: str) -> float:
    if not value:
        return 0.0
    counts = {char: value.count(char) for char in set(value)}
    length = len(value)
    return -sum((n / length) * math.log2(n / length) for n in counts.values())


def redact(value: str) -> str:
    if len(value) <= 8:
        return "*" * len(value)
    return f"{value[:3]}{'*' * min(len(value) - 3, 12)} (len {len(value)})"


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        try:
            if path.stat().st_size > MAX_BYTES:
                continue
        except OSError:
            continue
        yield path


def scan_file(path: Path, entropy_threshold: float) -> list[dict]:
    findings: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings
    for number, line in enumerate(text.splitlines(), start=1):
        if "secretscan:allow" in line:
            continue
        for name, severity, pattern in RULES:
            match = pattern.search(line)
            if not match:
                continue
            value = match.group(0)
            if name == "assigned-secret" and match.lastindex and match.lastindex >= 2:
                value = match.group(2)
            findings.append({
                "file": str(path), "line": number, "rule": name,
                "severity": severity, "match": redact(value),
            })
            break  # one finding per line keeps the report readable
        else:
            for candidate in QUOTED.findall(line):
                # Random secrets mix case or look like hex/base64. Skip plain
                # lowercase identifiers such as media types and file paths.
                looks_random = any(c.isupper() for c in candidate) and any(c.islower() for c in candidate)
                if looks_random and shannon_entropy(candidate) >= entropy_threshold:
                    findings.append({
                        "file": str(path), "line": number, "rule": "high-entropy-string",
                        "severity": "low", "match": redact(candidate),
                    })
                    break
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan a tree for secrets.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    parser.add_argument("--entropy", type=float, default=3.8,
                        help="Shannon entropy threshold for random-looking strings.")
    args = parser.parse_args()

    root = Path(args.path)
    if not root.exists():
        print(f"No such path: {root}", file=sys.stderr)
        return 2

    findings: list[dict] = []
    scanned = 0
    for path in iter_files(root):
        scanned += 1
        findings.extend(scan_file(path, args.entropy))

    if args.json:
        print(json.dumps({"scanned_files": scanned, "findings": findings}, indent=2))
    else:
        print(f"Scanned {scanned} files, {len(findings)} finding(s).")
        by_file: dict[str, list[dict]] = {}
        for item in findings:
            by_file.setdefault(item["file"], []).append(item)
        for file, items in by_file.items():
            print(f"\n{file}")
            for item in sorted(items, key=lambda i: i["line"]):
                print(f"  {item['line']:>5}  {item['severity']:<6} {item['rule']:<20} {item['match']}")
        if findings:
            print("\nRotate anything real, then replace it with an environment variable or a secret store.")

    return 1 if any(item["severity"] == "high" for item in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
