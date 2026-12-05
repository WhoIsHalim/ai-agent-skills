# Contributing

This repo holds skills for AI coding agents. A skill is a short instruction file an agent loads when a task matches it, plus reference files it opens only when it needs them. Contributions are welcome; the bar is high on purpose.

## What a skill looks like

```
skills/<name>/
  SKILL.md               instructions the agent reads first, under 500 lines
  references/<topic>.md  depth loaded on demand, one topic per file
```

`SKILL.md` starts with YAML frontmatter:

```yaml
---
name: <folder name>
description: >-
  What the skill covers. Use when <the situations that should trigger it>.
  Do NOT use for <the neighbouring cases that belong to another skill>.
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [<other skills whose references you assume>]
---
```

The `description` is the only part an agent sees before deciding to load the skill, so it has to name both the trigger and the boundary.

## Writing rules

1. Write it yourself. Do not paste text from a source, a vendor page or another skill repo. Read several sources, take what they agree on, and add what they miss. Record the sources in `CREDITS.md`.
2. Depth over coverage. A reader should be able to make a decision after reading, not just recognise the topic. Decision tables, defaults with reasons, and the failure each rule prevents.
3. No generic advice. "Use meaningful names" is not content. "Cap the pool below the database's connection limit divided by replica count, or p99 waits spike under load" is.
4. Runnable over described. If a rule can be checked by a script, ship the script and show the command.
5. No undated volatile facts. Any number, version, price or "current state" statement gets a row in `CLAIMS.md` with its source and a re-check date.
6. Keep `SKILL.md` under 500 lines. Put depth in `references/`, one topic per file, and give any reference over 200 lines a `## Contents` list.
7. Link every reference from `SKILL.md`, or it is dead weight the agent never opens.

## Local checks

```bash
python3 scripts/check_skills.py --strict-duplicates
python3 scripts/check_claims.py
```

Both run in CI. `check_skills.py` validates frontmatter, descriptions, size limits, reference links, contents lists, broken local links, duplicate paragraphs across skills, and claim registration. `check_claims.py` fails on an expired re-check date.

## Pull requests

- One skill per pull request, or one cross-cutting change.
- Bump the skill's `version`: patch for wording and fixes, minor for new sections or references, major for restructures and removals. Update `CHANGELOG.md` and the repo `VERSION` when the change is user-visible.
- Say what you verified and what you did not. A PR that adds a volatile claim without a source will be sent back.
- New skills need at least five eval cases in `evals/<skill>/` before merge.

## Review criteria

A reviewer asks four questions: does the description tell an agent when to load this and when not to; would a competent engineer learn something they did not already know; is every claim traceable to a source; and can the guidance be checked by running something.
