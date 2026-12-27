"""Kopīgā BG bibliotēka: „Речко” (formas, skaidrojumi, sinonīmi), Vikivārdnīcas (EN, CS, DE, PL, RU, FR), PONS EN–DE, Hunspell bg_BG."""
import json,re,os,sys,sqlite3,gzip,collections,functools,subprocess
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import bgtok
from bgtok import WR
D='/home/claude/w/bg/'
DB=sqlite3.connect(D+'rechko.sqlite')
TY={i:(k.split() or ['?'])[1] if len(k.split())>1 and k.split()[0][:1].isdigit() or ' ' in k and k.split()[0].isdigit() else k.split()[0] if k else '?' for i,k in DB.execute('select id,kl from t')}
for i,n,k in DB.execute('select id,name,kl from t').fetchall():
    m=re.search(r'\b(noun_male|noun_female|noun_neutral|noun_plurale-tantum|noun|adjective|adverb|verb\w*|pronominal_\w+|pronoun\w*|numeral\w*|conjunction|interjection|particle|preposition|name\w*|prefix|suffix|abbreviation|other)\b',k or '')
    TY[i]=m[1] if m else (k or '?').split('\n')[0][:20]
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'[`\[\]_]','',s or '')).strip()
unacc=lambda s:s.replace('\u0300','').replace('\u0301','')
def pos(ty):
    return 'N' if ty.startswith('noun') else 'A' if ty.startswith('adj') else 'V' if ty.startswith('verb') else 'R' if ty=='adverb' else 'P' if ty.startswith('pron') else 'M' if ty.startswith('num') else 'Np' if ty.startswith('name') else 'C' if ty.startswith('conj') else 'S' if ty.startswith('prep') else 'I' if ty.startswith('interj') else 'Q' if ty.startswith('part') else 'O'
@functools.lru_cache(None)
def an(w):
    """[(pamatforma, birka, tips, id)]"""
    w=unacc(w);r=DB.execute('select w.name,f.tag,w.type,w.id from f join w on w.id=f.base where f.form=?',(w.lower(),)).fetchall()
    for n in {w,w.lower()}:r+=[(a,'',t,i) for a,t,i in DB.execute('select name,type,id from w where name=?',(n,)).fetchall() if not any(x[3]==i for x in r)]
    r=[(a,t or '',TY.get(ty,'?'),i) for a,t,ty,i in r]
    if w[:1].islower():r=[x for x in r if x[2][:4]!='name'] or r
    return r
def GEN(ty):return {'noun_male':'m','noun_female':'f','noun_neutral':'n'}.get(ty,'')
def feats(w,P='NAPMV'):
    """{(dzimte|'', skaitlis s/p/c, artikuls ''|'d'|'dk'|'dp')}"""
    o=set()
    for l,t,ty,i in an(w):
        p=pos(ty)
        if p not in P:continue
        if p=='N':
            g=GEN(ty)
            if 'бройна' in t:o.add((g,'c',''))
            elif 'зват' in t:continue
            else:
                n='p' if 'мн.ч' in t else 's';d='dp' if 'пълен член' in t and 'непълен' not in t else 'dk' if 'непълен' in t else 'd' if 'член' in t else ''
                o.add((g,n,d))
        else:
            n='p' if 'мн.ч' in t else 's';g='m' if 'м.р' in t else 'f' if 'ж.р' in t else 'n' if 'ср.р' in t else ''
            if not g and n=='s':continue
            if 'накл' in t or 'вр.' in t:continue
            d='dp' if 'пълен член' in t and 'непълен' not in t else 'dk' if 'непълен' in t else 'd' if 'член' in t else ''
            o.add((g,n,d))
    return o
