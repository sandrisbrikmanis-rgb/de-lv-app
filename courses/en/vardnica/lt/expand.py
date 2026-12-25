"""Hunspell lt pilna izvēršana pret kursa formām: forma → [(celms, karogs, priedēklis)] ; darb. v. formas → nenoteiksme."""
import re,json,collections
SF=collections.defaultdict(list);PF=collections.defaultdict(list)
for l in open('/home/claude/cache/lt/lt_LT.aff'):
    p=l.split()
    if len(p)>=5 and p[0] in('SFX','PFX'):
        (SF if p[0]=='SFX' else PF)[p[1]].append(('' if p[2]=='0' else p[2],'' if p[3]=='0' else p[3].split('/')[0],p[4]))
SR={f:[(s,a,re.compile(('' if c=='.' else c)+'$')) for s,a,c in r] for f,r in SF.items()}
PR={f:[(a,re.compile('^'+('' if c=='.' else c))) for s,a,c in r] for f,r in PF.items()}
D=[l.strip().partition('/') for l in open('/home/claude/cache/lt/lt_LT.dic').read().split('\n')[1:] if l.strip()]
W=json.load(open('lt/W.json'));LW={w.lower() for w in W}
AP=sorted({a for r in PR.values() for a,_ in r},key=len)
need=collections.defaultdict(set)
for w in LW:
    need[w].add('')
    for a in AP:
        if w.startswith(a) and len(w)>len(a)+1:need[w[len(a):]].add(a)
R=collections.defaultdict(set)
for w,_,f in D:
    pf=[(a,c,x) for x in f if x in PR for a,c in PR[x]]
    def ok(b,fl):
        if b in need:
            for a in need[b]:
                if a=='':R[b].add((w,fl,'',''))
                else:
                    for q,c,x in pf:
                        if q==a and c.search(b):R[a+b].add((w,fl,a,x))
    lw=w.lower();ok(lw,'')
    for x in f:
        for s,a,c in SR.get(x,()):
            if lw.endswith(s) and c.search(lw):ok((lw[:len(lw)-len(s)] if s else lw)+a,x)
json.dump({k:sorted(v) for k,v in R.items()},open('lt/R.json','w'),ensure_ascii=False)
# divas priedēkļu kārtas nav vajadzīgas: ne+pri u.c. ir PFX rindās
nav=[w for w in LW if w not in R];print(len(LW),'atrastas',len(LW)-len(nav),'nav',len(nav))
F={w:f for w,_,f in D}
inf={}
HL={x.lower() for x in json.load(open('lt/blkz.json'))}
T=[w for w,f in F.items() if w.endswith('ti') and set(f)&set('TRS')] + [w for w,f in F.items() if w.endswith('tis') and 'R' in f]
by=collections.defaultdict(list)
for t in T:by[t[:2]].append(t)
low=lambda f:set(x for x in f if x.islower())
import gzip
KV=collections.defaultdict(set)
import unicodedata
na=lambda s:unicodedata.normalize('NFC',''.join(c for c in unicodedata.normalize('NFD',s) if c not in '\u0300\u0301\u0303'))
for l in gzip.open('src/ltk.jsonl.gz','rt'):
    d=json.loads(l)
    if d['pos']!='verb':continue
    a=(d.get('head_templates') or [{}])
    for h in a:
        for k in('1','2','3','4','5'):
            v=na(str(h.get('args',{}).get(k,'')))
            if v and v!=d['word']:KV[v].add(d['word'])
def pfl(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y:break
        n+=1
    return n
for w,f in F.items():
    if not set(f)&set('EOPY') and not ('R' in f and not w.endswith(('ti','tis'))) :continue
    k=[t for t in KV.get(w,()) if t in F]
    if k:inf[w]=sorted(k,key=lambda x:x not in HL)[0];continue
    c=[(pfl(w,t)*2+(3 if low(F[t])==low(f) else -len(low(F[t])^low(f))*.5)-abs(len(t)-len(w)-1.5)*.7+(2.5 if t in HL else 0),t) for t in by.get(w[:2],[])]
    if c:inf[w]=max(c)[1]
json.dump(inf,open('lt/inf.json','w'),ensure_ascii=False)
import random;random.seed(3)
print([(w,inf[w]) for w in random.sample(sorted(inf),60)])
C=collections.Counter()
for w,v in W.items():
    if w.lower() not in R:C[w.lower()]+=len(v)
open('lt/nav0.txt','w').write('\n'.join(f'{w}\t{n}' for w,n in C.most_common()));print([w for w,_ in C.most_common(400)])
