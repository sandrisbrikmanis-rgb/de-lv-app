"""MK/vardi.tsv: visi kursa vārdi ar godīgu statusu (biblioteka-plans.md, 3. punkts)"""
import sys,datetime;sys.path.insert(0,'/home/claude/w/mk');from an import *;from viltus import derigs;from baze import baze
W=json.load(open(D+'W.json'));DAT='2026-12-25';OUT='/home/claude/w/bib/MK/vardi.tsv'
GR={'м':'m','ж':'f','ср':'n'};VS={'Именка':'lietvārds','Глагол':'darbības vārds','Придавка':'īpašības vārds','Прилог':'apstākļa vārds','Предлог':'prievārds','Заменка':'vietniekvārds','Број':'skaitļa vārds','Сврзник':'saiklis','Извик':'izsauksmes vārds','Честичка':'partikula'}
WP={'noun':'lietvārds','verb':'darbības vārds','adj':'īpašības vārds','adv':'apstākļa vārds','prep':'prievārds','pron':'vietniekvārds','num':'skaitļa vārds','conj':'saiklis','intj':'izsauksmes vārds','particle':'partikula','name':'īpašvārds','phrase':'izteiciens','det':'noteicējs'}
WF={};WG={}
for s in open('/home/claude/w/src/mk.jsonl'):
    d=json.loads(s);w=d['word']
    e=(d.get('head_templates') or [{}])[0].get('expansion','');m=re.search(r'\) (m|f|n)\b',e)
    if m:WG.setdefault((w,d['pos']),m[1])
    if (w,d['pos']) in WF:continue
    o=[]
    for f in d.get('forms',[]):
        t=set(f.get('tags',[]));x=f.get('form','').replace('\u0301','')
        if not re.search('[Ѐ-ӿ]',x) or re.search('[A-Za-z]',x) or x==w or t&{'romanization','table-tags','inflection-template','diminutive','augmentative','relational','adjective','noun-from-verb','distal','proximal','vocative','count-form','collective'}:continue
        if x not in o:o.append(x)
        if len(o)>=9:break
    WF[(w,d['pos'])]=o
T1=set();VF={}
# avoti, ko pārbaudīja palīgi (vārds -> statuss, avots)
for p in ['/home/claude/w/kt/mk/vard1-avoti.tsv','/home/claude/w/kt/mk/claude-avoti.tsv']:
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:VF[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
rows=[];teik=collections.defaultdict(list)
cln=lambda s:re.sub(r'[_*]','',s)
SRC=mktok.R+'cards/tulk/src/'
def cards(p):
    o=[]
    for s in open(p):
        s=s.rstrip('\n')
        if s[:2]=='@ ':o.append([s[2:],[]])
        elif s[1:2]==' ' and s[0] in 'XECTI':o[-1][1].append(s)
    return o
AV='k'
def add(mk,lv,en,teik):
    mk=re.sub(r'\s*\([^)]*\)','',mk).strip()
    if mk:rows.append((mk,lv.strip(),en.strip(),teik,AV))
for p in sorted(glob.glob(mktok.R+'cards/tulk/mk/*.txt')):
    for (h,L),(h2,L2) in zip(cards(p),cards(p.replace('/mk/','/src/'))):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=next((x for x in q[1:] if ' • ' in x or len(x.split(' • '))==len(ms.split(' • ')) and not re.fullmatch(r'[a-z]*\d*:?\d*|[ABC][12]',x)),'')
        ms=ms.split(' • ');lv=lv.split(' • ');E=[s[2:] for s in L if s[0]=='E']
        for i,m in enumerate(ms):
            lm={l for w in WR.findall(re.sub(r'\([^)]*\)','',m)) if w.lower() not in FN for l in lem(w)}
            ex=next((cln(e) for e in E if any(set(lem(w))&lm for v in re.findall('_([^_]+)_',e) for w in WR.findall(v) if w.lower() not in FN)),'')
            add(m[0].lower()+m[1:],lv[i] if len(lv)==len(ms) else '',en,ex)
        C1=[s[2:] for s in L if s[0]=='C'];C2=[s[2:] for s in L2 if s[0]=='C']
        for a,b in zip(C1,C2):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];A=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            if len(A)==len(Z):
                for x,y in zip(A,Z):add(x,y,e,ex if any(set(lem(w))&set(lem(u)) for w in WR.findall(x) if w.lower() not in FN for u in WR.findall(ex)) else '')
            else:add(A[0],l,e,ex if any(set(lem(w))&set(lem(u)) for w in WR.findall(A[0]) if w.lower() not in FN for u in WR.findall(ex)) else '')
