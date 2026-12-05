# Credits and sources

These skills are original writing. Each was composed by studying several public sources, keeping what they agree on, and filling the gaps one source leaves with another. No source text is copied. Where a fact (a threshold, a standard) comes from a specific source, it is named here so it can be checked.

| Area | Sources studied | Used for |
|---|---|---|
| web-design | web.dev (Core Web Vitals, responsive images, View Transitions), Google Search Central, W3C WCAG 2.2, MDN Web Docs, web-platform-dx Web Features Explorer (browser availability), GSAP, Motion and shadcn/ui project sites and changelog (library status), Anthropic's public `skills` repository (structure of a design skill) | Performance targets, image markup, search basics, accessibility criteria, skill format |
| backend | RFC 9110 (HTTP semantics), RFC 9457 (Problem Details), RFC 8594 (Sunset header), RFC 9745 (Deprecation header), RFC 8725 (JWT best practices), OWASP Password Storage and Session Management cheat sheets, PostgreSQL documentation (CREATE INDEX, partitioning), Anthropic's public `mcp-builder` skill (process for building tool servers) | Status codes, error shape, pagination, idempotency, deprecation headers, password hashing parameters, session rules, migrations, locking, MCP workflow |
| cybersecurity | OWASP Top 10:2025 (owasp.org/Top10/2025), OWASP Cheat Sheet Series, OWASP API Security and LLM Top 10 lists, NIST SP 800-61, STRIDE | Category list, fixes, pipeline testing, incident response, AI agent controls |
| code-review | Google Engineering Practices (code review standard, what to look for, writing comments) | Approval standard, priority order, comment craft |
| testing-qa | Playwright documentation (locators, auto-waiting, sharding, trace and visual testing), Anthropic's public `webapp-testing` skill (reconnaissance-then-action), common test architecture practice | Locator strategy, waiting, shard distribution, trace and visual testing, layers |
| content-creation | Platform creator guidance and editorial fact-checking practice | Format lengths, hook structure, source checks |
| mobile | React Native and Expo documentation, Apple Human Interface Guidelines and App Store Review Guidelines, Google Play policy, platform accessibility guidance | Stack trade-offs, list and image performance, offline and sync patterns, store requirements, quality metrics |
| devops | Docker and Kubernetes documentation, PostgreSQL documentation on concurrent index builds, the twelve-factor app | Image and runtime hygiene, deploy and rollback, migration safety, operability defaults |
| data-ai | Retrieval and evaluation practice (hybrid search, reciprocal rank fusion, LLM-as-judge rubrics), provider documentation on prompt caching and batching | Retrieval architecture, eval design, cost and latency budgets |
| video-editing | Platform creator guidance on aspect ratios and safe areas, editing and audio practice (loudness targets for streaming), encoder documentation | Beat structure, cut rhythm, caption rules, mix levels, export settings |
| social-media | Platform help centres and creator guidance, community management practice | Format selection, cadence, cross-posting rules, moderation, measurement |
| catalog/libraries.md | pganalyze (PgCat vs pgbouncer), Instacart engineering (PgCat adoption), PgDog comparison, 2026 Python task-queue comparisons, Grafana `otel-lgtm` documentation, 2026 load-testing comparisons, DevSecOps scanning write-ups on Semgrep, Bandit and Trivy | Library choices and their trade-offs per job |

Licenses: each source keeps its own license (for example, web.dev and Google Search Central text is published under Creative Commons, W3C documents under the W3C document license, MDN text under CC BY-SA). Because the text here is rewritten, those licenses do not transfer, but the ideas and numbers belong to their authors, so they are credited above. If you spot a missing credit or an error, open an issue.

## Checked against the primary source

The examples in `examples/` were run before publishing, and these specific claims were re-read at the source on 5 December 2026 rather than recalled:

- RFC 9457 replaces RFC 7807 for problem details; the `type`, `title`, `status`, `detail` and `instance` members.
- RFC 9745 defines `Deprecation` as a structured date (`@<unix seconds>`); RFC 8594 defines `Sunset` as an HTTP-date with an optional `Link` relation.
- The IETF `RateLimit` and `RateLimit-Policy` header fields are still an Internet-Draft, not a published RFC, which is why the example uses them alongside `Retry-After`.
- PostgreSQL: `CREATE INDEX CONCURRENTLY` cannot run inside a transaction block, and a failed build leaves an `INVALID` index that must be dropped and rebuilt; declarative partitioning prunes only when the query filters on the partition key.
- Playwright: `--shard=x/y` splits a suite, and `fullyParallel` decides whether shards balance by test or by file.
- shadcn/ui: components ship for Base UI, React Aria and Radix across its styles (from the project changelog).

The web-design, backend, testing-qa, cybersecurity and code-review skills, and every example, were checked this way. The mobile, devops and data-ai skills were written from established practice and the sources above, without re-reading each vendor page on that date; treat their version-specific details (store policy numbers, API requirements, framework defaults) as needing a check before you rely on them.
