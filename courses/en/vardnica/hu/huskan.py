"""Kopīgā HU bibliotēka: HuWN (skaidrojumi ungāriski, sinonīmi, angļu sasaiste), kaikki, Vikivārdnīcas (EN, CS, DE, PL, RU, FR), PONS EN–DE, Hunspell hu_HU ar morfoloģiju."""
import json,re,os,sys,sqlite3,collections,functools,subprocess
W0=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import hutok,simplemma,hu_ord as O
from hutok import WR
D='/home/claude/w/hu/';WN=sqlite3.connect(D+'huwn.sqlite');KA=sqlite3.connect(D+'kaik.sqlite')
@functools.lru_cache(None)
def wn(l):
    """[(sinonīmi, skaidrojums, angļu vārdi, angļu skaidrojums)]"""
    return WN.execute('select distinct s.lits,s.d,s.en,s.gl from l join s on s.id=l.id where l.w=?',(l.lower(),)).fetchall()
@functools.lru_cache(None)
def KG(l):return list(dict.fromkeys(KA.execute('select p,g,t from k where l=?',(l,)).fetchall()))
@functools.lru_cache(None)
def kf(w):return KA.execute('select distinct l,p,t from f where w=?',(w,)).fetchall()
def head(l):return bool(wn(l) or KG(l))
SH={'noun':'N','noun_prs':'Np','noun_pron':'P','adj':'A','adj_num':'M','vrb':'V','adv':'R','conj':'C','post':'S','det':'P','intj':'I','prep':'O'}
KP={'noun':'N','name':'Np','verb':'V','adj':'A','adv':'R','num':'M','pron':'P','det':'P','conj':'C','postp':'S','intj':'I','particle':'Q'}
hu_low=lambda w:any(l==l.lower() for (l,) in WN.execute('select lits from s join l on l.id=s.id where l.w=?',(w.lower(),))) or w.islower()
@functools.lru_cache(None)
def base(w,st,d):
    """atvasināta vārda (részletezését) pamatforma bez locījuma galotnes (részletezés)"""
    C=[]
    for i in range(max(3,len(st)-1),len(w)):
        p=w[:i];C+=[p]+([p[:-1]+{'á':'a','é':'e'}[p[-1]]] if p[-1] in 'áé' else [])
    O._run(C)
    for p in C:
        if any(a['ds'] and a['ds'][-1]==d and not a['inf'] for a in O._C.get(p,[])):return p
    return st
@functools.lru_cache(None)
def an(w):
    """[(pamatforma, vārdšķira, apraksts)] labākais pirmais"""
    z=collections.OrderedDict()
    for v in dict.fromkeys([w,w.lower()]):
        for l,p,t in kf(v):
            if p in('suffix','prefix','character','symbol'):continue
            s=(6 if t=='hw' else 4)+(1 if v==w else 0)-(2 if p=='name' else 0);k=(l,KP.get(p,'O'));z[k]=max(z.get(k,(0,))[0],s),t
    if wn(w) and not any(k[0].lower()==w.lower() for k in z):z[w.lower() if hu_low(w) else w,'']=(5,'HuWN')
    for a in O.look(w):
        l=a['lemma'];p=SH.get(a['pos'],'O')
        if a['ds']:
            d=a['ds'][-1];p='N' if 'noun' in d else 'A' if 'adj' in d else 'R' if 'adv' in d else 'V' if 'vrb' in d else p
            if any(k[1]==p for k in z):continue
            l=w.lower() if not a['inf'] else base(w.lower(),l,d)
        if a['comp']:l=''.join(re.findall('.+',a['comp'].replace('+','')))
        k=(l,p);q=' '.join(a['inf']) or 'pamatforma'
        if k not in z:z[k]=(3+(1 if head(l) else 0),q)
        else:z[k]=(z[k][0]+1,z[k][1])
    for k in list(z):
        g=KG(k[0])
        if g and all(re.search(r'(possessive|singular|plural|participle|person|subjunctive|form) of ',x[1]) for x in g) and len({q[0] for q in z})>1:z[k]=(z[k][0]-6,z[k][1])
    s=simplemma.lemmatize(w,lang='hu')
    r=[(l,p,t,n+(2 if l==s else 0)) for (l,p),(n,t) in z.items()]
    r.sort(key=lambda x:-x[3]);return [x[:3] for x in r]
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
nz=lambda t:re.sub(r'\s+',' ',t).strip().lower()
if os.path.exists('/home/claude/w/dl/tr_hu.tsv'):
  for s in open('/home/claude/w/dl/tr_hu.tsv'):
    e,w,p,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if e.endswith('>'):
        SW[nz(t)].append((e[:2],'= '+g[:120]))
        for q in re.split(r'[,;] ',re.sub(r'\([^)]*\)|^\(\d[\d.]*\)','',g))[:5]:X2S[e[:2],q.strip(' .').lower()].add(nz(t))
    else:
        for tt in re.split(r'[,;/] ',re.sub(r'\([^)]*\)','',t)):
            tt=nz(tt);SW[tt].append((e,w+(' ('+g[:50]+')' if g else '')));X2S[e,w.lower()].add(tt)
