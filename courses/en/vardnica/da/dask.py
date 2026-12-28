"""Kopīgā DA bibliotēka: COR/COR.EXT (rakstība, locījumi), COR.SEM + DanNet (dāņu skaidrojumi), kaikki, sešas Vikivārdnīcas, DanNet–WordNet (OMW), PONS EN–DE."""
import json,re,os,sys,sqlite3,collections,functools
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True;os.chdir('/home/claude/w')
import datok;from datok import WR
from dkan import *
import lem_da
from lem_da import best,FQ
D='/home/claude/w/da/';KA=sqlite3.connect(D+'kaik.sqlite')
@functools.lru_cache(None)
def KG(l):return list(dict.fromkeys(KA.execute('select p,g,t from k where l=?',(l,)).fetchall()))
@functools.lru_cache(None)
def wn(l):return KA.execute('select distinct s.id,s.gl from l join s on s.id=l.id where l.w=?',(l.lower(),)).fetchall()
@functools.lru_cache(None)
def SEM(l):return KC.execute('select ok,kon,nr,hyper,syn,rel,restr,def,ex from sem where lemma=?',(l,)).fetchall()
def dn(l,n=300,ex=0):
    o=[]
    for ok,kon,nr,hy,sy,rel,re_,d,e in SEM(l):
        t=d or ('('+hy.replace('|',', ')+')' if hy else '')
        if sy:t+=' = '+sy.replace('|',', ')[:50]
        if re_:t+=' ['+re_+']'
        if ex and e:t+=' «'+e[:90]+'»'
        o.append(((ok+kon+' ') if not o or (len(o) and ok[:2]!=o0) else '')+nr+' '+t);o0=ok[:2]
    return ' | '.join(o)[:n]
def daļas(l):
    if okw(l):return ()
    return dalas(l)
def sk(l,n=260):
    a=dn(l,n) or dn(l.lower(),n);e='; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in KG(l)[:5])
    return ' ¦ '.join(x for x in ('DanNet: '+a if a else '','EN Vikiv.: '+e if e else '','Wikt: '+'; '.join(f'{p} {b[:35]}' for p,b in SW[l.lower()][:5]) if l.lower() in SW else '') if x)[:n]
nz=lambda t:re.sub(r'\s+',' ',t).strip().lower()
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
for s in open('dl/tr_da.tsv'):
    e,w,p,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if e.endswith('>'):
        SW[nz(t)].append((e[:2],'= '+g[:120]))
        for q in re.split(r'[,;] ',re.sub(r'\([^)]*\)|^\(\d[\d.]*\)','',g))[:5]:X2S[e[:2],q.strip(' .').lower()].add(nz(t))
    else:
        for tt in re.split(r'[,;/] ',re.sub(r'\([^)]*\)','',t)):
            tt=nz(tt);SW[tt].append((e,w+(' ('+g[:50]+')' if g else '')));X2S[e,w.lower()].add(tt)
EX=collections.defaultdict(set);ENS=collections.defaultdict(set)
for s in open('dl/en_x.tsv'):
    w,p,c,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if c=='da':t=nz(re.sub(r'\([^)]*\)','',t));ENS[w.lower()].add(t)
    EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('dl/en-de.json'))['en']:
    h=re.sub('[¹²³⁴⁵⁶]','',r[1]).replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
WNE=collections.defaultdict(set)
for e,l in KA.execute('select distinct e.w,l.w from e join l on l.id=e.id'):WNE[e].add(l)
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for k,v in LEM.items():
    for w,q in v[2].items():F2L[w.lower()][k]+=len(q)
def key(w):
    """'lemma|šķira' formai"""
    if w.lower() in F2L:return F2L[w.lower()].most_common(1)[0][0]
    a=best(w.lower())
    if a:return a[0]+'|'+a[1]
    z=dalas(w.lower())
    if z and best(z[-1]):
        b=next((a for a in sorted(an(z[-1]),key=lambda a:-lem_da.sc(z[-1],a)) if a[1]=='N' and a[3] in 'NKE'),None) or best(z[-1]);return w.lower()[:w.lower().rfind(z[-1])]+b[0]+'|'+b[1]
    if 0:return w.lower()[:w.lower().rfind(z[-1])]+best(z[-1])[0]+'|'+best(z[-1])[1]
    return w+'|'
def lem(w):
    o=[key(w).split('|')[0]]
    for a in an(w):
        if a[3] in 'NE':o.append(a[0])
    return list(dict.fromkeys(o))
FN=set('at en et den det de sig er være noget nogen nogle ens'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();o=[m,re.sub('^(at|en|et|den|det) ','',m)]
    if len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o.append(l.lower())
    return [x for x in dict.fromkeys(o) if x]
@functools.lru_cache(None)
def hits(en,m):
    Hh=set();Vv=set(var(m));e=norm(en)
    if not e:return ()
    X=EX.get(e,set())
    if Vv&ENS.get(e,set()):Hh.add('EnV')
    if Vv&WNE.get(e,set()):Hh.add('DaWN')
    ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
    for v in Vv:
        g=' '.join(x[1].lower() for x in KG(v))
        if g and all(re.search(r'\b'+re.escape(k)+r'\b',g) for k in ks):Hh.add('EnV')
    for c in('cs','pl','ru','fr','de'):
        B={t for cc,t in X if cc==c}|(PD.get(e,set()) if c=='de' else set())
        if any(v in X2S.get((c,b),()) for b in B for v in Vv):Hh.add(c+'V')
    return tuple(sorted(Hh))
def info(l,n=300):
    l=l.lower();o=[];k=KG(l)
    if k:o.append('EN: '+'; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in k[:6]))
    if SW.get(l):o.append('Wikt: '+'; '.join(f'{e} {w[:40]}' for e,w in SW[l][:7]))
    return ' ¦ '.join(o)[:n]
SEG={'EnV':'angļu','csV':'čehu','deV':'vācu','plV':'poļu','ruV':'krievu','frV':'franču'}
