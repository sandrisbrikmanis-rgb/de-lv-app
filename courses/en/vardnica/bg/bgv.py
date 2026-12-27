#!/usr/bin/env python3
"""bgv.py [--p] <vārdi> — viss par bulgāru vārdu: „Речко” (forma, birka, skaidrojums, sinonīmi; --p visas formas), Hunspell, Vikivārdnīcas, biežums.
bgv.py --en <angļu vārds>: PONS EN–DE un visi bulgāru tulkojumi avotos.  bgv.py --kur <regex>: kur kursā."""
import sys;from bgskan import *
a=sys.argv[1:]
if a and a[0]=='--kur':
    r=re.compile(a[1],re.I)
    for x in list(bgtok.cards())+list(bgtok.lessons()):
        if r.search(x[4].replace('_','')):print(f'{x[0]}:{x[1]} {x[2]} [{x[3]}] {x[4][:260]}')
    sys.exit()
if a and a[0]=='--en':
    for w in a[1:]:
        e=norm(w);print('=====',w)
        for x in PONS.get(e,[])[:6]:print('  PONS:',x[:600])
        print('  EN Vikiv. → BG:',', '.join(sorted(ENS.get(e,()))) or '-')
        rv=[k for k,v in KG.items() if any(re.search(r'(^|[;,] ?|to )'+re.escape(e)+r'\b',x[1].lower()) for x in v)]
        if rv:print('  EN Vikiv. BG šķirkļi ar šo nozīmi:',', '.join(rv[:25]))
        for c in('cs','pl','ru','de','fr'):
            B={t for cc,t in EX.get(e,()) if cc==c};S={(b,s) for b in B for s in X2S.get((c,b),())}
            if S:print(f'  caur {c}:','; '.join(f'{b}→{s}' for b,s in sorted(S)[:12]))
    sys.exit()
p='--p' in a;W_=[x for x in a if x!='--p'];HB=hunbad(W_)
for w in W_:
    print('=====',w);d=collections.OrderedDict()
    for l,t,ty,i in an(w):d.setdefault((l,ty,i),[]).append(t)
    if not d:
        k=[r[0] for r in DB.execute('select distinct w.name from k join w on w.id=k.base where k.form=?',(w.lower(),))]
        print('  Речко: NAV',('kļūdaina rakstība? → '+', '.join(k)) if k else '')
    for (l,ty,i),t in d.items():
        m,s,sr=rmean(i);h=H(l,900)
        print(f'  Речко: {l} ({ty}) [{"; ".join(x for x in t if x)[:120]}] =',(h or '(skaidrojuma nav)')[:900])
        if VID.get(l):print('     veida pāris:',', '.join(sorted(VID[l])[:6]))
        if p:print('     FORMAS',', '.join(f'{f}/{g}' for f,g in DB.execute('select form,tag from f where base=? and tag not like \'%накл%\'',(i,)))[:2500])
    print('  Hunspell bg_BG:','NAV' if w in HB else 'ir',' subtitros:',FQ.get(w.lower(),0))
    for q in dict.fromkeys([w.lower()]+[k[0].lower() for k in d]):
        i=info(q,1200)
        if i:print(f'  [{q}]',i)
