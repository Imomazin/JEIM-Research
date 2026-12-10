"""Apply edits.py to the baseline document.xml as genuine tracked changes (mode 'tracked')
or as accepted plain text (mode 'clean'). Usage: python3 track.py tracked|clean out.xml"""
import re, sys, html, difflib
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BASE = os.environ.get('JEIM_BASELINE_UNPACKED', '/home/claude/r5/un')
from edits import PARA, NEW_PARA, CELL, ROWS, REFS, DEL_PARA, DEL_TABLE

MODE, OUT = sys.argv[1], sys.argv[2]
TR = MODE == 'tracked'
AUTHOR = 'Claude'
import datetime
DATE = os.environ.get('JEIM_REVISION_DATE') or datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
_id = [9000]
LOG = []


def nid():
    _id[0] += 1
    return str(_id[0])


def attrs():
    return f'w:id="{nid()}" w:author="{AUTHOR}" w:date="{DATE}"'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def ptext(p):
    return html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>(.*?)</w:t>', p, flags=re.S)))


def char_map(p):
    """list of (char, rPr) for the visible text of a paragraph"""
    out = []
    for r in re.findall(r'<w:r>.*?</w:r>|<w:r .*?</w:r>', p, flags=re.S):
        if '<w:drawing' in r:
            raise ValueError('drawing in edited paragraph')
        m = re.search(r'<w:rPr>.*?</w:rPr>', r, flags=re.S)
        rpr = m.group(0) if m else ''
        for t in re.findall(r'<w:t(?: [^>]*)?>(.*?)</w:t>', r, flags=re.S):
            for ch in html.unescape(t):
                out.append((ch, rpr))
    return out


def add_hl(rpr):
    if not TR:
        return rpr
    if not rpr:
        return '<w:rPr><w:highlight w:val="yellow"/></w:rPr>'
    # highlight sits after b/bCs/i and before sz etc.; append works for b/bCs only rPr used here
    return rpr.replace('</w:rPr>', '<w:highlight w:val="yellow"/></w:rPr>')


def run(text, rpr, kind='t'):
    tag = 'w:delText' if kind == 'del' else 'w:t'
    return f'<w:r>{rpr}<{tag} xml:space="preserve">{esc(text)}</{tag}></w:r>'


def group(chars):
    """group consecutive chars by rPr"""
    segs = []
    for ch, rpr in chars:
        if segs and segs[-1][1] == rpr:
            segs[-1][0] += ch
        else:
            segs.append([ch, rpr])
    return segs


TOK = re.compile(r'\s+|[\wÀ-ɏ\'’.-]+|[^\w\s]')


def rebuild(p, new_text):
    cm = char_map(p)
    old = ''.join(c for c, _ in cm)
    a, b = TOK.findall(old), TOK.findall(new_text)
    assert ''.join(a) == old and ''.join(b) == new_text
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    # positions in old
    pos = [0]
    for t in a:
        pos.append(pos[-1] + len(t))
    body = []
    ops = [list(o) for o in sm.get_opcodes()]
    if sm.ratio() < 0.5:
        ops = [['replace', 0, len(a), 0, len(b)]] if a else [['insert', 0, 0, 0, len(b)]]
    merged = []
    for k, o in enumerate(ops):
        short_eq = o[0] == 'equal' and (o[2] - o[1]) <= 3 and 0 < k < len(ops) - 1
        if merged and (short_eq or (o[0] != 'equal' and merged[-1][0] == 'merge')) and merged[-1][0] != 'equal':
            merged[-1][2], merged[-1][4] = o[2], o[4]
            merged[-1][0] = 'merge'
        elif merged and o[0] != 'equal' and merged[-1][0] != 'equal':
            merged[-1][2], merged[-1][4] = o[2], o[4]
            merged[-1][0] = 'merge'
        else:
            merged.append(list(o))
    ops = [['replace' if o[0] == 'merge' else o[0]] + o[1:] for o in merged]
    for op, i1, i2, j1, j2 in ops:
        s, e = pos[i1], pos[i2]
        if op == 'equal':
            body += [run(t, r) for t, r in group(cm[s:e])]
            continue
        if op in ('delete', 'replace') and TR and e > s:
            body.append(f'<w:del {attrs()}>' + ''.join(run(t, r, 'del') for t, r in group(cm[s:e])) + '</w:del>')
        if op in ('insert', 'replace') and j2 > j1:
            ins = ''.join(b[j1:j2])
            rpr = cm[s - 1][1] if s > 0 else (cm[0][1] if cm else '')
            if s > 0 and cm[s - 1][1] != (cm[s][1] if s < len(cm) else None) and s < len(cm) and op == 'replace':
                rpr = cm[s][1]
            r = run(ins, add_hl(rpr))
            body.append(f'<w:ins {attrs()}>{r}</w:ins>' if TR else r)
    m = re.match(r'(<w:p[ >].*?)(?=<w:r>|<w:r |</w:p>)', p, flags=re.S)
    head = m.group(1)
    # drop runs from head if any slipped in (head ends at first run)
    return head + ''.join(body) + '</w:p>'


