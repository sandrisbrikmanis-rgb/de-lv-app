from ltan import *
R=lttok.R;SRC=R+'cards/tulk/src/';TG=R+'cards/tulk/lt/'
W=json.load(open(D+'W.json'))
rd=lambda q:{os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(q+'*.txt')}
FL=rd(SRC);SL=rd(TG)
F=collections.Counter()
for s in open('/home/claude/w/src/lt_full.txt'):
    p=s.split()
    if len(p)==2:F[p[0].lower()]+=int(p[1])
def rows(Q):
    o={};c=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
seen=set();o0=[];o1=[];o2=[];oc=[];oc0=[];n=collections.Counter();heads={}
ll=lambda w:{x.lower() for x in lem(w)}
for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
    en=None
    for i,s in enumerate(Q,1):
        if s[:2]=='@ ':
            en,_,h=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter()
            q=SR[b].get((en,'@',0),'').split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');HL=heads.setdefault(en,set())
            for w in cw(h):HL|=ll(w)
            for j,m in enumerate(h.split(' • ')):
                if (en,m) in seen:continue
                seen.add((en,m));n['virsr']+=1;z=hit(en,m)
                l=lv[j] if j<len(lv) else str(lv)
                if z:n['virsr '+z]+=1;o0.append(f"{b}:{i}\t{en}\t{m}\tLV: {l}\t{' ;; '.join(sk(w,90) for w in cw(m)[:2])[:200]}");continue
                o1.append(f"{b}:{i}\t{en}\t{m}\tLV: {l}\t{' ;; '.join(sk(w) or w+': NAV' for w in cw(m)[:3])[:420]}")
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;src=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0]=='E':
                for v in re.findall('_([^_]+)_',s):
                    ws=cw(v);n['viol']+=1
                    if ws and not any(ll(w)&heads[en] for w in ws) and not hit(en,v):o2.append(f"{b}:{i}\t{en}\t{h}\tVIOLETS: {v}\t{s}\t{src}\t{' ;; '.join(sk(w,140) or w+': NAV' for w in ws[:2])[:260]}")
            if s[0]=='C':
                m=s[2:].split(' = ')[0];e=src[2:].split(' = ')[0];n['C']+=1
                if (e,m) in seen:continue
                seen.add((e,m));P=re.split('[;,] ',re.sub(r'\([^)]*\)','',m))
                if not any(hit(e,x) for x in P):oc.append(f"{b}:{i}\t{e} = {m}\t{s}\t{src}\t{' ;; '.join(sk(w,150) or w+': NAV' for w in cw(m)[:3])[:300]}")
                else:n['C ok']+=1;oc0.append(f"{b}:{i}\t{e} = {m}\t{src.split(' = ')[1] if ' = ' in src else ''}")
SN=json.load(open(R+'lessons/i18n/lt.json'));sys.path.insert(0,R+'tools');import lesson_i18n as LL
NN={i:SN.get(LL.key(t),'') for i,t,c in LL.order()}
def ctx(v):
    a,b=v[0].split(':');return (NN[int(b)] if a=='nod' else SL[a][int(b)-1])[:170]
enw=set()
for Q in FL.values():
    for s in Q:enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
g=collections.defaultdict(list)
for w,v in W.items():
    if not inb(w):g[w.lower()].append((w,v))
o3=[];o3b=[];izl=[]
gl=collections.defaultdict(list)
for w,q in g.items():
    v=[x for _,y in q for x in y];l=lem(w)[0];gl[l].append((w,len(v),v,all(x[:1].isupper() for x,_ in q)))
for l,q in sorted(gl.items()):
    n_=sum(x[1] for x in q);v=[y for x in q for y in x[2]];hs=any(A_ for A_ in (look(x[0]) for x in q))
    if not hs and (len(l)<3 or l in enw) and not re.search('[ąčęėįšųūž]',l):izl.append(l);continue
    sp=split(l)
    r=f"{l}\t×{n_}\t{'Hunspell IR' if hs else 'Hunspell NAV'}{' ĪPAŠV?' if all(x[3] for x in q) else ''}{' saliktenis '+'+'.join(sp) if sp else ''}\tformas: {', '.join(x[0] for x in q[:6])}\tsubt {sum(F[x[0]] for x in q)}\tViki: {'; '.join(x[1][:60] for x in KG.get(l,[])[:2])}\t{' '.join(v[:6])}\t{ctx(v)}"
    (o3 if hs else o3b).append(r)
for f,o in(('L0-virsraksti-ok',o0),('L1-virsraksti',o1),('L2-violetie',o2),('L2c-nozimes',oc),('L2c0-nozimes-ok',oc0),('L3-nav-blkz',o3),('L3b-nav-nekur',o3b)):
    open(D+f+'.txt','w').write('\n'.join(o));print(f,len(o))
print(dict(n),'izlaisti',len(izl),izl[::9])
