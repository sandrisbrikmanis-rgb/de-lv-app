#!/usr/bin/env python3
"""cap_main_tr.py k-NN … — TR: pēc „Temel anlam:” turku vārdam lielais burts (TDK; i → İ, ı → I).
Spāņu vārdus (kartītes spāņu tokeni vai ES Hunspell, ja nav tr vārds) neaiztiek. Akcentu termini explanation[0], kas pēc maiņas
vairs nav tekstā, saskaņo (termins ar lielo sākuma burtu)."""
import json, re, sys
sys.path.insert(0, '/home/claude/de-lv-app/courses/es/tools')
ES = '/home/claude/de-lv-app/courses/es'
MAIN = 'Temel anlam:'
def tr_upper1(w): return ({'i': 'İ', 'ı': 'I'}.get(w[0]) or w[0].upper()) + w[1:]
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
def toks(t): return re.findall(r"[^\W\d_]+", t or '')
from spylls.hunspell import Dictionary
TR = Dictionary.from_files('/home/claude/cache/tr/tr_TR'); ESD = Dictionary.from_files('/home/claude/es/cache/es_ES')
n = 0
for f in sys.argv[1:]:
    p = f'{ES}/cards/tr/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        S = set()
        for t in [c['es'], *c.get('forms', []), *[e['es'] for e in c['examples']], *[x['word'] for x in c['comparison']],
                  *[x['example'].split(' – ')[0] for x in c['comparison']]]:
            S |= {w.lower() for w in toks(t)}
        t = c['explanation'][0]
        if not t.startswith(MAIN): continue
        m = re.match(r'(\s*)([^\W\d_]+)', t[len(MAIN):])
        if not m or not m.group(2)[0].islower() or m.group(2).lower() in S: continue
        if ESD.lookup(m.group(2)) and (not TR.lookup(m.group(2)) or m.group(2) in ('ser', 'estar', 'hay', 'tener', 'para', 'de', 'en', 'a', 'o', 'y', 'ya', 'su', 'mi', 'hasta', 'son', 'al', 'ama', 'ten')): continue  # spāņu vārds (estar) — kā LV
        w = m.group(2); W = tr_upper1(w)
        c['explanation'][0] = t[:len(MAIN)] + m.group(1) + W + t[len(MAIN) + m.end():]
        a = c['sectionAccents'].get('explanation', [{}])[0]
        for col in ('purple', 'blue'):
            if col in a:
                a[col] = [x if whole(c['explanation'][0], x) else (tr_upper1(x) if x.startswith(w) and whole(c['explanation'][0], tr_upper1(x)) else x) for x in a[col]]
        n += 1; print(f, c['id'], w, '→', W)
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('labots', n)
