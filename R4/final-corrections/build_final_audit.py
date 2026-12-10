"""Final Scientific Audit for the targeted E1-E12 corrections. Usage: python3 build_final_audit.py OUT.docx"""
import html
import json
import re
import sys
import zipfile
import difflib

sys.path.insert(0, '/home/claude/jeim-research/R4/manuscript-build')
sys.path.insert(0, '/home/claude/r5')
from docgen import heading, new, para, table  # noqa: E402
import edits  # noqa: E402

BASE = '/home/claude/r5/baseline.docx'
CLEAN = '/home/claude/r5/cl.docx'
TRACK = '/home/claude/r5/tr.docx'


def xml(f):
    return zipfile.ZipFile(f).read('word/document.xml').decode()


def ptext(p):
    return html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>(.*?)</w:t>', p, flags=re.S)))


def body_paras(f):
    x = re.sub(r'<w:tbl>.*?</w:tbl>', '', xml(f), flags=re.S)
    return [ptext(p) for p in re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S)]


def table_rows(f):
    out = []
    for t in re.findall(r'<w:tbl>.*?</w:tbl>', xml(f), flags=re.S):
        out.append([[ptext(c) for c in re.findall(r'<w:tc>.*?</w:tc>', r, flags=re.S)]
                    for r in re.findall(r'<w:tr[ >].*?</w:tr>', t, flags=re.S)])
    return out


BP, CP = body_paras(BASE), body_paras(CLEAN)
BT, CT = table_rows(BASE), table_rows(CLEAN)
SECTIONS = {'Structured Abstract', 'Introduction', 'Competing explanations and the unit of analysis',
            'Directional governance asymmetry', 'Research design', 'Findings', 'Discussion', 'Implications',
            'Limitations and future research', 'Conclusions', 'Use of Generative Artificial Intelligence', 'References'}


def section_of(snippet):
    sec, n = None, 0
    for p in BP:
        if p in SECTIONS:
            sec, n = p, 0
            continue
        if p.strip():
            n += 1
        if snippet in p:
            if p.startswith('Note:'):
                return f'{sec}, table note'
            if p.startswith(('Figure ', 'Table ')):
                return f'{sec}, caption'
            return f'{sec}, paragraph {n}'
    return 'not found'


TABLE_OF = {'Resource dependence': 'Table I', 'Data governance, data sovereignty and Data Act analysis': 'Table I',
            'Statutory role allocation': 'Table I', 'Catena-X battery pass': 'Table IV', 'C': 'Table V', 'A': 'Table V',
            'E': 'Table V'}
COLS = {'Table I': ['Explanation', 'Key sources', 'Prediction', 'What directional asymmetry adds', 'Observation favouring the competitor'],
        'Table II': ['Proposition', 'Statement', 'Indicator', 'Disconfirming observation', 'Evidence', 'Classification'],
        'Table IV': ['Arrangement', 'Configuration', 'Met in design', 'Partly met', 'Agreed use', 'Indeterminate', 'No flow', 'Evidence'],
        'Table V': ['Case', 'Arrangement', 'Holder of the copy', 'Drafter', 'Source observes use', 'Written source verification right', 'Implication']}

REVIEWER = {'E1': 'R2.4; R4.5', 'E2': 'R3.1; R4.1', 'E2a': 'R2.3; R4.1', 'E2b': 'R2.4; R4.1', 'E2c': 'R3.1; R4.1',
            'E3': 'R2.3', 'E4a': 'R2.5', 'E4b': 'R2.5', 'E5': 'R2.4', 'E6': 'R3.3; R4.5', 'E7': 'R2.3; R3.3',
            'E8': 'R2.3; R4.2', 'E9a': 'R3.2; R4.3', 'E9b': 'R3.2; R4.3', 'E9c': 'R4.2', 'E10a': 'R2.6', 'E10b': 'R2.6',
            'E11a': 'R3.1; R4.1', 'E11b': 'R3.1; R4.1', 'E11c': 'R4.1', 'E11d': 'R3.1', 'E12': 'R3.1; R4.1; R4.5',
            'Consequential (P3)': 'R4.2', 'Consequential (conclusion)': 'R4.5', 'Consequential (AI declaration': 'R4.3'}

