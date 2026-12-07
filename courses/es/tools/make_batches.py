#!/usr/bin/env python3
"""Sagatavo ievades partijas spāņu atbilsmēm.
Lietošana: node courses/es/tools/load.js . > /dev/null  (izveido /home/claude/es/base.tsv)
           python3 courses/es/tools/make_batches.py BASE.tsv OUTDIR
Grupas: ieraksti ar vienādu pirmo esošās ES glosas vārdu (dublikātu kandidāti) vienā partijā."""
import csv, sys, re, collections, os
base, outdir = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(base, encoding='utf-8'), delimiter='\t'))
LV = {'A1':1,'A2':2,'B1':3,'B2':4,'C1':5,'C2':6}
def key(s):
    s = s.split('•')[0].strip().lower()
    s = re.sub(r'^(el|la|los|las|un|una|unos|unas) ', '', s)
    return s
groups = collections.defaultdict(list)
for r in rows: groups[key(r['es'])].append(r)
dup = {k:v for k,v in groups.items() if len(v) > 1}
gid = {}
for n,(k,v) in enumerate(sorted(dup.items(), key=lambda kv:(min(LV[x['level']] for x in kv[1]), kv[0])), 1):
    for r in v: gid[r['id']] = f'G{n:04d}'
COLS = ['id','de','art','plural','level','lv','en','es_old','grp']
def emit(rs):
    return [[r['id'],r['de'],r['art'],r['plural'],r['level'],r['lv'],r['en'],r['es'],gid.get(r['id'],'')] for r in rs]
# A: dublikātu grupas (grupa nekad netiek sadalīta), B: pārējie
A, cur = [], []
for k,v in sorted(dup.items(), key=lambda kv:(min(LV[x['level']] for x in kv[1]), kv[0])):
    if cur and len(cur) + len(v) > 480: A.append(cur); cur = []
    cur += emit(sorted(v, key=lambda x:(LV[x['level']], x['id'])))
if cur: A.append(cur)
rest = [r for r in rows if r['id'] not in gid]
rest.sort(key=lambda x:(LV[x['level']], int(x['id'].split(':')[1]) if x['id'].split(':')[0]==x['level'].lower() else 0))
B = [emit(rest[i:i+480]) for i in range(0, len(rest), 480)]
os.makedirs(outdir, exist_ok=True)
n = 0
# secība: vispirms A1/A2 smagās dublikātu partijas mijās ar B, lai pirmās partijas būtu zemākie līmeņi
for b in [x for pair in zip(A + [None]*(len(B)-len(A)), B) for x in pair if x] + A[len(B):]:
    n += 1
    with open(f'{outdir}/es-{n:02d}.tsv','w',encoding='utf-8',newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, escapechar='\\')
        w.writerow(COLS); w.writerows(b)
print('dup groups', len(dup), 'rows in groups', sum(len(v) for v in dup.values()), 'A', len(A), 'B', len(B), 'batches', n)
