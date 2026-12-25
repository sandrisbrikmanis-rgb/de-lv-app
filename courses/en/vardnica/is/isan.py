import json,re,sys,os,collections,glob
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import istok
from istok import WR
D='/home/claude/w/is/'
L,GU,NAV=json.load(open(D+'lem.json'))
def lem(w):
    """pamatformas (BÍN; salikteņa minējumam bez defises)"""
    r=L.get(w) or [[a.replace('-',''),b,0,c] for a,b,c in GU.get(w,[])]
    if not r and w not in NAV:
        from binl import look
        a,b=look(w);r=[[m.ord.replace('-',''),m.ofl,m.bin_id,m.mark] for m in a or b]
    return list(dict.fromkeys(x[0] for x in r)) or [w.lower()]
FN=set("að og í á um við með til frá af fyrir eftir úr hjá er vera ekki sem eða en ég þú hann hún það við þið þau þeir þær sig sér sín mig mér þig þér hafa geta verða e-n e-u e-ð einhver einhvern einhverjum eitthvað einhverju einn svo þá þar hér".split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
# Vikivārdnīca
KG=collections.defaultdict(list)
import gzip
for l in gzip.open('/home/claude/w/src/ic.jsonl.gz','rt'):
    d=json.loads(l)
    for q in d['senses']:
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d['word'].lower()].append((d['pos'],g,','.join(x for x in q.get('tags',[]) if x in('archaic','obsolete','colloquial','vulgar','slang','rare','dated','nonstandard','derogatory','proscribed'))))
import sqlite3,zipfile
T='/tmp/tulkis.sqlite'
if not os.path.exists(T):open(T,'wb').write(zipfile.ZipFile('/home/claude/w/bib/IS/tulkojumi.zip').read('tulkojumi.sqlite'))
E2I=collections.defaultdict(set);I2E=collections.defaultdict(set)
for en,noz,x,n,zi in sqlite3.connect(T).execute('select * from no_en'):E2I[en.lower()].add(x.lower());I2E[x.lower()].add(en.lower())
# lietotāja vārdnīcas
J=json.load(open('/home/claude/w/dati-vardnicas/de-is.json'))
ID=collections.defaultdict(list) # is -> vācu teksts
GEN={}
for l in J['ISDE_RAW'].split('\n'):
    p=l.split('|')
    if len(p)>2:
        h=p[0].lstrip('>').strip();ID[h.lower()].append(p[2])
        if p[1]:GEN[h.lower()]=p[1]
IDr=collections.defaultdict(list) # is -> vācu šķirklis (otrā virzienā)
for l in J['RAW'].split('\n'):
    p=l.split('|')
    if len(p)>2:
        for x in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',p[2])):
            x=x.strip().lower()
            if x:IDr[x].append(p[0].lstrip('>'))
ED=collections.defaultdict(str);DE=collections.defaultdict(str)
R=json.load(open('/home/claude/w/dati-vardnicas/en-de.json'))['RAW']
for k,v in R.items():
    v=json.loads(v) if isinstance(v,str) else v
    for r in v:
        h=re.sub(r'[|¹²³⁴·]','',r[1]).strip().lower()
        (ED if k=='en' else DE)[h]+=' '+r[3]
def deis(l):
    o=[]
    for x in ID.get(l,[]):o+=[y.strip() for y in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',x))]
    return list(dict.fromkeys(o+IDr.get(l,[])))
def inds(l):return l in ID or l in IDr
ST='the a an to up of be out off on in someone something somebody one your for at with'.split()
def hit(en,m):
    """'IS–DE' / 'Viki' / '' : vai vārdnīca apstiprina angļu nozīmi"""
    e=en.lower().strip();m2=re.sub(r'\([^)]*\)','',m).lower().strip(' .!?')
    cand={m2}|{l.lower() for w in cw(m) for l in lem(w)}
    edt=ED.get(e,'')
    for c in cand:
        for g in deis(c):
            g=re.sub(r'^(sich|etw|jdn|jdm|der|die|das|ein|eine) ','',g).strip(' .!?')
            if len(g)<3:continue
            if re.search(r'(?<!\w)'+re.escape(g)+r'(?!\w)',edt) or re.search(r'\b'+re.escape(e)+r'\b',DE.get(g.lower(),'')[:4000]):return 'IS–DE'
    ks=[x for x in re.findall('[a-z]+',re.sub(r'\(.*?\)','',e)) if x not in ST] or [e]
    if cand&{y for y in E2I.get(e,())}:return 'Viki'
    for c in cand:
        g=' '.join(x[1].lower() for x in KG.get(c,[]))+' '+' '.join(I2E.get(c,()))
        if all(re.search(r'\b'+re.escape(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in ks):return 'Viki'
    return ''
def df(w):
    o=[]
    for l in lem(w)[:3]:
        k=l.lower();a=deis(k)[:7];b=[g[1][:45]+('['+g[2]+']' if g[2] else '') for g in KG.get(k,[])[:4]]
        st='' if w in L else ' (BÍN nav)'
        o.append(f"{l}{st}: DE {', '.join(a) or '–'}"+(f" | Wikt {' / '.join(b)}" if b else ''))
    return ' ‖ '.join(o)
