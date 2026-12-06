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
| Whether this law remains in force after the change of government in December 2024 | **assumed in force, not verified** | no official source confirms it after December 2024; this file treats the law as continuing in force by the maintainer's decision, stated here as an assumption rather than a verified fact |
| Whether the specialised body has been constituted | **not verified** |
| Payment coverage | **not verified** |

**Assumption, stated plainly:** the maintainer of this pack has decided to treat Law No. 12 as continuing in force under the government that took over in December 2024. No official source confirms that after December 2024. Everything below is written on that assumption. If you need certainty before a launch, get it from the current Syrian authorities or from counsel, and do not cite this file as confirmation.

The 72-hour breach clock is the most actionable fact in this file: it is shorter than most teams' internal escalation. If Syria is in scope, the incident path has to be able to reach a decision and a filing inside three days, not three weeks.

## Engineering notes

- Paper and electronic are treated differently. If your Syrian process still moves personal data on paper, the electronic obligations may not reach it, but the paper record is still personal data in every other regime you touch. Design for the strictest one you operate under.
- Marketing consent records with a three-year retention requirement are a schema decision, not a policy note.
- Assume the supervisory body may not exist in a usable form yet. A compliance plan that depends on filing with it needs a documented fallback: what you do, who signs off, and where the evidence lives.

## Payments

Syrian payment coverage is **not verified**. Sanctions exposure is the first question, not the integration: check the current sanctions position for your entity and your processors before designing anything, then licensed providers, currency handling and settlement. Treat any pre-2024 integration note as unusable.

## Open questions to close in the next pass

1. Commencement article and effective date.
2. Whether the law survives the 2024 change of government, and any amending instruments.
3. Whether the specialised body exists and what it has issued.
4. Transfer rules and penalties in detail.
5. Sanctions position and any lawful payment route.

## Sources

- Syrian Ministry of Justice, the law text and summary: http://mail.jle.gov.sy/ar/node/1961 (read 2026-12-05)
