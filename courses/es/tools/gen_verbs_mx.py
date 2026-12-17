#!/usr/bin/env python3
"""Meksikas darbības vārdu tabulas no Spānijas tabulām.
Ievade: verbs/verbs-es.json + variants/mx/verbi-izmainas.tsv (aizstaj / pieliek).
Izvade: variants/mx/verbi.json, verbi.tsv (pārskatīšanai).
Atšķirības: nav vosotros; ellos forma ir arī ustedes, él forma ir arī usted; laiku nosaukumi kā Meksikas skolās (SEP): pretérito, copretérito.
Formas vārdiem, kuru Spānijas tabulā nav, ģenerē verbecc. Pārbaude: tools/check_variant.py mx.  Lietošana: python3 tools/gen_verbs_mx.py"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_verbs import TENSES, PERSONS, REFL, orto2010
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(B, 'variants', 'mx')
KEEP = [i for i, p in enumerate(PERSONS) if p != 'vosotros']
PERS = ['yo', 'tú', 'él · usted', 'nosotros', 'ellos · ustedes']
LAIKI = {'presente': 'presente', 'indefinido': 'pretérito', 'imperfecto': 'copretérito', 'futuro': 'futuro', 'subjuntivo': 'subjuntivo', 'participio': 'participio'}

def jauns(es):
    from verbecc import CompleteConjugator
    refl = es.endswith('se'); m = json.loads(str(CompleteConjugator(lang='es').conjugate(es[:-2] if refl else es)))['moods']; t = {}
    for key, mood, tense in TENSES:
        by = {x['pr']: orto2010(x['c'][0].split(' ', 1)[1]) for x in m[mood][tense]}
        t[key] = [(REFL[p] + ' ' if refl else '') + by[p] for p in PERSONS]
    f = {'presente': f"yo {t['presente'][0]} · él {t['presente'][2]}", 'subjuntivo': 'que él ' + t['subjuntivo'][2]}
    for k in ('indefinido', 'imperfecto', 'futuro'): f[k] = 'él ' + t[k][2]
    f['participio'] = orto2010(m['participo']['participo'][0]['c'][0])
    return {k: f[k] for k in LAIKI}, t

def main():
    ES = json.load(open(os.path.join(B, 'verbs', 'verbs-es.json'), encoding='utf8'))
    I = list(csv.DictReader(open(os.path.join(D, 'verbi-izmainas.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    A = {r['es']: r for r in I if r['darbiba'] == 'aizstaj'}; out = []
    for v in ES:
        r = A.pop(v['infinitivo'], None)
        if r:
            f, t = jauns(r['mx']); v = {**v, 'infinitivo': r['mx'], 'de': r['de'], 'model': r['modelis'], 'forms': f, 'table': t, 'es': r['es']}
        out.append(v)
    assert not A, A
    for r in I:
        if r['darbiba'] == 'pieliek':
            f, t = jauns(r['mx']); out.append({'id': r['id'], 'level': r['level'], 'infinitivo': r['mx'], 'de': r['de'], 'model': r['modelis'], 'impersonal': False, 'forms': f, 'table': t, 'jauns': True})
    for v in out: v['table'] = {k: [x[i] for i in KEEP] for k, x in v['table'].items()}
    json.dump({'personas': PERS, 'laiki': LAIKI, 'verbi': out}, open(os.path.join(D, 'verbi.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    with open(os.path.join(D, 'verbi.tsv'), 'w', encoding='utf8') as f:
        f.write('\t'.join(['id', 'infinitivo', 'laiks'] + PERS + ['forma']) + '\n')
        for v in out:
            for k in LAIKI: f.write('\t'.join([v['id'], v['infinitivo'], LAIKI[k]] + v['table'].get(k, [''] * 5) + [v['forms'][k]]) + '\n')
    print(len(out), 'darbības vārdi')
if __name__ == '__main__': main()
