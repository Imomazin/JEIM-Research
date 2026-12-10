"""Prepare manuscript blocks (clean) and tracked operations against the consolidated R3 baseline."""
import csv, json, re, difflib
from collections import Counter

BASE = '/home/claude/r4/'
SRC = open(BASE + 'manuscript-source.txt').read()
T = json.load(open(BASE + 'tables.json'))
CODING = list(csv.DictReader(open('/home/claude/jeim-research/R4/evidence/source-verification/directional-coding.csv')))
DIMS = ['PUR', 'DER', 'ONW', 'VER', 'ENF', 'PTM', 'COM']
DIMNAME = {'PUR': 'Purpose limitation', 'DER': 'Derived data and model use', 'ONW': 'Onward transfer and flow-down',
           'VER': 'Verification', 'ENF': 'Enforcement remedy', 'PTM': 'Post-termination', 'COM': 'Commercial position'}
CATS = ['Restrictive', 'Qualified', 'Silent', 'Permissive']
MAIN = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}

# ---------------------------------------------------------------- Table III from the coding
def results_table():
    rows = []
    tot = {d: Counter() for d in ('SRC>MFR', 'MFR>USR')}
    pair = Counter()
    for dim in DIMS:
        cells = {}
        for dirn in ('SRC>MFR', 'MFR>USR'):
            c = Counter(r[dim] for r in CODING if r['direction'] == dirn and r[dim] in CATS)
            tot[dirn].update(c)
            n = sum(c.values())
            cells[dirn] = (c, n)
        p = Counter()
        docs = {r['doc_id'] for r in CODING}
        for d in sorted(docs):
            a = [r for r in CODING if r['doc_id'] == d and r['direction'] == 'SRC>MFR']
            b = [r for r in CODING if r['doc_id'] == d and r['direction'] == 'MFR>USR']
            if a and b and a[0][dim] in MAIN and b[0][dim] in MAIN:
                x, y = MAIN[a[0][dim]], MAIN[b[0][dim]]
                p['M' if y > x else 'S' if x > y else 'E'] += 1
        pair.update(p)
        fmt = lambda c, n: f"{c['Restrictive']} / {c['Qualified']} / {c['Silent']} / {c['Permissive']} ({n})"
        rows.append([DIMNAME[dim] + f' ({dim})', fmt(*cells['SRC>MFR']), fmt(*cells['MFR>USR']),
                     f"{p['M']} / {p['E']} / {p['S']}"])
    fmt2 = lambda c: f"{c['Restrictive']} / {c['Qualified']} / {c['Silent']} / {c['Permissive']} ({sum(c.values())})"
    rows.append(['All dimensions', fmt2(tot['SRC>MFR']), fmt2(tot['MFR>USR']), f"{pair['M']} / {pair['E']} / {pair['S']}"])
    assert (pair['M'], pair['E'], pair['S']) == (19, 10, 7), pair
    assert tot['MFR>USR']['Restrictive'] == 22 and sum(tot['MFR>USR'].values()) == 57
    assert tot['SRC>MFR']['Restrictive'] == 2 and sum(tot['SRC>MFR'].values()) == 42
    return {'caption': 'Table III. Coded governance terms by dimension and flow direction, nine published documents',
            'widths': [28, 26, 26, 20],
            'header': ['Dimension', 'Source to manufacturer: restrictive / qualified / silent / permissive (cells)',
                       'Manufacturer to user: restrictive / qualified / silent / permissive (cells)',
                       'Paired comparisons: manufacturer stronger / equal / source stronger'],
            'rows': rows,
            'note': 'Note: Cells coded outside scope or no flow are excluded from the counts. Paired comparisons use the six documents coded in both directions and the main ordinal scale (restrictive 3, qualified 2, silent 1, permissive 0); on the sensitivity scale the totals are 18, 11 and 7. Codes describe published terms. Source: Coding of ABB (n.d.), BAUER Maschinen (n.d.), Caterpillar (n.d.), Dürr Systems (n.d.), idealworks (2025), Kalmar (2025), Komatsu (2025), Sandvik (2025) and Volvo Trucks (2025); see Appendix B.'}


