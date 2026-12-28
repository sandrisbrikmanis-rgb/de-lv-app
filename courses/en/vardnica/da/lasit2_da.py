import re,glob,os,subprocess
from saraksti_da import SR,TG,rd
import saraksti_da as Z, collections
import json
TK=json.load(open('da/tisas.json')) if os.path.exists('da/tisas.json') else []
P=[(f,n,[(x,y)],'') for f,n,x,y in TK if f!='nod']
SL=rd(TG)
for f,n,r,w in P:
    b=SL[f][n-1]
    for x,y in r:b=b.replace(x,y,1)
    assert b!=SL[f][n-1],(f,n);SL[f][n-1]=b
ec=[];xs=[]
for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
    en='';cnt=collections.Counter()
    for i,s in enumerate(Q,1):
        if s[:2]=='@ ':en,_,h=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter();xs.append(f'## {en} | {h}\n')
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;a=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0] in 'EC':
                p=a[2:].split(' = ');e=p[0] if s[0]=='E' else p[0]+' = '+(p[2].split(' – ')[0] if len(p)>2 else '')
                ec.append(f'{b}:{i} {s[0]} [{en}] {e} → {s[2:]}\n')
            else:xs.append(f'{b}:{i} {s[0]} {s[2:]}\n')
def w(n,L):
    k=1;b=[];z=0
    for s in L:
        l=len(s.encode())
        if z+l>21500:open(f'da/lasit2/{n}{k:02d}.txt','w').write(''.join(b));k+=1;b=[];z=0
        b.append(s);z+=l
    open(f'da/lasit2/{n}{k:02d}.txt','w').write(''.join(b));print(n,k,len(L))
w('ec',ec);w('x',xs)

import datok
L=[f"{i} | {en} | {lv} | {da}\n" for _,i,_,en,da,lv in datok.lessons()]
for f,n,x,y in TK:
    if f=='nod':
        assert x in L[[int(q.split(' | ')[0]) for q in L].index(n)]
        k=[int(q.split(' | ')[0]) for q in L].index(n);L[k]=L[k].replace(x,y,1)
def w2(L):
    k=1;b=[];z=0
    for s in L:
        l=len(s.encode())
        if z+l>21500:open(f'da/nod2/n{k:02d}.txt','w').write(''.join(b));k+=1;b=[];z=0
        b.append(s);z+=l
    open(f'da/nod2/n{k:02d}.txt','w').write(''.join(b));print('nod',k)
w2(L)
