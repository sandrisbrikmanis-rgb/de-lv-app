#!/usr/bin/env python3
"""dav.py [--p] <vārdi>: COR (Dansk Sprognævn, RO 5.1: rakstība, dzimte, formas), COR.EXT (DSL), dāņu skaidrojumi (COR.SEM + DanNet), Vikivārdnīcas, biežums. --p visas formas.
dav.py --en <angļu vārds>: PONS EN–DE un dāņu tulkojumi avotos."""
from dask import *
a=sys.argv[1:]
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:700])
        print('  EN Vikiv. → DA:',', '.join(sorted(ENS.get(e,()))) or '-')
        for i,g in KA.execute('select distinct s.id,s.gl from e join s on s.id=e.id where e.w=?',(e,)):
            l=[x[0] for x in KA.execute('select w from l where id=?',(i,))]
            if l:print('  WordNet→DA:',', '.join(l),'|',g[:110])
    sys.exit()
p='--p' in a
NM={'N':'norma (RO 5.1)','K':'ģenitīvs, automātiski','E':'tikai COR.EXT (DSL)','U':'automātiska forma (salīdzināmā pakāpe)'}
for w in [x for x in a if x!='--p']:
    A=an(w);print('=====',w,'| biežums subt.',FQ.get(w.lower(),0))
    seen={}
    for l,k,g,n,s,d,i in A:seen.setdefault((l,k,d,n),[]).append(g.split('.',1)[-1])
    for (l,k,d,n),g in seen.items():print(f'  COR: {l} ({k}{" "+d if d else ""}) {NM[n]}: '+'; '.join(g[:5]))
    if not A:
        z=dalas(w);print('  COR: NAV'+(' — salikteņa daļas: '+' + '.join(z) if z else ''))
    for l in list(dict.fromkeys([x[0] for x in A][:12] or [w])):
        if p:
            for i in dict.fromkeys(x[6] for x in A if x[0]==l):print('   formas',i,'; '.join(f'{f} ({g})' for f,g,n in KC.execute('select form,gr,norm from f where id=?',(i,)) if n in 'NEU' and 'gen' not in g))
        t=dn(l,1100,1)
        if t:print(f'  Skaidrojums [{l}]:',t)
        x=info(l,500)
        if x:print(f'  Vikiv. [{l}]:',x)
        for _,g in wn(l)[:4]:print('  WordNet [',l,']:',g[:110])
