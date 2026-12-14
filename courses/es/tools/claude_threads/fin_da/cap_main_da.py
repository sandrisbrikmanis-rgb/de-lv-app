#!/usr/bin/env python3
"""cap_main_da.py k-NN … — pēc „Hovedidé:” dāņu helsætning ar lielo burtu (DSN: stort begyndelsesbogstav efter kolon foran helsætning);
spāņu vārdu (kartītes es/forms vai es_ES Hunspell) neaiztiek. Sākuma »…« ievērots."""
import json, re, sys
from spylls.hunspell import Dictionary
ES = '/home/claude/de-lv-app/courses/es'
esd = Dictionary.from_files('/home/claude/es/cache/es_ES'); dad = Dictionary.from_files('/home/claude/cache/da/da_DK')
n = 0
for f in sys.argv[1:]:
    p = f'{ES}/cards/da/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        e = c['explanation'][0]; pre = 'Hovedidé:'
        m = re.match(re.escape(pre) + r'(\s*[»(]?)([^\W\d_]+)', e)
        if not m or not m.group(2)[0].islower(): continue
        w = m.group(2)
        S = {x.lower() for x in re.findall(r'\w+', ' '.join([c['es'], *c.get('forms', [])]))}
        if w.lower() in S or (esd.lookup(w) and not dad.lookup(w)): continue
        if w in ('estar', 'ser', 'haber', 'tener'): continue
        first = re.split(r'(?<=[.:!?])\s', e[len(pre):].strip(), maxsplit=1)[0]
        head = first.split(' — ')[0]
        if ' — ' in first and not re.search(r'\b(hedder|er|betyder|siger|bruger|bruges|udtrykkes|dækker|svarer|findes|angives|lyder|har|kan|skal)\b', head):
            continue  # fragments („At se tv — ver la televisión”) — mazais burts
        e2 = e[:m.start(2)] + w[0].upper() + w[1:] + e[m.end(2):]
        # sync accents: purple/blue terms that start the text
        A = c['sectionAccents']['explanation'][0]
        for col in ('purple', 'blue'):
            if A.get(col):
                A[col] = [t[0].upper() + t[1:] if e2.find(t[0].upper() + t[1:]) == m.start(2) and t[0] == w[0] and not re.search(r'(?<![^\W\d_])' + re.escape(t) + r'(?![^\W\d_])', e2) else t for t in A[col]]
        c['explanation'][0] = e2; n += 1
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lielais burts pēc Hovedidé:', n)
