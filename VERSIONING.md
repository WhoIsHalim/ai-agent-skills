# Versioning and deprecation

The repo has a `VERSION` file and every skill has its own `version` in frontmatter. They move together on a release, and both follow semantic versioning with the meaning below.

## What the numbers mean for a skill

| Change | Bump | Example |
|---|---|---|
| Wording, typos, a corrected fact, a re-check with no content change | patch | `0.1.0` to `0.1.1` |
| A new section, a new reference file, a new script, new eval cases | minor | `0.1.1` to `0.2.0` |
| A reference renamed or removed, the workflow reordered, guidance reversed, a skill split or merged | major | `0.2.0` to `1.0.0` |

Reversing a recommendation is a major bump even when the file is small. Someone who pinned a version and built on that advice needs to notice.

## Releases

1. Update `VERSION` and `CHANGELOG.md` in the same commit, with an `Added / Changed / Deprecated / Removed / Fixed` entry per skill touched.
2. Tag `v<VERSION>` on that commit.
3. A release note names the skills whose major version moved and links the migration note if one exists.

## Deprecation policy

- Announce in `CHANGELOG.md` under **Deprecated** and in the skill's `SKILL.md` header, naming the replacement.
- Keep the deprecated file for at least 90 days or until the next major release, whichever is longer. During that window the file stays in place with a one-line pointer at the top, so an old prompt that references it still finds something useful.
- Remove it at a major bump, and move any claim rows it carried to the **Retired** section of `CLAIMS.md` rather than deleting them.

## Migration notes

When a major version changes guidance, add `migrations/<skill>-<major>.md` describing what changed, why, and what to do if you built on the old advice. One page, three headings: what changed, why, what to do.

## Freshness

- Volatile files get a re-check every 90 days, tracked in `CLAIMS.md`. Stable standards (RFCs, WCAG, OWASP categories) get a year.
- A refresh that changes nothing still updates `Checked` and `last_verified`, so the next reader knows the file was read rather than forgotten.
