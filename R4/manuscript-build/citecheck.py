import re, json
txt=open('manuscript-source.txt').read()
T=json.load(open('tables.json'))
txt+=json.dumps(T,ensure_ascii=False)
refs=[l.strip() for l in open('references.txt') if l.strip()]
def rkey(r):
    m=re.match(r'^(.*?) \((\d{4}[a-z]?|n\.d\.[a-z]?)\)',r)
    auth,yr=m.group(1),m.group(2)
    names=re.findall(r"(?:^|, | and )((?:von |van den |de )?[A-ZÀ-ÿ][\w'\-ÀÖØ-öø-ÿ]+(?: [A-Z][a-z]+)*?)(?:,| \(|$)",auth)
    return auth,yr
bad=[]
for r in refs:
    auth,yr=rkey(r)
    first=re.split(r',',auth)[0]
    first=first.replace('von ','').strip()
    n=auth.count(',')
    surname=first.split()[-1] if not first.isupper() and ' ' in first and not first.startswith(('BMW','BAUER','Volvo','Dürr','Deutsche','Eclipse','European')) else first
    pat=re.escape(surname)
    if not re.search(pat+r"[^()]{0,80}?"+re.escape(yr.rstrip('abc') if yr.startswith('n.d.') else yr[:4]),txt):
        bad.append(('uncited?',first,yr))
print(len(refs),'refs');[print(b) for b in bad]
# em dashes and banned
for w in ['—','delve','leverage','harness','unlock','landscape','journey','pivotal','crucial','holistic','transformative','robust','not just','at the heart','underscore','in conclusion','ultimately','seamless']:
    c=open('manuscript-source.txt').read().lower().count(w)
    if c: print('banned',w,c)
print('", and" count', open('manuscript-source.txt').read().count(', and '))
