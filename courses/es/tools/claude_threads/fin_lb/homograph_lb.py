#!/usr/bin/env python3
"""homograph_lb.py [--dry] [-v] k-NN … — LB: luksemburgiešu vārds, kas rakstās kā spāņu vārds tajā pašā punktā (el hotel heescht „Hotel“).
Violetais „animal” renderētājā (ui.js findAccentMatches — agrākais, tad garākais) iekrāsotu arī spāņu vārdu. Risinājums bez krāsas zaudēšanas:
  1) ja luksemburgiešu vārds ir pēdiņās — violetais ir ar pēdiņām („Hotel“), zilais bez tām (pārējās vietas ir spāņu); „heescht X” bez pēdiņām → heescht „X“;
  2) citādi violetais paliek, spāņu vietām pievieno garāku zilo (el hotel, un hotel grande).
Neatrisinātos izdrukā ar „?”. Palaist pēc blue_lb.py un violeto pārskatīšanas; droši atkārtot."""
import json, os, re, sys
ES = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ES, 'tools'))
import check_cards_lang as C
EH = C.Spell(C.ES_HUN); a = sys.argv[1:]; dry = '--dry' in a; v = '-v' in a; a = [x for x in a if x[0] != '-']
K = {'pēdiņas': 0, 'garāks zilais': 0, 'neatrisināts': 0, 'teksts': 0}
B = lambda w: r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])'
CI = lambda t, w: len(re.findall(B(w), t, re.I))
def spans(t, terms, col):
    o = []
    for w in terms:
        for x in {w, w[0].upper() + w[1:]} if col == 'blue' else {w}:
            o += [(m.start(), -(m.end() - m.start()), m.end(), col) for m in re.finditer(B(x), t, 0 if col == 'blue' else re.I)]
    return o
def render(t, A):
    """kā ui.js (zilais: mazais burts der arī lielajam; violetais — bez reģistra): [(sākums, beigas, krāsa)]"""
    r, cov = [], -1
    for s, _, e, c in sorted(spans(t, A.get('blue', []), 'blue') + spans(t, A.get('purple', []), 'purple')):
        if s >= cov: r.append((s, e, c)); cov = e
    return r
REF = [{c['id']: c for k in a for c in json.load(open(f'{ES}/cards/{r}/{k}.json', encoding='utf-8'))} for r in ('en', 'de', 'hu')]
for k in a:
    p = f'{ES}/cards/lb/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    LV = {c['id']: c for c in json.load(open(f'{ES}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in D:
        S = C.spanish_tokens(c)
        for sec in ('explanation', 'tip', 'important'):
            for i, A in enumerate(c['sectionAccents'][sec]):
                s = LV[c['id']][sec][i]
                for w in list(A.get('purple', [])):
                    if '„' in w or w.lower() not in S: continue
                    t = c[sec][i]; q = min([CI(s, w)] + [CI(R[c['id']][sec][i], w) for R in REF])  # tik reižu tas ir spāņu vārds
                    if not q or CI(t, w) <= q: continue
                    if f'„{w}“' not in t and CI(t, w) == q + 1:
                        V = r"((?:heescht|heeschen|bedeit|bedeiten|bezeechent)(?: och| dacks| meeschtens| normalerweis| fir d'éischt)? )"
                        t2 = re.sub(V + '(' + re.escape(w) + r')(?=[ ,.;:)])(?! (?:[^\W\d_]+ )?—)', r'\1„\2“', t, count=1)
                        if t2 != t: c[sec][i] = t = t2; K['teksts'] += 1
                    nq = t.count(f'„{w}“'); bl = [x for x in A.get('blue', []) if x.lower() != w.lower()]; sw = w.lower()
                    if nq and CI(t, w) - nq <= q:
                        A['purple'] = [f'„{w}“' if x == w else x for x in A['purple']]
                        if CI(t, w) > nq: A['blue'] = bl + [sw if C.whole(t, sw) else sw.capitalize()]
                        K['pēdiņas'] += 1; how = 'pēdiņas'
                    else:
                        add = []
                        for m in re.finditer(B(sw), s):
                            L = re.findall(r'[^\W\d_]+ $', s[:m.start()]); N = re.match(r' [^\W\d_]+', s[m.end():])
                            for ph, o in ((L[0] + sw, L[0].strip()) if L else ('', ''), (sw + N.group(), N.group().strip()) if N else ('', '')):
                                if ph and EH(o) and C.nwhole(t, ph) and ph not in add: add.append(ph); break
                        A['blue'] = bl + [x for x in add if x not in bl]
                        if not A['blue']: A.pop('blue')
                        left = sum(1 for x in render(t, A) if x[2] == 'purple' and t[x[0]:x[1]].lower() == sw)
                        ok = left == CI(t, w) - q; how = 'garāks zilais' if ok else 'neatrisināts'; K[how] += 1
                        if not ok: print('?', k, c['id'], f'{sec}[{i}]', w, add, '|', t[:150])
                    if v: print(how, k, c['id'], f'{sec}[{i}]', w, A, '|', t[:110])
    if not dry: json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(K)
