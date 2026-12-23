#!/usr/bin/env python3
"""Iestrādā labojumu failus: python3 apply_changes.py LABOJUMI.txt [US.txt] — id|en|tips|likums|kartīte|piezīme ; US: id|us|veids|avots vai id|-"""
import sys,os,glob
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work');ch={}
for l in open(sys.argv[1],encoding='utf-8'):
    if l.strip():
        i=l.split('|')[0]
        if i in ch and ch[i]!=l.rstrip('\n'): print('KONFLIKTS',ch[i],'<>',l.strip())
        ch.setdefault(i,l.rstrip('\n'))
part={}
for f in glob.glob(R+'/in/en-*.tsv'):
    for l in open(f,encoding='utf-8'): part[l.split('\t')[0]]=os.path.basename(f)[3:-4]
n=0
for f in glob.glob(R+'/dec/en-*.txt'):
    L=open(f,encoding='utf-8').read().rstrip('\n').split('\n');o=[]
    for l in L:
        i=l.split('|')[0]
        if i in ch: n+=ch[i]!=l; l=ch.pop(i)
        o.append(l)
    open(f,'w',encoding='utf-8').write('\n'.join(o)+'\n')
print('mainīti',n,'nezināmi',list(ch))
if len(sys.argv)>2:
    us={l.split('|')[0]:l.rstrip('\n') for l in open(sys.argv[2],encoding='utf-8') if l.strip()}
    for p in set(part.values()):
        f=f'{R}/dec/us-{p}.txt';L=[l for l in (open(f,encoding='utf-8').read().split('\n') if os.path.exists(f) else []) if l]
        L=[l for l in L if l.split('|')[0] not in us]+[v for k,v in us.items() if part[k]==p and v.split('|')[1]!='-']
        L.sort(key=lambda l:int(l.split('|')[0][3:]));open(f,'w',encoding='utf-8').write('\n'.join(L)+('\n' if L else ''))
