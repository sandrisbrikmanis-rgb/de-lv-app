#!/usr/bin/env python3
"""4. posms: darba fails glosu pārskatīšanai pa vienai vienā izejas valodā.
Iekļauj: visu jau pabeigto valodu labojumu id (lang/*/labojumi.tsv) ∪ visas R3-EXPR/R2-SYN.
Kolonnas: id, de, es, glosa (šī valoda), en, lv, prev (iepriekšējās pabeigtās valodas gala glosa), rule, nlab, pos, note.
Lietošana: python3 tools/work_file.py <l> [prev_l] > /home/claude/w/work_<l>.tsv
Pirms tam: node tools/dump_glosses.js && python3 tools/build_lang.py <l>"""
import csv, glob, os, sys, collections
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
Q = dict(delimiter='\t', quoting=csv.QUOTE_NONE)
l = sys.argv[1]; prev = sys.argv[2] if len(sys.argv) > 2 else 'en'
out = {}
for p in sorted(glob.glob(f'{B}/work/out/es-*.tsv')):
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'): out[r['id']] = r
U = collections.defaultdict(set)
for p in glob.glob(f'{B}/lang/*/labojumi.tsv'):
    lg = p.split('/')[-2]
    if lg == l: continue
    for r in csv.DictReader(open(p, encoding='utf-8'), **Q): U[r['id']].add(lg)
V = {x: {r['id']: r for r in csv.DictReader(open(f'{B}/lang/{x}/vardi.tsv', encoding='utf-8'), **Q)} for x in {l, 'en', 'lv', prev}}
w = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, escapechar='\\')
w.writerow(['id', 'de', 'es', 'glosa', 'en', 'lv', 'prev', 'rule', 'nlab', 'pos', 'note'])
n = 0
for i, r in V[l].items():
    o = out[i]
    if i in U or o['rule'] in ('R3-EXPR', 'R2-SYN'):
        w.writerow([i, r['de'], r['es'], r['glosa'], V['en'][i]['glosa'], V['lv'][i]['glosa'], V[prev][i]['glosa'], o['rule'], len(U.get(i, ())), o['pos'], o['note']]); n += 1
print(f'{l}: darba failā {n} vārdi (valodas ar labojumiem: {len({g for s in U.values() for g in s})})', file=sys.stderr)
