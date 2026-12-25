import json,re,sys,os,collections,glob
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import sqtok,fj,sqlite3,zipfile
from sqtok import WR
D='/home/claude/w/sq/';L=json.load(open(D+'lem.json'));H=json.load(open(D+'how.json'))
from ovr import O as _O
for _k,_v in _O.items():L[_k]=_v;H[_k]=['ar roku']
def PIPE(l):
    if '|' not in l:return l
    p=l.split('|');return next((x for x in p if fj.get(x,False)),p[0])
L={k:list(dict.fromkeys(PIPE(x) for x in v)) for k,v in L.items()}
N=lambda w:w.lower().replace('’',"'")
FN="i e të së më do a u në me për nga te tek ka kam është jam si që një dhe ose s' ta t'i t'u ia ju ti unë ai ajo ne ata ato mund pa jo".split()
T='/tmp/tulk.sqlite'
if not os.path.exists(T):
    z=zipfile.ZipFile('/home/claude/w/bib/SQ/tulkojumi.zip');open(T,'wb').write(z.read('tulkojumi.sqlite'))
G=collections.defaultdict(list)
for l in open('/home/claude/w/src/kaikki.org-dictionary-Albanian.jsonl'):
    d=json.loads(l)
    for q in d['senses']:
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:G[d['word'].lower()].append((d['pos'],g,','.join(x for x in q.get('tags',[]) if x in('archaic','obsolete','dialectal','Gheg','Tosk','colloquial','vulgar','slang','rare','dated','regional','nonstandard','misspelling','derogatory'))))
EN=collections.defaultdict(set);SE=collections.defaultdict(set)
for en,noz,es,n,zi in sqlite3.connect(T).execute('select * from no_en'):
    x=es.lower();EN[en.lower()].add(x);SE[re.sub(r'^(i|e|të|së) ','',x)].add(en.lower())
def lem(w):
    l=N(w);return L.get(l,[l])
def dr(l):return fj.get(l,False)
ST='the a an to up of be out off on in someone something somebody one your for at with'.split()
def keys(en):
    e=re.sub(r'\(.*?\)','',en).lower().strip('* ');return [x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
def gl(w):
    o=''
    for l in lem(w)+[N(w)]:
        o+=' '+' '.join(g[1].lower() for g in G.get(l.lower(),[]))+' '+' '.join(SE.get(l.lower(),()))
    return o
def cw(m):return [w for w in WR.findall(re.sub(r'\([^)]*\)','',m)) if N(w) not in FN]
def hit(en,m):
    g=' '.join(gl(w) for w in cw(m));m2=re.sub(r'\([^)]*\)','',m).lower().strip()
    if m2 in EN.get(en.lower(),()):return True
    return any(re.search(r'\b'+(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in keys(en))
def df(w,n=4,c=60):
    o=[]
    for l in lem(w)[:2]:
        r=dr(l)
        if r:
            for e in r['e'][:2]:o.append(f"{r['v']} {e['h'].split(' Njëjës')[0].split(' Shumës')[0][-14:]}: "+' / '.join(re.sub(r'^\d+\. ','',m).split(':')[0][:c] for m in e['m'][:n]))
        elif r==[]:o.append(l+': NAV')
        else:o.append(l+': ?')
        if G.get(l.lower()):o.append('  Wikt: '+' / '.join(g[1][:30] for g in G[l.lower()][:3]))
    return ' ‖ '.join(o)
