#!/usr/bin/env python3
"""tokscan_et.py [--net] [k-NN …] — gala skenēšana: visi ET kartīšu vārdi. (1) NEI — Vabamorf formu nepazīst; (2) LIIT — saliktenis (Vabamorf pieņem jebkuru), kura lemmas nav data/et un lang/et;
--net: LIIT lemmas pārbauda Sõnaveebā (8 pavedieni) un izdrukā tikai tās, kuru tur NAV."""
import glob, json, re, subprocess, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, et_ord
E = '/home/claude/de-lv-app/courses/es'; H = E + '/tools/claude_threads/et_sv.py'
known = set()
for f in glob.glob(E + '/lang/et/*.tsv') + glob.glob('/home/claude/de-lv-app/data/et/[abc][12].js'): known |= {w.lower() for w in C.toks(open(f, encoding='utf-8').read())}
ks = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/et/k-*.json'))
where, comp = defaultdict(list), defaultdict(list)
for k in ks:
    LV = {c['id']: ' '.join(v for _, v in C.texts(c)) for c in json.load(open(f'{E}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in json.load(open(f'{E}/cards/et/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c) | {x.lower() for x in C.toks(LV[c['id']])}
        for fld, t in C.texts(c):
            for w in C.toks(t):
                if w.lower() in S or len(w) < 2: continue
                an = et_ord.look(w)
                if not an and not et_ord.spell(w): where[w].append(f"{c['id']} {fld}")
                elif an and all('_' in a[3] for a in an) and w.lower() not in known and not any(a[0].lower() in known for a in an): comp[an[0][0]].append(f"{c['id']} {fld} {w}")
for w in sorted(where, key=str.lower): print('NEI', w, len(where[w]), '; '.join(where[w][:3]), sep='\t')
L = sorted(comp, key=str.lower); print('salikteņi ārpus data/lang', len(L), file=sys.stderr)
if '--net' in sys.argv:
    def q(w): return w, subprocess.run([sys.executable, H, w], capture_output=True, text=True).stdout.split('\t')[1:2]
    with ThreadPoolExecutor(8) as ex: R = dict(ex.map(q, L))
    L = [w for w in L if not (R[w] and R[w][0].startswith('JA'))]
for w in L: print('LIIT', w, len(comp[w]), '; '.join(comp[w][:3]), sep='\t')
