# Examples

Runnable code for the skills in this repo. Each folder is small on purpose: one idea, executed properly, that you can copy into a real project.

| Folder | Skill | What it shows | Runs with |
|---|---|---|---|
| `web-design/` | web-design | tokens, button states, container query, scroll reveal, dialog animation, view transition | open `index.html` in a browser |
| `backend/` | backend | problem+json errors, keyset pagination, idempotency, ETag concurrency, rate limits, deprecation headers | `python3 server.py` |
| `testing-qa/` | testing-qa | injected clock and repository, table-driven cases, contract tests, Playwright suite | `python3 -m unittest` and `npx playwright test` |
| `code-review/` | code-review | diff triage before review: risk classes, size, hygiene |  `git diff \| python3 review-lint.py` |
| `cybersecurity/` | cybersecurity | secret scanning with redacted output and CI exit codes | `python3 secrets_scan.py .` |
| `content-creation/` | content-creation | voiceover timing pass: beat lengths, clock positions, target length | `python3 script_timing.py script.txt` |

Everything except the Playwright suite runs on the Python standard library alone, with no installs and no network. That is deliberate: an example you cannot run in ten seconds does not teach anything.

Each folder's README says what to look at first and what the code is not.

One caution: `code-review/sample.diff` and the scanner's own test data contain fake credentials on purpose. They are not real, and one of them carries a `secretscan:allow` marker so a scan of this repo stays clean.
