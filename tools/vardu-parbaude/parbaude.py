#!/usr/bin/env python3
"""Vārdu pārbaude vācu un spāņu kursam. Tikai lasa un ziņo — tulkojumus NEKAD nemaina.
Noteikumi: docs_and_rules/VARDU-LABOSANAS-NOTEIKUMI.md

  python3 tools/vardu-parbaude/parbaude.py                     abas pārbaudes
  python3 tools/vardu-parbaude/parbaude.py mainas              kas mainīts kopš pēdējās apstiprinātās pārbaudes:
                                                               citas valodas, otrs kurss, kartītes
  python3 tools/vardu-parbaude/parbaude.py rakstiba            vārdi, ko nepazīst pareizrakstības vārdnīca
Iespējas:
  --vacu <ref|.>    vācu kursa vieta (noklusējums origin/papildinajums-vardi; „.” = šī darba mape)
  --spanu <ref|.>   spāņu kursa vieta (noklusējums origin/spanu-valoda)
  --vacu-no, --spanu-no <commit>   salīdzināt no šī commit (noklusējums stavoklis.json)
  --valodas lv,ru   tikai šīs valodas (rakstībai)
  --izvade <mape>   kur likt sarakstus (noklusējums /tmp/vardu-parbaude)
  --apstiprinat     atzīmēt visu tagad atrasto kā izskatītu (tikai pēc lietotāja „Jā” par sarakstu!)
Beigu kods: 0 = nekā jauna; 1 = ir ko izskatīt; 2 = pārbaudi nevarēja pabeigt.
Vajag: hunspell; somu valodai python3-libvoikko. Vārdnīcas lejupielādējas pašas (~/.cache/vardu-parbaude).
Šī pārbaude NEATROD pareizi uzrakstītu vārdu ar nepareizu nozīmi — to var tikai ar vārdnīcu."""
import argparse, collections, csv, difflib, io, json, os, re, subprocess, sys, tarfile, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.path.expanduser('~/.cache/vardu-parbaude'); STAV = os.path.join(HERE, 'stavoklis.json')
LIM = ['a1', 'a2', 'b1', 'b2', 'c1', 'c2']
VAL = 'lv en es bs da et fi fr hr hu is it lb lt mk nb nl nn pl pt ro ru sk sl sq sr sv tr uk cs bg gr'.split()
LO = dict(bg='bg_BG/bg_BG', bs='bs_BA/bs_BA', cs='cs_CZ/cs_CZ', da='da_DK/da_DK', et='et_EE/et_EE', gr='el_GR/el_GR', hr='hr_HR/hr_HR',
          hu='hu_HU/hu_HU', it='it_IT/it_IT', lt='lt_LT/lt', lv='lv_LV/lv_LV', nb='no/nb_NO', nl='nl_NL/nl_NL', nn='no/nn_NO', pt='pt_PT/pt_PT',
          ro='ro/ro_RO', ru='ru_RU/ru_RU', sk='sk_SK/sk_SK', sl='sl_SI/sl_SI', sq='sq_AL/sq_AL', sr='sr/sr-Latn', tr='tr_TR/tr_TR', uk='uk_UA/uk_UA',
          en='en/en_US', en2='en/en_GB', es='es/es_ES')
LO['is'] = 'is/is'
NPM = ['mk', 'sv', 'fr', 'lb', 'pl']
VARDS = r"[^\W\d_]+(?:['’‑-][^\W\d_]+)*"
PROBL = []

def git(*a):
    r = subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f'git {" ".join(a)}: {r.stderr.strip()[:200]}')
    return r.stdout
def lasit(ref, p):
    return open(os.path.join(REPO, p), encoding='utf8').read() if ref == '.' else git('show', f'{ref}:{p}')
def nodrosinat(ref):
    """origin/... vienmēr svaigs; trūkstošu commit (sekla klona dēļ) atnes pēc pilnā numura"""
    if ref == '.': return
    if ref.startswith('origin/'):
        z = ref[7:]; git('fetch', '-q', '--depth=1' if os.path.exists(git('rev-parse', '--path-format=absolute', '--git-path', 'shallow').strip()) else '--no-tags',
                         'origin', f'+refs/heads/{z}:refs/remotes/origin/{z}')
    elif subprocess.run(['git', '-C', REPO, 'cat-file', '-e', f'{ref}:data/a1.js'], capture_output=True).returncode: git('fetch', '-q', '--depth=1', 'origin', ref)
