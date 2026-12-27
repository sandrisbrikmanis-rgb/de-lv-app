"""„znači/označava” + violetais: nominatīvs vai akuzatīvs"""
import re,collections
from hrskan import *
def cls(ws):
    o=[]
    for w in ws:
        cs={q[2] for q in F(w,'NAP')}
        if not cs:continue
        if 'n' in cs and 'a' not in cs:o.append('NOM')
        elif 'a' in cs and 'n' not in cs:o.append('AKUZ')
    return o
CN=collections.Counter();ex=collections.defaultdict(list)
for x in list(hrtok.cards())+list(hrtok.lessons()):
    if x[2] not in 'XTIL':continue
    for m in re.finditer(r'\b(znači|znače|značilo|značio|značila|značiti|označava|označavaju|označavati)\b',x[4]):
        seg=re.split(r'[.;:!?–—](?=\s|$)',x[4][m.end():])[0]
        for v in re.finditer(r'([„‚]?)_([^_]+)_',seg):
            k='Q' if v[1] else (cls(re.findall(r'[^\W\d_]+',v[2]))+['='])[0]
            k=('znač ' if m[1].startswith('zna') else 'označ ')+k
            CN[k]+=1;ex[k].append(f'{x[0]}:{x[1]}\t[{v[2]}]\t{x[4][:230]}')
print(CN)
for k in ex:open(f'hr/zn-{k.replace(" ","-")}.txt','w').write('\n'.join(ex[k]))