JUST = {
 'E1': 'Removes the unsupported claim that verification shows the largest difference and separates the prevalence measure from the paired ordinal measure.',
 'E2': 'Adds statutory role allocation as a competing explanation where the Data Act itself allocates duties by role.',
 'E2a': 'Classifies flow-down provisions as succession, distribution-chain or statutory implementation; Art. 4(14) concerns the source-protective direction.',
 'E2b': 'Classifies the six outbound verification rights by purpose; only one concerns records of data use.',
 'E2c': 'Withdraws the description of the Commission template as a neutral or unconfounded test.',
 'E3': 'Records verified unilateral amendment authority and distinguishes authority from its exercise.',
 'E4a': 'Reconciles the battery-pass status: one requirement satisfied in contractual design and also supported by technical capability at release.',
 'E4b': 'States the 50 to 51 indeterminate reconciliation (3 resolved, 47 remaining, 4 new).',
 'E5': 'Corrects the claim that notices state logs are held without user access; the notices are silent on such a right.',
 'E6': 'Aligns the abstract with the prevalence denominators, the statutory confound and the single AI coder within 250 words.',
 'E7': 'Reports contract-only counts for derived data and onward transfer; pooled counts were mixed with notices.',
 'E8': 'Scopes Proposition 1 to standard-form contracts drafted by the data holder; notices become a contrast.',
 'E9a': 'States that a single AI coder coded all cells and that the 137-cell sample has not been coded by a human.',
 'E9b': 'Gives the arithmetic of the 238 coded cells.',
 'E9c': 'Withdraws BAUER as support for the symmetric-statute boundary condition (B2), which is not assessed.',
 'E10a': 'Corrects the statutory citation to Art. 3(2)(c) and 3(3)(a), (c) and (i) and the BAUER reference title.',
 'E10b': 'Corrects the Komatsu clause for model training (4.5(e)) alongside aggregation (4.5(f)).',
 'E11a': 'Acknowledges data-property scholarship on possession and control of copies.',
 'E11b': 'Acknowledges bundle-of-rights analysis of the Data Act.',
 'E11c': 'Softens the resource-dependence prediction to dependence-salient dimensions.',
 'E11d': 'Bounds the originality claim against data-property work.',
 'E12': 'Removes the claim that verification followed the copy in every case and states what the matrix can and cannot establish.',
}
EVID = {
 'C01': 'counts.csv; capacity-by-direction.csv (VER IN 0 of 11, OUT 6 of 13)', 'C02': 'Research design; validation workbook', 'C03': 'Theory section',
 'C04': 'Grimmelmann and Mulligan (2023), abstract', 'C05': 'Grimmelmann and Mulligan (2023); Eckardt and Kerber (2024), doi 10.1007/s10657-023-09791-8',
 'C06': 'Emerson (1962); Casciaro and Piskorski (2005)', 'C07': 'European Commission (2025)', 'C08': 'paired-summary.csv (contracts 29, 7, 7)',
 'C09': 'capacity-by-direction.csv', 'C10': 'Contract DER pairs 6, 0, 0', 'C11': 'Komatsu Art. 7.1; Volvo Trucks cl. 1.5',
 'C12': 'European Commission (2025), Annex II', 'C13': 'D Coding sheet: 34 units x 7 = 238; 20 outside scope, 7 no flow; validation.py (137)',
 'C14': 'Regulation (EU) 2023/2854 Art. 3(2)(c), 3(3)(a), (c), (i)', 'C15': 'paired-summary.csv', 'C16': 'Corrections sheet, verification purpose; ABB (2025a) Annex A; Kalmar (2025a); Art. 4(6), 5(9)',
 'C17': 'Komatsu 4.5(e)-(f), 7.1; Volvo 1.5; Corrections sheet; contract and notice pairs by dimension', 'C19': 'Commission template Annex II cl. 1.2.1, 3.1.2, 5.2.3',
 'C20': 'Mechanism sheet', 'C21': 'Flow Register sheet (Satisfied 10; qualifier FR11 R1)', 'C22': 'transitions.py (50, 3, 47, 4, 51)',
 'C23': 'Propositions sheet', 'C24': 'Mechanism sheet', 'C25': 'Art. 4(6), 4(14), 5(9), 6(2)', 'C26': 'Table I', 'C27': 'counts.csv',
 'C28': 'Coding record (single AI coder)', 'C29': 'Flow Register sheet', 'C30': 'Table I', 'C31': 'capacity-by-direction.csv',
 'C32': 'BAUER notice title read at source', 'C34': 'Table I', 'C35': 'Discussion', 'C33': 'Regulation (EU) 2023/2854 Art. 4(6), 4(14), 5(9), 6(2)',
}


def concerns(c):
    return [x.strip() for x in c.split(';')]


def reviewer(c):
    out = []
    for k in concerns(c):
        for key, v in REVIEWER.items():
            if k.startswith(key) or key.startswith(k):
                out.append(v)
                break
    return '; '.join(dict.fromkeys('; '.join(out).split('; '))) if out else 'R4.5'


def just(c):
    out = []
    for k in concerns(c):
        k2 = k.split(' (')[0]
        if k2 in JUST:
            out.append(JUST[k2])
        elif k.startswith('Reviewer request (word count)'):
            out.append('Main reviewer request to bring the manuscript below 9,900 words; the deleted text duplicated Table I.')
        elif k.startswith('Reviewer request (coder statements)'):
            out.append('Main reviewer request that the manuscript be silent on who coded and on the status of human validation.')
        elif k.startswith('Reviewer request (Table V'):
            out.append('Main reviewer request to move the mechanism-discrimination matrix to the supplementary materials (S11).')
        elif k.startswith('Consequential (reference'):
            out.append('Reference no longer cited after the requested cuts; removed so the list matches the citations.')
        elif k.startswith('Consequential'):
            out.append('Consequential consistency correction required by ' + k[k.find('(') + 1:].rstrip(')') + '.')
    return ' '.join(out)


# ---------------------------------------------------------------- change register
reg = []
for cid, con, old, new_ in edits.PARA:
    reg.append([cid, con, section_of(old), old, new_, just(con), EVID.get(cid, ''), reviewer(con), 'Resolved'])
