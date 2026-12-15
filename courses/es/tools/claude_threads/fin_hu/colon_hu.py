#!/usr/bin/env python3
"""colon_hu.py k-NN … — aprauts „A mindennapi nyelvben tener, hivatalos iratokban poseer.” (bez izteicēja) → ar koliem: „A mindennapi nyelvben: tener; hivatalos iratokban: poseer.”"""
import json, re, sys
sys.path.insert(0, '/home/claude/de-lv-app/courses/es/tools'); import check_cards_lang as C
SP = C.Spell('huo:'); ES = C.Spell(C.ES_HUN); n = 0
REG = r'(?:[Aa] (?:mindennapi|beszélt|hivatalos) nyelvben|Spanyolországban|Latin-Amerikában|[Íí]rásban|[Bb]eszédben|[Hh]ivatalosan|[Vv]álasztékosa(?:n|bban)|hivatalos (?:iratokban|szövegben)|műszaki szövegben|receptekben|a csomagoláson|tagadásban|jogi értelemben, erőszak nélkül)'
SENT = re.compile(r'(?:(?<=[.!?] )|(?<=; )|^)(' + REG + r') (?=[¡¿]?[^\W\d_])([^.!?;]*)')
for k in sys.argv[1:]:
    p = f'/home/claude/de-lv-app/courses/es/cards/hu/{k}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        S = C.spanish_tokens(c)
        for sec in ('explanation', 'tip', 'important'):
            for i, t in enumerate(c[sec]):
                def f(m):
                    global n
                    b = m.group(2); w = re.match(r'[¡¿]?([^\W\d_]+)', b).group(1).lower()
                    core = re.sub(r'\([^)]*\)|„[^”]*”|' + REG, ' ', b.split(':')[0]); hun = [x for x in C.toks(core) if not (x.lower() in S or ES(x)) and x.lower() not in ('vagy', 'és')]
                    if w in ('a', 'az') or not (w in S or ES(w) and not SP(w)) or w in ('is',) or hun: return m.group()
                    n += 1
                    b = re.sub(r',? (' + REG + r') (?=[¡¿]?[^\W\d_])', r'; \1: ', b)
                    return m.group(1) + ': ' + b
                t2 = SENT.sub(f, t)
                if t2 != t: print(k, c['id'], f'{sec}[{i}]', '|', t2[:190]); c[sec][i] = t2
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('laboti', n)
