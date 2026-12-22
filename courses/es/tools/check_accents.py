#!/usr/bin/env python3
"""Krāsu akcentu pārbaude visās 32 valodās un Meksikas slānī: python3 courses/es/tools/check_accents.py
E: akcents nav tekstā kā vesels vārds; sadaļu skaits neatbilst; piemērā ir zilais, bet nav violetā (izņemot none).
Meksika: variants/mx/akcenti-es.json (spāņu piemēri un salīdzinājuma vārdi, visām valodām kopīgi) un
variants/mx/akcenti/<l>.json (explanation, tip, important, comparison — tikai laukiem, kas ir teksti/<l>.json)."""
import csv, glob, json, os, re, collections
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MX = os.path.join(R, 'variants/mx')
J = lambda p: json.load(open(p, encoding='utf8'))
has = lambda t, x: re.search(r'(?<![^\W\d_])' + re.escape(t) + r'(?![^\W\d_])', x) is not None
err = []; cnt = collections.Counter()
def terms(w, d, x):
    for col, ts in d.items():
        if col == 'none': continue
        if col not in ('blue', 'purple', 'green'): err.append(f'{w}: krāsa {col}'); continue
        for t in ts:
            cnt[col] += 1
            if not (t in x if not t[:1].isalpha() or not t[-1:].isalpha() else has(t, x)): err.append(f'{w}: „{t}” nav tekstā: {x[:90]}')
def lists(w, a, b):
    if len(a) != len(b): err.append(f'{w}: {len(a)} akcenti, {len(b)} teksti')
    for k, (d, x) in enumerate(zip(a, b)): terms(f'{w}[{k}]', d, x)
langs = sorted(os.path.basename(d) for d in glob.glob(os.path.join(R, 'cards', '??')))
for l in langs:
    for f in sorted(glob.glob(os.path.join(R, 'cards', l, 'k-??.json'))):
        for c in J(f):
            w = f"{l} {c['id']}"; s = c.get('sectionAccents')
            if not s: err.append(w + ': nav sectionAccents'); continue
            for k in ('explanation', 'tip', 'important'): lists(f'{w} {k}', s[k], c[k])
            if len(s['examples']) != len(c['examples']) or len(s['comparison']) != len(c['comparison']): err.append(w + ': skaits')
            for k, (a, e) in enumerate(zip(s['examples'], c['examples'])):
                terms(f'{w} e{k} es', a.get('es', {}), e['es']); terms(f'{w} e{k} lv', a.get('lv', {}), e['lv'])
                if a.get('es', {}).get('blue') and not (a.get('lv', {}).get('purple') or a.get('lv', {}).get('none')): err.append(f'{w} e{k}: nav violetā')
            for k, (a, e) in enumerate(zip(s['comparison'], c['comparison'])):
                terms(f'{w} c{k} word', a.get('word', {}), e['word']); terms(f'{w} c{k} meaning', a.get('meaning', {}), e['meaning'])
K = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(MX, 'kartites.tsv'), encoding='utf8'), delimiter='\t'): K[r['id']][r['lauks']] = r['mx']
for i, d in J(os.path.join(MX, 'akcenti-es.json')).items():
    for k, a in d.get('examples', {}).items(): terms(f'mx {i} e{k}', a, K[i]['e' + k])
    for k, a in d.get('comparison', {}).items(): terms(f'mx {i} w{k}', a, K[i]['w' + k])
for l in langs:
    t, a = J(os.path.join(MX, f'teksti/{l}.json')), J(os.path.join(MX, f'akcenti/{l}.json'))
    if set(t) != set(a): err.append(f'mx {l}: kartītes atšķiras')
    for i in t:
        if set(t[i]) != set(a[i]): err.append(f'mx {l} {i}: lauki')
        for k in ('explanation', 'tip', 'important'):
            if k in t[i]: lists(f'mx {l} {i} {k}', a[i][k], t[i][k])
        for n, x in t[i].get('comparison', {}).items():
            if 'meaning' in x: terms(f'mx {l} {i} c{n}', a[i]['comparison'][n]['meaning'], x['meaning'])
for e in err[:60]: print('E', e)
print('valodas', len(langs), dict(cnt), 'kļūdas', len(err))