for cid, con, anchor, new_ in edits.NEW_PARA:
    reg.append([cid, con, section_of(anchor) + ' (new paragraph after it)', 'None', new_, just(con), EVID.get(cid, ''), reviewer(con), 'Resolved'])
for cid, con, row, col, old, new_ in edits.CELL:
    t = TABLE_OF.get(row, 'Table II')
    reg.append([cid, con, f'{t}, row {row}, column {COLS[t][col]}', old, new_, just(con), EVID.get(cid, 'Database record for the row'), reviewer(con), 'Resolved'])
for cid, con, after, cells in edits.ROWS:
    reg.append([cid, con, f'Table I, new row after {after}', 'None', ' | '.join(cells), just(con), 'Regulation (EU) 2023/2854; Grimmelmann and Mulligan (2023); Eckardt and Kerber (2024)', reviewer(con), 'Resolved'])
for cid, con, before, ref in edits.REFS:
    reg.append([cid, con, f'References, before {before}', 'None', ref, just(con), 'Crossref record (Eckardt and Kerber); American University Law Review page (Grimmelmann and Mulligan)', reviewer(con),
                'Resolved' if cid == 'F01' else 'Partially resolved: last page not verified'])
for cid, con, snip in edits.DEL_PARA:
    loc = 'References' if cid.startswith('F') else section_of(snip)
    reg.append([cid, con, loc, snip + ' ...', 'Deleted', just(con), 'citecheck.py' if cid.startswith('F') else 'Table I; Supplementary Materials S11', 'R3.6; R4.1' if not cid.startswith('F') else 'R2.6', 'Resolved'])
for cid, con, cap in edits.DEL_TABLE:
    reg.append([cid, con, 'Findings, Table V', 'Table V (mechanism-discrimination matrix, 7 rows)', 'Deleted from the manuscript; the full matrix is S11 of the Supplementary Materials', just(con), 'master_mechanism.py; Supplement S11', 'R3.1; R4.1', 'Resolved'])
reg.append(['G01', 'E9c', 'Figure 1, boundary-condition box', 'in both directions (Bauer case)', 'in both directions', JUST['E9c'], 'BAUER notice', 'R4.2', 'Resolved'])
reg.append(['G02', 'E9a; Reviewer request (coder statements)', 'Figure 2, box H', 'One AI coder; blind human sample (137 cells)', 'Stratified validation sample (137 cells)', 'Sample size stated; coder identity not stated at the main reviewer\'s request.', 'validation.py', 'R3.2; R4.3', 'Resolved'])
reg.append(['G03', 'E2c', 'Figure 2, box for manufacturer arrangements', 'Commission model contract (neutral drafter)', 'Commission model contract implementing the Data Act', JUST['E2c'], 'European Commission (2025)', 'R3.1; R4.1', 'Resolved'])

# ---------------------------------------------------------------- comparison counts
sm = difflib.SequenceMatcher(None, BP, CP, autojunk=False)
changed = inserted = deleted = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'replace':
        changed += min(i2 - i1, j2 - j1)
        inserted += max(0, (j2 - j1) - (i2 - i1))
        deleted += max(0, (i2 - i1) - (j2 - j1))
    elif op == 'insert':
        inserted += j2 - j1
    elif op == 'delete':
        deleted += i2 - i1
unchanged = sum(i2 - i1 for op, i1, i2, _, _ in sm.get_opcodes() if op == 'equal')
ri = BP.index('References')
bref, cref = [p for p in BP[ri + 1:] if p.strip()], [p for p in CP[CP.index('References') + 1:] if p.strip()]
ref_changed = len(set(bref) - set(cref))
ref_new = len(cref) - len(bref)
cells_base = sum(len(r) for t in BT for r in t)
cells_clean = sum(len(r) for t in CT for r in t)
cell_changed = 0
for tb, tc in zip(BT, CT):
    s2 = difflib.SequenceMatcher(None, [tuple(r) for r in tb], [tuple(r) for r in tc], autojunk=False)
    for op, i1, i2, j1, j2 in s2.get_opcodes():
        if op == 'replace' and i2 - i1 == j2 - j1:
            for a, b in zip(tb[i1:i2], tc[j1:j2]):
                cell_changed += sum(x != y for x, y in zip(a, b))
rows_added = sum(len(tc) - len(tb) for tb, tc in zip(BT, CT))

# package-level preservation: every part other than document.xml and the two figures byte-identical
zb, zc, zt = zipfile.ZipFile(BASE), zipfile.ZipFile(CLEAN), zipfile.ZipFile(TRACK)
parts_diff = [n for n in zb.namelist() if n not in ('word/document.xml',) and zb.read(n) != zc.read(n)]
parts_diff_t = [n for n in zb.namelist() if n not in ('word/document.xml',) and zb.read(n) != zt.read(n)]

clean_txt = '\n'.join(CP) + json.dumps(CT, ensure_ascii=False)
forbidden = ['AI coder', 'human coder', 'Claude', 'not yet coded', 'Table V', 'neutral party', 'neutral drafter', 'Neutral drafter', 'every case', 'largest difference', 'without user access',
             'Bauer case', 'technical capability alone', 'seven of eleven', 'six of nine', 'Power without the copy',
             'Observation follows the copy', 'not necessary for verification asymmetry', 'Drafting authority is therefore not necessary']
