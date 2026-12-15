#!/usr/bin/env python3
"""blue_it.py k-NN … — IT: zilais spāņu vārds, kas rakstās kā itāļu vārds (a, o, la, con, se, si, come, forma, casa …),
renderētājā iekrāsotu arī itāļu tekstu. Ja sadaļā (explanation/tip/important) tas tekstā ir biežāk nekā EN/DE/HU kartītēs,
to izņem no zilā un vietā ieliek garāku spāņu virkni, kas ir gan LV, gan IT tekstā („me gusta”).
Palaist pēc gen_accents.py un copy_es_blue.py; droši atkārtot."""
import json, os, re, sys
ES = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # courses/es
sys.path.insert(0, os.path.join(ES, 'tools'))
import check_cards_lang as C
SP = C.Spell(C.LANG['it']['hun']); EH = C.Spell(C.ES_HUN)
BE = C.LANG['it']['blue_e']; n = 0
for k in sys.argv[1:]:
    p = f'{ES}/cards/it/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    LV = {c['id']: c for c in json.load(open(f'{ES}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in D:
        for sec in ('explanation', 'tip', 'important'):
            for i, a in enumerate((c.get('sectionAccents') or {}).get(sec) or []):
                if not a or 'blue' not in a or i >= len(c[sec]): continue
                t, s = c[sec][i], LV[c['id']][sec][i]; new = []
                for w in a['blue']:
                    if ' ' in w or not (w.lower() in BE or SP(w)) or C.nwhole(t, w) <= (C.blue_ref_n('it', C.LANG['it'], c['id'], f'{sec}[{i}]', w, C.nwhole(s, w)) if w.lower() in BE else C.nwhole(s, w)):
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
