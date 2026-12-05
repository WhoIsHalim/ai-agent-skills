---
id: bahrain-data-protection-and-payments
type: reference
title: Bahrain: data protection and payments
jurisdiction: BH
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Bahrain: data protection and payments

Same rules as the rest of this pack: official sources, dated, linked; anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is **Law No. (30) of 2018 with Respect to Personal Data Protection** | verified | Personal Data Protection Authority site, English text of the law, read 2026-12-05; Arabic text also on the Legislation and Legal Opinion Commission site |
| Signed by the King on **21 July 2018** | verified | Legislation and Legal Opinion Commission, Arabic text, read 2026-12-05 |
| The **Personal Data Protection Authority (PDPA)** administers it, and its Board of Directors issues the implementing resolutions | verified | law text, Article 3, read 2026-12-05 |
| Commencement: the law "shall come into effect after one year commencing on the first day of the month immediately following the date of its publication in the Official Gazette" | verified (wording) | law text, final article, read 2026-12-05 |
| The Official Gazette publication date itself, and therefore the exact commencement day | **not verified** | read it from the gazette or the PDPA site before citing a date |
| Implementing resolutions issued by the PDPA Board and their content | **not verified** | PDPA site lists regulations; not read in this pass |
| Breach-notification deadline, DPO thresholds, penalties | **not verified** | read the law text and PDPA guidance |

One structural detail worth knowing before you design a schema: the law contains an adequacy mechanism for transfers out of Bahrain. The Authority compiles and publishes a record of countries and territories that provide adequate protection, and that record is published in the Official Gazette. So the transfer question has an official list behind it rather than a judgment call per project. The list itself is **not verified** here.

## Payments

Bahrain payment coverage is **not verified** in this file. Before writing a checkout for Bahraini customers, check the Central Bank of Bahrain's licensed payment-service providers, whether the processor settles in BHD, and whether 3-D Secure and refunds are documented for Bahraini cards. Do not infer availability from another Gulf market.

## Engineering checklist

- The commencement rule is date arithmetic on a gazette date. Put the resolved date in a config constant with its source URL next to it, not in a comment.
- Log every cross-border data flow with the destination country, so that when the adequacy record changes you can answer "what went where" from logs instead of a spreadsheet rebuild.
- Keep the consent and withdrawal record separate from the marketing preference store; regulators ask about the former, product teams edit the latter.
- Arabic and English UI are both expected in Bahrain. Plan the RTL pass at the component level, not at the end.

## Open questions to close in the next pass

1. Gazette publication date and the resulting commencement date.
2. PDPA Board resolutions issued to date.
3. Breach notification: deadline, recipient, format.
4. Adequacy record contents and where it is published.
5. Licensed payment providers, BHD settlement, 3-D Secure.

## Sources

- PDPA, the law in English: https://www.pdp.gov.bh/en/regulations.html (read 2026-12-05)
- PDPA, about the Authority: https://www.pdp.gov.bh/en/about-PDPA.html (read 2026-12-05)
- Legislation and Legal Opinion Commission, Law No. 30 of 2018 in Arabic: https://legalaffairs.gov.bh/Legislation/HTM/K3018 (read 2026-12-05)
