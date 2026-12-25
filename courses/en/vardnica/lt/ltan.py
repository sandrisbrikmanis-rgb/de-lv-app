"""Kopīgā LT bibliotēka: forma → pamatforma (Hunspell pilna izvēršana), BLKŽ virsrakstu saraksts, BLKŽ skaidrojumi (blkz.jsonl), Vikivārdnīca (palīgs)."""
import json,re,sys,os,collections,glob,gzip,sqlite3,unicodedata
sys.path.insert(0,'/home/claude/w');sys.dont_write_bytecode=True
import lttok
from lttok import WR
D='/home/claude/w/lt/'
R_=json.load(open(D+'R.json'));INF=json.load(open(D+'inf.json'))
FX=json.load(open(D+'fix.json')) if os.path.exists(D+'fix.json') else {}   # ar roku: forma → [pamatforma, vārdšķira]
H=json.load(open(D+'blkz.json')) if os.path.exists(D+'blkz.json') else []
HS=set(H);HL={x.lower() for x in H}
SK_=dict(json.loads(s) for s in open(D+'blkz-sk.jsonl')) if os.path.exists(D+'blkz-sk.jsonl') else {}
VP='nebesi tebesi besi nesi nebe tebe te be ne'.split()
DICF={}
for l in open('/home/claude/cache/lt/lt_LT.dic').read().split('\n')[1:]:
    w,_,f=l.strip().partition('/')
    if w:DICF[w]=f
def _verb(st,a):
    i=INF.get(st,st)
    if st.endswith(('ti','tis')):i=st
    neg=''
    if a:
        for p in VP:
            if a.startswith(p) and (a!=p or True):
                r=a[len(p):]
                if r in PREF or r=='':a=r;neg=p;break
    # besi/nesi: atgriezenisks bez priedēkļa
    if neg.endswith('si') and not a:return i+'s' if i.endswith('ti') else i
    return a+i
PREF=set('ap api at ati į iš nu pa par per pra pri su už apsi atsi įsi išsi nusi pasi parsi persi prasi prisi susi užsi'.split())
RFX=re.compile('(s|si|is)$')
_c={}
def look(w):
    """[(pamatforma, vārdšķira)]"""
    w=w.lower()
    if w in _c:return _c[w]
    o=[]
    if w in FX:o=[tuple(FX[w])]
    else:
        for st,f,a,x in R_.get(w,[]):
            fl=set(DICF.get(st,''))
            verb=st in INF or st.endswith('ti') and fl&set('TRS') or st.endswith('tis') and 'R' in fl
            if verb and (f in 'EPORSTWY' or f==''):
                l=_verb(st,a)
                if f in 'RO' and f and l.endswith('ti'):l+='s'
                elif f in 'S' and f and l.endswith('ti') and re.search('s$|si$|is$',w) and False:l+='s'
                o.append((l,'VERB'))
            elif f in 'BUHQ' and f or f=='' and fl&set('BUH'):
                if f=='Q' and w.endswith('ai') and st.endswith(('as','us')):o.append((w,'ADV'))
                o.append((('ne'+st) if a.startswith('ne') else st,'ADJ'))
            elif f in 'DVMIK' and f or f=='' and fl&set('DVMI'):o.append((('ne'+st) if a.startswith('ne') else st,'NOUN'))
            else:o.append((('ne'+st) if a.startswith('ne') and not f else st,'X'))
    o=list(dict.fromkeys(o))
    if HL:o.sort(key=lambda x:(x[0].lower() not in HL,x[0]!=w))
    _c[w]=o;return o
def cand(l):
    """BLKŽ virsraksti, kas atbilst pamatformai (arī bez ne-, atgriezeniskā forma, daudzskaitlis, īpašības vārds no apstākļa vārda)"""
    k=[l]
    if l.endswith('tis'):k.append(l[:-1])
    if l.startswith('ne') and len(l)>5:k+=[l[2:]]
    if l.endswith('ai'):k+=[l[:-2]+'as',l[:-2]+'us',re.sub('žiai$','dus',l),re.sub('čiai$','tus',l),re.sub('iai$','us',l),re.sub('iai$','is',l),re.sub('čiai$','tis',l),re.sub('iai$','ys',l)]
    if l.endswith('imas') or l.endswith('ymas'):k.append(l+'is')
    if l.endswith('ės'):k+=[l[:-1],l[:-2]+'is',l[:-2]+'ys']
    if l.endswith('os'):k+=[l[:-1]]
    m=re.match('(ap|api|at|ati|į|iš|nu|pa|par|per|pra|pri|su|už)si(.{3,})$',l)
    if m and l.endswith(('ti','imas','ymas')):k+=[m[1]+m[2],{'ap':'api','at':'ati'}.get(m[1],m[1])+m[2]]
    if l.endswith('ė'):k+=[l[:-1]+x for x in('as','is','ys','us')]
    if l.endswith('ja') or l.endswith('ia'):k+=[l+'s']
    if l.endswith(('is','ys')):b=l[:-2];k+=[b+'iai',b+'ys',re.sub('t$','č',b)+'iai',re.sub('d$','dž',b)+'iai']
    if l.endswith('as'):k+=[l[:-2]+'ai',l[:-2]+'a']
    if l.endswith('a'):k+=[l[:-1]+'os']
    if l.endswith('ė'):k+=[l+'s']
    if l.endswith('ti'):k+=[l+'s']
    return [x for x in dict.fromkeys(k) if x in HS or x.lower() in HL or x.capitalize() in HS]
