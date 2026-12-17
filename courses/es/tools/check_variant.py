#!/usr/bin/env python3
"""Pārbauda varianta slāni courses/es/variants/<v>/ pret spāņu kursu.
Lietošana: python3 courses/es/tools/check_variant.py [mx]   (izejas kods 1, ja ir kļūdas)
Palaiž pēc katra labojuma lang/lv/vardi.tsv `es` kolonnā, sentences-es.tsv vai varianta failos.
Pareizrakstība (nav obligāta): pip install spylls; Hunspell es_MX.dic/.aff mapē $MX_HUNSPELL (noklusējums /home/claude/cache/mx)."""
import csv, os, re, sys
ES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
V = sys.argv[1] if len(sys.argv) > 1 else 'mx'
D = os.path.join(ES, 'variants', V)
VEIDI, DROSIBA = {'M', 'P', 'R'}, {'A', 'B'}
err, warn = [], []
def tsv(p): return list(csv.DictReader(open(p, encoding='utf8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
def check(rows, key, base, name):
    seen = set()
    for r in rows:
        k = r[key]; w = f'{name} {k}'
        if k in seen: err.append(f'{w}: atkārtojas')
        seen.add(k)
        if k not in base: err.append(f'{w}: kursā nav tāda numura'); continue
        if r['es'] != base[k]: err.append(f"{w}: kursā tagad „{base[k]}”, variantā „{r['es']}” — variants jāpārskata")
        if not r['mx'].strip() or r['mx'] == r['es']: err.append(f'{w}: tukšs vai tāds pats kā Spānijas vārds')
        if r['mx'] != r['mx'].strip() or '  ' in r['mx']: err.append(f'{w}: liekas atstarpes')
        if r['veids'] not in VEIDI or r['drosiba'] not in DROSIBA or not r['avots'].strip(): err.append(f'{w}: veids, drošība vai avots')
vardi, teik = tsv(os.path.join(D, 'vardi.tsv')), tsv(os.path.join(D, 'teikumi.tsv'))
check(vardi, 'id', {r['id']: r['es'] for r in tsv(os.path.join(ES, 'lang', 'lv', 'vardi.tsv'))}, 'vārds')
check(teik, 'idx', {r['idx']: r['es'] for r in tsv(os.path.join(ES, 'sentences', 'sentences-es.tsv'))}, 'teikums')
for r in vardi:
    a = r['mx'].split(' • ')
    if len(a) > 2: err.append(f"vārds {r['id']}: vairāk par 2 vārdiem (R1)")
    if len(set(a)) < len(a): err.append(f"vārds {r['id']}: divreiz viens vārds")
    if re.search(r'[()]', r['mx']): err.append(f"vārds {r['id']}: iekavas")
for r in vardi + teik:
    if re.search(r'\b(vosotr[oa]s|vuestr[oa]s?)\b', r['mx'], re.I): err.append(f"{r.get('id') or r.get('idx')}: vosotros/vuestro")
try:
    from spylls.hunspell import Dictionary
    H = Dictionary.from_files(os.path.join(os.environ.get('MX_HUNSPELL', '/home/claude/cache/mx'), 'es_MX'))
    for r in vardi + teik:
        for t in re.findall(r"[^\W\d_]+", r['mx']):
            if not (H.lookup(t) or H.lookup(t.lower())): warn.append(f"{r.get('id') or r.get('idx')}: „{t}” nav es_MX vārdnīcā")
except Exception as e: print('Pareizrakstība izlaista:', e)
print(f'{V}: {len(vardi)} vārdi, {len(teik)} teikumi; kļūdas {len(err)}, brīdinājumi {len(warn)}')
for x in err: print('E', x)
for x in warn: print('W', x)
sys.exit(1 if err else 0)
