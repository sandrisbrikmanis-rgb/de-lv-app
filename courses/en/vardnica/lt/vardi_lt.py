"""Biblioteka/NN/vardi.tsv: visi kursa vārdi ar godīgu statusu. Pirms tam: lttok.py, nnf.py (labotajam saturam)."""
from ltan import *
DAT='2026-12-25';OUT='/home/claude/w/bib/LT/vardi.tsv';K='/home/claude/w/kt/lt/'
W=json.load(open(D+'W.json'))
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
VS={'NOUN':'lietvārds','VERB':'darbības vārds','ADJ':'īpašības vārds','ADV':'apstākļa vārds','PRON':'vietniekvārds','NUM':'skaitļa vārds','X':''}
VX={'prl':'prievārds','prv':'apstākļa vārds','jng':'saiklis','dll':'partikula','jst':'izsauksmes vārds','įv':'vietniekvārds','sktv':'skaitļa vārds','modal':'modālais vārds'}
import lt_ord as O
def _ed(h):return re.sub(r'[\u0300\u0301\u0303]','',unicodedata.normalize('NFD',h)).strip()
UZ=collections.defaultdict(set)
SC=collections.Counter()
for w,v in W.items():
    for l,p in look(w):SC[l]+=1
def key(w,head=False):
    """(pamatforma, vārdšķira): forma → pamatforma; None, ja nekur nav"""
    r=look(w)
    if not r:
        if w.lower() in HL:return (w.lower() if w.lower() in HS else next(x for x in (w,w.capitalize()) if x in HS or 1),'X')
        return None
    r=sorted(r,key=lambda x:(not cand(x[0]),head and x[0].lower()!=w.lower(),-SC[x[0]]))
    return r[0]
def norma(l):
    """kurš avots apstiprina rakstību"""
    if l in HS or l.lower() in HL or l.capitalize() in HS:return 'BLKŽ'+(' un DLKŽ' if l in SK_ and not SK_[l].startswith('(BLKŽ)') else '')
    c=cand(l)
    if c:return f'BLKŽ (zem „{c[0]}”)'
    if l in SK_:return 'DLKŽ'
    return ''
_i={}
def info(k):
    l,p=k
    if k in _i:return _i[k]
    fo=[];dz=''
    try:L=O.data()[1].get(l,[])
    except Exception:L=[]
    if p=='NOUN':
        for kd,g,para in L:
            if kd.startswith('lietv'):
                dz={'vyr.':'vyriškoji (vīr.)','mot.':'moteriškoji (siev.)'}.get(g,g)
                for n in('VNS','DGS'):
                    if para.get(n):fo+=[f'{x}' for x in para[n]]
                break
        if not dz:dz='moteriškoji (siev.)' if re.search('(a|ė|os|ės)$',l) else 'vyriškoji (vīr.)' if re.search('(as|ys|us|ai)$',l) else ''
    elif p=='ADJ':
        for kd,g,para in L:
            if kd.startswith('īp') and 'įv' not in g:fo+=[para['VNS'][0],para['VNS'][1]]
    vs=VS.get(p,'')
    if not vs or p=='X':
        t=_ed(SK_.get(l,''))[:60];m=re.search(r'\b(prl|prv|jng|dll|jst|įv|sktv|modal)\.',t);vs=VX[m[1]] if m else vs
    _i[k]=(vs,dz,', '.join(dict.fromkeys(fo)));return _i[k]
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(lttok.cards())+list(lttok.lessons()):
    if x[2]=='@':continue
    s=cln(x[4]);s=s.split(' = ',1)[-1] if x[2]=='C' else s
    ok=3<=len(s.split())<=14 and x[2] in 'ECL' and re.search(r'[.?!]$',s) and '{' not in s and '*' not in x[4]
    if ok:
        for w in WR.findall(s):SENT.setdefault(w.lower(),s)
