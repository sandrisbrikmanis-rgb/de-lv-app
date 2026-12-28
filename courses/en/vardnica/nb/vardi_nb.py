"""Biblioteka/DA/vardi.tsv: visi kursa vārdi ar godīgu statusu (rakstība / nozīme atsevišķi)."""
from nbsk import *
import glob
from subprocess import run
DAT='2026-12-28';OUT='/home/claude/w/bib/NB/vardi.tsv';K='/home/claude/w/kt/nb/'
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
PS={'N':'lietvārds','V':'darbības vārds','A':'īpašības vārds','R':'apstākļa vārds','P':'vietniekvārds','M':'skaitļa vārds','C':'saiklis','S':'prievārds','Np':'īpašvārds','I':'izsauksmes vārds','F':'saīsinājums'}
DZ={'m':'en (hankjønn)','f':'ei/en (hunkjønn)','n':'et (intetkjønn)','m/f':'en/ei (hankjønn el. hunkjønn)','f/m':'en/ei (hankjønn el. hunkjønn)'}
U=json.load(open(D+'UNK.json'))
FI=set(open(D+'nb-unk.txt').read().split())
def split(k):l,_,p=k.partition('|');return l,p
def cor(k):
    """COR ieraksti šai pamatformai un šķirai"""
    l,p=split(k);return [a for a in an(l) if a[0]==l and (a[1]==p or not p) and a[3] in 'NE'] or [a for a in an(l) if a[0]==l and a[1]==p]
def par(k):
    A=cor(k);l,p=split(k)
    if not A:
        z=dalas(l)
        if z:
            b=next((a for a in sorted(an(z[-1]),key=lambda a:-lem_nb.sc(z[-1],a)) if a[1]==p and a[3] in 'NKE'),None)
            if b:
                pre=l[:len(l)-len(b[0])];return [pre+f for f in par(b[0]+'|'+b[1])]
        return []
    ids=list(dict.fromkeys(a[6] for a in A))[:1] if p!='N' else list(dict.fromkeys(a[6] for a in A))[:1]
    R=KC.execute('select form,gr,norm from f where id=? order by rowid',(ids[0],)).fetchall();o=[]
    G={'N':('sg.best','pl.ubest','pl.best'),'V':('præs','præt','perf.part','imp'),'A':('n','best','kompar','superl.ubest')}.get(p,())
    for g in G:
        for f,gr,n in R:
            if gr.split('.',1)[-1]==g or (p=='N' and gr.endswith(g)):
                if f not in o and f!=l:o.append(f)
    return o[:9]
def src(k):
    """avots, kas apstiprina RAKSTĪBU"""
    l,p=split(k);A=cor(k);a=AP.get(l.lower())
    if any(x[3] in 'NK' and x[4]=='ordbank' for x in A):return 'Norsk ordbank bokmål (Språkrådet/UiB)'
    if A or bob(l):return 'Bokmålsordboka (Språkrådet/UiB)'
    if a and a[0].startswith('apstipr'):return re.sub('^rakstība: ','',a[1])
    if KG(l) or KG(l.lower()):return 'angļu Vikivārdnīca'
    return ''
def salik(k):
    l,p=split(k);z=dalas(l.lower());return z if z and len(z[-1])>1 else ()
SPR={}
for p in glob.glob('/home/claude/w/nb/lasit1/L1*.txt'):
    b=os.path.basename(p)[:-4];q=K+'vard1-spriedumi/'+b+'.txt.tsv'
    if not os.path.exists(q):print('NAV spriedumu',b);continue
    V=dict(x.rstrip('\n').split('\t')[:2] for x in open(q) if '\t' in x)
    for x in open(p):
        a=x.rstrip('\n').split('\t')
        for part in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',a[3])):SPR[norm(a[2]),part.strip(' .!?').lower()]=V.get(a[0],'')
IZL=set()
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(nbtok.cards())+list(nbtok.lessons()):
    if x[2]=='@':continue
    s=cln(x[4]);s=s.split(' = ',1)[-1] if x[2]=='C' else s
    if 3<=len(s.split())<=14 and x[2] in 'ECL' and re.search(r'[.?!]$',s) and '{' not in s and '*' not in x[4]:
        for w in WR.findall(s):
            SENT.setdefault(key(w),s)
