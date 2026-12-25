import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
from spylls.hunspell import Dictionary
H=Dictionary.from_files('/home/claude/w/src/mk');W=json.load(open(D+'W.json'))
hs={w:H.lookup(w) for w in W};json.dump(hs,open(D+'hs.json','w'),ensure_ascii=False)
P={}
def add(w,p):
    for l in B[w.lower()]:P[l]=min(P.get(l,9),p)
no=[w for w in W if not(w.lower() in K or w.lower() in G)];print('nav Wikt',len(no),'no tiem nav arī hunspell',sum(not hs[w] for w in no),'nav hunspell kopā',sum(not v for v in hs.values()))
for w in no:add(w,1)
n=[0,0]
for f,i,t,en,h in mktok.cards():
    if t=='@':
        for m in h.split(' • '):
            ok=hit(en,m);n[ok]+=1
            for w in WR.findall(m):add(w,6 if ok else 2)
    elif t=='E':
        for v in re.findall('_([^_]+)_',h):
            ok=hit(en,v)
            for w in WR.findall(v):add(w,7 if ok else 4)
def C(p):
    o=[];
    for s in open(p):
        if s[:2]=='@ ':o.append([s[2:].split(' | ')[0].strip(),[]])
        elif s[:2]=='C ':o[-1][1].append(s[2:].rstrip('\n'))
    return o
c=[0,0]
for f in sorted(glob.glob(mktok.R+'cards/tulk/mk/*.txt')):
    for (e1,l1),(e2,l2) in zip(C(f),C(f.replace('/mk/','/src/'))):
        assert e1==e2 and len(l1)==len(l2),(f,e1,e2)
        for a,b in zip(l1,l2):
            m=a.split(' = ')[0];ok=hit(b.split(' = ')[0],m);c[ok]+=1
            for w in WR.findall(m):add(w,7 if ok else 3)
print('virsraksti ne/jā',n,'C ne/jā',c)
for l in {x for v in B.values() for x in v}:P.setdefault(l,8)
print(sorted(collections.Counter(P.values()).items()),'jau',sum(dr(l) is not None for l in P))
open(D+'todo.txt','w').write('\n'.join(sorted((l for l in P if l and dr(l) is None),key=lambda l:(P[l],l))));json.dump(P,open(D+'prio.json','w'),ensure_ascii=False)
