"""Build Supplementary Materials. Usage: python build_supplement.py OLD_TABLES_JSON OUTPUT.docx"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'master'))
from docgen import heading, new, para, table
from master_coding import C, DIMS, SUB
from master_data import SOURCES, ARRANGEMENTS, ARCHIVE_RESOLUTION
from master_mechanism import MECH, MECH_HEADER, P2, P2_HEADER
from master_other import TECH, POLICY_CLASSES, CASES, HISTORY, EXCLUSIONS
from master_register import applications, PROPOSITIONS

OUT = os.path.join(HERE, '..', 'outputs', 'master')
old = json.load(open(sys.argv[1]))
d = new(landscape=True)
para(d, 'Supplementary Materials', bold=True)
para(d, 'Governing Data Flows in Servitised Manufacturing Systems: Directional Asymmetry in Protection, Verification and Enforcement')
para(d, 'Sections S1 to S16 document the codebook, sources, codes, technical enforcement patterns, cases, version comparisons, flow register applications, sensitivity analyses, exclusions, the proposition evidence matrix, the mechanism-discrimination matrix, the decomposition of verification and enforcement, document-type analysis, count reconciliation and the coding validation procedure, the purpose of verification rights with flow-down and amendment provisions and flow register transitions. The master database workbook holds the same records with filters and the scripts that produce every count.')

heading(d, 'S1. Codebook')
para(d, 'Each document is coded once for each direction it governs. Inbound (IN): data generated at the customer\'s asset and received by the host, with onward transfers and derivatives; protects the source. Outbound (OUT): data made available by the data holder to the user or a third party at the user\'s request; protects the holder. Role-based (ROLE): ecosystem rules binding whichever party consumes.')
cb = old['codebook']
for r in cb['rows']:
    for j, v in enumerate(r):
        r[j] = v.replace('(Kalmar, 2025)', '(Kalmar, 2025a)')
table(d, cb['header'], cb['rows'], [4.2, 6.8, 5.0, 5.0, 4.6])
table(d, ['Category', 'Decision rule'], [
    ['Restrictive', 'The recipient is limited to named uses, must bind further recipients to terms no less strict, is subject to audit or logging, faces a specific remedy or must delete data or derivatives.'],
    ['Qualified', 'A limit exists but is broad, one tier deep, based on reasonable efforts, on documentation on request or on statutory complaint only.'],
    ['Silent', 'The document governs the direction but says nothing on the dimension. Silence is not permission; default law applies.'],
    ['Permissive', 'The document expressly grants the recipient the use, for example any lawful purpose, sale of derived data or multi-tier sublicensing.'],
    ['Indeterminate', 'The document addresses the dimension but the text does not allow a category, for example a reference to a separate document that was not available.'],
    ['Outside scope', 'The document does not govern this direction.'],
    ['No flow', 'No data travel in this direction.'],
], [4.0, 21.6])
table(d, ['Subcategory', 'Values recorded'], [
    ['Verification type', 'None; logs held by host only; documents on request; records on request within a deadline; audit right; activity logging; independent inspection'],
    ['Enforcement type', 'None; statutory complaint; dispute route; refusal of sharing; revocation; termination; arbitration; deletion of data; deletion of derivatives; technical prevention'],
    ['Commercial-position type', 'Competition bar; economic-insight bar; trade-secret designation or NDA; monetisation or AI rights to host; protection of user commercial position'],
    ['Technical protection stated', 'Technical protection measures; licensed API; activity logging; registered connector; machine-readable usage policy'],
], [5.0, 20.6])
table(d, ['Rule', 'Treatment'], [
    ['Missing information', 'Coded silent if the document governs the direction; indeterminate if it points to a text not available.'],
    ['Conflicting provisions', 'The more specific provision prevails; both locators recorded.'],
    ['Contract and notice for one arrangement', 'The contract prevails at arrangement level; the notice is retained at document level.'],
    ['Versions', 'The later dated version prevails; earlier versions are used only for comparison.'],
    ['Conditional obligations', 'Coded qualified and the condition recorded in the justification.'],
    ['Multi-party arrangements', 'Coded by role; each organisation\'s position read from its role in the exchange.'],
    ['Restrictiveness and effectiveness', 'Contractual restrictiveness, rights allocation, technical capability, verification capacity, implementation evidence and compliance evidence are recorded in separate fields.'],
], [6.0, 19.6])

heading(d, 'S2. Sources read and included')
table(d, ['ID', 'Title', 'Organisation', 'Type', 'Date', 'Version', 'Class'],
      [[s[0], s[1], s[2], s[3], s[4] or s[5] or 'n.d.', s[6], s[10]] for s in SOURCES if s[11].startswith('Included')],
      [2.2, 8.0, 4.4, 3.6, 2.4, 3.2, 1.8])
table(d, ['Arrangement', 'Organisations', 'Configuration', 'Data holder', 'Deployment evidence', 'Independence group'],
      [[a[0], a[1], a[4], a[10], a[11], a[13]] for a in ARRANGEMENTS], [2.4, 6.0, 4.4, 4.6, 5.0, 3.2])

heading(d, 'S3. Direction-specific codes')
short = {'Restrictive': 'R', 'Qualified': 'Q', 'Silent': 'S', 'Permissive': 'P', 'Indeterminate': 'I', 'Outside scope': 'O', 'No flow': 'N'}
rows = []
for (doc, dr), cells in sorted(C.items()):
    rows.append([doc, dr] + [short[cells[k][0]] for k in DIMS] + ['; '.join(f'{k} {cells[k][1]}' for k in DIMS if cells[k][1])])
table(d, ['Source', 'Direction'] + DIMS + ['Locators'], rows, [2.4, 1.8] + [1.1] * 7 + [13.7])
para(d, 'R restrictive; Q qualified; S silent; P permissive; I indeterminate; O outside scope; N no flow. Justifications for every cell are in the database (sheet D Coding).')

heading(d, 'S4. Technical enforcement in the IDS Dataspace Connector')
table(d, ['Pattern', 'Version', 'Provider check', 'Consumer check', 'Timing', 'Failure behaviour', 'Limitation'],
      [[t[0], t[1], t[3], t[4], t[5], t[6], t[12]] for t in TECH], [5.0, 1.6, 2.0, 2.0, 4.4, 6.0, 4.6])
table(d, ['Class', 'Policy class', 'v5', 'v6'], [[p[0], p[1], 'Yes' if p[2] else 'No', 'Yes' if p[3] else 'No'] for p in POLICY_CLASSES], [1.6, 12.0, 2.0, 2.0])

heading(d, 'S5. Contradictory and boundary cases')
table(d, ['Case', 'Arrangement', 'Observed', 'Type', 'Explanation', 'Implication'],
      [[c[0], c[1], c[3], c[4], c[5], c[7]] for c in CASES], [1.2, 2.4, 6.6, 2.6, 6.2, 6.6])

heading(d, 'S6. Dated version comparisons')
table(d, ['Document', 'Versions', 'Element', 'Earlier', 'Later', 'Change', 'Interpretation'],
      [[h[0], f'{h[1]} / {h[2]}', h[5], h[6], h[7], h[8], h[9]] for h in HISTORY], [4.0, 3.6, 3.2, 3.8, 4.2, 1.8, 5.0])
para(d, 'Komatsu terms served at two addresses carry the same version (v1, 9 September 2025) and were not compared. Demand and capacity management release 25.12 could not be retrieved, so no historical comparison of that kit was made.')

heading(d, 'S7. Flow register applications')
para(d, 'Seven source-protective requirements were assessed for each of sixteen arrangements (112 assessments). The status records contractual design; where technical capability also supports a requirement this is recorded separately (FR11 R1). No practitioner evaluated the register; its evaluation here is limited to what the flow-level reading adds to organisation-level and relationship-level readings, reported in the manuscript for the Komatsu terms.')
table(d, ['Application', 'Arrangement', 'Req.', 'Status', 'Basis', 'Technical capability', 'Implementation evidence'],
      [[a[0], a[1], a[4], a[6], a[7], a[9] + ('; ' + a[13] if len(a) > 13 and a[13] else ''), a[10]] for a in applications()], [1.6, 4.0, 1.2, 4.2, 7.0, 4.4, 3.2])

heading(d, 'S8. Sensitivity analyses')
def rd(n):
    rr = list(csv.reader(open(os.path.join(OUT, n), encoding='utf-8')))
    return rr[0], rr[1:]
for n, w in [('paired-summary.csv', [11, 3.2, 3.8, 3.2, 3.8]), ('paired-by-dimension.csv', [5, 4, 4, 4]),
             ('paired-by-group.csv', [5, 4, 4, 4, 4]), ('capacity-by-direction.csv', [4, 4, 7, 6])]:
    h, r = rd(n)
    table(d, h, r, w)

heading(d, 'S9. Exclusions, duplicates and resolution of the acquisition manifest')
table(d, ['Type', 'Item', 'Reason', 'Treatment'],
      [list(e) for e in EXCLUSIONS] + [['Excluded after access', f'{x[0]}: {x[1]}', x[12], 'Not coded'] for x in SOURCES if not x[11].startswith('Included')], [4.0, 8.0, 9.0, 4.6])
table(d, ['Manifest item', 'Title', 'Status', 'Register ID', 'Inclusion'], [list(r) for r in ARCHIVE_RESOLUTION], [2.4, 7.4, 8.4, 3.0, 4.4])

heading(d, 'S10. Proposition evidence matrix')
table(d, ['ID', 'Label', 'Evidence for', 'Evidence against or qualifying', 'Classification', 'Scope'],
      [[p[0], p[1], p[3], p[4], p[5], p[6]] for p in PROPOSITIONS], [1.2, 3.0, 8.4, 6.6, 2.8, 3.6])
heading(d, 'S11. Mechanism-discrimination matrix')
para(d, 'D directly evidenced in a cited source; I inferred; U unknown. Resource dependence is not excluded by any case.')
table(d, MECH_HEADER, MECH, [1.0, 2.6, 3.0, 2.2, 2.4, 2.4, 2.4, 2.6, 2.4, 2.6, 2.0])

heading(d, 'S12. Decomposition of verification and enforcement')
table(d, P2_HEADER, P2, [3.4, 2.0, 4.0, 4.0, 3.8, 4.2, 2.1, 2.1])

heading(d, 'S13. Document type and the matched notice-contract comparison')
para(d, 'Notices satisfy disclosure duties under Art. 3(2) and (3) of the Data Act: retention for connected products (Art. 3(2)(c)) and, for related services, the nature of the data, the purposes of use and termination arrangements (Art. 3(3)(a), (c) and (i)); contracts allocate rights in both directions. Results are therefore reported by document type and the pooled count is descriptive only. Three corporate groups (BAUER, Dürr, idealworks) publish only notices, which is a selection effect. Two contracts (Volvo Trucks, Caterpillar) govern only the outbound direction.')
h, r = rd('matched-kalmar-notice-annex.csv')
table(d, h, r, [3.0, 3.0, 5.0, 5.0, 4.0])

heading(d, 'S14. Count reconciliation, consistency review and validation procedure')
h, r = rd('counts.csv')
table(d, h, r, [10.0, 2.4, 13.2])
h, r = rd('consistency-checks.csv')
table(d, h, r, [2.2, 1.8, 1.8, 2.4, 5.0, 7.4, 5.0])
para(d, 'Coding: a single AI coder (Claude, Anthropic) applied the codebook. The 238 coded cells are 34 coding units on seven dimensions: fifteen manufacturer documents and the Commission template in two directions (32 units) and two Catena-X governance versions coded by role (2 units). Of the 238 cells, 20 are outside scope and 7 no flow, leaving 211 substantive cells (Silent 89, Qualified 54, Restrictive 43, Permissive 23, Indeterminate 2) from which the validation sample is drawn.')
para(d, 'Validation: a blind workbook samples up to three cells per stratum of dimension, direction and document type plus every cell of the contradictory and boundary documents (137 cells, seed 20261210). Claude\'s codes sit on a hidden sheet. The script validation.py reports raw agreement, Cohen\'s kappa, linearly weighted kappa on the ordinal scale and Krippendorff\'s alpha once every item has a human code. No human coding has been carried out and no agreement statistic is reported.')
from master_corrections import (VERIFICATION_PURPOSE_HEADER, VERIFICATION_PURPOSE, FLOWDOWN_HEADER, FLOWDOWN,
                                AMENDMENT_HEADER, AMENDMENT)
heading(d, 'S15. Verification purpose, flow-down and amendment authority')
para(d, 'The six outbound verification rights counted in the manuscript are classified by purpose; the Commission template is shown separately and is not one of the thirteen outbound arrangements. Statutory provisions were read in Regulation (EU) 2023/2854: Art. 4(6) and 5(9) require measures to preserve trade secrets before disclosure but prescribe no audit; Art. 4(14) requires the data holder to bind third parties not to share data further; Art. 6(2)(c) and (d) restrict onward transfer by third parties.')
table(d, VERIFICATION_PURPOSE_HEADER, [list(r) for r in VERIFICATION_PURPOSE], [2.4, 2.4, 2.6, 7.0, 3.4, 3.4, 3.0][:len(VERIFICATION_PURPOSE_HEADER)])
table(d, FLOWDOWN_HEADER, [list(r) for r in FLOWDOWN], [2.4, 2.4, 2.8, 7.4, 4.4, 4.4])
table(d, AMENDMENT_HEADER, [list(r) for r in AMENDMENT], [2.8, 2.8, 9.0, 4.4, 4.4])
heading(d, 'S16. Flow register transitions from the previous version')
para(d, 'Of 50 assessments indeterminate in the previous version, three were resolved and 47 remain; the three arrangements added in this version contribute 21 records, four of them indeterminate, giving 51.')
h, r = rd('flow-register-transitions.csv')
table(d, h, r, [2.0, 2.0, 7.0, 7.0, 7.0])
d.save(sys.argv[2])
print('saved')
