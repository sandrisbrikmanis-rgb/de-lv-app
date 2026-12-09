#!/usr/bin/env python3
"""4. posms: spāņu kursa vārdu glosas vienā izejas valodā.
Galīgais saraksts = work/out bez R3-SKIP un bez izlaistajiem R2-DUP (work/dup, keep≠1).
Glosa = vācu kursa glosa tajā pašā valodā (work/glosses.tsv, tools/dump_glosses.js),
ja lang/<l>/labojumi.tsv nav cita glosa.  Izvade: lang/<l>/vardi.tsv
Lietošana: python3 tools/build_lang.py lv"""
import csv, glob, os, sys, collections
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
lang = sys.argv[1] if len(sys.argv) > 1 else 'lv'
LVL = {'a1': 'A1', 'a2': 'A2', 'b1': 'B1', 'b2': 'B2', 'c1': 'C1', 'c2': 'C2'}
out = []
for p in sorted(glob.glob(f'{B}/work/out/es-*.tsv')):
    out += list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
dropped = set()
for p in sorted(glob.glob(f'{B}/work/dup/dup-*-out.tsv')):
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        if r['rule'] == 'R2-DUP' and r['keep'] != '1': dropped.add(r['id'])
COL = 'de_gl' if lang == 'de' else lang  # DE: vācu vārds ar artikulu
gl = {r['id']: r for r in csv.DictReader(open(f'{B}/work/glosses.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
fix = {}
fp = f'{B}/lang/{lang}/labojumi.tsv'
if os.path.exists(fp):
    for r in csv.DictReader(open(fp, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        fix[r['id']] = r
def es_full(r):
    es = [x.strip() for x in r['es'].split('•')]
    art = [x.strip() for x in r['es_article'].split('•')] if r['es_article'] else []
    if len(art) == len(es): es = [(a + ' ' + e).strip() for a, e in zip(art, es)]
    return ' • '.join(es)
rows, st = [], collections.Counter()
for r in out:
    if r['rule'] == 'R3-SKIP' or r['id'] in dropped: continue
    g = gl[r['id']][COL]
    if r['id'] in fix: g, src = fix[r['id']]['glosa'], 'LAB'
    else: src = 'DE'
    st[src] += 1
    rows.append([r['id'], LVL[r['id'].split(':')[0]], r['de'], es_full(r), g, src])
unknown = set(fix) - {x[0] for x in rows}
os.makedirs(f'{B}/lang/{lang}', exist_ok=True)
with open(f'{B}/lang/{lang}/vardi.tsv', 'w', encoding='utf-8') as f:
    f.write('id\tlevel\tde\tes\tglosa\tavots\n' + '\n'.join('\t'.join(x) for x in rows) + '\n')
print(f'{lang}: {len(rows)} vārdi', dict(st), 'labojumi bez vārda:', sorted(unknown))
# teikumi: sentences/sentences-es.tsv + tās pašas valodas teikums (work/sentences-glosses.tsv) + lang/<l>/teikumi-labojumi.tsv
sg = {r['idx']: r for r in csv.DictReader(open(f'{B}/work/sentences-glosses.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
sfix = {}
sp = f'{B}/lang/{lang}/teikumi-labojumi.tsv'
if os.path.exists(sp):
    for r in csv.DictReader(open(sp, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE): sfix[r['idx']] = r
srows, sst = [], collections.Counter()
for r in csv.DictReader(open(f'{B}/sentences/sentences-es.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    assert sg[r['idx']]['de'] == r['de'], r['idx']
    t, src = (sfix[r['idx']]['teikums'], 'LAB') if r['idx'] in sfix else (sg[r['idx']][lang], 'DE')
    sst[src] += 1
    srows.append([r['idx'], r['es'], t, src])
with open(f'{B}/lang/{lang}/teikumi.tsv', 'w', encoding='utf-8') as f:
    f.write('idx\tes\tteikums\tavots\n' + '\n'.join('\t'.join(x) for x in srows) + '\n')
print(f'{lang}: {len(srows)} teikumi', dict(sst))
