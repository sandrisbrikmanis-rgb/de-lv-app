#!/usr/bin/env python3
"""copy_es_blue.py <l> <ref> k-NN [k-MM ...] — pārnes zilos akcentus spāņu piemēros (examples[i].es.blue)
no pabeigtas valodas cards/<ref>/ (spāņu teksts visās valodās vienāds) uz cards/<l>/.
Zilos apvieno (savi + ref), ja ref piemēra `es` teksts ir identisks un termins tekstā ir vesels vārds.
Pēc tam check_cards_lang rāda E katram piemēram, kam ir zilais, bet nav violetā — tos pievieno ar roku.
Mācība no SK (UZDEVUMS367 p. 42): gen_accents neatrod salīdzinājuma vārdu konjugētās formas piemēros."""
import json, os, re, sys

ES = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # courses/es (strādā arī Codex vidē)


def whole(t, w):
    return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None


def main():
    L, ref, files = sys.argv[1], sys.argv[2], sys.argv[3:]
    tot = 0
    for f in files:
        p = f'{ES}/cards/{L}/{f}.json'
        D = json.load(open(p, encoding='utf-8'))
        R = {c['id']: c for c in json.load(open(f'{ES}/cards/{ref}/{f}.json', encoding='utf-8'))}
        n = 0
        for c in D:
            r = R.get(c['id'])
            if not r:
                continue
            for i, ex in enumerate(c['examples']):
                if i >= len(r['examples']) or r['examples'][i]['es'] != ex['es']:
                    continue
                rb = (((r.get('sectionAccents') or {}).get('examples') or [{}] * 5)[i].get('es') or {}).get('blue', [])
                acc = c.setdefault('sectionAccents', {}).setdefault('examples', [{} for _ in c['examples']])
                while len(acc) <= i:
                    acc.append({})
                es = acc[i].setdefault('es', {})
                cur = es.get('blue', [])
                add = [w for w in rb if w not in cur and whole(ex['es'], w)]
                if add:
                    es['blue'] = cur + add
                    n += 1
                if not es.get('blue'):
                    acc[i].pop('es', None)
        json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{f}: {n} piemēros pievienoti zilie no {ref}')
        tot += n
    print('kopā', tot)


if __name__ == '__main__':
    main()