AV='n'
LE=[x for x in mktok.lessons()]
for f,i,t,en,mk,lv in LE:
    if en and mk and '*' not in mk and len(mk.split())<=3 and not re.search(r'[.?!—]',mk):add(mk,lv,en,'')
SENT=collections.defaultdict(list)
for x in list(mktok.cards())+LE:
    if x[2]!='@':
        s=cln(x[4]);s=s.split(' = ',1)[-1] if x[2]=='C' else s
        if 3<=len(s.split())<=14 and x[2] in 'ECL' and re.search(r'[.?!]$',s):
            for w in WR.findall(s):
                if len(SENT[w.lower()])<1:SENT[w.lower()].append(s)
LF=collections.defaultdict(set)
for w in W:
    l=(B.get(w.lower()) or K.get(w.lower()) or [w.lower()])[0]
    LF[l].add(w.lower())
def info(l):
    """(vārdšķira, dzimte, formas, DRMJ ieraksti)"""
    r=dr(l);r=derigs(l,r) if r else r
    if not r:
        for k in K.get(l,[]):
            if len(l)>3 and dr(k) and not k.startswith('се ') and ' ' not in k:r=dr(k);break
    if r:
        g=r[0]['g'];d='m' if 'машки' in g else 'f' if 'женски' in g else 'n' if 'среден' in g else ''
        v=next((VS[k] for k in VS if g.startswith(k)),'')
        if v=='darbības vārds':d='perfektīvs' if ', свршен' in g and 'несвршен' not in g else 'imperfektīvs' if 'несвршен' in g and 'и нес' not in g else ''
        return v,d,re.sub(r'\s*;\s*',', ',r[0]['f']),r
    if l in G:
        p=G[l][0][0];return WP.get(p,p),WG.get((l,p),''),', '.join(WF.get((l,p),[])),r
    return '','','',r
out={};
def en_hit(en,r):
    ks=[x for x in re.findall('[a-z]+',re.sub(r'\(.*?\)','',en.lower())) if x not in('the','a','an','to','be','of','up','out','off','on','in','he','she','it','they','we','you','i','his','her','my')]
    gl=' '.join(' '.join(d['en']).lower() for e in r for d in e['d']);return any(re.search(r'\b'+(k[:-1] if k[-1] in'ey' and len(k)>3 else k),gl) for k in ks)
