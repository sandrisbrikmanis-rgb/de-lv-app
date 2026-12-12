#!/usr/bin/env python3
"""Teksta labojumi tulkotajās kartītēs ar akcentu saskaņošanu.
Lietošana: python3 tools/fix_cards_text.py <l> labojumi.tsv
labojumi.tsv: id <TAB> lauks (explanation[0], examples[3].lv, comparison[2].word, tip[1] …) <TAB> vecais <TAB> jaunais
Pēc aizvietošanas: akcentu termini, kas vairs nav tekstā, tiek aizstāti ar to pašu vārdu mazajiem/lielajiem burtiem
vai izmesti; comparison[].word maiņa atjauno green."""
import glob, json, os, re, sys
l, tsv = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = {p: json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(HERE, 'cards', l, 'k-*.json')))}
where = {c['id']: (p, c) for p, cs in files.items() for c in cs}
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
def fix_acc(rules, text):
    if not isinstance(rules, dict): return
    for col in list(rules):
        if not isinstance(rules[col], list): continue  # {'none': true}
        out = []
        for t in rules[col]:
            if not whole(text, t):
                for v in (t.lower(), t[:1].upper() + t[1:], t[:1].lower() + t[1:]):
                    if whole(text, v): t = v; break
                else: continue
            if t not in out: out.append(t)
        if out: rules[col] = out
        else: del rules[col]
touched = set(); n = 0
for line in open(tsv, encoding='utf-8'):
    if not line.strip() or line.startswith('#'): continue
    cid, field, old, new = line.rstrip('\n').split('\t')
    p, c = where[cid]
    m = re.fullmatch(r'(\w+)(?:\[(\d+)\])?(?:\.(\w+))?', field)
    sec, i, sub = m.group(1), m.group(2), m.group(3)
    obj = c[sec] if i is None else c[sec][int(i)]
    cur = obj if sub is None else obj[sub]
    if old not in cur: sys.exit(f'NAV ATRASTS {cid} {field}: {old!r}')
    val = cur.replace(old, new, 1)
    if i is None: c[sec] = val
    elif sub is None: c[sec][int(i)] = val
    else: obj[sub] = val
    A = c['sectionAccents']
    if sec == 'comparison' and sub == 'word': A['comparison'][int(i)]['word'] = {'green': [val]}
    elif sec == 'comparison' and sub == 'meaning': fix_acc(A['comparison'][int(i)].get('meaning'), val)
    elif sec == 'comparison': pass  # example — akcentus ģenerē renderētājs
    elif sec == 'examples': fix_acc(A['examples'][int(i)].get(sub), val)
    elif i is not None and sec in A: fix_acc(A[sec][int(i)], val)
    touched.add(p); n += 1
for p in touched:
    raw = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(json.dumps(files[p], ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else ''))
print(n, 'labojumi;', len(touched), 'faili')