def rmean(i):return DB.execute('select meaning,syn,src from w where id=?',(i,)).fetchone()
@functools.lru_cache(None)
def H(l,n=300):
    """„Речко” skaidrojums pamatformai: None = vārda nav, '' = skaidrojuma nav"""
    R=DB.execute('select id,name,meaning,syn from w where name=?',(l,)).fetchall()
    if not R:return None
    o=[]
    for i,nm,m,s in R:
        t=strip(m);s=strip(s)
        if t:
            v=re.search(r'вж\. ?(\w+)',t)
            if v and len(t)<140:
                q=DB.execute('select meaning from w where name=? and length(meaning)>20',(v[1],)).fetchone()
                if q:t+=' → ['+v[1]+'] '+strip(q[0])
            o.append(t[:n])
        if s:o.append('sin.: '+s[:n//2])
    return ' ## '.join(o)
KG=collections.defaultdict(list)
for s in gzip.open('/home/claude/w/dl/dictionary_Bulgarian.jsonl.gz','rt'):
    d_=json.loads(s)
    for q in d_.get('senses',[]):
        if q.get('form_of') or q.get('alt_of') and False:continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[unacc(d_['word']).lower()].append((d_['pos'],g,','.join(t for t in q.get('tags',[]) if t in('colloquial','archaic','dated','obsolete','rare','dialectal','literary','slang','vulgar','regional','historical'))))
for k in KG:KG[k]=list(dict.fromkeys(KG[k]))
nz=lambda t:re.sub(r'\s+',' ',unacc(t)).strip().lower()
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
if os.path.exists('/home/claude/w/dl/tr_bg.tsv'):
  for s in open('/home/claude/w/dl/tr_bg.tsv'):
    e,w,p,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if e.endswith('>'):
        SW[nz(t)].append((e[:2],'= '+g[:120]))
        for q in re.split(r'[,;] ',re.sub(r'\([^)]*\)','',g))[:4]:X2S[e[:2],q.strip(' .').lower()].add(nz(t))
    else:
        for tt in re.split(r'[,;/] ',re.sub(r'\([^)]*\)','',t)):
            tt=nz(tt);SW[tt].append((e,w+(' ('+g[:50]+')' if g else '')));X2S[e,w.lower()].add(tt)
EX=collections.defaultdict(set);ENS=collections.defaultdict(set)
if os.path.exists('/home/claude/w/dl/en_x.tsv'):
  for s in open('/home/claude/w/dl/en_x.tsv'):
    w,p,c,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if c=='bg':t=nz(re.sub(r'\([^)]*\)','',t));ENS[w.lower()].add(t)
    EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('/home/claude/w/dl/en-de.json'))['en']:
    h=re.sub('[¹²³⁴⁵⁶]','',r[1]).replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
FQ={}
for s in open(D+'fq.txt'):
    q=s.split()
    if len(q)==2:FQ[q[0]]=int(q[1])
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,v in LEM.items():
    for w,q in v[1].items():F2L[w.lower()][l]+=len(q)
def lem(w):
    w=unacc(w).lower()
    if w in F2L:return [l for l,_ in F2L[w].most_common()]
    return list(dict.fromkeys(l for l,*_ in an(w))) or [w]
FN=set('и или на в във с със от до за по при се си да нещо някого някому някой не съм е ми ти му го я ги ни ви им ме те към'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
# veidu pāri no skaidrojumiem: „+несв. и X, +св.” / „+св. — +вж. X”
VID=collections.defaultdict(set)
for n,m in DB.execute("select name,meaning from w where meaning like '%св.%'"):
    t=strip(m)[:160]
    for x in re.findall(r'\+(?:не)?св\. и ([а-я]+)',t)+(re.findall(r'\+?вж\. ([а-я]+)',t) if len(t)<140 else []):VID[n].add(x);VID[x].add(n)
for k in list(VID):
    for x in list(VID[k]):VID[k]|={y for y in VID[x] if y!=k}
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();m=unacc(m);o=[m,re.sub(r' (се|си)\b','',m)]
    if len(WR.findall(re.sub(r' (се|си)\b','',m)))==1 or len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o+=[l.lower()]+([l.lower()+' се'] if ' се' in m else [])
    o+=[y for x in list(o) for y in VID.get(re.sub(r' (се|си)\b','',x),())]
    return list(dict.fromkeys(o))
@functools.lru_cache(None)
def hits(en,m):
    Hh=set();V=set(var(m));V|={v+' се' for v in V if ' ' not in v};es=[x for x in [norm(en)] if x]
    for e in es:
        X=EX.get(e,set())
        if V&ENS.get(e,set()):Hh.add('EnV')
        ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
        for v in V:
            g=' '.join(x[1].lower() for x in KG.get(v,[]))
            if g and all(re.search(r'\b'+re.escape(k),g) for k in ks):Hh.add('EnV')
        for c in('cs','pl','ru','fr','de'):
            B={t for cc,t in X if cc==c}|(PD.get(e,set()) if c=='de' else set())
            if any(v in X2S.get((c,b),()) for b in B for v in V):Hh.add(c+'V')
    return tuple(sorted(Hh))
def info(l,n=300):
    l=l.lower();o=[]
    for q in dict.fromkeys([l,l+' се']):
        k=KG.get(q)
        if k:o.append('EN: '+'; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in k[:5]))
        if SW.get(q):o.append('Wikt: '+'; '.join(f'{e} {w[:40]}' for e,w in SW[q][:7]))
    return ' ¦ '.join(o)[:n]
def hunbad(ws):return set(subprocess.run(['hunspell','-d',D+'bg_BG','-l','-i','utf-8'],input='\n'.join(ws),capture_output=True,text=True).stdout.split('\n'))
def _hw(m):
    c=cw(m);return c[0] if len(c)==1 else None
@functools.lru_cache(None)
def hsyn(en,m):
    """„Речко” sinonīms (vai īss skaidrojuma sinonīms), kas citos avotos ir šī angļu vārda tulkojums"""
    w=_hw(m)
    if not w:return ''
    L=lem(w)[:2];L+=[y for l in list(L) for y in VID.get(l,())][:3]
    for l in L:
        for m_,s in DB.execute('select meaning,syn from w where name=?',(l,)):
            for q in re.split(r'[;,.\n]|#\d|\([^)]*\)|\+\w+\.',strip(m_)+' ; '+(s or '').replace('\n',', ')):
                q=strip(q).strip(' .:')
                if not(0<len(q.split())<=2 and len(q)>2 and re.fullmatch(r'[А-Яа-я -]+',q)) or q.split()[0] in('и','мн','ед'):continue
                T_=[t for t in q.lower().split() if t not in('се','си')]   # paša vārda formas (кучета, брустът) NAV otrs avots
                if any(t==y.lower() or any(a[0].lower()==y.lower() for a in an(t)) for t in T_ for y in L):continue
                if hits(en,q):return q
    return ''
def allhits(en,m):
    z=list(hits(en,m));q=hsyn(en,m)
    return tuple(z+(['Речко']+([] if z else ['pēc „'+q+'” '+'+'.join(hits(en,q))]) if q else []))
