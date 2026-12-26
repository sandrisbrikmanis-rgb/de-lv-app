"""Biblioteka/SL/vardi.tsv: visi kursa vārdi ar godīgu statusu."""
from slan import *
import saraksti_sl as Z
Z.subidx()
DAT='2026-12-26';OUT='/home/claude/w/bib/SL/vardi.tsv';K='/home/claude/w/kt/sl/'
CC=sqlite3.connect(D+'sloleks.sqlite')
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
PS={'noun':'lietvārds','verb':'darbības vārds','adjective':'īpašības vārds','adverb':'apstākļa vārds','pronoun':'vietniekvārds','numeral':'skaitļa vārds','conjunction':'saiklis','preposition':'prievārds','particle':'partikula','interjection':'izsauksmes vārds','abbreviation':'saīsinājums'}
DZ={'masculine':'vīriešu','feminine':'sieviešu','neuter':'nekatrā'}
def par(l,k):
    R=CC.execute('select forma,skira,dzimte,msd,statuss from f where lemma=? and skira=?',(l,k)).fetchall();M=collections.defaultdict(list)
    for f,_,g,m,s in R:M[m].append(f)
    g=next((DZ.get(r[2],'') for r in R if k=='noun'),'')
    if k=='noun':
        o=[f for c in ('ei','er','ed','em','eo','di','mi','mr') for m in M if m[3:5]==c and len(m)>=5 for f in M[m][:1]]
    elif k=='verb':o=[f for c in ('n','ste','spe','stm') for m in M if m[3:]==c or m[3:].startswith(c) and len(c)>1 for f in M[m][:1]]+[f for m in M if m[3:]in('d-em','d-ez') for f in M[m][:1]]
    elif k=='adjective':o=[l]+[f for m in M if m[2:3]=='n' and m[3:6] in('mei','zei','sei') for f in M[m][:1]]+[f for m in M if m[2:3]=='p' and m[3:6]=='mei' for f in M[m][:1]]
    else:o=[]
    return g,o
def info(l):
    k,f=LEM.get(l,['',{}])
    if not k:k=next((r[1] for r in A.get(l.lower(),[])),'')
    g,o=par(l,k) if k in('noun','verb','adjective') else ('',[])
    o=list(dict.fromkeys(o))+sorted((w.lower() if not l[:1].isupper() else w for w in f),key=lambda w:-len(f.get(w,[])))[:12]
    return PS.get(k,''),g,', '.join(dict.fromkeys(o))
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(sltok.cards())+list(sltok.lessons()):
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
def low(p):return p if re.match(r'[A-ZČŠŽ]{2}',p) else p[:1].lower()+p[1:]
def add(m,lv,en,t):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t or ''))
for p in sorted(glob.glob(sltok.R+'cards/tulk/sl/*.txt')):
    A_=cards(p);B_=cards(p.replace('/sl/','/src/'));assert len(A_)==len(B_),p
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
for f,i,t,en,m,lv in sltok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
OK='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={OK:2,NE:1};out={};seen=set()
def src(l):
    """avots, kas apstiprina rakstību: SSKJ², Pravopis, cita Fran vārdnīca ar statusu; '' ja nav"""
    if ent(l):return 'SSKJ² (Fran)'
    if l.lower() in Z.SUB:return f'SSKJ² (Fran, pie „{Z.SUB[l.lower()][0]}”)'
    if ent(l.lower(),'134'):return 'Slovenski pravopis (Fran)'
    a=AP.get(l.lower())
    if a and a[0].startswith('apstipr'):return a[1]
    return ''
def put(v,lv,en,ex,ws,lemma=None):
    one=len(ws)==1
    if one:
        c=[lemma] if lemma else lem(ws[0]);l=next((x for x in c if src(x)),c[0]);L=[l]
    else:L=[next((x for x in lem(w) if src(x)),lem(w)[0]) for w in ws]
    seen.update(L);vs,g,fo=info(L[0]) if one else ('izteiciens','','')
    nav=[l for l in L if not src(l)]
    S='; '.join(dict.fromkeys(src(l) for l in L if src(l)))
    if nav:
        st=NE;z=[]
        for l in nav:
            a=AP.get(l.lower());s=sorted({r[4] for f in LEM.get(l,['',{}])[1] for r in A.get(f.lower(),[]) if r[0]==l})
            z.append(l+(f' — {a[1]}' if a else ' — Sloleks 3.0 (izskatīts ieraksts)' if 'MANUAL' in s else ' — Sloleks tikai automātiski' if s else ''))
        av='nav SSKJ² un Slovenskem pravopisu: '+'; '.join(z)
    elif en:
        st=OK;z=hit(en,v)
        av=S+': rakstība'+(' un skaidrojums; angļu nozīmi apstiprina Vikivārdnīca' if z and 'SSKJ' in S else '; angļu nozīmi apstiprina Vikivārdnīca' if z else '; nozīmi salīdzināja palīgs un Claude (angļu vārds pret vārdnīcas skaidrojumu)' if 'SSKJ' in S else '; nozīmi vārdnīca neskaidro, salīdzinājis palīgs')+('' if one else '; atsevišķa šķirkļa izteicienam nav meklēts')
    else:st=OK;av=S+': rakstība; nozīme nav salīdzināta (vārds tikai teikumos)'
    sk_='angļu: '+en if en else ''
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    k=(v.lower(),lv.lower());row=[v,vs,g,fo,lv,sk_,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
enw=set()
for p in glob.glob(sltok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
if __name__=='__main__':
    for m,lv,en,ex in rows:
        a=WR.findall(m)
        if a:put(m,lv,en,ex or (SENT.get(lem(a[0])[0],'') if len(a)==1 else ''),a)
    izl=0
    REAL=set(open(D+'q4sp.txt').read().split('\n'))
    for l,(p,f) in sorted(LEM.items()):
        if l in seen or len(l)<2:continue
        if l[:1].isupper() and not (src(l) and l.lower() in REAL):izl+=1;continue
        if not src(l) and (l in enw or p in('abbreviation','residual')) and not re.search('[čšž]',l):izl+=1;continue
        put(l,'','',SENT.get(l,''),[next(iter(f))],l)
    H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
    with open(OUT,'w') as f:
        f.write('\t'.join(H)+'\n')
        for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
    C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}),'izlaisti',izl)
    print(collections.Counter(r[9][:70] for r in out.values()).most_common(14))
