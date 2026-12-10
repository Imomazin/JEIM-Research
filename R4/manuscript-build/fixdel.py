"""Mark the paragraph mark as deleted in paragraphs whose every run is deleted, and drop ZIP folder entries."""
import re, sys, zipfile, shutil
src = sys.argv[1]; tmp = src + '.tmp'
zin = zipfile.ZipFile(src)
xml = zin.read('word/document.xml').decode('utf8')
def fix(m):
    p = m.group(0)
    body = re.sub(r'<w:pPr>.*?</w:pPr>', '', p, count=1, flags=re.S)
    if '<w:del ' not in body or re.search(r'<w:r>|<w:r ', re.sub(r'<w:del [^>]*>.*?</w:del>', '', body, flags=re.S)):
        return p
    d = re.search(r'<w:del (w:id="\d+" w:author="[^"]*" w:date="[^"]*")', body)
    mark = '<w:rPr><w:del w:id="9%s" %s/></w:rPr>' % (re.search(r'w:id="(\d+)"', d.group(1)).group(1), d.group(1).split(' ', 1)[1])
    if '<w:pPr>' in p:
        if '<w:rPr>' in p.split('</w:pPr>')[0]:
            return p.replace('<w:pPr>', '<w:pPr>', 1)
        return p.replace('</w:pPr>', mark + '</w:pPr>', 1)
    return p.replace('>', '><w:pPr>' + mark + '</w:pPr>', 1)
new, n = re.subn(r'<w:p>.*?</w:p>|<w:p [^>]*>.*?</w:p>', fix, xml, flags=re.S)
count = new.count('<w:rPr><w:del w:id="9')
zout = zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    if it.filename.endswith('/'):
        continue
    data = new.encode('utf8') if it.filename == 'word/document.xml' else zin.read(it.filename)
    zout.writestr(it.filename, data)
zout.close(); shutil.move(tmp, src)
print('deleted paragraph marks added:', count)
