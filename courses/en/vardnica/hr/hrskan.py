"""Kopīgā SR bibliotēka: srLex/hrLex (locījumi, biežums), Vikivārdnīcas (EN, CS, DE, PL, RU, FR), PONS EN–DE, Hunspell hr_HR."""
import json,re,os,sys,sqlite3,gzip,collections,functools
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import hrtok
from hrtok import WR
D='/home/claude/w/hr/'
DB=sqlite3.connect(D+'lex.sqlite')
TR=dict(zip('абвгдђежзијклљмнњопрстћуфхцчџшАБВГДЂЕЖЗИЈКЛЉМНЊОПРСТЋУФХЦЧЏШ',['a','b','v','g','d','đ','e','ž','z','i','j','k','l','lj','m','n','nj','o','p','r','s','t','ć','u','f','h','c','č','dž','š','A','B','V','G','D','Đ','E','Ž','Z','I','J','K','L','Lj','M','N','Nj','O','P','R','S','T','Ć','U','F','H','C','Č','Dž','Š']))
def lat(s):
    s=''.join(TR.get(c,c) for c in s)
    import unicodedata as u
    return ''.join(c if c in 'čćžšđČĆŽŠĐ' else ''.join(q for q in u.normalize('NFD',c) if not u.combining(q)) for c in u.normalize('NFC',s))
def key(w):
    """ijekavica → ekavica (abām pusēm vienādi)"""
    w=w.lower().replace('ije','e');return re.sub(r'(?<=[bcčdfgklmnprstvzšž])je','e',w)
@functools.lru_cache(None)
def an(w):
    """[(lemma,msd,srbiežums)]"""
    return DB.execute('select distinct lemma,msd,hr from h where forma=?',(w.lower(),)).fetchall()
@functools.lru_cache(None)
def ratio(l):
    """(hrLex biežums, srLex biežums) pamatformai"""
    return (DB.execute('select sum(hr) from h where lemma=?',(l,)).fetchone()[0] or 0,DB.execute('select sum(sr) from m where lemma=?',(l,)).fetchone()[0] or 0)
def F(w,P='NAPM'):
    r=set()
    for l,t,_ in an(w):
        if t[0] not in P or t.startswith('Np') and w.islower():continue
        x=t[2:5] if t[0]=='N' else t[3:6]
        if len(x)==3 and x[2]!='v':r.add(x+(t[5:6] if t[0]=='N' else t[7:8]))
    return r
def meet(a,b):return {x for x in a for y in b if all(p==q or '-' in(p,q) for p,q in zip(x[:3],y[:3])) and not(x[3:] and y[3:] and x[3]!=y[3])}
KG=collections.defaultdict(list)
for s in gzip.open('/home/claude/w/dl/dictionary_Serbo-Croatian.jsonl.gz','rt'):
    d_=json.loads(s)
    for q in d_.get('senses',[]):
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[lat(d_['word']).lower()].append((d_['pos'],g,','.join(t for t in q.get('tags',[]) if t in('colloquial','archaic','dated','obsolete','rare','dialectal','literary','slang','vulgar','Croatia','Bosnia','Serbia','regional','Ijekavian','Ekavian'))))
for k in KG:KG[k]=list(dict.fromkeys(KG[k]))
KK=collections.defaultdict(list)
for k,v in KG.items():KK[key(k)]+=v
SW=collections.defaultdict(list);X2S=collections.defaultdict(set)
for s in open('/home/claude/w/dl/tr_hr.tsv'):
    e,w,p,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5];t=lat(t)
    if e.endswith('>'):
        SW[key(t)].append((e[:2],'= '+g[:120]))
        for q in re.split(r'[,;] ',re.sub(r'\([^)]*\)','',g))[:4]:X2S[e[:2],q.strip(' .').lower()].add(key(t))
    else:
        for tt in re.split(r'[,;/] ',re.sub(r'\([^)]*\)','',t)):
            tt=tt.strip().lower();SW[key(tt)].append((e,w+(' ('+g[:50]+')' if g else '')));X2S[e,w.lower()].add(key(tt))
EX=collections.defaultdict(set);ENS=collections.defaultdict(set)
for s in open('/home/claude/w/dl/en_x.tsv'):
    w,p,c,t,g=(s.rstrip('\n').split('\t')+['']*5)[:5]
    if c in('sr','sh','bs','hr'):
        t=lat(t);ENS[w.lower()].add((c,t.lower()))
        if c in('sr','bs'):continue
        c='hr';t=key(t)
    EX[w.lower()].add((c,t.lower()))
PD=collections.defaultdict(set);PONS=collections.defaultdict(list)
for r in json.load(open('/home/claude/w/dl/en-de.json'))['en']:
    h=re.sub('[¹²³⁴⁵⁶]','',r[1]).replace('|','').lower();PONS[h].append(r[3])
    for q in re.findall(r"[A-ZÄÖÜa-zäöüß][\wäöüß-]{2,}",re.sub(r'\([^)]*\)','',re.split(r';',r[3])[0]+' '+' '.join(re.findall(r'\d\. (?:\([^)]*\) )?([^;]{0,60})',r[3])))):PD[h].add(q.lower())
