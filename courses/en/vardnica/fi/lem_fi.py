"""→ fi/LEM.json {pamatforma:[vārdšķira,{forma:[vietas]}]}, UNK.json, heads.json, seciba.txt (KTS meklēšanas secība)"""
import json,re,collections
import fitok;from fitok import WR
from voi import an
D='fi/';W=json.load(open(D+'W.json'))
def cw(m):return WR.findall(re.sub(r'\([^)]*\)','',m))
heads=collections.Counter()
for x in list(fitok.cards())+list(fitok.lessons()):
    t=fitok.clean(x[4]);q=t.split(' • ') if x[2]=='@' else [t.split(' = ')[0]] if x[2]=='C' else [t] if x[2]=='L' and len(t.split())<=3 and not re.search('[.?!]',t) else []
    for m in q:
        for p in re.split('[;,] ',m):
            c=cw(p)
            for w in c:heads[w.lower()]+=len(c)==1
KS={x.strip().lower() for x in open(D+'kotus.txt') if x.strip()}
FQ={}
for _s in open(D+'fi_full.txt'):
    _q=_s.split()
    if len(_q)==2 and int(_q[1])>20:FQ[_q[0]]=int(_q[1])
import sqlite3
_K=sqlite3.connect(D+'kaik.sqlite');BAD=set()
_g=collections.defaultdict(list)
for l,t in _K.execute('select l,t from k'):_g[l].append(t)
BAD={l for l,v in _g.items() if all(set(t.split(','))&{'dialectal','archaic','dated','obsolete','rare'} for t in v)}
FIX={'lyhintä':'lyhyt','lyhin':'lyhyt','hääsalista':'hääsali','hätiköityjä':'hätiköity','tikkailla':'tikkaat','tikkaille':'tikkaat','tikkailta':'tikkaat','pinseteillä':'pinsetit','siskokset':'siskokset','opinnot':'opinnot','opintojen':'opinnot','opintoja':'opinnot','opintoihin':'opinnot','yhdysvalloissa':'Yhdysvallat','yhdysvaltojen':'Yhdysvallat','yhdysvallat':'Yhdysvallat','yhdysvaltoihin':'Yhdysvallat','tarkistin':'tarkistaa','annan':'antaa','kauttaaltaan':'kauttaaltaan','kanssakäymistä':'kanssakäyminen','kanssakäyminen':'kanssakäyminen','ensitapaaminen':'ensitapaaminen','kenellä':'kuka','kenelle':'kuka','kenen':'kuka','ketä':'kuka','kenet':'kuka','keneltä':'kuka','molemmat':'molemmat','molempia':'molemmat','molempien':'molemmat','molemmissa':'molemmat','molemmille':'molemmat','molemmilla':'molemmat'}
KAL=set(_g)
def best(w):
    r=best0(w)
    if not r:return r
    l=r[0].replace('=','')
    if l.lower() not in KS and l not in KAL and r[1] in('N','A','NA'):
        for p in ((l[:-3]+'set',) if l.endswith('nen') else ())+(l+'t',l+'et'):
            if p.lower() in KS or p in KAL:l=p;break
            d=[x for x in r[3]]
            if len(d)>1 and l.lower().endswith(d[-1].lower()) and (d[-1]+'t') in KS:l=l+'t';break
    return (l,)+tuple(r[1:])
def best0(w):
    A=an(w)
    lw=w.lower()
    if lw in FIX:return (FIX[lw],'P' if FIX[lw] in('kuka','molemmat') else 'V' if FIX[lw] in('antaa','tarkistaa') else 'A' if FIX[lw] in('lyhyt','hätiköity') else 'N','',[FIX[lw]])
    if not A:return (lw,'N','',[]) if lw in KS else None
    if lw in KS and not heads.get(lw) and not any(x[0].lower()==lw for x in A) and lw.endswith(('sti','in','lla','llä','lle','lta','ltä','ssa','ssä','na','nä','nsa','nsä')) and (lw,) :return (lw,'R','',[])
    import math
    def sc(x):
        l=x[0].lower();return (3 if l in KS else 0)-(6 if l in BAD else 0)+math.log10(FQ.get(l,1))-(1.5*(len(x[3])-1) if l not in KS else 0)-(3 if x[1]=='Np' and w==lw else 0)+(1 if l==lw else 0)
    P=[x for x in A]
    # divdabis: pievieno darbības vārdu
    A=sorted(P,key=lambda x:-sc(x))
    for x in A:
        if heads.get(w.lower()) and x[0].lower()==w.lower() and x[0].lower() not in BAD:return x
    a=A[0]
    # divdabis → darbības vārds, ja pats nav virsraksts
    if len(a[3])==1 and a[3][0].lower()!=a[0].lower() and re.search('active|passive|agent|negative|MA-inf|E-inf',a[2]) and a[1] in 'NA':
        if a[3][0].endswith(('a','ä')):return (a[3][0],'V',a[2],a[3])
    return a
if __name__=='__main__':
    L={};U={};HD=set()
    for w,v in W.items():
        a=best(w)
        if not a:U[w]=v;continue
        d=L.setdefault(a[0],[a[1],{},a[3]]);d[1].setdefault(w,[]).extend(v)
        if w.lower() in heads:HD.add(a[0])
    json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(HD),open(D+'heads.json','w'),ensure_ascii=False)
    n=lambda l:sum(map(len,L[l][1].values()))
    S=sorted(HD,key=lambda l:-n(l))+sorted(set(L)-HD,key=lambda l:-n(l))
    en=set()
    S=[l for l in S if len(l)>1 and L[l][0]!='Np']
    # salikteņa daļas beigās
    P=[p for l in S for p in L[l][2] if len(L[l][2])>1 and len(p)>1]
    S=list(dict.fromkeys(S+[p for p in P]))
    open(D+'seciba.txt','w').write('\n'.join(S)+'\n');print('lemmas',len(L),'heads',len(HD),'unk',len(U),'KTS',len(S))
