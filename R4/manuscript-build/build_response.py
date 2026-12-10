"""Build the Response to Reviewers. Usage: python build_response.py PRIVATE_MATRIX_DIR OUTPUT.docx"""
import sys
sys.path.insert(0, sys.argv[1])
import matrix  # private: verbatim reviewer text, not in the repository
from docgen import heading, new, para, table
from response_content import CHANGES, OPENING, R3LOC, R4LOC, RESPONSE

d = new()
para(d, 'Response to Reviewers', bold=True)
para(d, 'Manuscript JEIM-05-2026-0889.R3, "Governing Data Flows in Servitised Manufacturing Systems: Directional Asymmetry in Protection, Verification and Enforcement"')
for t in OPENING:
    para(d, t)
order = ['R1', 'R2.1', 'R2.2', 'R2.3', 'R2.4', 'R2.5', 'R2.6', 'R3.1', 'R3.2', 'R3.3', 'R3.4', 'R3.5', 'R3.6',
         'R4.1', 'R4.2', 'R4.3', 'R4.4', 'R4.5']
rec = {r[0]: r[2] for r in matrix.ROWS}
current = None
for k in order:
    rv = k.split('.')[0].replace('R', 'Reviewer ')
    if rv != current:
        current = rv
        heading(d, f'{rv} (recommendation: {rec[k].lower()})')
    para(d, f'Comment {k}', bold=True, keep=True)
    para(d, matrix.VERB[k].strip(), italic=True)
    para(d, 'Response: ' + RESPONSE[k])
    para(d, f'Location in the third revision: {R3LOC[k]}. Location in this revision: {R4LOC[k]}.')
heading(d, 'Summary of changes by comment')
table(d, ['Comment', 'Change made', 'Location in this revision'],
      [[k, CHANGES[k], R4LOC[k]] for k in order], [2.0, 8.0, 7.0])
d.save(sys.argv[2])
print('saved')
