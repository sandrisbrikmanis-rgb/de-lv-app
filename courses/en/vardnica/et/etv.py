#!/usr/bin/env python3
"""etv.py [--p] <vārdi vai "divu vārdu izteiciens"> — viss par igauņu vārdu: Sõnaveeb (kešā), Vabamorf, Vikivārdnīca (palīgs)"""
import sys;from etan import *
import subprocess
for w in [a for a in sys.argv[1:] if a!='--p']:
    print('=====',w);ls=[w] if ' ' in w else list(dict.fromkeys(([w] if w in SV else [])+lem(w)))
    for l in ls[:4]:
        e=ent(l)
        if e:
            print(f"SÕNAVEEB {l} ({', '.join(e['pos'])}{' '+','.join(e['reg0']) if e['reg0'] else ''}){'' if e.get('eki') else ' TIKAI terminu bāzēs'}")
            for m in e['m']:print('  ',m['nr'],('['+','.join(m['reg'])+']') if m['reg'] else '',' '.join(m['d'])[:260],('{en: '+', '.join(m['en'])+'}') if m['en'] else '',('sin.: '+', '.join(m['syn'][:8])) if m['syn'] else '',('REKCIJA: '+'; '.join(m['rek'])) if m['rek'] else '',('piem.: '+' / '.join(m['ex'][:2])[:220]) if m['ex'] else '')
            for h in e['h']:
                if len(e['h'])>1:print('   homonīms',h[2],h[3],'–',h[4][:150])
            for t in e['term'][:2]:print('   termini',t[0],':',t[1][:160])
            if e.get('selg'):print('   EKI:',e['selg'][:500])
        elif l in SV:print('SÕNAVEEB',l,'NAV',SV[l].get('nav',''))
        else:print('SÕNAVEEB',l,'(nav meklēts; ieraksti kt/et/vajag.txt)')
        g=KG.get(l.lower())
        if g:print('   Viki:','; '.join(f'{p}: {x[:70]}' for p,x in g[:4]))
    if ' ' not in w:print('VABAMORF',subprocess.run(['python3','/home/claude/w/et_ord.py']+(['--p'] if '--p' in sys.argv else [])+[w],capture_output=True,text=True).stdout.strip()[:1500])
