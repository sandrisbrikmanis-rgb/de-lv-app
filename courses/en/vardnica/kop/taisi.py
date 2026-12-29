"""python3 kop/taisi.py <l>: <l>/k.sqlite — f(forma,pamatforma), d(vārds,avots,šķira,dzimte,skaidrojums,atzīmes), e(angļu,vārds,avots), q(biežums), r(rakstības avoti), web(normas vārdnīca; pilda kop/net.py)"""
import sys;from pamats import *
l=sys.argv[1];V=Val(l);K=V.K;low=V.low
for t in 'fdeqr':K.execute(f'drop table if exists {t}')
K.executescript('create table f(f text,l text);create table d(w text,src text,pos text,dz text,g text,t text);create table e(en text,t text,src text);create table q(w text primary key,n int);create table r(w text primary key,r text);create table if not exists web(w text primary key,ok int,t text);')
F=sqlite3.connect(f'lib/{l}/formas.sqlite')
K.executemany('insert into f values(?,?)',((low(a),low(b)) for a,b in F.execute('select f,lemmas.l from formas join lemmas on lemmas.id=formas.l') if len(a)>1 or a.isalpha()))
N=sqlite3.connect(f'lib/{l}/vardnica.sqlite')
own=ED.get(l);PS={}
def D():
    if own:
        for s in open(f'dl/def_{l}.{own}.tsv'):
            x=s.rstrip('\n').split('\t')
            if len(x)>4 and x[3]:yield low(x[0]),VAL[l]+' Vikiv.',x[1],x[2],x[3],x[4]
    for v,a,p,dz,sk,z in N.execute('select v,a,pos,dz,sk,zimes from nozimes'):
        if a=='en':yield low(v),'angļu Vikiv.',p,dz or '',sk,z or ''
K.executemany('insert into d values(?,?,?,?,?,?)',D())
# angļu → l
EN=set()
for x in list(cards(l)):EN.add(norm(x[3]))
for f in glob.glob(R+'cards/tulk/src/*.txt'):
    for s in open(f):
        if s[:2]=='C ':EN.add(norm(s[2:].split(' = ')[0]))
        if s[:2]=='@ ':EN.add(norm(s[2:].split(' | ')[0]))
for x in lessons(l):
    if x[3] and len(x[3].split())<6:EN.add(norm(x[3]))
E=set()
def add(en,t,src):
    en=norm(en)
    if en in EN:
        for p in re.split(r'[;,/]| – ',re.sub(r'\([^)]*\)','',t)):
            k=V.key(p)
            if k and len(k)<60:E.add((en,k,src))
for en,t in sqlite3.connect(f'lib/{l}/tulkojumi.sqlite').execute('select en,es from no_en'):add(en,t,'angļu Vikiv.')
for w,sk in N.execute("select v,sk from nozimes where a='en'"):
    for p in re.split(r'[;,]',re.sub(r'\([^)]*\)','',sk)):
        if norm(p) in EN:add(p,w,'angļu Vikiv.')
if own:
    for s in open(f'dl/eng.{own}.tsv'):
        x=s.rstrip('\n').split('\t')
        if len(x)>2 and norm(x[0]) in EN:
            for p in re.split(r'[;,.:]',re.sub(r'\([^)]*\)','',x[2])):
                if len(p.split())<=4:add(x[0],p,VAL[l]+' Vikiv.')
    p=f'dl/uzen.{own}.tsv'
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:add(x[2],x[0],VAL[l]+' Vikiv.')
for c,ed in ED.items():
    if c==l:continue
    P=f'dl/tr_{l}.{ed}.tsv'
    if not os.path.exists(P):continue
    B=collections.defaultdict(set);VX=lambda t:lower(re.sub(r'\([^)]*\)','',t),c).strip()
    for en,t in sqlite3.connect(f'lib/{c}/tulkojumi.sqlite').execute('select en,es from no_en'):
        if norm(en) in EN:
            t=VX(t);t=re.sub(r"^(der|die|das|el|la|le|il|lo|o|a|l'|het|de|ο|η|το) ",'',t);B[t].add(norm(en))
    for s in open(f'dl/eng.{ed}.tsv'):
        x=s.rstrip('\n').split('\t')
        if len(x)>2 and norm(x[0]) in EN:
            for p in re.split(r'[;,.:]',re.sub(r'\([^)]*\)','',x[2])):
                p=re.sub(r"^(der|die|das|el|la|le|il|lo|o|a|l'|het|de|ο|η|το|ein|eine|un|une) ",'',VX(p))
                if p and len(p.split())<=3:B[p].add(norm(x[0]))
    for s in open(P):
        x=s.rstrip('\n').split('\t')
        if len(x)>2:
            for en in B.get(VX(x[0]),()):add(en,x[2],VAL[c]+' Vikiv.')
# WordNet (OMW)
wn=dict(sv='swe',gr='ell',ro='ron',nl='nld',pl='pol',it='ita',pt='por',fr='fra',es='spa').get(l)
if wn:
    import zipfile;Z=zipfile.ZipFile('dl/wordnet.zip');S=collections.defaultdict(set)
    for f,p in(('noun','n'),('verb','v'),('adj','a'),('adv','r')):
        for s in Z.read(f'wordnet/data.{f}').decode('utf8','replace').split('\n'):
            m=re.match(r'(\d{8}) \d\d (\w) ([0-9a-f]{2}) (.*) \| (.*)',s)
            if m:
                q=m[4].split(' ');S[m[1]+'-'+p]|={norm(re.sub(r'\(.*','',y).replace('_',' ')) for y in q[:2*int(m[3],16):2]}
    for s in open(f'dl/wn-data-{wn}.tab'):
        x=s.rstrip('\n').split('\t')
        if len(x)>2 and x[1].endswith('lemma'):
            for en in S.get(x[0].replace('-s','-a'),()):add(en,x[2].replace('_',' '),'WordNet')
