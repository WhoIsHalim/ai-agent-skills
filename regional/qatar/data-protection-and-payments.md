---
id: qatar-data-protection-and-payments
type: reference
title: Qatar: data protection and payments
jurisdiction: QA
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Qatar: data protection and payments

Read this before building anything that stores Qatari residents' personal data or takes money from them. Everything below is either quoted from an official Qatari source with the date I read it, or explicitly marked **not verified**. Nothing here is legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The data protection statute is **Law No. (13) of 2016 on Protecting Personal Data Privacy** | verified | Al Meezan, the official Qatari legal portal, law page read 2026-12-05 |
| The law has chapters covering controller and processor obligations | verified | same page, chapter index read 2026-12-05 |
| **National Cyber Governance and Assurance Affairs (NCSA)** publishes the privacy library for regulated entities: the law text, a PDPPL guidance booklet, a record-of-processing template, a DPIA-style "Privacy by Design" assessment, a vendor privacy management tool and a special-nature-processing permission form | verified | assurance.ncsa.gov.qa/en/library/privacy read 2026-12-05 |
| Exact issuance date, commencement date, and whether any amendment is in force | **not verified** | the official article view I read did not show the promulgation clause; read it from the Al Meezan law page or the NCSA booklet before relying on a date |
| Penalties, breach-notification deadlines, DPO appointment thresholds, cross-border transfer rules | **not verified** | read the NCSA guidance booklet and the law text |

What this means for engineering today: treat the NCSA library as the checklist. It is unusually practical for the region - a record-of-processing template, a privacy-by-design assessment and a special-nature-processing permission form are exactly the artifacts an engineer needs, and they are the authority's own documents rather than a consultancy summary.

## Special-category data

The NCSA library separates "special nature processing" from ordinary processing and publishes a permission request form for it. If your product touches health, biometric, financial or children's data, plan for a permission step in the launch plan, not after it. The exact categories are **not verified** here.

## Payments

Payment-method coverage for Qatar is **not verified** in this file yet. Do not ship a Qatari checkout on the strength of a memory of which processors operate there.

What to check, in order, before writing code:

1. Whether the processor is licensed by Qatar Central Bank, from the central bank's own licensed-institutions list.
2. Whether the processor's docs state QAR settlement, 3-D Secure support and the refund/chargeback route for Qatari cards.
3. Whether the checkout needs an Arabic-language flow (see `skills/web-design/references/rtl-and-arabic-typography.md`).

## Engineering checklist

- Keep a record of processing activities from the first sprint. The authority publishes a template; using their shape means an audit request maps onto your spreadsheet without a migration.
- Store the data-residency decision in writing, with the date and the person who made it. The transfer rules are not verified here, so a written decision is the only honest artifact until they are.
- Make deletion a real endpoint with a log entry, not a support ticket.
- If you process special-nature data, the permission request is on the critical path for launch. Schedule it like an external dependency with a lead time.

## Open questions to close in the next pass

1. Promulgation and commencement dates, and any amendments.
2. Breach-notification deadline and the recipient.
3. Whether a DPO or a local representative is required, and from when.
4. Cross-border transfer basis: adequacy list, contractual clauses, or consent.
5. Licensed payment processors and their QAR requirements.

## Sources

- Al Meezan, Law No. (13) of 2016 on Protecting Personal Data Privacy: https://www.almeezan.qa/LawArticles.aspx?LawID=7121&LawTreeSectionID=17484&language=ar (read 2026-12-05)
- NCSA privacy library: https://assurance.ncsa.gov.qa/en/library/privacy (read 2026-12-05)
- Hukoomi (government portal) law page: https://hukoomi.gov.qa/en/laws/law-no-13-of-2016-on-protecting-personal-data-privacy (page did not load on 2026-12-05; kept for the next pass)
