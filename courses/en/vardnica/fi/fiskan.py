"""Kopīgā FI bibliotēka: KTS (Kotus) no keša, FinnWordNet, kaikki, Vikivārdnīcas (EN, CS, DE, PL, RU, FR), PONS EN–DE, Voikko."""
import json,re,os,sys,sqlite3,collections,functools,urllib.parse
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True;os.chdir('/home/claude/w')
import fitok,kts;from fitok import WR
from voi import an,V
D='/home/claude/w/fi/';KA=sqlite3.connect(D+'kaik.sqlite')
def kesa(w):return os.path.exists(os.path.join(kts.K,urllib.parse.quote(w,safe='')+'.json'))
@functools.lru_cache(None)
def KT(w):
    """None = nav vēl meklēts; [] = KTS nav; citādi šķirkļi ar tieši šo vārdu"""
    if not kesa(w):return None
    return [e for e in kts.isi(w) if e[0].strip('-').lower()==w.strip('-').lower()]
def ktxt(w,n=400,ex=2):
    r=KT(w)
    if r is None:return None
    o=[]
    for h,N,F in r:
        for i,(nr,a,d,P) in enumerate(N):
            if d or P:o.append((a+' ' if a else '')+re.sub(r'^(substantiivi|verbi|adjektiivi|adverbi)\s*','',d)+(' ['+' ¦ '.join(P[:ex])+']' if P and ex else ''))
    return ' ## '.join(o)[:n]
@functools.lru_cache(None)
def KG(l):return list(dict.fromkeys(KA.execute('select p,g,t from k where l=?',(l,)).fetchall()))
@functools.lru_cache(None)
def wn(l):return KA.execute('select distinct s.id,s.gl from l join s on s.id=l.id where l.w=?',(l.lower(),)).fetchall()
KS={x.strip().lower() for x in open(D+'kotus.txt') if x.strip()}
JK=collections.defaultdict(set)
for b in re.findall(r'<word id.*?</word>',open(D+'joukahainen.xml').read(),re.S):
    fl=set(re.findall('<flag>([^<]*)',b))&{'dialect','old','incorrect','confusing','inappropriate','foreign'}
    if fl:
        for f in re.findall('<form>([^<]*)',b):JK[f.replace('=','').lower()]|=fl
    elif True:
        for f in re.findall('<form>([^<]*)',b):JK[f.replace('=','').lower()]|=set()
def kotus(l):
    l=l.lower()
    if l in KS:return 'Kotus sanalista'
    d=daļas(l)
    if len(d)>1 and all(q.lower() in KS or q.lower() in SG for q in d):return 'saliktenis, daļas Kotus sanalistā ('+' + '.join(d)+')'
    return ''
SG={'nainen'}
def sk(l,n=260):
    """skaidrojums: KTS (ja kešā), citādi angļu Vikivārdnīca un FinnWordNet"""
    k=ktxt(l,n) if kesa(l) else ''
    e='; '.join(x[1][:90]+(f' [{x[2]}]' if x[2] else '') for x in KG(l)[:7]) or '; '.join(x[1][:90] for x in KG(l.lower())[:7]);w=' / '.join(g.split(';')[0][:60] for _,g in wn(l)[:4])
    return ' ¦ '.join(x for x in ('KTS: '+k if k else '','EN Vikiv.: '+e if e else '','FiWN: '+w if w else '','Wikt: '+'; '.join(f'{a} {b[:35]}' for a,b in SW[l.lower()][:6]) if l.lower() in SW else '') if x)[:n]
nz=lambda t:re.sub(r'\s+',' ',t).strip().lower()
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
for s in open('dl/tr_fi.tsv'):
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
    if c=='fi':t=nz(re.sub(r'\([^)]*\)','',t));ENS[w.lower()].add(t)
    EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('dl/en-de.json'))['en']:
    h=re.sub('[¹²³⁴⁵⁶]','',r[1]).replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
FQ={}
for s in open(D+'fi_full.txt'):
    q=s.split()
    if len(q)==2 and int(q[1])>1:FQ[q[0]]=int(q[1])
WNE=collections.defaultdict(set)
for e,l in KA.execute('select distinct e.w,l.w from e join l on l.id=e.id'):WNE[e].add(l)
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,v in LEM.items():
    for w,q in v[1].items():F2L[w.lower()][l]+=len(q)
def lem(w):
    if w.lower() in F2L:return [l for l,_ in F2L[w.lower()].most_common()]
    return list(dict.fromkeys(l for l,*_ in an(w))) or [w]
FN=set('olla on ja tai se ei että joku jokin jotakin jotain jonkin jonkun jossakin johonkin jostakin joltakin jollekin joksikin jollakin jotakuta johonkuhun itse itsensä oman omaan'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();o=[m]
    if len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o.append(l.lower())
    return [x for x in dict.fromkeys(o) if x]
@functools.lru_cache(None)
def hits(en,m):
    Hh=set();Vv=set(var(m));e=norm(en)
    if not e:return ()
    X=EX.get(e,set())
    if Vv&ENS.get(e,set()):Hh.add('EnV')
    if Vv&WNE.get(e,set()):Hh.add('FiWN')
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
def daļas(l):
    for a in an(l):
        if a[0].lower()==l.lower() and len(a[3])>1:return a[3]
    return []
SEG={'EnV':'angļu','csV':'čehu','deV':'vācu','plV':'poļu','ruV':'krievu','frV':'franču'}
