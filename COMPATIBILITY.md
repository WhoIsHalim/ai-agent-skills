# Platform compatibility

A skill here is plain markdown plus YAML frontmatter. Nothing in it is specific to one vendor, but agents differ in how they discover a skill, what they load into context, and whether they can run the scripts. This page records what each platform does, what this repo has actually verified, and what it has not.

## What every skill assumes

- The agent reads `SKILL.md` first, and opens files under `references/` only when it needs that topic.
- Scripts under `scripts/` and `examples/` run with Python 3.11+ or Node 20+. Nothing else is required.
- Frontmatter fields beyond `name` and `description` are metadata for humans and CI. An agent that ignores them still works.

## Platform matrix

| Platform | How it finds the skill | What it loads | Scripts | Verified here |
|---|---|---|---|---|
| Claude Code | Skills directory or a plugin that points at `skills/` | `SKILL.md`, then references on demand | Yes, runs in the session shell | Format and frontmatter validated; plugin packaging is on the roadmap, not shipped |
| Claude apps and API (Agent Skills) | Skill folder uploaded or mounted | `SKILL.md`, then references | Only where the surface allows execution | Format validated, upload path not exercised from this repo |
| OpenAI Codex CLI | Repository instructions (`AGENTS.md`) that point at the skill folder | Whatever the instruction file tells it to open | Yes, in the sandbox | Not tested |
| Cursor | Project rules that point at the skill folder | Rules text, then files it opens | Yes, in the terminal | Not tested |
| Gemini CLI | Context file (`GEMINI.md`) that points at the skill folder | Context file, then files it opens | Yes | Not tested |
| Any other agent | Copy `SKILL.md` text, or reference the file path | Depends on the agent | Depends | Format is plain markdown, so it degrades to a readable document |

"Not tested" means exactly that. The format is portable and the content is readable anywhere, but no measurement has been made of how well each platform triggers on these descriptions. When that changes, this table changes.

## Entry points

- **One skill:** point the agent at `skills/<name>/SKILL.md`. Do not paste the references; the whole point of the split is that they load on demand.
- **A workflow:** use `PLAYBOOK-launch-feature.md` instead, which names the skills to load in order.
- **The whole repo:** do not. Eleven skills in context is mostly noise; the descriptions exist so the agent picks one or two.

## Known gaps

- No plugin manifest yet, so installation is a copy or a path reference.
- Descriptions are written for a human reviewer as much as a router; trigger wording has not been benchmarked per platform.
- Windows paths in examples are untested; the scripts use `pathlib`, so they should work, but nobody has run them there.
