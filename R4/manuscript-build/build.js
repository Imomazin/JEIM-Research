const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, InsertedTextRun, DeletedTextRun, ImageRun, Table, TableRow, TableCell,
  WidthType, BorderStyle, PageOrientation, AlignmentType, Footer, PageNumber, LineRuleType, TableLayoutType, VerticalAlign,
} = require('docx');

const BASE = '/home/claude/r4/';
const mode = process.argv[2];            // 'clean' or 'tracked'
const out = process.argv[3];
const DATE = process.argv[4] || new Date().toISOString().replace(/\.\d+Z$/, 'Z');
const AUTHOR = 'Imo Enang';
const FONT = 'Calibri Light';
const SIZE = 21;                         // half-points = 10.5 pt
let rid = 1;

const base = { font: FONT, size: SIZE, color: '000000' };
function run(text, kind, extra = {}) {
  const o = { text, ...base, ...extra };
  if (kind === 'ins') return new InsertedTextRun({ ...o, id: rid++, author: AUTHOR, date: DATE });
  if (kind === 'del') return new DeletedTextRun({ ...o, id: rid++, author: AUTHOR, date: DATE });
  return new TextRun(o);
}
function richRuns(text, kind) {
  // **bold** markup
  const parts = text.split(/(\*\*[^*]+\*\*)/).filter(s => s.length);
  return parts.map(p => p.startsWith('**') ? run(p.slice(2, -2), kind, { bold: true }) : run(p, kind));
}
const SP = { line: 276, lineRule: LineRuleType.AUTO };
function para(children, opts = {}) {
  return new Paragraph({ children, spacing: { after: 120, ...SP, ...(opts.spacing || {}) }, ...opts, });
}
function heading(text, kind) {
  return para([run(text, kind, { bold: true })], { spacing: { before: 240, after: 120 }, keepNext: true });
}
function title(text, kind) {
  return para([run(text, kind, { bold: true })], { spacing: { after: 240 }, alignment: AlignmentType.LEFT });
}
function ref(text, kind) {
  return para(richRuns(text, kind), { indent: { left: 360, hanging: 360 }, spacing: { after: 80 } });
}
const thin = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
function table(t, kind) {
  const total = 9638;   // text width in twips for A4 with 2.54 cm margins
  const sum = t.widths.reduce((a, b) => a + b, 0);
  const cw = t.widths.map(w => Math.round(total * w / sum));
  const mkRow = (cells, header, last) => new TableRow({
    tableHeader: header, cantSplit: true,
    children: cells.map((c, i) => new TableCell({
      width: { size: cw[i], type: WidthType.DXA },
      margins: { top: 40, bottom: 40, left: 70, right: 70 },
      verticalAlign: VerticalAlign.TOP,
      borders: { top: header ? thin : none, bottom: (header || last) ? thin : none, left: none, right: none },
      children: String(c).split('\n').map(line => new Paragraph({ spacing: { after: 0, line: 240, lineRule: LineRuleType.AUTO }, children: [run(line, kind, header ? { bold: true } : {})] })),
    })),
  });
  const rows = [mkRow(t.header, true, false)].concat(t.rows.map((r, k) => mkRow(r, false, k === t.rows.length - 1)));
  return [
    para([run(t.caption, kind, { bold: true })], { keepNext: true, spacing: { before: 240, after: 80 } }),
    new Table({ rows, width: { size: total, type: WidthType.DXA }, columnWidths: cw, layout: TableLayoutType.FIXED,
      borders: { top: thin, bottom: thin, left: none, right: none, insideHorizontal: none, insideVertical: none } }),
    para([run(t.note, kind)], { spacing: { before: 80, after: 200 } }),
  ];
}
function figure(f, kind) {
  const img = fs.readFileSync(f.path);
  const wpx = 900, hpx = Math.round(900 * 1800 / 3200);
  return [
    para([run(f.caption, kind, { bold: true })], { keepNext: true, spacing: { before: 240, after: 80 } }),
    new Paragraph({ keepNext: true, children: [new ImageRun({ data: img, type: 'png', transformation: { width: wpx, height: hpx } })] }),
    para([run(f.note, kind)], { spacing: { before: 80, after: 200 } }),
  ];
}

function render(b, kind) {
  switch (b.type) {
    case 'title': return [title(b.text, kind)];
    case 'heading': return [heading(b.text, kind)];
    case 'para': return [para(richRuns(b.text, kind))];
    case 'ref': return [ref(b.text, kind)];
    case 'table': return table(b, kind);
    case 'figure': return figure(b, kind);
  }
  return [];
}
function renderSegs(b) {
  const children = b.segs.map(([k, t]) => run(t, k === 'eq' ? null : k));
  if (b.type === 'heading') return [new Paragraph({ children: b.segs.map(([k, t]) => run(t, k === 'eq' ? null : k, { bold: true })), spacing: { before: 240, after: 120, ...SP }, keepNext: true })];
  if (b.type === 'ref') return [new Paragraph({ children, indent: { left: 360, hanging: 360 }, spacing: { after: 80, ...SP } })];
  if (b.type === 'title') return [new Paragraph({ children: b.segs.map(([k, t]) => run(t, k === 'eq' ? null : k, { bold: true })), spacing: { after: 240, ...SP } })];
  return [para(children)];
}

const groups = [{ land: false, children: [] }];
function push(b, items) {
  if (b.type === 'figure') { groups.push({ land: true, children: items }); groups.push({ land: false, children: [] }); }
  else groups[groups.length - 1].children.push(...items);
}
if (mode === 'clean') {
  const blocks = JSON.parse(fs.readFileSync(BASE + 'blocks.json'));
  for (const b of blocks) push(b, render(b, null));
} else {
  const tr = JSON.parse(fs.readFileSync(BASE + 'tracked.json'));
  for (const b of tr) push(b, b.segs ? renderSegs(b) : render(b, 'ins'));
}

const doc = new Document({
  creator: AUTHOR, lastModifiedBy: AUTHOR,
  title: 'Governing Data Flows in Servitised Manufacturing Systems',
  styles: { default: { document: { run: { font: FONT, size: SIZE, color: '000000' } } } },
  features: mode === 'tracked' ? { trackRevisions: true } : {},
  sections: groups.filter(g => g.children.length).map(g => ({
    properties: { page: { size: g.land ? { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE } : { width: 11906, height: 16838 },
      margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: SIZE, color: '000000' })] })] }) },
    children: g.children,
  })),
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(out, buf); console.log('wrote', out, buf.length); });
