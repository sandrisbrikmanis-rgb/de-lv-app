"""python3 kop/bib.py <l> <pamata commit>: PAPILDINA bibliotēkas vardi.tsv un parbauditie.tsv (sākums /mnt/user-data/uploads/…/Biblioteka/<L>/), labojumu HTML un nav saraksts → bib/<L>/
Statuss „pārbaudīts vārdnīcā” tikai, ja nozīmi apstiprina divi avoti (vai rakstība, ja vārds ir tikai teikumos); citādi „neapstiprināts”."""
import sys,html,difflib;from pamats import *;import saraksti as Z
l,BASE=sys.argv[1:3];L_=l.upper();V=Val(l);U=f'/mnt/user-data/uploads/X - Orbiglot/Biblioteka/{L_}/';OUT=f'bib/{L_}/';os.makedirs(OUT,exist_ok=True);K=f'kt/{l}/'
DAT=os.environ.get('DAT') or subprocess.run(['date','+%F'],capture_output=True,text=True).stdout.strip();KU='EN kartītes un nodarbības'
low=V.low;PS={'noun':'lietvārds','verb':'darbības vārds','adj':'īpašības vārds','adv':'apstākļa vārds','pron':'vietniekvārds','prep':'prievārds','conj':'saiklis','num':'skaitļa vārds','name':'īpašvārds','intj':'izsauksmes vārds','det':'noteicējs','particle':'partikula','article':'artikuls'}
SPR={}
for p in glob.glob(f'{l}/lasit1/L1*.txt'):
    b=os.path.basename(p)[:-4];q=[x for x in glob.glob(K+'spriedumi/*') if os.path.basename(x).startswith(b)]
    if not q:print('NAV spriedumu',b);continue
    J=dict(x.rstrip('\n').split('\t')[:2] for x in open(q[0]) if '\t' in x)
    for x in open(p):
        a=x.rstrip('\n').split('\t')
        if len(a)<4:continue
        SPR[norm(a[2]),V.key(a[3])]=J.get(a[0],'')
def rs(w):
    """rakstības avots"""
    w=low(w);q=V.web(w) or next((V.web(x) for x in V.lem(w) if V.web(x)),None);r=set(V.rakst(w));o=[]
    if q and q[0]:o.append({'ro':'DEX/DOOM (dexonline)','gr':'Triantafyllidis','cs':'SSJČ','uk':'СУМ (goroh)','nl':'Woordenlijst','fr':'TLFi/Académie (CNRTL)','sv':'SAOL/SO (svenska.se)'}[l])
    if 'M' in r:o.append({'pl':'Morfeusz/SGJP','ru':'OpenCorpora','uk':'morfoloģijas vārdnīca'}[l])
    if 'V' in r or 'F' in r:o.append('Vikivārdnīca')
    if 'H' in r:o.append('Hunspell')
    return o
H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums nozimes_nr'.split()
T=[s.split('\t') for s in open(U+'vardi.tsv',encoding='utf-8').read().rstrip('\n').split('\n')];assert T[0]==H,T[0]
R_=[r+['']*(12-len(r)) for r in T[1:]];n0=len(R_);IX={}
for r in R_:IX.setdefault((low(r[0]),r[4].lower()),r)
FO=collections.defaultdict(collections.Counter);SENT={}
for x in list(cards(l))+list(lessons(l)):
    t=clean(x[4]) if x[2]!='C' else x[4].split(' = ')[-1]
    for w in V.toks(x[4]):
        FO[V.lem(w)[0]][low(w)]+=1
    if x[2] in 'ECL' and 3<=len(t.split())<=14 and re.search(r'[.?!;]$',t) and '*' not in x[4] and '{' not in x[4]:
        for w in V.toks(t):
            for y in V.lem(w)[:2]:SENT.setdefault(y,t)
