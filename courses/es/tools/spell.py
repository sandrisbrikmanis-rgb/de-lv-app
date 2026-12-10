#!/usr/bin/env python3
"""Hunspell pārbaude ar spylls (pip install --break-system-packages spylls).
Vārdnīca: curl raw.githubusercontent.com/LibreOffice/dictionaries/master/<dir>/<xx_YY>.{dic,aff} → /home/claude/cache/<l>/
Lietošana: python3 tools/spell.py /home/claude/cache/pt/pt_PT fails.tsv [kolonna=2]  — izdrukā rindas ar nepazītiem vārdiem.
Pazīstamas problēmas: hu_HU REP regex avarē (apiet ar re.escape); vārdi ar defisi pārbauda pa daļām."""
import re, sys
from spylls.hunspell import Dictionary
D = Dictionary.from_files(sys.argv[1])
col = int(sys.argv[3]) - 1 if len(sys.argv) > 3 else 1
def bad(t):
    o = []
    for w in re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*", t):
        if D.lookup(w): continue
        if '-' in w and all(D.lookup(x) for x in w.split('-') if x): continue
        o.append(w)
    return o
for line in open(sys.argv[2], encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if len(p) > col:
        b = bad(p[col])
        if b: print(p[0], '|', p[col], '|', b)
