#!/usr/bin/env python3
"""tokscan_nl.py [k-NN …] — gala skenēšana: visi NL kartīšu vārdi, kas nav data/nl un lang/nl, pret Woordenlijst (nl_wdl.py).
Izdrukā NEI vārdus (ar kartītes id un biežumu) un JA vārdus, kam visas lemmas ir novecojušas vai kam ir taalvariant (beļģismi u. c.).
Spāņu vārdus (kartītes forms/es/salīdzinājumi) un īpašvārdus teikuma vidū izlaiž."""
import glob, json, re, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, nl_wdl
R = '/home/claude/de-lv-app'; E = R + '/courses/es'
known = set()
for f in glob.glob(E + '/lang/nl/*.tsv'): known |= {w.lower() for w in C.toks(open(f, encoding='utf-8').read())}
if '--all' not in sys.argv:
    for f in glob.glob(R + '/data/nl/[abc][12].js'): known |= {w.lower() for w in C.toks(open(f, encoding='utf-8').read())}
ks = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/nl/k-*.json'))
where = defaultdict(list)
for k in ks:
    LV = {c['id']: ' '.join(v for _, v in C.texts(c)) for c in json.load(open(f'{E}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in json.load(open(f'{E}/cards/nl/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c) | set(x.lower() for x in C.toks(LV[c['id']]))
        for fld, t in C.texts(c):
            for m in C.WORD.finditer(t):
                w = m.group(); lw = w.lower()
                if lw in S or lw in known or len(w) < 2: continue
                if w[:1].isupper() and m.start() > 0 and not re.search(r'[.!?:“”—–]\s*$', t[:m.start()]): continue
                where[lw].append(f"{c['id']} {fld}")
ws = sorted(where); print('vārdi', len(ws), file=sys.stderr)
with ThreadPoolExecutor(6) as ex:
    for w, r in zip(ws, ex.map(nl_wdl.look, ws)):
        tag = None
        if r is None: tag = '???'
        elif not r: tag = 'NEI'
        elif all(d['arch'] for d in r): tag = 'NOVECOJIS'
        elif all(d['variant'] not in ('', '-') for d in r): tag = 'VARIANTS ' + r[0]['variant']
        if tag: print(tag, w, len(where[w]), '; '.join(where[w][:3]), sep='\t', flush=True)
