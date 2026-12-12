#!/usr/bin/env python3
"""prep_scan_sl.py k-NN … — atrod slovēņu prievārdu tieši pirms spāņu vārda (kartītes forms/es/salīdzinājuma vārdi/zilie)
SL tekstos; izdrukā id, lauks, fragments."""
import json, re, sys
ES = '/home/claude/de-lv-app/courses/es'
PREP = r'(?:s|z|k|h|v|na|za|o|ob|od|do|pri|po|pred|iz|brez|med|nad|pod|čez|skozi|zaradi|poleg|namesto|proti|razen|okoli|glede na)'
def fields(c):
    yield 'translation', c['translation']
    for k in ('explanation', 'tip', 'important'):
        for i, t in enumerate(c[k]): yield f'{k}[{i}]', t
    for i, e in enumerate(c['examples']): yield f'examples[{i}].lv', e['lv']
    for i, x in enumerate(c['comparison']):
        yield f'comparison[{i}].meaning', x['meaning']
        yield f'comparison[{i}].example', x['example'].split(' – ', 1)[-1]
def sp_terms(c):
    S = set(c['forms']) | {c['es']} | {w for w in re.split(r'\s*•\s*', c['es'])}
    S |= {x['word'] for x in c['comparison']}
    for sec in c.get('sectionAccents', {}).values():
        for a in sec:
            for v in ([a] + [a.get('es', {}), a.get('lv', {})]):
                if isinstance(v, dict): S |= set(v.get('blue', [])) | set(v.get('green', []))
    words = set()
    for s in S:
        for w in re.findall(r"[^\W\d_]+", s): words.add(w)
    # tipiskie spāņu funkcijas vārdi
    words |= {'que', 'de', 'el', 'la', 'los', 'las', 'lo', 'le', 'les', 'un', 'una', 'por', 'para', 'con', 'en', 'al', 'del', 'yo', 'tú',
              'usted', 'ustedes', 'vosotros', 'nosotros', 'ser', 'estar', 'haber', 'hay', 'ir', 'tener', 'hacer', 'se', 'si', 'como', 'muy', 'mucho'}
    return words
SL_SAME = {'se', 'si', 'a', 'o', 'da', 'ne', 'le', 'tu', 'no', 'ni', 'en', 'te', 'me', 'mi', 'ti', 'la', 'sol', 'para', 'malo', 'cena', 'pero', 'vino', 'hay'}
n = 0
for f in sys.argv[1:]:
    for c in json.load(open(f'{ES}/cards/sl/{f}.json', encoding='utf-8')):
        W = sp_terms(c)
        for k, t in fields(c):
            for m in re.finditer(r'(?<![^\W\d_])(' + PREP + r')\s+([^\W\d_]+)', t, flags=re.I):
                w = m.group(2)
                if w in W and (w not in SL_SAME or w in ('se', 'a', 'de', 'que', 'el', 'la', 'lo')):
                    # izslēdz slovēņu se kā povratni zaimek: 'z se' nav slovēniski dabiski, tāpēc rādām visu
                    n += 1; print(f'{f}\t{c["id"]}\t{k}\t…{t[max(0,m.start()-25):m.end()+25]}…')
print('kopā', n, file=sys.stderr)
