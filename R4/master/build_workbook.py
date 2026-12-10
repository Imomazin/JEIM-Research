"""Build the JEIM R4 Master Research Database workbook from the master modules and analysis outputs.

Usage: python build_workbook.py OUTPUT.xlsx
"""
import csv
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from master_coding import C, DIMS, SUB  # noqa: E402
from master_data import ACCESS, ARCHIVE_RESOLUTION, ARRANGEMENTS, SOURCES  # noqa: E402
from master_mechanism import MECH, MECH_HEADER, P2, P2_HEADER  # noqa: E402
from master_other import CASES, EXCLUSIONS, FLOWS, HISTORY, POLICY_CLASSES, TECH  # noqa: E402
from master_register import HEADER as FR_HEADER, PROP_HEADER, PROPOSITIONS, applications  # noqa: E402

FONT = 'Calibri Light'
SZ = 10.5
GREY = PatternFill('solid', fgColor='EDEDED')
HEAD = PatternFill('solid', fgColor='D9D9D9')
WRAP = Alignment(wrap_text=True, vertical='top')
OUTDIR = os.path.join(HERE, '..', 'outputs', 'master')


def sheet(wb, title, header, rows, widths, filt=True, start=1):
    ws = wb.create_sheet(title)
    ws.sheet_view.showGridLines = False
    r0 = start
    for j, h in enumerate(header, 1):
        c = ws.cell(row=r0, column=j, value=h)
        c.font = Font(name=FONT, size=SZ, bold=True, color='000000')
        c.fill = HEAD
        c.alignment = WRAP
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            c = ws.cell(row=r0 + i, column=j, value=v)
            c.font = Font(name=FONT, size=SZ, color='000000')
            c.alignment = WRAP
            if i % 2 == 0:
                c.fill = GREY
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(row=r0 + 1, column=2)
    if filt and rows:
        ws.auto_filter.ref = f'A{r0}:{get_column_letter(len(header))}{r0 + len(rows)}'
    return ws


def block(ws, r, title, header, rows):
    ws.cell(row=r, column=1, value=title).font = Font(name=FONT, size=SZ, bold=True, color='000000')
    r += 1
    for j, h in enumerate(header, 1):
        c = ws.cell(row=r, column=j, value=h)
        c.font = Font(name=FONT, size=SZ, bold=True, color='000000'); c.fill = HEAD; c.alignment = WRAP
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            c = ws.cell(row=r + i, column=j, value=v)
            c.font = Font(name=FONT, size=SZ, color='000000'); c.alignment = WRAP
            if i % 2 == 0:
                c.fill = GREY
    return r + len(rows) + 2


def read(name):
    with open(os.path.join(OUTDIR, name), encoding='utf-8') as f:
        rows = list(csv.reader(f))
    out = []
    for row in rows[1:]:
        out.append([int(x) if x.isdigit() else x for x in row])
    return rows[0], out


