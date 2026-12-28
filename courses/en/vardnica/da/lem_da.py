"""→ da/LEM.json {pamatforma|šķira : [šķira, dzimte, {forma:[vietas]}, avots]}, UNK.json, heads.json"""
import json,re,collections,sqlite3
import datok;from datok import WR
from dkan import *
D='da/';W=json.load(open(D+'W.json'));low=collections.defaultdict(list);cas={}
for w,v in W.items():low[w.lower()]+=v;cas.setdefault(w.lower(),w)
FQ={}
for s in open(D+'da_full.txt'):
    q=s.split()
    if len(q)==2 and int(q[1])>1:FQ[q[0]]=int(q[1])
CEN={}
for l,ok,c in KC.execute('select lemma,ok,cent from sem'):CEN[l,ok[:3]]=max(CEN.get((l,ok[:3]),0),int(c or 0)+1)
OK3={'N':'sb.','V':'vb.','A':'adj'}
heads=collections.Counter();hp=collections.defaultdict(collections.Counter)
def cw(m):return WR.findall(re.sub(r'\([^)]*\)','',m))
FNW=set('at en et den det de sig være noget nogen nogle'.split())
for x in list(datok.cards())+list(datok.lessons()):
    t=datok.clean(x[4]);q=t.split(' • ') if x[2]=='@' else [t.split(' = ')[0]] if x[2]=='C' else [t] if x[2]=='L' and len(t.split())<=4 and not re.search('[.?!]',t) else []
    for m in q:
        for p in re.split('[;,] ',m):
            c=[w for w in cw(p) if w.lower() not in FNW] or cw(p)
            for w in c:heads[w.lower()]+=1
def sc(w,a):
    l,p,g,n,s,d,i=a
    r={'N':3,'K':1.5,'E':1.5,'U':1}[n]
    import math
    r+=min(3,math.log10(FQ.get(l.lower(),1)+1)/1.5)
    if l.lower()==w:r+=.6
    r+=min(1,CEN.get((l,OK3.get(p,p)),0)*.4)
    if p in 'FXW' :r-=4
    if p=='Np' and w==cas.get(w,w):r-=4
    if g=='vb.imp':r-=2.2
    if 'pass' in g and l+'s' in FQ:r-=.3
    if p in 'SCPM':r+=2.5
    if g.startswith('adj.adv') and not g.endswith(('kompar','superl')):r-=.4
    return r
@functools.lru_cache(None)
def best(w):
    A=sorted(an(w),key=lambda a:-sc(w,a));return A[0] if A else None
if __name__=='__main__':
    L={};U={};HD=set()
    for w,v in low.items():
        a=best(w)
        if a:k=a[0]+'|'+a[1];d=L.setdefault(k,[a[1],a[5],{},a[4]])
        elif dalas(w):
            z=dalas(w);b=next((a for a in sorted(an(z[-1]),key=lambda a:-sc(z[-1],a)) if a[1]=='N' and a[3] in 'NKE'),None) or best(z[-1]);i=w.rfind(z[-1]);k=w[:i]+b[0]+'|'+b[1];d=L.setdefault(k,[b[1],b[5],{},'salikt '+'+'.join(z)])
        else:U[cas[w]]=v;continue
        d[2].setdefault(cas[w],[]).extend(v)
        if w in heads:HD.add(k)
    json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(HD),open(D+'heads.json','w'),ensure_ascii=False)
    print('pamatformas',len(L),'virsrakstos',len(HD),'nezināmi',len(U))