def paras(x):
    return [(m.start(), m.end()) for m in re.finditer(r'<w:p[ >](?:(?!<w:p[ >]).)*?</w:p>', x, flags=re.S)]


def find_para(x, snippet, startswith=False):
    hits = []
    for s, e in paras(x):
        t = ptext(x[s:e])
        if (t.startswith(snippet) if startswith else snippet in t):
            hits.append((s, e))
    if len(hits) != 1:
        raise ValueError(f'{len(hits)} hits for {snippet[:60]}')
    return hits[0]


def edit_para(x, old, new, cid):
    s, e = find_para(x, old)
    p = x[s:e]
    t = ptext(p)
    newp = rebuild(p, t.replace(old, new, 1))
    LOG.append((cid, 'paragraph', t, t.replace(old, new, 1)))
    return x[:s] + newp + x[e:]


def mark_ppr(p):
    """mark the paragraph mark of a new paragraph as inserted"""
    if not TR:
        return p
    mk = f'<w:rPr><w:ins {attrs()}/></w:rPr>'
    if '<w:pPr>' in p:
        return p.replace('</w:pPr>', mk + '</w:pPr>', 1)
    return re.sub(r'(<w:p[^>]*>)', r'\1<w:pPr>' + mk + '</w:pPr>', p, count=1)


def new_para_like(template, text, rpr=''):
    head = re.match(r'(<w:p[^>]*>)', template).group(1)
    head = re.sub(r' w14:paraId="[^"]*"', '', head)
    head = re.sub(r' w14:textId="[^"]*"', '', head)
    ppr = re.search(r'<w:pPr>.*?</w:pPr>', template, flags=re.S)
    ppr = ppr.group(0) if ppr else ''
    ppr = re.sub(r'<w:rPr><w:ins [^>]*/></w:rPr>', '', ppr)
    if ppr == '<w:pPr></w:pPr>':
        ppr = ''
    r = run(text, add_hl(rpr))
    if TR:
        r = f'<w:ins {attrs()}>{r}</w:ins>'
    return mark_ppr(head + ppr + r + '</w:p>')


def insert_after(x, anchor, text, cid):
    s, e = find_para(x, anchor)
    newp = new_para_like(x[s:e], text)
    LOG.append((cid, 'new paragraph', '', text))
    return x[:e] + newp + x[e:]


def insert_before(x, anchor, text, cid):
    s, e = find_para(x, anchor, startswith=True)
    newp = new_para_like(x[s:e], text)
    LOG.append((cid, 'new reference', '', text))
    return x[:s] + newp + x[s:]


def rows(x):
    return [(m.start(), m.end()) for m in re.finditer(r'<w:tr[ >].*?</w:tr>', x, flags=re.S)]


def cells(r):
    return [(m.start(), m.end()) for m in re.finditer(r'<w:tc>.*?</w:tc>', r, flags=re.S)]


def first_para_text(c):
    m = re.search(r'<w:p[ >].*?</w:p>', c, flags=re.S)
    return ptext(m.group(0))


def find_row(x, anchor):
    hits = []
    for s, e in rows(x):
        r = x[s:e]
        cs = cells(r)
        if cs and first_para_text(r[cs[0][0]:cs[0][1]]) == anchor:
            hits.append((s, e))
    if len(hits) != 1:
        raise ValueError(f'{len(hits)} rows for {anchor}')
    return hits[0]


def edit_cell(x, anchor, col, old, new, cid):
    s, e = find_row(x, anchor)
    r = x[s:e]
    cs, ce = cells(r)[col]
    c = r[cs:ce]
    assert ptext(c) == old, (cid, ptext(c))
    ps = re.search(r'<w:p[ >].*?</w:p>', c, flags=re.S)
    newc = c[:ps.start()] + rebuild(ps.group(0), new) + c[ps.end():]
    LOG.append((cid, 'table cell', old, new))
    r = r[:cs] + newc + r[ce:]
    return x[:s] + r + x[e:]


def insert_row(x, anchor, texts, cid):
    s, e = find_row(x, anchor)
    tpl = x[s:e]
    tpl = re.sub(r' w14:paraId="[^"]*"', '', tpl)
    tpl = re.sub(r' w14:textId="[^"]*"', '', tpl)
    tpl = re.sub(r'<w:trPr><w:cantSplit/><w:ins [^>]*/></w:trPr>', '<w:trPr><w:cantSplit/></w:trPr>', tpl)
    tpl = re.sub(r'<w:ins [^>]*>(<w:r>.*?</w:r>)</w:ins>', r'\1', tpl, flags=re.S)
    tpl = tpl.replace('<w:highlight w:val="yellow"/>', '')
    if TR:
        tpl = tpl.replace('<w:cantSplit/></w:trPr>', f'<w:cantSplit/><w:ins {attrs()}/></w:trPr>', 1)
    out, last = '', 0
    cs = cells(tpl)
    assert len(cs) == len(texts)
    for (a, b), t in zip(cs, texts):
        c = tpl[a:b]
        pm = re.search(r'<w:p[ >].*?</w:p>', c, flags=re.S)
        assert c.count('<w:p ') + c.count('<w:p>') == 1
        out += tpl[last:a] + c[:pm.start()] + new_para_like(pm.group(0), t) + c[pm.end():]
        last = b
    out += tpl[last:]
    LOG.append((cid, 'new table row', '', ' | '.join(texts)))
    return x[:e] + out + x[e:]


