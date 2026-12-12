#!/usr/bin/env python3
"""sweep_gr.py [--dry] k-NN … — „με/χωρίς/για/από/μετά από/πριν από se” → „… το se”, „σε X” → „στο X” (spāņu vārds ≥ 2 burti,
nav burts/zilbe). Akcentus nemaina (violetie nav uz spāņu vārdiem)."""
import json, re, sys
sys.path.insert(0, '/home/claude/de-lv-app/courses/es/tools'); from check_cards_lang import GR_LETTERS
ES = '/home/claude/de-lv-app/courses/es'
dry = sys.argv[1] == '--dry'; files = sys.argv[2:] if dry else sys.argv[1:]
SKIP = {'Ud', 'Uds'}
R = re.compile(r'(?<![^\W\d_])(με|Με|χωρίς|Χωρίς|για|Για|από|Από|σε|Σε)(\s+)(?=[«“]?([A-Za-zÁÉÍÓÚÜÑáéíóúüñ][\wáéíóúüñ]*)(?![\w-]|/))')
def fix(t, log):
    def sub(m):
        w = m.group(3)
        if len(w) < 2 or w.lower() in GR_LETTERS or w in SKIP: return m.group(0)
        log.append(w)
        if m.group(1) in ('σε', 'Σε'): return ('στο' if m.group(1) == 'σε' else 'Στο') + m.group(2)
        return m.group(1) + m.group(2) + 'το '
    return R.sub(sub, t)
n = 0
for f in files:
    p = f'{ES}/cards/gr/{f}.json'; D = json.load(open(p, encoding='utf-8'))
    for c in D:
        def F(t):
            global n
            log = []; u = fix(t, log)
            if log: n += len(log); print(f, c['id'], '|', t[:90], '→', u[:90]) if dry else None
            return u
        c['translation'] = c['translation']
        for k in ('explanation', 'tip', 'important'): c[k] = [F(t) for t in c[k]]
        for e in c['examples']: e['lv'] = F(e['lv'])
        for x in c['comparison']:
            x['meaning'] = F(x['meaning']); a, b = x['example'].split(' – ', 1); x['example'] = a + ' – ' + F(b)
    if not dry: json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('kopā', n)
