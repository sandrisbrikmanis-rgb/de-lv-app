#!/usr/bin/env python3
"""lod.py wuert … — LOD.lu (Lëtzebuerger Online Dictionnaire, luksemburgiešu normas vārdnīca) no čaulas.
Izvade: vārds<TAB>JA / FORMA / N-LIKUMS / KĻŪDA / NEI<TAB>lemma (vārdšķira; dzimte; daudzskaitlis; hunn/sinn + divdabis) = DE nozīmes / EN nozīmes
  JA — pamatforma; FORMA — locīta forma (gesot → soen); N-LIKUMS — forma bez beigu -n/-nn (mierke → mierken, vu → vun);
  KĻŪDA — LOD to rāda tikai kā nepareizu rakstību (pareizā — lemma); NEI — nav LOD (saliktenim ≠ kļūda, ja daļas ir; īpašvārdu nav)
  --p      arī paradigma: darbības vārdam tagadne, Imperfekt (ja LOD to dod), nosacījums, pavēle; īpašības vārdam pakāpes
  --x      arī 3 piemēri (reālais lietojums, prievārdi)
  --de / --en / --fr   meklē pēc tulkojuma: lod.py --de Frühstück → Kaffi, Moiesiessen …
  --q      tikai NEI un KĻŪDA rindas (gara saraksta skenēšanai; „-” — vārdi no stdin)
Kešs $LOD_CACHE (/tmp/lod-cache). Adrese bez „www.” un ar &lang= (citādi 404).
Piem.: lod.py --p schreiwen ; lod.py Kaffi Teller Bréif ; lod.py --de Abendessen"""
import json, os, re, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

CACHE = os.environ.get('LOD_CACHE', '/tmp/lod-cache'); os.makedirs(CACHE, exist_ok=True)
API = 'https://lod.lu/api/lb/'


def get(path):
    """JSON vai None, ja serveris nav sasniedzams (kļūdu kešā neliek)"""
    fn = os.path.join(CACHE, re.sub(r'[^\w]+', '_', path)[-180:] + '.json')
    if os.path.exists(fn):
        try: return json.load(open(fn, encoding='utf-8'))
        except ValueError: pass
    for _ in range(2):
        try:
            r = urllib.request.Request(API + path, headers={'User-Agent': 'Mozilla/5.0'})
            d = json.load(urllib.request.urlopen(r, timeout=25))
        except Exception:  # noqa
            continue
        tmp = f'{fn}.{os.getpid()}'
        json.dump(d, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False); os.replace(tmp, fn)
        return d
    return None


def search(q, lang='lb'):
    d = get(f'search?query={urllib.parse.quote(q)}&lang={lang}')
    return None if d is None else d.get('results', [])


def entry(i):
    return (get(f'entry/{i}') or {}).get('entry', {})


def words(parts):
    s = ''
    for p in parts:
        if 'parts' in p: s += ' ' + words(p['parts'])
        elif 'content' in p: s += ('' if p.get('joinWithPreviousWord') or s.endswith("'") else ' ') + p['content']
    return s.strip()


