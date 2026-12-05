# Playbook: ship a feature end to end

One repo, eleven skills, and no guidance on which to load when is how context gets wasted. This playbook is the order a feature actually travels, the skill to load at each gate, and the artifact that proves the gate passed. Skip a gate only by writing down why.

| Gate | Load | Question answered | Artifact |
|---|---|---|---|
| 1. Shape the interface | `backend` (or `web-design` for a UI-first feature) | What contract are we committing to, and can it evolve? | API description or component spec, reviewed |
| 2. Design the data and failure path | `backend` | What does the schema look like at 10x rows, and what happens when a dependency fails? | Migration plan, index plan, failure behaviour per dependency |
| 3. Write the tests first | `testing-qa` | Which risk does each test cover, and where does it run? | Test plan by layer, plus the one end-to-end path that must never break |
| 4. Threat model the change | `cybersecurity` | What new input reaches what trust boundary? | Threat list with the control for each, and the authz check on every new route |
| 5. Wire the pipeline and the deploy | `devops` | How does this reach production, and how does it come back? | Pipeline stage, deploy strategy, rollback command that was actually run in staging |
| 6. Review the diff | `code-review` | Would this change be safe to maintain? | Review notes ordered by risk, not by file |
| 7. Verify the surface | `web-design` or `mobile` | Does it hold up on a real device, keyboard only, and a slow connection? | Screenshots, Lighthouse and axe results, target-size check |
| 8. Announce it | `content-creation` then `social-media` | What is the promise, and where is it kept? | One claim that is true, one channel plan, one measurement |

## Rules that apply at every gate

- The artifact is the gate. "We discussed it" is not an artifact.
- Load one skill at a time. If two gates are open at once, they are two tasks, not one bigger context.
- Anything volatile you rely on gets a row in `CLAIMS.md`. If you cannot name the source, you do not have the fact.
- A gate that fails sends the work back one step, not to the start.

## What this playbook is not

It is not a process for a one-line fix. For a typo, load nothing and ship it. The value here is the middle: changes that touch a schema, an auth boundary or a deploy path.
