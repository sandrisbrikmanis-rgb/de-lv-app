"""Kopīgā SL bibliotēka: tag.json (classla) + Sloleks → pamatformas; Fran šķirkļi no keša; Vikivārdnīca (palīgs)."""
import json,re,sys,os,collections,glob,gzip,sqlite3
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import sltok,fran
from sltok import WR
from fran import slug,burti
D='/home/claude/w/sl/'
A=json.load(open(D+'A.json'))
IDX=json.load(open(D+'fran/idx.json'));SS=IDX['sskj2-slovar-slovenskega-knjiznega-jezika-2'];SP=IDX['slovenski-pravopis']
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,(k,f) in LEM.items():
    for w,v in f.items():F2L[w.lower()][l]+=len(v)
RES={};RESP={}
def reload():
    global RES,RESP
    for n,d in(('133','RES'),('134','RESP')):
        p=D+f'fran/res{n}.json'
        if os.path.exists(p):globals()[d]=json.load(open(p))
reload();_c={}
def lapa(d,i):
    if (d,i) not in _c:_c[d,i]=json.load(open(f'{D}fran/lapas/{d}-{i}.json'))
    return _c[d,i]
def ent(l,d='133'):
    """[(virsraksts,teksts)] tikai, ja rakstība (ar č š ž) sakrīt; [] ja nav; None ja nav meklēts"""
    R=RES if d=='133' else RESP;o=[];m=False
    for q in (l,l.lower(),l+' se',l+' si'):
        if q in R:
            m=True
            for i in R[q] or []:
                h,t=lapa(d,i)
                if burti(h).replace('-','').replace(' ','')==burti(q).replace('-','').replace(' ','') and (h,t) not in o:o.append((h,t))
            if o:break
    return o if m else None
def lem(w):
    w=w.lower()
    if w in F2L:return [l for l,_ in F2L[w].most_common()]
    return list(dict.fromkeys(r[0] for r in A.get(w,[]))) or [w]
def irs(l):return [k for k in IDX if slug(l) in IDX[k]]
def sk(l,n=300):
    e=ent(l)
    if e is None:return l+': (nav lasīts)'
    if not e:return ''
    return ' ‖ '.join(re.sub(r'\s+',' ',t)[:max(120,n//len(e))] for h,t in e[:5])
KG=collections.defaultdict(list)
for s in gzip.open('/home/claude/w/dl/kaikki.gz','rt'):
    d_=json.loads(s)
    for q in d_.get('senses',[]):
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d_['word'].lower()].append((d_['pos'],g))
FQ={}
for s in open('/home/claude/w/src/sl_full.txt'):
    p=s.split()
    if len(p)==2:FQ[p[0]]=int(p[1])
FN=set('in ali je se si da ne na v z s za po k h ki kaj kdo biti ta to sem svoj ga jo mu ji te me ti mi'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
E2=collections.defaultdict(set)
for a_,b_ in sqlite3.connect('/tmp/sltulk/tulkojumi.sqlite').execute('select en,es from no_en'):E2[a_.lower()].add(b_.lower())
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\(.*?\)|^(to|a|an|the) ','',e.lower())).strip()
def hit(en,m):
    e=norm(en);m2=re.sub(r'\([^)]*\)','',m).strip(' .!?').lower()
    c=list(dict.fromkeys([m2,m2.replace(' se','').replace(' si','')]+[l.lower() for w in cw(m2) for l in lem(w)[:2]]))
    if {q for q in c}&E2.get(e,set()):return 'Viki'
    ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
    for q in c:
        g=' '.join(x[1].lower() for x in KG.get(q,[]))
        if g and all(re.search(r'\b'+re.escape(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in ks):return 'Viki'
    return ''
