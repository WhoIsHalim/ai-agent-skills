# Changelog

All notable changes to this repo are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the repo uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); `VERSIONING.md` explains what major, minor and patch mean for a skill.

## [Unreleased]

### Changed

- The repository is renamed `WhoIsHalim/workbench`. The plugin name, homepage and repository fields, the install instructions and the benchmark records now use the new name, and `.claude-plugin/marketplace.json` is added so the repo can be installed with `claude plugin marketplace add WhoIsHalim/workbench`.

### Added

- `benchmarks/before-after/`: two cases (a flaky Playwright checkout test, an MCP server over an orders API) each answered from the common defaults and from the skill, with checks that encode the rules. `run.py` scores both, writes `results/latest.md`, and gates CI.
- `skills/testing-qa/scripts/with_server.py`: starts one or more local servers, waits for their ports, runs a test command, and kills the process groups on exit.
- `skills/testing-qa/scripts/discover.py`: prints role, accessible name and label for every interactive element, from the rendered page when Playwright is available and from raw HTML when it is not.
- `examples/testing-qa/console_and_network.py`: console, page error, failed request and 4xx/5xx capture, attached before navigation.
- Traps and checkpoints on all 66 eval cases (200 checkpoints), and a checkpoint grader in `evals/run.py`.

### Changed

- `skills/backend/references/building-mcp-and-integrations.md` rewritten against the v2 SDK: package split, `registerTool`, `serveStdio` and `createMcpHandler`, transport choice, tool design, error shapes, auth, evaluation, migration.
- `skills/backend/references/auth-and-sessions.md` expanded from 36 to 149 lines against the OWASP password storage and session management cheat sheets, read 2026-12-06.
- `skills/backend/references/reliability-observability-deploy.md` expanded from 37 to 135 lines: timeout hierarchy, retry budgets, error budget policy, worked alerts, shutdown.
- `skills/testing-qa/SKILL.md` opens with a "Run this first" block.
- Eval files carry `version: 0.2.0` and the trap/checkpoint shape; `evals/rubric.md` documents the trap rules and the baseline protocol.

### Fixed

- The before/after MCP answer imported the v1 SDK package; it is now a v2 server, and the harness checks for a v1 import.
- README stated example prerequisites that were false once there were eleven examples, and a README-contents claim that only four example folders met. Both now say what is true.


## [0.1.0] - 2026-12-05

### Added

- Eleven skills, each with a `SKILL.md` and a `references/` directory: backend, code-review, content-creation, cybersecurity, data-ai, devops, mobile, social-media, testing-qa, video-editing, web-design.
- Runnable examples in `examples/` for backend, code-review, content-creation, cybersecurity, testing-qa and web-design, plus a CI workflow that runs them.
- `catalog/libraries.md`: a working catalog of libraries and tools with the criteria used to pick them.
- `CLAIMS.md`: register of every volatile claim with its source and a re-check date.
- `CONTRIBUTING.md`, `COMPATIBILITY.md`, `VERSIONING.md`, `PLAYBOOK-launch-feature.md`.
- `scripts/check_skills.py` and `scripts/check_claims.py`, run in CI on every push.

### Changed

- Every `SKILL.md` frontmatter now carries `license`, `version`, `last_verified` and `depends_on`.
- Every skill description now states what the skill is **not** for, so an agent does not load three overlapping skills for one task.
- README corrected: six of eleven skills ship runnable code, and the cross-checking caveat from `CREDITS.md` is stated in the README instead of implied away.
