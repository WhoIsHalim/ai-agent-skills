---
id: libya-data-protection-and-payments
type: reference
title: Libya: data protection and payments
jurisdiction: LY
last_verified: 2026-12-06
license: MIT
version: 0.1.0
---

# Libya: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## What I found

| Fact | Status | Source |
| --- | --- | --- |
| No enacted comprehensive personal data protection law was found in the sources read | searched, none found | trail below, 2026-12-06 |
| A **national project committee** for personal data protection exists, formed of several Libyan institutions, and its first phase is **drafting** a personal data protection law | verified | National Authority for Information Security and Safety (NISSA), committee report of 27 December 2023 |
| NISSA hosts that work | verified | same page |
| Members named include the National Council for Public Freedoms and Human Rights, the General Information Authority, the General Authority for Communications and Informatics, the House of Representatives, the Ministry of Interior, and the Supreme Judicial Council's legal department | verified | same page |
| Sectoral protection that may apply in the absence of a general law, including under electronic-transactions legislation | **not verified** | secondary commentary only; read the instruments |
| Payment coverage | **not verified** | |

## What to do before you build

1. Ask NISSA and the General Authority for Communications and Informatics whether the draft has become law, and get the answer in writing with a date.
2. Check the sectoral instrument that covers you: electronic transactions, banking, telecommunications.
3. Record the answer in your own file. A draft can become law between two sprints.

## Engineering notes

- Libya's institutional split means "the regulator" may not be a single addressable body. Identify which authority issues the instrument you rely on before assigning an owner internally.
- Data localisation and retention will likely be answered by sectoral rules first. Ask those two questions explicitly.
- Arabic-first interfaces, RTL at component level, as everywhere in this pack.

## Payments

Libyan payment coverage is **not verified**. Sanctions and banking access come before integration design: check the current position for your entity and your processors, then licensed providers, currency handling and settlement. Treat any pre-2020 integration note as unusable.

## Open questions to close in the next pass

1. Whether the draft law has been enacted.
2. Which instrument currently binds controllers.
3. The supervisory body, once one exists.
4. Sanctions position and any lawful payment route.

## Sources

- NISSA, national project committee for personal data protection, report of 27 December 2023: https://nissa.gov.ly/ (read 2026-12-06)
- Secondary commentary on data protection under Libya's e-transactions law (orientation only): https://eltumipartners.com/2023/12/data-protection-under-libya-e-transactions-law/ (seen 2026-12-06, not relied on)
