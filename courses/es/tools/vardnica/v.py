#!/usr/bin/env python3
"""v.py <l> <vārdi>: rakstība (B lietotāja bibliotēkā pārbaudīts, K pārbaudītajā angļu kursā, H Hunspell/Voikko, F locījumu tabula), pamatformas, skaidrojumi
v.py <l> --es <spāņu vārds>: spāņu vārda nozīmes (angliski) un tulkojumi valodā <l> avotos
v.py <l> --kur '<regex>': kur nodarbībās un lapās; v.py <l> --r <nr> …: rinda ar kaimiņiem un vietu
v.py <l> --kart '<regex>': kā to raksta spāņu kursa kartītēs, vārdos, teikumos un angļu kursā"""
import sys;from pam import *
l=sys.argv[1];a=sys.argv[2:];R=lambda:json.load(open(D+l+'/rindas.json'))
if a[0]=='--es':
    V=Val(l)
    for e in a[1:]:
        print('=====',e);[print('  ',x[:200]) for x in es_en(e)[:8]]
        c=collections.Counter(t for k in en_keys(e) for t in V.en2l(k));print('   →',', '.join(f'{t} ({n})' for t,n in c.most_common(30)) or '-')
elif a[0]=='--kur':
    for q in a[1:]:
        c=re.compile(q,re.I);print('####',q)
        for r in R():
            if c.search(r[6]):print(r[0],r[2],r[3],'|',r[4][:90],'|',r[5][:120],'|',r[6][:240])
elif a[0]=='--r':
    X=R()
    for q in a[1:]:
        q=int(q)
        for r in X[max(0,q-4):q+3]:print('>>' if r[0]==q else '  ',r[0],r[2],r[3],'|',r[4],'|',r[5],'|',r[6])
        print('  vietas:',[os.path.basename(f) for f,_ in M.files() if json.dumps(X[q-1][5],ensure_ascii=False)[1:-1] in open(f).read()])
elif a[0]=='--kart':
    c=re.compile(a[1],re.I);n=0
    for p in sorted(glob.glob(ES+f'cards/nozimes/tulk/{l}/k*.txt'))+[ES+f'lang/{l}/vardi.tsv',ES+f'lang/{l}/teikumi.tsv']+sorted(glob.glob(EN+f'cards/tulk/{l}/k*.txt')):
        for s in open(p):
            if c.search(s) and n<60:print(('ES ' if 'courses/es' in p else 'EN ')+os.path.basename(p),s.strip()[:230]);n+=1
else:
    V=Val(l)
    for w in a:print('=====',w,'| avoti:',V.rakst(w) or 'NAV NEVIENĀ','| pamatformas:',', '.join(V.lem(w)[:6]));print('  ',V.sk(w,500) or '(skaidrojuma nav)');[print('   bibliotēkā:',('pārbaudīts' if x[0] else 'NEAPSTIPRINĀTS'),x[1],x[4],x[3]) for x in V.lib.get(V.low(w),())[:4]]
