#!/usr/bin/env python3
"""Neizlemtie dublikāti starp partijām: python3 dup_groups.py IZVADE. Grupa = vienāds angļu vārds + vārdšķira."""
import glob,os,sys,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');L='a1 a2 b1 b2 c1 c2'.split()
rows={};lv={}
for f in glob.glob(R+'/work/out/en-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]: x=l.rstrip('\n').split('\t');rows[x[0]]=x
for f in glob.glob(R+'/work/in/en-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]: x=l.split('\t');lv[x[0]]=x[5]
k=lambda i:(L.index(i[:2]),int(i[3:]))
by=collections.defaultdict(list)
for i,x in rows.items():
    if x[7] in('DUP','R3-SKIP'): continue
    for w in x[2].split(' • '): by[(w.lower(),x[6])].append(i)
seen=set();G=[]
for w,v in by.items():
    v=sorted(set(v),key=k)
    if len(v)<2 or all(rows[i][7]=='HOM' for i in v): continue
    one=[i for i in v if ' • ' not in rows[i][2]]
    same=collections.Counter(rows[i][2] for i in v)
    G.append((w,v,'PILNS' if len(one)>1 or max(same.values())>1 else 'DAĻĒJS'))
G.sort(key=lambda g:g[2]!='PILNS')
with open(sys.argv[1],'w',encoding='utf-8') as o:
    for (w,p),v,t in G: o.write(f"## {w} [{p}] {t}\n"+''.join(f"{i} | {rows[i][1]} | {lv[i]} | {rows[i][2]} | {rows[i][7]} | {rows[i][9]}\n" for i in v))
print(len(G),sum(g[2]=='PILNS' for g in G),sum(len(g[1]) for g in G))
