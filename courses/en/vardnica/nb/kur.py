#!/usr/bin/env python3
"""kur.py '<regex>' […]: ātrā meklēšana kursā (bez vārdnīcu ielādes)"""
import sys,re,nbtok
X=list(nbtok.cards())+list(nbtok.lessons())
for a in sys.argv[1:]:
    r=re.compile(a,re.I);print('####',a)
    for x in X:
        t=re.sub(r'\*[^*]*\*','§',x[4]).replace('_','')
        if r.search(t):print(f'{x[0]}:{x[1]} {x[2]} [{x[3][:22]}] {t[:230]}')
