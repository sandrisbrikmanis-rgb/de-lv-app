#!/usr/bin/env python3
"""bin.py [--f] <vārdi>: BÍN (rakstība, vārdšķira, dzimte, norma, --f visi locījumi) + lietotāja IS–DE/DE–IS + Vikivārdnīca + subtitru biežums."""
import sys;sys.path.insert(0,'/home/claude/w')
from isan import *
from islenska import Bin
B=Bin();F={}
for s in open('/home/claude/w/src/is_full.txt'):
    p=s.split()
    if len(p)==2:F[p[0].lower()]=int(p[1])
A=sys.argv[1:];full='--f' in A
for w in [a for a in A if a!='--f']:
    print('=====',w,'| subtitri',F.get(w.lower(),0));T={}
    for c in dict.fromkeys([w,w.lower()]):
        for m in B.lookup_ksnid(c)[1]:T.setdefault((m.ord,m.ofl,m.bin_id,m.einkunn,m.malfraedi,m.malsnid,m.millivisun),[]).append(m.mark)
    if not T:print('  BÍN: NAV')
    for (o,f,i,e,g,ms,mv),t in list(T.items())[:7]:
        z=('MINĒJUMS (saliktenis, BÍN šķirkļa NAV) ' if '-' in o and '-' not in w else '')+(f'BÍN atzīme {e} ({g}) ' if e not in(0,1) else '')+(ms+' ' if ms else '')
        if mv:z+='pareizi/arī → '+', '.join({x.ord for x in B.lookup_id(mv)})
        print(f"  BÍN {o} {f}: {', '.join(sorted(set(t)))[:110]} {z}")
        if full and i:print('    ',' '.join(f'{x.mark}={x.bmynd}' for x in B.lookup_id(i))[:2500])
    for l in dict.fromkeys(x.lower() for x in lem(w)+[w]):
        if ID.get(l):print(f"  IS→DE {l}: {' ; '.join(ID[l])[:300]}")
        if IDr.get(l):print(f"  DE→IS {l} ← {', '.join(dict.fromkeys(IDr[l]))[:300]}")
        if KG.get(l):print(f"  Vikiv. {l}: "+' / '.join(g[1][:90]+(f'[{g[2]}]' if g[2] else '') for g in KG[l][:7]))
