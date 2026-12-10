"""Consolidated R3 text from pandoc plain output of the converted proof (strikethrough shown as ~~x~~)."""
import re, sys

raw = open(sys.argv[1]).read()
raw = re.sub(r'~~.*?~~', '', raw, flags=re.S)          # accept deletions
out, buf = [], []
FURN = re.compile(r'^(Journal of Enterprise Information Management|https?://mc\.manuscriptcentral\.com\S*|Page \d+ of \d+|\[\]+)$')


def flush():
    if buf:
        s = buf[0]
        for l in buf[1:]:
            if re.search(r'[a-z]-$', s) and l[:1].islower():
                s = s[:-1] + l
            else:
                s += ' ' + l
        out.append(re.sub(r'\s+', ' ', s).strip())
        buf.clear()


for line in raw.splitlines():
    s = line.strip()
    if not s:
        continue
    if FURN.match(s):
        continue
    m = re.match(r'^(\d{1,2})(\s+(.*))?$', s)
    if m:
        rest = (m.group(3) or '').strip()
        if not rest:            # numbered blank line = paragraph break
            flush()
            continue
        s = rest
    if FURN.match(s):
        continue
    buf.append(s)
flush()
out = [p for p in out if p]
open(sys.argv[2], 'w').write('\n\n'.join(out))
print(len(out), 'paragraphs', sum(len(p.split()) for p in out), 'words')
