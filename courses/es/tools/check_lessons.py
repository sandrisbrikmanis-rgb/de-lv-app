#!/usr/bin/env python3
"""Pārbauda nodarbības un gramatikas lapas (lessons/lv/*.json) un Meksikas atšķirības (variants/mx/lessons/lv/).
Lietošana: python3 courses/es/tools/check_lessons.py   (izejas kods 1, ja ir kļūdas)
LV tekstā spāņu vārdus liek starp zvaigznītēm (*el*); lietotnē tos rāda treknrakstā.
Pareizrakstība: hunspell; mapē $HS jābūt es.dic/.aff, es_mx.dic/.aff, lv.dic/.aff (bez tām šo daļu izlaiž un par to ziņo)."""
import copy, csv, glob, json, os, re, subprocess, sys
ES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HS = os.environ.get('HS', '/home/claude/cache/hs')
err, info = [], []
def items(d):
    for s in d['sections']:
        for g in s['groups']: yield from g['items']
def variant(d, mx):
    d = copy.deepcopy(d)
    for s in d['sections']:
        for g in s['groups']:
            if g.get('id') in mx: g.update(mx[g['id']] or {})
            g['items'] = [{**i, **(mx.get(i['id']) or {})} for i in g['items'] if not (i['id'] in mx and mx[i['id']] is None)]
    return d
def es_texts(i):
    t = [i[k] for k in ('es', 'answer') if k in i] + i.get('also', []) + [e[0] for e in i.get('ex', [])] + re.findall(r'\*([^*]+)\*', i['lv'] if 'lv' in i else '')
    return t
def lv_texts(d):
    t = [d['title'], d['intro']]
    for s in d['sections']:
        t += [s['title'], s.get('intro', '')] + [g.get('title', '') for g in s['groups']] + [i.get('rule', '') for g in s['groups'] for i in g['items']]
    t += [i['lv'] for i in items(d) if 'lv' in i]
    for x in t:
        if x.count('*') % 2: err.append(f"{d['id']}: nepāra * – {x}")
    return [re.sub(r'\*[^*]+\*', ' ', x) for x in t]
WORD = re.compile(r'[^\W\d_]+')
def spell(words, dic):
    p = os.path.join(HS, dic)
    if not os.path.exists(p + '.dic'): info.append(f'{dic}: vārdnīcas nav, pareizrakstība NAV pārbaudīta'); return set()
    r = subprocess.run(['hunspell', '-i', 'utf-8', '-d', p, '-l'], input='\n'.join(sorted(words)), capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C.UTF-8'})
    if r.returncode: err.append(f'hunspell {dic}: {r.stderr[:200]}')
    return set(r.stdout.split())
kurss = {}
for r in csv.DictReader(open(os.path.join(ES, 'lang/lv/vardi.tsv'), encoding='utf8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE):
    for w in WORD.findall(r['es'].lower()): kurss[w] = min(kurss.get(w, 'ZZ'), r['level'])
for r in csv.DictReader(open(os.path.join(ES, 'variants/mx/vardi.tsv'), encoding='utf8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE):
    for w in WORD.findall(r['mx'].lower()): kurss.setdefault(w, 'MX')
for f in sorted(glob.glob(os.path.join(ES, 'lessons/lv/*.json'))):
    n = os.path.basename(f); d = json.load(open(f, encoding='utf8'))
    m = os.path.join(ES, 'variants/mx/lessons/lv', n); mx = json.load(open(m, encoding='utf8')) if os.path.exists(m) else {}
    base = {i['id']: i for i in items(d)}
    base.update({g['id']: g for s in d['sections'] for g in s['groups'] if 'id' in g})
    ids = [i['id'] for i in items(d)]
    if len(ids) != len(set(ids)): err.append(f'{n}: atkārtojas id')
    for k, v in mx.items():
        if k not in base: err.append(f'{n} MX {k}: pamatā nav'); continue
        for a, b in (v or {}).items():
            if base[k].get(a) == b: err.append(f'{n} MX {k}.{a}: tāds pats kā Spānijā')
    for var, D in (('ES', d), ('MX', variant(d, mx))):
        esw, lvw = set(), set()
        for i in items(D):
            for t in es_texts(i):
                if t.count('¿') != t.count('?') or t.count('¡') != t.count('!'): err.append(f"{n} {var} {i['id']}: ¿? vai ¡! – {t}")
                if t != t.strip() or '  ' in t: err.append(f"{n} {var} {i['id']}: atstarpes")
                esw |= set(WORD.findall(t))
            if i.get('type') == 'fill':
                pat = re.escape(i['es']).replace(re.escape('...'), r'[^\W\d_]+(?: [^\W\d_]+)?')
                if i['es'].count('...') != 1 or not re.fullmatch(pat, i['answer']): err.append(f"{n} {var} {i['id']}: atbilde neatbilst uzdevumam")
            if var == 'MX' and any(re.search(r'\b(vosotr[oa]s|sois|vuestr\w+|os)\b', t, re.I) for t in es_texts({k: v for k, v in i.items() if k != 'lv'})): err.append(f"{n} MX {i['id']}: palicis vosotros")
        for t in lv_texts(D): lvw |= set(WORD.findall(t))
        if var == 'ES': pamata = esw
        bad = spell(esw, 'es' if var == 'ES' else 'es_mx')
        if bad: info.append(f'{n} {var} spāņu vārdi, ko vārdnīca nepazīst: ' + ', '.join(sorted(bad)))
        bad = spell(lvw - esw, 'lv')
        if bad: info.append(f'{n} {var} vārdi LV tekstā, ko latviešu vārdnīca nepazīst: ' + ', '.join(sorted(bad)))
        out = sorted(w for w in {x.lower() for x in esw} if kurss.get(w) not in ('A1', 'A2', 'MX'))
        info.append(f'{n} {var} nav A1/A2 sarakstā tieši šādā formā: ' + ', '.join(f"{w}{'('+kurss[w]+')' if w in kurss else ''}" for w in out))
        info.append(f'{n} {var}: {sum(1 for _ in items(D))} rindas')
print('\n'.join(info)); print('\n'.join('KĻŪDA ' + e for e in err)); print(f'Kļūdas: {len(err)}'); sys.exit(bool(err))
