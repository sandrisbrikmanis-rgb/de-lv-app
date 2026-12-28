"""Kopīgā DA bibliotēka: COR/COR.EXT (rakstība, locījumi), COR.SEM + DanNet (dāņu skaidrojumi), kaikki, sešas Vikivārdnīcas, DanNet–WordNet (OMW), PONS EN–DE."""
import json,re,os,sys,sqlite3,collections,functools
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True;os.chdir('/home/claude/w')
import nbtok;from nbtok import WR
from nkan import *
import lem_nb
from lem_nb import best,FQ
D='/home/claude/w/nb/';KA=sqlite3.connect(D+'kaik.sqlite')
@functools.lru_cache(None)
def KG(l):return list(dict.fromkeys(KA.execute('select p,g,t from k where l=?',(l,)).fetchall()))
@functools.lru_cache(None)
def wn(l):return KA.execute('select distinct s.id,s.gl from l join s on s.id=l.id where l.w=?',(l.lower(),)).fetchall()
ART={}
if os.path.exists(D+'art.jsonl'):
    for x in open(D+'art.jsonl'):
        try:i_,a_=json.loads(x)
        except Exception:continue
        if a_:ART[int(i_)]=a_
FORM=dict(json.loads(x) for x in open(D+'form.jsonl')) if os.path.exists(D+'form.jsonl') else {}
def _t(e):
    c=e.get('content','');it=list(e.get('items',[]))
    def r(m):
        if not it:return ''
        x=it.pop(0)
        if x.get('type_')=='article_ref':return (x.get('lemmas') or [{}])[0].get('lemma','')+(x.get('definition_order') and f" ({x['definition_order']})" or '')
        return x.get('text') or REL.get(x.get('id',''),x.get('id',''))
    return re.sub(r'\s+',' ',re.sub(r'\$',r,c)).strip()
REL={'el':'el.','jf':'jf.','fk':'fk.','eg':'eg.','m':'m.','o':'og','bl':'bl.','av':'av','no':'no.','nå':'nå','sj':'sj.'}
def _d(a,ex=0):
    """[(nr, tekst, [piemēri])]"""
    o=[]
    def go(L,nr):
        k=0
        for d in L:
            if d.get('type_')=='definition':
                k+=1;n=(nr+'.' if nr else '')+str(k);T=[];X=[];S=[]
                for e in d.get('elements',[]):
                    y=e.get('type_')
                    if y in('explanation','compound_list'):
                        if y=='explanation':T.append(_t(e))
                    elif y=='example':X.append(_t(e.get('quote',{})))
                    elif y=='definition':S.append(e)
                    elif y=='sub_article':X.append('~'+(e.get('lemmas') or [''])[0]+': '+' / '.join(z[1] for z in _d(e.get('article') or {}) if z[1]))
                if T or X:o.append((n,'; '.join(T),X))
                go(S,n)
            elif d.get('type_')=='definition_list':go(d.get('elements',[]),nr)
    go((a.get('body') or {}).get('definitions',[]),'')
    return o
CL={'NOUN':'subst','VERB':'verb','ADJ':'adj','ADV':'adv'}
@functools.lru_cache(None)
def artl(l):
    q=[x[0] for x in KC.execute('select art from h where l=?',(l.lower(),))] or FORM.get(l.lower(),[])
    return [i for i in q if i in ART]
def galva(i):
    a=ART[i];p=[q for L in a.get('lemmas',[]) for q in L.get('paradigm_info',[])];t=[]
    for q in p:
        g=' '.join({'NOUN':'subst','Masc':'m','Fem':'f','Neuter':'n','VERB':'verb'}.get(x,x) for x in q.get('tags',[]))
        if g not in t:t.append(g)
    return ' / '.join(t[:3])
def dn(l,n=300,ex=0):
    o=[]
    for i in artl(l):
        z=[f'{nr} {t}'+((' «'+'; '.join(X[:3])[:160]+'»') if ex and X else (' «'+X[0][:70]+'»' if X and not t else '')) for nr,t,X in _d(ART[i])]
        o.append(galva(i)+': '+' | '.join(z))
    return ' || '.join(o)[:n]
def daļas(l):
    if okw(l):return ()
    return dalas(l)
def sk(l,n=260):
    a=dn(l,n) or dn(l.lower(),n);e='; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in KG(l)[:5])
    return ' ¦ '.join(x for x in ('BOB: '+a if a else '','EN Vikiv.: '+e if e else '','Wikt: '+'; '.join(f'{p} {b[:35]}' for p,b in SW[l.lower()][:5]) if l.lower() in SW else '') if x)[:n]
nz=lambda t:re.sub(r'\s+',' ',t).strip().lower()
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
for s in open('dl/tr_nb.tsv'):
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
    if c in('nb','no'):t=nz(re.sub(r'\([^)]*\)','',t));ENS[w.lower()].add(t)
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
        b=next((a for a in sorted(an(z[-1]),key=lambda a:-lem_nb.sc(z[-1],a)) if a[1]=='N' and a[3] in 'NKE'),None) or best(z[-1]);return w.lower()[:w.lower().rfind(z[-1])]+b[0]+'|'+b[1]
    if 0:return w.lower()[:w.lower().rfind(z[-1])]+best(z[-1])[0]+'|'+best(z[-1])[1]
    return w+'|'
def lem(w):
    o=[key(w).split('|')[0]]
    for a in an(w):
        if a[3]=='N':o.append(a[0])
    return list(dict.fromkeys(o))
FN=set('å en ei et den det de seg er være noe noen til'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();o=[m,re.sub('^(å|en|ei|et|den|det) ','',m)]
    if len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o.append(l.lower())
    return [x for x in dict.fromkeys(o) if x]
@functools.lru_cache(None)
def hits(en,m):
    Hh=set();Vv=set(var(m));e=norm(en)
    if not e:return ()
    X=EX.get(e,set())
    if Vv&ENS.get(e,set()):Hh.add('EnV')
    if Vv&WNE.get(e,set()):Hh.add('NoWN')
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