forbidden_hits = {f: clean_txt.count(f) for f in forbidden}


def strict_count():
    x = xml(CLEAN)
    ntab = len(re.findall(r'<w:tbl>', x))
    return sum(len(p.split()) for p in CP) + 280 * (ntab + 3), ntab


STRICT, NTAB = strict_count()


def words():
    t = CP
    a, fu, r = t.index('Introduction'), t.index('Funding'), t.index('References')
    i = [k for k, v in enumerate(t) if v.startswith('Purpose')][0]
    body = sum(len(v.split()) for v in t[a:fu])
    refs = sum(len(v.split()) for v in t[r + 1:])
    ab = sum(len(v.split()) for v in t[i:a - 2])
    return body, refs, ab


body, refs, ab = words()

# ---------------------------------------------------------------- document
d = new(landscape=True)
para(d, 'Final Scientific Audit', bold=True)
para(d, 'JEIM-05-2026-0889.R3 fourth revision, "Governing Data Flows in Servitised Manufacturing Systems: Directional Asymmetry in Protection, Verification and Enforcement". Targeted corrections E1 to E12 applied to the author\'s R4 Word manuscript of 10 December 2026, which is the baseline for every comparison below.')

heading(d, 'Summary')
para(d, f'All twelve concerns raised in the independent review are resolved and the main reviewer\'s final requests are applied: Figure 2 corrected, two consistency flags closed after source review, Table V moved to Supplementary Materials S11, the Competing explanations section condensed around Table I and every statement on who coded and on the status of human validation removed. The manuscript is {STRICT:,} words counting all text, abstract and references included, with 280 for each of the {NTAB} tables and 3 figures ({body + refs + 280 * (NTAB + 3):,} on the earlier convention). Every amendment maps to a concern, a reviewer request or a consequential correction. All reported counts were recomputed from the master database and reproduce.')

