"""Shared Word helpers: Calibri Light 10.5 pt, black text, bold headings, plain tables."""
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT, SIZE = 'Calibri Light', Pt(10.5)


def new(landscape=False):
    d = Document()
    st = d.styles['Normal']
    st.font.name = FONT; st.font.size = SIZE; st.font.color.rgb = RGBColor(0, 0, 0)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    st.paragraph_format.space_after = Pt(6)
    sec = d.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    else:
        sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    fix_zoom(d)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, m, Cm(2))
    return d


def para(d, text, bold=False, italic=False, space_before=0, keep=False):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    r.font.name = FONT; r.font.size = SIZE; r.font.color.rgb = RGBColor(0, 0, 0)
    p.paragraph_format.space_before = Pt(space_before)
    if keep:
        p.paragraph_format.keep_with_next = True
    return p


def heading(d, text):
    return para(d, text, bold=True, space_before=10, keep=True)


def _insert(tblPr, el):
    look = tblPr.find(qn('w:tblLook'))
    mar = tblPr.find(qn('w:tblCellMar'))
    anchor = mar if mar is not None else look
    if el.tag == qn('w:tblBorders'):
        lay = tblPr.find(qn('w:tblLayout'))
        anchor = lay if lay is not None else anchor
    if anchor is not None:
        anchor.addprevious(el)
    else:
        tblPr.append(el)


def fix_zoom(d):
    z = d.settings.element.find(qn('w:zoom'))
    if z is not None and z.get(qn('w:percent')) is None:
        z.set(qn('w:percent'), '100')


def _borders(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}')
        if edge in ('top', 'bottom', 'insideH'):
            e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), '000000')
        else:
            e.set(qn('w:val'), 'nil')
        b.append(e)
    _insert(tblPr, b)


def table(d, header, rows, widths_cm):
    t = d.add_table(rows=1, cols=len(header))
    t.autofit = False
    _borders(t)
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]; c.text = ''
        r = c.paragraphs[0].add_run(str(h)); r.bold = True; r.font.name = FONT; r.font.size = SIZE
    tr = t.rows[0]._tr
    trPr = tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)
    for row in rows:
        cells = t.add_row().cells
        for j, v in enumerate(row):
            cells[j].text = ''
            lines = str(v).split('\n')
            for k, line in enumerate(lines):
                p = cells[j].paragraphs[0] if k == 0 else cells[j].add_paragraph()
                r = p.add_run(line); r.font.name = FONT; r.font.size = SIZE
                p.paragraph_format.space_after = Pt(2)
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn('w:gridCol'))):
        gc.set(qn('w:w'), str(int(widths_cm[j] * 567)))
    for row in t.rows:
        for j, w in enumerate(widths_cm):
            row.cells[j].width = Cm(w)
    d.add_paragraph()
    return t
