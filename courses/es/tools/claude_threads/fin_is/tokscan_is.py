#!/usr/bin/env python3
"""tokscan_is.py [k-NN …] — gala skenēšana: visi IS kartīšu vārdi pret BÍN (bin_ord.look, bez tīkla, ~10 s).
Izdrukā NEI un SALIKTENIS vārdus (ar kartītes id un biežumu). Spāņu vārdus (kartītes forms/es/salīdzinājumi/LV teksts) izlaiž."""
import glob, json, re, sys
from collections import defaultdict
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, bin_ord
E = '/home/claude/de-lv-app/courses/es'
known = set()
for f in glob.glob(E + '/lang/is/*.tsv') + glob.glob('/home/claude/de-lv-app/data/is/[abc][12].js'): known |= {w.lower() for w in C.toks(open(f, encoding='utf-8').read())}
ks = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/is/k-*.json'))
where = defaultdict(list)
for k in ks:
    LV = {c['id']: ' '.join(v for _, v in C.texts(c)) for c in json.load(open(f'{E}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in json.load(open(f'{E}/cards/is/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c) | {x.lower() for x in C.toks(LV[c['id']])}
        for fld, t in C.texts(c):
            for w in C.toks(t):
                if w.lower() not in S and len(w) > 1: where[w].append(f"{c['id']} {fld}")
print('vārdi', len(where), file=sys.stderr)
for w in sorted(where, key=str.lower):
    s, m = bin_ord.look(w)
    if s != 'JA': print(s, w, (m[0].ord if m else '-'), len(where[w]), 'data/is' if w.lower() in known else '', '; '.join(where[w][:3]), sep='\t')
