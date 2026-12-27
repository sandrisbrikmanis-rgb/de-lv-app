"""Biblioteka/HU/vardi.tsv: visi kursa vārdi ar godīgu statusu (rakstība / nozīme atsevišķi)."""
from huskan import *
import glob
from subprocess import run
DAT='2026-12-27';OUT='/home/claude/w/bib/HU/vardi.tsv';K='/home/claude/w/kt/hu/'
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
PS={'O':'','X':'','N':'lietvārds','V':'darbības vārds','A':'īpašības vārds','R':'apstākļa vārds','P':'vietniekvārds','M':'skaitļa vārds','C':'saiklis','S':'pēcvārds','Q':'partikula','Np':'īpašvārds','I':'izsauksmes vārds'}
@functools.lru_cache(None)
def par(l,k):
    P={'N':'noun','V':'verb','A':'adj'}.get(k)
    if not P:return '',[]
    M={}
    for w,t in KA.execute("select w,t from f where l=? and p=?",(l,P)):M.setdefault(t,w)
    g=lambda *Q:[next((w for t,w in M.items() if set(t.split(','))==set(q.split(','))),None) for q in Q]
    if k=='V':
        o=[w for t,w in M.items() if t not in('fo','hw') and not w.startswith('-') and not re.search(r' or| verb|\(',w)][:12]
    else:o=[x for x in g('accusative,singular','nominative,plural','accusative,plural','inessive,singular','superessive,singular','dative,singular','instrumental,singular') if x]+([x for x in g('comparative','superlative') if x] if k=='A' else [])
    return '',o
HB={}
def hun(ws):
    ws=[w for w in ws if w not in HB]
    if ws:
        bad=hunbad(ws)
        for w in ws:HB[w]=w not in bad
U=json.load(open(D+'UNK.json'));allw=list(U)+[w.lower() for w in U]+list(LEM);hun(allw)
INDB={l for l in LEM}
VG=lambda l:l
def src(l):
    """avots, kas apstiprina RAKSTĪBU"""
    a=AP.get(l.lower());hun([l,l.lower()]);hb=HB.get(l) or HB.get(l.lower());o=[]
    if hb:o.append('Hunspell hu_HU (LibreOffice)')
    if wn(l):o.append('HuWN (ungāru WordNet)')
    if KG(l) or KG(l.lower()):o.append('angļu Vikivārdnīca')
    if not o and a and a[0].startswith('apstipr'):return re.sub('^rakstība: ','',a[1])
    return ' un '.join(o[:2])
SPR={}
for p in glob.glob('/home/claude/w/hu/lasit1/L1*.txt'):
    b=os.path.basename(p)[:-4];q=K+'vard1-spriedumi/'+b+'.txt.tsv'
    if not os.path.exists(q):print('NAV spriedumu',b);continue
    V=dict(x.rstrip('\n').split('\t')[:2] for x in open(q) if '\t' in x)
    for x in open(p):
        a=x.rstrip('\n').split('\t')
        for part in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',a[3])):SPR[norm(a[2]),part.strip(' .!?').lower()]=V.get(a[0],'')
IZL=set()
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(hutok.cards())+list(hutok.lessons()):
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
ll=lambda w:{x.lower() for x in lem(w)[:2]}
def low(p):return p if re.match(r'[A-ZÁÉÍÓÖŐÚÜŰ]{2}',p) else p[:1].lower()+p[1:]
def add(m,lv,en,t):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t or ''))
for p in sorted(glob.glob(hutok.R+'cards/tulk/hu/*.txt')):
    A_=cards(p);B_=cards(p.replace('/hu/','/src/'));assert len(A_)==len(B_),p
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
for f,i,t,en,m,lv in hutok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
OK='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={OK:2,NE:1};out={};seen=set()
VN={'EnV':'angļu','csV':'čehu','deV':'vācu','plV':'poļu','ruV':'krievu','frV':'franču'}
def avn(z):
    o=[]
    v=[VN[q] for q in z if q in VN]
    if v:o.append(' un '.join([', '.join(v[:-1]),v[-1]] if len(v)>1 else v)+' Vikivārdnīca')
    if 'HuWN' in z:o.insert(0,'HuWN')
    return ' + '.join(o)