for w in W:
    k=key(w)
    if k:UZ[k].add(w.lower())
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
for p in sorted(glob.glob(lttok.R+'cards/tulk/lt/*.txt')):
    A_=cards(p);B_=cards(p.replace('/lt/','/src/'));assert len(A_)==len(B_),p
    for (h,A),(h2,C) in zip(A_,B_):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in A if s[0]=='E']
        for i,m in enumerate(ms):
            for part in (re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m))):
                lm={l for w in cw(part) for l in ll(w)}
                ex=next((cln(e) for e in E if any(ll(w)&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
                part=part.strip();part=part if re.match(r'[A-ZĄČĘĖĮŠŲŪŽ]{2}',part) else part[:1].lower()+part[1:]
                add(part,lv[i] if len(lv)==len(ms) else '',en,ex)
        for a,b in zip([s[2:] for s in A if s[0]=='C'],[s[2:] for s in C if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Z) if len(P)==len(Z) else [(x,l) for x in P]):
                add(x,y,e,ex if any(ll(w)&ll(u) for w in cw(x) for u in cw(ex)) else '')
for f,i,t,en,m,lv in lttok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
PV='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={PV:2,NE:1};out={};seen=set()
CS=set(json.load(open(D+'claude-sal.json')));SCAN=True
def put(v,lv,en,ex,ws):
    ks=[(w,key(w,bool(en))) for w in ws];one=len(ks)==1
    ok=[(w,k) for w,k in ks if k and norma(k[0])];nav=[w for w,k in ks if not(k and norma(k[0]))]
    for _,k in ks:
        if k:seen.add(k)
    vs,dz,fo=('izteiciens','','')
    if one:
        k=ks[0][1];vs,dz,fo=info(k) if k else ('','','')
        if k:fo=', '.join(dict.fromkeys([x for x in fo.split(', ') if x]+sorted(UZ[k]-set(fo.split(', ')))[:12]))
    if one and re.search('(imas|ymas|imo|ymo)$',v):vs,dz='lietvārds','vyriškoji (vīr.)'
    hs=lambda w:' (Hunspell lt_LT pazīst)' if look(w) else ''
    if nav:
        a=[AP.get(w.lower()) or (AP.get(key(w)[0].lower()) if key(w) else None) for w in nav]
        if all(x and x[0].startswith('apstipr') for x in a):st=PV;av='; '.join(dict.fromkeys(x[1] for x in a))+('; pārējie vārdi BLKŽ/DLKŽ' if ok else '')
        else:
            st=NE;z=[]
            for w,x in zip(nav,a):
                q=None if w[:1].isupper() and not en else split(w);z.append(w+hs(w)+(f' — caurskatāms saliktenis vai atvasinājums {q[0]}+{q[1]}' if q else '')+(f' — {x[1]}' if x else ''))
            av='nav BLKŽ un DLKŽ: '+'; '.join(z)
            if one and nav[0][:1].isupper() and not en:av='īpašvārds vai saīsinājums; '+av
    elif en:
        z=hit(en,v);n_=norma(ks[0][1][0]) if one else ''
        skd=all(any(h in SK_ or base(h) for h in inb(w)[:3]) for w in cw(v)) if cw(v) else False
        if z:st=PV;av=(n_+' (rakstība)' if one else 'BLKŽ: visi izteiciena vārdi')+'; nozīmi apstiprina arī Vikivārdnīca'
        elif SCAN and skd:st=PV;av=(n_+' (rakstība)' if one else 'BLKŽ: visi izteiciena vārdi')+'; nozīmi salīdzināja '+('Claude' if any(h in CS for w in cw(v) for h in inb(w)[:1]) else 'palīgs')+' (angļu vārds pret DLKŽ/BLKŽ skaidrojumu)'+('' if one else '; atsevišķa šķirkļa izteicienam nav meklēts')
        else:st=NE;av=(n_+' (rakstība)' if one else 'BLKŽ: visi izteiciena vārdi')+'; nozīme nav apstiprināta (skaidrojums nav atvērts)'
    else:st=PV;av=norma(ks[0][1][0])+' — rakstība; nozīme nav salīdzināta (vārds tikai teikumos)'
    g='angļu: '+en if en else ''
    if one and ks[0][1]:
        a=[x[1][:70] for h in dict.fromkeys([ks[0][1][0].lower()]+[c.lower() for c in cand(ks[0][1][0])[:1]]) for x in KG.get(h,[])][:3]
        if a:g+=('; ' if g else '')+'Vikiv.: '+' / '.join(a)
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    k=(v.lower(),lv.lower());row=[v,vs,dz,fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
for m,lv,en,ex in rows:
    a=WR.findall(m)
    if a:put(m,lv,en,ex or (SENT.get(a[0].lower(),'') if len(a)==1 else ''),a)
enw=set()
for p in glob.glob(lttok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
for k,fs in sorted(UZ.items(),key=lambda x:x[0][0]):
    if k in seen or len(k[0])<2 or all(f in enw and not norma(k[0]) for f in fs):continue
    ex=next((SENT[f] for f in sorted(fs) if f in SENT),'');f=k[0] if key(k[0])==k else next((f for f in sorted(fs) if key(f)==k),sorted(fs)[0])
    n0=len(out);put(f,'','',ex,[f]);
    if f!=k[0] and (f.lower(),'') in out:out[(f.lower(),'')][0]=k[0]
AT=[]
low={}
for w,v in W.items():
    if not look(w):low.setdefault(w.lower(),w);low[w.lower()]=min(low[w.lower()],w,key=lambda x:x[:1].isupper())
for l,w in sorted(low.items()):
    if any(l==r[0].lower() for r in out.values()):continue
    if l in enw or len(l)<4 or not (split(l) or KG.get(l) or l in AP or w[:1].isupper() and KG.get(l)):AT.append(w);continue
    put(w,'','',SENT.get(l,''),[w])
H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
with open(OUT,'w') as f:
    f.write('\t'.join(H)+'\n')
    for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}))
print(collections.Counter(re.sub(r'nav BLKŽ un DLKŽ:.*','nav BLKŽ un DLKŽ',r[9])[:90] for r in out.values()).most_common(14))
print('izlaisti',len(AT))