def coding_table():
    short = {'Restrictive': 'R', 'Qualified': 'Q', 'Silent': 'S', 'Permissive': 'P', 'Outside scope': 'O', 'No flow': 'N'}
    cite = {'KOM': 'Komatsu (2025)', 'VTR': 'Volvo Trucks (2025)', 'ABBL': 'ABB (n.d.)', 'SAN': 'Sandvik (2025)',
            'KAL': 'Kalmar (2025)', 'CAT': 'Caterpillar (n.d.)', 'BAU': 'BAUER Maschinen (n.d.)',
            'DUR': 'Dürr Systems (n.d.)', 'IDW': 'idealworks (2025)'}
    rows = []
    for r in CODING:
        rows.append([cite[r['doc_id']], r['doc_type'], 'Source to manufacturer' if r['direction'] == 'SRC>MFR' else 'Manufacturer to user']
                    + [short[r[d]] for d in DIMS] + [r['locators'] if r['locators'] != 'n/a' else ''])
    return {'caption': 'Table BI. Direction-specific codes for each document',
            'widths': [14, 12, 12] + [4] * 7 + [30],
            'header': ['Document', 'Type', 'Direction'] + DIMS + ['Locators'],
            'rows': rows,
            'note': 'Note: R restrictive; Q qualified; S silent; P permissive; O outside scope; N no flow. Dimensions as in Table AI. Locators are clauses or passages of the cited document. Source: Coded for this paper.'}


TABLES = dict(T)
TABLES['results'] = results_table()
TABLES['coding'] = coding_table()

# ---------------------------------------------------------------- blocks
REFS = [l.strip() for l in open(BASE + 'references.txt') if l.strip()]
blocks = []
for chunk in re.split(r'\n\s*\n', SRC.strip()):
    chunk = chunk.strip()
    if chunk.startswith('::title '):
        blocks.append({'type': 'title', 'text': chunk[8:]})
    elif chunk.startswith('::heading '):
        blocks.append({'type': 'heading', 'text': chunk[10:]})
    elif chunk.startswith('::table '):
        k = chunk[8:].strip()
        blocks.append({'type': 'table', **TABLES[k]})
    elif chunk.startswith('::figure'):
        blocks.append({'type': 'figure', 'path': BASE + 'figure1.png',
                       'caption': 'Figure 1. Directional governance asymmetry: conditions, direction-specific capacity, attenuation and boundary conditions',
                       'note': 'Note: P1 to P5 mark the propositions. The figure shows expected relationships, not established ones. Source: Developed for this paper.'})
    elif chunk == '::references':
        blocks.append({'type': 'heading', 'text': 'References'})
        for r in REFS:
            blocks.append({'type': 'ref', 'text': r})
    else:
        blocks.append({'type': 'para', 'text': re.sub(r'\s*\n\s*', ' ', chunk)})
json.dump(blocks, open(BASE + 'blocks.json', 'w'), ensure_ascii=False, indent=0)

# ---------------------------------------------------------------- R3 baseline paragraphs
raw = open('/home/claude/r3docx/r3-baseline.txt').read().split('\n\n')
start = next(i for i, p in enumerate(raw) if p.startswith('Structured Abstract'))
r3 = []
for p in raw[start:]:
    p = p.strip()
    if not p or p.startswith('+--') or re.match(r'^Insert (Table|Figure)', p) or re.match(r'^\[\]', p):
        continue
    p = re.sub(r'Journal of Enterprise Information Management', '', p).strip()
    p = re.sub(r'Page \d+ of \d+', '', p).strip()
    p = re.sub(r'\s+([,.;:])', r'\1', p)
    p = re.sub(r'\s+', ' ', p)
    if not p:
        continue
    if r3 and not re.search(r'[.:?)"”]$', r3[-1]) and (p[:1].islower() or p[:1] in '(,;'):
        r3[-1] = r3[-1] + ' ' + p
    else:
        r3.append(p)
