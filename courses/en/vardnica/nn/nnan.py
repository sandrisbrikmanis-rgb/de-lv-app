"""Kopīgā NN bibliotēka: formas → Nynorskordboka šķirkļi, skaidrojumi, Vikivārdnīca (palīgs), PONS EN–DE."""
import json,re,sys,os,collections,glob,gzip,sqlite3
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import nntok
from nntok import WR
D='/home/claude/w/nn/'
def _l(p):return dict(json.loads(s) for s in open(D+p)) if os.path.exists(D+p) else {}
FO,FB=_l('form.jsonl'),_l('formbm.jsonl');_AR,_BM=_l('art.jsonl'),_l('artbm.jsonl')
def txt(e):
    """explanation content ar $ aizstāšanu"""
    c=e.get('content') or '';it=iter(e.get('items') or [])
    def f(m):
        x=next(it,{})
        if x.get('type_')=='article_ref':return '→'+(x.get('lemmas') or [{}])[0].get('lemma','')
        return x.get('text') or (txt(x) if 'content' in x else '') or x.get('id') or ''
    return re.sub(r'\$',f,c)
def defs(a,ex=True,n=0):
    o=[]
    def w(els,d):
        for e in els or []:
            t=e.get('type_')
            if t=='definition':w(e.get('elements'),d+1)
            elif t=='explanation':o.append(txt(e).strip())
            elif t=='example' and ex:o.append('«'+txt(e['quote'])+'»')
            elif t=='sub_article' or t=='compound_list':
                if t=='sub_article' and ex:
                    s=(e.get('article') or {});l=(s.get('lemmas') or [{}])[0].get('lemma') or (e.get('lemmas') or [''])[0]
                    o.append('['+str(l)+']')
    w((a.get('body') or {}).get('definitions'),0);return [x for x in o if x]
G={'Masc':'m','Fem':'f','Neuter':'n'}
AR={};
def prep(a):
    R=[]
    for L in a.get('lemmas',[]):
        for p in L.get('paradigm_info') or [{'tags':[],'inflection':[],'to':None,'from':None}]:
            t=p['tags'];g=''.join(G.get(x,'') for x in t if x in G)
            R.append((L['lemma'],t[0] if t else '',g,[(x['word_form'],x['tags']) for x in p['inflection'] if x['word_form']],p.get('to'),p.get('standardisation')))
    return R
for k,a in _AR.items():
    if a:AR[int(k)]=prep(a)
_c={}
def look(w):
    """[(lemma,pos,dz,tags,id,to)] formai w (mazie burti)"""
    w=w.lower()
    if w in _c:return _c[w]
    r=[]
    for i in FO.get(w,[]):
        for l,p,g,F,to,st in AR.get(i,[]):
            h=[t for x,t in F if x.lower()==w]
            if h:
                for t in h:r.append((l,p,g,tuple(t),i,to))
            elif l.lower()==w:r.append((l,p,g,(),i,to))
    _c[w]=r;return r
def lem(w):
    r=look(w)
    if not r:
        return [w.lower()]
    return list(dict.fromkeys(x[0] for x in sorted(r,key=lambda x:x[0].lower()!=w.lower())))
def ids(w):return list(dict.fromkeys(x[4] for x in look(w)))
FN=set("å og i på av for med til frå om at er var vere vera vert blir ikkje som eller ein ei eit den det dei eg du han ho vi de seg sin si sitt deg meg oss dykk noko nokon har ha kan så der her då".split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
KG=collections.defaultdict(list)
for l in gzip.open('/home/claude/w/src/nnk.jsonl.gz','rt'):
    d=json.loads(l)
    for q in d['senses']:
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d['word'].lower()].append((d['pos'],g,','.join(x for x in q.get('tags',[]) if x in('archaic','obsolete','colloquial','vulgar','slang','rare','dated','nonstandard','derogatory','proscribed','pre-2012','pre-1901','pre-1938'))))
E2=collections.defaultdict(set)
for en,noz,x,n,z in sqlite3.connect('/tmp/nn_tulkojumi.sqlite').execute('select * from no_en'):E2[en.lower()].add(x.lower())
E2B=collections.defaultdict(set)
ST='the a an to up of be out off on in someone something somebody one your for at with'.split()
def hit(en,m):
    e=en.lower().strip();m2=re.sub(r'\([^)]*\)','',m).lower().strip(' .!?')
    cand={m2}|{l.lower() for w in cw(m) for l in lem(w)}
    if cand&E2.get(e,set()):return 'Viki'
    ks=[x for x in re.findall('[a-z]+',re.sub(r'\(.*?\)','',e)) if x not in ST] or [e]
    for c in cand:
        g=' '.join(x[1].lower() for x in KG.get(c,[]))
        if g and all(re.search(r'\b'+re.escape(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in ks):return 'Viki'
    return ''
def sk(w,n=230):
    """īss Nynorskordboka skaidrojums šķirkļiem"""
    o=[]
    for i in ids(w)[:4]:
        a=_AR[str(i)];r=AR[i][0];g='/'.join(dict.fromkeys(x[2] for x in AR[i] if x[2]))
        o.append(f"{'/'.join(dict.fromkeys(x[0] for x in AR[i]))} {r[1].lower()} {g}: {'; '.join(defs(a,False))[:n]}")
    return ' ‖ '.join(o)
HEADS=set()
for f in('nn',):HEADS={x[1].lower().strip('-') for x in json.load(open(f'/home/claude/w/src/https___ord.uib.no_{f}_fil_article.json'))}
KNOWN={w for w,v in FO.items() if v}|{x.lower() for R in AR.values() for r in R for x,_ in r[3]}
def split(w):
    """saliktenis: (pirmā daļa, pēdējā); vispirms burtiska pirmā daļa, tad ar -s-/-e-"""
    w=w.lower()
    for mode in (0,1):
        for i in range(3,len(w)-2):
            z=w[i:]
            if not(z in KNOWN or z in HEADS):continue
            a=w[:i].rstrip('-')
            for q in ((a,) if mode==0 else (a[:-1] if a[-1:] in 'se' else '',a+'e',a+a[-1:])):
                if len(q)>2 and (q in HEADS or q in KNOWN):return (q,z)
    return None
