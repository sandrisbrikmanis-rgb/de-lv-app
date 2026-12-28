import json,collections,re
from dkan import *
W=json.load(open('da/W.json'));en=set()
import glob
for p in glob.glob('/home/claude/de-lv-app/courses/en/cards/tulk/src/*.txt'):
    for s in open(p):en|=set(re.findall(r"[a-z]+",s.lower()))
K=sqlite3.connect('da/kaik.sqlite');kk={r[0].lower() for r in K.execute('select l from k')}
import subprocess
hn=set(x.strip() for x in open('da/hunnav.txt'))
S=collections.defaultdict(list)
low=collections.defaultdict(list)
for w,v in W.items():low[w.lower()]+=v
cas={}
for w in W:cas.setdefault(w.lower(),w)
for w,v in low.items():
    A=an(w);n={x[3] for x in A}
    if n&{'N','K'}:c='COR norma'
    elif 'E' in n:c='COR.EXT'
    elif 'U' in n:c='COR U'
    elif dalas(w):c='saliktenis'
    else:c='NAV'
    S[c].append((w,v))
print({k:len(v) for k,v in S.items()})
for k in('COR U','COR.EXT','saliktenis','NAV'):
    with open(f'da/st-{k.replace(" ","_")}.txt','w') as f:
        for w,v in sorted(S[k]):f.write('\t'.join([cas[w],str(len(v)),v[0],'+'.join(dalas(w)) if k=='saliktenis' else ' '.join({x[0]+'/'+x[2] for x in an(w)}),'' if cas[w] in hn else 'hun','kaik' if w in kk else ''])+'\n')
