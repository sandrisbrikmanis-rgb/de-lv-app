"""Biblioteka/NN/vardi.tsv: visi kursa vārdi ar godīgu statusu. Pirms tam: nntok.py, nnf.py (labotajam saturam)."""
from nnan import *
DAT='2026-12-25';OUT='/home/claude/w/bib/NN/vardi.tsv';K='/home/claude/w/kt/nn/'
W=json.load(open(D+'W.json'))
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
VS={'NOUN':'lietvārds','VERB':'darbības vārds','ADJ':'īpašības vārds','ADV':'apstākļa vārds','ADP':'prievārds','PRON':'vietniekvārds','DET':'noteicējvārds','CCONJ':'saiklis','SCONJ':'saiklis','INTJ':'izsauksmes vārds','NUM':'skaitļa vārds','ABBR':'saīsinājums','PROPN':'īpašvārds','INFM':'partikula','SUBJ':'saiklis'}
DZ={'m':'hankjønn (vīr.)','f':'hokjønn (siev.)','n':'inkjekjønn (nekatr.)'}
SEL={'NOUN':[('Sing','Ind'),('Sing','Def'),('Plur','Ind'),('Plur','Def')],'VERB':[('Inf',),('Pres',),('Past',),('<PerfPart>',),('Imp',)],'ADJ':[('Pos','Masc/Fem','Ind','Sing'),('Pos','Neuter','Ind','Sing'),('Pos','Plur'),('Cmp',),('Sup','Ind')]}
UZ=collections.defaultdict(set)
SC=collections.Counter()
for w,v in W.items():
    for i,l in {(x[4],x[0]) for x in look(w)}:SC[i,l]+=1
def key(w,head=False):
    """(id, lemma, pos) — šķirklis, ko lietot formai w; None, ja nav. Virsrakstam vispirms tas pats vārds, teikumā šķirklis ar visvairāk kursa formām"""
    r=look(w)
    if not r:return None
    r=sorted(r,key=lambda x:(head and x[0].lower()!=w.lower(),-SC[x[4],x[0]],x[0].lower()!=w.lower(),x[1]=='PROPN'))
    return (r[0][4],r[0][0],r[0][1])
_i={}
def info(k,want=None):
    """vārdšķira, dzimte, formas"""
    i,l,p=k;P=[x for x in AR[i] if x[0]==l and x[1]==p] or AR[i];x=P[0]
    g=[];fo=[]
    for y in P:
        for c in y[2]:
            if DZ[c] not in g:g.append(DZ[c])
        for s in SEL.get(p,[]):
            h=[f for f,t in y[3] if tuple(t)==s]
            fo+=h[:2 if s==('Inf',) else 1]
    return VS.get(p,p.lower()),', '.join(g),', '.join(dict.fromkeys(fo))
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(nntok.cards())+list(nntok.lessons()):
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
for p in sorted(glob.glob(nntok.R+'cards/tulk/nn/*.txt')):
    A_=cards(p);B_=cards(p.replace('/nn/','/src/'));assert len(A_)==len(B_),p
    for (h,A),(h2,C) in zip(A_,B_):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in A if s[0]=='E']
        for i,m in enumerate(ms):
            for part in (re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m))):
                lm={l for w in cw(part) for l in ll(w)}
                ex=next((cln(e) for e in E if any(ll(w)&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
                part=part.strip();part=part if re.match(r'[A-ZÆØÅ]{2}',part) else part[:1].lower()+part[1:]
                add(part,lv[i] if len(lv)==len(ms) else '',en,ex)
        for a,b in zip([s[2:] for s in A if s[0]=='C'],[s[2:] for s in C if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Z) if len(P)==len(Z) else [(x,l) for x in P]):
                add(x,y,e,ex if any(ll(w)&ll(u) for w in cw(x) for u in cw(ex)) else '')
for f,i,t,en,m,lv in nntok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
PV='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={PV:2,NE:1};out={};seen=set()
SCAN=os.path.exists(K+'izlasits.txt')   # 1. palīgs apliecina, ka izlasīja visus sarakstus ar skaidrojumiem
def put(v,lv,en,ex,ws):
    ks=[(w,key(w,bool(en))) for w in ws];one=len(ks)==1
    nav=[w for w,k in ks if not k];nn=[w for w,k in ks if k]
    for _,k in ks:
        if k:seen.add(k)
    vs,dz,fo=('izteiciens','','')
    if one:
        vs,dz,fo=info(ks[0][1]) if ks[0][1] else ('','','')
        if ks[0][1]:fo=', '.join(dict.fromkeys([x for x in fo.split(', ') if x]+sorted(UZ[ks[0][1]]-set(fo.split(', ')))[:10]))
    if nav:
        a=[AP.get(w.lower()) for w in nav]
        if all(x and x[0].startswith('apstipr') for x in a):st=PV;av='; '.join(dict.fromkeys(x[1] for x in a))+('; pārējie vārdi Nynorskordboka' if nn else '')
        else:
            st=NE;z=[]
            for w,x in zip(nav,a):
                s=None if w[:1].isupper() and not en else split(w);z.append(w+(f' (caurskatāms saliktenis {s[0]}+{s[1]}, abas daļas ir vārdnīcā)' if s else '')+(f' — {x[1]}' if x else ''))
            av='nav Nynorskordboka: '+'; '.join(z)
            if one and nav[0][:1].isupper() and not en:av='īpašvārds vai saīsinājums; '+av
    elif en:
        z=hit(en,v);st=PV
        if z:av='Nynorskordboka (rakstība, dzimte, formas); nozīmi apstiprina arī Vikivārdnīca'
        elif SCAN and one:av='Nynorskordboka (rakstība, dzimte, formas); nozīmi salīdzināja palīgs (angļu vārds pret vārdnīcas skaidrojuma sākumu)'
        elif one:st=NE;av='Nynorskordboka (rakstība, dzimte, formas); nozīme nav salīdzināta'
        else:av='Nynorskordboka: visi izteiciena vārdi; izteicienu kopā izlasīja palīgs, atsevišķa šķirkļa nav meklēts'
    else:st=PV;av='Nynorskordboka — rakstība un formas; nozīme nav salīdzināta (vārds tikai teikumos)'
    g='angļu: '+en if en else ''
    if one and ks[0][1]:
        a=[x[1][:70] for x in KG.get(ks[0][1][1].lower(),[]) if not x[1].startswith(('alternative','e-inf'))][:3]
        if a:g+=('; ' if g else '')+'Vikiv.: '+' / '.join(a)
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    k=(v.lower(),lv.lower());row=[v,vs,dz,fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
for m,lv,en,ex in rows:
    a=WR.findall(m)
    if a:put(m,lv,en,ex or (SENT.get(a[0].lower(),'') if len(a)==1 else ''),a)
enw=set()
for p in glob.glob(nntok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
for k,fs in sorted(UZ.items(),key=lambda x:x[0][1]):
    if k in seen or len(k[1])<2 and k[1] not in 'åi':continue
    ex=next((SENT[f] for f in sorted(fs) if f in SENT),'');put(k[1],'','',ex,[k[1]] if key(k[1])==k else [next((f for f in sorted(fs) if key(f)==k),sorted(fs)[0])])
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
print(collections.Counter(re.sub(r'nav Nynorskordboka:.*','nav Nynorskordboka',r[9])[:90] for r in out.values()).most_common(14))
print('izlaisti',len(AT),AT)
