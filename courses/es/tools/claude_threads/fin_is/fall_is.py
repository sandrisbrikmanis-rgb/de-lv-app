#!/usr/bin/env python3
"""fall_is.py [k-NN …] — gala skenēšana (BÍN): (1) locījums aiz prievārda (til/án/vegna → EF, frá/af/hjá/úr/að(fs.)/gagnvart → ÞGF, um/gegnum → ÞF):
W, ja neviena nākamā vārda BÍN forma nav prasītajā locījumā; (2) īpašības vārds/vietniekvārds + lietvārds bez kopīgas dzimtes-skaitļa-locījuma;
(3) `geta` + nenoteiksme (jābūt sagnbót); (4) þó að/þótt/nema/til þess að + framsöguháttur. Viltus trauksmes iespējamas — skatīt ar aci."""
import glob, json, re, sys
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools']
import check_cards_lang as C
from islenska import Bin
B = Bin(); E = '/home/claude/de-lv-app/courses/es'
NOM = {'kk', 'kvk', 'hk', 'lo', 'fn', 'pfn', 'to', 'gr', 'afn', 'rt'}
REQ = {'til': 'EF', 'án': 'EF', 'vegna': 'EF', 'auk': 'EF', 'frá': 'ÞGF', 'af': 'ÞGF', 'hjá': 'ÞGF', 'úr': 'ÞGF', 'gagnvart': 'ÞGF', 'ásamt': 'ÞGF', 'handa': 'ÞGF', 'um': 'ÞF', 'gegnum': 'ÞF', 'umfram': 'ÞF'}
KEY = re.compile(r'(NF|ÞGF|ÞF|EF)(ET|FT)')
def forms(w):
    m = B.lookup(w)[1] or (B.lookup(w.lower())[1] if w[:1].isupper() else [])
    return m
def feats(m):
    out = set()
    for x in m:
        k = KEY.search(x.mark)
        if not k or x.ofl not in NOM: continue
        g = x.ofl if x.ofl in ('kk', 'kvk', 'hk') else (re.search(r'(KK|KVK|HK)', x.mark) or [None, ''])[1].lower()
        out.add((g, k.group(2), k.group(1)))
    return out
ks = sys.argv[1:] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/is/k-*.json'))
n = 0
def rep(k, c, f, kind, frag):
    global n; n += 1; print(kind, k, c['id'], f, frag, sep='\t')
for k in ks:
    for c in json.load(open(f'{E}/cards/is/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c)
        for f, t in C.texts(c):
            T = [(m.group(), m.start(), m.end()) for m in C.WORD.finditer(t)]
            for i in range(len(T) - 1):
                w, a, b = T[i]; v, a2, b2 = T[i + 1]
                if t[b:a2] != ' ' or (v in S and v.lower() not in ('la',)): continue
                frag = t[max(0, a - 25):b2 + 25]
                lw = w.lower(); mv = forms(v)
                if lw in REQ and w not in S and mv:
                    fv = feats(mv); other = [x for x in mv if x.ofl not in NOM]
                    if fv and not other and not any(x[2] == REQ[lw] for x in fv): rep(k, c, f, 'FALL ' + lw, frag)
                mw = forms(w)
                if mw and mv and w not in S and lw not in REQ:
                    if all(x.ofl in ('lo', 'fn') for x in mw) and all(x.ofl in ('kk', 'kvk', 'hk') for x in mv):
                        if all('-' not in x.ord for x in mv) and not (feats(mw) & feats(mv)) and feats(mw): rep(k, c, f, 'SAMRÆMI', frag)
                    if any(x.ord == 'geta' and x.ofl == 'so' for x in mw) and all(x.ofl != 'kk' for x in mw):
                        j = i + 1
                        while j < len(T) and T[j][0].lower() in ('ekki', 'ég', 'þú', 'hann', 'hún', 'við', 'þið', 'þeir', 'þau', 'maður', 'alltaf', 'líka', 'það', 'aldrei'): j += 1
                        if j < len(T) and T[j][0] not in S:
                            q = forms(T[j][0]); 
                            if q and all(x.ofl == 'so' and x.mark.startswith(('GM-NH', 'GM-FH', 'GM-BH', 'GM-VH')) for x in q) and any(x.mark == 'GM-NH' for x in q): rep(k, c, f, 'GETA', frag + t[b2 + 25:b2 + 45])
            for m in re.finditer(r'(?<![^\W\d_])(?:þó að|þótt|nema|til þess að|svo að) (?:ég|þú|hann|hún|við|þið|þeir|þau|það|maður) ([^\W\d_]+)', t):
                q = forms(m.group(1))
                if q and any('-FH-' in x.mark for x in q) and not any('-VH-' in x.mark for x in q): rep(k, c, f, 'VTH?', t[max(0, m.start() - 10):m.end() + 25])
print('kopā', n, file=sys.stderr)
