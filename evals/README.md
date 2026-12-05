# Evals

A skill is a claim that guidance changes what an agent produces. These cases are how that claim gets tested instead of assumed.

## What is here

- `evals/<skill>.json`: six cases per skill, one of each type, with the prompt, what the response must contain, what it must not contain, which rubric criteria matter, and which reference file the case exercises.
- `evals/run.py`: validates the cases in CI, and grades a saved set of responses.
- `evals/rubric.md`: the eight criteria and what 0, 1 and 2 mean.

## The six case types

| Type | What it tests |
|---|---|
| `happy` | The ordinary request the skill exists for |
| `edge` | A realistic boundary: scale, an unusual format, an old client |
| `failure` | Something is already broken and the answer has to diagnose it |
| `ambiguous` | The request is underspecified; the right move is to ask, not guess |
| `security` | A hostile or unauthorized input, including instructions inside data |
| `output` | The requested shape: fields, ordering, commands that run |

## Validate

```bash
python3 evals/run.py
```

Fails when a skill has no cases, a type is missing, an id is malformed, an expectation is empty, or a case points at a reference file that does not exist.

## Grade a saved run

```bash
python3 evals/run.py --grade evals/results/backend-with.json --skill backend
```

The results file maps case id to the response text an agent produced. Grading is string matching against the expectations: a floor, not a quality score. `evals/rubric.md` covers the judgement part and the comparison protocol.

## Honesty rules

- No quality claim in this repo without a saved run behind it.
- A comparison with a missing file, a different prompt or a different grader is reported as not run.
- Cases are added when a real failure happens, so the set grows from evidence rather than imagination.
