"""Internal coding consistency checks. Writes R4/outputs/master/consistency-checks.csv and prints issues."""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from master_coding import C, DIMS  # noqa: E402

RULES = [
    ('Locator and justification present', lambda cat, loc, why, dim: cat in ('Outside scope', 'No flow') or bool(why)),
    ('Permissive cites an express grant', lambda cat, loc, why, dim: cat != 'Permissive' or re.search(
        r'any lawful|sublicens|sub-licens|sale|sell|AI|train|keeps|unlimited|ten years|derived|use, copy|broad', why, re.I)),
    ('Restrictive verification cites audit or logging', lambda cat, loc, why, dim: not (dim == 'VER' and cat == 'Restrictive') or re.search(r'audit|log', why, re.I)),
    ('Documentation or records on request coded qualified', lambda cat, loc, why, dim: not (dim == 'VER' and re.search(r'on request|records', why, re.I)) or cat == 'Qualified' or re.search(r'audit', why, re.I)),
    ('Complaint-only enforcement coded qualified', lambda cat, loc, why, dim: not (dim == 'ENF' and re.search(r'complaint', why, re.I) and not re.search(r'termination|suspen|erasure|deletion|revocation|arbitration', why, re.I)) or cat == 'Qualified'),
    ('General termination alone not coded as a specific remedy', lambda cat, loc, why, dim: not (dim == 'ENF' and re.search(r'general', why, re.I)) or cat in ('Silent', 'Qualified')),
    ('Silent cells do not describe a term', lambda cat, loc, why, dim: cat != 'Silent' or not re.search(r'\bmust\b|\bbound\b|barred', why, re.I)),
]


REVIEWED = {
    ('S-ABBL', 'IN', 'PTM'): 'Reviewed: survival of ABB rights over pre-termination data is an express grant; code kept',
    ('S-ABBMC', 'IN', 'ENF'): 'Reviewed: notice states no complaint procedure; silent is correct; code kept',
    ('S-ABBDP', 'IN', 'VER'): 'Reviewed, code kept: notice Annex A lists portal-usage and data-upload logs among stored data but grants no user right to inspect logs or records of ABB use; the rule is triggered by the word records',
    ('S-KALN', 'IN', 'VER'): 'Reviewed, code kept: notice lets the user access the Data by MyKalmar ticket but grants no right to records of Kalmar use; data access is not verification of use',
}
CORRECTED = [('S-CAT', 'OUT', 'VER', 'Restrictive to Qualified', 'Records on request treated like documentation on request')]


def main():
    rows, issues = [], []
    for (doc, d), cells in sorted(C.items()):
        for dim in DIMS:
            cat, loc, why = cells[dim]
            for name, f in RULES:
                ok = bool(f(cat, loc, why, dim))
                if not ok:
                    issues.append([doc, d, dim, cat, name, why, REVIEWED.get((doc, d, dim), 'Open')])
    total = sum(len(cells) for cells in C.values())
    out = os.path.join(HERE, '..', 'outputs', 'master', 'consistency-checks.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Source', 'Direction', 'Dimension', 'Category', 'Rule failed', 'Justification', 'Outcome'])
        w.writerows(issues)
        for c in CORRECTED:
            w.writerow([c[0], c[1], c[2], c[3], 'Manual cross-document review', c[4], 'Corrected'])
    print('cells checked', total, 'rules', len(RULES), 'issues', len(issues))
    for i in issues:
        print(i)


if __name__ == '__main__':
    main()
