#!/usr/bin/env python3
"""Print how this repo compares with the public skill repos, from measured data.

    python3 benchmarks/compare.py
    python3 benchmarks/compare.py --json

`benchmarks/data.json` holds what was actually read from each repo, with the URL
it was read from and the date. This script measures this repo live from the tree,
so the row for this repo cannot drift from the files, and it prints "not checked"
wherever the data file says null instead of filling the gap with a guess.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "benchmarks" / "data.json"


def measure_self():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    refs = sum(len(list((s / "references").glob("*.md"))) for s in skills)
    scripts = sum(len([f for f in (s / "scripts").glob("*") if f.is_file()]) for s in skills if (s / "scripts").is_dir())
    cards = sum(1 for s in skills if (s / "README.md").exists())
    cases = 0
    for f in (ROOT / "evals").glob("*.json"):
        cases += len(json.loads(f.read_text(encoding="utf-8")).get("cases", []))
    examples = len([p for p in (ROOT / "examples").iterdir() if p.is_dir()])
    fields = set()
    for s in skills:
        text = (s / "SKILL.md").read_text(encoding="utf-8")
        block = re.match(r"^---\n(.*?)\n---\n", text, re.S).group(1)
        for line in block.split("\n"):
            if line and line[0] not in " \t" and ":" in line:
                fields.add(line.split(":")[0])
    return {
        "skills": len(skills),
        "references": refs,
        "scripts_in_skills": scripts,
        "skill_cards": cards,
        "eval_cases": cases,
        "examples": examples,
        "frontmatter_fields": sorted(fields),
    }


def cell(value):
    if value is None:
        return "not checked"
    if value is True:
        return "yes"
    if value is False:
        return "no"
    return str(value)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    own = measure_self()
    rows = []
    for repo in data["repos"]:
        if repo["repo"] == "WhoIsHalim/ai-agent-skills":
            repo = dict(repo)
            repo["skill_folders"] = own["skills"]
            repo["frontmatter_fields"] = own["frontmatter_fields"]
        rows.append(repo)

    if args.json:
        print(json.dumps({"fetched_at": data["fetched_at"], "repos": rows, "measured": own}, indent=2))
        return 0

    print(f"Measured {data['fetched_at']}; this repo measured from the tree on every run.\n")
    table = []
    for repo in rows:
        evals = "repo-level" if repo.get("repo_level_eval_suite") else cell(repo.get("eval_tooling_inside_skill"))
        table.append([repo["repo"], cell(repo.get("skill_folders")), cell(repo.get("scripts_inside_skill")),
                      evals, cell(repo.get("stars")), cell(repo.get("pushed_at"))])
    headers = ["repo", "skills", "scripts in skill", "evals", "stars", "last push"]
    widths = [max(len(str(r[i])) for r in [headers] + table) for i in range(len(headers))]
    print("  ".join(h.ljust(w) for h, w in zip(headers, widths)))
    print("  ".join("-" * w for w in widths))
    for row in table:
        print("  ".join(str(v).ljust(w) for v, w in zip(row, widths)))

    print("\nthis repo, counted from the files:")
    for key, value in own.items():
        print(f"  {key:20} {value}")

    missing = [r["repo"] for r in rows if r.get("eval_tooling_inside_skill") is None and r["repo"] != "WhoIsHalim/ai-agent-skills"]
    if missing:
        print(f"\nnot checked: {', '.join(missing)}. Run the same API reads against them before drawing a conclusion.")
    print("\nStars measure attention, not quality. The columns that matter are the ones with a yes or a no.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
