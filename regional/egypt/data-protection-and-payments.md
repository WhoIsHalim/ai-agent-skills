---
id: egypt-data-protection-and-payments
type: reference
title: Egypt: data protection and payments
jurisdiction: EG
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Egypt: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law and the regulator, as far as they are verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is the **Personal Data Protection Law No. 151 of 2020** (PDPL) | verified | the Personal Data Protection Center's own site states that the Center was established under PDPL no. 151 of 2020, read 2026-12-05 |
| The regulator is the **Personal Data Protection Center (PDPC)**, with its own official site | verified | pdpc.gov.eg, read 2026-12-05 |
| The Center's published services include **DPC accreditation**, a **DPO certificate**, a company registration area ("My Companies"), and a licensing and permit requirements questionnaire | verified | pdpc.gov.eg services section, read 2026-12-05 |
| The **Executive Regulations** exist and are commonly cited as **Decree No. 816 of 2025** | **not verified** | secondary sources give that number; the Center's site hosts an Executive Regulation PDF that did not yield readable text on 2026-12-05 |
| Commencement dates for the law and for the Executive Regulations | **not verified** | |
| Licensing and permit categories, and which processing needs which | **not verified** | the Center's questionnaire is the authoritative path; it was not run in this pass |
| Cross-border transfer rules, breach notification, penalties | **not verified** | |

This file supersedes the earlier law-firm-sourced note that lives in the backend skill. What changed: the existence of the Center and of its services is now confirmed from the regulator's own site rather than from a law firm's summary, and the law number is confirmed the same way. The Executive Regulations' number and dates are still secondary.

## What to do first if Egypt is in scope

1. Run the Center's own licensing and permit questionnaire on the Center's site. It is the authority's own tool and it beats any consultant's flowchart for deciding what you need.
2. Decide whether you need a DPO certificate and DPC accreditation, and put both on the launch plan with a lead time.
3. Register the company in the Center's portal if that applies to your processing.
4. Write down what you found, with the date, in your own compliance file. This area is moving: the regulations are recent and the Center is building out its processes.

## Payments

Egyptian payment coverage: the earlier backend note already records the Instant Payment Network and the intention-based API flow from Paymob's own documentation. Treat those as the starting point, and re-read the provider docs before you build, because the fee and settlement terms change. Anything not read from a provider's own documentation in this pass is **not verified**.

## Open questions to close in the next pass

1. Executive Regulations: number, date, and content, from the Center's PDF read in a viewer.
2. Commencement dates for law and regulations.
3. Licensing and permit categories, with the Center's own definitions.
4. Transfer rules, breach notification, penalties.
5. Payment providers' current terms.

## Sources

- Personal Data Protection Center, official site: https://pdpc.gov.eg/ (read 2026-12-05)
- Personal Data Protection Center, Executive Regulation PDF (text extraction failed on 2026-12-05; kept for the next pass): https://pdpc.gov.eg/assets/pdf-data/Executive%20Regulation.pdf
- Earlier note in this repo, law-firm sourced, now superseded for the facts above: `skills/backend/references/egypt-payments-and-data-protection.md`
