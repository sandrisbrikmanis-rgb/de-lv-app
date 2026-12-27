#!/usr/bin/env python3
"""huv.py <vārdi> — viss par ungāru vārdu: HuWN (ungāru skaidrojums, sinonīmi, angļu sasaiste), Hunspell (rakstība, morfoloģija), sešas Vikivārdnīcas, LibreOffice sinonīmi, biežums.  --p visas formas (kaikki, UniMorph).
huv.py --en <angļu vārds>: PONS EN–DE un visi ungāru tulkojumi avotos.  huv.py --kur <regex>: kur kursā."""
import sys;from huskan import *
a=sys.argv[1:]
if a and a[0]=='--kur':
    r=re.compile(a[1],re.I)
    for x in list(hutok.cards())+list(hutok.lessons()):
        if r.search(x[4].replace('_','')):print(f'{x[0]}:{x[1]} {x[2]} [{x[3]}] {x[4][:260]}')
    sys.exit()
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:600])
        print('  EN Vikiv. → HU:',', '.join(sorted(ENS.get(e,()))) or '-')
        for l,d,en,g in WN.execute('select distinct s.lits,s.d,s.en,s.gl from e join s on s.id=e.id where e.w=?',(e,)):print('  HuWN:',l,'=',d or '-','|',en[:60],'|',g[:110])
        rv=[r[0] for r in KA.execute('select distinct l from k where g like ? limit 400',('%'+e+'%',)) if any(re.search(r'(^|[;,] ?|to )'+re.escape(e)+r'\b',x[1].lower()) for x in KG(r[0]))]
        if rv:print('  EN Vikiv. HU šķirkļi ar šo nozīmi:',', '.join(rv[:25]))
        for c in('cs','pl','ru','de','fr'):
            B={t for cc,t in EX.get(e,()) if cc==c}|(PD.get(e,set()) if c=='de' else set());S={(b,s) for b in B for s in X2S.get((c,b),())}
            if S:print(f'  caur {c}:','; '.join(f'{b}→{s}' for b,s in sorted(S)[:14]))
    sys.exit()
TH={};cur=None
for s in open(D+'th_hu_HU_v2.dat',encoding='utf8',errors='replace'):
    s=s.rstrip('\n')
    if re.match(r'^[^|(-][^|]*\|\d+$',s):cur=s.split('|')[0].lower()
    elif cur:TH.setdefault(cur,[]).append(s)
p='--p' in a;W_=[x for x in a if x!='--p'];HB=hunbad(W_);O.preload(W_)
for w in W_:
    print('=====',w);print('  Hunspell hu_HU:','NAV' if w in HB else 'ir',' subtitros:',FQ.get(w.lower(),0),' | ','; '.join(dict.fromkeys(f"{x['lemma']}{' ('+x['comp']+')' if x['comp'] else ''} {O.name(x)}" for x in O.look(w)))[:300])
    L=list(dict.fromkeys([w,w.lower()]+[x[0] for x in an(w)[:3]]))
    for l in L:
        for r in wn(l):print(f'  HuWN [{l}]: {r[0]} = {r[1] or "(bez skaidrojuma)"} | EN: {r[2][:80] or "-"}')
        i=info(l,900)
        if i:print(f'  Vikiv. [{l}]',i)
        if TH.get(l.lower()):print('  LO sinonīmi:',' / '.join(TH[l.lower()])[:300])
        if p:
            f=[f'{x}/{t}' for x,t in KA.execute('select distinct w,t from f where l=? and t<>\'fo\'',(l,))]
            if f:print('  FORMAS',l,', '.join(f)[:2500])