st=collections.Counter();seen=set();OK,NE='pārbaudīts vārdnīcā','neapstiprināts'
for v,en,m,lv in Z.items() if hasattr(Z,'items') else []:
    P=[x for x in re.split(r'[;,/] ',re.sub(r'\s*\([^)]*\)','',m)) if x.strip()];Q=[x for x in re.split(r'[;,/] ',re.sub(r'\s*\([^)]*\)','',lv)) if x.strip()]
    for i,p in enumerate(P):
        p=p.strip(' .!?…');k=V.key(p)
        if not k:continue
        z=list(V.hits(en,p));J=SPR.get((norm(en),V.key(m)),'')
        if J=='H':z.append('vārda skaidrojums (izlasījis palīgs)')
        if J=='H' and V.K.execute('select 1 from pons where en=?',(norm(en),)).fetchone():z.append('PONS EN–DE (angļu vārds)')
        z=list(dict.fromkeys(z));ws=[w for w in k.split() if w not in V.art];rr=[rs(w) for w in ws]
        nz=(Q[i] if len(Q)==len(P) else lv).strip();nz=nz[:1].lower()+nz[1:] if nz[1:2].islower() else nz
        if any(not x for x in rr):s=NE;av='rakstība nav apstiprināta: '+', '.join(w for w,x in zip(ws,rr) if not x)
        else:
            sp='rakstība: '+', '.join(dict.fromkeys(y for x in rr for y in x[:2]))
            if len(z)>=2:s=OK;av=sp+'; nozīmi apstiprina '+' + '.join(z[:6])
            elif z:s=NE;av=sp+'; nozīmi apstiprina viens avots ('+z[0]+')'+('; palīgs: izriet no daļām' if J=='P' else '')
            else:s=NE;av=sp+'; nozīmi avoti tieši neapstiprina'+('; palīgs: izriet no daļām' if J=='P' else '')
        w=(p[:1].lower()+p[1:] if l!='de' and p[1:2].islower() else p);key=(low(w),nz.lower());seen.update(y for x in ws for y in V.lem(x)[:1]);r=IX.get(key)
        if r:
            if KU not in r[7]:r[7]=(r[7]+'; ' if r[7] else '')+KU
            if r[8]==NE and s==OK:r[8],r[9],r[10]=s,av,DAT;st['statuss uzlabots']+=1
            if not r[6]:r[6]=SENT.get(V.lem(ws[0])[0],'') if len(ws)==1 else ''
            st['jau bija']+=1;continue
        D_=V.defs(V.lem(ws[0])[0]) if len(ws)==1 else [];dz=''
        if D_ and D_[0][1]=='noun':dz=next((x[2] for x in D_ if x[2]),'')
        r=[w,PS.get(D_[0][1],'') if D_ else 'izteiciens' if len(ws)>1 else '',dz,', '.join(FO[V.lem(ws[0])[0]]) if len(ws)==1 else '',nz,'angļu: '+en,SENT.get(V.lem(ws[0])[0],'') if len(ws)==1 else '',KU,s,av,DAT,'']
        IX[key]=r;R_.append(r);st['jauns '+s]+=1
ENW=set(re.findall('[a-z]+',' '.join(open(p).read() for p in glob.glob(Z.SRC+'*.txt')).lower()))
have={low(r[0]) for r in R_};LV_=set()
for lm,c in sorted(FO.items()):
    if len(lm)<2 or lm in seen or lm in have or (lm in ENW and not rs(lm)) :continue
    x=rs(lm) or next((rs(w) for w in c if rs(w)),[])
    if not x and not any(ch in SENT.get(lm,'') for ch in ' '):st['izlaists (izruna, angļu, īpašvārds)']+=1;continue
    D_=V.defs(lm);so=x==['Hunspell'] and l in('sv','nl','de');s=OK if x and not so else NE;av='saliktenis: pieņem tikai Hunspell, pats vārds vārdnīcās nav atrasts' if so else ('rakstība: '+', '.join(x)+'; nozīme nav salīdzināta (vārds tikai teikumos)') if x else 'rakstība nav apstiprināta'
    R_.append([lm,PS.get(D_[0][1],'') if D_ else '',next((y[2] for y in D_ if y[2]),'') if D_ and D_[0][1]=='noun' else '',', '.join(list(c)[:12]),'','',SENT.get(lm,''),KU,s,av,DAT,'']);st['tikai rakstība '+s]+=1
