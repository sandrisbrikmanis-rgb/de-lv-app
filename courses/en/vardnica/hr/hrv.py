#!/usr/bin/env python3
"""srv.py [--p] <vārdi> — viss par serbu vārdu: SNK datubāze (forma, dzimte; --p paradigma), Hunspell, WordNet, Vikivārdnīcas (EN CS DE PL RU FR), sinonīmi, biežums, kur kursā.
srv.py --en <angļu vārds>: PONS EN–DE un visi serbu tulkojumi avotos."""
import sys;from hrskan import *
from subprocess import run
a=sys.argv[1:]
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:600])
        print('  EN Vikiv. → SR/SH (hr, bs atzīmēti):',', '.join(sorted({t+('' if c in('sr','sh') else '['+c+']') for c,t in ENS.get(e,())})) or '-')
        for c in('cs','pl','ru','de','fr'):
            B={t for cc,t in EX.get(e,()) if cc==c};S={(b,s) for b in B for s in X2S.get((c,b),())}
            if S:print(f'  caur {c}:','; '.join(f'{b}→{s}' for b,s in sorted(S)[:12]))
    sys.exit()
p='--p' in a
W_=[x for x in a if x!='--p'];HB=hunbad(W_)
for w in W_:
    print('=====',w);A=an(w);d=collections.defaultdict(list)
    for l,t,q in A:d[l].append(t)
    print('  hrLex:',' ; '.join(f'{l} ({" ".join(sorted(set(t)))[:120]}) biežums hr/hr {ratio(l)}' for l,t in d.items()) or 'NAV')
    x=H(w)
    for q in dict.fromkeys([w]+list(d)):
        x=H(q,700)
        if x is not None:print(f'  HJP [{q}]:',x or 'NAV')
        else:print(f'  HJP [{q}]: nav kešā, meklē ar hjp.py')
    print('  Hunspell hr_HR:','NAV' if w in HB else 'ir',' subtitros:',FQ.get(w.lower(),0))
    for q in dict.fromkeys([w.lower()]+[l.lower() for l in d]):
        i=info(q,1500)
        if i:print(f'  [{q}]',i)
    if p:
        for l in d or {w}:print('  FORMAS',l,' '.join(f'{f}/{t}' for f,t in DB.execute('select distinct forma,msd from h where lemma=?',(l,)))[:2500])