rows=[]
def cards(p):
    o=[]
    for s in open(p):
        s=s.rstrip('\n')
        if s[:2]=='@ ':o.append([s[2:],[]])
        elif s[1:2]==' ' and s[0] in 'XECTI':o[-1][1].append(s)
    return o
ll=lambda w:{x.lower() for x in lem(w)[:3]}
def low(p):return p if re.match(r'[A-ZÆØÅ]{2}',p) else p[:1].lower()+p[1:]
def add(m,lv,en,t):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t or ''))
for p in sorted(glob.glob(nbtok.R+'cards/tulk/nb/*.txt')):
    A_=cards(p);B_=cards(p.replace('/nb/','/src/'));assert len(A_)==len(B_),p
    for (h,AA),(h2,C) in zip(A_,B_):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in AA if s[0]=='E']
        for i,m in enumerate(ms):
            for part in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m)):
                lm={l for w in cw(part) for l in ll(w)}
                ex=next((cln(e) for e in E if any(ll(w)&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
                add(low(part.strip()),lv[i] if len(lv)==len(ms) else '',en,ex)
        for a,b in zip([s[2:] for s in AA if s[0]=='C'],[s[2:] for s in C if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Q=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Q) if len(P)==len(Q) else [(x,l) for x in P]):
                add(x,y,e,ex if any(ll(w)&ll(u) for w in cw(x) for u in cw(ex)) else '')
for f,i,t,en,m,lv in nbtok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and not any(len(w)<2 for w in WR.findall(m)) and m[:1]==m[:1].lower() and '…' not in m:add(m,lv,en,'')
OK='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={OK:2,NE:1};out={};seen=set()
VN={'EnV':'angļu','csV':'čehu','deV':'vācu','plV':'poļu','ruV':'krievu','frV':'franču'}
def avn(z):
    o=[]
    v=[VN[q] for q in z if q in VN]
    if v:o.append(' un '.join([', '.join(v[:-1]),v[-1]] if len(v)>1 else v)+' Vikivārdnīca')
    if 'NoWN' in z:o.append('norvēģu WordNet')
    return ' + '.join(o)
def put(v,lv,en,ex,ws,lemma=None):
    one=len(ws)==1
    L=[lemma] if lemma else [key(w) for w in ws]
    if one and not lemma and lv:
        w0=ws[0].lower();A=[a for a in an(w0) if a[1] in 'NVARSCPMI' and a[0].lower()==w0] or an(w0);l0=re.sub(r'\([^)]*\)','',lv).split(';')[0].split(',')[0].strip().split(' ')
        vb=bool(re.search(r'(t|ties|[^aeiouāēīū]ts)$',l0[0])) or bool(re.match(r'(to|be) ',en)) or v.lower().startswith('å ')
        B=[a for a in A if a[1]=='V'] if vb else [a for a in A if a[1]!='V']
        if B and split(L[0])[1] not in {a[1] for a in B}:
            b=max(B,key=lambda a:lem_nb.sc(w0,a));L=[b[0]+'|'+b[1]]
    if one or not en:seen.update(L)
    vs=g=fo='';spl=False
    if one:
        l,k=split(L[0]);f=(LEM.get(L[0]) or ['','',{}])[2]
        if k=='N':
            G_={x[5] for x in cor(L[0]) if x[5]} or ({x[5] for x in an(dalas(l)[-1]) if x[1]=='N' and x[0]==dalas(l)[-1]} if dalas(l) else set())
            g=' / '.join(y for y in ('en/ei (hankjønn el. hunkjønn)' if {'m','f'}<=G_ else 'en (hankjønn)' if 'm' in G_ else 'ei (hunkjønn)' if 'f' in G_ else '','et (intetkjønn)' if 'n' in G_ else '') if y)
        fo=', '.join(dict.fromkeys(par(L[0])+sorted((w if l[:1].isupper() else w.lower() for w in f),key=lambda w:-len(f.get(w,[])))[:10]));vs=PS.get(k,'')
        if ' ' not in v and k in 'NVA' and v.lower()!=l.lower() and not v[:1].isupper():pass
    else:vs='izteiciens'
    nav=[k for k in L if not src(k)];S='; '.join(dict.fromkeys(src(k) for k in L if src(k)))
    sal=[k for k in nav if salik(k)];nav=[k for k in nav if k not in sal]
    if sal:S='; '.join(x for x in [S]+[f"{split(k)[0]}: saliktenis, daļas ir Norsk ordbank ({' + '.join(salik(k))}), pats vārds sarakstos nav" for k in sal] if x)
    if nav:
        st=NE;av='rakstība nav apstiprināta: '+'; '.join(split(k)[0]+(f' — {AP[split(k)[0].lower()][1]}' if split(k)[0].lower() in AP else ' — nav Norsk ordbank, Bokmålsordboka un Vikivārdnīcā') for k in nav)
    elif en:
        z=hits(en,v);w_=avn(z);sp=SPR.get((norm(en),v.lower()),'')
        h_='norvēģu vārda skaidrojums (izlasījis palīgs)' if sp=='H' else ''
        po='PONS EN–DE' if h_ and PONS.get(norm(en)) else ''
        n=len(z)+bool(h_)+bool(po);ap=' + '.join(x for x in (h_,w_,po) if x)
        if n>=2:st=OK;av=S+': rakstība; nozīmi apstiprina '+ap
        elif n==1:st=NE;av=S+': rakstība apstiprināta; nozīmi apstiprina tikai viens avots ('+ap+'), salīdzinājis arī palīgs'
        else:st=NE;av=S+': rakstība apstiprināta; nozīmi avoti tieši neapstiprina, salīdzinājis tikai palīgs'
        if not one and st==NE:av+=' (izteiciens)'
    elif sal:st=NE;av=S+'; nozīme nav salīdzināta (vārds tikai teikumos)'
    else:st=OK;av=S+': rakstība; nozīme nav salīdzināta (vārds tikai teikumos)'
    sk_='angļu: '+en if en else ''
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    k=(v.lower(),lv.lower());row=[v,vs,g,fo,lv,sk_,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
enw=set()
for p in glob.glob(nbtok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
KEEP=set('animasjon forum fond islam laser margarin moderator organist propaganda ramadan religion binding charter container crack golf hen kilogram pedal smoking volleyball idol makeup during spesialist vodka'.split())
TIPS=collections.defaultdict(set)
for x in list(nbtok.cards())+list(nbtok.lessons()):
    for w in WR.findall(nbtok.clean(x[4])):TIPS[w.lower()].add(x[2])
FQT={w for w in FQ if FQ[w]>=30 and okw(w)}
if __name__=='__main__':
    for m,lv,en,ex in rows:
        a=WR.findall(m)
        if a:put(m,lv,en,ex or (SENT.get(key(a[0]),'') if len(a)==1 else ''),a)
    izl=0;DR={'hove','frite','statemen','poMme','mir','Mir','flertalls-S','make-UP','ceSI','viole','frende'}
    for k_,(p,_g,f,_s) in sorted(LEM.items()):
        l=split(k_)[0]
        if k_ in seen or len(l)<2 or l in DR:continue
        if p=='Np' or l.lower() not in KEEP and ((l.lower() in enw and l.lower() not in FQT) or (all(w.lower() in enw and not TIPS[w.lower()]&set('EC@') for w in f) and not all(TIPS[w.lower()]=={'L'} for w in f))):izl+=1;print('izlaists',k_,list(f)[:2],file=sys.stderr);continue
        put(l,'','',SENT.get(k_,''),[next(iter(f))],k_)
    for w,v in sorted(U.items()):
        if w.lower() in FI:put(w.lower(),'','',SENT.get(key(w),''),[w],w.lower()+'|')
        else:izl+=1
    H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
    with open(OUT,'w') as f:
        f.write('\t'.join(H)+'\n')
        for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
    C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}),'izlaisti',izl)
    print(collections.Counter(re.sub(r'apstiprina .*','apstiprina…',r[9])[:110] for r in out.values()).most_common(16),file=sys.stderr)
