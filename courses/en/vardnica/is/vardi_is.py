"""Biblioteka/IS/vardi.tsv: visi kursa vārdi ar godīgu statusu (biblioteka-plans.md, 3. punkts). Pirms tam: istok.py, lem_is.py."""
from isan import *
from islenska import Bin
B=Bin();DAT='2026-12-25';OUT='/home/claude/w/bib/IS/vardi.tsv';K='/home/claude/w/kt/is/'
W=json.load(open(D+'W.json'))
LVD=collections.defaultdict(str)
for r in json.load(open('/home/claude/w/dati-vardnicas/de-lv.json'))['RAW']:LVD[r[1].replace('|','').lower()]+=' '+r[3].lower()
def hit_lv(lv,m):
    """IS -> DE (lietotāja IS–DE) -> LV (DE–LV) dod to pašu latviešu nozīmi"""
    z=[x for x in re.findall(r'\w+',re.sub(r'\([^)]*\)','',lv.lower())) if len(x)>3]
    if not z:return False
    for c in {re.sub(r'\([^)]*\)','',m).lower().strip(' .!?')}|{l.lower() for w in cw(m) for l in lem(w)}:
        for g in deis(c):
            t=LVD.get(re.sub(r'^(sich|etw|ein|eine) ','',g).lower(),'')
            if t and all(re.search(r'(?<!\w)'+re.escape(x)+r'(?!\w)',t) for x in z):return True
    return False
# neviennozīmīgām formām: vispirms pamatforma, kas ir IS–DE vārdnīcā un nav vietvārds vai no darbības vārda atvasināts īpašības vārds
import isan
POS={}
for w,r in L.items():
    for a in r:POS.setdefault(a[0],set()).add(a[1])
_c={}
def lem(w):
    if w not in _c:
        r=isan.lem(w);so={a[0] for a in L.get(w,[]) if a[1]=='so'}
        _c[w]=sorted(r,key=lambda l:(l.lower()!=l and w[:1].islower() or l.lower()!=l and any(x==x.lower() for x in r),not inds(l.lower()),bool(so) and POS.get(l)=={'lo'},l.lower()!=w.lower()))
    return _c[w]
WANT=[None]
EXTRA={'rakfroðu':'rakfroða','temsár':'Temsá','þeytiundinn':'þeytiundinn','istanbúl':'Istanbúl','brussel':'Brussel','riflað':'riflaður','neitaða':'neitaður','kóla':'kóla','fiskibaka':'fiskibaka','rúgbíi':'rúgbí','jördum':'jardi','eðlisfræðitíma':'eðlisfræðitími','orðapar':'orðapar','orðapör':'orðapar','ávaxtapör':'ávaxtapar','söguáfanga':'söguáfangi','litarheitið':'litarheiti','lyfjaumbúðum':'lyfjaumbúðir','tilraunaflaska':'tilraunaflaska','deigloki':'deiglok','borgarheiti':'borgarheiti','bna':'BNA','esb':'ESB','ehf':'ehf.','cesis':'Cesis','tikk-takk':'tikk-takk'}
for w in list(W):
    if w.lower() in EXTRA:_c[w]=[EXTRA[w.lower()]]
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2 and x[2].strip()!='īpašvārds':AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
VS={'kk':('lietvārds','kk (vīr.)'),'kvk':('lietvārds','kvk (siev.)'),'hk':('lietvārds','hk (nekatr.)'),'lo':('īpašības vārds',''),'so':('darbības vārds',''),'ao':('apstākļa vārds',''),'fs':('prievārds',''),'st':('saiklis',''),'to':('skaitļa vārds',''),'fn':('vietniekvārds',''),'pfn':('vietniekvārds',''),'gr':('artikuls',''),'uh':('izsauksmes vārds',''),'rt':('skaitļa vārds',''),'nhm':('partikula',''),'afn':('vietniekvārds','')}
IZL={'tegeða','tegeðer','tegeð','transport','stout','rendera','ópenn'}
SEL={'kk':['NFET','EFET','NFFT','NFETgr'],'lo':['FSB-KK-NFET','FSB-KVK-NFET','FSB-HK-NFET','MST-KK-NFET'],'so':['GM-FH-NT-1P-ET','GM-FH-ÞT-3P-ET','GM-FH-ÞT-3P-FT','GM-SAGNB','MM-FH-NT-3P-ET','MM-SAGNB']}
SEL['kvk']=SEL['hk']=SEL['kk']
_f={}
def info(l,want=None):
    """(vārdšķira, dzimte, formas, atrasts, minējums)"""
    k=(l,want)
    if k in _f:return _f[k]
    r=[]
    for c in dict.fromkeys([l,l.lower(),l[:1].upper()+l[1:]]):
        r=[m for m in B.lookup_ksnid(c)[1] if m.ord.replace('-','').lower()==l.replace('-','').lower()]
        if r:break
    if not r:_f[k]=('','','',False,'');return _f[k]
    r.sort(key=lambda m:(m.ofl!=want if want else 0,m.einkunn not in(0,1)))
    real=[m for m in r if '-' not in m.ord or '-' in l]
    if len({m.bin_id for m in real})>1:
        U=UZ.get(real[0].ord,set())|UZ.get(l,set());real.sort(key=lambda m:(m.ofl!=want if want else 0,m.einkunn not in(0,1),-len(U&{x.bmynd.lower() for x in B.lookup_id(m.bin_id)})))
    m=(real or r)[0];v,d=VS.get(m.ofl,('',''));fo=[]
    if m.bin_id and real:
        P=collections.defaultdict(list)
        for x in B.lookup_id(m.bin_id):P[x.mark].append(x.bmynd)
        for s in SEL.get(m.ofl,[]):fo+=P.get(s,[])[:1]
    _f[k]=(v,d,', '.join(dict.fromkeys(fo)),bool(real),m.ord if not real else '');return _f[k]
