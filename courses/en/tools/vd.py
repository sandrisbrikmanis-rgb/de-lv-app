#!/usr/bin/env python3
"""Lietotāja digitalizētās vārdnīcas (bez tīkla).
vd.py <es|it|gr|pl|tr|en|is> <vārds> ...      pilns šķirklis abos virzienos (galvas vārds)
vd.py <l> -t "<teksts>"                        teksts jebkur šķirklī (vārdkopas, abi virzieni)
vd.py ru <lpp> [<lpp> ...]                     krievu-vācu foto faila ceļš datorā pēc lappuses"""
import sys,json,re,unicodedata,os
D=os.path.dirname(os.path.abspath(__file__)); l,*a=sys.argv[1:]
n=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn' or c=='\u0306').replace('|','').replace('·','').replace('*','').strip()
if l=='ru':
    m=json.load(open(D+'/ru-lpp.json'))
    for p in a: print(p,'~/Desktop/X - Orbiglot/Foto vardnicas/Krievu - Vacu/'+m[p])
    sys.exit()
R=[]
if l=='is':
    for f in('RAW','ISDE_RAW'): R+=[(f,x) for x in open(f'{D}/is-{f}.txt',encoding='utf-8').read().split('\n')]
    H=lambda x:re.split(r'[\t|,;:(\[]| - | – ',x)[0]
else:
    for f in sorted(os.listdir(D)):
        if f.startswith(l+'-RAW-'):
            for x in json.load(open(f'{D}/{f}')): R.append((f[len(l)+5:-5],' | '.join(map(str,x))))
    H=lambda x:x.split(' | ')[1]
t=a and a[0]=='-t'
for w in a[1:] if t else a:
    print('==',w); k=0; W=n(w)
    for d,x in R:
        if (W in n(x)) if t else re.match(re.escape(W)+r'($|[ ,<(\[-])',re.sub(r'^(der|die|das) ','',n(H(x)))):
            k+=1
            if k>12: print('  … vēl ir'); break
            if t and len(x)>500:
                i=n(x).find(W); x=x[:60]+' … '+x[max(0,i-120):i+200]
            print(f'  [{d}]',x[:1500])
    if not k: print('  nav')
