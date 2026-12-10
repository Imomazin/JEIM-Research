# Direction-specific governance codebook

Status: working instrument, version of 10 December 2026. Single coder. Not yet applied by an independent coder.

## Unit of coding

One published document, coded once for each flow direction it governs. A document that governs only one direction is coded "Outside scope" for the other. A document whose product sends no data to the manufacturer is coded "No flow" for the source-to-manufacturer direction.

## Directions

- **SRC>MFR** (source to manufacturer). Operational data generated at the user's asset and received by the manufacturer acting as data holder, together with the manufacturer's onward transfers and derivatives. Protected party: the user as originating source.
- **MFR>USR** (manufacturer to user and user-designated recipients). Data held by the manufacturer made available to the user or a third party at the user's request, together with the recipient's onward transfers and derivatives. Protected party: the manufacturer.

Direction of data is coded separately from the direction of payment, of contractual obligation, of decision authority and of enforcement rights. A clause binding the user can protect the manufacturer and the reverse.

## Dimensions

| Code | Dimension | Question asked of the document, for the given direction |
|---|---|---|
| PUR | Purpose limitation | Is the recipient limited to stated purposes? |
| DER | Derived data and model use | Is creation, use or sale of derived data, aggregates or trained models by the recipient restricted? |
| ONW | Onward transfer and flow-down | Must further recipients be bound, and how far down? |
| VER | Verification | Does the protected party hold an audit, record, log or reporting right over the recipient? |
| ENF | Enforcement remedy | Is there a remedy specific to the obligation (deletion of derivatives, termination, indemnity, revocation)? Statutory complaint alone counts as Qualified |
| PTM | Post-termination | Are retention, deletion or survival of rights limited in favour of the protected party? |
| COM | Commercial position | Is the recipient barred from using data against the protected party's commercial position (competing products, economic insights)? |

## Categories

| Category | Rule | Ordinal (main) | Ordinal (sensitivity) |
|---|---|---:|---:|
| Restrictive | Obligation stated in mandatory terms with a defined scope | 3 | 2 |
| Qualified | Obligation limited by best efforts, broad purpose lists, one tier only, or statutory route only | 2 | 1 |
| Silent | Document does not address the dimension | 1 | 0 |
| Permissive | Document expressly grants the recipient broad rights on the dimension | 0 | 0 |
| Outside scope | Document does not govern this direction | excluded | excluded |
| No flow | No data travel in this direction | excluded | excluded |

Silent is ranked above Permissive in the main ordering because silence leaves default law to apply (for example Data Act Art. 4(13) requires a contract before the data holder uses non-personal data), whereas an express grant displaces it. The sensitivity ordering treats them as equal.

## Decision rules and examples

- Purpose list containing "for any lawful purpose" or open-ended development including AI: Permissive (Kalmar data notice, own use).
- Purpose list with enumerated purposes that still include AI and product development: Qualified (Komatsu 4.5).
- Third parties bound to the same purposes and equivalent protections, one tier only: Qualified (Komatsu 4.8 with 4.9).
- Obligation on every further handler to accept terms no less strict with retained liability: Restrictive (Volvo Trucks 2.9).
- "Commercially reasonable efforts" to bind recipients: Qualified (Sandvik 13.1(c)).
- Audit right over the counterparty with notice period: Restrictive (Komatsu Art. 8; Sandvik cl. 23).
- Documentation on request without audit: Qualified (Volvo Trucks 2.6).
- Ambiguous example: a cloud provider processing "for their own account and under their own responsibility" (Kalmar) is coded Qualified for ONW in SRC>MFR because a purpose condition applies to third parties but processor terms are not stated.

## Evidence rules

All documents coded here are Level D (published terms or notices). A code describes how an arrangement is written. It does not establish execution, compliance, enforcement or harm. Absence findings ("Silent") rest on summarised readings of the source and must be confirmed by a full reading before publication.

## Comparison rule

For documents coded in both directions, each dimension is compared across directions: MFR stronger, equal, or SRC stronger, using the main ordering and then the sensitivity ordering. No aggregate index is computed.
