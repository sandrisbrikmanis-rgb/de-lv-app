import json,sys,collections
from ltan import *
FUL=set(json.load(open(D+'blkz-pilni.json')))
un=collections.Counter();al=set();nav=set()
def f(en,m):
    h=hit(en,m)
    for w in cw(m):
        k=inb(w)
        if len(w)<3:continue
        q=k[0] if k else lem(w)[0]
        if not k:nav.add(q)
        al.add(q)
        if not h:un[q]+=1
import glob
SRC={}
for p in glob.glob(lttok.R+'cards/tulk/src/*.txt'):
    c=None
    for l in open(p):
        if l[:2]=='@ ':c=l[2:].split(' | ')[0].strip();n=0
        elif l[:2]=='C ':n+=1;SRC[(os.path.basename(p)[:-4],c,n)]=l[2:].split(' = ')[0]
k0=None
for x in lttok.cards():
    if x[2]=='@':
        n=0
        for m in x[4].split(' • '):f(x[3],m)
    if x[2]=='C':
        n+=1;f(SRC.get((x[0],x[3].strip(),n),'~'),x[4].split(' = ')[0])
S=sorted(un,key=str.lower)
print(len(al),len(un),len(nav),sum(q in FUL for q in un))
json.dump(S,open(D+'vajag.json','w'),ensure_ascii=False)
