from isan import *
R=istok.R;SRC=R+'cards/tulk/src/';SQ=R+'cards/tulk/is/'
W=json.load(open(D+'W.json'))
FL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(SRC+'*.txt')};SL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(SQ+'*.txt')}
F=collections.Counter()
for s in open('/home/claude/w/src/is_full.txt'):
    p=s.split()
    if len(p)==2:F[p[0].lower()]+=int(p[1])
def rows(Q):
    o={};c=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
seen=set();o1=[];o2=[];oc=[];n=collections.Counter();heads={}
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
                if z:n['virsr '+z]+=1;continue
                o1.append(f"{b}:{i}\t{en}\t{m}\tLV: {lv[j] if j<len(lv) else lv}\t{' ;; '.join(df(w) for w in cw(m)[:3])[:360]}")
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;src=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0]=='E':
                for v in re.findall('_([^_]+)_',s):
                    ws=cw(v);n['viol']+=1
                    if ws and not any(ll(w)&heads[en] for w in ws) and not hit(en,v):o2.append(f"{b}:{i}\t{en}\t{h}\tVIOLETS: {v}\t{s}\t{src}\t{' ;; '.join(df(w) for w in ws[:2])[:260]}")
            if s[0]=='C':
                m=s[2:].split(' = ')[0];e=src[2:].split(' = ')[0];n['C']+=1
                if (e,m) in seen:continue
                seen.add((e,m));P=re.split('[;,] ',re.sub(r'\([^)]*\)','',m))
                if not any(hit(e,x) for x in P):oc.append(f"{b}:{i}\t{e} = {m}\t{s}\t{src}\t{' ;; '.join(df(w) for w in cw(m)[:3])[:260]}")
                else:n['C ok']+=1
sys.path.insert(0,R+'tools');import lesson_i18n as LL
d=json.load(open(R+'lessons/i18n/is.json'));NN={i:(d.get(LL.key(t),''),c[1],t) for i,t,c in LL.order()}
def ctx(v):
    a,b=v[0].split(':');return (NN[int(b)][0] if a=='nod' else SL[a][int(b)-1])[:170]
enw=set()
for Q in FL.values():
    for s in Q:enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
try:
    from spylls.hunspell import Dictionary;HD=Dictionary.from_files('/home/claude/w/src/is')
except Exception as x:print('hunspell',x);HD=None
o3=[];izl=[]
g=collections.defaultdict(list)
for w,v in W.items():
    if w not in L:g[w.lower()].append((w,v))
for w,q in sorted(g.items()):
    v=[x for _,y in q for x in y]
    if any(x in L for x in(w,w.capitalize())):continue
    hs=HD and any(HD.lookup(x) for x in (w,q[0][0]))
    gu=[a[0] for x,_ in q for a in GU.get(x,[])][:1]
    if len(w)<3 or w in enw and not gu and not hs:izl.append(w);continue
    o3.append(f"{w}\t×{len(v)}\t{'ĪPAŠV? ' if all(x[:1].isupper() for x,_ in q) else ''}{'saliktenis '+gu[0] if gu else 'NAV'}\t{'' if hs else 'NAV Hunspell '}subt {F[w]}\t{df(q[0][0])[:200]}\t{' '.join(v[:6])}\t{ctx(v)}")
for f,o in(('L1-virsraksti',o1),('L2-violetie',o2),('L2c-nozimes',oc),('L3-nav',o3)):
    open(D+f+'.txt','w').write('\n'.join(o));print(f,len(o))
print(dict(n),'izlaisti',len(izl),izl[::6])
