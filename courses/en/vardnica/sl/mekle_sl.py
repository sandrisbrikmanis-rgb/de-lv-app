#!/usr/bin/env python3
"""mekle_sl.py <vārdi> — meklē vardi.tsv (pamatforma vai jebkura forma) un parbauditie.tsv. Ja vārda te nav: python3 fran.py <vārds> (Fran.si, vajag tīklu; vispirms fran.py indekss)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
R=[l.rstrip('\n').split('\t') for l in open(D+'vardi.tsv',encoding='utf-8')][1:]
P=[l.rstrip('\n').split('\t') for l in open(D+'parbauditie.tsv',encoding='utf-8')][1:]
for w in sys.argv[1:]:
    q=w.lower();print('=====',w);n=0
    for r in R:
        if r[0].lower()==q or q in [f.lower() for f in r[3].split(', ')]:
            n+=1;print(f'  {r[0]} ({r[1]}{", "+r[2] if r[2] else ""}) = {r[4] or "—"} | {r[5]} | {r[8]}: {r[9]}\n     {r[6]}')
    for p in P:
        if q in (p[0]+' '+p[4]).lower().split():print('  SPRIEDUMS',p[3],':',p[0],'→',p[4],'|',p[5])
    if not n:print('  nav vardi.tsv')