R_.sort(key=lambda r:(low(r[0]),r[4]))
cl=lambda s:re.sub(r'[\t\n]+',' ',s)
open(OUT+'vardi.tsv','w',encoding='utf-8',newline='').write('\n'.join('\t'.join(cl(x) for x in r) for r in [H]+R_)+'\n');print(l,'vardi',n0,'→',len(R_),dict(st))
# parbauditie + HTML
I=[x.rstrip('\n').split('\t') for x in open(K+'ieliktie.tsv')] if os.path.exists(K+'ieliktie.tsv') else [];N=[x.rstrip('\n').split('\t') for x in open(K+'noraiditie.tsv')] if os.path.exists(K+'noraiditie.tsv') else []
def d(a,b):
    W_=lambda s:re.findall(r"[\w'’”-]+",s.replace('_',''));x,y=W_(a),W_(b);r=[(' '.join(x[i:j]),' '.join(y[k:m])) for t,i,j,k,m in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal'];return '; '.join(p for p,_ in r),'; '.join(q for _,q in r)
o=[]
for v,s,a,b,w in I:x,y=d(a,b);o.append(f'{x}\t\tEN {"nodarbības" if v[:3]=="nod" else "kartītes"} ({L_}) {v}\tlabots\t{y}\t{w}\t{DAT}')
for x in N:o.append(f'{x[1]}\t\tEN kartītes ({L_}) {x[0]}\tatstāts\t{x[2]} (palīga ieteikums, noraidīts)\t{x[4] or x[3]}\t{DAT}')
nv=[y.rstrip('\n').split('\t') for p in glob.glob(K+'*/nav-*.tsv')+glob.glob(K+'2/jautajumi-*.tsv') for y in open(p) if y.strip()]
for x in nv:o.append('\t'.join([x[0],'',f'EN kartītes ({L_}) '+(x[1] if len(x)>1 else ''),'neapstiprināts, atstāts','',' '.join(x[2:]),DAT]))
old=open(U+'parbauditie.tsv',encoding='utf-8').read().rstrip('\n').split('\n');old=[x for x in old if not re.search(rf'\tEN (kartītes|nodarbības) \({L_}\)',x)]
open(OUT+'parbauditie.tsv','w',encoding='utf-8',newline='').write('\n'.join(old+[cl(' '.join([])) or re.sub(r'[\n]',' ',x) for x in o])+'\n')
open(R+f'cards/tulk/parbaude/{l}-nav.txt','w').write('\n'.join('\t'.join(x) for x in nv)+'\n')
def mk(a,b,c):
    A=re.findall(r'\w+|\W',a);B=re.findall(r'\w+|\W',b);r=''
    for t,i,j,k,m in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():s=html.escape(''.join(A[i:j]));r+=s if t=='equal' else f'<b class={c}>{s}</b>' if s else ''
    return r
VL=VAL[l].capitalize();G='<!DOCTYPE html><html lang=lv><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>'+VL+' labojumi</title><style>body{font:16px/1.5 system-ui;max-width:900px;margin:24px auto;padding:0 16px;color:#222;background:#fff}div{border-top:1px solid #ccc;padding:12px 0}p{margin:3px 0}.v{color:#b00020}.j{color:#0a7a2f}small{color:#555}</style>'
# vienai vietai vairāki labojumi → pirmais un pēdējais
M=collections.OrderedDict()
for v,s,a,b,w in I:
    if v in M:M[v][2]=b;M[v][3].append(w)
    else:M[v]=[s,a,b,[w]]
CR={f'{x[0]}:{x[1]}':x[4] for x in list(cards(l))+list(lessons(l))}
G+=f'<h1>{VL} labojumi angļu kursā: {len(M)} rindas</h1>'
for i,(v,(s,a,b,w)) in enumerate(M.items(),1):
    s=re.sub('[*_]','',re.sub(r'^[@XECTI] ','',s));en,_,lv=s.partition(' = ') if ' = ' in s else ('(skaidrojums)','',s);a,b=(re.sub('[*_]','',t) for t in(a,CR.get(v,b)))
    G+=f'<div><p><strong>{i}. {html.escape(v)}</strong> — {html.escape(en)}</p><p>Latviski: {html.escape(lv)}</p><p>Bija: {mk(a,b,"v")}</p><p>Ir: {mk(b,a,"j")}</p><p><small>Iemesls: {html.escape(" + ".join(w))}</small></p></div>'
open(OUT+f'{VL} labojumi.html','w').write(G);print('labojumi',len(M),'parbauditie +',len(o),'nav',len(nv))

NG=collections.Counter(r[8] for r in R_)
open(OUT+'00 Par valodu.md','w').write(open(U+'00 Par valodu.md').read().split('\n## Kartītes un nodarbības')[0].rstrip().replace('- Vēl NAV: kartīšu un lekciju pārbaude normas vārdnīcā (dara cita saruna, claude/UZDEVUMS-vardnicu-parbaude-30-valodas.md). Papildināt šos failus, nevis rakstīt no jauna.\n','').replace('- Vēl NAV: kartīšu un lekciju pārbaude normas vārdnīcā (dara cita saruna, claude/UZDEVUMS-vardnicu-parbaude-30-valodas.md). Papildināt šos failus, nevis rakstīt no jauna.','')+f"""

## Kartītes un nodarbības, vārdnīcu pārbaude ({DAT})
- Sameklētas {len({w.lower() for w in json.load(open(V.D+'W.json'))})} dažādas formas. Avoti: {open('kop/val/'+l+'.md').read().split(chr(10))[1].strip('- ')}
- vardi.tsv tagad {len(R_)} ieraksti: {NG[OK]} pārbaudīti vārdnīcā, {NG[NE]} neapstiprināti (iemesls kolonnā „avots”). Ja vārds ir tikai teikumos, pārbaudīta tikai rakstība, un tas ir pierakstīts.
- Izlabotas {len(M)} rindas angļu kursā: `{VL} labojumi.html` (pilnos teikumos) un `parbauditie.tsv`.
""")
json.dump(dict(formas=len({w.lower() for w in json.load(open(V.D+'W.json'))}),vardi=len(R_),ok=NG[OK],ne=NG[NE],labotas=len(M),nod=sum(1 for v in M if v[:3]=='nod'),nav=len(nv),noraiditi=len(N)),open(OUT+'../'+l+'.json','w'))
