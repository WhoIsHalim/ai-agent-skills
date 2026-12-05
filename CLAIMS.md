# Claims register

Every number, version, price, limit or "current state" statement in this repo that can go stale belongs here with its source and a re-check date. The register is what keeps the repo honest a year after it was written: a claim without a row is a claim nobody maintains.

## How it works

- A claim gets a row when it is written, not when someone remembers.
- `scripts/check_skills.py` fails if a reference file contains a month-year statement and its path is not registered here.
- `scripts/check_claims.py` fails when a re-check date passes, and with `--urls` it also reports sources that no longer answer.
- Refresh a row by re-reading the source, updating `Checked` and `Re-check by`, and bumping the skill's `last_verified` in its frontmatter.

## Register

| Claim | Where | Source | Checked | Re-check by | Status |
|---|---|---|---|---|---|
| Component, UI and animation library status and release dates, including the "newly available" notes | `skills/web-design/references/component-and-ui-libraries.md` | Each project's own site and npm page, linked inline in the file | 2026-12-05 | 2027-03-05 | current at write time, volatile |
| OWASP Top 10:2025 categories, including A03 supply chain and A10 exceptional conditions | `skills/cybersecurity/references/` | owasp.org Top 10 project | 2026-12-05 | 2027-06-05 | current at write time |
| Password hashing parameters: Argon2id 19 MiB, t=2, p=1; PBKDF2-HMAC-SHA256 600,000 | `skills/backend/references/` | OWASP Password Storage Cheat Sheet | 2026-12-05 | 2027-06-05 | current at write time |
| Core Web Vitals thresholds: LCP 2.5 s, INP 200 ms, CLS 0.1 | `skills/web-design/references/` | web.dev vitals documentation | 2026-12-05 | 2027-06-05 | current at write time |
| WCAG 2.5.8 target size 24 px, 2.5.5 enhanced 44 px | `skills/web-design/references/` | W3C WCAG 2.2 | 2026-12-05 | 2027-06-05 | current at write time |
| Problem details format RFC 9457, which replaced RFC 7807 | `skills/backend/references/api-design.md` | IETF RFC 9457 | 2026-12-05 | 2028-12-05 | stable standard |
| Connection pooler comparison: PgBouncer, PgCat, PgDog | `skills/backend/references/database-at-scale.md` | Each project's documentation and published engineering write-ups | 2026-12-05 | 2027-06-05 | current at write time, volatile |
| Python task queue comparison: Celery, Dramatiq, RQ, arq, Taskiq | `skills/backend/references/` | Each project's documentation | 2026-12-05 | 2027-06-05 | current at write time, volatile |
| Load testing tool comparison: k6, Vegeta, Locust, Gatling | `skills/testing-qa/references/` | Each project's documentation | 2026-12-05 | 2027-06-05 | current at write time, volatile |
| Scanning tool choices: Semgrep, Bandit, Trivy and pipeline wiring | `skills/cybersecurity/references/` | Each project's documentation | 2026-12-05 | 2027-06-05 | current at write time, volatile |
| Mobile store review and release mechanics, framework version support | `skills/mobile/references/` | Apple App Store Review Guidelines and Google Play policy pages | 2026-12-05 | 2027-03-05 | current at write time, volatile |
| Benchmark comparison with public skill repos: stars, skill counts, structure of inspected folders | `benchmarks/data.json`, `benchmarks/README.md` | GitHub REST API and raw file reads, URLs recorded per row in `data.json` | 2026-12-05 | 2027-03-05 | current at write time, volatile |
| Egypt PDPL 151/2020 with Executive Regulations (MCIT Decree 816 of 2025): in force November 2025, compliance deadline 1 November 2026 | `skills/backend/references/egypt-payments-and-data-protection.md` | Legal 500 article 2026-01-15 and Baker McKenzie alert 2026-01-12, both read 2026-12-05; Official Gazette text not read | 2026-12-05 | 2027-03-05 | law-firm reporting; the 1 Nov 2026 compliance deadline has passed, so the next check is enforcement practice, not the date |
| InstaPay / Instant Payment Network: national network launched 2022-03-22, services and scope | `skills/backend/references/egypt-payments-and-data-protection.md` | Central Bank of Egypt page, last updated 2025-02-02 | 2026-12-05 | 2027-03-05 | current at write time |
| Paymob Intention API: server-side intention, secret key, order id, callback correlation | `skills/backend/references/egypt-payments-and-data-protection.md` | developers.paymob.com API reference, page dated 2026-10-15 | 2026-12-05 | 2027-03-05 | current at write time, volatile |
| FawryPay charge API: merchant code model, 3DS charge endpoint, staging host | `skills/backend/references/egypt-payments-and-data-protection.md` | FawryPay integration documentation | 2026-12-05 | 2027-03-05 | current at write time, volatile |
| Jordan Personal Data Protection Law No. 24 of 2023: identity, six-month commencement after gazette publication, applies to prior-collected data, MODEE plus Personal Data Protection Council plus a Ministry Unit, prior-consent default with listed exceptions, sensitive-data definition | `regional/jordan/data-protection-and-payments.md` | MODEE official English translation, read 2026-12-05 | 2026-12-05 | 2027-06-05 | law verified; gazette date and bylaws open |
| Jordan: gazette date, bylaws and instructions, breach deadline, transfer rules, penalties | `regional/jordan/data-protection-and-payments.md` | not verified; read the Official Gazette and MODEE's legislation list | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Palestine Law by Decree No. 24 of 2026 on Personal Data Protection: identity, Official Gazette issue 243, issued 12 October 2026, in force 26 November 2026, issued by the President, status in force | `regional/palestine/data-protection-and-payments.md` | mjr.ogb.gov.ps decree record 34401, read 2026-12-05 | 2026-12-05 | 2027-06-05 | gazette record verified; text not read |
| Palestine: operative articles, supervisory body, penalties, relationship to the 2019 decision, payments | `regional/palestine/data-protection-and-payments.md` | not verified; read the full text from the gazette record | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Lebanon Law No. 81 of 2018 on Electronic Transactions and Personal Data: identity, three-month commencement after gazette publication, scope and Article 3 relationship to other laws | `regional/lebanon/data-protection-and-payments.md` | OMSAR page and the Central Bank of Lebanon copy of the law, both read 2026-12-05 | 2026-12-05 | 2027-06-05 | identity and commencement verified; chapter detail open |
| Lebanon: gazette date, personal-data chapter detail, supervisory authority, penalties | `regional/lebanon/data-protection-and-payments.md` | not verified; read a clean copy of the law | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Kuwait Data Privacy Protection Regulation: Decision 26/2024 issued 7 February 2024, board approval 5 December 2023, repealing Decision 42/2021 of 1 April 2021, effective on publication | `regional/kuwait/data-protection-and-payments.md` | citra.gov.kw decisions page, Arabic, read 2026-12-05 | 2026-12-05 | 2027-06-05 | decision verified; regulation content and gazette date open |
| Kuwait: regulation articles, gazette date, scope, payments | `regional/kuwait/data-protection-and-payments.md` | not verified; read the regulation text attached to Decision 26/2024 and the gazette | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Oman Personal Data Protection Law, Royal Decree 6/2022: identity, gazette issue 1429, one-year commencement rule, MTCIT as regulator, OMR 2,000 administrative fine cap | `regional/oman/data-protection-and-payments.md` | MTCIT English decree text and mtcit.gov.om legislation page, both read 2026-12-05 | 2026-12-05 | 2027-06-05 | verified from the decree; gazette calendar date open |
| Oman: gazette date, executive regulation and implementing decisions, breach deadline, transfer rules | `regional/oman/data-protection-and-payments.md` | not verified; read the Official Gazette and MTCIT's legislation library | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Qatar Law No. 13 of 2016 on Protecting Personal Data Privacy: identity, and NCSA as the body publishing the privacy library | `regional/qatar/data-protection-and-payments.md` | almeezan.qa law page and assurance.ncsa.gov.qa/en/library/privacy, both read 2026-12-05 | 2026-12-05 | 2027-06-05 | identity verified, dates not |
| Qatar: issuance and commencement dates, penalties, transfer rules | `regional/qatar/data-protection-and-payments.md` | not verified; read the Al Meezan promulgation clause and the NCSA PDPPL booklet | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Bahrain Law No. 30 of 2018: identity, signed 21 July 2018, PDPA as administrator, commencement one year after gazette publication | `regional/bahrain/data-protection-and-payments.md` | pdp.gov.bh/en/regulations.html and legalaffairs.gov.bh/Legislation/HTM/K3018, both read 2026-12-05 | 2026-12-05 | 2027-06-05 | wording verified, gazette date not |
| Bahrain: gazette publication date, PDPA Board resolutions, adequacy record contents | `regional/bahrain/data-protection-and-payments.md` | not verified; read the Official Gazette and the PDPA regulations page | 2026-12-05 | 2027-03-05 | unverified, tracked |
| UAE Federal Decree by Law No. 45 of 2021 on personal data protection: identity and issued date 20 September 2021 | `regional/uae/data-protection-and-payments.md` | uaelegislation.gov.ae/en/legislations/1972, read 2026-12-05 | 2026-12-05 | 2027-06-05 | law identity verified, operative detail not |
| UAE Executive Regulations: whether issued, and the supervising authority's name and powers | `regional/uae/data-protection-and-payments.md` | not verified; to be read from the official gazette or the authority's site | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Saudi PDPL: Royal Decree 19/m dated 1443/2/9, in force 14 September 2023, one-year grace to 14 September 2024 | `regional/saudi/data-protection-and-payments.md` | SDAIA guide for controllers and processors v1.0 December 2023, and SDAIA English law text, both read 2026-12-05 | 2026-12-05 | 2027-06-05 | verified from regulator publications |
| Saudi Implementing Regulations consolidated text and amendment history | `regional/saudi/data-protection-and-payments.md` | not verified; to be read from SDAIA | 2026-12-05 | 2027-03-05 | unverified, tracked |
| Model pricing, context limits and provider feature parity | `skills/data-ai/references/` | Each provider's pricing and model documentation | 2026-12-05 | 2027-03-05 | current at write time, very volatile |

## Retired claims

Rows move here when a claim is dropped from the repo. Keeping them stops the same stale fact from being reintroduced later.
