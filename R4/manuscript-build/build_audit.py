"""Build the Final Scientific Audit. Usage: python build_audit.py OUTPUT.docx"""
import sys
from docgen import heading, new, para, table

d = new(landscape=True)
para(d, 'JEIM R4 Final Scientific Audit', bold=True)
para(d, 'Manuscript JEIM-05-2026-0889, fourth revision. Audit completed 10 December 2026 against the clean manuscript, the tracked manuscript, the response to reviewers, the supplementary materials, the master research database and the reproducibility package.')

heading(d, 'Before and after')
table(d, ['Element', 'Third revision (proof)', 'Fourth revision'], [
    ['Central claim', 'Downstream obligation attenuation and latent governance gaps in data flows', 'Directional governance asymmetry explained by hosting, drafting authority and observability; attenuation retained as mechanism'],
    ['Research questions', 'Two; RQ2 answered by input-output analysis', 'Three; each answered by a named component'],
    ['Empirical evidence', 'OECD ICIO 2015 deliveries between manufacturing and business services', '29 sources read in full: 12 manufacturer documents (11 arrangements), 9 ecosystem rules and specifications, 7 application reports, 1 platform guide'],
    ['Input-output analysis', 'Core empirical component', 'Removed; workbook not reproduced in this workspace and no reproduction claimed'],
    ['Coding', 'None of governance terms', '7 dimensions x 2 directions with locator and justification for every cell; one AI coder; no agreement statistic'],
    ['Propositions', 'Five, loosely connected', 'Four plus five boundary conditions, each with indicator, disconfirming observation, evidence and classification'],
    ['Flow register', 'Applied to one arrangement', 'Applied to 13 arrangements, 91 assessments; design, technical, implementation and compliance kept apart'],
    ['Figures and tables', '1 figure, several tables and appendices', '3 figures (conceptual, design, data flow) with SVG sources; 4 tables; codebook moved to supplement'],
    ['Length', 'About 10,650 words of text in the proof-derived baseline', '7,418 words of text plus 7 tables and figures at 280 words: 9,378; abstract 249 words'],
    ['References', '69 at the interim stage, six with unconfirmed page ranges', '81, every academic entry checked against Crossref or publisher records; all page ranges confirmed; grey literature read at source'],
    ['Declarations', 'AI use not stated', 'AI coder and drafting disclosed; one author confirmation outstanding'],
], [4.0, 9.0, 12.6])

heading(d, 'Claim-to-evidence register')
table(d, ['Manuscript claim', 'Evidence', 'Reproduced by'], [
    ['Host-protective term stronger in 21, source in 11, equal in 17 of 49 paired comparisons', 'Database sheet D Coding; 11 arrangements', 'master_analysis.py, paired-summary.csv'],
    ['Contracts and terms only: 17, 4 and 1', 'Same, notices excluded', 'master_analysis.py'],
    ['22 of 71 outbound and 3 of 55 inbound cells restrictive', 'Sheet D Coding', 'prep.py results_table (assertion)'],
    ['Interim nine-document coding reproduced (19, 10, 7; 22 of 57; 2 of 42)', 'directional-coding.csv', 'directional_analysis.py; prep.py assertions'],
    ['No inbound verification right in 8 arrangements; outbound in 5 of 10', 'Sheet D Coding, VER', 'capacity-by-direction.csv'],
    ['Alternative scale 20, 18, 11; silent excluded 8, 4, 1; without BAUER and idealworks 19, 10, 6; all 12 documents 26, 18, 12', 'Sheet D Coding', 'master_analysis.py'],
    ['Catena-X governance binds consumer to agreed purposes and one-up/one-down in 2024 and 2025 versions; 2025 adds law and venue', 'Catena-X (2024a, 2025a) s. 2.1, 2.2, 2.6', 'Sheet G History'],
    ['IDS connector v6 supports 9 of 21 classes; logging and notification fail open', 'IDSA (n.d.b)', 'Sheet E Technical'],
    ['91 register assessments: 6 met in design, 1 technical only, 17 partly met, 10 agreed use, 7 no flow, 50 indeterminate', 'Flow Register sheet', 'master_register.py'],
    ['No requirement evidenced as implemented or complied with', 'All sources, classes B to G', 'Flow Register sheet, implementation and compliance fields'],
], [10.0, 7.6, 8.0])

