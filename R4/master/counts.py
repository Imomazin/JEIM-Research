"""Reconcile every count reported in the manuscript and deliverables. Writes R4/outputs/master/counts.csv."""
import csv
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from master_coding import C, DIMS  # noqa: E402
from master_data import ARRANGEMENTS, ARCHIVE_RESOLUTION, SOURCES  # noqa: E402
from master_other import FLOWS  # noqa: E402
from master_register import applications  # noqa: E402

MAIN = {'Restrictive': 3, 'Qualified': 2, 'Silent': 1, 'Permissive': 0}
ALT = {'Restrictive': 2, 'Qualified': 1, 'Silent': 0, 'Permissive': 0}
MFR_DOCS = ['S-KOM', 'S-VTR', 'S-ABBL', 'S-ABBDP', 'S-ABBMC', 'S-SAN', 'S-KALN', 'S-KALA', 'S-CAT', 'S-BAU', 'S-DUR',
            'S-IDW', 'S-BHS', 'S-MAN104', 'S-MPP']
ARR = [d for d in MFR_DOCS if d != 'S-KALN']
ECO = ['S-CXDEG24', 'S-CXDEG25', 'S-CXCON', 'S-CX0152', 'S-DCM', 'S-IDS5', 'S-IDS6', 'S-IDSRB', 'S-HNK', 'S-CX0123',
       'S-CX0136', 'S-CX0131', 'S-CX0163', 'S-CX0135', 'S-CXGOV', 'S-CXCAF', 'S-CXONB', 'S-DCMBP', 'S-PCFKIT',
       'S-MATKIT', 'S-IDSPP', 'S-IDSRBI']
APP = ['S-SCSN', 'S-BMWCX', 'S-CXQM', 'S-CXKOL', 'S-BMWPCF', 'S-FLEX', 'S-TSYS', 'S-FX', 'S-DFA', 'S-SITRA',
       'S-THINKIT', 'S-SIEMENS', 'S-MODPROD', 'S-CFXUC']


def pairs(docs, scale):
    c = Counter()
    for x in docs:
        for d in DIMS:
            a, b = C[(x, 'IN')][d][0], C[(x, 'OUT')][d][0]
            if a in scale and b in scale:
                c['M' if scale[b] > scale[a] else 'E' if scale[b] == scale[a] else 'S'] += 1
    return c


def main():
    inc = [s for s in SOURCES if s[11].startswith('Included')]
    exc = [s for s in SOURCES if not s[11].startswith('Included')]
    groups = {a[13] for a in ARRANGEMENTS if any(sid in ARR for sid in a[12].split('; '))}
    mfr_codes = sum(1 for (doc, d) in C if doc in MFR_DOCS) * 7
    in_scope = sum(1 for (doc, d), cells in C.items() if doc in ARR for dim in DIMS if cells[dim][0] in MAIN)
    p = pairs(ARR, MAIN)
    pa = pairs(ARR, ALT)
    fr = applications()
    st = Counter(r[6] for r in fr)
    rows = [
        ['Candidate sources in the author\'s acquisition manifest', 59, 'archive-manifest.json entries'],
        ['Unique sources examined (register rows, including new sources)', len(SOURCES), 'Sheet A'],
        ['Sources included as evidence', len(inc), 'Inclusion begins "Included"'],
        ['Sources excluded after access', len(exc), 'Unreadable, out of scope or no governance content'],
        ['Manifest items not coded (unavailable, duplicate or not used)', sum(1 for r in ARCHIVE_RESOLUTION if r[4] == 'Not coded'), 'Sheet H'],
        ['Manufacturer documents coded', len(MFR_DOCS), 'Including Kalmar notice; excluding MAN 1.0.2 (comparison only)'],
        ['Manufacturer arrangements (contract prevails over notice)', len(ARR), 'Unit of the paired analysis'],
        ['Independent corporate groups among manufacturer arrangements', len(groups), 'Independence groups'],
        ['Ecosystem rules and specifications included', len(ECO), 'Classes E and F'],
        ['Application reports included', len(APP), 'Classes B, C and G'],
        ['Arrangement records in sheet B', len(ARRANGEMENTS), 'All settings'],
        ['Directional flow records in sheet C', len(FLOWS), 'Coded flows'],
        ['Governance coding cells (documents x directions x dimensions)', len(C) * 7, 'Sheet D, all coded documents'],
        ['Governance coding cells for manufacturer documents', mfr_codes, '15 documents x 2 directions x 7'],
        ['In-scope cells at arrangement level', in_scope, 'Restrictive, qualified, silent or permissive'],
        ['Paired comparisons at arrangement level', sum(p.values()), f"Host stronger {p['M']}, equal {p['E']}, source stronger {p['S']}"],
        ['Paired comparisons, alternative scale', sum(pa.values()), f"Host stronger {pa['M']}, equal {pa['E']}, source stronger {pa['S']}"],
        ['Flow register applications', len({r[0] for r in fr}), 'Arrangements assessed'],
        ['Flow register assessments', len(fr), '; '.join(f'{k} {v}' for k, v in sorted(st.items()))],
    ]
    out = os.path.join(HERE, '..', 'outputs', 'master', 'counts.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Count', 'Value', 'Definition'])
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == '__main__':
    main()
