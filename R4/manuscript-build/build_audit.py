"""Build the Final Scientific Audit (final round). Usage: python build_audit.py OUTPUT.docx"""
import sys
from docgen import heading, new, para, table

d = new(landscape=True)
para(d, 'JEIM R4 Final Scientific Audit', bold=True)
para(d, 'Manuscript JEIM-05-2026-0889, fourth revision, final round. Audit completed 10 December 2026 against the clean and tracked manuscripts, the response to reviewers, the supplementary materials, the master research database, the reproducibility package and the blind human validation workbook. Three versions are compared: the interim R4 build (first R4 manuscript), the version scored 82 of 100 and the present version.')

heading(d, 'Comparison of the three versions')
table(d, ['Element', 'Interim R4', 'Version scored 82', 'Present version'], [
    ['Input-output analysis', 'Retained with author notes', 'Removed', 'Removed; reason restated as construct mismatch'],
    ['Sources examined / included', '9 documents', '30 examined / 29 included; 27 archived sources unread', '62 examined / 54 included; every manifest item resolved (6 unavailable, duplicate or unused)'],
    ['Manufacturer documents / arrangements / groups', '9 / 9 / 9', '12 / 11 / 9', '15 / 14 / 12, plus a neutral Commission template'],
    ['Ecosystem rules and specifications', 'None', '9', '22'],
    ['Application reports', 'None', '7', '14'],
    ['Flow records / coded cells', 'None / 126', '30 / 182', '42 / 238'],
    ['Paired comparisons', '36 (19, 10, 7)', '49 (21, 17, 11), pooled', '70 (33, 20, 17) pooled; contracts 43 (29, 7, 7); notices 27 (4, 13, 10)'],
    ['Document-type analysis', 'None', 'Noted', 'Stratified; matched Kalmar notice-annex pair; pooled count demoted'],
    ['Mechanism discrimination', 'None', 'None', 'Matrix with six cases; neutral-drafter and role-based cases; resource dependence not excluded'],
    ['Propositions', 'Five', 'Four', 'P1, P2a, P2b, P3, P4a, P4b each classified; five boundary conditions'],
    ['Flow register', '1 arrangement', '13 arrangements, 91 assessments, 50 indeterminate', '16 arrangements, 112 assessments, 51 indeterminate; 3 of 50 earlier indeterminate resolved'],
    ['Historical versions', 'None', 'Catena-X governance 2024 and 2025; IDS v5 and v6', 'Adds MAN EULA June 2025 and May 2026'],
    ['Technical evidence', 'None', 'IDS v6 behaviour attributed to data spaces generally', 'IDS v5 and v6 rechecked; limited to one connector; Catena-X EDC described separately'],
    ['Coding reliability', 'One coder', 'One AI coder', 'One AI coder; consistency review of 238 cells (1 correction); blind validation workbook of 137 cells with scoring script'],
    ['Length', 'About 10,000 words', '9,378 words equivalent', '9,858 words equivalent (7,618 text including 2,276 in references, plus 8 tables and figures at 280); abstract 243'],
    ['Score', 'Not scored', '82', '86'],
], [5.0, 4.6, 6.4, 9.6])

heading(d, 'Exact empirical improvements in this round')
for t in [
    'Every one of the 27 unread archive items was sought at its original address: 21 were read and included, 6 were read or attempted and excluded (no governance content, script-only pages, client error, personal data only, academic implementation study).',
    'Five new primary documents were acquired and coded: three manufacturer contracts (BHS, MAN, Tedd Engineering), a second MAN version for comparison and the draft Commission model contract.',
    'Twenty-one archived sources were integrated as evidence, including the Catena-X quality standard (bidirectional OEM and supplier data under one policy regime), the certification handbook (data providers and consumers outside certification scope) and the 2023 onboarding guide (usage policies not technically enforceable).',
    'The search for a source holding an independently verifiable monitoring right (case F) found none in 62 sources; this is reported as a negative finding.',
    'Three of 50 indeterminate flow register assessments were resolved; 47 remain indeterminate and four new indeterminate assessments arise from new arrangements.',
]:
    para(d, t)

