#!/usr/bin/env python3
"""sweep_da.py k-NN … — kails spāņu de/se/que aiz dāņu prievārda pirms pieturzīmes lasās kā dāņu vārds
(„Altid med de.”, „forbindes med de:”) → „med præpositionen de”, „med pronomenet se”, „med konjunktionen que”.
Tikai explanation/tip/important/comparison.meaning (ne piemēros). Akcenti nemainās (spāņu vārds paliek tekstā)."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
TERM = {'de': 'præpositionen de', 'se': 'pronomenet se', 'que': 'konjunktionen que', 'en': 'præpositionen en', 'a': 'præpositionen a'}
RX = re.compile(r'(?<![^\W\d_])([Mm]ed|[Ee]fter|[Ff]ør|[Uu]den|[Aa]f) (de|se|que)(?=[.:,;)]|$| —)')
n = 0
def fix(t):
    global n
    def r(m):
        global n
        n += 1; return f'{m.group(1)} {TERM[m.group(2)]}'
    return RX.sub(r, t)
for f in sys.argv[1:]:
    p = f'{ES}/cards/da/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        for k in ('explanation', 'tip', 'important'):
            c[k] = [fix(x) for x in c[k]]
        for x in c['comparison']:
            x['meaning'] = fix(x['meaning'])
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('spāņu de/se/que ar terminu:', n)