heading(d, 'Adversarial review and corrections made')
table(d, ['Reviewer stance', 'Finding', 'Correction made'], [
    ['A. Methods', 'Interim nine-document results described as reported in the previous revision, which they were not', 'Rephrased as an interim coding prepared during this revision'],
    ['A. Methods', 'Included-source count stated as 30; the register holds 29 included sources and one exclusion', 'Corrected to 29 in text and figure'],
    ['A. Methods', 'Outbound verification described as audit-type rights; two of five are documentation on request', 'Text now states the range from documentation on request to audit'],
    ['A. Methods', 'Outbound remedies listed as termination, revocation or deletion; one is refusal of further sharing', 'List corrected'],
    ['A. Methods', 'Effect of the alternative scale stated without computation', 'Computed at arrangement level: one comparison changes'],
    ['A. Methods', 'Flow register counts merged a combined status into two categories', 'Text and Table IV separate the combined status'],
    ['B. Theory', 'Statutory notices run against P1 and could be hidden in the pooled count', 'Reported separately with the reason (disclosure duties under Art. 3(2))'],
    ['B. Theory', 'Resource dependence cannot be excluded', 'Stated in Discussion and Limitations with the observations that would discriminate'],
    ['B. Theory', '"Observability follows the copy" rests on specifications, not operation', 'Presented as interpretation in Discussion; no causal claim'],
    ['C. Reviewer', 'All 18 comments traced to a change and location', 'Response to Reviewers with verbatim comments, proof page and line and new page references'],
    ['C. Reviewer', 'Abstract exceeded 250 words', 'Trimmed to 249'],
    ['D. Integrity', 'Coder identity and AI use', 'Disclosed in Research design, Limitations and AI statement; no agreement statistic reported'],
    ['D. Integrity', 'Archived sources held by the author were not opened in this workspace', 'Declared in text, figure and database (27 sources listed as not read)'],
    ['D. Integrity', 'Input-output reproduction could not be run', 'Analysis removed; no reproduction claimed'],
], [3.6, 11.0, 11.0])

heading(d, 'Quality gates')
gates = [
    ['1 Reviewer coverage', 'Green', 'Every comment answered with a change and location', 10, 10],
    ['2 Evidence integrity', 'Green', 'No fabricated data, clauses or references; every code has a locator', 15, 15],
    ['3 Reproducibility', 'Green', 'Scripts reproduce every count; interim results reproduced exactly', 10, 10],
    ['4 Reference verification', 'Green', 'All academic references checked; six page ranges confirmed; grey literature read at source', 10, 9],
    ['5 Methodological transparency', 'Green', 'Design, rules, sensitivity and exclusions stated', 10, 9],
    ['6 Claim calibration', 'Green', 'Propositions classified; no causal or implementation claims', 10, 9],
    ['7 Novelty positioning', 'Yellow', 'Narrowed claim against eight traditions; Crossref search not systematic', 10, 8],
    ['8 Coding reliability', 'Red', 'One AI coder; no human check; no agreement statistic', 10, 3],
    ['9 Evidence breadth', 'Yellow', 'Purposive set; documents only; 27 archived sources unread; no class A evidence', 10, 5],
    ['10 Tracked-change baseline', 'Yellow', 'Tracked against a baseline reconstructed from the proof conversion; accept-all reproduces the clean file exactly', 5, 4],
]
table(d, ['Gate', 'Status', 'Basis', 'Weight', 'Score'], gates, [5.0, 2.2, 13.4, 2.4, 2.4])
total = sum(g[4] for g in gates)
para(d, f'Weighted score: {total} of 100. Target: 95. The gap lies in coding reliability and evidence breadth, which documentary work in this workspace cannot close; a human second coder and implementation evidence would be needed.')

heading(d, 'Verification checks run')
table(d, ['Check', 'Result'], [
    ['Unit tests for the earlier input-output code (retained in the package, not used in the manuscript)', '6 of 6 pass on a synthetic fixture'],
    ['Interim reproduction', '22 of 57, 2 of 42, 19, 10, 7 reproduced'],
    ['Word schema validation, clean and tracked files', 'Passed'],
    ['Accept all tracked changes and compare with clean file', 'No differing lines'],
    ['Citation cross-check (text against reference list)', 'No uncited references; no unlisted citations'],
    ['Style check', 'No em dashes, Oxford commas or listed banned terms in the manuscript text'],
    ['Visual check of rendered pages', 'Tables and figures legible; 20 pages'],
], [12.0, 13.6])

heading(d, 'Decisions for the author')
for i, t in enumerate([
    'Confirm the wording of the AI statement and state which outputs you checked against the sources before submission (the only bracketed text left in the manuscript).',
    'Decide whether a human second coder will check the codes before submission; if so, the database carries locators and justifications for every cell.',
    'Supply your own R3 Word file if the editor requires tracked changes against it; the current tracked file uses a baseline reconstructed from the proof conversion.',
    'Confirm the exact titles of the BAUER and Dürr documents, which are rendered descriptively in the reference list.',
    'Confirm that your institution requires no ethics approval for analysis of published documents.',
    'Choose a durable repository for the database and package; the GitHub archive artifacts expire on 10 March 2027.',
    'Decide whether the 27 archived sources not read here (for example Factory-X, CX-0135 and Sitra) should be read in a further pass.',
    'Confirm single or multiple authorship so that the declarations use "the author" or "the authors" consistently.',
], 1):
    para(d, f'{i}. {t}')
d.save(sys.argv[1])
print('saved', total)
