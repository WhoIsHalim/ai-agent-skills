---
id: morocco-data-protection-and-payments
type: reference
title: Morocco: data protection and payments
jurisdiction: MA
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Morocco: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

| Fact | Status | Source |
| --- | --- | --- |
| The statute is **Law No. 09-08 on the protection of natural persons with regard to the processing of personal data** | verified | Bulletin Officiel text republished by ANRT, read 2026-12-05 |
| It was promulgated by **Dahir No. 1-09-15 of 22 safar 1430, corresponding to 18 February 2009** | verified | same text |
| The Bulletin Officiel publication of that text is dated **3 May 2009** | verified | ANRT record metadata, read 2026-12-05 |
| The supervisory authority is the **CNDP**, the Commission Nationale de contrôle de la protection des Données à caractère Personnel, based in Rabat | verified | cndp.ma, read 2026-12-05 |
| The commencement rule and the date the law took effect | **not verified** | the final articles were not read; do not state a date |
| Formalities: prior declaration and authorisation categories, and which processing needs each | **not verified** | read the law and the CNDP's guidance |
| Transfer rules to countries without adequate protection | **not verified** | |
| Penalties and enforcement practice | **not verified** | |
| Payment coverage | **not verified** | |

## Engineering notes

- The CNDP is a real, operating authority with a public site and a filing relationship with controllers. Treat registration as a product-launch task with a lead time, not paperwork to do later.
- Morocco's law predates the GDPR wave and uses a declaration-and-authorisation model. If your team's mental model is "lawful basis plus records of processing", add the filing step explicitly to the launch checklist.
- French is the operative language for filings and notices in practice; Arabic matters for consumer-facing text. Plan both.

## Payments

Moroccan payment coverage is **not verified** in this file. Before building a checkout: check Bank Al-Maghrib's licensed payment institutions, MAD settlement, 3-D Secure, refunds, and whether a foreign merchant entity can acquire locally. Do not extrapolate from the Gulf or from France.

## Open questions to close in the next pass

1. Commencement rule and effective date.
2. Declaration and authorisation categories, with the CNDP's own forms.
3. Transfer rules and adequacy positions.
4. Penalties and enforcement record.
5. Licensed payment providers and MAD requirements.

## Sources

- ANRT republication of the Bulletin Officiel text of Dahir 1-09-15 promulgating Law 09-08: https://anrt.ma/dahir-ndeg-1-09-15-du-22-safar-1430-18-fevrier-2009-portant-promulgation-de-la-loi-ndeg-09-08 (read 2026-12-05)
- CNDP, the law page and French text: https://www.cndp.ma/loi-09-08/ and https://www.cndp.ma/wp-content/uploads/2023/11/Loi-09-08-Fr.pdf (read 2026-12-05)
- Bulletin Officiel (SGG) record: https://bdj.mmsp.gov.ma/Ar/Document/8974-Dahir.aspx (not read in this pass)