# lietotāja vārdnīcas: PONS EN–DE → <l>–DE
en_de=collections.defaultdict(set);tag=lambda x:re.sub(r'<[^>]*>','',x)
def dewords(t):return {w.lower() for w in re.findall(r'[A-Za-zÄÖÜäöüß]{3,}',t)}
PO=collections.defaultdict(list)
for r in json.load(open('vd/en-RAW-en.json')):
    e=norm(tag(str(r[0])));PO[e].append(' | '.join(tag(str(y)) for y in r))
if l=='de':
    for e,v in PO.items():
        if e in EN:
            for x in v:
                for w in re.findall(r'[A-Za-zÄÖÜäöüß]{3,}',x):E.add((e,low(w),'PONS EN–DE'))
elif os.path.exists(f'vd/{l}-RAW-{l}.json'):
    LD=collections.defaultdict(set)
    for r in json.load(open(f'vd/{l}-RAW-{l}.json')):
        k=V.key(re.split(r'[,(<\[]',tag(str(r[0])).replace('|','').replace('·',''))[0]);LD[k]|=dewords(' '.join(tag(str(y)) for y in r[1:]))
    DE=collections.defaultdict(set);stop=set('der die das den dem des ein eine einen und oder von mit auf für sich etw jdn jdm haben sein machen nicht zum zur bei aus man fam fig inf ugs adj adv subst sie ist'.split())
    for e in EN:
        g=set().union(*[dewords(x) for x in PO.get(e,[])[:4]]) if e in PO else set()
        en_de[e]=g-stop
    rev=collections.defaultdict(set)
    for k,g in LD.items():
        for w in g-stop:rev[w].add(k)
    for e,g in en_de.items():
        c=collections.Counter(k for w in g for k in rev.get(w,()) if len(rev[w])<60)
        for k in c:E.add((e,k,'PONS EN–DE un lietotāja '+VAL[l]+'–vācu vārdnīca'))
K.execute('drop table if exists pons');K.execute('create table pons(en text,x text)');K.executemany('insert into pons values(?,?)',((e,x[:900]) for e,v in PO.items() if e in EN for x in v))
K.executemany('insert into e values(?,?,?)',E)
# biežums
Q={}
for s in open(f'fq/{l}.txt'):
    a,_,b=s.rstrip().rpartition(' ')
    if a and b.isdigit() and int(b)>1:a=low(a);Q[a]=Q.get(a,0)+int(b)
K.executemany('insert into q values(?,?)',Q.items())
for t,c in(('f','f'),('f','l'),('d','w'),('e','en'),('pons','en')):K.execute(f'create index if not exists i{t}{c} on {t}({c})')
K.commit()
# rakstība
WS=collections.defaultdict(list)
for x in list(cards(l))+list(lessons(l)):
    for w in V.toks(x[4]):WS[w].append(f'{x[0]}:{x[1]}')
json.dump(WS,open(V.D+'W.json','w'),ensure_ascii=False)
al=sorted({y for w in WS for y in(w,low(w),w.rstrip(AP),*w.split('-'))}|{x for w in WS for x in V.lem(w)})
H='/home/claude/cache/'+l+'/'+HUN[l];good=set()
for d in [H]+(['/home/claude/cache/es/es_MX'] if l=='es' else []):
    var=lambda w:{w,w.capitalize()} if l!='tr' else {w,w.replace('i','İ',1).capitalize() if w[:1]=='i' else w.capitalize()}
    q=sorted({y for w in al for y in var(w)});p=subprocess.run(['hunspell','-i','utf-8','-l','-d',d],input='\n'.join('^'+w for w in q),capture_output=True,text=True);bad=set(p.stdout.split('\n'));good|={w for w in al if any(y not in bad for y in var(w))}
FS={a for a in(low(w) for w in al) if K.execute('select 1 from f where f=? limit 1',(a,)).fetchone()}
DS={a for a in(low(w) for w in al) if K.execute('select 1 from d where w=? limit 1',(a,)).fetchone()}
X=None
if l in('ru','uk'):
    import pymorphy3;m=pymorphy3.MorphAnalyzer(lang=l);X=lambda w:m.word_is_known(w)
elif l=='pl':
    import morfeusz2;m=morfeusz2.Morfeusz();X=lambda w:any(i[2][2]!='ign' for i in m.analyse(w)) and len({(i[0],i[1]) for i in m.analyse(w)})==1
RR={}
for w in al:
    a=low(w);z=(('H' if w in good or a in good else '')+('F' if a in FS else '')+('V' if a in DS else '')+('M' if X and X(a) else '')+('b' if Q.get(a,0)>=20 else ''))
    if len(z)>=len(RR.get(a,'')):RR[a]=z
K.executemany('insert into r values(?,?)',RR.items());K.commit()
print(l,'formas',len(WS),'mazie',len({low(w) for w in WS}),'EN',len(EN),'e',len(E),'bez rakstības',sum(1 for w in {low(w) for w in WS} if not set(RR.get(w,''))&set('HFVM')))
