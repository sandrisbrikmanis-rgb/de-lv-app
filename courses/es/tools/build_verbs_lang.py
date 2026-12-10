#!/usr/bin/env python3
"""4. posms: darbības vārdu formu tulkojumi vienā izejas valodā.
Ievade: verbs/verbs-es.json + lang/<l>/verbi.tsv (es, infinitivo, presente, indefinido, imperfecto, futuro, subjuntivo, participio).
Izvade: lang/<l>/verbi.json — kā vācu data/verbs.js: [{infinitivo: {es, <l>}, presente: {es, <l>}, …}].
Lietošana: python3 tools/build_verbs_lang.py <l>"""
import csv, json, os, re, sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
l = sys.argv[1]
T = ['presente', 'indefinido', 'imperfecto', 'futuro', 'subjuntivo', 'participio']
ES = json.load(open(f'{B}/verbs/verbs-es.json', encoding='utf-8'))
rows = list(csv.DictReader(open(f'{B}/lang/{l}/verbi.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
assert [r['es'] for r in rows] == [v['infinitivo'] for v in ES], 'secība/saraksts nesakrīt ar verbs-es.json'
out, errs = [], []
for v, r in zip(ES, rows):
    for k in ['infinitivo'] + T:
        if not r[k].strip(): errs.append(f"{v['infinitivo']}: tukšs {k}")
        if l not in ('de', 'lb') and re.search('[öüßÖÜ]' if l == 'sk' else '[äßÄ]' if l in ('tr', 'hu') else '[üßÜ]' if l in ('fi', 'sv') else '[ß]' if l == 'et' else '[äüßÄÜ]' if l == 'is' else '[äöüßÄÖÜ]', r[k]): errs.append(f"{v['infinitivo']}: vācu burts {k}")
    # personu skaits presente: „yo … · él …” ↔ divas daļas
    if (' · ' in v['forms']['presente']) != (' · ' in r['presente']): errs.append(f"{v['infinitivo']}: presente personu skaits")
    e = {'infinitivo': {'es': v['infinitivo'], l: r['infinitivo']}}
    for k in T: e[k] = {'es': v['forms'][k], l: r[k]}
    out.append(e)
for x in errs: print('KĻŪDA', x)
json.dump(out, open(f'{B}/lang/{l}/verbi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{l}: {len(out)} darbības vārdi, kļūdas: {len(errs)}')
