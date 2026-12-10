"""Descriptive analysis of the master coding. Writes CSV outputs to R4/outputs/master/.

Usage: python master_analysis.py  (run from any directory)
No inferential tests: documents cluster within organisations and ecosystems, so counts are
reported at document level, at arrangement level (contract over notice) and at independence-group level.
"""
import csv
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from master_coding import C, DIMS  # noqa: E402
from master_data import SOURCES, ARRANGEMENTS  # noqa: E402

OUT = os.path.join(HERE, '..', 'outputs', 'master')
os.makedirs(OUT, exist_ok=True)

MAIN = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}
ALT = {'Restrictive': 2, 'Qualified': 1, 'Silent': 0, 'Permissive': 0}
CATS = ['Restrictive', 'Qualified', 'Silent', 'Permissive', 'Indeterminate', 'Outside scope', 'No flow']

SRC = {s[0]: s for s in SOURCES}
ARR_OF = {}
for a in ARRANGEMENTS:
    for sid in a[12].split('; '):
        ARR_OF[sid] = a[0]
GROUP_OF = {a[0]: a[13] for a in ARRANGEMENTS}
CONFIG_OF = {a[0]: a[4] for a in ARRANGEMENTS}

DIRECTIONAL = sorted({doc for doc, d in C if d in ('IN', 'OUT')} - {'S-MCT'})


