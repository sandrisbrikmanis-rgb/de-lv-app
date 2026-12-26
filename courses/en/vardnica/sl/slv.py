#!/usr/bin/env python3
"""slv.py [--p] <vārdi> — viss par slovēņu vārdu: SSKJ² un Slovenski pravopis (Fran, kešā), Sloleks (locījumi), Vikivārdnīca (palīgs)"""
import sys,subprocess;from slan import *
import saraksti_sl as Z;Z.subidx()
for w in [a for a in sys.argv[1:] if a!='--p']:
    print('=====',w)
    ls=list(dict.fromkeys([w.lower()]+(lem(w) if ' ' not in w else [])))
    for l in ls[:5]:
        e=ent(l);q=ent(l.lower(),'134')
        for h,t in (e or [])[:6]:print('  SSKJ²:',t[:900])
        if l.lower() in Z.SUB:print(f'  SSKJ² (pie „{Z.SUB[l.lower()][0]}”):',Z.SUB[l.lower()][1][:300])
        for h,t in (q or [])[:3]:print('  PRAVOPIS:',t[:300])
        if not e and not q and l.lower() not in Z.SUB:print('  ',l,'nav SSKJ² kešā;' if e is None else ' SSKJ² nav;','Fran vārdnīcas (bez diakritikas):',', '.join(x[:22] for x in irs(l)[:8]) or 'nekur')
        if KG.get(l.lower()):print('  Viki:','; '.join(f'{p}: {x[:70]}' for p,x in KG[l.lower()][:4]))
        print('  biežums subtitros:',FQ.get(l.lower(),0))
    if ' ' not in w:print('  SLOLEKS',subprocess.run(['python3','/home/claude/w/sloleks.py']+(['--p'] if '--p' in sys.argv else [])+[w],capture_output=True,text=True).stdout.strip()[:1500])
