#!/usr/bin/env python3
"""purple_paren.py <l> k-NN … — violetie ar iekavu piezīmi („kalmak (günlük dilde)”) → tikai vārds bez iekavām, ja tas ir tekstā kā vesels vārds."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
L, files = sys.argv[1], sys.argv[2:]; n = k = 0
for f in files:
    p = f'{ES}/cards/{L}/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        for sec, v in c['sectionAccents'].items():
            for i, a in enumerate(v):
                if sec == 'examples': pairs = [(a.get('lv'), c['examples'][i]['lv'])]
                elif sec == 'comparison': pairs = [(a.get('meaning'), c['comparison'][i]['meaning'])]
                else: pairs = [(a, c[sec][i])]
                for acc, text in pairs:
                    if not acc or not acc.get('purple'): continue
                    new = []
                    for t in acc['purple']:
                        if '(' in t or ')' in t:
                            x = re.sub(r'\s*\([^)]*\)\s*', ' ', t).strip(' ()')
                            x = re.sub(r'\s+', ' ', x)
                            if x and whole(text, x):
                                n += 1; t = x
                            else:
                                k += 1; print('ATSTĀTS', f, c['id'], sec, i, t)
                        if t not in new: new.append(t)
                    acc['purple'] = new
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('iekavas noņemtas', n, 'atstāti', k)
