#!/usr/bin/env python3
"""Pārbauda courses/es/verbs/verbs-es.json.

1. Struktūra: 6 laiki, 6 personas, galvenās formas; tukšas tikai bezpersonas darb. v.
2. Hunspell es_ES (spylls): katra forma ir vārdnīcā ($ES_HUNSPELL, noklusējums /home/claude/es/cache).
3. Neatkarīgs avots (ja dots): Fred Jehle verb database CSV
   (github.com/ghidinelli/fred-jehle-spanish-verbs) — salīdzina visas formas pēc Ortografía 2010.
Lietošana: python3 check_verbs.py [jehle_verb_database.csv]
"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_verbs import orto2010, PERSONS, BASE

JEHLE = {('Indicativo', 'Presente'): 'presente', ('Indicativo', 'Pretérito'): 'indefinido',
         ('Indicativo', 'Imperfecto'): 'imperfecto', ('Indicativo', 'Futuro'): 'futuro',
         ('Subjuntivo', 'Presente'): 'subjuntivo'}
# Izskaidroti izņēmumi (LEMUMI.md, 2. posms): pareizi pēc DLE/DPD, avots kļūdās vai nepilnīgs
KNOWN = {('oler', 'olamos'), ('oler', 'oláis'), ('imprimir', 'impreso / imprimido'), ('imprimir', 'participio'),
         ('tropezar', 'subjuntivo/vosotros')}
JEHLE_PARTIAL = {'doler'}  # Jehle dod tikai 3. personu
PRON = {'me', 'te', 'se', 'nos', 'os', 'le', 'que', 'yo', 'él', '·'}


def main():
    data = json.load(open(os.path.join(BASE, 'verbs-es.json'), encoding='utf-8'))
    errs = []
    from spylls.hunspell import Dictionary
    hs = Dictionary.from_files(os.path.join(os.environ.get('ES_HUNSPELL', '/home/claude/es/cache'), 'es_ES'))
    seen = set()
    for v in data:
        inf = v['infinitivo']
        if inf in seen:
            errs.append((inf, 'dublikāts', ''))
        seen.add(inf)
        for t in ['presente', 'indefinido', 'imperfecto', 'futuro', 'subjuntivo']:
            row = v['table'][t]
            if len(row) != 6:
                errs.append((inf, t, 'nav 6 personu'))
            for p, f in zip(PERSONS, row):
                if not f and not (v['impersonal'] and p != 'él'):
                    errs.append((inf, t + '/' + p, 'tukšs'))
        for t, f in v['forms'].items():
            if not f:
                errs.append((inf, 'forma ' + t, 'tukšs'))
        words = set()
        for t, row in v['table'].items():
            for f in row:
                words.update(w for w in f.split() if w not in PRON)
        words.add(v['forms']['participio'])
        for w in sorted(words):
            if w and not hs.lookup(w):
                errs.append((inf, w, 'Hunspell nepazīst'))
    hun = len(errs)

    if len(sys.argv) > 1:
        jt = {}
        for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
            key = JEHLE.get((r['mood'], r['tense']))
            if key:
                jt.setdefault(r['infinitive'], {})[key] = [orto2010(r['form_' + x]) for x in ('1s', '2s', '3s', '1p', '2p', '3p')]
                jt[r['infinitive']]['participio'] = orto2010(r['pastparticiple'])
        n = 0
        for v in data:
            inf = v['infinitivo']
            base = inf[:-2] if inf.endswith('se') and inf != 'ser' else inf
            if base not in jt:
                continue
            n += 1
            for t, row in v['table'].items():
                for p, f, g in zip(PERSONS, row, jt[base][t]):
                    f = f.split()[-1] if f else f
                    if f and f != g:
                        errs.append((inf, t + '/' + p, f'{f} ≠ Jehle {g}'))
            if v['forms']['participio'] != jt[base]['participio']:
                errs.append((inf, 'participio', f"{v['forms']['participio']} ≠ Jehle {jt[base]['participio']}"))
        print(f'Jehle: salīdzināti {n} no {len(data)} darb. v.')
    errs = [e for e in errs if (e[0], e[1]) not in KNOWN
            and not (e[0] in JEHLE_PARTIAL and e[2].endswith('Jehle '))]
    hun = sum(1 for e in errs if 'Jehle' not in e[2])
    for e in errs:
        print('\t'.join(e))
    print(f'{len(data)} darb. v.; Hunspell/struktūra: {hun} atzīmes; Jehle: {len(errs) - hun} atšķirības')


if __name__ == '__main__':
    main()
