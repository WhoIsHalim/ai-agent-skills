# Regional references

Engineering notes for building in Arab and Islamic markets: the data protection law that applies, the payment rails people actually use, and the language and script rules that change the interface. One folder per country, one file per country, so a stale fact can be fixed without touching anything else.

## Source rules

1. **Law facts come from the official source**: the gazette, the regulator, or the ministry that issued the text. A law firm summary is useful for orientation and is labelled as such, never quoted as the law.
2. **Every fact carries its status**: `[verified: <source>, read <date>]` or `[not verified]`. A file with more `[not verified]` lines than verified ones is a draft, and says so at the top.
3. **Payments facts come from the provider's own documentation**, and fees and settlement terms come from the contract, not from a page.
4. **Re-check dates live in `CLAIMS.md`**, one row per country file. The register is what makes this folder maintainable a year from now.
5. **No legal advice.** These files describe what the text says and what an engineering team has to build. Whether a specific processing is lawful is a question for counsel.

## Structure

```
regional/
  README.md                  this index
  _template.md               the file every country follows
  <country>/
    data-protection-and-payments.md
    rtl-and-language.md      only where the country has a language rule worth its own file
```

## Country matrix

Status legend: **verified** means the core legal facts are read from official sources; **skeleton** means the file exists with sources listed and gaps marked; **to do** means no file yet.

| Region | Country | Status | File |
|---|---|---|---|
| Gulf | United Arab Emirates | skeleton | `uae/data-protection-and-payments.md` |
| Gulf | Saudi Arabia | verified (law dates and regulator) | `saudi/data-protection-and-payments.md` |
| Gulf | Qatar | verified (law identity and regulator), dates open | `qatar/data-protection-and-payments.md` |
| Gulf | Bahrain | verified (law identity, signing date, commencement rule) | `bahrain/data-protection-and-payments.md` |
| Gulf | Oman | verified (decree, gazette issue, regulator, one-year commencement rule) | `oman/data-protection-and-payments.md` |
| Gulf | Kuwait | to do | |
| Levant and Iraq | Jordan, Lebanon, Iraq, Syria, Palestine | to do | |
| North Africa | Egypt | draft, law-firm sourced | `skills/backend/references/egypt-payments-and-data-protection.md` |
| North Africa | Morocco, Algeria, Tunisia, Libya, Sudan | to do | |
| Non-Arab | Turkey, Pakistan, Indonesia, Malaysia, Nigeria | to do | |

Egypt currently lives inside the backend skill because it was written for that skill's audience. It moves here when its facts are re-read from official sources.

## Language and script

The Arabic script and RTL rules are shared across these markets and live in one place: `skills/web-design/references/rtl-and-arabic-typography.md`. Country files point at it instead of repeating it. Voice and dialect guidance is in `skills/content-creation/references/arabic-dialect-and-voice.md`.

## How to add a country

1. Copy `_template.md` into `regional/<country>/data-protection-and-payments.md`.
2. Fill only what you can read from an official source, and mark the rest `[not verified]`.
3. Add the CLAIMS.md rows, including the re-check date.
4. Add the row to the matrix above with the honest status.
