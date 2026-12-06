---
id: syria-data-protection-and-payments
type: reference
title: Syria: data protection and payments
jurisdiction: SY
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Syria: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

Source: the Ministry of Justice's publication of the law text, read 2026-12-05.

| Fact | Status |
| --- | --- |
| The statute is **Law No. 12**, on protecting electronic personal data on the network | verified |
| Approved by the People's Assembly in its session of 18 March 2024, and signed in Damascus on 28 March 2024 | verified |
| It applies to personal data processed in electronic form, in whole or in part; data kept only in written or paper form is outside it | verified |
| Breach duty: the controller must notify the authority within **72 hours** of becoming aware, and must inform the data subject within **three working days** of the notification of what was done | verified |
| Data-subject requests must be answered within **seven working days**; the authority must decide a complaint within **30 days**, and the respondent must implement the decision within **seven working days** of being notified | verified |
| Retention is limited to what the purpose requires, with exceptions for public archiving, scientific or historical research and statistics | verified |
| A specialised body (الهيئة) licenses and regulates, including licences connected with electronic marketing, and marketing consent records must be kept for three years from the last send | verified |
| Penalties include fines described in the Justice Ministry's summary as reaching 12 million Syrian pounds and imprisonment up to three years | verified (as summarised by the Ministry) |
| The commencement article and the date the law took effect | **not verified** | the text's final article was not read |
| The law is **current legislation under the post-December-2024 government** | verified | the Ministry of Communications and Technology's legislation page lists the Law on Personal Data Protection No. 12 of 2024 and, separately, its executive instructions, read 2026-12-06 |
| **Executive instructions** for the law exist | verified (existence) | same ministry page, read 2026-12-06 |
| No repeal or amending instrument found | searched, none found | Ministry of Justice site, Ministry of Communications and Technology legislation page and Syrian gazette material, searched 2026-12-06 |
| The content of the executive instructions | **not verified** | read them before relying on operational detail |
| Whether the specialised body has been constituted | **not verified** |
| Payment coverage | **not verified** |

**Status check, with its trail.** The law was issued under the previous government, so its survival was an open question. On 2026-12-06 I searched the Ministry of Justice site, the Ministry of Communications and Technology's legislation page, and Syrian gazette material. The ministry, under the current government, lists both the law and its executive instructions as current legislation, and I found no repeal or amending instrument. That is the basis for treating the law as in force here. A later change would not show up in this file, so re-check before a launch.

Related: the current government's Presidency of the Council of Ministers issued Circular No. 1 on 7 January 2025 on organising the collection and use of personal data electronically, citing misuse, cross-border harm and security risk. It is a policy instrument, not the law, and it is recorded here because it shows the area is active.

The 72-hour breach clock is the most actionable fact in this file: it is shorter than most teams' internal escalation. If Syria is in scope, the incident path has to be able to reach a decision and a filing inside three days, not three weeks.

## Engineering notes

- Paper and electronic are treated differently. If your Syrian process still moves personal data on paper, the electronic obligations may not reach it, but the paper record is still personal data in every other regime you touch. Design for the strictest one you operate under.
- Marketing consent records with a three-year retention requirement are a schema decision, not a policy note.
- Assume the supervisory body may not exist in a usable form yet. A compliance plan that depends on filing with it needs a documented fallback: what you do, who signs off, and where the evidence lives.

## Payments

Syrian payment coverage is **not verified**. Sanctions exposure is the first question, not the integration: check the current sanctions position for your entity and your processors before designing anything, then licensed providers, currency handling and settlement. Treat any pre-2024 integration note as unusable.

## Open questions to close in the next pass

1. Commencement article and effective date.
2. The executive instructions: what they add, and their date.
3. Whether the specialised body exists and what it has issued.
4. Transfer rules and penalties in detail.
5. Sanctions position and any lawful payment route.

## Sources

- Syrian Ministry of Justice, the law text and summary: http://mail.jle.gov.sy/ar/node/1961 (read 2026-12-05)
- Syrian Ministry of Communications and Technology, legislation page listing the law and its executive instructions: https://moct.gov.sy/laws-and-regulations (read 2026-12-06)
- Presidency of the Council of Ministers, Circular No. 1 of 7 January 2025 on organising the collection and use of personal data electronically (archived copy): https://syrianmemory.org/archive/documents/69691bd081498a15a930656f (read 2026-12-06)
