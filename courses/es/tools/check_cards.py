#!/usr/bin/env python3
"""Pārbauda spāņu skaidrojošās kartītes (cards/lv/k-NN.json).
Lietošana: python3 tools/check_cards.py cards/lv/k-01.json [...]
Vajag: pip install spylls; Hunspell es_ES mapē ES_HUNSPELL (noklusējums /home/claude/es/cache).
"""
import json, os, re, sys

HUN = os.environ.get('ES_HUNSPELL', '/home/claude/es/cache')
try:
    from spylls.hunspell import Dictionary
    D = Dictionary.from_files(os.path.join(HUN, 'es_ES'))
except Exception as e:  # noqa
    D = None
    print('! Hunspell nav pieejams:', e)

GERMAN = re.compile(r'\b(der|die|das|und|nicht|ist|ein|eine|mit|auf|sich|oder|heißt|bedeutet|ß)\b|ß|ä|ö|ü', re.I)
WORD = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
ok_words = set()  # vietvārdi u.c.
p = os.path.join(os.path.dirname(__file__), 'check_cards_ok.txt')
if os.path.exists(p):
    ok_words = {w.strip() for w in open(p) if w.strip()}

def spell(text):
    bad = []
    if not D:
        return bad
    for w in WORD.findall(text):
        if w in ok_words or w.lower() in ok_words:
            continue
        if not (D.lookup(w) or D.lookup(w.lower())):
            bad.append(w)
    return bad

def pairs(text):
    errs = []
    for s in re.split(r'(?<=[.!?…])\s+', text):
        if '?' in s and '¿' not in s: errs.append('trūkst ¿')
        if '!' in s and '¡' not in s: errs.append('trūkst ¡')
        if '¿' in s and '?' not in s: errs.append('trūkst ?')
        if '¡' in s and '!' not in s: errs.append('trūkst !')
    return errs

def check(path, expect=None):
    cards = json.load(open(path))
    n_err = 0
    ids = [c.get('id') for c in cards]
    if expect is not None:
        miss = [i for i in expect if i not in ids]
        extra = [i for i in ids if i not in expect]
        if miss or extra:
            print(f'{path}: trūkst {miss} lieki {extra}'); n_err += 1
    for c in cards:
        cid = c.get('id'); errs = []
        for f, n in (('explanation', 3), ('examples', 5), ('comparison', 3), ('tip', 2), ('important', 2)):
            v = c.get(f)
            if not isinstance(v, list) or not (n <= len(v) <= n + 1):
                errs.append(f'{f}: {len(v) if isinstance(v, list) else v}')
        if not str((c.get('explanation') or [''])[0]).startswith('Galvenā doma:'):
            errs.append('explanation[0] nesākas ar "Galvenā doma:"')
        if not c.get('translation'): errs.append('nav translation')
        if not c.get('forms'): errs.append('nav forms')
        es_texts = [e.get('es', '') for e in c.get('examples', [])]
        es_texts += [x.get('example', '').split(' – ')[0] for x in c.get('comparison', [])]
        for x in c.get('comparison', []):
            if ' – ' not in x.get('example', ''): errs.append(f'comparison bez " – ": {x.get("word")}')
        for t in es_texts:
            for e in pairs(t): errs.append(f'{e}: {t}')
            b = spell(t)
            if b: errs.append(f'Hunspell: {b} ← {t}')
        if len(set(es_texts)) != len(es_texts): errs.append('dublēts spāņu teikums')
        lv_texts = c.get('explanation', []) + c.get('tip', []) + c.get('important', []) + [e.get('lv', '') for e in c.get('examples', [])]
        for t in lv_texts:
            if re.search(r'[äöß]|(?<!g)ü', t): errs.append(f'vācu burti LV tekstā: {t[:60]}')
        alltext = json.dumps({k: c[k] for k in c if k not in ('forms', 'id', 'check')}, ensure_ascii=False).lower()
        for fm in c.get('forms', []):
            if fm.lower() not in alltext: errs.append(f'forma nav tekstā: {fm}')
        if errs:
            n_err += 1
            print(f'{cid} {c.get("es")}:'); [print('   ', e) for e in errs]
    print(f'{path}: {len(cards)} kartītes, ar piezīmēm {n_err}')
    return n_err

if __name__ == '__main__':
    tot = 0
    for p in sys.argv[1:]:
        exp = None
        d = p.replace('/lv/', '/darbs/')
        if os.path.exists(d):
            exp = [x['id'] for x in json.load(open(d))]
        tot += check(p, exp)
    sys.exit(1 if tot else 0)
