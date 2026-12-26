"""Biblioteka/ET/vardi.tsv: visi kursa vārdi ar godīgu statusu."""
from etan import *
DAT='2026-12-26';OUT='/home/claude/w/bib/ET/vardi.tsv';K='/home/claude/w/kt/et/'
from estnltk.vabamorf.morf import synthesize
W=json.load(open(D+'W.json'))
AP={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:AP[x[0].strip().lower()]=(x[1].strip(),x[2].strip())
PS={'nimisõna':'lietvārds','tegusõna':'darbības vārds','omadussõna':'īpašības vārds','määrsõna':'apstākļa vārds','asesõna':'vietniekvārds','arvsõna':'skaitļa vārds','sidesõna':'saiklis','tagasõna':'postpozīcija','eessõna':'prievārds','hüüdsõna':'izsauksmes vārds'}
PV={'S':'lietvārds','A':'īpašības vārds','C':'īpašības vārds','U':'īpašības vārds','V':'darbības vārds','P':'vietniekvārds','N':'skaitļa vārds','O':'skaitļa vārds','D':'apstākļa vārds','K':'postpozīcija','J':'saiklis','H':'īpašvārds','I':'izsauksmes vārds','G':'īpašības vārds','X':'','Y':'saīsinājums'}
def info(l):
    e=ent(l);p=LEM.get(l,['','',''])[0] or next((a[1] for a in O.look(l)),'')
    vs=', '.join(dict.fromkeys(PS[x] for x in e['pos'] if x in PS)) if e and any(x in PS for x in e['pos']) else PV.get(p,'')
    fo=[]
    if p=='V':fo=[x for f in('ma','da','b','s','nud','tud') for x in synthesize(l,f,'V')[:2]]
    elif p in 'SACPNOU' and p:fo=[x for f in('sg n','sg g','sg p','pl n','pl g','pl p') for x in synthesize(l,f,p)[:2]]
    fo+=sorted(LEM.get(l,[0,{}])[1],key=lambda w:-len(LEM[l][1][w]))[:12] if l in LEM else []
    return vs,', '.join(dict.fromkeys(w if w[:1].islower() or p=='H' else w.lower() for w in fo))
cln=lambda s:re.sub(r'[_*]','',s)
SENT={}
for x in list(ettok.cards())+list(ettok.lessons()):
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
def low(p):return p if re.match(r'[A-ZÄÖÜÕŠŽ]{2}',p) else p[:1].lower()+p[1:]
def add(m,lv,en,t):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t or ''))
for p in sorted(glob.glob(ettok.R+'cards/tulk/et/*.txt')):
    A_=cards(p);B_=cards(p.replace('/et/','/src/'));assert len(A_)==len(B_),p
    for (h,A),(h2,C) in zip(A_,B_):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in A if s[0]=='E']
        for i,m in enumerate(ms):
            for part in re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m)):
                lm={l for w in cw(part) for l in ll(w)}
                ex=next((cln(e) for e in E if any(ll(w)&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
                add(low(part.strip()),lv[i] if len(lv)==len(ms) else '',en,ex)
        for a,b in zip([s[2:] for s in A if s[0]=='C'],[s[2:] for s in C if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Z) if len(P)==len(Z) else [(x,l) for x in P]):
                add(x,y,e,ex if any(ll(w)&ll(u) for w in cw(x) for u in cw(ex)) else '')
for f,i,t,en,m,lv in ettok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and not any(len(w)<2 for w in WR.findall(m)) and m==m.lower():add(m,lv,en,'')
OK='pārbaudīts vārdnīcā';NE='neapstiprināts';RK={OK:2,NE:1};out={};seen=set()
CS=set(json.load(open(D+'claude-sal.json'))) if os.path.exists(D+'claude-sal.json') else set()
NEZ={'arstipraksis':'Sõnaveebā „arsti darbība, darbs par ārstu“; vietas nozīme (kur pieņem pacientus) skaidrojumā nav minēta'}
def eki(l):e=ent(l);return bool(e and e.get('eki'))
def term(l):e=ent(l);return e['term'][0][0] if e and not e.get('eki') and e['term'] else ''
def put(v,lv,en,ex,ws,lemma=None):
    one=len(ws)==1
    if one:
        c=[lemma] if lemma else ([v.lower()] if eki(v.lower()) and v.lower() in LEM else [])+lem(ws[0]);l=next((x for x in c if eki(x)),c[0])
        L=[l]
    else:L=[next((x for x in ([w.lower()] if eki(w.lower()) else [])+lem(w) if eki(x)),lem(w)[0]) for w in ws]
    seen.update(L)
    vs,fo=info(L[0]) if one else ('izteiciens','')
    ph=v.lower() if ' ' in v and eki(v.lower()) else ''
    nav=[] if ph else [l for l in L if not eki(l)]
    if nav:
        a=[AP.get(l.lower()) for l in nav];t=[term(l) for l in nav]
        if all((x and x[0].startswith('apstipr')) or y for x,y in zip(a,t)):st=OK;av='; '.join(dict.fromkeys((x[1] if x and x[0].startswith('apstipr') else 'Sõnaveeb, terminu bāze '+y) for x,y in zip(a,t)))
        else:
            st=NE;z=[]
            for l,x in zip(nav,a):
                r=LEM.get(l,[0,0,''])[2] or next((q[3] for q in O.look(l)),'')
                z.append(l+(f' — {x[1]}' if x else f' — caurskatāms saliktenis {r}' if '_' in r else ' — Vabamorf pazīst' if r else ''))
            av='nav Sõnaveebā: '+'; '.join(z)
    elif en:
        z=hit(en,v)
        if z=='SV':st=OK;av='Sõnaveeb (EKI ühendsõnastik 2026): rakstība un nozīme; tur dota arī angļu atbilsme'
        elif z:st=OK;av='Sõnaveeb: rakstība un skaidrojums; angļu nozīmi apstiprina Vikivārdnīca'
        else:st=OK;av='Sõnaveeb: rakstība; nozīmi salīdzināja '+('Claude' if v.lower() in CS else 'palīgs')+' (angļu vārds pret Sõnaveeb skaidrojumu)'+('' if one or ph else '; atsevišķa šķirkļa izteicienam nav')
    else:st=OK;av='Sõnaveeb: rakstība; nozīme nav salīdzināta (vārds tikai teikumos)'
    if one and en and L[0] in NEZ:st=NE;av='Sõnaveeb: rakstība; nozīme nav apstiprināta — '+NEZ[L[0]]
    g='angļu: '+en if en else ''
    if one or ph:
        e=ent(ph or L[0])
        if e:
            q=list(dict.fromkeys(x for m in e['m'] for x in m['en']))[:6]
            if q:g+=('; ' if g else '')+'Sõnaveeb EN: '+', '.join(q)
            rg=sorted({x for m in e['m'][:1] for x in m['reg']})
            if rg:g+='; stils: '+', '.join(rg)
            rk=list(dict.fromkeys(x for m in e['m'][:2] for x in m['rek']))[:3]
            if rk:g+='; rekcija: '+' | '.join(rk)
    if v[:1].islower() and lv[:1].isupper() and not lv[1:2].isupper():lv=lv[:1].lower()+lv[1:]
    k=(v.lower(),lv.lower());row=[v,vs,'',fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
enw=set()
for p in glob.glob(ettok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
if __name__=='__main__':
    for m,lv,en,ex in rows:
        a=WR.findall(m)
        if a:put(m,lv,en,ex or (SENT.get(lem(a[0])[0],'') if len(a)==1 else ''),a)
    izl=0
    for l,(p,f,r) in sorted(LEM.items()):
        n=max(sum(F2L[w].values()) for w in f)
        if l in seen or len(l)<2 or p=='H':continue
        # pamatforma, ko konteksts nekur neizvēlējās pirmo, izlaista
        if not any(lem(w)[0]==l for w in f):izl+=1;continue
        if not eki(l) and l in enw and not re.search('[äöüõšž]',l):izl+=1;continue
        if not eki(l) and all(any(eki(z) for z in lem(w)) for w in f):izl+=1;continue
        put(l,'','',SENT.get(l,''),[next(iter(f))],l)
    H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
    with open(OUT,'w') as f:
        f.write('\t'.join(H)+'\n')
        for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
    C=collections.Counter(r[8] for r in out.values());print(len(out),C,'dažādi',len({r[0].lower() for r in out.values()}),'izlaisti',izl)
    print(collections.Counter(re.sub(r'nav Sõnaveebā:.*','nav Sõnaveebā',r[9])[:80] for r in out.values()).most_common(12))