def rdfq(p):
    o={}
    for s in open(p):
        q=s.split()
        if len(q)==2:o[q[0]]=int(q[1])
    return o
FQ=rdfq(D+'fq.txt')
LEM=json.load(open(D+'LEM.json')) if os.path.exists(D+'LEM.json') else {}
F2L=collections.defaultdict(collections.Counter)
for l,v in LEM.items():
    for w,q in v[1].items():F2L[w.lower()][l]+=len(q)
def lem(w):
    w=w.lower()
    if w in F2L:return [l for l,_ in F2L[w].most_common()]
    return list(dict.fromkeys(l for l,t,z in sorted(an(w),key=lambda x:-x[2]))) or [w]
FN=set('a ali i ili na u s sa k ka o od po za pre se nešto nekoga nekome nekom neko ne je sam biti taj to ta da'.split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
def norm(e):return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)|^(to be|to|a|an|the|be) ','',e.lower())).strip(' .!?')
ST='the a an to up of be out off on in someone something somebody one your for at with sth sb'.split()
VID=json.load(open(D+'vidi.json')) if os.path.exists(D+'vidi.json') else {}
def var(m):
    m=re.sub(r'\([^)]*\)','',m).strip(' .!?…').lower();o=[m,re.sub(r' se\b','',m)]
    if len(WR.findall(re.sub(r' se\b','',m)))==1 or len(cw(m))==1:
        for l in lem(cw(m)[0])[:3]:o+=[l.lower()]+([l.lower()+' se'] if ' se' in m else [])
    o+=[y for x in list(o) for y in VID.get(x.replace(' se',''),())]
    return list(dict.fromkeys(key(x) for x in o))
@functools.lru_cache(None)
def hits(en,m):
    H=set();V=var(m);es=[x for x in [norm(en)] if x]
    for e in es:
        X=EX.get(e,set())
        if any(('hr',v) in X for v in V):H.add('EnV')
        ks=[x for x in re.findall('[a-z]+',e) if x not in ST] or [e]
        for v in V:
            g=' '.join(x[1].lower() for x in KK.get(v,[]))
            if g and all(re.search(r'\b'+re.escape(k),g) for k in ks):H.add('EnV')
        for c in('cs','pl','ru','fr','de'):
            B={t for cc,t in X if cc==c}|(PD.get(e,set()) if c=='de' else set())
            if any(v in X2S.get((c,b),()) for b in B for v in V):H.add(c+'V')
    return tuple(sorted(H))
def info(l,n=300):
    l=l.lower();o=[]
    for q in dict.fromkeys([l,l+' se']):
        k=KG.get(q) or KK.get(key(q))
        if k:o.append('EN: '+'; '.join(x[1][:70]+(f' [{x[2]}]' if x[2] else '') for x in k[:5]))
        if SW.get(key(q)):o.append('Wikt: '+'; '.join(f'{e} {w[:40]}' for e,w in SW[key(q)][:7]))
    return ' ¦ '.join(o)[:n]
import subprocess
def hunbad(ws):return set(subprocess.run(['hunspell','-d',D+'hr_HR','-l','-i','utf-8'],input='\n'.join(ws),capture_output=True,text=True).stdout.split('\n'))

import urllib.parse
@functools.lru_cache(None)
def H(l,n=300):
    """HJP kešs: None = nav meklēts, '' = NAV, citādi šķirkļi īsi"""
    fn='/home/claude/w/hjp-cache/'+urllib.parse.quote(l,safe='')+'.json'
    if not os.path.exists(fn):
        fn='/home/claude/w/hjp-cache/'+urllib.parse.quote(l.lower(),safe='')+'.json'
        if not os.path.exists(fn):return None
    o=[]
    for e in json.load(open(fn)):
        d=re.sub(r'\[[^\]]*\]','',e['d']);d=re.sub(r'\s+',' ',d).strip()
        h=re.sub('[\u2329\u27e8\u3008].*','',e['h']).split()
        h=' '.join(h[1:] if len(h)>1 and h[0]==h[1] else h)
        o.append((h+': '+d)[:n])
    return ' ## '.join(o)

def _hw(m):
    c=cw(m)
    return c[0] if len(c)==1 else None
@functools.lru_cache(None)
def hsyn(en,m):
    """HJP skaidrojumā ir īss sinonīms, kas citos avotos ir tieši šī angļu vārda tulkojums → vārds"""
    w=_hw(m)
    if not w:return ''
    for l in lem(w)[:2]:
        d=H(l,2000)
        if not d:continue
        for e in d.split(' ## '):
            e=e.split(': ',1)[-1]
            for q in re.split(r'[;,.]|\b\d+\.|\b[a-d]\. |\([^)]*\)|razg\.|pren\.|knjiš\.|knjiž\.|v\. |usp\.|opr\. .*?(?=;|$)|→',e):
                q=q.strip(' .:')
                if 0<len(q.split())<=2 and re.fullmatch(r'[^\W\d_]+( [^\W\d_]+)?',q) and q.lower()!=l.lower() and len(q)>2 and hits(en,q):return q
    return ''
def allhits(en,m):
    z=list(hits(en,m));q=hsyn(en,m)
    return tuple(z+(['HJP']+([] if z else ['pēc „'+q+'” '+'+'.join(hits(en,q))]) if q else []))
