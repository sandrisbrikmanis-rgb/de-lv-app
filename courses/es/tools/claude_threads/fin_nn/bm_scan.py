#!/usr/bin/env python3
"""bm_scan.py k-NN … — gala skenēšana NN kartītēm: vārdi, kurus Hunspell nn_NO nepazīst UN Nynorskordboka nav (NEI),
bet Bokmålsordboka ir (JA) → iespējama bokmål forma. Izvada: vārds<TAB>id<TAB>lauks<TAB>konteksts.
Lieto ord.uib.no API (kešs /home/claude/cache/nn/api_*), spāņu vārdus (kartītes spāņu tokeni) izlaiž."""
import json, re, sys, os, subprocess, urllib.parse, hashlib
from spylls.hunspell import Dictionary
ES = '/home/claude/de-lv-app/courses/es'
H = Dictionary.from_files('/home/claude/cache/nn/nn_NO')
TOK = re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")


def api(d, w):
    url = f'https://ord.uib.no/api/articles?w={urllib.parse.quote(w)}&dict={d}&scope=ei'
    c = f'/home/claude/cache/nn/api_{d}'; os.makedirs(c, exist_ok=True)
    f = os.path.join(c, hashlib.md5(url.encode()).hexdigest() + '.json')
    if not os.path.exists(f):
        r = subprocess.run(['curl', '-sS', '--max-time', '20', url], capture_output=True, text=True)
        open(f, 'w', encoding='utf-8').write(r.stdout or '{}')
    try:
        return bool((json.load(open(f, encoding='utf-8')).get('articles') or {}).get(d))
    except Exception:
        return False


def texts(c):
    yield 'translation', c['translation']
    for s in ('explanation', 'tip', 'important'):
        for i, t in enumerate(c[s]): yield f'{s}[{i}]', t
    for i, e in enumerate(c['examples']): yield f'examples[{i}].lv', e['lv']
    for i, e in enumerate(c['comparison']):
        yield f'comparison[{i}].meaning', e['meaning']
        yield f'comparison[{i}].example', e['example'].split(' – ', 1)[-1]


seen = {}
for f in sys.argv[1:]:
    for c in json.load(open(f'{ES}/cards/nn/{f}.json', encoding='utf-8')):
        S = set()
        for x in [c['es']] + c['forms'] + [e['es'] for e in c['examples']] + [e['word'] for e in c['comparison']] + [e['example'].split(' – ')[0] for e in c['comparison']]:
            S |= {w.lower() for w in TOK.findall(x if isinstance(x, str) else '')}
        for k, t in texts(c):
            for w in TOK.findall(t):
                lw = w.lower()
                if lw in S or len(lw) < 3 or H.lookup(w) or H.lookup(lw): continue
                if lw not in seen:
                    seen[lw] = (not api('nn', lw)) and api('bm', lw)
                if seen[lw]:
                    print(f'{w}\t{c["id"]}\t{k}\t{t[:90]}')
