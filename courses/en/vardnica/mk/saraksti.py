import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
W=json.load(open(D+'W.json'));HS=json.load(open(D+'hs.json'))
for w in W:
    l=w.lower();B[l]=B.get(l) or K.get(l,[])[:1] or [l]
    if not dr(B[l][0]):
        for x in [l]+K.get(l,[]):
            if dr(x):B[l]=[x];break
from spylls.hunspell import Dictionary
_H=None
for w in W:
    if w not in HS:
        _H=_H or Dictionary.from_files('/home/claude/w/src/mk');HS[w]=_H.lookup(w)
T=set(x for x in W);F=collections.Counter()
low={w.lower() for w in T}
for s in open('/home/claude/w/src/mk_sub.txt'):
    p=s.split()
    if len(p)==2 and p[0].lower() in low:F[p[0].lower()]+=int(p[1])
def df(w):
    o=[]
    for l in (B.get(w.lower()) or [w.lower()]):
        r=dr(l)
        if r:o.append(f"DRMJ "+' ‖ '.join(e['n']+': '+' / '.join((d['m'][:75]+(f" [{'; '.join(d['en'])}]" if d['en'] else '')) for d in e['d'][:3]) for e in r[:2]))
        else:o.append(f"{l}: "+('NAV DRMJ' if r==[] else 'DRMJ vēl nav meklēts')+('; Wikt: '+' / '.join((g[1]+(' ['+g[2]+']' if g[2] else ''))[:60] for g in G.get(l,[])[:4]) if l in G else '; NAV Wikt'))
    return ' ; '.join(o)
LV={};SRC=mktok.R+'cards/tulk/src/'
for f in glob.glob(SRC+'*.txt'):
    for s in open(f):
        if s[:2]=='@ ':
            p=s[2:].rstrip('\n').split(' | ');LV[(f.split('/')[-1][:-4],p[0].strip())]=p[3] if len(p)>3 else ' | '.join(p[1:])
nf=lambda q:[w for w in WR.findall(re.sub(r'\([^)]*\)','',q)) if w.lower() not in FN]
seen=set();o=[]
for f,n,t,en,h in mktok.cards():
    if t!='@':continue
    for i,m in enumerate(h.split(' • ')):
        if (en,m) in seen:continue
        seen.add((en,m))
        if hit(en,m):continue
        lv=LV.get((f,en),'').split(' • ');o.append(f"{f}:{n}\t{en}\t{m}\tLV: {lv[i] if i<len(lv) else lv}\t{' ; '.join(df(w) for w in nf(m)[:4])[:420]}")
open(D+'L1-virsraksti.txt','w').write('\n'.join(o));print('L1',len(o))
# L2 violetie, kam nav ne virsraksta vārda, ne vārdnīcas atbilsmes
def lines(p):return open(p).read().split('\n')
S={os.path.basename(p)[:-4]:lines(p) for p in glob.glob(SRC+'*.txt')};MK={os.path.basename(p)[:-4]:lines(p) for p in glob.glob(mktok.R+'cards/tulk/mk/*.txt')}
def rows(L):
    o={};c=None;k=0
    for s in L:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter()
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in S.items()}
o=[];heads={};oc=[]
for b,L in sorted(MK.items(),key=lambda x:(x[0][:2]=='us',x[0])):
    en=None
    for n,s in enumerate(L,1):
        if s[:2]=='@ ':
            en,_,H=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter();HL=set().union(*[set(lem(w)) for w in nf(H)] or [set()])
            if en in heads:HL|=heads[en]
            else:heads[en]=HL
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;src=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0]=='E':
                for v in re.findall('_([^_]+)_',s):
                    ws=nf(v)
                    if ws and not any(set(lem(w))&HL for w in ws) and not hit(en,v):o.append(f"{b}:{n}\t{en}\t{H}\tVIOLETS: {v}\t{s}\t{src}")
            if s[0]=='C':
                m=s[2:].split(' = ')[0];e=src[2:].split(' = ')[0]
                if not hit(e,m):oc.append(f"{b}:{n}\t{en}\t{e} = {m}\t{s}\t{src}\t{' ; '.join(df(w) for w in nf(m)[:3])[:300]}")
open(D+'L2-violetie.txt','w').write('\n'.join(o));open(D+'L2c-nozimes.txt','w').write('\n'.join(oc));print('L2',len(o),'L2c',len(oc))
sys.path.insert(0,mktok.R+'tools');import lesson_i18n as LL
d=json.load(open(mktok.R+'lessons/i18n/mk.json'));N={i:d.get(LL.key(t),'') for i,t,_ in LL.order()}
def ctx(v):
    a,b=v[0].split(':');return (N.get(int(b),'') if a=='nod' else MK[a][int(b)-1])[:150]
g=collections.defaultdict(list)
for w,v in W.items():g[B[w.lower()][0]].append((w,v))
nav=[];atz=[];nm=0
for l,q in sorted(g.items()):
    from viltus import derigs
    r=dr(l);r=derigs(l,r) if r else r;v=[x for _,y in q for x in y];ws=sorted({w.lower() for w,_ in q});fr=sum(F[x] for x in ws);nm+=r is None
    inG=l in G or any(w in K for w in ws);h=[w for w,_ in q if not HS[w]]
    if r==[] or (r is None and not inG):
        nav.append(f"{l}\t{' '.join(ws)}\t×{len(v)}\tsubtitros {fr}\t{'NAV DRMJ' if r==[] else 'DRMJ nemeklēts'}\t{('Wikt: '+G[l][0][1]+' ['+G[l][0][2]+']')[:90] if l in G else 'ir Wikt formās' if inG else 'NAV Wikt'}{'' if not h else ' NAV Hunspell'}\t{' '.join(v[:6])}\t{ctx(v)}")
    elif r:
        u=[x['u'] for e in r for x in e['d']]
        if u and all(re.search('Разговор|Архаиз|Застар|Дијалект|Регион|Вулгар|Пејор|Жаргон|Некнижев',x) for x in u):atz.append(f"{l}\t{' '.join(ws)}\t×{len(v)}\tsubtitros {fr}\t{u[0]}: {r[0]['d'][0]['m'][:110]}\t{' '.join(v[:6])}\t{ctx(v)}")
    elif G.get(l) and all(x[2] for x in G[l]):atz.append(f"{l}\t{' '.join(ws)}\t×{len(v)}\tsubtitros {fr}\tWikt [{G[l][0][2]}] {G[l][0][1][:100]}\t{' '.join(v[:6])}\t{ctx(v)}")
open(D+'L3-nav.txt','w').write('\n'.join(nav));open(D+'L4-atzimes.txt','w').write('\n'.join(atz));print('L3',len(nav),'L4',len(atz),'pamatformas',len(g),'DRMJ nemeklētas',nm)
