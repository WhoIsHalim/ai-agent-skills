---
id: yemen-data-protection-and-payments
type: reference
title: Yemen: data protection and payments
jurisdiction: YE
last_verified: 2026-12-05
license: MIT
version: 0.1.0
---

# Yemen: data protection and payments

Official sources, dated and linked. Anything I could not read is marked **not verified**. Not legal advice.

## What I looked for, and what I found

I did not find an enacted comprehensive data protection statute for Yemen in the sources I could read on 2026-12-05. As with Iraq, that describes my search, not the world.

| Fact | Status |
| --- | --- |
| A comprehensive data protection law in force | **not verified**; not found in the sources read |
| Existing rules that touch personal data, reported by civil-society research as scattered across other laws rather than a single statute | **not verified** (secondary research, not the instruments themselves) |
| Payment coverage | **not verified** |

## What to do before you build

1. Ask the Ministry of Legal Affairs and the Official Gazette for any data protection instrument, including recent ones. Yemen's institutional split means the answer may depend on which authority you are dealing with.
2. Check the sectoral regulator for your sector, particularly telecommunications and banking.
3. Record the answer with a date in your own file. This page has a short shelf life.

## Engineering notes that hold regardless

- Scattered rules mean the obligations you can actually be held to may come from a telecoms or banking instrument rather than a privacy law. Map which regulator covers your product before mapping privacy duties.
- Data localisation and retention are the two questions most likely to be answered by a sectoral rule. Ask them explicitly.
- Build for Arabic-first interfaces and keep the RTL work at the component level, as with every market in this pack.

## Payments

Yemeni payment coverage is **not verified**. Sanctions and correspondent-banking exposure come before integration design: check the current position for your entity and your processors, then licensed providers, currency handling and settlement. Treat any pre-conflict integration note as unusable.

## Open questions to close in the next pass

1. Whether any data protection instrument is in force, from the Official Gazette.
2. Which authority issues and enforces it.
3. Sectoral rules in telecoms and banking.
4. Sanctions position and any lawful payment route.

## Sources

- Research on Yemeni laws governing personal data collection (civil society, orientation only): https://hemaiahcenter.org/en/the-yemeni-laws-governing-collection-of-personal-data/ (seen 2026-12-05, not relied on as law)
- Yemeni Ministry of Justice legal journal index: https://almjalh.moj.gov.ye/ResstudD/19 (seen 2026-12-05, not read)
