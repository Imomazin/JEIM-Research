"""Human coding validation package.

python validation.py build OUT.xlsx     builds the blind validation workbook (stratified sample)
python validation.py score IN.xlsx      computes agreement once a human has filled the Coding sheet

Agreement measures: raw agreement, Cohen's kappa (nominal), linearly weighted kappa on the ordinal
scale restrictive > qualified > silent > permissive, and Krippendorff's alpha (nominal, two coders).
No result is produced unless every sampled item has a human code.
"""
import os
import random
import sys
from collections import Counter, defaultdict

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from master_coding import C, DIMS  # noqa: E402
from master_data import SOURCES  # noqa: E402

CATS = ['Restrictive', 'Qualified', 'Silent', 'Permissive', 'Indeterminate', 'Outside scope', 'No flow']
ORD = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}
QUESTION = {
    'PUR': 'Is the recipient limited to stated purposes?',
    'DER': 'Is creation, use or sale of derived data or trained models restricted?',
    'ONW': 'Must further recipients be bound, and how far down?',
    'VER': 'Does the protected party hold an audit, record, log, documentation or reporting right over the recipient?',
    'ENF': 'Is there a remedy specific to breach of the obligation (beyond statutory complaint or general termination)?',
    'PTM': 'Are use and retention after termination limited?',
    'COM': 'Is the protected party\'s commercial position or trade secrets protected against the recipient?',
}
DIRTEXT = {'IN': 'Inbound: data from the customer\'s asset to the host and onwards; protects the customer as source',
           'OUT': 'Outbound: data from the data holder to the user or a user-designated recipient; protects the holder',
           'ROLE': 'Role-based: binds whichever party consumes; protects the provider'}
CONTRADICTORY = {'S-BAU', 'S-BHS', 'S-KALA', 'S-DUR'}
FONT = 'Calibri Light'
GREY = PatternFill('solid', fgColor='EDEDED')
HEAD = PatternFill('solid', fgColor='D9D9D9')


def doctype(doc):
    t = {s[0]: s[3] for s in SOURCES}[doc]
    if 'notice' in t.lower():
        return 'Notice'
    if doc == 'S-MCT':
        return 'Template'
    if doc.startswith('S-CX') or doc.startswith('S-IDS') or doc == 'S-DCM':
        return 'Ecosystem rule'
    return 'Contract or terms'


def sample(seed=20261210, per_stratum=3):
    rng = random.Random(seed)
    strata = defaultdict(list)
    for (doc, d), cells in sorted(C.items()):
        for dim in DIMS:
            if cells[dim][0] in ('Outside scope', 'No flow'):
                continue
            strata[(dim, d, doctype(doc))].append((doc, d, dim))
    chosen = []
    for k in sorted(strata):
        items = strata[k]
        rng.shuffle(items)
        chosen += items[:per_stratum]
    # every cell of the contradictory and boundary documents
    for (doc, d), cells in sorted(C.items()):
        if doc in CONTRADICTORY:
            for dim in DIMS:
                if (doc, d, dim) not in chosen and cells[dim][0] not in ('Outside scope', 'No flow'):
                    chosen.append((doc, d, dim))
    rng.shuffle(chosen)
    return chosen


def style(ws, widths):
    ws.sheet_view.showGridLines = False
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    for i, row in enumerate(ws.iter_rows(), 1):
        for c in row:
            c.font = Font(name=FONT, size=10.5, bold=(i == 1), color='000000')
            c.alignment = Alignment(wrap_text=True, vertical='top')
            if i == 1:
                c.fill = HEAD
            elif i % 2 == 1:
                c.fill = GREY
    ws.freeze_panes = 'B2'


