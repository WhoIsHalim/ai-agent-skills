# AI Agent Skills

A curated library of skills for AI coding and writing agents. Each skill is a folder with a `SKILL.md` (instructions an agent loads when the task matches) plus reference files with checklists and examples.

The skills are written from scratch. Each one combines what several public sources agree on, adds what a single source leaves out (for example, performance and search basics next to visual design), and cross-checks the facts. See [CREDITS.md](CREDITS.md).

## Skills

| Skill | What it covers |
|---|---|
| [web-design](skills/web-design) | Design decisions, responsive layout and images, accessibility, performance, search visibility |
| [backend](skills/backend) | Data models, API design, auth, errors, reliability |
| [content-creation](skills/content-creation) | Captions, short video scripts, fact checks, repurposing |
| [code-review](skills/code-review) | Review passes, actionable comments, checklist |
| [testing-qa](skills/testing-qa) | Test planning, levels, edge cases, debugging, flaky tests |
| [cybersecurity](skills/cybersecurity) | Defensive security: threat modeling, secure coding, hardening, incident response |

## Roadmap

mobile, devops, data-ai, docs-writing, research, product-management, seo-marketing, social-media, video-editing.

## Using a skill

Copy a skill folder into your agent's skills directory (for example `.claude/skills/` for Claude Code, or the equivalent for your tool), or point your agent at the folder. The `description` line in each `SKILL.md` tells the agent when to use it.

## Skill layout

```
skills/<name>/
  SKILL.md            instructions with name and description front matter
  references/         checklists, examples, longer detail
```

## Contributing

Open an issue or pull request. Cite a source for any factual claim, write in your own words, and add the source to CREDITS.md.

## License

MIT. See [LICENSE](LICENSE).
