#!/usr/bin/env python3
"""fiv.py [--p] <vārdi>: KTS (Kielitoimiston sanakirja: nozīmes, stils, piemēri, rekcija), Voikko (rakstība, forma), Vikivārdnīcas, FinnWordNet, biežums. --p locījumi. Vārdu, kura vēl nav kešā, sameklē KTS (1 s pauze).
fiv.py --en <angļu vārds>: PONS EN–DE un somu tulkojumi avotos.  fiv.py --kur '<regex>': kur kursā."""
from fiskan import *
a=sys.argv[1:]
if a and a[0]=='--kur':
    r=re.compile(a[1],re.I)
    for x in list(fitok.cards())+list(fitok.lessons()):
        if r.search(x[4].replace('_','')):print(f'{x[0]}:{x[1]} {x[2]} [{x[3]}] {x[4][:260]}')
    sys.exit()
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:600])
        print('  EN Vikiv. → FI:',', '.join(sorted(ENS.get(e,()))) or '-')
        for i,g in KA.execute('select distinct s.id,s.gl from e join s on s.id=e.id where e.w=?',(e,)):print('  FinnWordNet:',', '.join(x[0] for x in KA.execute('select w from l where id=?',(i,))),'|',g[:110])
    sys.exit()
p='--p' in a
for w in [x for x in a if x!='--p']:
    A=an(w);print('=====',w,'| Voikko:','; '.join(f'{x[0]} {x[1]} {x[2]}'+(f" ({'+'.join(x[3])})" if len(x[3])>1 else '') for x in A[:3]) or 'NAV','| biežums',FQ.get(w.lower(),0))
    print('  Kotus sanalista:',kotus(w) or '; '.join(filter(None,(x[0]+' '+(kotus(x[0]) or 'NAV') for x in A[:2]))) or 'NAV',' Joukahainen:',','.join(JK[w.lower()]) if w.lower() in JK else '-')
    for l in list(dict.fromkeys([w]+[x[0] for x in A[:2]])):
        r=kts.isi(l);r=[e for e in r if e[0].strip('-').lower()==l.strip('-').lower()]
        if not r:print(f'  KTS [{l}] '+('NAV' if kesa(l) else 'NAV MEKLĒTS (KTS atteica ar 429, vairs nejautā; tas NENOZĪMĒ, ka vārda nav)'))
        for h,N,F in r:
            for nr,k,d,P in N:
                if d or P:print(f'  KTS [{h}] {nr} {k} | {d} | '+' ¦ '.join(P)[:260])
            if p:print('   ','; '.join(f"{k.replace('Taivutus ','')} {v}" for k,v in F.items()))
        i=info(l,700)
        if i:print(f'  Vikiv. [{l}]',i)
        for _,g in wn(l)[:4]:print('  FinnWordNet:',g[:120])
