---
id: lebanon-data-protection-and-payments
type: reference
title: Lebanon: data protection and payments
jurisdiction: LB
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Lebanon: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The instrument is **Law No. 81 dated 10 October 2018 on Electronic Transactions and Personal Data** | verified | OMSAR publication page, read 2026-12-05 |
| It is published in the Official Gazette and "enters into force three months after the date of its publication" | verified (wording) | the law's text as published by the Central Bank of Lebanon, read 2026-12-05 |
| The law's scope is electronic transactions and the personal data processed in that context; it applies the existing laws alongside it and yields to them where they conflict (Article 3) | verified | same text, Articles 2 and 3 |
| The Official Gazette publication date, and therefore the exact entry-into-force day | **not verified** | |
| Whether Lebanon has a separate comprehensive data protection statute in force, and whether this law is still the operative data-protection text | **not verified** | do not assert either way until read |
| The personal-data chapter's obligations in detail: lawful bases, rights, breach duty, transfers, penalties | **not verified** | the Arabic text extraction is noisy; read it in a viewer before relying on article numbers |
| Whether a supervisory authority exists and what it can do | **not verified** | |

## What a build should assume until the detail is read

- Treat the data-protection obligations here as part of the electronic-transactions framework rather than a standalone regime. That changes who you ask: the question goes to the ministry responsible for the digital economy, not to a dedicated privacy regulator.
- Keep Arabic as the controlling language of your privacy notice and your terms. Where a translation and the Arabic differ, the Arabic text of the law is the reference for what you are trying to satisfy.
- The three-month commencement rule means older summaries may be describing a law that had not yet bitten at the time they were written. Date-stamp any compliance claim you inherit.

## Payments

Lebanese payment coverage is **not verified** in this file. Before building a checkout: check the Central Bank of Lebanon's licensed providers and current circulars, whether card acquiring is available to a foreign entity, LBP versus USD pricing and settlement, 3-D Secure, and refunds. Lebanon's banking situation has changed materially in recent years, so a 2019-era integration note is not evidence of anything.

## Open questions to close in the next pass

1. Gazette publication date and the exact entry-into-force day.
2. The personal-data chapter, article by article, from a clean copy.
3. Whether a supervisory authority exists, and its powers.
4. Whether a separate comprehensive data protection law is in force.
5. Penalties and enforcement practice.
6. Licensed payment providers, currency handling, and whether foreign entities can acquire locally.

## Sources

- OMSAR, Law No. 81 dated 10/10/2018, Electronic Transactions and Personal Data: https://omsar.gov.lb/en/publication/law-no-81-dated-10-10-2018electronic-transacti-ons-and-personal-data/ (read 2026-12-05)
- Central Bank of Lebanon copy of the law (Arabic PDF): https://www.bdl.gov.lb/CB%20Com/Laws%20And%20Regulations/Laws/Law_81_AR%C2%A72572_1.pdf (read 2026-12-05)
