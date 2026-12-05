---
id: oman-data-protection-and-payments
type: reference
title: Oman: data protection and payments
jurisdiction: OM
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Oman: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is the **Personal Data Protection Law**, issued by **Royal Decree 6/2022** | verified | MTCIT English text of the decree, read 2026-12-05 |
| The decree was published in **Official Gazette Issue No. 1429**, and MTCIT's page for the law is dated **13 February 2022** | verified | the decree text (gazette issue header) and mtcit.gov.om, both read 2026-12-05 |
| Issued on **7 Rajab 1443** | verified (Hijri date as printed) | the decree text, read 2026-12-05 |
| Commencement: the decree "comes into force after the lapse of one year from the date of its Publication" | verified (wording) | decree, Article IV, read 2026-12-05 |
| The **Ministry of Transport, Communications and Information Technology** is the regulator, and its Minister issues the executive regulation and implementing decisions | verified | decree, Article II, and the definitions article, read 2026-12-05 |
| Administrative fines for breaches may not exceed **OMR 2,000** | verified | decree, Article 32, read 2026-12-05 |
| Chapter seven of the Electronic Transactions Law (Royal Decree 69/2008) is repealed | verified | decree, Article III, read 2026-12-05 |
| The exact gazette publication day, and therefore the exact commencement day | **not verified** | the gazette issue number is printed in the text; the calendar date of that issue was not read from the gazette itself |
| The executive regulation and implementing decisions issued so far | **not verified** | read MTCIT's legislation library before relying on any operational rule |
| Breach-notification deadline, DPO requirement, transfer rules, consent mechanics | **not verified** | read the law text and the executive regulation |

The practical consequence of Article II: the executive regulation carries the operational detail, and until it was issued the pre-existing regulations kept applying where they did not conflict. So a compliance plan that cites only the Royal Decree is incomplete by design.

## Payments

Omani payment coverage is **not verified** in this file. Check the Central Bank of Oman's licensed payment-service providers, OMR settlement, 3-D Secure support and refund handling before building a checkout, and do not carry assumptions across from the UAE or Saudi market.

## Engineering checklist

- Model consent as a record with a timestamp and a withdrawal event, not a boolean. The law's stated aim is consent before processing, with a right to withdraw, and the MTCIT summary names correction, update, deletion and breach notification as data-subject rights.
- Keep a data inventory that can answer "what do we hold and why" per system. Every Gulf regime in this pack asks a version of that question, and one inventory serves all of them.
- If your launch date is close to a commencement date, get the gazette date in writing before you claim compliance. Date arithmetic on a one-year rule is exactly the kind of fact that goes stale quietly.
- Route personal-data incidents to a named owner now. The deadline is not verified here, so the safe design is a fast path that can be tightened later, not a slow path that assumes weeks.

## Open questions to close in the next pass

1. The gazette publication date for Issue 1429 and the resulting commencement day.
2. Executive regulation and implementing decisions, with their dates.
3. Breach notification: deadline, recipient, format.
4. DPO or local-representative requirement.
5. Cross-border transfer basis.
6. Licensed payment providers and OMR requirements.

## Sources

- MTCIT, Promulgating the Personal Data Protection Law (English, Royal Decree 6/2022): https://prod.mtcit.gov.om/itaportal/Data/English/DocLibrary/2024115132533256/PROMULGATING%20THE%20PERSONAL%20DATA%20PROTECTION%20LAW.pdf (read 2026-12-05)
- MTCIT legislation page: https://mtcit.gov.om/library-3/legislations-policies-8/laws-75/personal-data-protection-law-1034 (published 13 February 2022, read 2026-12-05)
- Ministry of Justice and Legal Affairs legislation index: https://www.mjla.gov.om/laws/ar/1/show/183/ (not read in this pass)
