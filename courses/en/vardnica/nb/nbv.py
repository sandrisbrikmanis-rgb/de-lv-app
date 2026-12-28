#!/usr/bin/env python3
"""nbv.py [--p] <vārdi>: Norsk ordbank bokmål (Språkrådet/UiB: norma, dzimte, formas), Bokmålsordboka skaidrojumi (kešs), Vikivārdnīcas, biežums; atzīmes DA (ir dāņu COR) / NN (ir Nynorskordboka). --p visas formas.
nbv.py --en <angļu vārds>: PONS EN–DE un norvēģu tulkojumi avotos."""
from nbsk import *
a=sys.argv[1:]
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:700])
        print('  EN Vikiv. → NB:',', '.join(sorted(ENS.get(e,()))) or '-')
        for i,g in KA.execute('select distinct s.id,s.gl from e join s on s.id=e.id where e.w=?',(e,)):
            l=[x[0] for x in KA.execute('select w from l where id=?',(i,))]
            if l:print('  WordNet→NB:',', '.join(l),'|',g[:110])
    sys.exit()
p='--p' in a
NM={'N':'norma','K':'ģenitīvs'}
for w in [x for x in a if x!='--p']:
    A=an(w);print('=====',w,'| biežums subt.',FQ.get(w.lower(),0),'| šķirklis Bokmålsordboka' if bob(w) else '| ir DA vārdnīcā' if dansk(w) and not A else '','| Nynorskordboka' if nyn(w) and not A else '')
    seen={}
    for l,k,g,n,s,d,i in A:seen.setdefault((l,k,d,n),[]).append(g.split('.',1)[-1])
    for (l,k,d,n),g in seen.items():print(f'  Ordbank: {l} ({k}{" "+d if d else ""}) {NM[n]}: '+'; '.join(g[:5]))
    if not A:
        z=dalas(w);print('  Ordbank: NAV'+(' — salikteņa daļas: '+' + '.join(z) if z else ''))
    for l in list(dict.fromkeys(x.lower() for x in [x[0] for x in A][:12] or [w])):
        if p:
            for i in dict.fromkeys(x[6] for x in A if x[0]==l):print('   formas',i,'; '.join(f'{f} ({g})' for f,g,n in KC.execute('select form,gr,norm from f where id=?',(i,)) if 1))
        t=dn(l,1100,1)
        if t:print(f'  Skaidrojums [{l}]:',t)
        x=info(l,500)
        if x:print(f'  Vikiv. [{l}]:',x)
        for _,g in wn(l)[:4]:print('  WordNet [',l,']:',g[:110])
