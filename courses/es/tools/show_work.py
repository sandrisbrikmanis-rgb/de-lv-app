#!/usr/bin/env python3
"""Kompakta darba faila daļa pārskatīšanai: python3 tools/show_work.py work_<l>.tsv 0 200"""
import csv, sys
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
a, b = int(sys.argv[2]), int(sys.argv[3])
for i, r in enumerate(R[a:b], a):
    n = r['note'][:70]
    print(f"{i}|{r['id']}|{r['es']}|G:{r['glosa']}|EN:{r['en']}|P:{r['prev']}|{r['rule']}{'|' + n if n else ''}")
