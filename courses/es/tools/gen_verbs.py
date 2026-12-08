#!/usr/bin/env python3
"""Spāņu darbības vārdu tabulas (2. posms).

Ievade:  courses/es/verbs/saraksts.tsv (id, level, es, de, lv, model)
         courses/es/verbs/labojumi.tsv (es, tense, person, form) — Claude lēmumi pēc RAE (pārraksta ģenerēto formu)
Izvade:  courses/es/verbs/verbs-es.json — pilna tabula + viena forma katram laikam
         courses/es/verbs/verbs-es.tsv  — tā pati tabula pārskatīšanai

Formas ģenerē verbecc (pip install verbecc), tad piemēro Ortografía 2010
(vienzilbes bez tildes: rio, riais, hui, guio …) un labojumi.tsv.
Pārbaude: tools/check_verbs.py.
"""
import csv, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(HERE, '..', 'verbs'))

TENSES = [  # (atslēga, verbecc mood, verbecc tense)
    ('presente', 'indicativo', 'presente'),
    ('indefinido', 'indicativo', 'pretérito-perfecto-simple'),
    ('imperfecto', 'indicativo', 'pretérito-imperfecto'),
    ('futuro', 'indicativo', 'futuro'),
    ('subjuntivo', 'subjuntivo', 'presente'),
]
PERSONS = ['yo', 'tú', 'él', 'nosotros', 'vosotros', 'ellos']
REFL = dict(zip(PERSONS, ['me', 'te', 'se', 'nos', 'os', 'se']))
IMPERSONAL = {'llover', 'nevar'}          # tikai 3. pers. vsk.
DATIVE = {'doler'}                        # galvenā forma ar „le” (le duele)

OPEN, CLOSED = set('aeo'), set('iuü')
DIACRITIC = {'dé', 'sé'}                 # tilde diacrítica paliek
ACC = {'á': 'a', 'é': 'e', 'ó': 'o', 'í': 'i', 'ú': 'u'}


def syllables(w):
    """Vokāļu grupu skaits pēc ortogrāfijas (diftongs = viena zilbe)."""
    w = w.lower()
    n, prev = 0, None
    for ch in w:
        if ch in OPEN or ch in CLOSED or ch in ACC:
            base = ACC.get(ch, ch)
            stressed_closed = ch in 'íú'
            if prev is None:
                n += 1
            else:
                pb, ps = prev
                hiatus = (pb in OPEN and base in OPEN) or stressed_closed or ps
                if hiatus:
                    n += 1
            prev = (base, stressed_closed)
        else:
            prev = None
    return n


def orto2010(w):
    """Noņem tildi vienzilbes formām (Ortografía 2010: rio, riais, hui, fie, guio)."""
    if w in DIACRITIC:
        return w
    accented = [i for i, ch in enumerate(w) if ch in ACC]
    if len(accented) != 1:
        return w
    i = accented[0]
    ch = w[i]
    plain = w[:i] + ACC[ch] + w[i + 1:]
    if ch in 'áéó':
        return plain if syllables(plain) == 1 else w
    # í/ú: tikai, ja pirms tam ir cits slēgtais patskanis (huí → hui)
    nxt = w[i + 1] if i + 1 < len(w) else ''
    if i > 0 and w[i - 1] in 'iuü' and nxt not in OPEN | CLOSED and syllables(plain) == 1:
        return plain
    return w


def load_tsv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    from verbecc import CompleteConjugator
    cg = CompleteConjugator(lang='es')
    rows = load_tsv(os.path.join(BASE, 'saraksts.tsv'))
    fixes = {}
    for r in load_tsv(os.path.join(BASE, 'labojumi.tsv')):
        fixes[(r['es'], r['tense'], r['person'])] = r['form']

    out = []
    for r in rows:
        es = r['es']
        refl = es.endswith('se') and es not in ('ser',)
        inf = es[:-2] if refl else es
        try:
            moods = json.loads(str(cg.conjugate(inf)))['moods']
        except Exception:
            moods = None  # verbecc nespēj (nevar) — visas formas no labojumi.tsv
        table = {}
        for key, mood, tense in TENSES:
            forms = []
            byp = {x['pr']: x['c'][0].split(' ', 1)[1] for x in moods[mood][tense]} if moods else {}
            for p in PERSONS:
                f = orto2010(byp.get(p, ''))
                f = fixes.get((es, key, p), f)
                if es in IMPERSONAL and p != 'él':
                    forms.append('')
                    continue
                if refl and f:
                    f = REFL[p] + ' ' + f
                forms.append(f)
            table[key] = forms
        part = moods['participo']['participo'][0]['c'][0] if moods else ''
        part = fixes.get((es, 'participio', ''), orto2010(part))

        def k(tense, i=2):
            return table[tense][i]

        if es in IMPERSONAL:
            key = {'presente': k('presente'), 'indefinido': k('indefinido'), 'imperfecto': k('imperfecto'),
                   'futuro': k('futuro'), 'subjuntivo': 'que ' + k('subjuntivo')}
        elif es in DATIVE:
            key = {t: 'le ' + table[t][2] for t, _, _ in TENSES}
            key['subjuntivo'] = 'que ' + key['subjuntivo']
        else:
            key = {'presente': 'yo ' + k('presente', 0) + ' · él ' + k('presente'),
                   'indefinido': 'él ' + k('indefinido'), 'imperfecto': 'él ' + k('imperfecto'),
                   'futuro': 'él ' + k('futuro'), 'subjuntivo': 'que él ' + k('subjuntivo')}
        key['participio'] = part
        out.append({'id': r['id'], 'level': r['level'], 'infinitivo': es, 'de': r['de'],
                    'model': r['model'], 'impersonal': es in IMPERSONAL,
                    'forms': key, 'table': table})

    with open(os.path.join(BASE, 'verbs-es.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(os.path.join(BASE, 'verbs-es.tsv'), 'w', encoding='utf-8') as f:
        f.write('id\tlevel\tinfinitivo\tde\ttense\t' + '\t'.join(PERSONS) + '\tforma\n')
        for v in out:
            for t, _, _ in TENSES:
                f.write('\t'.join([v['id'], v['level'], v['infinitivo'], v['de'], t] + v['table'][t] + [v['forms'][t]]) + '\n')
            f.write('\t'.join([v['id'], v['level'], v['infinitivo'], v['de'], 'participio'] + [''] * 6 + [v['forms']['participio']]) + '\n')
    print(len(out), 'darb. v. →', os.path.join(BASE, 'verbs-es.json'))


if __name__ == '__main__':
    main()
