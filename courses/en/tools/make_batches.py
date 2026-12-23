#!/usr/bin/env python3
"""Ievades partijas angļu kursam, pa līmeņiem (zemākais vispirms), lai vārds paliek zemākajā līmenī.
node courses/es/tools/load.js . BASE.tsv ; python3 courses/en/tools/make_batches.py BASE.tsv
Kolonnas: id de art plural level lv en_old. Izvade work/in/en-<līmenis>[-NN].tsv, ne vairāk kā 450 rindas."""
import csv,sys,os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work','in'); os.makedirs(W,exist_ok=True)
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8')][1:]
for L in ('A1','A2','B1','B2','C1','C2'):
    rs=[r for r in rows if r[4]==L]
    size=len(rs) if L=='A1' else 450
    parts=[rs[i:i+size] for i in range(0,len(rs),size)]
    for n,p in enumerate(parts,1):
        f=f'en-{L.lower()}'+('' if len(parts)==1 else f'-{n:02d}')
        with open(f'{W}/{f}.tsv','w',encoding='utf-8') as o:
            o.write('id\tde\tart\tplural\tlevel\tlv\ten_old\n')
            for r in p: o.write('\t'.join(r[:7])+'\n')
        print(f,len(p))
