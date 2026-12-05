---
id: palestine-data-protection-and-payments
type: reference
title: Palestine: data protection and payments
jurisdiction: PS
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Palestine: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## This one is new, and most material predates it

Palestine's data protection law was issued in October 2026 and came into force in November 2026. Anything written before that describes the situation without it.

| Fact | Status | Source |
| --- | --- | --- |
| The instrument is **Law by Decree No. 24 of 2026 on Personal Data Protection** (قرار بقانون رقم 24 لسنة 2026م بشأن حماية البيانات الشخصية) | verified | Official Gazette portal (mjr.ogb.gov.ps), decree record, read 2026-12-05 |
| Published in **Official Gazette issue No. 243** | verified | same record |
| **Issued 12 October 2026** | verified | same record, field تاريخ الاصدار |
| **In force from 26 November 2026** | verified | same record, field تاريخ سريان التشريع |
| Its recorded status is **in force** (ساري) | verified | same record |
| Issued by the **President of the State of Palestine** | verified | same record, field إقرار التشريع |
| Classified under services, sub-classified under communications | verified | same record |
| The operative articles: lawful bases, data-subject rights, breach duty, transfers, supervisory body, penalties | **not verified** | the record's full-text PDF was not read in this pass |
| Whether an earlier instrument (a 2019 Council of Ministers decision on citizens' personal data appears in the same portal) is repealed or still operates alongside | **not verified** | read both texts |
| Payment coverage | **not verified** | see below |

Because the law is weeks old, there is almost no secondary material, and what exists will be guessing. The only safe sources are the gazette record and the full text.

## Engineering notes

- If your product launched in Palestine before 26 November 2026, the compliance question changed on that date. Treat the launch date and the commencement date as two separate facts in your documentation.
- Build the data inventory now rather than waiting for guidance. A new law's first enforcement wave is usually about whether you can answer basic questions: what you hold, why, where it goes, and how long you keep it.
- Arabic is the controlling language. Privacy notices and consent screens written only in English will not match the text you are trying to comply with.
- Watch for the supervisory body's identity in the full text before assigning an owner internally. The gazette record does not name it in the fields read here.

## Payments

Palestinian payment coverage is **not verified** in this file. Before building a checkout: check the Palestine Monetary Authority's licensed banks and payment providers, whether ILS or USD settlement is the practical default, 3-D Secure, refunds, and whether a foreign merchant entity can acquire locally at all. Do not assume a Jordanian or Israeli integration covers Palestinian customers.

## Open questions to close in the next pass

1. The full text: scope, lawful bases, rights, breach deadline and recipient, transfers, supervisory body, penalties.
2. Relationship to the 2019 Council of Ministers decision on personal data.
3. Whether sectoral regulators (communications, banking) have issued their own rules under the law.
4. Licensed payment providers and currency handling.

## Sources

- Official Gazette portal, Law by Decree No. 24 of 2026 on Personal Data Protection, record page: https://mjr.ogb.gov.ps/Decrees/Details/34401 (read 2026-12-05)
- Official Gazette portal, 2019 Council of Ministers decision on citizens' personal data (seen in search results, not read): https://mjr.ogb.gov.ps/Decrees/Details/29353
