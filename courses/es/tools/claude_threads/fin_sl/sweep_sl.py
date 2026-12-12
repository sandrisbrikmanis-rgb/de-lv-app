#!/usr/bin/env python3
"""sweep_sl.py — sistemātiski prievārda + spāņu vārda labojumi visos cards/sl/k-*.json (tikai tulkotajos laukos)."""
import json, re, glob, sys
WRITE = "--write" in sys.argv
ES = '/home/claude/de-lv-app/courses/es'
P = r'(yo|tú|él|ella|usted|nosotros|vosotros|ellos|ellas|ustedes)'
RULES = [
    (re.compile(r'(?<![^\W\d_])za ' + P + r'(,? (?:in|ali) )' + P + r'(?![^\W\d_])'), r'za osebi \1\2\3'),
    (re.compile(r'(?<![^\W\d_])za ' + P + r'(?![^\W\d_])'), r'za osebo \1'),
    (re.compile(r'(?<![^\W\d_])([Zz]) ([aeiouy])(?=[\s).,:;])'), lambda m: ('S' if m.group(1) == 'Z' else 's') + ' črko ' + m.group(2)),
    (re.compile(r'(?<![^\W\d_])([Ss]) ([bcdfghjklmnpqrstvwxz])(?=[\s).,:;])'), lambda m: m.group(1) + ' črko ' + m.group(2)),
    (re.compile(r'(?<![^\W\d_])pred ([aeiou], [aeiou](?:,? (?:in|ali) [aeiou]|, [aeiou])*)(?![^\W\d_])'), r'pred samoglasniki \1'),
    (re.compile(r'(?<![^\W\d_])([Ss]) črko (\w+) in (\w+)(?![^\W\d_])'), r'\1 črkama \2 in \3'),
    (re.compile(r'pred samoglasniki ([aeiou])(,| in| ali) ([aeiou])(?![^\W\d_]|, [aeiou])'), lambda m: f'pred samoglasnikoma {m.group(1)} in {m.group(3)}'),
    (re.compile(r'(?<![^\W\d_])s qu(?![^\W\d_])'), r's črkama qu'),
    (re.compile(r'(?<![^\W\d_])pred nos(?![^\W\d_])'), r'pred zaimkom nos'),
    (re.compile(r'(?<![^\W\d_])v paru z de(?![^\W\d_])'), r'v paru s predlogom de'),
]
n = 0; log = []
def fix(t, cid, k):
    global n
    for rx, rep in RULES:
        new = rx.sub(rep, t)
        if new != t: n += 1; log.append(f'{cid}\t{k}\t{t[:70]}\t→\t{new[:80]}'); t = new
    return t
for f in sorted(glob.glob(ES + '/cards/sl/k-*.json')):
    D = json.load(open(f, encoding='utf-8'))
    for c in D:
        for k in ('explanation', 'tip', 'important'):
            c[k] = [fix(t, c['id'], k) for t in c[k]]
        for e in c['examples']: e['lv'] = fix(e['lv'], c['id'], 'ex')
        for x in c['comparison']:
            x['meaning'] = fix(x['meaning'], c['id'], 'meaning')
            es, sl = x['example'].split(' – ', 1); x['example'] = es + ' – ' + fix(sl, c['id'], 'cex')
    if WRITE: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(log)); print('kopā', n)
