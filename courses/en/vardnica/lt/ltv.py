#!/usr/bin/env python3
"""ltv.py [--f] <vārdi>: DLKŽ skaidrojums (ja sameklēts), BLKŽ virsraksts ir/nav, Hunspell formas (--f = paradigma), Vikivārdnīca (palīgs)."""
import sys;sys.path.insert(0,'/home/claude/w')
import ltan as N, lt_ord as O
full='--f' in sys.argv
for w in [a for a in sys.argv[1:] if a!='--f']:
    print('=====',w);l=N.lem(w);print('  pamatforma:',', '.join(l[:4]),'| BLKŽ virsraksti:',', '.join(N.inb(w)[:5]) or 'NAV')
    for h in dict.fromkeys([w]+N.inb(w)[:3]+l[:3]+[b for h in N.inb(w)[:2]+l[:2] for b in N.base(h)]):
        if h in N.SK_:print('  DLKŽ',N.SK_[h][:1500].replace('\n',' '))
    print('  Hunspell',O.show(w,full)[:900 if not full else 2500])
    for h in dict.fromkeys([w.lower()]+[x.lower() for x in l[:3]]):
        for p,g,z in N.KG.get(h,[])[:7]:print(f'  Vikiv. {h} {p}: {g[:120]} {z}')
