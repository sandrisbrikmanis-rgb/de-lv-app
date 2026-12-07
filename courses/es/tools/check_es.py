#!/usr/bin/env python3
"""Pārbauda Codex izvades partijas courses/es/work/out/es-NN.tsv pret ievadi un noteikumiem.
Lietošana: python3 courses/es/tools/check_es.py [NN ...]   (bez argumentiem — visas esošās izvades)
Vajag: pip install spylls; Hunspell es_ES failus mapē $ES_HUNSPELL (noklusējums /home/claude/es/cache)."""
import csv, sys, os, re, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, '..', 'work')
HEADER = ['id','de','es','es_article','es_gender','es_plural','pos','rule','card','note']
POS = {'n','v','adj','adv','pron','prep','conj','num','art','interj','expr'}
RULES = {'','R1','R2-SYN','R2-DUP','R3-EXPR','R3-SKIP'}
CARDS = {'','PAIR','FALSE','GENDER','FORM','ACCENT','USAGE'}
ART = {'el','la','los','las','el/la'}
GEN = {'m','f','mf'}

try:
    from spylls.hunspell import Dictionary
    HS = Dictionary.from_files(os.path.join(os.environ.get('ES_HUNSPELL','/home/claude/es/cache'),'es_ES'))
except Exception as e:
    print('BRĪDINĀJUMS: Hunspell nav pieejams:', e); HS = None
_hs = {}
def known(tok):
    if HS is None: return True
    if tok not in _hs:
        _hs[tok] = HS.lookup(tok) or HS.lookup(tok.lower())
    return _hs[tok]

F_SUF = ('ción','sión','dad','tad','tud','umbre','eza')
M_SUF = ('aje','miento','ismo')
F_O = {'mano','foto','moto','radio','libido','seo','nao','dinamo','polio'}
def exp_gender(w):
    w = w.lower().split()[0]
    if w.endswith(F_SUF): return 'f'
    if w.endswith(M_SUF): return 'm'
    if w.endswith('o') and w not in F_O: return 'm'
    return None

