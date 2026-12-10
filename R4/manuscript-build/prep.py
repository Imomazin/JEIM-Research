"""Prepare manuscript blocks (clean) and tracked operations against the consolidated R3 baseline."""
import csv, json, re, difflib
from collections import Counter

import os
BASE = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = open(BASE + 'manuscript-source.txt').read()
T = json.load(open(BASE + 'tables.json'))
_CANDIDATES = [os.environ.get('JEIM_INTERIM_CODING', ''), BASE + '../interim/directional-coding.csv',
               BASE + '../evidence/source-verification/directional-coding.csv',
               '/home/claude/jeim-research/R4/evidence/source-verification/directional-coding.csv']
CODING = list(csv.DictReader(open(next(c for c in _CANDIDATES if c and os.path.exists(c)))))
DIMS = ['PUR', 'DER', 'ONW', 'VER', 'ENF', 'PTM', 'COM']
DIMNAME = {'PUR': 'Purpose limitation', 'DER': 'Derived data and model use', 'ONW': 'Onward transfer and flow-down',
           'VER': 'Verification', 'ENF': 'Enforcement remedy', 'PTM': 'Post-termination', 'COM': 'Commercial position'}
CATS = ['Restrictive', 'Qualified', 'Silent', 'Permissive']
MAIN = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}

# ---------------------------------------------------------------- Table III from the master coding
import sys
for _m in (os.environ.get('JEIM_MASTER', ''), BASE + '../master', '/home/claude/jeim-research/R4/master'):
    if _m and os.path.exists(_m):
        sys.path.insert(0, _m)
        break
from master_coding import C as MC
ARR = ['S-KOM', 'S-VTR', 'S-ABBL', 'S-ABBDP', 'S-ABBMC', 'S-SAN', 'S-KALA', 'S-CAT', 'S-BAU', 'S-DUR', 'S-IDW',
       'S-BHS', 'S-MAN104', 'S-MPP']
NOTICES = ['S-ABBDP', 'S-ABBMC', 'S-BAU', 'S-DUR', 'S-IDW']
CONTRACTS = [x for x in ARR if x not in NOTICES]


def _pairs(docs, dims):
    p = Counter()
    for x in docs:
        for dim in dims:
            a, b = MC[(x, 'IN')][dim][0], MC[(x, 'OUT')][dim][0]
            if a in MAIN and b in MAIN:
                p['M' if MAIN[b] > MAIN[a] else 'E' if MAIN[b] == MAIN[a] else 'S'] += 1
    return p


def results_table():
    # reproduction check on the interim nine-document coding (uncorrected interim file)
    tot0 = {d: Counter() for d in ('SRC>MFR', 'MFR>USR')}
    for r in CODING:
        tot0[r['direction']].update(r[d] for d in DIMS if r[d] in CATS)
    assert tot0['MFR>USR']['Restrictive'] == 22 and sum(tot0['MFR>USR'].values()) == 57
    assert tot0['SRC>MFR']['Restrictive'] == 2 and sum(tot0['SRC>MFR'].values()) == 42
    fmt = lambda c: f"{c['Restrictive']} / {c['Qualified']} / {c['Silent']} / {c['Permissive']} ({sum(c[k] for k in CATS)})"
    pf = lambda p: f"{p['M']} / {p['E']} / {p['S']}"
    rows, tin, tout = [], Counter(), Counter()
    for dim in DIMS:
        ci = Counter(MC[(x, 'IN')][dim][0] for x in ARR)
        co = Counter(MC[(x, 'OUT')][dim][0] for x in ARR)
        tin.update(ci); tout.update(co)
        rows.append([DIMNAME[dim] + f' ({dim})', pf(_pairs(CONTRACTS, [dim])), pf(_pairs(NOTICES, [dim])), fmt(ci), fmt(co)])
    pc, pn, pa = _pairs(CONTRACTS, DIMS), _pairs(NOTICES, DIMS), _pairs(ARR, DIMS)
    rows.append(['All dimensions', pf(pc), pf(pn), fmt(tin), fmt(tout)])
    assert (pc['M'], pc['E'], pc['S']) == (29, 7, 7), pc
    assert (pn['M'], pn['E'], pn['S']) == (4, 13, 10), pn
    assert (pa['M'], pa['E'], pa['S']) == (33, 20, 17), pa
    return {'caption': 'Table III. Coded governance terms by dimension, direction and document type, fourteen manufacturer arrangements',
            'widths': [24, 15, 15, 23, 23],
            'header': ['Dimension', 'Contracts and terms (9): holder stronger / equal / source stronger',
                       'Notices (5): holder stronger / equal / source stronger',
                       'All, inbound (source protected): restrictive / qualified / silent / permissive (cells)',
                       'All, outbound (holder protected): restrictive / qualified / silent / permissive (cells)'],
            'rows': rows,
            'note': 'Note: Paired comparisons use the ordinal scale restrictive 3, qualified 2, silent 1, permissive 0; all fourteen arrangements together give 33 / 20 / 17. Cells coded indeterminate, outside scope or no flow are excluded. Sensitivity for all arrangements: alternative scale 28 / 25 / 17; silent cells excluded 14 / 5 / 3; without BAUER and idealworks 31 / 13 / 12. The Kalmar annex prevails over the Kalmar notice. Source: Master database, Coding and Analysis sheets.'}


TABLES = dict(T)
TABLES['results'] = results_table()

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
        name, cap, note = [x.strip() for x in chunk[9:].split('|')]
        blocks.append({'type': 'figure', 'path': BASE + name + '.png', 'caption': cap, 'note': note})
    elif chunk == '::references':
        blocks.append({'type': 'heading', 'text': 'References'})
        for r in REFS:
            blocks.append({'type': 'ref', 'text': r})
    else:
        blocks.append({'type': 'para', 'text': re.sub(r'\s*\n\s*', ' ', chunk)})
json.dump(blocks, open(BASE + 'blocks.json', 'w'), ensure_ascii=False, indent=0)

# ---------------------------------------------------------------- R3 baseline paragraphs
_R3 = os.environ.get('JEIM_R3_BASELINE', BASE + 'r3-baseline.txt')
if not os.path.exists(_R3):
    _R3 = '/home/claude/r3docx/r3-baseline.txt'
if not os.path.exists(_R3):
    print('Clean blocks written. Tracked file not prepared: the R3 baseline text is not distributed (set JEIM_R3_BASELINE).')
    raise SystemExit(0)
raw = open(_R3).read().split('\n\n')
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