def sha(ref): return git('rev-parse', 'HEAD' if ref == '.' else ref).strip()
def dalas(t): return [x.strip().lower() for x in t.split('•') if x.strip()]
def dalas_k(t): return [re.sub(r'^(to|at|å) ', '', x.strip().lower()) for x in re.split(r'[;,•]', t) if x.strip()]

def vacu(ref):
    """{valoda: {id: (de, glosa, kartītes tulkojums)}}; id = līmenis:kārtas numurs (tas pats spāņu kursā)"""
    out = {}
    for l in VAL:
        d = out[l] = {}
        for L in LIM:
            s = lasit(ref, f'data/{"" if l == "lv" else l + "/"}{L}.js')
            for k, w in enumerate(json.JSONDecoder().raw_decode(s[s.index('= [') + 2:])[0]):
                d[f'{L}:{k}'] = (w['de'], w['lv'], (w.get('study') or {}).get('translation', '') if isinstance(w.get('study'), dict) else '')
    return out
def spanu(ref):
    """{valoda: {id: (spāņu vārds, glosa, kartītes tulkojums)}}"""
    fs = [f for f in os.popen(f'cd "{REPO}" && find courses/es/lang courses/es/cards -type f').read().split('\n')] if ref == '.' \
        else git('ls-tree', '-r', '--name-only', ref, 'courses/es/lang', 'courses/es/cards').split('\n')
    out, kart = {}, collections.defaultdict(dict)
    for f in fs:
        m = re.fullmatch(r'courses/es/cards/(\w\w)/k-\d+\.json', f)
        if m and m[1] in VAL:
            for c in json.loads(lasit(ref, f)): kart[m[1]][c['id']] = c.get('translation', '')
    for f in fs:
        m = re.fullmatch(r'courses/es/lang/(\w\w)/vardi\.tsv', f)
        if m and m[1] in VAL:
            out[m[1]] = {c[0]: (c[3], c[4], kart[m[1]].get(c[0], '')) for c in (x.split('\t') for x in lasit(ref, f).split('\n')[1:]) if len(c) > 4}
    if not out: raise RuntimeError(f'spāņu kurss nav atrasts ({ref})')
    return out

def tikai_rakstiba(a, b):
    """True, ja mainīta tikai rakstība (nozīme tā pati) — tad citas valodas nav jāskata"""
    x, y = dalas(a), dalas(b)
    return len(x) == len(y) and all(p == q or difflib.SequenceMatcher(None, p, q).ratio() >= .8 for p, q in zip(x, y))

def mainas(kurss, vecs, jauns, otrs, otrs_nos):
    nos, cit = [], []
    ch = collections.defaultdict(dict)
    for l in jauns:
        for i, w in jauns[l].items():
            v = vecs.get(l, {}).get(i)
            if v and v[0] == w[0] and v[1] != w[1]: ch[i][l] = (v[1], w[1])
    for i, m in ch.items():
        noz = {l: x for l, x in m.items() if not tikai_rakstiba(*x)}
        citi = [l for l in jauns if l not in m and i in jauns[l]]
        if noz and citi:
            nos.append([kurss, i, jauns[citi[0]][i][0], '; '.join(f'{a}: {x[0]} → {x[1]}' for a, x in sorted(noz.items(), key=lambda t: t[0] != 'lv')),
                        len(citi), ' | '.join(f'{l}: {jauns[l][i][1]}' for l in citi)])
        for l, (a, b) in m.items():
            prom = [p for p in dalas(a) if p not in dalas(b)]; klat = [p for p in dalas(b) if p not in dalas(a)]
            k = jauns[l][i][2]; pk = [p for p in prom if re.sub(r'^(to|at|å) ', '', p) in dalas_k(k)]
            if pk: cit.append([kurss, i, jauns[l][i][0], l, f'{a} → {b}', f'tā paša kursa kartītē palicis „{" • ".join(pk)}”', k])
            w = otrs.get(l, {}).get(i)
            if not w: continue
            g = dalas(w[1])
            if any(p in g for p in prom): z = f'{otrs_nos} palicis vecais tulkojums'
            elif not prom and not any(p in g for p in klat): z = f'{otrs_nos} trūkst pieliktās nozīmes'
            else: z = ''
            if z: cit.append([kurss, i, jauns[l][i][0], l, f'{a} → {b}', z, f'{w[0]} = {w[1]}'])
            pk = [p for p in prom if re.sub(r'^(to|at|å) ', '', p) in dalas_k(w[2])]
            if pk: cit.append([kurss, i, jauns[l][i][0], l, f'{a} → {b}', f'{otrs_nos} kartītē palicis „{" • ".join(pk)}”', w[2]])
    return ch, nos, cit

