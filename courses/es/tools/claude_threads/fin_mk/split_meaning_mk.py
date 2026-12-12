#!/usr/bin/env python3
"""split_meaning.py <l> k-NN … — comparison[].meaning violetie pa daļām: ja violetais ir visa nozīme ar „; ”,
sadala pa „; ” un izmet iekavu daļas (BG s5: 199 gadījumi). Palaist pirms pārbaudītāja."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
L, files = sys.argv[1], sys.argv[2:]; n = 0
for f in files:
    p = f'{ES}/cards/{L}/{f}.json'; d = json.load(open(p, encoding='utf-8'))
    for c in d:
        for m, a in zip(c['comparison'], c['sectionAccents']['comparison']):
            pu = a.get('meaning', {}).get('purple', [])
            if not any(re.search(r'[;,] (?![^(]*\))', x) for x in pu): continue
            new = []
            for x in pu:
                for part in re.split(r'[;,] (?![^(]*\))', x):
                    part = re.sub(r'\s*\([^)]*\)', '', part).strip()
                    if part and whole(m['meaning'], part) and part not in new: new.append(part)
            a['meaning']['purple'] = new; n += 1
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sadalīti', n)