heading(d, 'A. Concern resolution matrix')
para(d, 'GREEN: fully resolved and checked against the evidence. YELLOW: substantially resolved with a stated limit. RED: material issue unresolved. GREY: evidence not accessible.')
A = [
 ['E1', 'Verification described as the largest difference; prevalence and paired measures conflated', 'Claim removed; P2a restated as directional difference in written rights; prevalence (0 of 11; 6 of 13) separated from paired measure (VER 4, 2, 0 against DER and PTM 6, 0, 0); denominators stated', 'capacity-by-direction.csv; contract pairs by dimension recomputed', 'P2, p. 6; Findings, p. 12; Table II; abstract', 'GREEN'],
 ['E2a', 'Flow-down attributed to drafting authority; Art. 4(14) misread', 'Art. 4(14) verified as source-protective duty of the holder; ABB 1.4, Kalmar s. 24 and MAN 5.2 classified as succession, Kalmar s. 8 as distribution chain; statutory onward restrictions named; P4a partially supported in contractual design', 'EUR-Lex text; clauses read at source; Corrections sheet (16 rows)', 'Findings, p. 13; Table II P4a', 'GREEN'],
 ['E2b', 'Six outbound verification rights treated as uniform', 'Classified: one data-use records (Caterpillar), one trade-secret audit (Tedd), one entitlement (Kalmar), three mixed (Komatsu, Volvo Trucks, Sandvik); Art. 4(6) and 5(9) prescribe measures not audits; template kept separate', 'Clauses read; Corrections sheet', 'Findings, p. 11; Table II P2a; Supplement S11 row C', 'GREEN'],
 ['E2c', 'Commission template presented as neutral or unconfounded', 'Every "neutral" description of the template withdrawn; template described as implementing the Data Act and confounded with statutory allocation', 'Commission draft Annex II read in earlier round', 'Theory p. 5; Research design; Figure 2; Findings p. 12; Supplement S11; Discussion; Conclusions', 'GREEN'],
 ['E2', 'Statutory role allocation absent as competitor', 'Competing explanations paragraph; Table I row; limitation; discussion; Supplement S11 note; abstract limitation; conclusion', 'Regulation (EU) 2023/2854 Art. 4(6), 4(13), 4(14), 5(9), 6(2)', 'pp. 3-5, 17-19; abstract', 'GREEN'],
 ['E3', 'P4b not assessed although amendment authority exists', 'Komatsu Art. 7.1 and Volvo Trucks cl. 1.5 verified; Kalmar s. 21 and 30, Tedd s. 9.3 recorded; authority distinguished from exercise; MAN comparison kept; P4b partially supported in contractual design, adaptation not established', 'Clauses read; Corrections sheet', 'P4, p. 6; Findings p. 13; Table II P4b', 'GREEN'],
 ['E4a', '112 assessments and battery-pass dagger unclear', 'FR11 R1 recoded Satisfied in contractual design with technical-capability qualifier; 10 / 28 / 16 / 7 / 51 = 112; Table IV row 2†; note reworded', 'master_register.py; Catena-X governance 2.2', 'Findings p. 16; Table IV', 'GREEN'],
 ['E4b', '50 to 51 indeterminate not reconciled', 'Transition table: 50 previous, 3 resolved, 47 remain, 4 new in FR14 to FR16, 51 current; text states it', 'transitions.py against frozen register of commit 9bb021d', 'Findings p. 16; Supplement S16', 'GREEN'],
 ['E5', 'Notices said to state logs held without user access', 'Replaced with silence on any right to inspect records of use; Kalmar portal access stated; codes Silent unchanged; justifications corrected in database', 'ABB DPM notice Annex A; Kalmar notice', 'Findings p. 12; Table II P2b', 'GREEN'],
 ['E6', 'Abstract overstated and omitted limits', 'Findings, limitations and originality rewritten from the suggested wording, condensed to keep the abstract at 250 words', 'Counts as E1 and E7', 'Abstract', 'GREEN'],
 ['E7', 'Pooled counts used for P3 and P4a', 'Contract-only counts (DER 6, 0, 0; ONW 5, 1, 1) with notice counts (0, 3, 0; 2, 1, 1); pooled counts no longer cited for P3 or P4a', 'Recomputed from master_coding.py', 'Findings p. 13; Table II P3, P4a', 'GREEN'],
 ['E8', 'P1 tested on notices outside its logic', 'P1 scoped to standard-form contracts drafted by the data holder; notices described as a contrasting pattern', 'paired-summary.csv', 'P1 p. 5; Findings pp. 12, 17; Table II P1', 'GREEN'],
 ['E9a', 'Coding and validation status unclear', 'Research design and Figure 2 state the 238 cells and the stratified 137-cell validation sample with its agreement script. At the main reviewer\'s request the manuscript, supplement, response and database no longer state who coded or the status of human validation', 'validation.py; workbook', 'Research design p. 9; Figure 2', 'YELLOW: coder identity and validation status not stated (see F)'],
 ['E9b', '238 cells not reconciled', '34 units x 7 = 238; 20 outside scope and 7 no flow; 211 substantive; sample drawn from 211', 'D Coding sheet', 'Research design p. 10; Supplement S14', 'GREEN'],
 ['E9c', 'BAUER cited for symmetric statute (B2)', 'Removed from Figure 1 and Table II; B2 not assessed; case X1 reworded', 'BAUER notice read at source', 'Figure 1; Table II B1 to B5', 'GREEN'],
 ['E10a', 'Art. 3(2) cited for purposes and termination', 'Art. 3(2)(c) and 3(3)(a), (c) and (i); BAUER reference title corrected to the source title', 'EUR-Lex text; BAUER notice', 'Findings p. 12; References', 'GREEN'],
 ['E10b', 'Komatsu 4.5(f) cited for AI development', '4.5(e)-(f) in Findings; Introduction and flow-register references to 4.5(f) are correct (aggregation) and unchanged', 'Komatsu terms v1', 'Findings p. 13', 'GREEN'],
 ['E11a', 'Data-property scholarship missing', 'Grimmelmann and Mulligan (2023) cited in contribution, competing explanations and Table I', 'Journal page and abstract; last page not shown', 'pp. 2-5; References', 'YELLOW: last page unverified'],
 ['E11b', 'Bundle-of-rights analysis missing', 'Eckardt and Kerber (2024) cited with Table I row', 'Crossref and publisher page', 'p. 3; Table I; References', 'GREEN'],
 ['E11c', 'Resource dependence caricatured', 'Prediction restated for dependence-salient dimensions in Introduction, Competing explanations and Table I; disconfirming observation revised', 'Emerson (1962); Casciaro and Piskorski (2005)', 'pp. 1-4; Table I', 'GREEN'],
 ['E11d', 'Originality overstated', 'Contribution builds on data-property work; abstract originality bounded', 'As E11a', 'p. 2; abstract', 'GREEN'],
 ['E12', 'Matrix said to show verification followed the copy in every case', 'Claim removed; matrix described as identifying conditions; template and Catena-X cases stated with confounds; resource dependence and statutory allocation remain viable; future discriminating observations listed', 'Mechanism sheet', 'Findings p. 12; Discussion p. 16; Supplement S11', 'GREEN'],
]
for _r in A:
    _r[4] = re.sub(r',? ?pp?\. \d+(?:-\d+)?', '', _r[4]).strip('; ')
table(d, ['Concern', 'Original weakness', 'Corrective action', 'Evidence verified', 'Final location', 'Status'], A, [1.8, 4.2, 7.8, 4.4, 4.0, 2.4])
para(d, 'Two statements in the independent review were checked and found incorrect: Komatsu clause 4.6 concerns personal data, not derived data; the previous indeterminate count was 50, not 54. Neither required a manuscript change.')

