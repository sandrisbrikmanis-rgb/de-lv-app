#!/usr/bin/env python3
"""Pārbauda varianta slāni courses/es/variants/<v>/ pret spāņu kursu.
Lietošana: python3 courses/es/tools/check_variant.py [mx]   (izejas kods 1, ja ir kļūdas)
Palaiž pēc katra labojuma lang/lv/vardi.tsv `es` kolonnā, sentences-es.tsv, cards/ spāņu daļā vai varianta failos.
Kartītes (kartites.tsv, ja ir): `es` jāsakrīt ar kartīšu tekstu visās valodās, jo tulkojumi paliek kopīgi.
Pareizrakstība (nav obligāta): pip install spylls; Hunspell es_MX.dic/.aff mapē $MX_HUNSPELL (noklusējums /home/claude/cache/mx)."""
import csv, glob, json, os, re, sys
ES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
V = sys.argv[1] if len(sys.argv) > 1 else 'mx'
D = os.path.join(ES, 'variants', V)
VEIDI, DROSIBA = {'M', 'P', 'R'}, {'A', 'B'}
err, warn = [], []
def tsv(p): return list(csv.DictReader(open(p, encoding='utf8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
def check(rows, key, base, name):
    seen = set()
    for r in rows:
        k = r[key]; w = f'{name} {k}'
        if k in seen: err.append(f'{w}: atkārtojas')
        seen.add(k)
        if k not in base: err.append(f'{w}: kursā nav tāda numura'); continue
        if r['es'] != base[k]: err.append(f"{w}: kursā tagad „{base[k]}”, variantā „{r['es']}” — variants jāpārskata")
        if not r['mx'].strip() or r['mx'] == r['es']: err.append(f'{w}: tukšs vai tāds pats kā Spānijas vārds')
        if r['mx'] != r['mx'].strip() or '  ' in r['mx']: err.append(f'{w}: liekas atstarpes')
        if r['veids'] not in VEIDI or r['drosiba'] not in DROSIBA or not r['avots'].strip(): err.append(f'{w}: veids, drošība vai avots')
vardi, teik = tsv(os.path.join(D, 'vardi.tsv')), tsv(os.path.join(D, 'teikumi.tsv'))
check(vardi, 'id', {r['id']: r['es'] for r in tsv(os.path.join(ES, 'lang', 'lv', 'vardi.tsv'))}, 'vārds')
check(teik, 'idx', {r['idx']: r['es'] for r in tsv(os.path.join(ES, 'sentences', 'sentences-es.tsv'))}, 'teikums')
for r in vardi:
    a = r['mx'].split(' • ')
    if len(a) > 2: err.append(f"vārds {r['id']}: vairāk par 2 vārdiem (R1)")
    if len(set(a)) < len(a): err.append(f"vārds {r['id']}: divreiz viens vārds")
    if re.search(r'[()]', r['mx']): err.append(f"vārds {r['id']}: iekavas")
kart = []
KP = os.path.join(D, 'kartites.tsv')
if os.path.exists(KP):
    kart = tsv(KP); pam = {(r['es'], r['mx']) for r in tsv(os.path.join(D, 'kartites-pamati.tsv'))}
    seen = set(); mxv = {r['id']: r['mx'] for r in vardi}
    for r in kart:
        k = (r['id'], r['lauks']); w = f"kartīte {r['id']} {r['lauks']}"
        if k in seen: err.append(f'{w}: atkārtojas')
        seen.add(k)
        if not r['mx'].strip() or r['mx'] == r['es'] or r['mx'] != r['mx'].strip() or '  ' in r['mx']: err.append(f'{w}: tukšs, nemainīts vai liekas atstarpes')
        if r['veids'] not in VEIDI or r['drosiba'] not in DROSIBA: err.append(f'{w}: veids vai drošība')
        if r['lauks'] == 'es':
            if mxv.get(r['id']) != r['mx']: err.append(f'{w}: nesakrīt ar vardi.tsv')
        elif not r['pamats'] or any(tuple(x.split(' → ', 1)) not in pam for x in r['pamats'].split('; ')): err.append(f'{w}: pamata nav kartites-pamati.tsv')
        if r['lauks'][0] in 'ec' and r['lauks'] != 'es' and r['es'][-1] != r['mx'][-1]: err.append(f'{w}: cita beigu pieturzīme')
    need = {i for i, _ in seen}
    langs = [l for l in sorted(os.listdir(os.path.join(ES, 'cards'))) if l != 'darbs' and os.path.isdir(os.path.join(ES, 'cards', l))]
    for lang in langs:
        C = {c['id']: c for f in glob.glob(os.path.join(ES, 'cards', lang, 'k-*.json')) for c in json.load(open(f, encoding='utf8')) if c['id'] in need}
        for r in kart:
            c, l = C.get(r['id']), r['lauks']
            if not c: err.append(f"{lang} kartīte {r['id']}: nav"); continue
            b = c['es'] if l == 'es' else ' | '.join(c['forms']) if l == 'forms' else c['examples'][int(l[1])]['es'] if l[0] == 'e' else c['comparison'][int(l[1])]['word'] if l[0] == 'w' else c['comparison'][int(l[1])]['example'].split(' – ', 1)[0]
            if b != r['es']: err.append(f"{lang} kartīte {r['id']} {l}: kartītē „{b}”, variantā „{r['es']}”")
    for i in {r['id'] for r in kart if r['lauks'] != 'es'} & set(mxv):
        if (i, 'es') not in seen: err.append(f'kartīte {i}: trūkst galvenā vārda')
KL = {(r['id'], r['lauks']): r['mx'] for r in kart}; SKEL = {}
TF = sorted(glob.glob(os.path.join(D, 'teksti', '*.json')))
for p in TF:
    l = os.path.basename(p)[:-5]; X = json.load(open(p, encoding='utf8'))
    C = {c['id']: c for f in glob.glob(os.path.join(ES, 'cards', l, 'k-*.json')) for c in json.load(open(f, encoding='utf8')) if c['id'] in X}
    SKEL[l] = {(i, k, n if k == 'comparison' else 0) for i, x in X.items() for k in x for n in (x[k] if k == 'comparison' else [0])}
    for i, x in X.items():
        w = f'teksti/{l} {i}'
        if i not in C: err.append(f'{w}: nav kartītes'); continue
        for k in ('explanation', 'tip', 'important'):
            if k in x and (len(x[k]) != len(C[i][k]) or not all(s.strip() for s in x[k])): err.append(f'{w} {k}: skaits vai tukšs')
            for s in x.get(k, []):
                if re.search(r'\?\?T|[{}¤§]|  ', s): err.append(f'{w} {k}: sagataves zīmes „{s}”')
        if l == 'lv' and 'explanation' in x and not x['explanation'][0].startswith('Galvenā doma:'): err.append(f'{w}: nesākas ar „Galvenā doma:”')
        for n, q in x.get('comparison', {}).items():
            if n not in '012' or not q['meaning'].strip(): err.append(f'{w}: salīdzinājums {n}')
            if 'word' in q and (' – ' not in q['example'] or (i, 'c' + n) in KL or (i, 'w' + n) in KL): err.append(f'{w}: salīdzinājums {n} ir arī kartites.tsv vai bez tulkojuma')
if TF:
    if sorted(SKEL) != sorted(langs): err.append('teksti: trūkst valodu ' + ' '.join(set(langs) - set(SKEL)))
    for l in SKEL:
        if SKEL[l] != SKEL['lv']: err.append(f'teksti/{l}: lauki atšķiras no lv')
    print(f"Kartīšu teksti: {len({i for i, _, _ in SKEL['lv']})} kartītes, {len(SKEL)} valodas")
VP = os.path.join(D, 'verbi.json')
if os.path.exists(VP):
    J = json.load(open(VP, encoding='utf8')); VS = {v['infinitivo']: v for v in json.load(open(os.path.join(ES, 'verbs', 'verbs-es.json'), encoding='utf8'))}
    I = tsv(os.path.join(D, 'verbi-izmainas.tsv')); mxv = {r['id']: r['mx'].split(' • ') for r in vardi}
    if len(J['personas']) != 5 or len(J['verbi']) != len(VS) + sum(r['darbiba'] == 'pieliek' for r in I): err.append('verbi: skaits — palaid tools/gen_verbs_mx.py')
    for r in I:
        if r['mx'] not in mxv.get(r['id'], []): err.append(f"verbi {r['mx']}: nesakrīt ar vardi.tsv {r['id']}")
    for v in J['verbi']:
        w = f"verbi {v['infinitivo']}"; b = VS.get(v['infinitivo'])
        if v['id'] in mxv and v['infinitivo'] not in mxv[v['id']]: err.append(f"{w}: vardi.tsv {v['id']} ir „{' • '.join(mxv[v['id']])}”")
        if len(v['table']) != 5: err.append(f'{w}: laiki')
        for k, x in v['table'].items():
            if len(x) != 5: err.append(f'{w} {k}: personas')
            if b and x != b['table'][k][:4] + b['table'][k][5:]: err.append(f'{w} {k}: atšķiras no verbs-es.json — palaid tools/gen_verbs_mx.py')
            if any(re.search(r'(áis|éis|steis|ais)$|^os ', y) for y in x if y not in ('dais', 'vais')): err.append(f'{w} {k}: vosotros forma')
    for l in sorted(os.listdir(os.path.join(ES, 'lang'))):
        q = os.path.join(D, 'verbi-lang', l + '.tsv'); Q = tsv(q) if os.path.exists(q) else []
        if [r['es'] for r in Q] != [r['mx'] for r in I] or not all((x or '').strip() for r in Q for x in r.values()): err.append(f'verbi-lang/{l}: trūkst rindu vai tukšs')
    print(f"Darbības vārdi: {len(J['verbi'])}")
FP = os.path.join(D, 'vardi-formas.tsv')
if os.path.exists(FP):
    F = tsv(FP); mxw = {r['id']: r['mx'] for r in vardi}
    for r in F:
        w = f"vardi-formas {r['id']}"; n = r['mx'].count(' • ')
        if mxw.get(r['id']) != r['mx']: err.append(f'{w}: nesakrīt ar vardi.tsv')
        if r['artikuls'].count(' • ') != n or r['dzimte'].count(' • ') != n or (r['daudzskaitlis'] and r['daudzskaitlis'].count(' • ') != n): err.append(f'{w}: daļu skaits')
        if r['daudzskaitlis'] and not all(re.match(r'(los|las|los/las) \S', x) for x in r['daudzskaitlis'].split(' • ')): err.append(f'{w}: daudzskaitļa artikuls')
    for i in {i for i, m in mxw.items() if re.match(r'(el|la|los|las|el/la) ', m)} - {r['id'] for r in F}: err.append(f'vardi-formas {i}: trūkst')
    print(f'Lietvārdu formas: {len(F)}')
def nr(r): return r.get('idx') or (r['id'] + (' ' + r['lauks'] if 'lauks' in r else ''))
for r in vardi + teik + kart:
    if re.search(r'\b(vosotr[oa]s|vuestr[oa]s?|os|sois|\w{2,}(?:áis|éis))\b', r['mx'], re.I): err.append(f"{nr(r)}: vosotros/vuestro")
    if re.search(r'\b(a|de) el [a-zñ]', r['mx']): err.append(f"{nr(r)}: a el / de el")
try:
    from spylls.hunspell import Dictionary
    H = Dictionary.from_files(os.path.join(os.environ.get('MX_HUNSPELL', '/home/claude/cache/mx'), 'es_MX'))
    for r in vardi + teik + kart:
        for t in re.findall(r"[^\W\d_]+", r['mx']):
            if not (H.lookup(t) or H.lookup(t.lower())): warn.append(f"{nr(r)}: „{t}” nav es_MX vārdnīcā")
except Exception as e: print('Pareizrakstība izlaista:', e)
if kart: print(f'Kartītes salīdzinātas {len(langs)} valodās')
print(f'{V}: {len(vardi)} vārdi, {len(teik)} teikumi, {len(kart)} kartīšu vietas {len({r['id'] for r in kart})} kartītēs; kļūdas {len(err)}, brīdinājumi {len(warn)}')
for x in err: print('E', x)
for x in warn: print('W', x)
sys.exit(1 if err else 0)
