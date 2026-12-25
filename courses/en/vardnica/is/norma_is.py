"""BÍN normas atzīmes: forma, kurai VISI lasījumi ir ar einkunn>1 / birting V / málsnið (RONG, VILLA, URE ...)."""
from isan import *
from islenska import Bin
B=Bin();W=json.load(open(D+'W.json'));o=[];C=collections.Counter()
S={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(istok.R+'cards/tulk/is/*.txt')}
for w in sorted(W):
    r=[]
    for c in dict.fromkeys([w,w.lower()]):
        r+=[m for m in B.lookup_ksnid(c)[1] if m.bmynd.lower()==w.lower()]
    r=[m for m in r if '-' not in m.ord]
    if not r:continue
    ok=[m for m in r if m.einkunn in(0,1) and m.beinkunn in(0,1) and not m.malsnid and not m.bmalsnid and m.birting=='K']
    if ok:continue
    z={(m.ord,m.ofl,m.einkunn,m.malsnid,m.birting,m.beinkunn,m.bmalsnid,m.malfraedi) for m in r};v=W[w];a,b=v[0].split(':')
    for x in z:C[x[2:7]]+=1
    o.append(f"{w}\t×{len(v)}\t{sorted(z)[:3]}\t{' '.join(v[:5])}\t{S[a][int(b)-1][:150] if a in S else 'nod'}")
open(D+'L4b-norma.txt','w').write('\n'.join(o));print(len(o),C)