def del_runs(p):
    """wrap every run of a paragraph in a tracked deletion"""
    def rep(m):
        r = m.group(0).replace('<w:t>', '<w:delText>').replace('<w:t ', '<w:delText ').replace('</w:t>', '</w:delText>')
        return f'<w:del {attrs()}>{r}</w:del>'
    return re.sub(r'<w:r>.*?</w:r>|<w:r .*?</w:r>', rep, p, flags=re.S)


def mark_ppr_del(p):
    m = re.search(r'<w:pPr>.*?</w:pPr>', p, flags=re.S)
    if not m:
        return re.sub(r'(<w:p[^>]*>)', r'\1<w:pPr><w:rPr><w:del ' + attrs() + '/></w:rPr></w:pPr>', p, count=1)
    ppr = m.group(0)
    if '<w:rPr>' in ppr:
        ppr2 = ppr.replace('<w:rPr>', '<w:rPr><w:del ' + attrs() + '/>', 1)
    else:
        ppr2 = ppr.replace('</w:pPr>', '<w:rPr><w:del ' + attrs() + '/></w:rPr></w:pPr>')
    return p[:m.start()] + ppr2 + p[m.end():]


def delete_para(x, snippet, cid):
    s, e = find_para(x, snippet, startswith=True)
    p = x[s:e]
    LOG.append((cid, 'deleted paragraph', ptext(p), ''))
    if not TR:
        return x[:s] + x[e:]
    return x[:s] + mark_ppr_del(del_runs(p)) + x[e:]


def delete_table(x, caption, cid):
    s, e = find_para(x, caption, startswith=True)
    ts = x.index('<w:tbl>', e)
    te = x.index('</w:tbl>', ts) + len('</w:tbl>')
    tb = x[ts:te]
    LOG.append((cid, 'deleted table', ' | '.join(ptext(r) for r in re.findall(r'<w:tr[ >].*?</w:tr>', tb, flags=re.S)), ''))
    if not TR:
        return x[:ts] + x[te:]
    tb = re.sub(r'<w:r>.*?</w:r>|<w:r .*?</w:r>', lambda m: f'<w:del {attrs()}>' + m.group(0).replace('<w:t>', '<w:delText>').replace('<w:t ', '<w:delText ').replace('</w:t>', '</w:delText>') + '</w:del>', tb, flags=re.S)
    def trpr(m):
        r = m.group(0)
        if '<w:trPr>' in r:
            return r.replace('</w:trPr>', f'<w:del {attrs()}/></w:trPr>', 1)
        return re.sub(r'(<w:tr[^>]*>)', r'\1<w:trPr><w:del ' + attrs() + '/></w:trPr>', r, count=1)
    tb = re.sub(r'<w:tr[ >].*?</w:tr>', trpr, tb, flags=re.S)
    return x[:ts] + tb + x[te:]


x = open(os.path.join(BASE, 'word', 'document.xml')).read()
# group edits by target paragraph so each paragraph is rebuilt once from the baseline
groups = {}
for cid, _, old, new in PARA:
    s_, e_ = find_para(x, old)
    groups.setdefault((s_, e_), []).append((cid, old, new))
for (s_, e_) in sorted(groups, reverse=True):
    p = x[s_:e_]
    t0 = ptext(p)
    t = t0
    for cid, old, new in groups[(s_, e_)]:
        assert t.count(old) == 1, cid
        t = t.replace(old, new, 1)
    ids = '+'.join(c for c, _, _ in groups[(s_, e_)])
    LOG.append((ids, 'paragraph', t0, t))
    x = x[:s_] + rebuild(p, t) + x[e_:]
for cid, _, anc, new in NEW_PARA:
    x = insert_after(x, anc, new, cid)
for cid, _, anc, col, old, new in CELL:
    x = edit_cell(x, anc, col, old, new, cid)
for cid, _, anc, texts in ROWS:
    x = insert_row(x, anc, texts, cid)
for cid, _, anc, text in REFS:
    x = insert_before(x, anc, text, cid)
for cid, _, cap in DEL_TABLE:
    x = delete_table(x, cap, cid)
for cid, _, snip in DEL_PARA:
    x = delete_para(x, snip, cid)
open(OUT, 'w').write(x)
import json
json.dump(LOG, open(OUT + '.log.json', 'w'), indent=1, ensure_ascii=False)
print(MODE, 'operations', len(LOG))
