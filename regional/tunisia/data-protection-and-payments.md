---
id: tunisia-data-protection-and-payments
type: reference
title: Tunisia: data protection and payments
jurisdiction: TN
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Tunisia: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is **Organic Law No. 2004-63 of 27 July 2004 on the protection of personal data** | verified | INPDP, the national authority's site, read 2026-12-05 |
| **Decree No. 2007-3003 of 27 November 2007** sets how the national authority operates | verified | same source |
| **Decree No. 2007-3004 of 27 November 2007** sets the conditions and procedures for declaration and authorisation of processing | verified | same source |
| The supervisory authority is the **INPDP**, the Instance nationale de protection des données personnelles | verified | same source |
| The commencement rule and effective date of the organic law | **not verified** | the final articles were not read |
| Whether the 2004 law has been amended since, and by what | **not verified** | check the Journal Officiel (JORT) |
| Declaration and authorisation duties in detail, and the current forms | **not verified** | |
| Transfer rules, penalties | **not verified** | |
| Payment coverage | **not verified** | |

Tunisia is the oldest regime in this region and the one with the most settled institutions: an authority that has existed since 2007, with operating and filing decrees, is a different practical situation from a law whose authority is still being built.

## Engineering notes

- Declaration and authorisation are two different procedures with separate decrees. Read which one your processing falls under before you estimate a timeline; the wrong one costs weeks.
- The authority has been operating for years, so guidance and precedent exist. Ask it directly rather than relying on a consultant's summary.
- Arabic and French both matter; consumer notices are usually expected in Arabic, filings in French.

## Payments

Tunisian payment coverage is **not verified**. Before building a checkout: check the Central Bank of Tunisia's licensed providers, TND settlement and convertibility rules, 3-D Secure, refunds, and whether a foreign merchant entity can acquire locally. Foreign-exchange rules are a design constraint in Tunisia, not an afterthought.

## Open questions to close in the next pass

1. Commencement rule and effective date of Organic Law 2004-63.
2. Amendments since 2004, with dates.
3. Declaration versus authorisation: which applies to which processing.
4. Transfer rules and penalties.
5. Licensed payment providers, TND and convertibility constraints.

## Sources

- INPDP, the legal texts page (organic law and the two 2007 decrees): https://www.inpdp.tn/Texte.html (read 2026-12-05)
- JORT, Official Gazette record of Organic Law 2004-63: https://jort.tn/view/journal-officiel/fr/2004/061/loi-organique-2004-63/ (not read in this pass)
