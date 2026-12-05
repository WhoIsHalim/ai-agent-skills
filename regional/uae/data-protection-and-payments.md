# United Arab Emirates: data protection and payments

Status: **skeleton**. The law itself was read from the official legislation portal. Its effective date, the status of its Executive Regulations, and the free-zone regimes were not verified in this pass, and are listed at the end rather than guessed.

## Data protection

| Fact | Value | Source |
|---|---|---|
| Law name and number | Federal Decree by Law No. (45) of 2021 Concerning the Protection of Personal Data | [verified: uaelegislation.gov.ae/en/legislations/1972, read 2026-12-05] |
| Issued date | 20 September 2021 | [verified: same page, read 2026-12-05] |
| In force date | [not verified] | the portal page lists an effective date field; the value was not read in this pass |
| Executive Regulations | The law repeatedly refers to "the Executive Regulations of this Decree by Law" as the instrument that sets detailed controls, including additional processing controls and DPO duties. Whether they have been issued, and when, was not verified. | [verified that the law defers to them: official text, read 2026-12-05] [not verified: their issuance status] |
| Regulator | The law refers to a "Bureau" and to the Data Protection Officer acting as the link between controller or processor and that Bureau. The current name and powers of the supervising body were not verified. | [not verified] |
| Free zones | DIFC, ADGM and DHCC operate separate data protection regimes alongside the federal law. | [not verified in this pass] |

### Engineering consequences that follow from the text itself

- The law requires personal data to be limited to what the purpose needs, kept accurate, protected with technical and organisational measures, and not retained after the purpose is exhausted, with anonymisation offered as the path for longer retention. Build retention jobs and anonymisation, not just deletion.
- Data subjects have an erasure right with stated grounds, including withdrawal of consent and unlawful processing. An erasure request path has to reach backups on a schedule you can state.
- Security measures named in the text include encryption, pseudonymisation, continuous confidentiality and the ability to restore access after failure. Those map to encryption at rest and in transit, key management, and a tested restore.
- A Data Protection Officer role exists in the law, with duties that include risk assessment and acting as the link to the Bureau. Decide early whether the role is internal or external.

## Payment rails

Not verified in this pass. The rails to verify against their own documentation: card acquiring through a licensed acquirer, the national instant payment scheme, bank transfers, and wallet providers. Fees, settlement timing and onboarding requirements come from the provider agreement.

## Integration rules that do not depend on the rail

1. Amounts computed server-side; a client-supplied amount is a bug.
2. Idempotency key per attempt, provider reference stored.
3. Callbacks verified by signature or shared secret; a redirect never marks an order paid.
4. Daily reconciliation against the provider's settlement file.
5. Money in minor units as integers with a currency code.
6. Refunds modelled as a state machine, not a delete.

## Not verified

- Effective date of the law and the current status of the Executive Regulations.
- Name, powers and filing procedures of the supervising authority.
- Whether a local representative is required for a foreign controller.
- Breach notification window and penalty schedule.
- Free-zone regime differences (DIFC, ADGM, DHCC).
- All payment rail specifics.

## Re-check

Two `CLAIMS.md` rows cover this file: the law identity and issued date, and the Executive Regulations status. Both fall due on the dates recorded there.