def write(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def distribution(docs):
    rows = []
    for d in ('IN', 'OUT'):
        cnt = Counter(C[(doc, d)][dim][0] for doc in docs for dim in DIMS)
        rows.append([d] + [cnt.get(c, 0) for c in CATS] + [sum(cnt.values())])
    return rows


def paired(docs, scale):
    m = e = s = 0
    detail = []
    for doc in docs:
        for dim in DIMS:
            a = C[(doc, 'IN')][dim][0]
            b = C[(doc, 'OUT')][dim][0]
            if a in scale and b in scale:
                if scale[b] > scale[a]:
                    r = 'Outbound stronger'; m += 1
                elif scale[b] == scale[a]:
                    r = 'Equal'; e += 1
                else:
                    r = 'Inbound stronger'; s += 1
                detail.append([doc, dim, a, b, r])
    return (m, e, s), detail


def main():
    summary = []
    # 1. document level, all directional documents
    rows = distribution(DIRECTIONAL)
    write('distribution-document-level.csv', ['Direction'] + CATS + ['Cells'], rows)
    (m, e, s), detail = paired(DIRECTIONAL, MAIN)
    write('paired-document-level.csv', ['Document', 'Dimension', 'Inbound', 'Outbound', 'Result'], detail)
    summary.append(['Document level, main scale', len(DIRECTIONAL), m, e, s])
    m2, _ = paired(DIRECTIONAL, ALT)
    summary.append(['Document level, alternative scale', len(DIRECTIONAL), *m2])
    # 2. R3/R4-interim nine-document set (reproduction)
    nine = ['S-KOM', 'S-VTR', 'S-ABBL', 'S-SAN', 'S-KALN', 'S-CAT', 'S-BAU', 'S-DUR', 'S-IDW']
    summary.append(['Interim nine-document set, main scale (as corrected)', 9, *paired(nine, MAIN)[0]])
    first = ['S-KOM', 'S-VTR', 'S-ABBL', 'S-ABBDP', 'S-ABBMC', 'S-SAN', 'S-KALA', 'S-CAT', 'S-BAU', 'S-DUR', 'S-IDW']
    summary.append(['First expansion, eleven arrangements', 11, *paired(first, MAIN)[0]])
    # 3. arrangement level: contract over notice; historical and template documents excluded
    arr_docs = [d for d in DIRECTIONAL if d != 'S-KALN']
    summary.append(['Arrangement level (annex over notice), main scale', len(arr_docs), *paired(arr_docs, MAIN)[0]])
    # 4. contractual documents only (exclude pre-contractual notices)
    notices = {d for d in DIRECTIONAL if SRC[d][3] in ('Pre-contractual notice', 'Data notice')}
    tmpl = ['S-MCT']
    summary.append(['Commission model terms (template implementing the Data Act)', 1, *paired(tmpl, MAIN)[0]])
    notice_only = [d for d in arr_docs if d in notices]
    summary.append(['Notices only, main scale', len(notice_only), *paired(notice_only, MAIN)[0]])
    # matched comparison: Kalmar notice against Kalmar annex for the same arrangement
    match = []
    for dr in ('IN', 'OUT'):
        for dim in DIMS:
            a, b = C[('S-KALN', dr)][dim][0], C[('S-KALA', dr)][dim][0]
            match.append([dr, dim, a, b, 'Same' if a == b else 'Different'])
    write('matched-kalmar-notice-annex.csv', ['Direction', 'Dimension', 'Notice', 'Annex', 'Result'], match)
    contracts = [d for d in arr_docs if d not in notices]
    summary.append(['Contracts and terms only, main scale', len(contracts), *paired(contracts, MAIN)[0]])
    # 5. drop statutory-mirroring boundary cases
    no_bound = [d for d in arr_docs if d not in ('S-BAU', 'S-IDW')]
    summary.append(['Arrangement level excluding BAUER and idealworks', len(no_bound), *paired(no_bound, MAIN)[0]])
    # 6. silence treated as indeterminate (only Restrictive, Qualified, Permissive compared)
    strict = {'Restrictive': 2, 'Qualified': 1, 'Permissive': 0}
    summary.append(['Arrangement level, silent cells excluded', len(arr_docs), *paired(arr_docs, strict)[0]])
    write('paired-summary.csv', ['Analysis', 'Documents', 'Outbound stronger', 'Equal', 'Inbound stronger'], summary)

    # 7. by dimension, arrangement level
    dim_rows = []
    for dim in DIMS:
        cnt = Counter()
        for doc in arr_docs:
            a, b = C[(doc, 'IN')][dim][0], C[(doc, 'OUT')][dim][0]
            if a in MAIN and b in MAIN:
                cnt['M' if MAIN[b] > MAIN[a] else 'E' if MAIN[b] == MAIN[a] else 'S'] += 1
        dim_rows.append([dim, cnt['M'], cnt['E'], cnt['S']])
    write('paired-by-dimension.csv', ['Dimension', 'Outbound stronger', 'Equal', 'Inbound stronger'], dim_rows)

    # 8. independence-group level: majority direction per group
    grp = defaultdict(Counter)
    for doc in arr_docs:
        g = GROUP_OF[ARR_OF[doc]]
        for dim in DIMS:
            a, b = C[(doc, 'IN')][dim][0], C[(doc, 'OUT')][dim][0]
            if a in MAIN and b in MAIN:
                grp[g]['M' if MAIN[b] > MAIN[a] else 'E' if MAIN[b] == MAIN[a] else 'S'] += 1
    g_rows = []
    for g, c in sorted(grp.items()):
        lean = 'Outbound' if c['M'] > c['S'] else 'Inbound' if c['S'] > c['M'] else 'Balanced'
        g_rows.append([g, c['M'], c['E'], c['S'], lean])
    write('paired-by-group.csv', ['Independence group', 'Outbound stronger', 'Equal', 'Inbound stronger', 'Net lean'], g_rows)

    # 9. configuration level
    cfg = defaultdict(Counter)
    for doc in arr_docs:
        k = CONFIG_OF[ARR_OF[doc]]
        for dim in DIMS:
            a, b = C[(doc, 'IN')][dim][0], C[(doc, 'OUT')][dim][0]
            if a in MAIN and b in MAIN:
                cfg[k]['M' if MAIN[b] > MAIN[a] else 'E' if MAIN[b] == MAIN[a] else 'S'] += 1
    write('paired-by-configuration.csv', ['Configuration', 'Outbound stronger', 'Equal', 'Inbound stronger'],
          [[k, c['M'], c['E'], c['S']] for k, c in sorted(cfg.items())])

    # 10. verification and enforcement capacity by direction (Restrictive or Qualified = some capacity)
    cap = []
    for dim in ('VER', 'ENF'):
        for d in ('IN', 'OUT'):
            docs = [doc for doc in arr_docs if C[(doc, d)][dim][0] in MAIN]
            some = sum(C[(doc, d)][dim][0] in ('Restrictive', 'Qualified') for doc in docs)
            cap.append([dim, d, len(docs), some])
    write('capacity-by-direction.csv', ['Dimension', 'Direction', 'Documents governing the direction', 'With some capacity'], cap)

    # 11. role-based ecosystem rules (no organisational direction)
    role = [[doc] + [C[(doc, 'ROLE')][dim][0] for dim in DIMS] for doc, d in sorted(C) if d == 'ROLE']
    write('ecosystem-role-coding.csv', ['Document'] + DIMS, role)

    for r in summary:
        print(r)
    for r in dim_rows:
        print(r)
    for r in g_rows:
        print(r)
    for r in cap:
        print(r)


if __name__ == '__main__':
    main()