def split(s): return [p.strip() for p in s.split(' • ')] if s else []
def tokens(s): return [t for t in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:-[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*", s)]

def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        txt = f.read()
    probs = []
    if '\r' in txt: probs.append('CRLF rindu beigas')
    lines = txt.split('\n')
    if lines and lines[-1] == '': lines.pop()
    return [l.split('\t') for l in lines], probs

def check(nn):
    inp, _ = read(f'{WORK}/in/es-{nn}.tsv')
    out, probs = read(f'{WORK}/out/es-{nn}.tsv')
    E = collections.defaultdict(list)   # kļūdas
    W = collections.defaultdict(list)   # pārskatāmie
    if out[0] != HEADER: E['galvene'].append('|'.join(out[0]))
    ih = inp[0]; irows = [dict(zip(ih, r)) for r in inp[1:]]
    orows = []
    for i, r in enumerate(out[1:], 2):
        if len(r) != len(HEADER):
            E['kolonnu skaits'].append(f'rinda {i}: {len(r)}'); continue
        orows.append(dict(zip(HEADER, r)))
    if [r['id'] for r in orows] != [r['id'] for r in irows]:
        E['id secība/skaits'].append(f'ievadē {len(irows)}, izvadē {len(orows)}')
    imap = {r['id']: r for r in irows}
    # Vai rezultāts nav vienkārši pārkopēts es_old?
    def norm(s): return re.sub(r'^(el|la|los|las|un|una|unos|unas) ', '', s.strip().lower())
    same = sum(1 for r in orows if r['id'] in imap and
               [norm(x) for x in split(r['es'])] == [norm(x) for x in imap[r['id']]['es_old'].split('•')][:len(split(r['es']))] and
               len(imap[r['id']]['es_old'].split('•')) == len(split(r['es'])))
    changed_grp = sum(1 for r in orows if r['id'] in imap and imap[r['id']]['grp'] and
                      norm(split(r['es'])[0] if r['es'] else '') != norm(imap[r['id']]['es_old'].split('•')[0]))
    ngrp = sum(1 for r in irows if r['grp'])
    probs.append(f'| es = es_old: {same}/{len(orows)} ({100*same//max(1,len(orows))}%) | grupās mainīti: {changed_grp}/{ngrp}')
    for r in orows:
        k = f"{r['id']} {r['de']}"
        src = imap.get(r['id'])
        if src and src['de'] != r['de']: E['de nesakrīt'].append(k)
        es, art, gen, pl = split(r['es']), split(r['es_article']), split(r['es_gender']), split(r['es_plural'])
        if r['rule'] not in RULES: E['rule kods'].append(f"{k}: {r['rule']}")
        if r['card'] not in CARDS: E['card kods'].append(f"{k}: {r['card']}")
        if len(r['note']) > 120: W['note > 120'].append(k)
        for fld in ('es','es_plural','es_article'):
            if re.search(r"[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ ,/'•¡!¿?.-]", r[fld]): E['neatļautas zīmes '+fld].append(f"{k}: {r[fld]}")
        if any(len(w.split()) > 4 for w in split(r['es'])): W['garš izteiciens (> 4 vārdi)'].append(f"{k}: {r['es']}")
        if r['rule'] == 'R3-SKIP':
            if r['es']: E['R3-SKIP ar es'].append(k)
            continue
        if not es: E['tukšs es'].append(k); continue
        if len(es) > 2: E['> 2 vārdi'].append(f"{k}: {r['es']}")
        if len(es) == 2 and r['rule'] not in ('R1', 'R2-SYN', 'R2-DUP'): W['2 vārdi bez R1'].append(f"{k}: {r['es']}")
        if r['pos'] not in POS: E['pos'].append(f"{k}: {r['pos']}")
        for w in es:
            if re.match(r'(el|la|los|las|un|una|unos|unas) ', w, re.I) and r['pos'] == 'n':
                E['artikuls es laukā'].append(f'{k}: {w}')
            bad = [t for t in tokens(w) if not known(t)]
            if bad: W['Hunspell nezina'].append(f"{k}: {w} ({' '.join(bad)})")
        if r['pos'] == 'n':
            if len(art) != len(es) or len(gen) != len(es): E['lietv.: artikuls/dzimte nav katram vārdam'].append(f"{k}: {r['es']} | {r['es_article']} | {r['es_gender']}")
            for w, a, g in zip(es, art, gen):
                if a not in ART: E['artikuls'].append(f'{k}: {a}')
                if g not in GEN: E['dzimte'].append(f'{k}: {g}')
                if a == 'la' and g != 'f': E['la ≠ f'].append(f'{k}: {w}')
                if a == 'el' and g == 'f':
                    if not re.match(r'(h?[aá])', w, re.I): E['el + f bez uzsvērta a'].append(f'{k}: {w}')
                    else: W['el + f (pārbaudīt: el agua tips)'].append(f'{k}: {w}')
                if a == 'el/la' and g != 'mf': E['el/la ≠ mf'].append(f'{k}: {w}')
                eg = exp_gender(w)
                if eg and g in ('m', 'f') and eg != g: W['dzimte neatbilst galotnei (pārbaudīt!)'].append(f'{k}: {a} {w} [{g}]')
            if pl:
                if len(pl) != len(es): E['daudzsk.: nav katram vārdam'].append(f"{k}: {r['es_plural']}")
                for w, p, g in zip(es, pl, gen):
                    m = re.match(r'(los|las|los/las) (.+)$', p)
                    if not m: E['daudzsk. bez artikula'].append(f'{k}: {p}'); continue
                    if (g == 'f' and m.group(1) != 'las') or (g == 'm' and m.group(1) != 'los'):
                        E['daudzsk. artikuls ≠ dzimte'].append(f'{k}: {p}')
                    bad = [t for t in tokens(m.group(2)) if not known(t)]
                    if bad: W['Hunspell nezina (daudzsk.)'].append(f"{k}: {p} ({' '.join(bad)})")
        else:
            if r['es_article'] or r['es_gender'] or r['es_plural']: E['ne-lietv. ar artikulu/dzimti/daudzsk.'].append(k)
    return orows, E, W, probs

def main():
    nns = sys.argv[1:] or sorted(os.path.basename(p)[3:5] for p in glob.glob(f'{WORK}/out/es-*.tsv'))
    allrows = []
    tot_e = 0
    for nn in nns:
        rows, E, W, probs = check(nn)
        allrows += rows
        ne = sum(len(v) for v in E.values()); tot_e += ne
        print(f'=== es-{nn}: {len(rows)} rindas, kļūdas {ne}, pārskatāmie {sum(len(v) for v in W.values())} {" ".join(probs)}')
        for t, D in (('KĻŪDA', E), ('PĀRSKATĪT', W)):
            for cat, items in D.items():
                print(f'  {t} {cat}: {len(items)}')
                for x in items[:15]: print('     ', x)
                if len(items) > 15: print('      …')
    # dublikāti pa visām pārbaudītajām partijām
    by = collections.defaultdict(list)
    for r in allrows:
        for w in split(r['es']): by[(w.lower(), r['pos'])].append(r)
    dups = {k: v for k, v in by.items() if len(v) > 1}
    unmarked = [k for k, v in dups.items() if any(r['rule'] not in ('R2-DUP',) for r in v[1:])]
    print(f'=== Dublikāti (vienāds spāņu vārds): {len(dups)} grupas; bez R2-DUP atzīmes: {len(unmarked)}')
    for k in unmarked[:30]: print('     ', k[0], '←', ', '.join(f"{r['id']} {r['de']}" for r in dups[k]))
    print(f'=== Kartīšu kandidāti: {collections.Counter(r["card"] for r in allrows if r["card"])}')
    print(f'=== Noteikumi: {collections.Counter(r["rule"] for r in allrows if r["rule"])}')
    sys.exit(1 if tot_e else 0)

if __name__ == '__main__':
    main()