def info(i, par=False, ex=False):
    e = entry(i); g, o = [e.get('partOfSpeechLabel', '')], []
    mean = {'de': [], 'en': []}; exs = []
    for ms in e.get('microStructures', []):
        for k in ('auxiliaryVerb', 'pastParticiple'):
            v = ms.get(k)
            if v: g.append(' / '.join(v) if isinstance(v, list) else str(v))
        for gu in ms.get('grammaticalUnits', []):
            for m in gu.get('meanings', []):
                for l in mean:
                    t = [p.get('content', '') for p in m.get('targetLanguages', {}).get(l, {}).get('parts', []) if p.get('type') == 'translation']
                    mean[l] += [x for x in t if x not in mean[l]]
                exs += [words(x['parts']) for x in m.get('examples', [])[:3]]
        fl = [x.get('content', '') for b in [ms] + [m for gu in ms.get('grammaticalUnits', []) for m in gu.get('meanings', [])]
              for x in (b.get('inflection') or {}).get('forms', [])]
        if fl: g.append('Pl. ' + ' / '.join(dict.fromkeys(fl)))
    if e.get('nRuleForm'): g.append('n-likums: ' + e['nRuleForm'])
    o.append(f"{e.get('lemma')} ({'; '.join(x for x in g if x)}) = {', '.join(mean['de'][:6])} / {', '.join(mean['en'][:5])}")
    if par:
        T = e.get('tables') or {}
        if D := ((T.get('adjDeclension') or {}).get('declension') or {}).get('positive'):  # īpašības vārds: m. / f. / n. / pl.
            for c in ('nominative', 'dative'):
                o.append(f'      {c}: ' + ' · '.join(f'{n} {((D.get("singular") or {}).get(k) or {}).get(c)}' for n, k in (('m.', 'masculine'), ('f.', 'feminine'), ('n.', 'neutral')))
                         + f' · pl. {((D.get("plural") or {}).get("masculineFeminineNeutral") or {}).get(c)}')
            T = {'pakāpes': (T['adjDeclension'].get('basicForms') or {})}
        def walk(t, pre=''):
            if isinstance(t, dict):
                if t and all(re.fullmatch(r'p\d', k) for k in t): o.append(f'      {pre}: ' + ' · '.join(str(t[k]) for k in sorted(t))); return
                for k, v in t.items():
                    if k != '@attributes' and 'erfect' not in k.replace('imperfect', ''): walk(v, f'{pre} {k}'.strip())
            elif isinstance(t, (str, int)): o.append(f'      {pre}: {t}')
            elif isinstance(t, list): o.append(f'      {pre}: ' + json.dumps(t, ensure_ascii=False)[:300])
        walk(T)
    if ex: o += [f'      „{x}”' for x in exs[:3]]
    return '\n'.join(o)


def status(w):
    """(statuss, [lemmu id]) — None, ja serveris neatbild"""
    for q, st in ((w, None), (w + 'n', 'N-LIKUMS'), (w + 'nn', 'N-LIKUMS')):
        if st and (w[-1:].lower() not in 'aeiouäëéöü'): break
        r = search(q)
        if r is None: return None
        # meklētājs atrod arī garākus vārdus/izteicienus — der tikai pilna sakritība ar lemmu vai locīto formu
        eq = [x for x in r if x.get('word_lb', '').lower() == q.lower()]
        fm = [x for x in r if any(re.sub(r'<[^>]+>', '', m).lower() == q.lower() for m in x.get('matches', []))]
        good = [x for x in eq if not x.get('erroneous')]
        if good: return st or 'JA', [x['id'] for x in good]
        ok = [x for x in fm if not x.get('erroneous')]
        if ok: return st or 'FORMA', [x['id'] for x in ok]
        if eq or fm: return 'KĻŪDA', [x.get('article_id') or x['id'] for x in eq + fm]
    return 'NEI', []


def look(w, par=False, ex=False):
    s = status(w)
    if s is None: return f'{w}\t??? (lod.lu nav sasniedzams)'
    return f'{w}\t{s[0]}' + ('\t' + '\n   | '.join(info(i, par, ex) for i in dict.fromkeys(s[1])) if s[1] else '')


def main():
    a = sys.argv[1:]; fl = {x for x in a if x.startswith('--')}; W = [x for x in a if not x.startswith('--') and x != '-']
    if '-' in a: W += sys.stdin.read().split()
    if not W: sys.exit(__doc__)
    if L := fl & {'--de', '--en', '--fr'}:
        for w in W:
            r = search(w, L.copy().pop()[2:])
            print(f'{w}\t' + ('???' if r is None else '\n   | '.join(info(x['id']) for x in r[:8]) or 'NEI'))
        return
    with ThreadPoolExecutor(6) as P:
        for w, s in zip(W, P.map(lambda w: look(w, '--p' in fl, '--x' in fl) if '--q' not in fl else status(w), W)):
            if '--q' not in fl: print(s)
            elif s is None or s[0] in ('NEI', 'KĻŪDA'): print(w, '???' if s is None else s[0], *(entry(i).get('lemma', '') for i in (s or (0, []))[1][:3]), sep='\t')


if __name__ == '__main__':
    main()