def put(v,lv,en,ex,ls,kur=''):
    main=ls[0] if len(ls)==1 else None;vs=dz=fo='';R=[]
    for l in ls:
        a,b,c,r=info(l);R.append(r)
        if main:vs,dz,fo=a,b,c
    uf=sorted(set().union(*[LF.get(l,set()) for l in ls])-{main}) if main else []
    fo=', '.join(dict.fromkeys([x for x in fo.split(', ') if x]+uf[:12]))
    ov=[VF[k] for k in ([v.lower()]+ls) if k in VF]
    bz=[baze(l) if not r else None for l,r in zip(ls,R)];ok=[bool(r) or bool(b) for r,b in zip(R,bz)]
    pz=', '.join(dict.fromkeys(b for b in bz if b));pz=f'; pamatvārds {pz}' if pz else '';dau=' (katrs vārds atsevišķi)' if len(ls)>1 else ''
    PV='pārbaudīts vārdnīcā'
    if ov and ov[0][0]=='apstiprināts':st,av=PV,ov[0][1]
    elif ov:st,av='neapstiprināts',ov[0][1]
    elif all(ok):
        if not lv and not en:st,av=PV,'DRMJ: rakstība un formas'+pz+'; nozīme nav salīdzināta'
        elif en and any(r and en_hit(en,r) for r in R):st,av=PV,'DRMJ'+dau+pz
        elif kur=='k':st,av=PV,'DRMJ'+dau+pz+'; nozīmi ar skaidrojumu salīdzināja palīgs'
        else:st,av='mūsu tulkojums','DRMJ vārds ir'+dau+pz+'; nozīme automātiski nesakrīt, izlasīja palīgs'
    else:
        cap=main and all(w[0].isupper() for w in W if w.lower() in (LF.get(main) or {main}))
        tr=', '.join(l for l,k in zip(ls,ok) if not k);st,av='neapstiprināts',('īpašvārds; ' if cap else '')+f'DRMJ nav: {tr}'+('; Vikivārdnīcā ir (palīgs)' if all(l in G for l,k in zip(ls,ok) if not k) else '')
    g=''
    if main:
        r=R[0]
        en2=list(dict.fromkeys(x for e in (r or []) for d in e['d'] for x in d['en']))[:4]
        g=('angļu: '+en if en else '')+(('; vārdnīcā: ' if en else 'vārdnīcā: ')+', '.join(en2) if en2 else ('; ' if en else '')+'Vikiv.: '+G[main][0][1][:70] if main in G else '')
    else:g='angļu: '+en
    k=(v,lv.lower());o=out.get(k)
    rk={'pārbaudīts vārdnīcā':2,'neapstiprināts':1,'mūsu tulkojums':0}
    row=[v,vs,dz,fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT]
    if not o or (rk[st],bool(ex))>(rk[o[8]],bool(o[6])):out[k]=row
seen=set()
for mk,lv,en,ex,kur in rows:
    ws=[w for w in WR.findall(mk)]
    if not ws:continue
    cw=[w for w in ws if w.lower() not in FN] or ws
    ls=[]
    for w in cw:
        l=w.lower();c=B.get(l) or K.get(l) or [l];ls.append(l if l in G or l in c else c[0])
    seen|=set(ls);se=any(w.lower()=='се' for w in ws) and len(cw)==1
    v=(('се ' if se else '')+ls[0]) if len(cw)==1 and len(ws)<=2 else mk
    if len(cw)>1 or not se and len(ws)>1:v=mk
    put(v,lv,en,ex or (SENT.get(ws[0].lower(),[''])[0] if len(ws)==1 and not lv else ''),ls,kur)
# izrunas pieraksti: vārds sastopams tikai rindās, kur aprakstīta izruna
IZR=re.compile('изговар|звучи|рима|рими|слуша|акцент|глас[от ]|наглас|наместо „')
RW=collections.defaultdict(list)
for x in list(mktok.cards())+LE:
    for w in set(WR.findall(cln(x[4]))):RW[w.lower()].append(bool(IZR.search(x[4])))
LATV={w for w,v in RW.items() if all(v)}
# pārējie vārdi, kas sastopami tikai teikumos
for l,fs in LF.items():
    if l in seen:continue
    if (len(l)<3 or l not in G and l not in K and all(x.isupper() or x.islower() is False for x in ())) and l not in G:continue
    if not dr(l) and l not in G and l not in K and all(x in LATV for x in fs):continue
    v=[x for w in fs for x in W.get(w,[])]
    if l not in G and l not in K and (v and all(x.startswith('nod') for x in v)) and not dr(l):continue  # izrunas pieraksti
    put(l,'','',next((SENT[w][0] for w in sorted(fs) if SENT.get(w)),''),[l])
H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
with open(OUT,'w') as f:
    f.write('\t'.join(H)+'\n')
    for r in sorted(out.values()):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
print(len(out),collections.Counter(r[8] for r in out.values()),collections.Counter(r[9][:45] for r in out.values()).most_common(12))
