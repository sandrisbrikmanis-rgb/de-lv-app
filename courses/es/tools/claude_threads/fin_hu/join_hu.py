#!/usr/bin/env python3
"""join_hu.py k-NN … — violetajā viens „hogy/mint/ami/aki/ha/…” (split_purple.py sadalīja saikli pie komata) → kopā ar vārdu pirms komata („amellett, hogy”).
Ja pirms komata esošais vārds violetajā nav, palīgvārdu izņem (ja paliek vēl cits violetais)."""
import json, re, sys
CJ = ('hogy', 'mint')
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t, re.I) is not None
n = 0
for k in sys.argv[1:]:
    p = f'/home/claude/de-lv-app/courses/es/cards/hu/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        A = c['sectionAccents']
        J = [(f'{s}[{i}]', A[s][i], c[s][i]) for s in ('explanation', 'tip', 'important') for i in range(len(c[s]))] \
            + [(f'examples[{i}]', A['examples'][i].get('lv') or {}, e['lv']) for i, e in enumerate(c['examples'])] + [(f'comparison[{i}]', A['comparison'][i].get('meaning') or {}, x['meaning']) for i, x in enumerate(c['comparison'])]
        for w, a, t in J:
            P = a.get('purple')
            if not P: continue
            for h in [x for x in P if x.lower() in CJ]:
                o = [x for x in P if x != h and re.search(re.escape(x) + ', ' + re.escape(h) + r'(?![^\W\d_])', t)]
                if o:
                    new = [f'{x}, {h}' for x in o]; R = [x for x in P if x != h and x not in o]; i0 = P.index(o[0]); P2 = [x for x in P[:i0] if x in R] + new + [x for x in P[i0:] if x in R]
                elif h.lower() in [y.strip().lower() for y in re.split('[;,]', c['translation'])]: continue
                elif h.lower() in ('hogy', 'mint') and len(P) > 1: P2 = [x for x in P if x != h]
                else: print('ATSTĀTS', k, c['id'], w, P, '|', t[:110]); continue
                n += 1; print(k, c['id'], w, P, '→', P2); P = a['purple'] = P2
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('apvienoti/izņemti', n)