def put(v,lv,en,ex,ws,lemma=None):
    one=len(ws)==1
    if one:
        c=[lemma] if lemma else lem(ws[0]);l=next((x for x in c if src(x)),c[0]);L=[l]
    else:L=[next((x for x in lem(w) if src(x)),lem(w)[0]) for w in ws]
    if one or not en:seen.update(L)
    vs=g=fo=''
    if one:
        k,f=(LEM.get(L[0]) or [next((x[1] for x in an(L[0])),''),{}])[:2]
        g,o=par(L[0],k) if k else ('',[])
        fo=', '.join(dict.fromkeys(o+sorted((w if L[0][:1].isupper() else w.lower() for w in f),key=lambda w:-len(f.get(w,[])))[:10]));vs=PS.get(k,'') or PS.get(next((KP.get(p,'') for p,_,_ in KG(L[0])),'') or next((SH.get(a['pos'],'') for a in O.look(L[0])),''),'')
    else:vs='izteiciens'
    nav=[l for l in L if not src(l)];S='; '.join(dict.fromkeys(src(l) for l in L if src(l)))
    if nav:
        st=NE;av='rakstība nav apstiprināta: '+'; '.join(l+(f' — {AP[l.lower()][1]}' if l.lower() in AP else ' — nav Hunspell, HuWN un Vikivārdnīcā') for l in nav)
    elif en:
        z=hits(en,v);w_=avn(z);sp=SPR.get((norm(en),v.lower()),'');hq='' if sp=='N' or 'HuWN' in z else hsyn(en,v);sp='' if 'HuWN' in z else sp
        h_='HuWN skaidrojums (izlasījis palīgs)' if sp=='H' else f'HuWN sinonīms „{hq}”' if hq else ''
        po='PONS EN–DE' if (h_ or z==('HuWN',)) and PONS.get(norm(en)) else ''
        n=len(z)+bool(h_)+bool(po)
        ap=' + '.join(x for x in (h_,w_,po) if x)
        if n>=2:st=OK;av=S+': rakstība; nozīmi apstiprina '+ap
        elif n==1:st=NE;av=S+': rakstība apstiprināta; nozīmi apstiprina tikai viens avots ('+ap+'), salīdzinājis arī palīgs'
        else:st=NE;av=S+': rakstība apstiprināta; nozīmi avoti tieši neapstiprina, salīdzinājis tikai palīgs'
        if not one and st==NE:av+=' (izteiciens)'
    else:st=OK;av=S+': rakstība; nozīme nav salīdzināta (vārds tikai teikumos)'
    sk_='angļu: '+en if en else ''
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    
    k=(v.lower(),lv.lower());row=[v,vs,g,fo,lv,sk_,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
enw=set()
for p in glob.glob(hutok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
if __name__=='__main__':
    for m,lv,en,ex in rows:
        a=WR.findall(m)
        if a:put(m,lv,en,ex or (SENT.get(lem(a[0])[0],'') if len(a)==1 else ''),a)
    izl=0
    for l,(p,f) in sorted(LEM.items()):
        if l in seen or len(l)<2:continue
        if p=='Np':izl+=1;continue
        put(VG(l) if l[:1].islower() or not any(w.islower() for w in f) else VG(l).lower(),'','',SENT.get(l,''),[next(iter(f))],l)
    for w,v in sorted(U.items()):
        if w.lower() in IZL:continue
        if w.lower() in enw or len(w)<3 or w.lower() in seen or w in seen:continue
        a=AP.get(w.lower())
        if w[0].isupper() and w.lower() not in U:continue
        if HB.get(w) or (a and a[0].startswith('apstipr')):put(w.lower() if not w[0].isupper() else w,'','',SENT.get(w.lower(),''),[w],w)
        elif a:put(w.lower(),'','',SENT.get(w.lower(),''),[w],w)
        else:izl+=1
    H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
    with open(OUT,'w') as f:
        f.write('\t'.join(H)+'\n')
        for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
    C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}),'izlaisti',izl)
    print(collections.Counter(re.sub(r'apstiprina .*','apstiprina…',r[9])[:110] for r in out.values()).most_common(16))
