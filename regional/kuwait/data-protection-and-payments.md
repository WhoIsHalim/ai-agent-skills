---
id: kuwait-data-protection-and-payments
type: reference
title: Kuwait: data protection and payments
jurisdiction: KW
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Kuwait: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The operative text is newer than most online summaries

Kuwait's data privacy regulation was replaced in 2024. Most write-ups still cite the 2021 decision, which is now repealed.

| Fact | Status | Source |
| --- | --- | --- |
| The operative instrument is **Decision No. 26/2024, issued 7 February 2024**, issuing the Data Privacy Protection Regulation | verified | CITRA decisions page, Arabic, read 2026-12-05 |
| The regulation attached to that decision was approved by CITRA's Board in meeting No. 14/2023, held **5 December 2023** | verified | same decision, Article 1 |
| It **repeals** the Data Privacy Protection Regulation that operated under the Chairman's Decision No. 42/2021 of 1 April 2021, including its amendments | verified | same decision, Article 2 |
| It takes effect from the date of publication, and is published in the Official Gazette and on CITRA's website | verified (wording) | same decision, Article 3 |
| The issuer is the **Communication and Information Technology Regulatory Authority (CITRA)** | verified | decision header and site |
| The publication date in the Official Gazette, and therefore the exact effective day | **not verified** | read the gazette |
| The regulation's own content: lawful bases, data-subject rights, breach deadline, DPO requirement, transfer rules, penalties | **not verified** | read the regulation text attached to Decision 26/2024 |
| Whether the regulation binds entities outside CITRA's regulated sectors, or whether another instrument covers them | **not verified** | read the regulation's scope article |
| Kuwait's status as having, or not having, a comprehensive data protection statute outside this regulation | **not verified** | do not assert either way until read |

The English PDF on CITRA's site did not yield readable text on 2026-12-05 (the extraction came back garbled), so the regulation's own articles still need a read from the Arabic text. That is the next task for this file, and it is the reason this country is marked partial rather than verified.

## What a build should assume until that read happens

- Pin the version you are designing against. A 2021-era checklist or a vendor's blog post describes a repealed instrument. If a compliance spreadsheet says "Decision 42/2021", it is out of date.
- The decision is a board decision of a regulator, not a statute. Record which regulator you are dealing with in your data map, because the next update will come from the same place.
- Keep the record of processing activities and the retention schedule in one document with a version number. This regulation has already been replaced once in three years; your evidence pack should be easy to re-map.

## Payments

Kuwaiti payment coverage is **not verified** in this file. Before building a checkout: check the Central Bank of Kuwait's licensed payment-service providers, whether the local debit network is reachable through your processor or needs a direct integration, KWD settlement, 3-D Secure, and refund handling. Do not carry a UAE or Saudi integration across and assume it covers Kuwait.

## Open questions to close in the next pass

1. The regulation text: scope, lawful bases, rights, breach deadline, DPO, transfers, penalties.
2. Official Gazette publication date and the exact effective day.
3. Whether the scope covers private-sector controllers outside CITRA's licensed sectors.
4. Licensed payment providers, the local debit network, KWD requirements.
5. Whether an Arabic-language version of your privacy notice is required, and what it must contain.

## Sources

- CITRA, decision issuing the Data Privacy Protection Regulation (Decision 26/2024, issued 7 February 2024, repealing Decision 42/2021): https://www.citra.gov.kw/sites/ar/Pages/DecisionsDetails.aspx?id=6 (read 2026-12-05)
- CITRA, Data Privacy Protection Regulation PDF (text extraction failed on 2026-12-05; kept for the next pass): https://www.citra.gov.kw/sites/en/Documents/DataPrivacyProtectionRegulation.pdf
