#!/usr/bin/env python3
"""sweep_hu.py k-NN … — sistemātiskie: „se névmás” bez artikula → „a se névmás” (teikuma sākumā „A se névmás”)."""
import json, re, sys
n = 0
for k in sys.argv[1:]:
    p = f'/home/claude/de-lv-app/courses/es/cards/hu/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        for sec in ('explanation', 'tip', 'important'):
            for i, t in enumerate(c[sec]):
                def f(m):
                    global n; n += 1
                    return ('A ' if m.start() == 0 or re.search(r'[.!?…] $', t[:m.start()]) else 'a ') + 'se ' + m.group(1)
                t2 = re.sub(r'(?<![Aa] )(?<!visszaható )(?<![^\W\d_„])[Ss]e (névmás)', f, t)
                t2 = re.sub(r'(?<![Aa] )(?<![^\W\d_])visszaható se névmás', 'a visszaható se névmás', t2)
                if t2 != t: print(k, c['id'], f'{sec}[{i}]', '|', t2[:170]); c[sec][i] = t2
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('laboti', n)