heading(d, 'Claim-to-evidence register')
table(d, ['Manuscript claim', 'Evidence', 'Reproduced by'], [
    ['Contracts and terms: 29 host-stronger, 7 equal, 7 source-stronger', 'Sheet D Coding; 9 arrangements', 'master_analysis.py; prep.py assertion'],
    ['Notices: 4, 13, 10; all arrangements 33, 20, 17', 'Sheet D Coding', 'master_analysis.py; prep.py assertion'],
    ['Inbound written verification rights 0 of 11; outbound 6 of 13; inbound remedies 5 of 11; outbound 7 of 13', 'Sheet D, VER and ENF', 'capacity-by-direction.csv'],
    ['Kalmar notice and annex differ in 5 of 14 cells; notice silent where annex specifies in 3', 'Sheet D; matched file', 'matched-kalmar-notice-annex.csv'],
    ['Derived pairs 6, 3, 0; onward pairs 7, 2, 2; host derived use permissive in 7 groups', 'Sheet D', 'paired-by-dimension.csv'],
    ['Alternative scale 28, 25, 17; silent excluded 14, 5, 3; without BAUER and idealworks 31, 13, 12', 'Sheet D', 'counts.py; master_analysis.py'],
    ['Commission template: no user verification right; holder documentation and optional audit', 'European Commission (2025) Annex II cl. 1.2.1, 3.1.2, 5.2.3', 'Sheet D (S-MCT)'],
    ['IDS connector v6: 9 of 21 classes; access granted when logging or notification fails; v5: 8 of 21', 'IDSA (n.d.a, n.d.b), rechecked 10 Dec 2026', 'Sheet E; Sheet G'],
    ['Catena-X usage policies not technically enforceable (2023); providers and consumers outside certification scope', 'Catena-X (2023) s. 5.2.1.1; Catena-X (2025b) s. 4d', 'Sheet E; Sheet F (X13)'],
    ['112 register assessments: 9, 1, 28, 16, 7, 51; none implemented or complied with', 'Flow Register sheet', 'counts.py'],
    ['Interim coding reproduced (19, 10, 7; 22 of 57; 2 of 42)', 'directional-coding.csv (uncorrected interim file)', 'directional_analysis.py; prep.py'],
], [10.0, 8.0, 7.6])

heading(d, 'Adversarial assessment from the position of a sceptical reviewer')
table(d, ['Question', 'Assessment', 'Correction made in this round', 'Remaining weakness'], [
    ['Is the contribution distinctive?', 'Directional asymmetry is known; the separation of copy-holding (verification) from drafting (specification) is new in this literature and testable', 'Theory section and Table V rebuilt around the separation', 'Supported by documentary cases, not by variation within a defined population'],
    ['Do competing theories explain the findings?', 'Resource dependence explains broad derivative rights; it explains less well a verification asymmetry in a neutral template and its absence for powerful providers under role-based rules', 'Matrix with direct, inferred and unknown evidence per variable', 'Resource dependence not excluded; negotiated terms unpublished'],
    ['Does the sample support the claims?', '14 arrangements from 12 groups, purposive, European', 'Claims limited to "within setting"', 'No population frame'],
    ['Is the analysis contaminated by document type?', 'Yes in the previous version: notices pooled with contracts', 'Stratified; matched pair; pooled count demoted to descriptive', 'Only one matched pair available'],
    ['Is coding reliability adequate?', 'No: one AI coder, no human check', 'Consistency review; 1 correction; blind 137-cell validation workbook and scoring script', 'Human coding not yet done: submission blocker for a journal of this standing'],
    ['Do operational claims exceed the evidence?', 'Previous version generalised one connector\'s behaviour to Catena-X', 'Corrected: IDS Dataspace Connector and Catena-X EDC distinguished; pilots and demonstrators labelled', 'Technical evidence is documentation only'],
    ['Does the flow register add value?', 'Yes for showing processor-tier and derivative gaps and separating design from implementation; 51 of 112 assessments indeterminate shows its dependence on published terms', 'Applications extended to 16; resolution reported', 'No practitioner evaluation'],
    ['Are reviewer concerns addressed?', 'All 18 comments answered with changes and verified page references', 'Response rewritten; repetitive thanks removed; OECD reason restated', 'Reviewer 4 may still regard validation as insufficient until human coding is reported'],
], [4.4, 7.6, 7.0, 6.6])

