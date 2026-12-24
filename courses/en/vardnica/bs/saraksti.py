import json,re,sys,os,urllib.parse,glob,collections
sys.path.insert(0,'..');import bstok
B=json.load(open('best.json'));X=json.load(open('lex.json'));K=json.load(open('kf.json'));W=json.load(open('W.json'));G=json.load(open('kg.json'));F=json.load(open('freq.json'));HS=json.load(open('hs.json'))
def hj(w):
    p='../hjp-cache/'+urllib.parse.quote(w,safe='')+'.json';return json.load(open(p)) if os.path.exists(p) else None
def lem(w):
    l=w.lower();return {l}|{k.split('|')[0] for k in X.get(l,{})}|set(K.get(l,[]))
def df(w):
    o=[]
    for l in dict.fromkeys(B.get(w) or [w.lower()]):
        r=hj(l)
        if r:
            r=[e for e in r if not(e['h'].startswith('hȏd') and l!='hod')] or r
            o.append(f"HJP {l}: "+' ‖ '.join(e['d'][:170] for e in r[:3]))
        else:o.append(f"{l}: "+('NAV HJP' if r==[] else 'nemeklēts')+('; Wikt: '+' / '.join((g[1]+(' ['+g[2]+']' if g[2] else ''))[:70] for g in G.get(l,[])[:3]) if l in G else ''))
    return ' ; '.join(o)
LV={}
for f in sorted(glob.glob(bstok.R+'cards/txt/*.txt')):
    for s in open(f):
        if s[:2]=='@ ':
            p=s[2:].rstrip('\n').split(' | ');LV[(f.split('/')[-1][:-4],p[0].strip())]=' | '.join(p[1:])
# 1
rows=json.load(open('mean.json'));seen=set();o=[]
for f,n,en,m,ws in rows:
    if (en,m) in seen:continue
    seen.add((en,m));o.append(f"{f}:{n}\t{en}\t{m}\tLV: {LV.get((f,en),'')[:110]}\t{' ; '.join(df(w) for w in ws[:4])[:480]}")
open('L1-virsraksti.txt','w').write('\n'.join(o));print('L1',len(o))
# 2 violetie ārpus virsraksta
o=[];cur=None;HL=set();ln=collections.defaultdict(list);heads={}
for f,n,t,en,h in bstok.cards():
    if t=='@':
        HL=set().union(*[lem(w) for w in bstok.WR.findall(re.sub(r'\([^)]*\)','',h))] or [set()]);H=h
        if not f.startswith('us'):heads[en]=(HL,h)
        elif en in heads:HL=HL|heads[en][0]
    elif t=='E':
        for v in re.findall(r'_([^_]+)_',h):
            ws=[w for w in bstok.WR.findall(v) if w.lower() not in('se','si','je','su','sam','će','ću')]
            if ws and not any(lem(w)&HL for w in ws):o.append(f'{f}:{n}\t{en}\t{H}\tVIOLETS: {v}\t{h}')
src={}
open('L2-violetie.txt','w').write('\n'.join(o));print('L2',len(o))
# 3 vārdi bez HJP / ar atzīmi
lines={}
for f in glob.glob(bstok.R+'cards/tulk/bs/*.txt'):lines[f.split('/')[-1][:-4]]=open(f).read().split('\n')
sys.path.insert(0,bstok.R+'tools');import lesson_i18n as L
d=json.load(open(bstok.R+'lessons/i18n/bs.json'));N={i:d.get(L.key(t),'') for i,t,_ in L.order()}
def ctx(v):
    a,b=v[0].split(':');return (N.get(int(b),'') if a=='nod' else lines[a][int(b)-1])[:150]
g=collections.defaultdict(list)
for w,v in W.items():
    for l in B[w] or [w.lower()]:g[l].append((w,v))
nav=[];atz=[]
for l,q in sorted(g.items()):
    r=hj(l);v=[x for _,y in q for x in y];ws=' '.join(sorted({w.lower() for w,_ in q}))
    fr=sum(F['bs'][1].get(x,0) for x in ws.split())
    if not r:nav.append(f"{l}\t{ws}\t×{len(v)}\tbs-frekv {fr}\t{'Wikt: '+(G[l][0][1]+' ['+G[l][0][2]+']')[:90] if l in G else 'nav Wikt'}{'' if r==[] else ' (HJP nemeklēts)'}\t{' '.join(v[:6])}\t{ctx(v)}")
    else:
        ds=[re.sub(r'^\s*1\. ?','',e['d']).strip() for e in r]
        if all(re.match(r'(a\. )?(razg|reg|zast|žarg|arh|ekspr|pejor|vulg|pov|neol|jez\. knjiž|knjiš|rij|dijal|srp|v\. |\( ?\+ srp)',x) for x in ds if x) and any(ds):
            atz.append(f"{l}\t{ws}\t×{len(v)}\tbs-frekv {fr}\t{ds[0][:130]}\t{' '.join(v[:6])}\t{ctx(v)}")
open('L3-nav.txt','w').write('\n'.join(nav));open('L4-atzimes.txt','w').write('\n'.join(atz));print('L3',len(nav),'L4',len(atz))
