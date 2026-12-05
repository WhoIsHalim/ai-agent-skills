# Changelog

All notable changes to this repo are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the repo uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); `VERSIONING.md` explains what major, minor and patch mean for a skill.

## [Unreleased]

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
