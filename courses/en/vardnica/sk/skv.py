#!/usr/bin/env python3
"""skv.py [--p] <vārdi> — viss par slovāku vārdu: SNK datubāze (forma, dzimte; --p paradigma), Hunspell, WordNet, Vikivārdnīcas (EN CS DE PL RU FR), sinonīmi, biežums, kur kursā.
skv.py --en <angļu vārds>: PONS EN–DE un visi slovāku tulkojumi avotos."""
import sys;from skan import *
from subprocess import run
a=sys.argv[1:]
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:600])
        print('  EN Vikiv. → SK:',', '.join(sorted({t for c,t in EX.get(e,()) if c=='sk'})) or '-')
        print('  WordNet → SK:','; '.join(sorted({k+' = '+g[:70] for k,v in WNs.items() for E_,g in v if e in E_})[:12]) or '-')
        for c in('cs','pl','ru','de','fr'):
            B={t for cc,t in EX.get(e,()) if cc==c};S={(b,s) for b in B for s in X2S.get((c,b),())}
            if S:print(f'  caur {c}:','; '.join(f'{b}→{s}' for b,s in sorted(S)[:12]))
    sys.exit()
p='--p' in a
for w in [x for x in a if x!='--p']:
    print('=====',w);A=an(w)
    d=collections.defaultdict(list)
    for l,t,z in A:d[('*' if z else '')+l].append(t)
    print('  SNK:',' ; '.join(f'{l} ({" ".join(sorted(set(t)))[:120]})' for l,t in d.items()) or 'NAV')
    print('  Hunspell:','NAV' if run(['hunspell','-d',D+'sk_SK','-l','-i','utf-8'],input=w,capture_output=True,text=True).stdout.strip() else 'ir',' subtitros:',FQ.get(w.lower(),0))
    for q in dict.fromkeys([w.lower()]+[l.lower()+s for l in d for l in [l.lstrip('*')] for s in ('',' sa',' si')]):
        i=info(q,1500)
        if i:print(f'  [{q}]',i)
    if p:
        for l in {l for l,_,_ in A} or {w}:print('  FORMAS',l,' '.join(f'{f}/{t}' for f,t in DB.execute('select distinct forma,tag from m where lemma in (?,?)',(l,'*'+l)))[:2500])
