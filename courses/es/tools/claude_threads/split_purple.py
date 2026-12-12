#!/usr/bin/env python3
"""split_purple.py <l> k-NN … — violetie ar „, ” vai „; ” (nesadalīts saraksts) → atsevišķi termini, ja katra daļa ir tekstā kā vesels vārds."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
L, files = sys.argv[1], sys.argv[2:]; n = k = 0
for f in files:
    p = f'{ES}/cards/{L}/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        A = c['sectionAccents']
        for sec, v in A.items():
            for i, a in enumerate(v):
                if sec == 'examples': pairs = [(a.get('lv'), c['examples'][i]['lv'])]
                elif sec == 'comparison': pairs = [(a.get('meaning'), c['comparison'][i]['meaning'])]
                else: pairs = [(a, c[sec][i])]
                for acc, text in pairs:
                    if not acc or not acc.get('purple'): continue
                    new = []
                    for t in acc['purple']:
                        if (', ' in t or '; ' in t) and '…' not in t:
                            parts = [x.strip() for x in re.split(r'[,;] ', t) if x.strip()]
                            if all(whole(text, x) for x in parts):
                                n += 1; new += [x for x in parts if x not in new]; continue
                            k += 1; print('ATSTĀTS', f, c['id'], sec, i, t)
                        if t not in new: new.append(t)
                    acc['purple'] = new
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sadalīti', n, 'atstāti', k)
