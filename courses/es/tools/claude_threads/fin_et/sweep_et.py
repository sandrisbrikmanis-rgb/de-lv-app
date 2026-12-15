#!/usr/bin/env python3
"""sweep_et.py k-NN … — sistemātiskie: citēts ma-tegevusnimi teikuma priekšmetā → pēdiņās („Ostlema minema“ on ir de compras). Iekavu iekšienes/neskaidros gadījumus izdrukā (ATSTĀTS)."""
import json, re, sys
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, et_ord
ES = C.Spell(C.ES_HUN); SP = C.Spell('vm:'); n = 0
RX = re.compile(r'(?:^|(?<=[.;:–] )|(?<=, )|(?<=aga )|(?<=ja ))((?:(?!, aga |, kuid )[^„“.;:–])*?([^\W\d_]+ma)(?: \([^)]*\))?)(?= (?:on|tähendab|öeldakse) (?:hispaania keeles )?([^\W\d_]+))')
for k in sys.argv[1:]:
    p = f'/home/claude/de-lv-app/courses/es/cards/et/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        S = C.spanish_tokens(c)
        for sec in ('explanation', 'tip', 'important'):
            for i, t in enumerate(c[sec]):
                def f(m):
                    global n
                    a = et_ord.look(m.group(2)); v = m.group(3)
                    if not any(x[2] == 'ma' for x in a) or not (v.lower() in S or ES(v) and not SP(v)): return m.group()
                    s = m.group(1)
                    if s.count('(') != s.count(')') or len(s.split()) > 8 or re.match(r'(?:kui|et|sest|mis|kes) ', s): print('ATSTĀTS', k, c['id'], f'{sec}[{i}]', t[:200]); return s
                    n += 1; pre = ''
                    return pre + '„' + s + '“'
                t2 = RX.sub(f, t)
                if t2 != t: print(k, c['id'], f'{sec}[{i}]', '|', t2[:190]); c[sec][i] = t2
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('pēdiņas', n)
