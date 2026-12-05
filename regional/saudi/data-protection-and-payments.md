# Saudi Arabia: data protection and payments

Status: **verified for the core legal facts** (law identity, dates in force, grace period, competent authority), read from SDAIA's own publications. Payment rails are not verified in this pass.

## Data protection

| Fact | Value | Source |
|---|---|---|
| Law name | Personal Data Protection Law (PDPL) | [verified: SDAIA English text, sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf, read 2026-12-05] |
| Issuing instrument | Royal Decree No. 19/m, dated 1443/2/9 | [verified: SDAIA "Guide to the Saudi Personal Data Protection Law for Controllers and Processors", version 1.0, December 2023, read 2026-12-05] |
| In force | 14 September 2023 | [verified: same SDAIA guide, read 2026-12-05] |
| Compliance grace period | One year from the effective date, so 14 September 2024 | [verified: same SDAIA guide, read 2026-12-05] |
| Competent authority | SDAIA (Saudi Data and AI Authority) | [verified: the guide refers to the Competent Authority and is published by SDAIA, read 2026-12-05] |
| Implementing Regulations | The law's Article 1 defines "Regulations" as the Implementing Regulations of the Law, so the operative detail sits there | [verified that the law defers to them: official text Article 1, read 2026-12-05] [not verified: the current consolidated text and its amendment history] |

Because the grace period ended on 14 September 2024, the obligations are enforceable now rather than upcoming.

### Engineering consequences

The obligations follow the same shape as other comprehensive data protection laws: lawful basis and consent, purpose limitation and minimisation, retention limits, security measures, subject rights, breach handling, transfer rules and a governance role. This file records the law's identity and dates; it does not yet summarise article-by-article duties, and it should not be used as if it did. Read the SDAIA guide for controllers and processors before designing against it.

## Payment rails

Not verified in this pass. Verify against official documentation before designing: the national card scheme, the interbank transfer system, the bill payment network, and licensed wallet providers. Fees and settlement come from the provider agreement.

## Integration rules that do not depend on the rail

Same six rules as every country in this folder: server-side amounts, idempotency keys, verified callbacks, daily reconciliation, integer minor units, refunds as a state machine.

## Not verified

- The consolidated Implementing Regulations and any amendments since the version read.
- Registration duties, DPO requirements and the filing process with SDAIA.
- Breach notification window.
- Cross-border transfer conditions.
- Penalty schedule.
- All payment rail specifics.

## Re-check

The `CLAIMS.md` rows for this file cover the law identity, the dates in force and the grace period, each with its own re-check date.
