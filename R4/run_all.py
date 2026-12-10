"""Reproduce every principal count of the JEIM fourth revision and check it against the manuscript.

Usage (from the package or repository root):  python run_all.py
Needs Python 3.10+; openpyxl 3.1 only for the optional workbook build.
"""
import csv
import os
import subprocess
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(ROOT, 'master')
OUT = os.path.join(ROOT, 'outputs', 'master')
INTERIM = next(p for p in (os.path.join(ROOT, 'interim', 'directional-coding.csv'),
                           os.path.join(ROOT, 'evidence', 'source-verification', 'directional-coding.csv')) if os.path.exists(p))

EXPECTED = {
    'Interim nine-document set, main scale (as corrected)': (19, 10, 7),
    'First expansion, eleven arrangements': (21, 17, 11),
    'Arrangement level (annex over notice), main scale': (33, 20, 17),
    'Contracts and terms only, main scale': (29, 7, 7),
    'Notices only, main scale': (4, 13, 10),
    'Arrangement level, silent cells excluded': (14, 5, 3),
    'Arrangement level excluding BAUER and idealworks': (31, 13, 12),
    'Document level, main scale': (38, 21, 18),
    'Commission model terms (template implementing the Data Act)': (3, 1, 2),
}
EXPECTED_COUNTS = {
    'Unique sources examined (register rows, including new sources)': '62',
    'Sources included as evidence': '54',
    'Manufacturer documents coded': '15',
    'Manufacturer arrangements (contract prevails over notice)': '14',
    'Independent corporate groups among manufacturer arrangements': '12',
    'Ecosystem rules and specifications included': '22',
    'Application reports included': '14',
    'Directional flow records in sheet C': '42',
    'Governance coding cells (documents x directions x dimensions)': '238',
    'Paired comparisons at arrangement level': '70',
    'Flow register assessments': '112',
}
EXPECTED_CAPACITY = {('VER', 'IN'): ('11', '0'), ('VER', 'OUT'): ('13', '6'), ('ENF', 'IN'): ('11', '5'), ('ENF', 'OUT'): ('13', '7')}


def run(script):
    r = subprocess.run([sys.executable, '-I', script], cwd=MASTER, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr)
        raise SystemExit(f'{script} failed')


def rows(name):
    with open(os.path.join(OUT, name), encoding='utf-8') as f:
        return list(csv.reader(f))


def main():
    ok = True
    for s in ('master_analysis.py', 'counts.py', 'consistency.py'):
        run(s)
    for r in rows('paired-summary.csv')[1:]:
        if r[0] in EXPECTED:
            got = tuple(int(x) for x in r[2:5])
            flag = got == EXPECTED[r[0]]
            ok &= flag
            print('PASS' if flag else 'FAIL', r[0], got)
    for r in rows('counts.csv')[1:]:
        if r[0] in EXPECTED_COUNTS:
            flag = r[1] == EXPECTED_COUNTS[r[0]]
            ok &= flag
            print('PASS' if flag else 'FAIL', r[0], r[1])
    for r in rows('capacity-by-direction.csv')[1:]:
        flag = (r[2], r[3]) == EXPECTED_CAPACITY[(r[0], r[1])]
        ok &= flag
        print('PASS' if flag else 'FAIL', 'capacity', r[0], r[1], r[2], r[3])
    # interim nine-document reproduction from the uncorrected interim file
    with open(INTERIM, encoding='utf-8') as f:
        cod = list(csv.DictReader(f))
    dims = ['PUR', 'DER', 'ONW', 'VER', 'ENF', 'PTM', 'COM']
    cats = {'Restrictive', 'Qualified', 'Silent', 'Permissive'}
    tot = {d: Counter() for d in ('SRC>MFR', 'MFR>USR')}
    for r in cod:
        tot[r['direction']].update(r[d] for d in dims if r[d] in cats)
    got = (tot['MFR>USR']['Restrictive'], sum(tot['MFR>USR'].values()), tot['SRC>MFR']['Restrictive'], sum(tot['SRC>MFR'].values()))
    flag = got == (22, 57, 2, 42)
    ok &= flag
    print('PASS' if flag else 'FAIL', 'interim restrictive cells', got)
    out = subprocess.run([sys.executable, '-I', 'transitions.py'], cwd=MASTER, check=True, capture_output=True, text=True).stdout.strip()
    flag = out == 'previous indeterminate 50; resolved 3; remaining 47; new records indeterminate 4; current indeterminate 51'
    ok &= flag
    print('PASS' if flag else 'FAIL', 'flow register transitions:', out)
    flag = sum(1 for r in rows('flow-register-transitions.csv')[1:]) == 26
    ok &= flag
    print('PASS' if flag else 'FAIL', 'transition records 26 (5 changed, 21 new)')
    open_flags = [r for r in rows('consistency-checks.csv')[1:] if r and r[-1] == 'Open']
    ok &= not open_flags
    print('PASS' if not open_flags else 'FAIL', 'consistency flags open:', len(open_flags))
    try:
        import openpyxl  # noqa: F401
        subprocess.run([sys.executable, '-I', 'build_workbook.py', os.path.join(ROOT, 'outputs', 'JEIM R4 Master Research Database (regenerated).xlsx')], cwd=MASTER, check=True)
    except ImportError:
        print('openpyxl not installed: workbook not rebuilt')
    print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()