def vardnica(l):
    b = os.path.join(CACHE, l)
    if os.path.exists(b + '.dic') and os.path.exists(b + '.aff'): return b
    os.makedirs(CACHE, exist_ok=True)
    get = lambda u: urllib.request.urlopen(u, timeout=120).read()
    if l in NPM:
        n = json.loads(get(f'https://registry.npmjs.org/dictionary-{l}/latest'))
        t = tarfile.open(fileobj=io.BytesIO(get(n['dist']['tarball'])))
        d = {e: t.extractfile(f'package/index.{e}').read() for e in ('aff', 'dic')}
    else:
        d = {e: get(f'https://raw.githubusercontent.com/LibreOffice/dictionaries/master/{LO[l]}.{e}') for e in ('aff', 'dic')}
    for e, x in d.items(): open(f'{b}.{e}', 'wb').write(x)
    return b
def hun(l, ws):
    r = subprocess.run(['hunspell', '-l', '-i', 'utf-8', '-d', vardnica(l)], input='\n'.join(ws) + '\n', capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C.UTF-8'})
    if r.returncode or "Can't open" in r.stderr: raise RuntimeError(r.stderr.strip()[:200] or 'hunspell kļūda')
    return set(r.stdout.split('\n')) - {''}
ELIZ = r"^(l|d|un|dell|all|nell|dall|sull|quest|quell|prim|senz|mezz|c|n|s|j|m|t|qu|jusqu|lorsqu|aujourd)'"  # it, fr: l'acqua → acqua

def nepazist(l, ws):
    """Vārdi, ko vārdnīca nepazīst. ’ un ' ir viens un tas pats; salikums ar defisi/apostrofu der, ja der visas daļas."""
    n = {w: re.sub('[’]', "'", w).replace('‑', '-') for w in ws}
    if l in ('it', 'fr', 'lb'): n = {w: re.sub(ELIZ, '', x, flags=re.I) for w, x in n.items()}
    if l == 'fi':
        sys.path.append('/usr/lib/python3/dist-packages')
        from libvoikko import Voikko
        v = Voikko('fi'); slikti = lambda x: {w for w in x if not v.spell(w)}
    else:
        def slikti(x):
            u = set(x)
            for b in {'bs': ['bs', 'hr'], 'en': ['en', 'en2']}.get(l, [l]):
                # hunspell pats sadala vārdu pie defises/apostrofa un izdrukā nepazīstamo daļu
                if u: r = hun(b, u); u = {w for w in u if w in r or any(p in r for p in re.split("['’-]", w))}
            return u
    u = slikti(set(n.values()))
    ap = {w.replace("'", '’'): w for w in u if "'" in w}  # dažas vārdnīcas zina tikai ’
    if ap: x = slikti(set(ap)); u -= {w for a, w in ap.items() if a not in x}
    d = {p for w in u for p in re.split("['-]", w) if len(p) > 1}; ds = slikti(d) if d else set()
    u = {w for w in u if not re.search("['-]", w) or any(p in ds for p in re.split("['-]", w))}
    return {w for w in ws if n[w] in u}
def zinami(l):
    p = os.path.join(HERE, 'zinami', f'{l}.txt')
    return set(open(p, encoding='utf8').read().split('\n')) - {''} if os.path.exists(p) else set()
def rakstiba(V, S, valodas, apst):
    out = []
    for l in valodas:
        kur = collections.defaultdict(list)
        for n, D in (('vācu', V), ('spāņu', S)):
            for i, w in D.get(l, {}).items():
                for t in set(re.findall(VARDS, w[1])): kur[t].append((n, i, w[0], w[1]))
        try: u = nepazist(l, kur)
        except Exception as e: PROBL.append(f'{l}: rakstība NAV pārbaudīta ({e})'); continue
        jauni = u - zinami(l)
        for w in sorted(jauni):
            for x in kur[w]: out.append([l, w, *x])
        if apst:
            os.makedirs(os.path.join(HERE, 'zinami'), exist_ok=True)
            open(os.path.join(HERE, 'zinami', f'{l}.txt'), 'w', encoding='utf8').write('\n'.join(sorted(u)) + '\n')
    return out

def rakstit(d, f, h, rows):
    os.makedirs(d, exist_ok=True); p = os.path.join(d, f)
    with open(p, 'w', encoding='utf-8-sig', newline='') as o:
        w = csv.writer(o, delimiter=';'); w.writerow(h); w.writerows(rows)
    return p
def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('kas', nargs='?', choices=['mainas', 'rakstiba', 'viss'], default='viss')
    a.add_argument('--vacu', default='origin/papildinajums-vardi'); a.add_argument('--spanu', default='origin/spanu-valoda')
    a.add_argument('--vacu-no'); a.add_argument('--spanu-no'); a.add_argument('--valodas'); a.add_argument('--izvade', default='/tmp/vardu-parbaude')
    a.add_argument('--apstiprinat', action='store_true'); o = a.parse_args()
    st = json.load(open(STAV, encoding='utf8')) if os.path.exists(STAV) else {}
    val = o.valodas.split(',') if o.valodas else VAL
    if set(val) - set(VAL): a.error(f'nezināma valoda: {set(val) - set(VAL)}')
    v0, s0 = o.vacu_no or st.get('vacu'), o.spanu_no or st.get('spanu')
    if o.kas != 'rakstiba' and not (v0 and s0): a.error('nav stavoklis.json — norādi --vacu-no un --spanu-no')
    for x in {o.vacu, o.spanu} | ({v0, s0} if o.kas != 'rakstiba' else set()): nodrosinat(x)
    V, S = vacu(o.vacu), spanu(o.spanu); ir = 0
    if o.kas != 'rakstiba':
        c1, n1, t1 = mainas('vācu', vacu(v0), V, S, 'spāņu kursā'); c2, n2, t2 = mainas('spāņu', spanu(s0), S, V, 'vācu kursā')
        n, t = n1 + n2, t1 + t2; ir += len(n) + len(t)
        print(f'MAINĪTI VĀRDI kopš pēdējās pārbaudes: vācu kursā {len(c1)}, spāņu kursā {len(c2)}')
        print(f'  nozīme mainīta, bet citās valodās nav aiztikta: {len(n)} vārdi')
        print(f'  otrā kursā vai kartītē palicis vecais: {len(t)} vietas')
        if n: print('   ', rakstit(o.izvade, 'citas-valodas.csv', ['Kurss', 'Nr.', 'Vārds', 'Kas mainīts', 'Cik valodās nav aiztikts', 'Pārējās valodās tagad'], n))
        if t: print('   ', rakstit(o.izvade, 'otrs-kurss-un-kartites.csv', ['Kurss', 'Nr.', 'Vārds', 'Valoda', 'Kas mainīts', 'Kas jāskatās', 'Tur tagad'], t))
    if o.kas != 'mainas':
        r = rakstiba(V, S, val, o.apstiprinat); ir += len(r)
        c = collections.Counter(l for l, _ in {(x[0], x[1]) for x in r})
        print(f'NEPAZĪSTAMI VĀRDI (nav vārdnīcā un nav izskatīto sarakstā): {sum(c.values())}', dict(c) or '')
        if r: print('   ', rakstit(o.izvade, 'rakstiba.csv', ['Valoda', 'Nepazīstamais vārds', 'Kurss', 'Nr.', 'Vārds', 'Tulkojums'], r))
    for p in PROBL: print('! ' + p)
    if o.apstiprinat:
        if PROBL: print('Stāvoklis NAV saglabāts, jo pārbaude nav pilna.'); return 2
        if o.kas != 'rakstiba':
            json.dump({'vacu': sha(o.vacu), 'spanu': sha(o.spanu)}, open(STAV, 'w', encoding='utf8'), indent=1); print('Atzīmēts kā izskatīts:', STAV)
        return 0
    return 2 if PROBL else 1 if ir else 0
if __name__ == '__main__': sys.exit(main())