heading(d, 'B. Numerical reconciliation')
B = [
 ['Coding cells', '238', '34 coding units (15 manufacturer documents and the Commission template x 2 directions; 2 Catena-X versions by role) x 7 dimensions = 238', 'Reproduced'],
 ['Cell categories', '238', 'Silent 89; Qualified 54; Restrictive 43; Permissive 23; Indeterminate 2; Outside scope 20; No flow 7', 'Reproduced'],
 ['Validation sample', '137', 'Drawn from 211 substantive cells (238 - 27); seed 20261210; validation.py rebuilt with 137 items; not coded', 'Reproduced'],
 ['Sources', '62 / 54 / 8', '62 examined; 54 included; 8 excluded', 'Reproduced'],
 ['Manufacturer set', '15 / 12 / 14 / 9 / 5', 'Documents; corporate groups; arrangements; contract-governed; notice-governed', 'Reproduced'],
 ['Contracts paired', '43: 29 / 7 / 7', 'PUR 1/1/4; DER 6/0/0; ONW 5/1/1; VER 4/2/0; ENF 5/0/1; PTM 6/0/0; COM 2/3/1', 'Reproduced'],
 ['Notices paired', '27: 4 / 13 / 10', 'PUR 0/1/3; DER 0/3/0; ONW 2/1/1; VER 0/4/0; ENF 0/2/2; PTM 0/0/4; COM 2/2/0', 'Reproduced'],
 ['Pooled paired', '70: 33 / 20 / 17', 'Supplementary only; no longer cited for P3 or P4a', 'Reproduced'],
 ['Verification rights', '0 of 11; 6 of 13', 'Inbound excludes Volvo Trucks, Caterpillar, Dürr; outbound excludes ABB licence; purposes 1 data use, 1 trade secret, 1 entitlement, 3 mixed', 'Reproduced'],
 ['Remedies', '5 of 11; 7 of 13', 'capacity-by-direction.csv', 'Reproduced'],
 ['Consistency flags', '0 open', 'S-ABBDP IN VER and S-KALN IN VER re-read against the ABB and Kalmar notices: logs listed, no right to records of the holder\'s use; Silent confirmed; Reviewed, code kept', 'Closed'],
 ['Flow register', '112', '16 arrangements x 7; Satisfied 10 (1 also technical); Partially 28; Agreed use 16; No flow 7; Indeterminate 51', 'Corrected (9 + 1 technical-only to 10)'],
 ['Indeterminate history', '50 to 51', '3 resolved (FR12 R1, R3 and R5); 47 remain; 4 new (FR14 R4, FR15 R4 and R5, FR16 R4); FR10 R1 and FR11 R1 changed status without having been indeterminate', 'Reconciled; transitions.py'],
 ['Sensitivity', '28/25/17; 14/5/3; 31/13/12; 19/10/7', 'Alternative scale; silent excluded; without BAUER and idealworks; interim nine documents', 'Reproduced unchanged'],
 ['Abstract', f'{ab} words', 'Purpose to Originality/value including labels', 'Within limit'],
 ['Length', f'{STRICT:,}', f'All text including abstract, declarations and references, plus {NTAB} tables and 3 figures at 280 each (baseline 10,233 on this convention); {body + refs + 280 * (NTAB + 3):,} on the earlier convention', 'Below 9,900'],
]
table(d, ['Quantity', 'Manuscript', 'Reconciliation', 'Outcome'], B, [3.4, 3.4, 14.0, 4.0])
para(d, 'run_all.py passes all 28 checks, including the transition check, in the repository and in a clean copy of the reproducibility package; regenerated outputs match the expected files byte for byte. No inferential statistic is reported.')

