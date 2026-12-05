#!/usr/bin/env python3
"""Review triage for a unified diff.

Usage:
    git diff origin/main...HEAD | python3 review-lint.py
    python3 review-lint.py --file change.diff --strict

It does not review your code. It answers the questions a reviewer asks before
reading a line: how big is this, what risk classes does it touch, and where
should attention go first. Standard library only.

Exit codes: 0 = advisory pass, 1 = findings at --strict severity, 2 = bad input.
"""
from __future__ import annotations

import argparse
import re
import sys

# (name, severity, path pattern, note)
RISK_RULES = [
    ("auth", "high", r"(auth|session|login|token|permission|acl|rbac)",
     "Authorization changes need an explicit test for the deny case."),
    ("payments", "high", r"(payment|billing|invoice|checkout|pricing|refund)",
     "Money paths: check rounding, idempotency, and the failure path."),
    ("migration", "high", r"(migrations?/|\.sql$|alembic|prisma/migrations)",
     "Schema change: is it reversible, and safe on a table that is already large?"),
    ("infra", "medium", r"(Dockerfile|\.tf$|k8s|helm|\.github/workflows|terraform)",
     "Deploy or infrastructure: what happens on rollback?"),
    ("deps", "medium", r"(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|poetry\.lock|requirements\.txt|go\.sum)",
     "Dependency change: new transitive code, licence, and supply-chain surface."),
    ("tests", "info", r"(^|/)(tests?|spec|__tests__)/|(_test\.|\.test\.|\.spec\.)",
     "Test change."),
]

DEBUG_PATTERNS = [
    (r"^\+\s*console\.(log|debug)\(", "console.log"),
    (r"^\+\s*debugger;?", "debugger statement"),
    (r"^\+\s*(print|pp|pdb\.set_trace|breakpoint)\(\)", "debug print"),
    (r"^\+\s*binding\.pry", "binding.pry"),
    (r"^\+\s*dbg!\(", "dbg! macro"),
]

SECRET_PATTERNS = [
    r"^\+\s*[A-Za-z_]*(api[_-]?key|secret|token|password|passwd)[A-Za-z_]*\s*[:=]\s*['\"][^'\"]{8,}",
    r"^\+\s*['\"]?(sk|pk)_(live|test)_[A-Za-z0-9]{10,}",
    r"^\+.*BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY",
]

COMMENTED_CODE = r"^\+\s*(//|#)\s*(if|for|while|return|const|let|var|def|class|function)\b"
TEST_PATH = r"(^|/)(tests?|spec|__tests__)/|(_test\.|\.test\.|\.spec\.)"
GENERATED_PATH = r"(lock\.|\.min\.|dist/|generated|\.snap$)"

SEVERITY_ORDER = {"high": 0, "medium": 1, "info": 2}


def parse(diff: str) -> list[dict]:
    files: list[dict] = []
    current: dict | None = None
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            match = re.match(r"diff --git a/(.+?) b/(.+)$", line)
            path = match.group(2) if match else line.split()[-1]
            current = {"path": path, "added": 0, "removed": 0, "hunks": 0,
                       "hunk_lines": 0, "largest_hunk": 0, "added_lines": [],
                       "deleted": False, "new": False}
            files.append(current)
        elif current is None:
            continue
        elif line.startswith("new file mode"):
            current["new"] = True
        elif line.startswith("deleted file mode"):
            current["deleted"] = True
        elif line.startswith("@@"):
            current["hunks"] += 1
            current["largest_hunk"] = max(current["largest_hunk"], current["hunk_lines"])
            current["hunk_lines"] = 0
        elif line.startswith("+") and not line.startswith("+++"):
            current["added"] += 1
            current["hunk_lines"] += 1
            current["added_lines"].append(line)
        elif line.startswith("-") and not line.startswith("---"):
            current["removed"] += 1
            current["hunk_lines"] += 1
    for f in files:  # fold each file's final hunk into its maximum
        f["largest_hunk"] = max(f["largest_hunk"], f["hunk_lines"])
    return files


