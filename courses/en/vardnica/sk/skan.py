"""Kopīgā SK bibliotēka: SNK datubāze (locījumi), MorphoDiTa, WordNet, Vikivārdnīcas (EN, CS, DE, PL, RU, FR), sinonīmi, Hunspell."""
import json,re,os,sys,sqlite3,gzip,collections,functools
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import sktok
from sktok import WR
D='/home/claude/w/sk/'
DB=sqlite3.connect(D+'md.sqlite')
@functools.lru_cache(None)
def an(w):
    """[(lemma bez *, tag, zvaigznīte)]"""
    r=set()
    for v in dict.fromkeys([w,w.lower(),w[:1].upper()+w[1:].lower()]):
        for l,t in DB.execute('select distinct lemma,tag from m where forma=?',(v,)):r.add((l.lstrip('*'),t,l.startswith('*')))
        if r:break
    return sorted(r)
def F(w,P='SAPNG'):
    """dzimte+skaitlis+locījums"""
    return {t[2:5] for l,t,z in an(w) if t[0] in P and len(t)>=5 and t[4] in '1234567'}
def meet(a,b):return {x for x in a if x in b}
KG=collections.defaultdict(list)
for s in gzip.open('/home/claude/w/dl/dictionary_Slovak.jsonl.gz','rt'):
    d_=json.loads(s)
    for q in d_.get('senses',[]):
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d_['word'].lower()].append((d_['pos'],g,','.join(t for t in q.get('tags',[]) if t in('colloquial','archaic','dated','obsolete','rare','dialectal','literary','slang','vulgar'))))
SW={}   # sk vārds -> [(izdevums, svešvārds vai skaidrojums)]
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
for s in open('/home/claude/w/dl/tr_sk.tsv'):
    e,w,p,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if e.endswith('>'):
        SW[t.lower()].append((e[:2],'= '+g[:120]))
        for q in re.split(r'[,;] ',re.sub(r'\([^)]*\)','',g))[:4]:X2S[e[:2],q.strip().lower()].add(t.lower())
    else:
        for tt in re.split(r'[,;/] ',re.sub(r'\([^)]*\)','',t)):
            tt=tt.strip().lower();SW[tt].append((e,w+(' ('+g[:50]+')' if g else '')));X2S[e,w.lower()].add(tt)
EX=collections.defaultdict(set)
for s in open('/home/claude/w/dl/en_x.tsv'):
    w,p,c,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5];EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('/home/claude/w/dl/en-de.json'))['en']:
    h=r[1].replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
WNs=collections.defaultdict(list)   # sk -> [(en,[..],gloss)]
for s in gzip.open(D+'wn.gz','rt'):
    p=s.rstrip('\n').split('\t')
    if len(p)<4:continue
    a_,_,g=p[3].partition(' | ');en=[x.replace('_',' ').lower() for x in re.findall(r' ([A-Za-z][\w.\'()-]*) [0-9a-f] ',a_)]
    for v in p[2].split(';'):WNs[v.strip().lower()].append((en,g[:130]))
TH=collections.defaultdict(set);_k=None
for s in open(D+'th_sk_SK_v2.dat',encoding='utf-8'):
    if s.startswith('-|'):
        for q in s[2:].strip().split('|'):TH[_k].add(re.sub(r' \([^)]*\)','',q).lower())
    else:_k=s.split('|')[0].lower()
FQ={}
for s in open(D+'fq.txt'):
    p=s.split()
    if len(p)==2:FQ[p[0]]=int(p[1])
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,v in LEM.items():
    for w,q in v[1].items():F2L[w.lower()][l]+=len(q)
def lem(w):
    w=w.lower()
    if w in F2L:return [l for l,_ in F2L[w].most_common()]
    return list(dict.fromkeys(l for l,t,z in an(w))) or [w]
FN=set('a aj alebo ale i na do v vo z zo s so k ku o od po pri za pre sa si niečo niekoho niekomu niekto nie je som byť ten to tá'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
def var(m):
    """meklējamās formas: pati frāze, bez sa/si, pamatformas"""
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();o=[m,re.sub(r' (sa|si)\b','',m)]
    c=cw(m)
    if len(c)==1 or len(WR.findall(re.sub(r' (sa|si)\b','',m)))==1:
        for l in lem(c[0])[:3]:
            o+= [l.lower()]+([l.lower()+' sa'] if ' sa' in m else [])+([l.lower()+' si'] if ' si' in m else [])
    return list(dict.fromkeys(o))
@functools.lru_cache(None)
def hits(en,m):
    """kuri neatkarīgie avoti apstiprina, ka m = en"""
    H=set();V=var(m);es=[norm(en)]
    es=[x for x in es if x]
    for e in es:
        X=EX.get(e,set())
        if any(('sk',v) in X for v in V):H.add('EnV')
        ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
        for v in V:
            g=' '.join(x[1].lower() for x in KG.get(v,[]))
            if g and all(re.search(r'\b'+re.escape(k),g) for k in ks):H.add('EnV')
            if any(e in E for E,_ in WNs.get(v,[])):H.add('WN')
        for c in('cs','pl','ru','fr','de'):
            B={t for cc,t in X if cc==c}|(PD.get(e,set()) if c=='de' else set())
            if any(v in X2S.get((c,b),()) for b in B for v in V):H.add(c+'V')
    return tuple(sorted(H))
def info(l,n=300):
    """īss kopsavilkums par slovāku vārdu"""
    l=l.lower();o=[]
    for q in dict.fromkeys([l,l+' sa',l+' si']):
        if KG.get(q):o.append('EN: '+'; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in KG[q][:4]))
        if WNs.get(q):o.append('WN: '+'; '.join(','.join(E[:3])+' = '+g[:60] for E,g in WNs[q][:3]))
        if SW.get(q):o.append('Wikt: '+'; '.join(f'{e} {w[:40]}' for e,w in SW[q][:6]))
    if TH.get(l):o.append('sin.: '+', '.join(sorted(TH[l])[:8]))
    return ' ¦ '.join(o)[:n]
