# Benchmarks

A comparison with the public skill repos, built from reads rather than recollection. `data.json` records each value with the URL it came from and the date it was read; `compare.py` prints the table and measures this repo live from the tree.

```bash
python3 benchmarks/compare.py
```

## What was measured (2026-12-05)

| repo | skills | scripts inside a skill | evals | stars | last push |
|---|---|---|---|---|---|
| anthropics/skills | 19 | yes | yes | 204,703 | 2026-12-04 |
| openai/skills | 39 curated | not checked | not checked | 29,331 | 2026-10-28 |
| openai/plugins | not checked | not checked | not checked | 8,575 | 2026-11-18 |
| this repo | 11 | yes | repo-level | 0 | 2026-12-05 |

Reads behind the table: the repository metadata endpoints, the `skills/` listing of `anthropics/skills`, the contents of `skills/docx` and `skills/skill-creator`, the root listing of `openai/skills`, its `.curated` listing (39 folders), the contents of `.curated/cli-creator`, and the first lines of `openai/skills/README.md`.

## Where this repo is behind

1. **Per-skill eval tooling.** `anthropics/skills/skills/skill-creator` ships an `eval-viewer/` directory next to its scripts. Ours is repo level: `evals/<skill>.json` plus one runner. That is a real gap, not a wording difference, and the fix is a per-skill runner and viewer rather than more prose.
2. **Depth per skill inside a domain.** 19 skills against 11, and theirs go deep on document formats (docx, pdf, pptx, xlsx) with scripts per format.
3. **Adoption.** 0 stars against 204,703 and 29,331. Stars measure attention, not quality, but a library nobody uses has not been stress-tested by anyone else's tasks.
4. **Distribution.** Both repos are installable through a vendor mechanism; this one is a clone or a path reference until the manifest in item 4 lands.

## Where this repo is ahead

1. **Frontmatter metadata.** Every skill carries `license`, `version`, `last_verified` and `depends_on`; `anthropics/skills/skills/docx/SKILL.md` carries `name`, `description` and `license` on the date measured. `version` and `last_verified` are what make a refresh auditable.
2. **A boundary clause in every description.** Ours say `Do NOT use for ...` on all eleven. The docx skill has one; it is not a repo-wide convention there, and it is enforced here by `scripts/check_skills.py`.
3. **Repo-level gates.** `check_skills.py`, `check_claims.py` and `evals/run.py` run in CI on every push. Neither comparison repo documents an equivalent public gate in the files read here.
4. **A claims register.** `CLAIMS.md` dates every volatile number with its source and a re-check date. This is the mechanism that stops the repo from quietly rotting, and it is unusual enough to be worth naming.
5. **Cross-domain coverage in one place.** Backend, security, testing, devops, mobile, data/AI, design, video, social and content with one license.

## What this comparison refuses to claim

- It does not rank quality. There is no shared task set, so no score is comparable.
- It does not call the cells "not checked" a weakness of the other repo. They are unread here, and that is a limit of this benchmark, not evidence about them.
- It does not claim "best in class". On adoption and per-skill tooling, this repo loses to both repos above, and the next section is the work that would change that.

## Next checks, in order

1. Read `openai/plugins` structure and fill its row, since it is where the deprecated catalog points.
2. Inspect ten `anthropics/skills` skills rather than two, so the `scripts inside a skill` cell is a rate and not an anecdote.
3. Build a per-skill eval runner so this repo's `evals` cell stops reading `repo-level`.
