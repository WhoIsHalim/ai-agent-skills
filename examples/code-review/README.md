# Code review example

Review triage before the review. It answers "where should I look first" so the human attention goes to the part that can hurt.

```bash
git diff origin/main...HEAD | python3 review-lint.py
python3 review-lint.py --file sample.diff --strict
```

`sample.diff` is a small, deliberately messy change. Running the tool on it prints the kind of report you would otherwise assemble in your head:

- the risk classes it touches (auth, payments, a migration, a dependency) with one line on what to check in each
- size, whether tests moved, and whether a test file was deleted
- mechanical hygiene: a `console.log`, commented-out code, a fake credential, generated files to skim rather than read
- three questions worth asking the author, including the deny case when auth changed

`--strict` exits 1 when a high-risk path is touched, so it can gate a pipeline that wants a second reviewer on those changes.

## What it does not do

It does not judge code. It cannot tell a good abstraction from a bad one, and it will not find the bug. What it does is make the expensive part of review, deciding where to spend attention, take a second instead of five minutes.

## Where this fits

Run it on the diff, not on the whole repository, and read its output before opening the first file. On a change under about 50 lines, skip it: reading the diff is faster.

The fake credential in `sample.diff` is not real and carries a `secretscan:allow` marker so the cybersecurity example stays clean.
