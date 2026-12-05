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
| `devops/` | devops | multi-stage image that cannot become a shell, probes split by purpose, pipeline that promotes the tested digest | `docker build`, `kubectl apply --dry-run=server` |
| `data-ai/` | data-ai | chunking plus three retrievers compared on recall@k and MRR, with a verdict on whether fusion earns its keep | `python3 rag_eval.py corpus.json --k 3` |
| `mobile/` | mobile | a feed that holds 60 fps and a local-first sync queue with a conflict rule the UI can explain | `npx tsc --noEmit --strict --jsx react-jsx FeedList.tsx syncQueue.ts` |
| `video-editing/` | video-editing | one edit, three aspect ratios, captions placed per frame, loudness measured per deliverable | `./deliver.sh master.mp4 captions.srt out/` |
| `social-media/` | social-media | a posting plan as data and a validator for caption limits, first frames, cadence and unsourced numbers | `python3 validate_plan.py plan.json` |

Everything except the Playwright suite runs on the Python standard library alone, with no installs and no network. That is deliberate: an example you cannot run in ten seconds does not teach anything.

Each folder's README says what to look at first and what the code is not.

One caution: `code-review/sample.diff` and the scanner's own test data contain fake credentials on purpose. They are not real, and one of them carries a `secretscan:allow` marker so a scan of this repo stays clean.