def main(path):
    wb = Workbook()
    wb.remove(wb.active)

    readme = [
        ['Purpose', 'Harmonised evidence base for the fourth revision of JEIM-05-2026-0889, "Governing Data Flows in Servitised Manufacturing Systems".'],
        ['Access date', f'Sources read at their original addresses between 9 and {ACCESS[-2:]} December 2026 through a web retrieval tool; the archive artifacts could not be downloaded in this workspace, so every manifest item was sought at its original URL (sheet H).'],
        ['Coder', 'Claude (Anthropic AI assistant) applied the codebook on the author\'s instruction. No human has checked the codes; no agreement statistic exists. The 238 cells are 34 coding units on seven dimensions; 27 are outside scope or no flow, leaving 211. A blind validation workbook of 137 of these cells and a scoring script are supplied; the human coding has not yet been carried out.'],
        ['Evidence classes', 'A independently documented operation; B reported operational with identifiable participants; C real-data pilot or demonstration; D contractual authorisation or requirement; E technical specification; F ecosystem governance requirement; G proposed or planned; H inference requiring corroboration.'],
        ['Coding categories', 'Restrictive; Qualified; Silent; Permissive; Indeterminate; Outside scope; No flow. Silence is not coded as permission.'],
        ['Directions', 'IN: data from the customer\'s asset to the host and onwards, protecting the source. OUT: data from the data holder to the user and user-designated recipients, protecting the holder. ROLE: ecosystem rule binding whichever party provides or consumes.'],
        ['Precedence rules', 'Contract over notice for the same arrangement (Kalmar annex over Kalmar notice); later dated version over earlier; a document governs only the directions it addresses.'],
        ['Separated attributes', 'Contractual restrictiveness (sheet D); allocation of rights (sheet D, COM and DER); technical enforcement capacity (sheet E); verification capacity (sheet D, VER and subcategories); implementation and compliance evidence (sheets B and Flow Register).'],
        ['Unit of analysis', 'Directional flow within an arrangement. Independence groups (sheet B) mark documents that are not independent observations.'],
        ['Reproduction', 'R4/master/master_analysis.py writes every count in the Analysis sheet; R4/code/directional_analysis.py reproduces the interim counts (22 of 57; 2 of 42; 19, 10 and 7).'],
        ['Sheets', 'A Sources; B Arrangements; C Flows; D Coding; E Technical; F Cases; G History; H Exclusions; Analysis; Mechanism; Counts; Flow Register; Propositions; Corrections (verification purpose, flow-down, amendment authority, flow register transitions and change log). The blind human validation workbook is supplied separately in the reproducibility package.'],
    ]
    sheet(wb, 'Read Me', ['Item', 'Description'], readme, [22, 120], filt=False)

    sheet(wb, 'A Sources', ['Source ID', 'Title', 'Organisation', 'Document type', 'Publication date', 'Effective date', 'Version',
                            'Jurisdiction', 'URL', 'Manifest ID', 'Evidence class', 'Inclusion', 'Exclusion reason', 'Scope',
                            'Locators', 'Limitations'],
          [list(s) for s in SOURCES], [11, 36, 20, 18, 12, 12, 14, 14, 44, 9, 9, 14, 24, 28, 22, 34])

    sheet(wb, 'B Arrangements', ['Arrangement ID', 'Organisations', 'Industry', 'Application', 'Configuration', 'Data provider',
                                 'Data recipient', 'Infrastructure operator', 'Contracting parties', 'Hosting', 'Data holder',
                                 'Deployment evidence', 'Sources', 'Independence group'],
          [list(a) for a in ARRANGEMENTS], [12, 32, 18, 22, 24, 20, 22, 22, 20, 22, 24, 26, 18, 14])

    sheet(wb, 'C Flows', ['Flow ID', 'Arrangement', 'From', 'To', 'Direction', 'Data', 'Original or derived', 'Purpose',
                          'Mechanism', 'Contractual basis', 'Technical basis', 'Onward status', 'Status class', 'Locator'],
          [list(f) for f in FLOWS], [10, 11, 20, 22, 10, 22, 12, 20, 22, 20, 22, 24, 18, 14])

    drows = []
    for (doc, d), cells in sorted(C.items()):
        sub = SUB.get((doc, d), ('', '', '', ''))
        for dim in DIMS:
            cat, loc, why = cells[dim]
            drows.append([doc, d, dim, cat, loc, why, sub[0], sub[1], sub[2], sub[3]])
    sheet(wb, 'D Coding', ['Source ID', 'Direction', 'Dimension', 'Category', 'Locator', 'Justification',
                           'Verification type', 'Enforcement type', 'Commercial-position type', 'Technical protection stated'],
          drows, [11, 9, 9, 13, 18, 50, 20, 26, 28, 26])

    ws = sheet(wb, 'E Technical', ['Pattern', 'Version', 'Policy class', 'Provider check', 'Consumer check', 'Timing',
                                   'Failure behaviour', 'Logging', 'Notification', 'Downstream applicability', 'Source',
                                   'Implementation evidence', 'Limitation'],
               [list(t) for t in TECH], [26, 8, 26, 10, 10, 22, 30, 9, 11, 22, 9, 18, 26])
    block(ws, len(TECH) + 4, 'Policy classes supported by the IDS Dataspace Connector (1 supported, 0 not supported)',
          ['Class', 'Policy class', 'v5', 'v6'], [list(p) for p in POLICY_CLASSES])

    sheet(wb, 'F Cases', ['Case ID', 'Arrangement', 'Expected under P1', 'Observed', 'Type', 'Explanation', 'Evidence',
                          'Implication', 'Effect on proposition'],
          [list(c) for c in CASES], [8, 12, 28, 40, 14, 38, 14, 40, 14])

    sheet(wb, 'G History', ['Document', 'Earlier version', 'Later version', 'Earlier date', 'Later date', 'Element',
                            'Earlier text', 'Later text', 'Change', 'Interpretation', 'Sources'],
          [list(h) for h in HISTORY], [26, 16, 16, 11, 11, 22, 26, 30, 10, 36, 20])

    ex = [list(e) for e in EXCLUSIONS] + [['Excluded after access', f'{s[0]}: {s[1]}', s[12], 'Not coded'] for s in SOURCES if not s[11].startswith('Included')]
    ex += [['Archive manifest item', f'Manifest {m}: {t}', st, f'{sid} {inc}'.strip()] for m, t, st, sid, inc in ARCHIVE_RESOLUTION]
    sheet(wb, 'H Exclusions', ['Type', 'Item', 'Reason or status', 'Treatment'], ex, [24, 46, 56, 30])

    ws = wb.create_sheet('Analysis')
    ws.sheet_view.showGridLines = False
    r = 1
    for name, title in [
        ('paired-summary.csv', 'Paired comparisons of inbound and outbound terms (main scale restrictive 3, qualified 2, silent 1, permissive 0)'),
        ('paired-by-dimension.csv', 'Paired comparisons by dimension, arrangement level'),
        ('paired-by-group.csv', 'Paired comparisons by independence group, arrangement level'),
        ('paired-by-configuration.csv', 'Paired comparisons by configuration, arrangement level'),
        ('capacity-by-direction.csv', 'Verification and enforcement capacity by direction, arrangement level'),
        ('distribution-document-level.csv', 'Category distribution by direction, all 12 manufacturer documents (cells)'),
        ('ecosystem-role-coding.csv', 'Role-based ecosystem rules (bind whichever party consumes)'),
        ('matched-kalmar-notice-annex.csv', 'Matched comparison: Kalmar notice and Kalmar annex for the same arrangement'),
        ('consistency-checks.csv', 'Internal consistency review: rule flags and outcomes (238 cells, 7 rules)'),
    ]:
        h, rows = read(name)
        r = block(ws, r, title, h, rows)
    for j, w in enumerate([44, 14, 14, 14, 14, 14, 14, 12], 1):
        ws.column_dimensions[get_column_letter(j)].width = w

    ws = sheet(wb, 'Mechanism', MECH_HEADER, MECH, [8, 22, 26, 20, 20, 20, 22, 22, 26, 30, 22])
    block(ws, len(MECH) + 4, 'Decomposition of verification and enforcement (P2)', P2_HEADER, P2)
    h, rows = read('counts.csv')
    sheet(wb, 'Counts', h, rows, [60, 10, 70], filt=False)
    sheet(wb, 'Flow Register', FR_HEADER, applications(), [10, 26, 18, 16, 10, 34, 26, 40, 14, 30, 30, 14, 22])
    sheet(wb, 'Propositions', PROP_HEADER, [list(p) for p in PROPOSITIONS], [10, 18, 40, 56, 48, 16, 30])

    from master_corrections import (VERIFICATION_PURPOSE_HEADER, VERIFICATION_PURPOSE, FLOWDOWN_HEADER, FLOWDOWN,
                                    AMENDMENT_HEADER, AMENDMENT, CHANGE_LOG)
    ws = wb.create_sheet('Corrections')
    r = block(ws, 1, 'Purpose of written verification rights (P2a)', VERIFICATION_PURPOSE_HEADER, VERIFICATION_PURPOSE)
    r = block(ws, r, 'Onward-transfer and flow-down provisions: contractual, statutory or succession (P4a)', FLOWDOWN_HEADER, FLOWDOWN)
    r = block(ws, r, 'Amendment authority (P4b)', AMENDMENT_HEADER, AMENDMENT)
    tpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outputs', 'master', 'flow-register-transitions.csv')
    if os.path.exists(tpath):
        with open(tpath, newline='', encoding='utf-8') as f:
            tr = list(csv.reader(f))
        r = block(ws, r, 'Flow register transitions from the previous version', tr[0], tr[1:])
    block(ws, r, 'Database change log for the final corrections', ['Concern', 'Record', 'Change', 'Evidence'], CHANGE_LOG)
    for j, w in enumerate([22, 22, 22, 44, 30, 30, 22, 22], 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.sheet_view.showGridLines = False

    for w in wb.worksheets:
        w.sheet_properties.tabColor = 'BFBFBF'
    wb.save(path)
    print('saved', path)


if __name__ == '__main__':
    main(sys.argv[1])