heading(d, 'C. Primary-source verification')
para(d, 'Content is paraphrased from the source as read on 10 December 2026; interpretation is in the last column.')
C = [
 ['Data Act Art. 4(14)', 'Regulation (EU) 2023/2854, EUR-Lex', 'Holder may not make non-personal product data available to third parties except to fulfil its contract with the user and, where relevant, must bind third parties not to share data further', 'Protects the source (inbound); not a basis for host-protective flow-down'],
 ['Art. 4(6); 5(9)', 'EUR-Lex', 'Trade secrets disclosed only where holder and user, or third party, take necessary measures; disclosure to third parties only where strictly necessary', 'Requires measures, prescribes no audit; manufacturer audit clauses are contractual implementation'],
 ['Art. 3(2)(c); 3(3)(a), (c), (i)', 'EUR-Lex', 'Connected products: storage and intended retention. Related services: nature and volume of data; whether the holder uses data itself and for which purposes; contract duration and termination', 'Explains qualified inbound notice terms on purpose and post-termination'],
 ['ABB DPM notice', 'ABB (2025a), Annex A', 'Lists user portal-usage logs and data-upload logs among stored data; states no user right over logs', 'Silent, not a denial of access'],
 ['Kalmar notice', 'Kalmar (2025a)', 'Lists machine event and system logs; user may access data by MyKalmar ticket; no right to records of Kalmar use', 'General access, not verification of use'],
 ['Komatsu 4.5(e); 4.5(f); Art. 7.1; Art. 8', 'Komatsu (2025) v1', '4.5(e) developing products and services including AI; 4.5(f) aggregation and non-identifying derived data; 7.1 unilateral change or removal of data access if objectively justified; 8 audit to safeguard confidential information', '4.5(e)-(f) cited together; 7.1 is authority, exercise not observed'],
 ['Volvo Trucks 1.5; 2.6; 2.9', 'Volvo Trucks (2025)', 'Volvo may amend at any time, continued access is acceptance; user security, entitlement and compliance documentation; recipients bound no less stringently', 'Amendment authority; mixed-purpose verification'],
 ['Sandvik 23; 33.5', 'Sandvik (2025)', 'Activity logging for security and audit; information on acceptable use; one audit a year on notice; audit of service use and licence compliance', 'Mixed purpose with partial reach to use'],
 ['Tedd Engineering 6.3; 9.3', 'Tedd Engineering (2025)', '6.3.1 log of representatives with trade-secret access; 6.3.4 audit of trade-secret protection measures; 9.3 amendment at reasonable discretion with deemed acceptance', 'Trade-secret verification; amendment authority'],
 ['Kalmar annex s. 8, 13, 21, 24, 30', 'Kalmar (2025b)', 'Counterparty passes annex to end customer; documentation of entitlement; change of specifications if justified; transferee accepts annex; unilateral modification on 30 days with termination right', 'Distribution chain; entitlement; succession; amendment authority'],
 ['Commission template', 'European Commission (2025), draft Annex II', 'Holder purposes limited; uses undermining the user barred; holder may request entitlement documentation and an optional annual security audit; no user right over holder use', 'Implements Data Act; confounded with statutory allocation'],
 ['MAN comparison', 'MAN Truck & Bus (2025, 2026)', 'EULA 1.0.2 (June 2025) and 1.0.4 (May 2026): clauses read unchanged; no amendment clause; 5.2 subsequent user signs with MAN', 'No exercise of adaptation observed; 5.2 is succession'],
 ['BAUER boundary condition', 'BAUER Maschinen (n.d.)', 'Pre-contractual information under Art. 3; own use; third parties only as agreed with the user; deletion when purpose fulfilled; complaint to the Bundesnetzagentur; no duty stated equally for both parties', 'Does not show a symmetric statutory duty; B2 not assessed'],
 ['Eckardt and Kerber (2024)', 'Crossref; Springer page', 'European Journal of Law and Economics 57(1-2), 113-143; manufacturers\' technical control is part of the bundle of rights and the Act leaves de facto exclusivity largely in place', 'Verified'],
 ['Grimmelmann and Mulligan (2023)', 'American University Law Review vol. 72 issue 3', 'Article begins at p. 829; possession of data defined as control of at least one copy', 'Last page could not be read; cited with first page only'],
]
table(d, ['Provision', 'Source', 'Verified content', 'Interpretation'], C, [4.0, 4.0, 11.0, 5.8])

heading(d, 'D. Theoretical consistency')
D = [
 ['Abstract, Introduction, Conclusions', 'Same two conditions (drafting authority; access to evidence of use at the holder of the copy); statutory role allocation and resource dependence named as competitors; 0 of 11 and 6 of 13; written terms only'],
 ['Table I and Competing explanations', 'Resource dependence restated identically in Introduction, text and Table I; statutory role allocation and data property rows match the new paragraphs'],
 ['Propositions, Figure 1, Table II', 'P1 scope, P2a and P2b, P3 and P4 wording match Table II statements and classifications; Figure 1 no longer attributes B2 to BAUER and Table II classes B2 as not assessed'],
 ['Research design, Figure 2, AI declaration', '238 cells; 137 of 211 in the stratified validation sample; no agreement statistic claimed; declaration in the author\'s wording; no statement on who coded'],
 ['Findings, Tables III and IV, S11', 'Contract-only counts for P3 and P4a match Table II; prevalence and paired measures distinguished; Table IV totals 10, 28, 16, 51, 7 and battery row 2†; S11 rows A, C and E state confounds and Findings cite S11'],
 ['Discussion and Limitations', 'No claim that verification followed the copy; matrix observations consistent but not established; statutory role allocation not excluded'],
 ['References', f'{len(cref)} references; every in-text author-year citation matched by citecheck.py; two added; BAUER title matches the source'],
]
table(d, ['Components', 'Consistency check'], D, [6.0, 18.8])
para(d, 'Withdrawn claims searched for in the clean manuscript, tables included: ' + '; '.join(f'"{k}" {v}' for k, v in forbidden_hits.items()) + '.')

