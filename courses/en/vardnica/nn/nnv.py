#!/usr/bin/env python3
"""nnv.py [--f] <vārdi>: Nynorskordboka (norma, dzimte, skaidrojumi; --f visi locījumi), Bokmålsordboka (ja nynorskā nav), Vikivārdnīca (palīgs). Kešs + tīkls."""
import sys;sys.path.insert(0,'/home/claude/w')
import json,os
from nnf import get,fu,slim
import nnan as N
A=sys.argv[1:];full='--f' in A;C='/home/claude/w/nn/vk/';os.makedirs(C,exist_ok=True)
def art(d,i):
    a=(N._AR if d=='nn' else N._BM).get(str(i));p=f'{C}{d}{i}.json'
    if a:return a
    if os.path.exists(p):return json.load(open(p))
    a=slim(get(f'https://ord.uib.no/{d}/article/{i}.json'));json.dump(a,open(p,'w'));return a
def f(d,w):
    k=(N.FO if d=='nn' else N.FB).get(w.lower())
    return k if k is not None else ((get(fu(d)(w)) or {}).get('articles',{}).get(d,[]))
for w in [a for a in A if a!='--f']:
    print('=====',w);r=f('nn',w)
    if not r:print('  NYNORSKORDBOKA: NAV');
    for d,I in(('nn',r),('bm',[] if r else f('bm',w))):
        for i in I[:7]:
            a=art(d,i);P=N.prep(a)
            print(f"  {'NN' if d=='nn' else 'BOKMÅL'} {i} "+' / '.join(dict.fromkeys(f"{l} {t.lower()} {g}"+(f' (norma līdz {to})' if to else '') for l,t,g,F,to,_ in P)))
            if full:
                for l,t,g,F,to,_ in P:print('     ',l,g,', '.join(f"{x}[{' '.join(q)}]" for x,q in F))
            print('     '+' | '.join(N.defs(a))[:1100 if len(I)<3 else 600])
    for p,g,z in N.KG.get(w.lower(),[])[:7]:print(f'  Vikiv. {p}: {g[:120]} {z}')
