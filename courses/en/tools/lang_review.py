#!/usr/bin/env python3
"""Lapas 2. palīgam: python3 lang_review.py <l> <mape> <daļas> — visas gala rindas, labotās atzīmētas."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang_sheet import *
l,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); D=f'{E}/lang/'
G={r['id']:r for r in rd(f'{W}/glosses.tsv')}; F={r['id']:r for r in rd(f'{D}{l}/labojumi.tsv')}; S={r['id']:r['nozime'] for r in rd(f'{D}nozimes-en.tsv')}
LV={r['id']:r['glosa'] for r in rd(f'{D}lv/vardi.tsv')}; US={r['id']:r['us'] for r in rd(f'{E}/variants/us/vardi.tsv') if r['veids']!='R'}; P={r['id']:r['pos'] for r in words()}
col='de_gl' if l=='de' else l; L=[]
for r in rd(f'{D}{l}/vardi.tsv'):
    i=r['id']; f=[i,r['en']+(f' (US {US[i]})' if i in US else ''),P[i],G[i]['de_gl'],r['glosa']]
    if i in F: f.append(f"*LABOTS (bija: {G[i][col]}; {F[i]['iemesls'][:80]})")
    if i in S: f.append('NOZĪME: '+S[i])
    if l!='lv': f.append('LV: '+LV[i])
    L.append('|'.join(f))
s=-(-len(L)//n); os.makedirs(o,exist_ok=True)
for k in range(n): open(f'{o}/p-{k+1:02d}.txt','w').write('\n'.join(L[k*s:(k+1)*s])+'\n')
print(l,len(L),sum(map(len,L))//1024,'KB')