def classify(files: list[dict]) -> list[dict]:
    """Group touched files by risk class, highest severity first."""
    found: dict[str, dict] = {}
    for f in files:
        for name, severity, pattern, note in RISK_RULES:
            if re.search(pattern, f["path"], re.I):
                entry = found.setdefault(name, {"name": name, "severity": severity,
                                                "note": note, "paths": []})
                entry["paths"].append(f["path"])
    return sorted(found.values(), key=lambda e: (SEVERITY_ORDER[e["severity"]], e["name"]))


def main() -> int:
    parser = argparse.ArgumentParser(description="Triage a unified diff before review.")
    parser.add_argument("--file", help="Read the diff from this file instead of stdin.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when high-risk findings exist.")
    parser.add_argument("--max-lines", type=int, default=400,
                        help="Recommend splitting above this many changed lines.")
    args = parser.parse_args()

    diff = open(args.file).read() if args.file else sys.stdin.read()
    if "diff --git" not in diff:
        print("No unified diff found on input.", file=sys.stderr)
        return 2

    files = parse(diff)
    added = sum(f["added"] for f in files)
    removed = sum(f["removed"] for f in files)
    risks = classify(files)
    touches_tests = any(re.search(TEST_PATH, f["path"], re.I) for f in files)
    deletes_tests = any(f["deleted"] and re.search(r"(test|spec)", f["path"], re.I) for f in files)

    debug_hits: list[tuple[str, str]] = []
    secret_hits: list[tuple[str, str]] = []
    commented = 0
    for f in files:
        for line in f["added_lines"]:
            for pattern, label in DEBUG_PATTERNS:
                if re.search(pattern, line):
                    debug_hits.append((f["path"], label))
            for pattern in SECRET_PATTERNS:
                if re.search(pattern, line):
                    secret_hits.append((f["path"], line.strip()[:70]))
            if re.search(COMMENTED_CODE, line):
                commented += 1

    print(f"# Review triage: {len(files)} files, +{added}/-{removed}\n")

    print("## Read these first")
    if risks:
        for entry in risks:
            paths = ", ".join(sorted(set(entry["paths"])))
            print(f"- [{entry['severity']}] {entry['name']}: {paths}")
            print(f"  {entry['note']}")
    else:
        print("- No risk path matched. Still read the diff's own logic.")

    print("\n## Shape")
    changed = added + removed
    split_note = f" (over {args.max_lines}: split it)" if changed > args.max_lines else ""
    print(f"- Changed lines: {changed}{split_note}")
    print(f"- Tests touched: {'yes' if touches_tests else 'no'}")
    if deletes_tests:
        print("- Test files deleted: ask why before approving.")
    biggest = max(files, key=lambda f: f["largest_hunk"]) if files else None
    if biggest:
        print(f"- Largest single hunk: {biggest['largest_hunk']} lines in {biggest['path']}")
    generated = [f["path"] for f in files if re.search(GENERATED_PATH, f["path"], re.I)]
    if generated:
        print(f"- Generated files (skim, do not review line by line): {', '.join(generated)}")

    print("\n## Hygiene")
    for path, snippet in secret_hits:
        print(f"- possible secret in {path}: {snippet}")
    for path, label in debug_hits:
        print(f"- {label} in {path}")
    if commented:
        print(f"- {commented} added line(s) look like commented-out code")
    if not (secret_hits or debug_hits or commented):
        print("- Nothing mechanical flagged. Read for intent, not style.")

    print("\n## Questions to ask the author")
    print("- What breaks if this is wrong, and which test would catch it?")
    print("- What did you decide not to do here, and why?")
    if any(entry["severity"] == "high" for entry in risks):
        print("- Which deny or failure case is covered by a test in this change?")

    if args.strict and any(entry["severity"] == "high" for entry in risks):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
