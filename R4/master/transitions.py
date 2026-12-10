"""Flow-register transitions between the frozen previous register (commit 9bb021d) and the current register."""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from master_register import applications, HEADER  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'master')


def main():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow-register-previous-9bb021d.csv'), newline='', encoding='utf-8') as f:
        prev = {(r['Application'], r['Requirement']): r for r in csv.DictReader(f)}
    cur = [dict(zip(HEADER, r)) for r in applications()]
    rows = []
    for r in cur:
        k = (r['Application'], r['Requirement'])
        old = prev[k]['Status'] if k in prev else 'New record'
        if old != r['Status']:
            rows.append([k[0], k[1], r['Arrangement'], old, r['Status']])
    with open(os.path.join(OUT, 'flow-register-transitions.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['Application', 'Requirement', 'Arrangement', 'Previous status (commit 9bb021d)', 'Current status'])
        w.writerows(rows)
    old_ind = [k for k, v in prev.items() if v['Status'] == 'Indeterminate']
    cur_d = {(r['Application'], r['Requirement']): r['Status'] for r in cur}
    resolved = [k for k in old_ind if cur_d.get(k) != 'Indeterminate']
    new_ind = [k for k, v in cur_d.items() if k not in prev and v == 'Indeterminate']
    print(f'previous indeterminate {len(old_ind)}; resolved {len(resolved)}; remaining {len(old_ind) - len(resolved)}; '
          f'new records indeterminate {len(new_ind)}; current indeterminate {sum(v == "Indeterminate" for v in cur_d.values())}')
    return len(old_ind), len(resolved), len(new_ind)


if __name__ == '__main__':
    main()
