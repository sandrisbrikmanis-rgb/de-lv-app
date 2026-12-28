"""Katru pārbaudāmo variantu salīdzina ar 11 Vikivārdnīcu izdevumiem, angļu izdevumu (bibliotēka) un DE–IS vārdnīcu. Tilts = mūsu pašu glosa tajā valodā tam pašam id."""
import sys; sys.path.insert(0,'/home/claude/w/net'); from lapas import *
import zipfile,sqlite3,unicodedata
MAP={'gr':['el'],'nb':['nb','no'],'nn':['nn','no'],'hr':['hr','sh'],'bs':['bs','sh','hr','sr'],'sr':['sr','sh']}
H=['de','tr','cs','el','pl','ru','it','nl','pt','es','fr']
strip=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if c not in '\u0301\u0300')
gl={}
for h in H:
    d='gr' if h=='el' else h; gl[h]={r[0]:{x for v in r[4].split(' • ') for x in forms(v)} for r in rd(E+d+'/vardi.tsv')}
IS=defaultdict(set); t=open('/mnt/user-data/uploads/X - Orbiglot/Digitalizetas vardnicas/vardnica-de-is.html',encoding='utf8').read()
import bisect
raw=[m for m in re.finditer(r'(?:const|let|var) (\w*RAW)\s*=\s*`(.*?)`',t,re.S)]
def isl():
    o=set()
    for m in raw:
        for x in m[2].split('\n'):
            p=x.lstrip('>').split('|')
            if len(p)<3: continue
            for y in re.split(r'[;,]',re.sub(r'\([^)]*\)','',p[2])): 
                a,b=p[0].strip().lower(),y.strip().lower(); o.add((a,b) if m[1]=='RAW' else (b,a))
    return o
ISP=isl(); print('DE–IS pāri',len(ISP))
langs=[l for l in 'bg bs cs da de es et fi fr gr hr hu is it lb lt mk nb nl nn pl pt ro ru sk sl sq sr sv tr uk'.split()]
P={l:[[r[0],r[3],'',r[4],r[4],r[2]] for r in rd(E+l+'/vardi.tsv')] for l in langs}
got=defaultdict(lambda:defaultdict(set))
for h in H:
    p=W+f'net/ed-{h}.json'
    if not os.path.exists(p): print('nav',h); continue
    J=json.load(open(p))
    for l in langs:
        if (h if h!='el' else 'gr')==l: continue
        TT=set(); GG=defaultdict(list)
        for c in MAP.get(l,[l]):
            for a,b in J['T'].get(c,[]): TT.add((strip(a) if h=='ru' else a,strip(b) if l in('ru','uk','bg','mk','sr') else b))
            for w,g in J['G'].get(c,[]): GG[w].append(g)
        for i,r in enumerate(P[l]):
            piv=gl[h].get(r[0],set())
            for v in r[4].split(' • '):
                for f in forms(v):
                    if any((q,f) in TT for q in piv) or any(has(g,q) for g in GG.get(f,[]) for q in piv): got[l][(i,v)].add(h)
    del J
# pašas valodas izdevums: šķirkļa tulkojumi uz angļu/vācu valodu
for l,h in [('tr','tr'),('cs','cs'),('gr','el'),('pl','pl'),('ru','ru'),('it','it'),('nl','nl'),('pt','pt'),('es','es'),('fr','fr'),('de','de')]:
    p=W+f'net/ed-{h}.json'
    if not os.path.exists(p): continue
    J=json.load(open(p)); en=defaultdict(set); de=defaultdict(set)
    for a,b in J['T'].get('en',[]): en[strip(a) if l=='ru' else a].add(re.sub(r'^to ','',b))
    for a,b in J['T'].get('de',[]): de[strip(a) if l=='ru' else a].add(b)
    for i,r in enumerate(P[l]):
        E1={re.sub(r'^(to be|be|to|an?|the) ','',bare(e).lower()) for e in r[1].split(' • ')}; D1=gl['de'].get(r[0],set())
        for v in r[4].split(' • '):
            for f in forms(v):
                if en[f]&E1 or (l!='de' and de[f]&D1): got[l][(i,v)].add('own')
tot=0
for l in langs:
    # angļu izdevums
    B='/mnt/user-data/uploads/X - Orbiglot/Biblioteka/'+l.upper(); con={}
    for n in('vardnica','tulkojumi'):
        z=f'{B}/{n}.zip'
        if os.path.exists(z):
            d=f'/home/claude/w/net/db/{l}'; os.makedirs(d,exist_ok=True); zipfile.ZipFile(z).extract(n+'.sqlite',d); con[n]=sqlite3.connect(f'{d}/{n}.sqlite')
    ne=defaultdict(set); sk=defaultdict(list)
    if 'tulkojumi' in con:
        for e,x in con['tulkojumi'].execute('select en,es from no_en'): ne[re.sub(r'^to ','',e.lower())].add(strip(re.sub(r'\([^)]*\)','',x)).strip().lower())
        for v,s in con['vardnica'].execute("select v,sk from nozimes where a='en'"): sk[strip(v).lower()].append(s.lower())
    out=[]; okn=[]
    for i,r in enumerate(P[l]):
        E1={x for e in r[1].split(' • ') for x in {re.sub(r'^(to be|be|to|an?|the) ','',bare(e).lower())}}; left=[]
        for v in r[4].split(' • '):
            F=forms(v)
            if got[l][(i,v)] or any(f in ne[e] for f in F for e in E1) or any(has(s,e) for f in F for s in sk.get(f,[]) for e in E1): continue
            if l=='is' and any((d,f) in ISP for f in F for d in gl['de'].get(r[0],set())|{r[5].lower()}): continue
            left.append(v)
        okn+=[[r[0],v] for v in r[4].split(' • ') if v not in left]; out+=[[r[0],v] for v in left]
    json.dump(okn,open(W+f'net/visi/{l}.json','w'),ensure_ascii=False); tot+=len(out); print(l,'apstiprināti',len(okn),'paliek',len(out),end='; ')
print('\nkopā paliek',tot)
