from sqan import *;from paradigma import gen
import lem as LM
W=json.load(open(D+'W.json'));P=collections.defaultdict(list)
for w,v in W.items():P[N(w)]+=v
SL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(sqtok.R+'cards/tulk/sq/*.txt')}
def ctx(v):
    v=[x for x in v if x[:3]!='nod']
    if not v:return ''
    a,b=v[0].split(':');return SL[a][int(b)-1][:150]
o=[]
VB={}
for w,h in sorted(H.items()):
    if h[0] not in('Vikiv. formas','UniMorph','fjalorthi pāradrese','likums') or w not in L:continue
    if any(k=='locīšana' for k in LM.M.get(w,{}).values()):continue
    ok=False
    for l in L[w]:
        r=dr(l)
        if r and any(w in gen(r['v'],e) or w in gen(l,e) for e in r['e']):ok=True;break
    if not ok:o.append(f"{w}\t→ {'/'.join(L[w][:3])}\t{h[0]}\t×{len(P[w])}\t{' '.join(P[w][:6])}\t{ctx(P[w])}")
open(D+'L6-dzimte-varianti.txt','w').write('\n'.join(o));print(len(o));print('\n'.join(x[:190] for x in o))