EX=collections.defaultdict(set);ENS=collections.defaultdict(set)
for s in open('/home/claude/w/dl/en_x.tsv'):
    w,p,c,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if c=='hu':t=nz(re.sub(r'\([^)]*\)','',t));ENS[w.lower()].add(t)
    EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('/home/claude/w/dl/en-de.json'))['en']:
    h=re.sub('[¹²³⁴⁵⁶]','',r[1]).replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
FQ={}
for s in open(D+'fq.txt'):
    q=s.split()
    if len(q)==2:FQ[q[0]]=int(q[1])
WNE=collections.defaultdict(set)
for e,l in WN.execute('select distinct e.w,l.w from e join l on l.id=e.id'):WNE[e].add(l)
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,v in LEM.items():
    for w,q in v[1].items():F2L[w.lower()][l]+=len(q)
def lem(w):
    if w.lower() in F2L:return [l for l,_ in F2L[w.lower()].most_common()]
    return list(dict.fromkeys(l for l,*_ in an(w))) or [w]
FN=set('a az egy és vagy is hogy nem valami valamit valaki valakit valakinek valaminek valakivel valamivel valamire valakire valamihez valahol valahová lenni van magát magának'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();m=re.sub(r'^(a|az|egy|én|te|ő|mi|ti|ők) ','',m);o=[m]
    if len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o.append(l.lower())
    return [x for x in dict.fromkeys(o) if x]
@functools.lru_cache(None)
def hits(en,m):
    Hh=set();V=set(var(m));e=norm(en)
    if not e:return ()
    X=EX.get(e,set())
    if V&ENS.get(e,set()):Hh.add('EnV')
    if V&WNE.get(e,set()):Hh.add('HuWN')
    ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
    for v in V:
        g=' '.join(x[1].lower() for x in KG(v))
        if g and all(re.search(r'\b'+re.escape(k)+r'\b',g) for k in ks):Hh.add('EnV')
    for c in('cs','pl','ru','fr','de'):
        B={t for cc,t in X if cc==c}|(PD.get(e,set()) if c=='de' else set())
        if any(v in X2S.get((c,b),()) for b in B for v in V):Hh.add(c+'V')
    return tuple(sorted(Hh))
def info(l,n=300):
    l=l.lower();o=[];k=KG(l)
    if k:o.append('EN: '+'; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in k[:6]))
    if SW.get(l):o.append('Wikt: '+'; '.join(f'{e} {w[:40]}' for e,w in SW[l][:7]))
    return ' ¦ '.join(o)[:n]
def H(l,n=300):
    """HuWN: None = nav, '' = bez skaidrojuma"""
    R=wn(l)
    if not R:return None
    R=sorted(R,key=lambda r:not r[1])
    return ' ## '.join((r[1] or '')+(' [sin.: '+r[0]+']' if ',' in r[0] else '')+(' {EN: '+r[2][:60]+'}' if r[2] else '') for r in R if r[1] or r[2] or ',' in r[0])[:n]
def hunbad(ws):
    O._spell(list(ws));return {w for w in ws if O._BAD[w]}
@functools.lru_cache(None)
def hsyn(en,m):
    """HuWN sinonīms, kas citos avotos ir šī angļu vārda tulkojums (ne paša vārda forma)"""
    c=cw(m)
    if len(c)!=1:return ''
    L=lem(c[0])[:2]
    for l in L:
        for r in wn(l):
            for q in r[0].split(', '):
                if q.lower() in [x.lower() for x in L] or len(q)<3 or set(lem(q))&set(L):continue
                if [h for h in hits(en,q) if h!='HuWN']:return q
    return ''
def allhits(en,m):
    z=list(hits(en,m))
    if 'HuWN' not in z:
        q=hsyn(en,m)
        if q:z+=['HuWN sin. „'+q+'”']
    return tuple(z)
