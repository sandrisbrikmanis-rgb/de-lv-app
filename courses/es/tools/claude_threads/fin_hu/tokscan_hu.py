#!/usr/bin/env python3
"""tokscan_hu.py [--net] [k-NN …] — gala skenēšana: visi HU kartīšu vārdi. NEI — hunspell formu nepieņem; SAL — saliktenis, kura lemmas nav data/hu un lang/hu;
--net: SAL vārdus pārbauda helyesiras.mta.hu („Helyes-e így?”, 4 pavedieni) un izdrukā tikai tos, ko tur nepazīst. Otrs virziens: blakus vārdu pāri, ko hunspell zina arī kā vienu vārdu (KÜLÖN)."""
import glob, json, re, subprocess, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, hu_ord as H
E = '/home/claude/de-lv-app/courses/es'; HE = E + '/tools/claude_threads/hu_hely.py'
known = set()
for f in glob.glob(E + '/lang/hu/*.tsv') + glob.glob('/home/claude/de-lv-app/data/hu/[abc][12].js'): known |= {w.lower() for w in C.toks(open(f, encoding='utf-8').read())}
ks = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/hu/k-*.json'))
bad, comp, pair = defaultdict(list), defaultdict(list), defaultdict(list); X = []
for k in ks:
    LV = {c['id']: ' '.join(v for _, v in C.texts(c)) for c in json.load(open(f'{E}/cards/lv/{k}.json', encoding='utf-8'))}
    for c in json.load(open(f'{E}/cards/hu/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c) | {x.lower() for x in C.toks(LV[c['id']])}
        for fld, t in C.texts(c): X.append((c['id'], fld, t, S))
H.preload({w for x in X for w in C.toks(x[2])})
P = {a + b for x in X for a, b in re.findall(r'(?=(?<![^\W\d_])([a-záéíóöőúüű]{3,}) ([a-záéíóöőúüű]{3,})(?![^\W\d_]))', x[2])}; H.preload(P)
for i, fld, t, S in X:
    for w in C.toks(t):
        if w.lower() in S or len(w) < 2: continue
        an = H.look(w)
        if not H.spell(w): bad[w].append(f'{i} {fld}')
        elif an and all(a['comp'] for a in an) and w.lower() not in known: comp[w.lower()].append(f'{i} {fld}')
    for a, b in re.findall(r'(?=(?<![^\W\d_])([a-záéíóöőúüű]{3,}) ([a-záéíóöőúüű]{3,})(?![^\W\d_]))', t):
        an = H.look(a + b)
        if a not in S and b not in S and an and all(not x['comp'] and x['pos'] in ('noun', 'adj', 'adv') and not x['pre'] for x in an): pair[a + ' ' + b].append(f'{i} {fld}')
for w in sorted(bad, key=str.lower): print('NEI', w, len(bad[w]), '; '.join(bad[w][:3]), sep='\t')
for w in sorted(pair): print('KÜLÖN', w, len(pair[w]), '; '.join(pair[w][:3]), sep='\t')
L = sorted(comp); print('salikteņi ārpus data/lang', len(L), file=sys.stderr)
if '--net' in sys.argv:
    def q(w): return w, subprocess.run([sys.executable, HE, w], capture_output=True, text=True).stdout
    with ThreadPoolExecutor(4) as ex: R = dict(ex.map(q, L))
    L = [w for w in L if ': helyes' not in R[w]]
for w in L: print('SAL', w, len(comp[w]), '; '.join(comp[w][:3]), sep='\t')
