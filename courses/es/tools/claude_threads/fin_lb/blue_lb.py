#!/usr/bin/env python3
"""blue_lb.py k-NN … — LB: zilais spāņu vārds, kas rakstās kā luksemburgiešu vārds (a, de, en, un, es, no, se, si, al, lo, ni, do, has, pan, hotel …),
renderētājā iekrāsotu arī luksemburgiešu tekstu. Ja sadaļā (explanation/tip/important) tas tekstā ir biežāk nekā EN/DE/HU kartītēs,
to izņem no zilā un vietā ieliek garāku spāņu virkni, kas ir gan LV, gan LB tekstā („me gusta”).
Palaist pēc gen_accents.py un copy_es_blue.py; droši atkārtot."""
import json, os, re, sys
ES = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # courses/es
sys.path.insert(0, os.path.join(ES, 'tools'))
import check_cards_lang as C
SP = C.Spell(C.LANG['lb']['hun']); EH = C.Spell(C.ES_HUN)
BE = C.LANG['lb']['blue_e']; n = 0
for k in sys.argv[1:]:
    p = f'{ES}/cards/lb/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    LV = {c['id']: c for c in json.load(open(f'{ES}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in D:
        for sec in ('explanation', 'tip', 'important'):
            for i, a in enumerate((c.get('sectionAccents') or {}).get(sec) or []):
                if not a or 'blue' not in a or i >= len(c[sec]): continue
                t, s = c[sec][i], LV[c['id']][sec][i]; new = []
                for w in a['blue']:
                    n_lv = C.nblue(s, w)
                    if ' ' in w or not (w.lower() in BE or SP(w)) or C.nblue(t, w) <= (C.blue_ref_n('lb', C.LANG['lb'], c['id'], f'{sec}[{i}]', w, n_lv) if w.lower() in BE else n_lv):
                        new.append(w); continue
                    add = []
                    for m in re.finditer(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t):
                        nx = re.match(r' ([^\W\d_]+)', t[m.end():]); pv = re.search(r'([^\W\d_]+) $', t[:m.start()])
                        for ph, o in ((f'{w} {nx.group(1)}', nx.group(1)) if nx else ('', ''), (f'{pv.group(1)} {w}', pv.group(1)) if pv else ('', '')):
                            if ph and EH(o) and C.whole(s, ph) and C.whole(t, ph) and ph not in add: add.append(ph); break
                    new += [x for x in add if x not in new and x not in a['blue']]
                    n += 1; print(k, c['id'], f'{sec}[{i}]', w, '→', add or '—')
                if new: a['blue'] = new
                else: a.pop('blue')
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('izņemti/aizstāti', n)