def build(path):
    src = {s[0]: s for s in SOURCES}
    items = sample()
    wb = Workbook()
    ins = wb.active
    ins.title = 'Instructions'
    for line in [
        ['Purpose', 'Independent human check of a stratified sample of governance codes for the JEIM fourth revision.'],
        ['Blinding', 'Code every item on the Coding sheet before opening the sheet Original Codes. Do not consult the master database.'],
        ['Procedure', 'Open the URL, find the locator, read the clause in full and answer the question for the stated direction. Choose one category. Record confidence (1 low to 5 high) and note any ambiguity or a better locator.'],
        ['Categories', 'Restrictive: the recipient is limited to named uses, bound to terms no less strict, subject to audit or logging, faces a specific remedy or must delete data. Qualified: a limit exists but is broad, one tier deep, by reasonable efforts, by documentation on request or by statutory complaint only. Silent: the document governs the direction but says nothing on the question; silence is not permission. Permissive: the document expressly grants the use. Indeterminate: the text does not allow a category. Outside scope: the document does not govern the direction. No flow: no data travel in that direction.'],
        ['Source text', 'Source text is not reproduced here because the documents are copyrighted. Short quotations may be entered by the coder for the record.'],
        ['Sample', f'{len(items)} items: up to three per stratum of dimension x direction x document type, plus every cell of the contradictory and boundary documents (BAUER, BHS, Kalmar annex, Dürr). Seed 20261210.'],
        ['Scoring', 'Save the workbook and run: python validation.py score <file>. The script reports raw agreement, Cohen\'s kappa, linearly weighted kappa and Krippendorff\'s alpha overall and by dimension. It stops if any human code is missing.'],
        ['Integrity', 'Codes in Original Codes were made by Claude (Anthropic). No human has yet coded these items. Agreement statistics must only be reported from genuine human coding.'],
    ]:
        ins.append(line)
    ins.insert_rows(1)
    ins['A1'], ins['B1'] = 'Item', 'Description'
    style(ins, [16, 120])
    ws = wb.create_sheet('Coding')
    ws.append(['Item', 'Source ID', 'Document', 'Organisation', 'URL', 'Locator', 'Direction', 'Dimension', 'Question',
               'Relevant source text (optional, short)', 'Human code', 'Confidence (1-5)', 'Ambiguity or comment'])
    for k, (doc, d, dim) in enumerate(items, 1):
        s = src[doc]
        loc = C[(doc, d)][dim][1] or 'Whole document'
        ws.append([f'V{k:03d}', doc, s[1], s[2], s[8], loc, DIRTEXT[d], dim, QUESTION[dim], '', '', '', ''])
    dv = DataValidation(type='list', formula1='"' + ','.join(CATS) + '"', allow_blank=True)
    dv2 = DataValidation(type='list', formula1='"1,2,3,4,5"', allow_blank=True)
    ws.add_data_validation(dv); ws.add_data_validation(dv2)
    dv.add(f'K2:K{len(items) + 1}'); dv2.add(f'L2:L{len(items) + 1}')
    style(ws, [8, 11, 30, 18, 36, 16, 30, 10, 36, 30, 14, 12, 30])
    ws.auto_filter.ref = f'A1:M{len(items) + 1}'
    oc = wb.create_sheet('Original Codes')
    oc.append(['Item', 'Source ID', 'Direction', 'Dimension', 'Claude code', 'Claude justification'])
    for k, (doc, d, dim) in enumerate(items, 1):
        cat, loc, why = C[(doc, d)][dim]
        oc.append([f'V{k:03d}', doc, d, dim, cat, why])
    style(oc, [8, 11, 9, 10, 14, 70])
    oc.sheet_state = 'hidden'
    strat = wb.create_sheet('Sample Strata')
    strat.append(['Dimension', 'Direction', 'Document type', 'Items'])
    cnt = Counter((dim, d, doctype(doc)) for doc, d, dim in items)
    for k in sorted(cnt):
        strat.append(list(k) + [cnt[k]])
    style(strat, [12, 10, 18, 8])
    for w in wb.worksheets:
        w.sheet_properties.tabColor = 'BFBFBF'
    wb.save(path)
    print('validation items', len(items))


def kappa(a, b, cats, weights=None):
    n = len(a)
    idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    obs = [[0] * k for _ in range(k)]
    for x, y in zip(a, b):
        obs[idx[x]][idx[y]] += 1
    ra = [sum(obs[i]) / n for i in range(k)]
    rb = [sum(obs[i][j] for i in range(k)) / n for j in range(k)]
    w = weights or [[0 if i == j else 1 for j in range(k)] for i in range(k)]
    po = sum(w[i][j] * obs[i][j] / n for i in range(k) for j in range(k))
    pe = sum(w[i][j] * ra[i] * rb[j] for i in range(k) for j in range(k))
    return 1 - po / pe if pe else float('nan')


def alpha_nominal(a, b):
    vals = a + b
    n = len(vals)
    cnt = Counter(vals)
    do = sum(1 for x, y in zip(a, b) if x != y) * 2 / n
    de = sum(cnt[c] * (n - cnt[c]) for c in cnt) / (n * (n - 1))
    return 1 - do / de if de else float('nan')


def score(path):
    wb = load_workbook(path)
    ws, oc = wb['Coding'], wb['Original Codes']
    human = {r[0]: (r[7], r[10]) for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}
    orig = {r[0]: r[4] for r in oc.iter_rows(min_row=2, values_only=True) if r[0]}
    missing = [k for k, v in human.items() if v[1] not in CATS]
    if missing:
        print(f'Not scored: {len(missing)} of {len(human)} items have no valid human code.')
        return
    keys = sorted(human)
    a, b = [orig[k] for k in keys], [human[k][1] for k in keys]
    agree = sum(x == y for x, y in zip(a, b)) / len(a)
    print(f'items {len(a)}; raw agreement {agree:.3f}; Cohen kappa {kappa(a, b, CATS):.3f}; Krippendorff alpha (nominal) {alpha_nominal(a, b):.3f}')
    oa = [(x, y) for x, y in zip(a, b) if x in ORD and y in ORD]
    if oa:
        oc4 = ['Restrictive', 'Qualified', 'Silent', 'Permissive']
        w = [[abs(i - j) / 3 for j in range(4)] for i in range(4)]
        print(f'ordinal items {len(oa)}; linearly weighted kappa {kappa([x for x, _ in oa], [y for _, y in oa], oc4, w):.3f}')
    for dim in DIMS:
        ks = [k for k in keys if human[k][0] == dim]
        if ks:
            print(dim, len(ks), f'agreement {sum(orig[k] == human[k][1] for k in ks) / len(ks):.3f}')


if __name__ == '__main__':
    {'build': build, 'score': score}[sys.argv[1]](sys.argv[2])
