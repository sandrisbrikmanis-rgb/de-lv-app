#!/usr/bin/env python3
"""citas.py <vārdi> — meklē vārdu lietotāja vārdnīcās (EN/ES/IT/PL/TR/GR/IS/LV–DE, abos virzienos). Tikai pārbaudei."""
import json,sys,re
D='/home/claude/w/dati-vardnicas/'
def rows():
    for c in 'en'.split():
        R=json.load(open(f'{D}{c}-de.json'))['RAW']
        for k,v in R.items():
            v=json.loads(v) if isinstance(v,str) else v
            for r in v:yield (c.upper()+'→DE' if k!='de' else 'DE→'+c.upper()),r[1].replace('|',''),r[3]
A=list(rows())
for w in sys.argv[1:]:
    print('=====',w);q=re.compile(r'(^|, )'+re.escape(w)+r'[¹²³⁴1-4]?($|,| \()',re.I)
    for l,h,t in A:
        if q.search(h):print(f'{l} {h}: {t[:260]}')
