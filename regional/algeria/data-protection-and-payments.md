---
id: algeria-data-protection-and-payments
type: reference
title: Algeria: data protection and payments
jurisdiction: DZ
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Algeria: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is **Law No. 18-07 of 25 Ramadhan 1439, corresponding to 10 June 2018, on the protection of natural persons in the processing of personal data** | verified | Journal Officiel No. 34 of 2018, read 2026-12-05 |
| It was promulgated with the same issue's Law 18-06, and published in the Journal Officiel | verified | same source |
| It establishes an **Autorité nationale de protection des données à caractère personnel** (the national data protection authority), defined in the law's definitions article | verified | same source |
| Definitions cover genetic data, health data, controller, processor, recipient, interconnection of files and direct marketing | verified | same source |
| The commencement rule and the date the law took effect | **not verified** | the final articles were not read |
| Whether the national authority has been constituted and is receiving filings | **not verified** | check anpdp.dz |
| Formal declaration and authorisation duties | **not verified** | |
| Transfer rules, penalties | **not verified** | |
| Payment coverage | **not verified** | |

## Engineering notes

- The authority's existence in law does not prove it is operating. Before you promise a client a filing timeline in Algeria, check whether the authority is receiving declarations, and write down what you found and when.
- Direct marketing is named in the definitions, which usually signals a specific consent regime. Read that article before you build a marketing pipeline.
- The law is in French and Arabic. Keep both texts; the Arabic is the official language of the Journal Officiel.

## Payments

Algerian payment coverage is **not verified**. Before building a checkout: check the Bank of Algeria's licensed institutions, DZD settlement, whether foreign currency controls affect your pricing, 3-D Secure, and refunds. Currency controls are the first question in Algeria, not the last.

## Open questions to close in the next pass

1. Commencement rule and effective date.
2. Status of the national authority: constituted, receiving filings, guidance issued.
3. Declaration and authorisation duties.
4. Transfer rules and penalties.
5. Licensed payment providers, DZD requirements, currency-control implications.

## Sources

- Journal Officiel de la Republique Algerienne No. 34 of 2018, containing Law 18-07: https://www.joradp.dz/FTP/JO-FRANCAIS/2018/F2018034.pdf (read 2026-12-05)
- ANPDP, the national authority's site: https://anpdp.dz/ (not read in this pass)
