# Task: a checkout end-to-end test

A team needs an end-to-end test for a checkout flow: add an item, pay with a test card, and see the
order in the order history. The app is a local Next.js app on port 3000, the payment provider is a
third-party hosted form, and the test will run in CI on every pull request.

Both files below answer the same task. `baseline/` is the draft a competent engineer writes from the
common defaults. `with-skill/` is the same task done under `skills/testing-qa`. The checks in
`checks.py` encode the rules the skill states, so the difference you see is the difference the skill
makes, not an opinion about style.
