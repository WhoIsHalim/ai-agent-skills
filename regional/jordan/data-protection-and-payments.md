---
id: jordan-data-protection-and-payments
type: reference
title: Jordan: data protection and payments
jurisdiction: JO
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Jordan: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## The law, as far as it is verified

Source for everything in this table: the Ministry of Digital Economy and Entrepreneurship's official English translation of the law, read 2026-12-05.

| Fact | Status |
| --- | --- |
| The statute is the **Personal Data Protection Law No. 24 of 2023** | verified |
| It "shall enter into force six months after its publication in the Official Gazette" (Article 1) | verified (wording) |
| It applies to data even if collected or processed **before** the law came into force, and does not apply to natural persons processing their own data for personal purposes (Article 3) | verified |
| Regulator architecture: the **Ministry of Digital Economy and Entrepreneurship**, a **Personal Data Protection Council** formed under the law, and a regulatory **Unit** inside the Ministry competent for personal data protection | verified |
| Default basis for processing is **prior consent**, with statutory exceptions listed in the law (public-entity duties, preventive medicine and healthcare, vital interests, crime prevention, legal obligation or court ruling, entities supervised by the Central Bank of Jordan, scientific and historical research) | verified |
| "Sensitive personal data" is defined to include origin or ethnicity, political opinions or affiliations, religious beliefs, financial position, health, physical, mental or genetic status, biometric data, and criminal record, plus anything the Council designates | verified |
| The law contemplates **bylaws and instructions** to carry out several of its articles, and a **Data Protection Officer** role with duties set out in the law | verified |
| The Official Gazette publication date, and therefore the exact entry-into-force day | **not verified** |
| Which bylaws and instructions have actually been issued, and their content | **not verified** |
| Breach-notification deadline, transfer rules, registration or notification duties, penalties | **not verified** |

The structural point that matters for planning: this law was written to be operated through bylaws and instructions issued by the Ministry and the Council. A design that satisfies the law's face but ignores the instructions will drift as they are issued. Track them as an external dependency with an owner, not as a nice-to-have.

## Engineering notes

- Prior consent as the default basis means consent has to be a record: what was shown, when, what version, and when it was withdrawn. A boolean column will not survive an audit.
- The sensitive-data list is broad and includes financial position and criminal record. Classify fields at the schema level and gate logging on that classification, or your logs become the breach.
- Controllers must erase or hide data on request, and must publish their processing information on their website. Both are product surfaces, not back-office chores.
- Entities supervised by the Central Bank of Jordan have their own basis in the law, including transfers of data inside and outside the Kingdom as determined by the Central Bank. If you build for a bank or a payment company, that basis is the one to read first.

## Payments

Jordanian payment coverage is **not verified** in this file. Before building a checkout, check the Central Bank of Jordan's licensed payment-service providers, JOD settlement, 3-D Secure, refunds, and whether the wallet products commonly used locally are reachable through your processor or need a direct agreement.

## Open questions to close in the next pass

1. Gazette publication date and the exact entry-into-force day.
2. Bylaws and instructions issued so far, with dates.
3. Breach notification: deadline, recipient, format.
4. Cross-border transfer rules for controllers outside the Central Bank's perimeter.
5. Registration or notification duties with the Unit.
6. Penalties and enforcement practice.
7. Licensed payment providers and JOD requirements.

## Sources

- MODEE, Personal Data Protection Law No. 24 of 2023, official English translation: https://www.modee.gov.jo/EBV4.0/Root_Storage/EN/1/PDP_Law_-_English_Version-_officail_translation.pdf (read 2026-12-05)
- MODEE legislation list: https://www.modee.gov.jo/EN/List/The_law_regulations_and_instructions (not read in this pass)
