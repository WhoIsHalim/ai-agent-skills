#!/usr/bin/env python3
"""Check that every reference a SKILL.md points at actually covers the topics it promises.

    python3 scripts/check_coverage.py
    python3 scripts/check_coverage.py --min 0.6

Each decision-map row in a SKILL.md is a promise: "these topics live in this file".
This walks those rows, takes the topic words on the left, and measures how many of
them appear in the referenced file. A row below the threshold is a claim the file
does not support, which is the kind of bug that makes a skill look authoritative and
then fail the reader.

It is a word-overlap check, not comprehension. Passing means the file talks about the
things the row names; it does not mean it says anything useful about them. That part
is still a human read.
"""
import argparse
import pathlib
import re
import sys

STOP = set("""and or the a an of to for with in on by from into is are be as at that this it its
use when how what which vs for each from about""".split())
ROW = re.compile(r"\|\s*([^|]{10,})\|\s*`?(skills/[a-z-]+/references/[a-z0-9\-]+\.md|references/[a-z0-9\-]+\.md)`?")


def rows(skill_md: pathlib.Path):
    for line in skill_md.read_text(encoding="utf-8").splitlines():
        m = ROW.search(line)
        if not m:
            continue
        topics, path = m.group(1), m.group(2)
        ref = pathlib.Path(path) if path.startswith("skills/") else skill_md.parent / path
        if not ref.exists():
            yield 0.0, skill_md.parent.name, ref, topics.strip(), "missing file"
            continue
        body = ref.read_text(encoding="utf-8").lower()
        words = [w for w in re.findall(r"[a-z]{4,}", topics.lower()) if w not in STOP]
        if not words:
            continue
        hit = sum(1 for w in words if w[:6] in body)
        yield hit / len(words), skill_md.parent.name, ref, topics.strip(), ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min", type=float, default=0.5, help="minimum share of topic words a reference must mention (default 0.5)")
    args = ap.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    failures, checked = [], 0
    for skill_md in sorted(root.glob("skills/*/SKILL.md")):
        for cov, skill, ref, topics, err in rows(skill_md):
            checked += 1
            if err or cov < args.min:
                failures.append((cov, skill, ref.name, topics, err))
    for cov, skill, name, topics, err in sorted(failures):
        print(f"FAIL {skill}: {name} covers {cov:.0%} of the topics its row promises ({err or topics[:60]})")
    print(f"\n{checked} decision-map rows checked, {len(failures)} below {args.min:.0%}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
