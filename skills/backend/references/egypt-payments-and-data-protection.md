# Egypt: payments and personal data, for engineers

Two legal and provider realities change what you build in Egypt: the Personal Data Protection Law now has enforceable executive regulations with a compliance deadline, and payments move through a small set of local rails with their own flows. Both sections record what was read and where, and mark what was not verified here.

## Contents

- Personal data: what changed and when
- What the regulations require you to build
- Payments: the local rails
- Integration rules that do not depend on the provider
- What is not verified here

## Personal data: what changed and when

- Law No. 151 of 2020 (PDPL) is the Egyptian personal data protection law.
- Its Executive Regulations were issued by Minister of Communications and Information Technology Decree No. 816 of 2025, published in the Official Gazette, and entered into force the day after publication in November 2025.
- The PDPL gave a one-year window from the regulations to bring processing into compliance, reported by both sources below as a deadline of 1 November 2026. That date has passed, so the obligations are enforceable now rather than upcoming: treat this as a compliance gap to close, not a project to schedule.
- A Personal Data Protection Centre is the supervisory authority.

Sources read on 2026-12-05: a Legal 500 article dated 15 January 2026 and a Baker McKenzie client alert dated 12 January 2026, both describing the same decree and the same deadline. The Official Gazette text itself was not read here, so treat the details as law-firm reporting, not as a statutory quotation.

## What the regulations require you to build

Engineering work, not paperwork:

| Obligation | What it means in code |
|---|---|
| Lawful basis and consent | A consent record per purpose, with timestamp, version of the notice shown, and the surface it was given on. Withdrawal must be as easy as giving it. |
| Data map and retention | Every table that holds personal data has an owner, a purpose, and a retention rule enforced by a job, not by a wiki page. |
| Subject rights | Access, correction and erasure need a real path: a query by subject id that returns everything, and a deletion that reaches backups on a stated schedule. |
| Breach notification | A timeline exists in the law; build the detection and the record now, because you cannot assemble the facts after the incident. Confirm the exact hours from the regulations. |
| Data protection officer and registration | The regulations add registration duties for controllers and processors, including for entities outside Egypt acting on Egyptian data. Check which apply to your entity with counsel. |
| Transfers abroad | Cross-border transfer sits behind a licence or permit regime; a US-region database is a decision with a legal step attached, not only a latency decision. |
| Processor agreements | Every vendor touching personal data needs a contract and a documented instruction scope. Log which vendor sees which field. |

Design consequences: encrypt at rest and in transit, minimize fields at the schema level (do not store what no feature reads), separate identifiers from attributes where you can, and keep an audit trail of who accessed what. None of that is optional once erasure and access requests are enforceable.

## Payments: the local rails

| Rail | What it is | Integration shape |
|---|---|---|
| InstaPay / Instant Payment Network (IPN) | The Central Bank of Egypt's national instant payment network, launched 22 March 2022, linking all banks: instant transfers to accounts, Meeza cards and mobile wallets, plus requests, balance inquiry and bill payment (source: CBE page, last updated 2 February 2025) | Bank-side or provider-mediated; you receive a payment reference and reconcile against it |
| Paymob | Card and wallet gateway. Its Intention API creates an intention server-side with a secret key, returns a Paymob order id, and the transaction arrives in a callback (source: developers.paymob.com, page last updated 15 October 2026) | Server creates the intention, client completes the UI, server verifies the callback and correlates by order id |
| Fawry | Bill and card payment network with a merchant code model; the FawryPay charge API takes a merchant code and customer details, with a staging host for testing (source: FawryPay integration documentation) | Server-side charge call, redirect or reference for the customer, then a server-verified result |

Fees, settlement timing and contract terms are commercial and were not read here. Get them from the provider agreement, not from a blog post.

## Integration rules that do not depend on the provider

1. Amounts are computed server-side from your own cart. A client-supplied amount is a bug, not a convenience.
2. Send an idempotency key per attempt and store the provider reference. Retrying a charge without one charges twice.
3. Verify callbacks: check the signature or shared secret, and never mark an order paid from a client redirect alone.
4. Reconcile daily: pull the provider's settlement file and compare against your own ledger. Webhooks get lost; the file is the truth.
5. Store money in minor units as integers, with the currency, and never in a float.
6. Handle partial refunds explicitly: refund is a state machine with its own webhook, not a delete.
7. Log every provider request and response with the correlation id, redacting card data and personal identifiers.
8. Test against the provider's staging environment with the failure cases, not only the happy path: declined, timeout, duplicate callback, refund after settlement.

## What is not verified here

- The exact breach notification window in hours, and the fine schedule. Read the regulations or ask counsel.
- Whether your specific processing needs a licence, a permit, or only registration.
- Current provider fees, settlement cycles and onboarding requirements.
- Whether InstaPay offers direct merchant acceptance for your use case, or only through a bank or an aggregator.

Every row above with a date belongs in `CLAIMS.md` and gets re-read on its re-check date.
