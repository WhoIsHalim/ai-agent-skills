#!/usr/bin/env python3
"""Flag migration statements that break a running system. No database needed.

    python3 migration_safety_check.py migrations/*.sql
    python3 migration_safety_check.py --strict migrations/0012_add_status.sql

Exit code 1 when a blocking finding is present (or any finding with --strict).

The rules encode the parts of a safe migration the deploy side cannot fix for
you: a statement that takes an exclusive lock on a large table, or that makes
the previous binary fail, is a production incident waiting for traffic.
"""
import argparse
import pathlib
import re
import sys

RULES = [
    (re.compile(r"\bdrop\s+(column|table)\b", re.I), "blocking",
     "DROP removes data and the previous binary may still write to it",
     "deploy the code that stops using it first, then drop in a later release"),
    (re.compile(r"\balter\s+column\s+\w+\s+type\b", re.I), "blocking",
     "a type change rewrites the table and breaks the old reader",
     "add a new column, dual write, backfill, switch reads, drop the old one"),
    (re.compile(r"\brename\s+(column|table)\b|\balter\s+table\s+\w+\s+rename\b", re.I), "blocking",
     "a rename breaks every client still using the old name",
     "expand and contract: new name alongside the old, then remove the old"),
    (re.compile(r"add\s+column\s+\w+[^;]*\bnot\s+null\b(?!\s+default)", re.I), "blocking",
     "NOT NULL without a default fails on existing rows",
     "add the column nullable with a default, backfill, then set NOT NULL"),
    (re.compile(r"\bset\s+not\s+null\b", re.I), "warn",
     "SET NOT NULL scans the table and takes a lock",
     "backfill first, add a check constraint NOT VALID, validate, then set NOT NULL"),
    (re.compile(r"create\s+(unique\s+)?index\s+(?!concurrently)", re.I), "warn",
     "index creation blocks writes for the duration of the build",
     "CREATE INDEX CONCURRENTLY, run outside a transaction"),
    (re.compile(r"add\s+constraint[^;]*\bforeign\s+key\b", re.I), "warn",
     "a foreign key validates every existing row under a lock",
     "add it NOT VALID, then VALIDATE CONSTRAINT in a separate step"),
    (re.compile(r"\b(update|delete)\b(?![^;]*\bwhere\b)", re.I), "blocking",
     "UPDATE or DELETE without WHERE touches every row",
     "add a WHERE clause, or batch by primary key"),
    (re.compile(r"\bvacuum\s+full\b|\bcluster\b", re.I), "warn",
     "VACUUM FULL and CLUSTER rewrite the table and hold an exclusive lock",
     "use autovacuum tuning or pg_repack"),
    (re.compile(r"\bcreate\s+index\s+concurrently\b", re.I), "note",
     "CONCURRENTLY cannot run inside a transaction block",
     "keep this statement in its own migration file"),
]

FINDINGS = []


def check(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    for number, line in enumerate(text.split("\n"), 1):
        code = line.split("--")[0]
        if not code.strip():
            continue
        for pattern, level, why, fix in RULES:
            if pattern.search(code):
                FINDINGS.append((str(path), number, level, why, fix, code.strip()[:90]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    args = ap.parse_args()
    for f in args.files:
        check(f)
    blocking = [f for f in FINDINGS if f[2] == "blocking"]
    for path, line, level, why, fix, code in FINDINGS:
        print(f"{level.upper():8} {path}:{line}\n  {code}\n  why: {why}\n  do:  {fix}")
    print(f"\n{len(FINDINGS)} findings in {len(args.files)} files ({len(blocking)} blocking)")
    if blocking or (args.strict and FINDINGS):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