def lem(w):
    r=look(w);return list(dict.fromkeys(x[0] for x in r)) or [w.lower()]
def inb(w):
    """BLKŽ virsraksts formai w vai []"""
    o=[]
    for l in lem(w):o+=cand(l)
    if w in HS or w.lower() in HL:o=[w.lower() if w not in HS else w]+o
    return list(dict.fromkeys(o))
FN=set("ir ar bet į iš su ant po prie už apie nuo per be iki dėl ne nėra yra būti aš tu jis ji mes jūs jie jos kas ką ko kam kad kai kaip kur tai tas ta šis ši savo mano tavo jo jų jį ją labai kažkas kažką ko nors kuo".split())
def cw(m):
    a=WR.findall(re.sub(r'\([^)]*\)','',m));b=[w for w in a if w.lower() not in FN];return b or a
KG=collections.defaultdict(list);KF=collections.defaultdict(set)
na=lambda s:unicodedata.normalize('NFC',''.join(c for c in unicodedata.normalize('NFD',s) if c not in '\u0300\u0301\u0303'))
for l in gzip.open('/home/claude/w/src/ltk.jsonl.gz','rt'):
    d=json.loads(l)
    for f in d.get('forms',[]):
        x=na(f['form']).lower()
        if x!=d['word'].lower() and len(x)<40:KF[x].add(d['word'])
    for q in d['senses']:
        for z in q.get('form_of',[]):KF[d['word'].lower()].add(z['word'].split(' ')[0])
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:KG[d['word'].lower()].append((d['pos'],g,','.join(x for x in q.get('tags',[]) if x in('archaic','obsolete','colloquial','vulgar','slang','rare','dated','nonstandard','derogatory','proscribed','dialectal'))))
E2=collections.defaultdict(set)
if os.path.exists('/tmp/lt_tulkojumi.sqlite'):
    for en,x in sqlite3.connect('/tmp/lt_tulkojumi.sqlite').execute('select en,es from no_en'):E2[en.lower()].add(na(x).lower())
ST='the a an to up of be out off on in someone something somebody one your for at with'.split()
def hit(en,m):
    e=en.lower().strip();m2=re.sub(r'\([^)]*\)','',m).lower().strip(' .!?')
    c={m2}|{l.lower() for w in cw(m) for l in lem(w)}|{z.lower() for w in cw(m) for l in lem(w) for z in cand(l)}
    if c&E2.get(e,set()):return 'Viki'
    ks=[x for x in re.findall('[a-z]+',re.sub(r'\(.*?\)','',e)) if x not in ST] or [e]
    for q in c:
        g=' '.join(x[1].lower() for x in KG.get(q,[]))
        if g and all(re.search(r'\b'+re.escape(k[:-1] if k[-1] in 'ey' and len(k)>3 else k),g) for k in ks):return 'Viki'
    return ''
def base(k):
    """atvasinājums → pamatvārdi, zem kuriem DLKŽ to liek"""
    c=[];m=re.match('(ap|api|at|ati|į|iš|nu|pa|par|per|pra|pri|su|už)si(.{3,})$',k)
    if m:c.append(m[1]+m[2])
    if k.endswith('imas'):s=k[:-4];c+=[s+'inti',s+'ti',re.sub('ėj$','ėti',s),s+'yti',s+'ėti',re.sub('i?av$','uoti',s),re.sub('iav$','iuoti',s)]
    elif k.endswith('ymas'):c+=[k[:-4]+'yti']
    elif k.endswith('umas'):s=k[:-4];c+=[s+'as',s+'us',re.sub('i$','',s)+'us']
    elif k.endswith(('ojas','ėjas')):c+=[k[:-4]+'oti',k[:-4]+'ėti',k[:-4]+'ti',k[:-5]+'ti',k[:-4]+'yti']
    elif k.endswith('ai'):s=k[:-2];c+=[s+'as',s+'us',re.sub('i$','',s)+'us',re.sub('či$','tus',s),re.sub('i$','is',s)]
    elif re.search('(el|ėl|uk|yt|ut)(is|ė|as)$',k):s=re.sub('(el|ėl|uk|yt|ut)(is|ė|as)$','',k);c+=[s+x for x in('as','a','ė','is','ys','us','ias')]
    elif k.endswith('tis'):c.append(k[:-1])
    if k.startswith('ne'):c+=[k[2:]]
    return [x for x in c if x in SK_][:2]
def sk(w,n=230):
    """BLKŽ skaidrojums (ja atvērts), citādi Vikivārdnīca"""
    o=[]
    for h in inb(w)[:3]:
        s=SK_.get(h)
        if s:o.append(f"{h}: {s[:n]}")
        elif base(h):o.append(f"{h} ← {base(h)[0]}: {SK_[base(h)[0]][:n]}")
        else:
            g=KG.get(h.lower());o.append(f"{h}: [BLKŽ ir]"+(' Viki: '+'; '.join(x[1][:60] for x in g[:4]) if g else ''))
    return ' ‖ '.join(o)
def split(w):
    """saliktenis: (pirmā daļa, pēdējā)"""
    w=w.lower()
    if not HL:return None
    b=lem(w)[0]
    for i in range(3,len(b)-3):
        z=b[i:]
        if z not in HL:continue
        a=b[:i]
        for s in (a[:-1] if a[-1] in 'aoiuyė' else a,a):
            for e in ('as','a','ė','is','ys','us','','ti','i'):
                if len(s)>2 and s+e in HL:return (s+e,z)
    return None
