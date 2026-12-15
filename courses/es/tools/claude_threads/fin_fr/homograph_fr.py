#!/usr/bin/env python3
"""homograph_fr.py [--dry] [-v] k-NN … — FR: franču vārds, kas rakstās kā spāņu vārds tajā pašā punktā („el animal signifie « animal »”).
Violetais „animal” renderētājā (ui.js findAccentMatches — agrākais, tad garākais) iekrāsotu arī spāņu vārdu. Risinājums bez krāsas zaudēšanas:
  1) ja franču vārds ir pēdiņās — violetais „« animal »”, zilais „animal” (pārējās vietas ir spāņu); „signifie X” bez pēdiņām → „signifie « X »”;
  2) citādi violetais paliek, spāņu vietām pievieno garāku zilo („el animal”, „un animal grande”).
Neatrisinātos izdrukā ar „?”. Palaist pēc blue_fr.py un violeto pārskatīšanas; droši atkārtot."""
import json, os, re, sys
ES = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ES, 'tools'))
import check_cards_lang as C
EH = C.Spell(C.ES_HUN); a = sys.argv[1:]; dry = '--dry' in a; v = '-v' in a; a = [x for x in a if x[0] != '-']
K = {'pēdiņas': 0, 'garāks zilais': 0, 'neatrisināts': 0, 'teksts': 0}
B = lambda w: r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])'
def spans(t, terms, col):
    o = []
    for w in terms:
        for x in {w, w[0].upper() + w[1:]} if col == 'blue' else {w}:
            o += [(m.start(), -(m.end() - m.start()), m.end(), col) for m in re.finditer(B(x), t, 0 if col == 'blue' else re.I)]
    return o
def render(t, A):
    """kā ui.js: [(sākums, beigas, krāsa)]"""
    r, cov = [], -1
    for s, _, e, c in sorted(spans(t, A.get('blue', []), 'blue') + spans(t, A.get('purple', []), 'purple')):
        if s >= cov: r.append((s, e, c)); cov = e
    return r
for k in a:
    p = f'{ES}/cards/fr/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    LV = {c['id']: c for c in json.load(open(f'{ES}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in D:
        for sec in ('explanation', 'tip', 'important'):
            for i, A in enumerate(c['sectionAccents'][sec]):
                s = LV[c['id']][sec][i]
                for w in list(A.get('purple', [])):
                    t = c[sec][i]; q = C.nwhole(s, w)
                    if '«' in w or not q: continue
                    if not re.search('« ' + re.escape(w) + ' »', t) and C.nwhole(t, w) == q + 1:
                        t2 = re.sub(r'((?:signifie|signifient|se dit|veut dire|veulent dire)(?: aussi| également| souvent| d\'abord)? )' + re.escape(w) + r'(?=[ ,.;:)])(?! (?:[^\W\d_]+ )?—)', r'\1« ' + w + ' »', t, count=1)
                        if t2 != t and re.search(r'(?:signifie|signifient|veut dire|veulent dire)(?: aussi| également| souvent| d\'abord)? « ' + re.escape(w), t2): c[sec][i] = t = t2; K['teksts'] += 1
                    nq = len(re.findall('« ' + re.escape(w) + ' »', t))
                    if nq and C.nwhole(t, w) - nq <= q:
                        A['purple'] = [f'« {w} »' if x == w else x for x in A['purple']]
                        if w not in A.get('blue', []) and C.nwhole(t, w) > nq: A['blue'] = A.get('blue', []) + [w]
                        K['pēdiņas'] += 1; how = 'pēdiņas'
                    else:
                        add = []
                        for m in re.finditer(B(w), s):
                            L = re.findall(r'[^\W\d_]+ $', s[:m.start()]); N = re.match(r' [^\W\d_]+', s[m.end():])
                            for ph, o in ((L[0] + w, L[0].strip()) if L else ('', ''), (w + N.group(), N.group().strip()) if N else ('', '')):
                                if ph and EH(o) and C.nwhole(t, ph) and C.nwhole(t, ph) <= C.nwhole(s, ph) and ph not in add: add.append(ph); break
                        if add: A['blue'] = A.get('blue', []) + [x for x in add if x not in A.get('blue', [])]
                        left = sum(1 for x in render(t, A) if x[2] == 'purple' and t[x[0]:x[1]].lower() == w.lower())
                        ok = left <= C.nwhole(t, w) - q; how = 'garāks zilais' if ok else 'neatrisināts'; K[how] += 1
                        if not ok: print('?', k, c['id'], f'{sec}[{i}]', w, add, '|', t[:150])
                    if v: print(how, k, c['id'], f'{sec}[{i}]', w, A, '|', t[:110])
    if not dry: json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(K)
