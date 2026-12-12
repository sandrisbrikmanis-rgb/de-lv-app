#!/usr/bin/env python3
"""fi_scan.py k-NN … — somu galotne pielikta spāņu vārdam (agualla, estarin, indefinidossa, ser:n, ser-verbiä ir OK).
Izdrukā id, lauks, vārds, konteksts. Tikai ziņo (nelabo)."""
import json, re, sys
sys.path.insert(0, '/home/claude/de-lv-app/courses/es/tools')
import check_cards_lang as C
ES = '/home/claude/de-lv-app/courses/es'
SP = C.Spell('voikko:fi'); ESP = C.Spell('/home/claude/es/cache/es_ES')
END = sorted('n a ä ta tä ssa ssä sta stä lla llä lle lta ltä na nä ksi in iin ihin t ään aan seen hin han hon ien jen ja jä ia iä issa issä ista istä illa illä ille ilta iltä ina inä iksi ne nsa nsä ni si mme nne kin kaan kään ko kö'.split(), key=len, reverse=True)
TERMS = {'indefinido', 'imperfecto', 'subjuntivo', 'gerundio', 'participio', 'indicativo', 'infinitivo', 'presente', 'pretérito', 'futuro', 'condicional', 'imperativo', 'perfecto', 'pluscuamperfecto'}
n = 0
for f in sys.argv[1:]:
    for c in json.load(open(f'{ES}/cards/fi/{f}.json', encoding='utf-8')):
        S = C.spanish_tokens(c) | TERMS
        for k, t in C.texts(c):
            for m in re.finditer(r"[^\W\d_]+(?::[^\W\d_]+)?", t):
                w = m.group()
                if ':' in w:
                    b, e = w.split(':', 1)
                    if b.lower() in S or ESP(b): print(c['id'], k, w, '…' + t[max(0, m.start() - 25):m.end() + 15] + '…'); n += 1
                    continue
                if SP(w) or w.lower() in S or ESP(w) or w[:1].isupper(): continue  # spāņu formas; īpašvārdi drīkst locīt
                lw = w.lower()
                for e in END:
                    b = lw[:-len(e)]
                    if len(b) >= 2 and lw.endswith(e) and (b in S or b in TERMS) and not SP(b):
                        print(c['id'], k, w, '…' + t[max(0, m.start() - 25):m.end() + 15] + '…'); n += 1
                        break
print('KOPĀ', n)