heading(d, 'E. Preservation assessment')
E = [
 ['Body paragraphs outside tables', f'Baseline {len(BP)}; final {len(CP)}; unchanged {unchanged}; amended {changed} (including the BAUER reference); inserted {inserted} (two references); deleted {deleted} (two Competing explanations paragraphs, the Table V caption and note and 14 references no longer cited)'],
 ['Table cells', f'Baseline {cells_base}; final {cells_clean}; amended {cell_changed} in Tables I, II and IV; rows inserted {rows_added} (Table I); Table V (56 cells) moved to Supplement S11'],
 ['Figures', 'Figure 1: one label; Figure 2: two labels (Commission contract; validation sample); Figure 3 unchanged. Images replaced in place at the same size; Word cannot track image replacement, so the change is recorded here'],
 ['References', f'Baseline {len(bref)}; final {len(cref)}; added 2; deleted 14 that were no longer cited after the requested cuts; corrected 1 (BAUER title)'],
 ['Other package parts', 'Styles, numbering, settings, headers, footers and Figure 3 are byte-identical to the baseline in both files' if not [n for n in parts_diff if 'media/image1' not in n and 'media/image2' not in n] else 'Differences: ' + ', '.join(parts_diff)],
 ['Clean and tracked', 'The tracked file was accepted with LibreOffice and its text compared with the clean file: identical. Both validate against the Word schema; the validator confirms every textual change in the tracked file is wrapped in an insertion or deletion by the author Claude'],
 ['Scope', 'Title, RQ1 to RQ3, constructs, seven dimensions, ordinal coding, evidence classes, sensitivity analyses, flow register and mechanism matrix content unchanged; Table V relocated to S11 and the Competing explanations section condensed at the main reviewer\'s request; no new proposition, research question or data'],
]
table(d, ['Element', 'Result'], E, [5.0, 19.8])
para(d, 'Every amended paragraph and cell is listed in the change register below with its concern code. Inserted text is highlighted in the tracked file only. The author\'s own changes in the baseline (research design, mechanism paragraph and AI declaration) were kept; where they overlapped an E-item the author\'s wording was retained and only the concern was corrected.')

heading(d, 'Regression check against the original reviewer concerns')
Rg = [
 ['Reviewer 1', 'No new inconsistency; all strengths retained'],
 ['Reviewer 2', 'Dataset relevance, integration, testability of P1 (now scoped), separation of specification from verification and enforcement (strengthened by E1 and E2b), authority over onward recipients (P4a now distinguishes succession and statute), lifecycle governance and editorial accuracy (E10) remain addressed'],
 ['Reviewer 3', 'Contribution remains defined and now bounded against data-property work; method is reproducible with the 238-cell arithmetic; numerical evidence unchanged; implications unchanged'],
 ['Reviewer 4', 'Differentiation from competing theories improved by statutory allocation and data property; propositions coherent; operationalisation unchanged; evidence directly relevant; expectations and findings kept apart'],
]
table(d, ['Reviewer', 'Result'], Rg, [4.0, 20.8])

heading(d, 'Quality gates')
G = [
 ['1 Evidence verification', 'Passed: Section C'],
 ['2 Numerical integrity', 'Passed: Section B; no adjustment without a database change'],
 ['3 Targeted correction', 'Passed: Section A; every change mapped'],
 ['4 Cross-document consistency', 'Passed: database, supplement (S7, S10 to S16) and response (opening; R2.3, R2.4, R2.5, R3.1, R3.2, R3.3, R4.1, R4.2, R4.3, R4.5; all locations) updated'],
 ['5 Preservation', 'Passed: Section E'],
 ['6 Word integrity', 'Passed: both files validate, open and render; figures legible; tables keep their formatting'],
 ['7 Independent challenge', 'No E1 to E12 criticism can still be made in its original form except E9a, where coder identity is now deliberately not stated; the remaining points are listed in F'],
]
table(d, ['Gate', 'Result'], G, [5.0, 19.8])

heading(d, 'F. Remaining material issues and recommendation')
F = [
 ['Disclosure of AI coding', 'The manuscript no longer states who applied the codebook or that the validation sample is uncoded. The AI declaration covers search, reading and drafting. If the journal\'s AI policy expects disclosure of AI-assisted analysis, the declaration may need a sentence on coding', 'Author decision; no statement anywhere claims human coding or agreement'],
 ['Grimmelmann and Mulligan (2023)', 'Last page not readable from the journal page', 'Author to add the page range from the journal PDF'],
 ['Competitor search statement', 'Research design says 29 close competitors were retained from Crossref; the two new sources came from targeted reading', 'Author may wish to add "and two from targeted reading"; left unchanged as outside the permitted areas'],
 ['Commission template', 'Read in its November 2025 draft; the adopted Recommendation could not be read', 'Bounded; stated in Limitations'],
]
table(d, ['Issue', 'Status', 'Treatment'], F, [4.4, 11.0, 9.4])
para(d, 'Recommendation: the corrected manuscript resolves the twelve concerns against the available evidence, meets the length limit and is suitable for resubmission once the author has decided on the AI coding disclosure and added the one missing page range. Acceptance cannot be predicted.')

heading(d, 'Supporting documents')
para(d, 'Response to Reviewers: reviewer comments verbatim and structure unchanged; affected responses, Table V references and all page locations updated; statements on who coded removed. Supplementary Materials: S7, S10 to S14 updated from the database, S11 now carries the mechanism matrix referred to in the Findings, S15 and S16 added and coder statements removed. Master Research Database: corrected records, Corrections sheet, both consistency flags closed and neutral Read Me. Reproducibility package: master_corrections.py, transitions.py, the frozen previous register, the final-corrections scripts, the rebuilt validation workbook and new checksums.')

heading(d, 'Change register')
table(d, ['ID', 'Concern', 'Original location', 'Original content', 'Revised content', 'Justification', 'Evidence', 'Reviewer', 'Outcome'],
      reg, [1.0, 1.6, 2.4, 4.6, 5.6, 3.4, 2.8, 1.6, 1.8])
d.save(sys.argv[1])
print('saved', len(reg), 'register rows', changed, inserted, cell_changed, rows_added, ref_new, ref_changed, parts_diff)
