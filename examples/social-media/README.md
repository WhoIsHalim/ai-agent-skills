# Social media example

A posting plan as data, and a validator that refuses the mistakes that cost an account its credibility.

```bash
python3 validate_plan.py plan.json      # exits 1 on any violation
```

`plan.json` is one account's week: platform, format, hook, caption, first-frame note, CTA, the metric that post is judged by, and the sources behind any figure.

## What the validator enforces

| Rule | Why it is a rule |
|---|---|
| Caption under the platform limit | Truncated posts lose the payoff, and the limit differs per platform |
| Hook under 120 characters | A hook that needs scrolling is not a hook |
| `first_frame` on video and carousel | The frame and the text compete for the same two seconds |
| One metric per post | A post with no metric cannot be judged, only felt |
| A number in the caption needs a source | This is the rule that stops invented statistics |
| No two posts on one platform the same day | Cadence is a promise, not a burst |
| Named engagement bait rejected | "Comment YES" spends trust the account has not earned |

Try it: delete `first_frame` from the TikTok post, or add "Comment YES if you agree", and the validator exits 1 with the reason.

## What it cannot check

Whether the hook is any good, whether the promise matches the content, and whether the source actually supports the claim. Those are judgement, and `skills/social-media/SKILL.md` plus `skills/content-creation/SKILL.md` cover them. The validator only makes the mechanical failures impossible to ship.
