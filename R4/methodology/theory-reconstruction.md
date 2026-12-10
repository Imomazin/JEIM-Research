# Directional governance asymmetry: theory reconstruction

Working draft of 10 December 2026. Approved research direction (author decision of 10 December 2026). Claims are proportionate to Level D documentary evidence coded by a single coder. Every reference below is verified on Crossref unless marked otherwise.

## Central question

Why can governance arrangements within the same industrial relationship provide different levels of protection, verification and enforcement depending on the direction in which operational data, derived information and analytical outputs travel?

## Analytical dimensions kept separate

| Dimension | Example in a connected-equipment relationship |
|---|---|
| Direction of payment | User pays manufacturer for equipment and services |
| Direction of operational data | Sensor data travel from the user's asset to the manufacturer's servers |
| Direction of contractual obligation | Clauses bind the user, the manufacturer or third parties |
| Direction of decision authority | The party that drafts standard terms and can amend them |
| Direction of enforcement rights | The party that holds audit, revocation, deletion and termination rights |

The R3 manuscript already separated payment from data (Section 4.2). The reconstruction separates the remaining three and makes their alignment the explanatory variable.

## Constructs

- **Flow direction.** Coded relative to the party that holds the data infrastructure. SRC>MFR: from the originating source towards the data holder and onwards. MFR>USR: from the data holder to the user and user-designated recipients.
- **Direction-specific governance requirement.** A legitimate requirement (law, agreement, specified operational condition) that protects a named party for a flow in a named direction.
- **Direction-specific governance capacity.** The ability of the protected party, through all available mechanisms, to specify, propagate, verify and enforce that requirement for that direction. Decomposed into seven coded dimensions (PUR, DER, ONW, VER, ENF, PTM, COM; see directional codebook).
- **Drafting authority.** The right to set and amend the standard terms that govern the flow. Distinct from ownership and from bargaining power.
- **Observability.** Whether the protected party can observe use of the data at the recipient without the recipient's cooperation.
- **Downstream obligation attenuation.** Retained from R3: loss of practical effect of a source obligation at later stages through non-incorporation, unclear application to derivatives, unverifiability or unenforceability.
- **Direction-specific latent governance gap.** A legitimate requirement that is met for one direction and unmet, by positive evidence, for the opposite direction within the same relationship.

## Mechanism

Three conditions usually coincide in connected-equipment relationships. The data holder hosts the data (possession of copies and derivatives, which under incomplete contracts confers residual control: Grossman and Hart, 1986). The data holder drafts the standard terms (adhesion: Kessler, 1943; one-sided terms persist in competitive markets: Bebchuk and Posner, 2006; terms are rarely read: Bakos et al., 2014). The data holder observes use on its own systems while the source cannot observe the holder's downstream use (information asymmetry: Akerlof, 1970; Bergh et al., 2018).

When the three coincide, governance capacity becomes direction-specific. For flows away from the holder, the holder can specify uses precisely, propagate them through a single standard instrument, verify through audit, logs and technical protection measures and enforce through revocation or deletion of derivatives. For flows towards the holder and onwards, the source's requirements are written broadly or left silent, propagate by best efforts or not at all, cannot be verified because the source lacks observability and are enforceable mainly through statutory complaint. Attenuation is therefore not a function of tier distance alone. It depends on the direction of the flow relative to drafting authority and observability.

## Propositions (reconstructed)

The five R3 propositions are merged into one core proposition, three mechanism propositions and a set of boundary conditions. R3 P2 (contractual sufficiency) becomes a boundary condition of DP2. R3 P1 is reduced to a definition plus a direction-specific burden claim. R3 P3 is absorbed into DP1. R3 P4 becomes DP5. R3 P5 becomes DP3.

**DP1 (core).** Within the same relationship, obligations that protect the party holding drafting authority and the data infrastructure are more completely specified, propagated, verified and enforced along the flow than obligations that protect the originating source.

**DP2 (observability).** The directional asymmetry is larger for verification and enforcement than for specification, because verification requires observing use at the recipient. Contractual specification suffices for a direction only where the protected party can detect deviation and impose a sanction whose expected cost exceeds the gain from deviation.

**DP3 (transformation).** Derived information and trained models attenuate source-protective obligations more than holder-protective obligations, because the drafter defines rights in derivatives in its own favour and restricts the counterparty's derivatives.

**DP4 (dispersion and burden).** The number of requirement instances rises with recipients by definition. The testable claim is that the burden of maintaining source-protective obligations rises with recipients faster than the burden of maintaining holder-protective obligations, because the latter propagate through one standard flow-down instrument while the former require separate negotiation.

**DP5 (temporal).** After a change in data use, holder-protective terms adapt by unilateral amendment of standard terms, while source-protective terms require renegotiation. Temporal governance mismatch is therefore direction-specific.

### Boundary conditions

| Condition | Expected effect | Evidence so far |
|---|---|---|
| No data flow towards the holder | Asymmetry absent | Dürr: product data stored locally, not on remote servers; Dürr "is not the data owner" |
| Statute imposing duties in both directions | Asymmetry reduced for covered obligations | Bauer limits third-party use to what is agreed with the user, consistent with Data Act Art. 4(14) and 6 |
| Negotiated rather than standard terms | Asymmetry reduced where the source has countervailing power | No negotiated agreements in the sample |
| Shared rulebook with symmetric enforcement | Asymmetry reduced | Catena-X and IDSA rulebooks in register; not yet coded by direction |
| Technical enforcement under the source's control | Verification asymmetry reduced | Not yet observed |