heading(d, 'Quality gates')
gates = [
    ['1 Reviewer coverage', 'Green', 'Every comment answered; page references verified against the rendered manuscript', 10, 10],
    ['2 Evidence integrity', 'Green', 'No fabricated data, clauses, references or agreement statistics; every code has a locator', 15, 15],
    ['3 Reproducibility', 'Green', 'One command reproduces all counts from the extracted package; outputs match manuscript tables; checksums verified', 10, 10],
    ['4 Reference verification', 'Green', 'All academic references checked; grey literature read at source; adopted Commission Recommendation not readable, draft cited as such', 10, 9],
    ['5 Methodological transparency', 'Green', 'Strata, matched comparison, sensitivity, exclusions and counts reconciled', 10, 10],
    ['6 Claim calibration', 'Green', 'Components classified separately; pilots and documentation not presented as operation', 10, 9],
    ['7 Novelty and theoretical differentiation', 'Green', 'Mechanism matrix; resource dependence explicitly not excluded', 10, 9],
    ['8 Coding reliability', 'Red', 'No human coding; validation package ready', 10, 4],
    ['9 Evidence breadth', 'Yellow', 'Purposive documentary set; no negotiated or independently documented operational evidence', 10, 6],
    ['10 Tracked-change baseline', 'Yellow', 'Baseline reconstructed from the proof conversion; accept-all reproduces the clean file', 5, 4],
]
table(d, ['Gate', 'Status', 'Basis', 'Weight', 'Score'], gates, [5.6, 2.0, 13.2, 2.4, 2.4])
total = sum(g[4] for g in gates)
para(d, f'Weighted score: {total} of 100 (previous version 82). Target: 95. The remaining gap lies in coding reliability and evidence breadth. Human coding of the validation sample would raise gate 8 only if agreement is adequate; access to negotiated agreements or implementation records would be needed for gate 9.')

heading(d, 'Verification checks run in this round')
table(d, ['Check', 'Result'], [
    ['run_all.py from the extracted package in a clean directory', 'All counts regenerated; comparison with manuscript values passed'],
    ['SHA-256 manifest', 'Verified after extraction'],
    ['Interim reproduction', '22 of 57, 2 of 42, 19, 10, 7'],
    ['Word schema validation (clean, tracked, response, supplement, audit)', 'Passed'],
    ['Accept all tracked changes and compare with clean file', 'No differing lines'],
    ['Citation cross-check', 'No uncited references; no unlisted citations; 86 references'],
    ['Style check', 'No em dashes or comma-and constructions in manuscript or response text'],
    ['Internal coding consistency review', '238 cells, 7 rules, 2 flags reviewed and kept, 1 cross-document correction'],
    ['Validation scoring script', 'Exercised on a synthetic test copy that was then deleted; refuses to score without human codes'],
], [13.0, 12.6])

heading(d, 'Submission blockers and decisions for the author')
for i, t in enumerate([
    'Blocker: arrange independent human coding of the 137-cell validation sample and report the agreement statistics produced by validation.py, or decide to submit with the AI coding disclosed as an unvalidated limitation.',
    'Blocker: confirm the wording of the AI statement and state which outputs you have checked against the sources (the only bracketed text in the manuscript).',
    'Supply your own R3 Word file if the editor requires tracked changes against it; the current tracked file uses a baseline reconstructed from the proof conversion.',
    'Confirm the exact titles of the BAUER and Dürr documents, which are rendered descriptively in the reference list.',
    'Confirm that your institution requires no ethics approval for analysis of published documents.',
    'Confirm single or multiple authorship so that the declarations use "the author" or "the authors" consistently.',
    'If possible, obtain the adopted Commission Recommendation (EU) 2026/2394 text and confirm that Annex II clauses 1.2.1, 3.1.2 and 5.2.3 match the November 2025 draft cited.',
    'Choose a durable repository for the database, validation workbook and package; GitHub archive artifacts expire on 10 March 2027.',
], 1):
    para(d, f'{i}. {t}')
d.save(sys.argv[1])
print('saved', total)
