"""Kopīgā ET bibliotēka: forma → pamatforma (Vabamorf, teikuma kontekstā LEM.json), Sõnaveeb (sv.json), Vikivārdnīca (palīgs)."""
import json,re,sys,os,collections,glob,gzip
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import ettok,et_ord as O
from ettok import WR
D='/home/claude/w/et/';SV=json.load(open(D+'sv.json')) if os.path.exists(D+'sv.json') else {}
LEM=json.load(open(D+'LEM.json'));F2L=collections.defaultdict(collections.Counter)
for l,(p,f,r) in LEM.items():
    for w,v in f.items():F2L[w][l]+=len(v)
KG=collections.defaultdict(list)
for s in gzip.open('/home/claude/w/src/etk.jsonl.gz','rt'):
    d=json.loads(s)
    for q in d.get('senses',[]):
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d['word'].lower()].append((d['pos'],g))
E2=collections.defaultdict(set)
import sqlite3,zipfile
if not os.path.exists('/tmp/ettulk/tulkojumi.sqlite'):zipfile.ZipFile('/home/claude/w/bib/ET/tulkojumi.zip').extractall('/tmp/ettulk')
for a_,b_ in sqlite3.connect('/tmp/ettulk/tulkojumi.sqlite').execute('select en,es from no_en'):E2[a_.lower()].add(b_.lower())
def lem(w):
    """pamatformas (biežākā kontekstā pirmā)"""
    if w in F2L:r=[l for l,_ in F2L[w].most_common()]
    else:r=list(dict.fromkeys(a[0] for a in O.look(w)))
    return r or [w.lower()]
def same(q,h):return q.lower().replace(' ','')==h.lower().replace(' ','')
def ent(w):
    """Sõnaveeb šķirklis vārdam w (tikai, ja tas ir tas pats vārds) vai None"""
    for k in (w,w.lower()):
        o=SV.get(k)
        if o and o.get('ir') and same(k,o.get('vards','')):return o
    return None
def inb(w):return [l for l in ([w.lower()]+lem(w)) if ent(l)]
FN=set('ja või on ei et see mis kes kui ka oma ta ma sa me te nad selle seda olema üks mõni keegi miski midagi kellegi millegi kedagi kellele millele kellel millel kelle mille kellest millest'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def sk(w,n=230):
    """Sõnaveeb skaidrojumi īsi"""
    o=[];seen=set()
    for l in lem(w)[:3]:
        e=ent(l)
        if e and l not in seen:
            seen.add(l)
            z=[]
            for m in e['m']:
                z.append(f"{m['nr']+' ' if m['nr'] else ''}{'['+','.join(m['reg'])+'] ' if m['reg'] else ''}{' '.join(m['d'])[:110]}{' {en: '+', '.join(m['en'])+'}' if m['en'] else ''}")
            for h in e['h'][1:]:z.append(f"‖ homonīms {h[2]}: {h[3]} – {h[4][:80]}")
            if not e['m'] and e['term']:z=[f"(terminu bāze {e['term'][0][0]}) {e['term'][0][1][:120]}"]
            o.append(f"{l}: {' | '.join(z)}"[:n])
    return ' ‖‖ '.join(o)
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\(.*?\)|^(to|a|an|the) ','',e.lower())).strip()
def ens(l):
    e=ent(l);r=set()
    if e:
        for m in e['m']:r|={norm(x) for x in m['en']}
        for h in e['h']:
            r|={norm(x) for x in h[3].split(', ')}
    return r
def hit(en,m):
    e=norm(en);m2=re.sub(r'\([^)]*\)','',m).strip(' .!?');m2=m2[:1].lower()+m2[1:]
    c=list(dict.fromkeys([m2]+[l for w in cw(m2) for l in lem(w)]))
    for q in c:
        if e in ens(q):return 'SV'
    if {q.lower() for q in c}&E2.get(e,set()):return 'Viki'
    ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
    for q in c:
        g=' '.join(x[1].lower() for x in KG.get(q.lower(),[]))
        if g and all(re.search(r'\b'+re.escape(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in ks):return 'Viki'
    return ''
