#!/usr/bin/env python3
"""nn_ord.py ord … — vai vārds ir Nynorskordboka (ord.uib.no, dict=nn) kā lemma vai bøyingsform.
Izvade: ord<TAB>JA/NEI<TAB>lemmas (vārdšķira) — pirmā definīcija.  Kešs /home/claude/cache/nn/api.
  --bm  — meklē Bokmålsordboka (dict=bm) — lai redzētu, vai forma ir bokmål, nevis nynorsk.
Piem.: python3 nn_ord.py aksentteikn hokjønn bøyast enno"""
import json, os, sys, subprocess, urllib.parse, hashlib

D = 'bm' if '--bm' in sys.argv else 'nn'
CACHE = f'/home/claude/cache/nn/api_{D}'
os.makedirs(CACHE, exist_ok=True)


def get(url):
    f = os.path.join(CACHE, hashlib.md5(url.encode()).hexdigest() + '.json')
    if os.path.exists(f):
        return json.load(open(f, encoding='utf-8'))
    r = subprocess.run(['curl', '-sS', '--max-time', '20', url], capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
    except Exception:
        return None
    json.dump(j, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return j


def first_def(a):
    def walk(x):
        if isinstance(x, dict):
            if x.get('type_') == 'explanation' and x.get('content'):
                return x['content']
            for v in x.values():
                r = walk(v)
                if r: return r
        elif isinstance(x, list):
            for v in x:
                r = walk(v)
                if r: return r
    return walk(a.get('body', {}).get('definitions', [])) or ''


for w in [a for a in sys.argv[1:] if not a.startswith('--')]:
    q = urllib.parse.quote(w)
    j = get(f'https://ord.uib.no/api/articles?w={q}&dict={D}&scope=ei') or {}
    ids = (j.get('articles') or {}).get(D) or []
    if not ids:
        print(f'{w}\tNEI'); continue
    out = []
    for i in ids[:3]:
        a = get(f'https://ord.uib.no/{D}/article/{i}.json') or {}
        lem = ','.join(l.get('lemma', '') for l in a.get('lemmas', []))
        pos = ''
        try:
            pos = a['lemmas'][0]['paradigm_info'][0]['tags'][0]
        except Exception:
            pass
        out.append(f'{lem} ({pos}) — {first_def(a)[:60]}')
    print(f'{w}\tJA\t' + ' | '.join(out))
