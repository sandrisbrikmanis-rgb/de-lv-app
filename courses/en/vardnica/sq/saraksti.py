from sqan import *
R=sqtok.R;SRC=R+'cards/tulk/src/';SQ=R+'cards/tulk/sq/'
W=json.load(open(D+'W.json'))
from spylls.hunspell import Dictionary
HD=Dictionary.from_files('/home/claude/w/src/sq_AL')
F=collections.Counter()
for s in open('/home/claude/w/src/sq_full.txt'):
    p=s.split()
    if len(p)==2:F[p[0].lower()]+=int(p[1])
FL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(SRC+'*.txt')};SL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(SQ+'*.txt')}
def rows(Q):
    o={};c=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
seen=set();o1=[];o2=[];oc=[];n=collections.Counter();heads={}
for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
    en=None
    for i,s in enumerate(Q,1):
        if s[:2]=='@ ':
            en,_,h=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter()
            q=SR[b].get((en,'@',0),'').split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ')
            HL=heads.setdefault(en,set())
            for w in cw(h):HL|=set(lem(w))
            for j,m in enumerate(h.split(' • ')):
                if (en,m) in seen:continue
                seen.add((en,m));n['virsr']+=1
                if hit(en,m):n['virsr ok']+=1;continue
                o1.append(f"{b}:{i}\t{en}\t{m}\tLV: {lv[j] if j<len(lv) else lv}\t{' ;; '.join(df(w) for w in cw(m)[:3])[:330]}")
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;src=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0]=='E':
                for v in re.findall('_([^_]+)_',s):
                    ws=cw(v);n['viol']+=1
                    if ws and not any(set(lem(w))&heads[en] for w in ws) and not hit(en,v):o2.append(f"{b}:{i}\t{en}\t{h}\tVIOLETS: {v}\t{s}\t{src}\t{' ;; '.join(df(w,3,70) for w in ws[:2])[:260]}")
            if s[0]=='C':
                m=s[2:].split(' = ')[0];e=src[2:].split(' = ')[0];n['C']+=1
                if (e,m) in seen:continue
                seen.add((e,m))
                if not hit(e,m):oc.append(f"{b}:{i}\t{e} = {m}\t{s}\t{src}\t{' ;; '.join(df(w,3,70) for w in cw(m)[:3])[:260]}")
sys.path.insert(0,R+'tools');import lesson_i18n as LL
d=json.load(open(R+'lessons/i18n/sq.json'));NN={i:(d.get(LL.key(t),''),c[1],t) for i,t,c in LL.order()}
def ctx(v):
    a,b=v[0].split(':');return (NN[int(b)][0] if a=='nod' else SL[a][int(b)-1])[:150]
# angļu vārdi, ko tekstā lieto bez zvaigznītēm, un izruna
enw=set()
for Q in FL.values():
    for s in Q:enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1]=='E' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
g=collections.defaultdict(list)
for w,v in W.items():g[N(w)].append((w,v))
o3=[];o4=[];o5=[];izl=[]
for w,q in sorted(g.items()):
    v=[x for _,y in q for x in y];cap=all(x[:1].isupper() for x,_ in q);hs=any(HD.lookup(x) for x,_ in q)
    if w not in L:
        r=dr(w)
        if r:L[w]=[r['v']];H[w]=['fjalorthi pāradrese'];continue
        if len(w)==1 or (w in enw and not hs) :izl.append(w);continue
        o3.append(f"{w}\t×{len(v)}\t{'ĪPAŠV? ' if cap else ''}{'' if hs else 'NAV Hunspell '}subt {F[w]}\t{'Wikt: '+G[w][0][1][:60] if w in G else ''}\t{' '.join(v[:6])}\t{ctx(v)}")
    else:
        if H[w][0].startswith('likums') or H[w][0].startswith('priedēklis'):
            r=dr(w)
            if r==[]:o5.append(f"{w}\t→ {'/'.join(L[w][:3])} ({H[w][0]})\t×{len(v)}\t{'' if hs else 'NAV Hunspell '}subt {F[w]}\t{' '.join(v[:5])}\t{ctx(v)}")
lem2=collections.defaultdict(list)
for w,q in g.items():
    for l in L.get(w,[])[:1]:lem2[l]+=[x for _,y in q for x in y]
for l,v in sorted(lem2.items()):
    r=dr(l)
    if r and all(L[N(w)]==[l] for w in [l] if N(w) in L):
        E=r['e'];z=[]
        for e in E:
            t=' '.join([e['h']]+e['m']);sense=[m for m in e['m'] if re.search(r'\w',m)]
            f=[]
            hd=e['h']
            if re.search(r'\b(vjet|krahin|keq|iron|tall|përb|vulg|hist)\.',hd) or sense and all(re.match(r'^(\d+\. )?(\w+\. )?(vjet|krahin|keq|iron|tall|përb|vulg|hist)\.',m) for m in sense):f.append('atzīme')
            if sense and all(re.match(r'^(\d+\. )?(\w+\. )?shih ',m) for m in sense):f.append('shih')
            z.append(f)
        if all(z):o4.append(f"{l}\t{z}\t×{len(v)}\t{' | '.join(e['h'][:60]+': '+' / '.join(e['m'])[:160] for e in E[:2])}\t{' '.join(v[:5])}\t{ctx(v)}")
for f,o in(('L1-virsraksti',o1),('L2-violetie',o2),('L2c-nozimes',oc),('L3-nav',o3),('L4-atzimes',o4),('L5-formas',o5)):
    open(D+f+'.txt','w').write('\n'.join(o));print(f,len(o))
json.dump(L,open(D+'lem.json','w'),ensure_ascii=False);json.dump(H,open(D+'how.json','w'),ensure_ascii=False)
print(dict(n),'izlaisti (angļu/izruna)',len(izl),izl[:300:10])
