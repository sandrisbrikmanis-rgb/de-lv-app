#!/usr/bin/env python3
"""apply_review.py <l> TAG k-NN k-MM ... — ievieš review_TAG.tsv (teksts, ar fix_cards_text.py uz kopijas) un review_TAG_accents.tsv (violetie) tikai norādītajos failos."""
import json, os, re, shutil, subprocess, sys
L, tag, files = sys.argv[1], sys.argv[2], sys.argv[3:]
ES = '/home/claude/de-lv-app/courses/es'; T = f'/home/claude/tmpfix_{tag}'
shutil.rmtree(T, ignore_errors=True); os.makedirs(T + '/cards/' + L); os.makedirs(T + '/tools')
shutil.copy(ES + '/tools/fix_cards_text.py', T + '/tools/')
for f in files: shutil.copy(f'{ES}/cards/{L}/{f}.json', f'{T}/cards/{L}/')
rev = f'/home/claude/w/review_{tag}.tsv'
fx = f'/home/claude/w/fix_{tag}.tsv'
with open(rev, encoding='utf-8') as a, open(fx, 'w', encoding='utf-8') as b:
    for line in a:
        p = line.rstrip('\n').split('\t')
        if len(p) >= 4 and re.match(r'^[abc][12]:\d+$', p[0]): b.write('\t'.join(p[:4]) + '\n')
_r = subprocess.run(['python3', T + '/tools/fix_cards_text.py', L, fx], capture_output=True, text=True); print(_r.stdout.strip())
if _r.returncode: sys.exit('fix_cards_text KĻŪDA — nekas nav ierakstīts:\n' + _r.stderr.strip()[-800:])
D = {f: json.load(open(f'{T}/cards/{L}/{f}.json', encoding='utf-8')) for f in files}
C = {c['id']: c for d in D.values() for c in d}
def whole(t, w): return re.search(r'(?<![^\W\d_])' + re.escape(w) + r'(?![^\W\d_])', t) is not None
acc = f'/home/claude/w/review_{tag}_accents.tsv'; na = 0
if os.path.exists(acc):
    for line in open(acc, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 4 or p[0] not in C: continue
        cid, secx, sub, js = p[:4]
        m = re.match(r'(\w+)\[(\d+)\]', secx); sec, i = m.group(1), int(m.group(2))
        c = C[cid]; v = c[sec][i]; t = v[sub] if sub != '-' else v
        terms = json.loads(js); ok = [x for x in terms if whole(t, x)]
        if len(ok) < len(terms): print('NAV TEKSTĀ', cid, secx, sub, [x for x in terms if x not in ok])
        a = c['sectionAccents'][sec][i]
        if sub != '-': a = a.setdefault(sub, {})
        if ok: a['purple'] = ok
        else: a.pop('purple', None)
        na += 1
for f, d in D.items(): json.dump(d, open(f'{ES}/cards/{L}/{f}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('akcentu rindas', na)
