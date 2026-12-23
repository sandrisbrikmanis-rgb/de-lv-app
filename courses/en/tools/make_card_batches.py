"""Kartīšu darba partijas no work/daudznozimju-vardi.tsv (vispirms svarīgums 1)."""
import json
P=[c['en'] for c in json.load(open('cards/lv/paraugs.json'))]
R=[l.rstrip('\n').split('\t') for l in open('work/daudznozimju-vardi.tsv')][1:]
pons={}
for n in range(1,7):
    for l in open(f'/home/claude/w/poly-{n}.txt'):
        a=l.rstrip('\n').split(' || ');pons[a[0]]=a[1:]
k=1
for s,z in(('1',48),('2',48)):
    X=[r for r in R if r[3]==s and r[0] not in P]
    for i in range(0,len(X),z):
        with open(f'cards/darbs/k-{k:02}.txt','w') as f:
            for w,m,l,_,note,ids in X[i:i+z]:
                a=pons.get(w,['',''])
                f.write(f"## {w} | {ids.split()[0]} | {l}\nNOZĪMES: {m}\nPIEZĪME: {note}\nKURSĀ: {a[0]}\nPONS: {' || '.join(a[1:])}\n\n")
        print(k,s,len(X[i:i+z]),end='; ');k+=1
