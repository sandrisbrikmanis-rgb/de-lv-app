#!/usr/bin/env python3
"""verify_nb.py cN [l] — pēc apply_review: vai visi review_cN.tsv labojumi tiešām ir kartītēs (cards/<l>, noklusēti nb)."""
import json, glob, re, sys
tag = sys.argv[1]; L = sys.argv[2] if len(sys.argv) > 2 else 'nb'; C = {}
for f in glob.glob(f'/home/claude/de-lv-app/courses/es/cards/{L}/k-*.json'):
    for c in json.load(open(f, encoding='utf-8')): C[c['id']] = c
def get(c, field):
    a, i, b = re.match(r'(\w+)(?:\[(\d+)\])?(?:\.(\w+))?', field).groups()
    v = c[a]
    if i is not None: v = v[int(i)]
    if b: v = v[b]
    return v
bad = 0
for line in open(f'/home/claude/w/review_{tag}.tsv', encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if len(p) < 4 or p[0] not in C: continue
    try: t = get(C[p[0]], p[1])
    except Exception as e: print('LAUKS?', p[0], p[1], e); bad += 1; continue
    if p[3] not in t or (p[2] not in p[3] and p[2] in t): print('NAV IEVIESTS', p[0], p[1], '|', p[2], '→', p[3]); bad += 1
print('neieviesti', bad)
