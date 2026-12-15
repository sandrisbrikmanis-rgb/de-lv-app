#!/usr/bin/env python3
"""sweep_lt.py [k-NN …] — LT sistemātiskie labojumi skaidrojumos/padomos: „nurodoma su prielinksniu X” → „nurodoma prielinksniu X”;
„Kasdien X – Y” (LV „Ikdienā X — Y”) → „Kasdienėje kalboje X – Y”; „Prieš asmenį vartojamas …” → „Prieš asmenį reiškiantį žodį vartojamas …”.
Izdrukā arī violetos, kas ir tikai palīgvārds (kad, būti, tai). Labojumus pieraksta /home/claude/w/review_c8_claude.tsv."""
import glob, json, os, re, sys
E = '/home/claude/de-lv-app/courses/es'
ks = sys.argv[1:] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/lt/k-*.json'))
R = [(r'((?:[Nn]urodom|[Rr]eiškiam|[Žž]ymim)(?:a|as|os|i)) su (prielinksniu)', r'\1 \2'), (r'(?<![^\W\d_])Kasdien(?= (?:[^\W\d_]+ ){0,3}– )', 'Kasdienėje kalboje'),
     (r'([Pp]rieš asmenį) (vartojam)', r'\1 reiškiantį žodį \2')]
out = []
for k in ks:
    p = f'{E}/cards/lt/{k}.json'; D = json.load(open(p, encoding='utf-8')); ch = False
    for c in D:
        for sec in ('explanation', 'tip', 'important'):
            for i, t in enumerate(c[sec]):
                n = t
                for a, b in R: n = re.sub(a, b, n)
                if n != t: c[sec][i] = n; ch = True; out.append(f"{c['id']}\t{sec}[{i}]\t{t}\t{n}\tsistemātisks (mācības 50, 54, 55)")
                for w in (c['sectionAccents'][sec][i] or {}).get('purple', []):
                    if w.lower() in ('kad', 'būti', 'tai', 'ir', 'nėra', 'yra', 'su', 'ne'): print('VIOLETAIS?', k, c['id'], f'{sec}[{i}]', w, '|', n[:110])
        for i, e in enumerate(c['examples']):
            for w in (c['sectionAccents']['examples'][i].get('lv') or {}).get('purple', []):
                if w.lower() in ('kad', 'būti', 'tai', 'ir', 'yra', 'su', 'ne'): print('VIOLETAIS?', k, c['id'], f'examples[{i}]', w, '|', e['es'], '|', e['lv'])
    if ch: json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if out: open('/home/claude/w/review_c8_claude.tsv', 'a', encoding='utf-8').write('\n'.join(out) + '\n')
print('laboti', len(out))
