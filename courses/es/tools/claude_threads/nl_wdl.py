#!/usr/bin/env python3
"""nl_wdl.py woord … — Woordenlijst Nederlandse Taal (Taalunie, Groene Boekje; woordenlijst.org) no čaulas.
Izvade: woord<TAB>JA/NEI<TAB>lemma (vārdšķira; de/het; hebben/zijn; taalvariant) | …
  --p  — arī paradigma (tagadne, pagātne, divdabis / daudzskaitlis, deminutīvs)
  --q  — tikai NEI rindas (garu sarakstu skenēšanai; vārdi arī no stdin ar „-”)
Saliktenis: NEI ≠ kļūda, ja daļas ir vārdnīcā; īpašvārdu nav. arch = novecojusi forma.
Kešs /home/claude/cache/nl/api.  Piem.: nl_wdl.py --p lopen fiets ; nl_wdl.py bibliotheek"""
import hashlib, os, re, subprocess, sys, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

CACHE = '/home/claude/cache/nl/api'
os.makedirs(CACHE, exist_ok=True)
URL = ('https://woordenlijst.org/MolexServe/lexicon/find_wordform?database=gig_pro_wrdlst&wordform={}'
       '&part_of_speech=&paradigm=true&diminutive=false&onlyvalid=true&regex=false')


def get(w):
    w = w.replace('’', "'")
    f = os.path.join(CACHE, hashlib.md5(w.encode()).hexdigest() + '.xml')
    if os.path.exists(f):
        return open(f, encoding='utf-8').read()
    for _ in range(2):
        r = subprocess.run(['curl', '-sS', '--max-time', '25', URL.format(urllib.parse.quote(w))], capture_output=True, text=True)
        if '<root>' in r.stdout:
            tmp = f + f'.{os.getpid()}'
            open(tmp, 'w', encoding='utf-8').write(r.stdout); os.replace(tmp, f)
            return r.stdout
    return None


def look(w):
    """None = serveris neatbild; [] = nav vārdnīcā; citādi lemmu saraksts (dict)"""
    x = get(w)
    if x is None: return None
    out = []
    for fl in ET.fromstring(x).iter('found_lemmata'):
        g = lambda t: (fl.findtext(t) or '').strip()
        if not g('lemma'): continue
        forms, arch = [], False
        for p in fl.findall('paradigm/paradigm'):
            wf = (p.findtext('wordform') or '').strip()
            if wf: forms.append(((p.findtext('group_label') or '').strip(), (p.findtext('label') or '').strip(), wf, p.findtext('arch') == 'true'))
            if wf.lower() == w.replace('’', "'").lower() and p.findtext('arch') == 'true': arch = True
        out.append(dict(lemma=g('lemma'), label=g('label'), pos=g('lemma_part_of_speech'), gloss=g('gloss'), verb=g('verb_features'),
                        variant=g('taalvariant'), forms=forms, arch=arch))
    return out


def show(w, par=False):
    r = look(w)
    if r is None: return f'{w}\t??? (serveris neatbild)'
    if not r: return f'{w}\tNEI'
    o = []
    for d in r:
        ex = [d['label']]
        m = re.search(r'gender=([^,)]*)', d['pos'])
        if m: ex.append({'m': 'de (m.)', 'f': 'de (v.)', 'm/f': 'de', 'n': 'het'}.get(m.group(1), m.group(1)))
        if d['verb']: ex.append(d['verb'])
        if d['variant'] not in ('', '-'): ex.append('VARIANTS: ' + d['variant'])
        if d['gloss']: ex.append('„' + d['gloss'] + '”')
        if d['arch']: ex.append('NOVECOJIS')
        s = f"{d['lemma']} ({'; '.join(e for e in ex if e)})"
        if par: s += ' ' + ', '.join(dict.fromkeys(f[2] + ('†' if f[3] else '') for f in d['forms']))
        o.append(s)
    return f'{w}\tJA\t' + ' | '.join(o)


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--') and x != '-']
    if '-' in sys.argv: a += sys.stdin.read().split()
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(lambda w: show(w, '--p' in sys.argv), a):
            if '--q' not in sys.argv or '\tJA' not in l: print(l, flush=True)
