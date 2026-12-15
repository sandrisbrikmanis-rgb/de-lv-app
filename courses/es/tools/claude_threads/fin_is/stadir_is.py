#!/usr/bin/env python3
"""stadir_is.py k-NN … — IS vietvārdi vienādi: Valensía aiz prievārda → Valensíu; Barselónu → Barselóna (UZDEVUMS382 p. 13). Maina tikai islandiešu laukus."""
import json, re, sys
E = '/home/claude/de-lv-app/courses/es/cards/is/'; n = 0
P = re.compile(r'(?<![^\W\d_])((?:[Íí]|[Tt]il|[Ff]rá|[Vv]ið|[Uu]m|[Ff]yrir|[Hh]já|[Nn]álægt|[Áá] milli [^\W\d_]+ og) )Valensía(?![^\W\d_])')
def f(t):
    global n
    u = P.sub(r'\1Valensíu', t).replace('Barselónu', 'Barselóna'); n += u != t; return u
for k in sys.argv[1:]:
    D = json.load(open(E + k + '.json', encoding='utf-8'))
    for c in D:
        for s in ('explanation', 'tip', 'important'): c[s] = [f(t) for t in c[s]]
        for e in c['examples']: e['lv'] = f(e['lv'])
        for x in c['comparison']:
            a, b = x['example'].split(' – ', 1); x['example'] = a + ' – ' + f(b); x['meaning'] = f(x['meaning'])
    json.dump(D, open(E + k + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('vietvārdi laboti', n)
