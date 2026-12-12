#!/usr/bin/env python3
"""paattyy.py k-NN … — „päättyy -a” → „päättyy a-kirjaimeen”, „päättyy -ción” → „päättyy päätteeseen -ción”; „vaikka päättyy” → „vaikka se päättyy”."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'; n = 0
def fix(t):
    global n
    def r(m):
        global n; n += 1
        e = m.group(2)
        return f'{m.group(1)} {e}-kirjaimeen' if len(e) == 1 else f'{m.group(1)} päätteeseen -{e}'
    t = re.sub(r'(?<![^\W\d_])(päätty\w*) -([^\W\d_]+)(?![^\W\d_-])', r, t)
    t2 = re.sub(r'(?<![^\W\d_])([Vv]aikka) (päätty)', r'\1 se \2', t)
    if t2 != t: n += 1
    return t2
for f in sys.argv[1:]:
    p = f'{ES}/cards/fi/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        c['explanation'] = [fix(x) for x in c['explanation']]
        c['tip'] = [fix(x) for x in c['tip']]; c['important'] = [fix(x) for x in c['important']]
        for x in c['comparison']: x['meaning'] = fix(x['meaning'])
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('labots', n)
