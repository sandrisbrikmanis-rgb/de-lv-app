"""→ nb/LEM.json {pamatforma|šķira : [šķira, dzimte, {forma:[vietas]}, avots]}, UNK.json, heads.json"""
import json,re,collections,sqlite3
import nbtok;from nbtok import WR
from nkan import *
D='nb/';W=json.load(open(D+'W.json'));low=collections.defaultdict(list);cas={}
for w,v in W.items():low[w.lower()]+=v;cas.setdefault(w.lower(),w)
FQ={}
for s in open(D+'no_full.txt'):
    q=s.split()
    if len(q)==2 and int(q[1])>1:FQ[q[0]]=int(q[1])
ENG=set(json.load(open(D+'enw.json')))-{'statement'}
heads=collections.Counter();hp=collections.defaultdict(collections.Counter)
def cw(m):return WR.findall(re.sub(r'\([^)]*\)','',m))
FNW=set('å en ei et den det de seg være noe noen til'.split())
for x in list(nbtok.cards())+list(nbtok.lessons()):
    t=nbtok.clean(x[4]);q=t.split(' • ') if x[2]=='@' else [t.split(' = ')[0]] if x[2]=='C' else [t] if x[2]=='L' and len(t.split())<=4 and not re.search('[.?!]',t) else []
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
    if p in 'FXW' :r-=4
    if g.startswith('vb.part') or g=='vb.pass':r-=.3
    if '.pl.' in g and p=='N':r-=.1
    if p=='N' and g.endswith('sg.best'):r+=.35
    if p=='Np' and w==cas.get(w,w):r-=4
    if g=='vb.imp':r-=2.2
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
        if a:k=a[0]+'|'+a[1];d=L.setdefault(k,[a[1],'/'.join(dict.fromkeys(x[5] for x in an(a[0]) if x[0]==a[0] and x[1]=='N' and x[5])) if a[1]=='N' else '',{},a[4]])
        elif dalas(w) and best(dalas(w)[-1]) and w not in ENG and (cas[w][1:]==cas[w][1:].lower() or re.match(r'[A-Z]+-[a-zæøå]+$|smart-',cas[w]) and cas[w]!='o-RI-gi-nal'):
            z=dalas(w);b=next((a for a in sorted(an(z[-1]),key=lambda a:-sc(z[-1],a)) if a[1]=='N' and a[3] in 'NKE'),None) or best(z[-1]);i=w.rfind(z[-1]);k=w[:i]+b[0]+'|'+b[1];d=L.setdefault(k,[b[1],b[5],{},'salikt '+'+'.join(z)])
        else:U[cas[w]]=v;continue
        d[2].setdefault(cas[w],[]).extend(v)
        if w in heads:HD.add(k)
    json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(HD),open(D+'heads.json','w'),ensure_ascii=False)
    print('pamatformas',len(L),'virsrakstos',len(HD),'nezināmi',len(U))