json.dump(r3, open(BASE + 'r3-paragraphs.json', 'w'), ensure_ascii=False, indent=0)


# ---------------------------------------------------------------- alignment for tracked version
def plain(b):
    if b['type'] in ('para', 'heading', 'title', 'ref'):
        return re.sub(r'\*\*', '', b['text'])
    if b['type'] in ('table', 'figure'):
        return b['caption']
    return ''


def sim(a, b):
    wa, wb = a.lower().split(), b.lower().split()
    if not wa or not wb:
        return 0.0
    return difflib.SequenceMatcher(None, wa, wb, autojunk=False).ratio()


r4t = [plain(b) for b in blocks]
n, m = len(r3), len(r4t)
S = [[0.0] * (m + 1) for _ in range(n + 1)]
for i in range(n):
    for j in range(m):
        if blocks[j]['type'] in ('table', 'figure'):
            continue
        # cheap filter on shared vocabulary before the exact ratio
        sa, sb = set(r3[i].lower().split()), set(r4t[j].lower().split())
        if len(sa & sb) / max(1, min(len(sa), len(sb))) < 0.4:
            continue
        S[i][j] = sim(r3[i], r4t[j])
TH = 0.28
D = [[0.0] * (m + 1) for _ in range(n + 1)]
P = [[None] * (m + 1) for _ in range(n + 1)]
for i in range(n + 1):
    for j in range(m + 1):
        if i == 0 and j == 0:
            continue
        best, arg = -1, None
        if i > 0 and D[i - 1][j] > best:
            best, arg = D[i - 1][j], 'del'
        if j > 0 and D[i][j - 1] > best:
            best, arg = D[i][j - 1], 'ins'
        if i > 0 and j > 0 and S[i - 1][j - 1] >= TH and D[i - 1][j - 1] + S[i - 1][j - 1] > best:
            best, arg = D[i - 1][j - 1] + S[i - 1][j - 1], 'match'
        D[i][j], P[i][j] = best, arg
ops = []
i, j = n, m
while i > 0 or j > 0:
    a = P[i][j]
    if a == 'match':
        ops.append(('match', i - 1, j - 1)); i -= 1; j -= 1
    elif a == 'del':
        ops.append(('del', i - 1, None)); i -= 1
    else:
        ops.append(('ins', None, j - 1)); j -= 1
ops.reverse()


def tokens(s):
    return re.findall(r'\S+\s*', s)


tracked = []
for op, i, j in ops:
    if op == 'del':
        tracked.append({'type': 'para', 'segs': [['del', r3[i]]]})
    elif op == 'ins':
        b = dict(blocks[j]); b['tracked'] = 'ins'; tracked.append(b)
    else:
        b = blocks[j]
        old, new = tokens(r3[i]), tokens(b['text'].replace('**', ''))
        segs = []
        for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, [t.strip() for t in old], [t.strip() for t in new], autojunk=False).get_opcodes():
            if tag == 'equal':
                segs.append(['eq', ''.join(new[b1:b2])])
            else:
                if a2 > a1:
                    segs.append(['del', ''.join(old[a1:a2])])
                if b2 > b1:
                    segs.append(['ins', ''.join(new[b1:b2])])
        tracked.append({'type': b['type'] if b['type'] != 'ref' else 'ref', 'segs': segs})
json.dump(tracked, open(BASE + 'tracked.json', 'w'), ensure_ascii=False, indent=0)
c = Counter(o for o, _, _ in ops)
print('R3 paragraphs', n, 'R4 blocks', m, 'ops', dict(c))
print('matched pairs:', [(round(S[i][j], 2), r4t[j][:50]) for o, i, j in ops if o == 'match'][:60])