## Current evidence by proposition

Nine documents coded (directional-coding.csv). Six are coded in both directions, giving 36 paired dimension comparisons.

| Proposition | Indicator | Observation | Classification |
|---|---|---|---|
| DP1 | Paired comparisons, main ordering | Manufacturer side stronger in 19, source side in 7, equal in 10; with Bauer and idealworks notices excluded, 17, 2 and 3 | Partially consistent; one contradictory document (Bauer) |
| DP2 | VER dimension | Source-side verification right found in 0 of 6 documents coded for SRC>MFR; manufacturer-side Restrictive in 3 of 8 (Komatsu, Sandvik, Caterpillar) | Consistent; absence rests on summarised readings |
| DP3 | DER dimension | Source side Permissive in 4 of 6 (Komatsu, ABB, Sandvik, Kalmar); manufacturer side Restrictive in 4 of 8 | Consistent |
| DP4 | ONW dimension; burden | Single flow-down instruments on the manufacturer side (Volvo Trucks 2.9, Caterpillar formal agreements, ABB 1.4); burden not observable in documents | Indeterminate for burden |
| DP5 | Version histories | No dated versions obtained (Komatsu URLs serve one version) | Indeterminate |

Consistency does not establish causality. All codes describe written terms, not implementation.

## Incremental explanatory value against competing theories

| Theory | What it predicts for these documents | What directional asymmetry adds | Observation that would favour the competitor |
|---|---|---|---|
| Incomplete contracts and property rights (Grossman and Hart, 1986; Hart and Moore, 1988) | Residual control follows asset ownership; contracts incomplete in general | For nonrival data held on the holder's systems, possession settles residual control over copies and derivatives in one direction; predicts which side of one contract is left incomplete | Incompleteness equally distributed across directions within contracts |
| Transaction cost economics (Williamson, 1991) | Safeguards scale with the hazards of the transaction | Same transaction and specificity, different safeguards by data direction | Safeguards differ across transactions but not across directions within one |
| Resource dependence (Emerson, 1962; Casciaro and Piskorski, 2005; Hillman et al., 2009; Pfeffer and Salancik, 1978, not yet verified) | The more powerful party obtains better terms on all dimensions | Asymmetry concentrated in observability-dependent dimensions (VER, DER) and reverses where data stay with the user regardless of power | Asymmetry equal across all dimensions and tracking firm size; persists where no data reach the holder. Current sample cannot separate the two because all documents are standard terms of large manufacturers |
| Information asymmetry and agency (Akerlof, 1970; Holmström, 1979; Eisenhardt, 1989; Bergh et al., 2018) | Monitoring problems where effort is unobservable | Locates the asymmetry in where data are processed and links it to drafting authority | Verification asymmetry unrelated to where data are hosted |
| Distributed usage control (Park and Sandhu, 2004; Pretschner et al., 2006; Zrenner et al., 2019) | Obligations enforceable after release on compatible infrastructure | The technology is direction-neutral but its deployment is not: technical protection measures protect the holder's outbound data (Komatsu 6.3; Volvo Trucks Annex 1.8(iii); Kalmar) | Usage control deployed to protect source data at the holder |
| Data governance frameworks (Abraham et al., 2019; Lis and Otto, 2021) | Decision rights within an organisation or ecosystem | Decision rights differ by direction within one relationship | Ecosystem-level rules eliminate directional differences |
| Multi-tier supply chain governance (Wilhelm et al., 2015; Tachizawa and Wong, 2014) | Requirements weaken with tier distance through double agency | Asymmetry already present at the first interface and differs by direction | Attenuation explained by tier count alone |
| Data Act law and economics and farm data studies (Kerber, 2022; Wiseman et al., 2019; Jakku et al., 2019) | Data holders retain de facto control; users distrust undisclosed use | Decomposes capacity into specification, propagation, verification and enforcement by direction and codes it at clause level across industrial manufacturers | These studies already provide the decomposition (not found) |

The paper does not claim that directional asymmetry is a newly discovered phenomenon. The claimed contribution is the explanation of why governance capacity differs by direction within one relationship, the decomposition that makes the difference measurable and the boundary conditions under which it disappears.

## Disconfirming observations

1. Documents in which source-protective verification rights exist, especially where data are hosted by the holder.
2. Negotiated agreements with symmetric verification and derivative terms.
3. Data-space arrangements that show no directional difference.
4. Bauer-type documents in which the source side is stronger, if they are common in a larger sample.
5. Directional differences that track firm size or market share and not hosting or drafting authority.

## Design implications

Study 2 should code the population of published Data Act data licences, data sharing agreements and pre-contractual notices of connected-equipment manufacturers, stratified by document type, sector and corporate group, with a second coder and an agreement statistic. Negotiated agreements and data-space rulebooks are needed as contrasting configurations. Implementation evidence (audit findings, disputes, regulatory decisions under Data Act Art. 37) is needed before any claim about outcomes.
