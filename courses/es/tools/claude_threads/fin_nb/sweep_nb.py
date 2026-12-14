#!/usr/bin/env python3
"""sweep_nb.py k-NN … — kails spāņu de/se/que aiz norvēģu prievārda pirms pieturzīmes lasās kā norvēģu vārds
(„Altid med de.”, „forbindes med de:”) → „med preposisjonen de”, „med pronomenet se”, „med konjunksjonen que”.
Tikai explanation/tip/important/comparison.meaning (ne piemēros). Akcenti nemainās (spāņu vārds paliek tekstā)."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
TERM = {'de': 'preposisjonen de', 'se': 'pronomenet se', 'que': 'konjunksjonen que', 'en': 'preposisjonen en', 'a': 'preposisjonen a'}
RX = re.compile(r'(?<![^\W\d_])([Mm]ed|[Ee]tter|[Ff]ør|[Uu]ten|[Aa]v|[Ff]ra|[Tt]il|[Ii]kke|[Ee]nn|[Oo]g|[Ee]ller) (de|se|que)(?=[.:,;)]|$| —)')
n = 0
def fix(t):
    global n
    def r(m):
        global n
        n += 1; return f'{m.group(1)} {TERM[m.group(2)]}'
    return RX.sub(r, t)
for f in sys.argv[1:]:
    p = f'{ES}/cards/nb/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        for k in ('explanation', 'tip', 'important'):
            c[k] = [fix(x) for x in c[k]]
        for x in c['comparison']:
            x['meaning'] = fix(x['meaning'])
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('spāņu de/se/que ar terminu:', n)