UZ=collections.defaultdict(set);LOW=collections.Counter();BV=set()
for w in W:
    for l in lem(w)[:1]:UZ[l].add(w.lower())
    if w[:1].islower():LOW[w.lower()]+=1
cln=lambda s:re.sub(r'[_*]','',s)
ALL=list(istok.cards())+list(istok.lessons());SENT={}
for x in ALL:
    if x[2]=='@':continue
    s=cln(x[4]);s=s.split(' = ',1)[-1] if x[2]=='C' else s
    if 3<=len(s.split())<=14 and x[2] in 'ECL' and re.search(r'[.?!]$',s) and '{' not in s and '*' not in x[4]:
        for w in WR.findall(s):
            for l in lem(w)[:1]:SENT.setdefault(l,s)
rows=[]
def cards(p):
    o=[]
    for s in open(p):
        s=s.rstrip('\n')
        if s[:2]=='@ ':o.append([s[2:],[]])
        elif s[1:2]==' ' and s[0] in 'XECTI':o[-1][1].append(s)
    return o
ll=lambda w:{x.lower() for x in lem(w)}
def add(m,lv,en,t):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t or ''))
for p in sorted(glob.glob(istok.R+'cards/tulk/is/*.txt')):
    A_=cards(p);B_=cards(p.replace('/is/','/src/'));assert len(A_)==len(B_),p
    for (h,A),(h2,C) in zip(A_,B_):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in A if s[0]=='E']
        for i,m in enumerate(ms):
            lm={l for w in cw(m) for l in ll(w)}
            ex=next((cln(e) for e in E if any(ll(w)&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
            m=m if re.match(r'[A-ZÞÆÖ]{2}',m) else m[:1].lower()+m[1:]
            add(m,lv[i] if len(lv)==len(ms) else '',en,ex)
        for a,b in zip([s[2:] for s in A if s[0]=='C'],[s[2:] for s in C if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Z) if len(P)==len(Z) else [(x,l) for x in P]):
                add(x,y,e,ex if any(ll(w)&ll(u) for w in cw(x) for u in cw(ex)) else '')
for f,i,t,en,m,lv in istok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
PV='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={PV:2,NE:1};out={};seen=set();cnt=collections.Counter()
def want(l,en,lv):
    # vārdšķira pēc vācu tulkojuma, kas sakrīt ar angļu vai latviešu nozīmi
    e=en.lower().strip();o=[]
    for g in deis(l.lower()):
        h=re.sub(r'^(sich|etw|ein|eine) ','',g);t=LVD.get(h.lower(),'')
        if e and re.search(r'(?<!\w)'+re.escape(h)+r'(?!\w)',ED.get(e,'')) or lv and any(re.search(r'(?<!\w)'+re.escape(x.lower())+r'(?!\w)',t) for x in re.findall(r'\w{4,}',lv)):o.append(h)
    for h in o or ([] if en else deis(l.lower())[:1]):
        if h[:1].isupper():
            return next((k for k in('hk','kvk','kk') if k in POS.get(l,())),None)
        k='so' if h.endswith('n') and 'so' in POS.get(l,()) else 'lo'
        if k in POS.get(l,()):return k
    return 'so' if 'so' in POS.get(l,()) and l.endswith('a') else None
def put(v,lv,en,ex,ws):
    ls=[]
    for w in ws:
        c=lem(w);z=[x for x in c if x.lower()==w.lower()];ls.append((z or c)[0])
    one=len(ls)==1;I=[info(l,want(l,en,lv) if one else None) for l in ls]
    vs,dz,fo=(I[0][:3] if one else ('izteiciens','',''))
    src=[];nav=[];ap=[]
    for l,i in zip(ls,I):
        k=l.lower()
        if i[3]:src.append('BÍN')
        elif inds(k):src.append('IS–DE vārdnīca')
        elif k in AP and AP[k][0].startswith('apstipr'):src.append(AP[k][1]);ap.append(l)
        else:nav.append((l,i[4]))
    src='; '.join(dict.fromkeys(src));mean=''
    if en or lv:
        z=hit(en,v) if en else ''
        if z=='IS–DE' or lv and hit_lv(lv,v):mean='A'
        elif ap:mean='P'
        elif any(inds(l.lower()) for l in ls) and one:mean='D'
        elif z:mean='V'
        else:mean='0'
    if nav:
        st=NE;av=(src+'; ' if src else '')+'nav vārdnīcā: '+', '.join(l+(f' (caurskatāms saliktenis {m})' if m else '') for l,m in nav)
        n=[AP[l.lower()][1] for l,_ in nav if l.lower() in AP];av+=('; '+'; '.join(n) if n else '')
    elif mean=='A':st=PV;av=src+' (rakstība, formas); nozīme: IS–DE/DE–IS vārdnīca'
    elif mean=='P':st=PV;av=src
    elif mean=='D':st=NE;av=src+' (rakstība, formas ir apstiprinātas); vārds ir IS–DE vārdnīcā, bet tieši šo nozīmi programma tur neatrada; palīgs izlasīja, kļūdu neredzēja'
    elif mean=='V':st=NE;av=src+' (rakstība, formas ir apstiprinātas); nozīmi apstiprina tikai Vikivārdnīca (palīgs)'
    elif mean=='0':st=NE;av=src+' (rakstība, formas ir apstiprinātas); nozīmei vārdnīcas apstiprinājuma nav, to izlasīja palīgs'
    else:st=PV;av=src+' — rakstība un formas; nozīme nav salīdzināta'
    if nav and one and not en and ls[0][:1].isupper():av='īpašvārds vai saīsinājums; '+av
    g=''
    if one:
        a=deis(ls[0].lower())[:4];g=('angļu: '+en if en else '')+(('; ' if en else '')+'vācu: '+', '.join(a) if a else '')
        uf=sorted(UZ.get(ls[0],set())-{ls[0].lower()})[:12];fo=', '.join(dict.fromkeys([x for x in fo.split(', ') if x]+uf))
    elif en:g='angļu: '+en
    k=(v.lower(),lv.lower());row=[v,vs,dz,fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
    return ls
for m,lv,en,ex in rows:
    a=WR.findall(m)
    if a:
        c=a if len(a)>1 else a[:1];x=cw(m) if len(a)>1 else c
        seen|=set(put(m,lv,en,ex,x))
enw=set()
for p in glob.glob(istok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
AT=[]
for l,fs in sorted(UZ.items()):
    if l in seen or len(l)<2 or l.lower() in IZL:continue
    i=info(l)
    if not i[3] and not i[4] and l.lower() not in AP and not inds(l.lower()) and l not in EXTRA.values():AT.append(l);continue
    put(l,'','',SENT.get(l,''),[l])
H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
with open(OUT,'w') as f:
    f.write('\t'.join(H)+'\n')
    for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}))
print('avoti',collections.Counter(re.sub(r'nav vārdnīcā:.*','nav vārdnīcā',r[9])[:75] for r in out.values()).most_common(14))
print('izlaisti (angļu vārdi, izruna)',len(AT),AT[::7])
