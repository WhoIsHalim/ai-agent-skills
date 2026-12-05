#!/usr/bin/env python3
"""Validate and grade the skill eval cases. Standard library only.

Validate (default, no network, runs in CI):

    python3 evals/run.py

Checks that every skill has an eval file, that each file covers all six case
types, that ids are unique and prefixed with the skill name, that every
`references/` path a case names exists, and that each case has at least one
positive and one negative expectation.

Grade a saved response set:

    python3 evals/run.py --grade results/backend-with.json --skill backend

The results file is a JSON object mapping case id to the response text an agent
produced for that case's prompt. Grading is deterministic string matching
against `expects.must_include` and `expects.must_not_include`; it is a floor,
not a quality judgement. The rubric in `evals/rubric.md` is what a human scores.

Compare a skill run against a no-skill run by grading both files and reading the
two totals. Publish a number only when both files exist and the prompts were
identical; otherwise report the comparison as not run.
"""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
SKILLS = ROOT / "skills"
TYPES = {"happy", "edge", "failure", "ambiguous", "security", "output"}
REQUIRED_KEYS = {"id", "type", "prompt", "expects", "rubric_focus", "references", "check"}
errors, warnings = [], []


def load():
    files = sorted(EVALS.glob("*.json"))
    out = {}
    for path in files:
        try:
            out[path.stem] = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
    return out


def validate(suites):
    for skill_dir in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        name = skill_dir.name
        if name not in suites:
            errors.append(f"{name}: no eval file at evals/{name}.json")
    for name, suite in suites.items():
        if not (SKILLS / name).is_dir():
            errors.append(f"evals/{name}.json: no skill folder")
        if suite.get("skill") != name:
            errors.append(f"evals/{name}.json: skill field does not match filename")
        cases = suite.get("cases", [])
        if len(cases) < 6:
            errors.append(f"{name}: {len(cases)} cases, at least 6 required")
        seen_types, seen_ids = set(), set()
        for case in cases:
            cid = case.get("id", "?")
            missing = REQUIRED_KEYS - set(case)
            if missing:
                errors.append(f"{name}/{cid}: missing {sorted(missing)}")
                continue
            if case["type"] not in TYPES:
                errors.append(f"{name}/{cid}: unknown type {case['type']!r}")
            if not cid.startswith(name + "-"):
                errors.append(f"{name}/{cid}: id must start with '{name}-'")
            if cid in seen_ids:
                errors.append(f"{name}/{cid}: duplicate id")
            seen_ids.add(cid)
            seen_types.add(case["type"])
            expects = case["expects"]
            if not expects.get("must_include"):
                errors.append(f"{name}/{cid}: no must_include expectation")
            if not expects.get("must_not_include"):
                errors.append(f"{name}/{cid}: no must_not_include expectation")
            if len(case["prompt"].split()) < 4:
                warnings.append(f"{name}/{cid}: prompt is very short")
            for ref in case["references"]:
                if not (SKILLS / name / ref).exists():
                    errors.append(f"{name}/{cid}: references/{ref} does not exist")
        missing_types = TYPES - seen_types
        if missing_types:
            errors.append(f"{name}: no case of type {sorted(missing_types)}")


def grade(skill, results_path):
    suite = json.loads((EVALS / f"{skill}.json").read_text(encoding="utf-8"))
    results = json.loads(pathlib.Path(results_path).read_text(encoding="utf-8"))
    passed = failed = 0
    for case in suite["cases"]:
        text = results.get(case["id"], "")
        if not text:
            print(f"MISSING {case['id']}: no response in {results_path}")
            failed += 1
            continue
        low = text.lower()
        hit = [w for w in case["expects"]["must_include"] if w.lower() in low]
        bad = [w for w in case["expects"]["must_not_include"] if w.lower() in low]
        ok = len(hit) == len(case["expects"]["must_include"]) and not bad
        if ok:
            passed += 1
        else:
            failed += 1
            missing = [w for w in case["expects"]["must_include"] if w.lower() not in low]
            print(f"FAIL {case['id']}: missing {missing} present-forbidden {bad}")
    total = passed + failed
    print(f"\n{skill}: {passed}/{total} cases pass ({round(100 * passed / total) if total else 0}%)")
    print("Deterministic floor only. Score the same responses against evals/rubric.md before claiming quality.")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grade", metavar="RESULTS_JSON")
    ap.add_argument("--skill")
    args = ap.parse_args()
    if args.grade:
        if not args.skill:
            ap.error("--grade needs --skill")
        return grade(args.skill, args.grade)
    suites = load()
    validate(suites)
    for msg in errors:
        print("ERROR " + msg)
    for msg in warnings:
        print("WARN  " + msg)
    total = sum(len(s.get("cases", [])) for s in suites.values())
    print(f"\n{len(suites)} skills, {total} cases, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
