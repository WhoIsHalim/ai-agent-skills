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

**Scope: the 57 member states of the Organisation of Islamic Cooperation.** That list contains every Arab League state, so it is the widest reading of "Arab and Islamic countries" and the one this pack uses. Every country on it appears below, including the ones with no file, so a partial pack cannot be mistaken for full coverage.

**Coverage on 2026-12-06: 0 verified, 57 partial, 0 not yet covered, of 57. Every country in scope has a file; none is fully verified yet.**

Status legend:

- **verified** - every legal fact in the file is read from an official source and no open items are left in it.
- **partial** - the file exists, some facts are verified from official sources, and the open items are listed inside the file. Partial is not coverage.
- **not yet covered** - no file yet.

| Region | Country | Status | File |
|---|---|---|---|
| Gulf and Arabian Peninsula | Bahrain | partial | `bahrain/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | Kuwait | partial | `kuwait/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | Oman | partial | `oman/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | Qatar | partial | `qatar/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | Saudi Arabia | partial | `saudi/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | United Arab Emirates | partial | `uae/data-protection-and-payments.md` |
| Gulf and Arabian Peninsula | Yemen | partial (no statute found; search trail documented) | `yemen/data-protection-and-payments.md` |
| Levant and Iraq | Iraq | partial (no statute found; search trail documented) | `iraq/data-protection-and-payments.md` |
| Levant and Iraq | Jordan | partial | `jordan/data-protection-and-payments.md` |
| Levant and Iraq | Lebanon | partial | `lebanon/data-protection-and-payments.md` |
| Levant and Iraq | Palestine | partial | `palestine/data-protection-and-payments.md` |
| Levant and Iraq | Syria | partial | `syria/data-protection-and-payments.md` |
| North Africa | Algeria | partial | `algeria/data-protection-and-payments.md` |
| North Africa | Egypt | partial (regulator and law number from official source; regulations not yet read) | `egypt/data-protection-and-payments.md` |
| North Africa | Libya | partial (no statute found; draft in progress) | `libya/data-protection-and-payments.md` |
| North Africa | Morocco | partial | `morocco/data-protection-and-payments.md` |
| North Africa | Sudan | partial (no statute found; search trail documented) | `sudan/data-protection-and-payments.md` |
| North Africa | Tunisia | partial | `tunisia/data-protection-and-payments.md` |
| Horn of Africa | Comoros | partial | `comoros/data-protection-and-payments.md` |
| Horn of Africa | Djibouti | partial (digital code seen, chapter unread) | `djibouti/data-protection-and-payments.md` |
| Horn of Africa | Somalia | partial | `somalia/data-protection-and-payments.md` |
| West and Central Africa | Benin | partial | `benin/data-protection-and-payments.md` |
| West and Central Africa | Burkina Faso | partial | `burkina-faso/data-protection-and-payments.md` |
| West and Central Africa | Cameroon | partial | `cameroon/data-protection-and-payments.md` |
| West and Central Africa | Chad | partial | `chad/data-protection-and-payments.md` |
| West and Central Africa | Cote d'Ivoire | partial | `cote-divoire/data-protection-and-payments.md` |
| West and Central Africa | Gabon | partial | `gabon/data-protection-and-payments.md` |
| West and Central Africa | Gambia | partial | `gambia/data-protection-and-payments.md` |
| West and Central Africa | Guinea | partial | `guinea/data-protection-and-payments.md` |
| West and Central Africa | Guinea-Bissau | partial | `guinea-bissau/data-protection-and-payments.md` |
| West and Central Africa | Mali | partial | `mali/data-protection-and-payments.md` |
| West and Central Africa | Mauritania | partial | `mauritania/data-protection-and-payments.md` |
| West and Central Africa | Niger | partial | `niger/data-protection-and-payments.md` |
| West and Central Africa | Nigeria | partial | `nigeria/data-protection-and-payments.md` |
| West and Central Africa | Senegal | partial | `senegal/data-protection-and-payments.md` |
| West and Central Africa | Sierra Leone | partial | `sierra-leone/data-protection-and-payments.md` |
| West and Central Africa | Togo | partial | `togo/data-protection-and-payments.md` |
| East and Southern Africa | Mozambique | partial | `mozambique/data-protection-and-payments.md` |
| East and Southern Africa | Uganda | partial | `uganda/data-protection-and-payments.md` |
| Iran and Central Asia | Afghanistan | partial | `afghanistan/data-protection-and-payments.md` |
| Iran and Central Asia | Iran | partial | `iran/data-protection-and-payments.md` |
| Iran and Central Asia | Kazakhstan | partial | `kazakhstan/data-protection-and-payments.md` |
| Iran and Central Asia | Kyrgyzstan | partial | `kyrgyzstan/data-protection-and-payments.md` |
| Iran and Central Asia | Tajikistan | partial | `tajikistan/data-protection-and-payments.md` |
| Iran and Central Asia | Turkmenistan | partial | `turkmenistan/data-protection-and-payments.md` |
| Iran and Central Asia | Uzbekistan | partial | `uzbekistan/data-protection-and-payments.md` |
| South Asia | Bangladesh | partial | `bangladesh/data-protection-and-payments.md` |
| South Asia | Maldives | partial | `maldives/data-protection-and-payments.md` |
| South Asia | Pakistan | partial | `pakistan/data-protection-and-payments.md` |
| Southeast Asia | Brunei | partial | `brunei/data-protection-and-payments.md` |
| Southeast Asia | Indonesia | partial | `indonesia/data-protection-and-payments.md` |
| Southeast Asia | Malaysia | partial | `malaysia/data-protection-and-payments.md` |
| Caucasus and Europe | Albania | partial | `albania/data-protection-and-payments.md` |
| Caucasus and Europe | Azerbaijan | partial | `azerbaijan/data-protection-and-payments.md` |
| Caucasus and Europe | Turkey | partial | `turkey/data-protection-and-payments.md` |
| South America | Guyana | partial | `guyana/data-protection-and-payments.md` |
| South America | Suriname | partial | `suriname/data-protection-and-payments.md` |

The older Egypt note inside the backend skill is kept for its payments detail; the regional Egypt file supersedes it for the law and the regulator.

## Language and script

The Arabic script and RTL rules are shared across these markets and live in one place: `skills/web-design/references/rtl-and-arabic-typography.md`. Country files point at it instead of repeating it. Voice and dialect guidance is in `skills/content-creation/references/arabic-dialect-and-voice.md`.

## How to add a country

1. Copy `_template.md` into `regional/<country>/data-protection-and-payments.md`.
2. Fill only what you can read from an official source, and mark the rest `[not verified]`.
3. Add the CLAIMS.md rows, including the re-check date.
4. Add the row to the matrix above with the honest status.
