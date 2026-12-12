#!/usr/bin/env python3
"""prep_scan_gr.py k-NN … — grieķu prievārds tieši pirms latīņu (spāņu) vārda bez artikula/vārda starpā
(„με ser”, „σε estar”, „για yo”, „από hacer”). Izdrukā fails, id, lauks, fragments."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
PREP = r'(?:σε|σ’|με|για|από|απ’|χωρίς|μετά|πριν|ως|προς|κατά|αντί|παρά|μέχρι|σαν|ούτε|εκτός)'
LAT = r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ¿¡]'
def fields(c):
    yield 'translation', c['translation']
    for k in ('explanation', 'tip', 'important'):
        for i, t in enumerate(c[k]): yield f'{k}[{i}]', t
    for i, e in enumerate(c['examples']): yield f'examples[{i}].lv', e['lv']
    for i, x in enumerate(c['comparison']):
        yield f'comparison[{i}].meaning', x['meaning']
        yield f'comparison[{i}].example', x['example'].split(' – ', 1)[-1]
n = 0
for f in sys.argv[1:]:
    for c in json.load(open(f'{ES}/cards/gr/{f}.json', encoding='utf-8')):
        for k, t in fields(c):
            for m in re.finditer(r'(?<![^\W\d_])(' + PREP + r')\s+[«“]?(' + LAT + r'[^\s,.;:»”)]*)', t, flags=re.I):
                w = m.group(2).strip('¿¡')
                if len(w) <= 2 or w.endswith('-') or w.startswith('-'): continue  # burti, zilbes („με zc”, „με h-”)
                n += 1; print(f'{f}\t{c["id"]}\t{k}\t…{t[max(0,m.start()-30):m.end()+30]}…')
print('kopā', n, file=sys.stderr)
