#!/usr/bin/env python3
"""bin_ord.py orð … — BÍN (Beygingarlýsing íslensks nútímamáls, Árnastofnun) no čaulas, bez tīkla (pip install islenska).
Izvade: vārds<TAB>JA / SALIKTENIS / NEI<TAB>lemma (vārdšķira, dzimte): formas marķieri | …
  JA = vārda forma ir BÍN; SALIKTENIS = BÍN tikai uzmin salikteni (nav vārdnīcā — pārbaudi, vai tāds vārds tiešām lietots); NEI = nav.
  --p  — paradigma: lietv. ET/FT × NF ÞF ÞGF EF (ar/bez artikula), īp. v. (kk/kvk/hk, vāji), darb. v. kennimyndir + viðtengingarháttur + boðháttur
  --q  — tikai SALIKTENIS/NEI rindas (garu sarakstu skenēšanai; vārdi arī no stdin ar „-”)
Locījumi: NF nefnifall, ÞF þolfall, ÞGF þágufall, EF eignarfall; gr = með greini. GM/MM germynd/miðmynd, FH/VH framsöguháttur/viðtengingarháttur, NT/ÞT.
BÍN nedod darbības vārdu un prievārdu rekciju (þolfall/þágufall) — to pārbaudi ar citiem avotiem."""
import sys
from islenska import Bin
B = Bin()
OFL = {'kk': 'lietv. KK (karlkyn)', 'kvk': 'lietv. KVK (kvenkyn)', 'hk': 'lietv. HK (hvorugkyn)', 'so': 'sögn', 'lo': 'lýsingarorð', 'ao': 'atviksorð',
       'fs': 'forsetning', 'st': 'samtenging', 'fn': 'fornafn', 'pfn': 'persónufornafn', 'afn': 'afturbeygt fornafn', 'to': 'töluorð', 'uh': 'upphrópun', 'nhm': 'nafnháttarmerki', 'gr': 'greinir', 'rt': 'raðtala'}
NOUN = [f'{c}{n}{g}' for n in ('ET', 'FT') for g in ('', 'gr') for c in ('NF', 'ÞF', 'ÞGF', 'EF')]
VERB = ['GM-NH', 'GM-FH-NT-1P-ET', 'GM-FH-NT-3P-ET', 'GM-FH-NT-3P-FT', 'GM-FH-ÞT-3P-ET', 'GM-FH-ÞT-3P-FT', 'GM-SAGNB', 'GM-VH-NT-3P-ET', 'GM-VH-ÞT-3P-ET', 'GM-BH-ST', 'GM-BH-ET', 'GM-BH-FT',
        'MM-NH', 'MM-FH-NT-3P-ET', 'MM-FH-ÞT-3P-ET', 'MM-SAGNB', 'MM-VH-NT-3P-ET', 'OP-ÞF-GM-FH-NT-3P-ET', 'OP-ÞF-GM-FH-ÞT-3P-ET', 'OP-ÞGF-GM-FH-NT-3P-ET', 'OP-ÞGF-GM-FH-ÞT-3P-ET']
ADJ = ['FSB-KK-NFET', 'FSB-KVK-NFET', 'FSB-HK-NFET', 'FSB-KK-ÞFET', 'FSB-KVK-ÞFET', 'FSB-KK-NFFT', 'FSB-KVK-NFFT', 'FSB-HK-NFFT', 'FVB-KK-NFET', 'FVB-KVK-NFET', 'FVB-HK-NFET', 'MST-KK-NFET', 'MST-HK-NFET', 'ESB-KK-NFET']


def look(w):
    """(statuss, ieraksti): JA | SALIKTENIS | NEI"""
    s, m = B.lookup(w)
    if not m and w[:1].isupper(): s, m = B.lookup(w.lower())
    if not m: return 'NEI', []
    ex = [x for x in m if '-' not in x.ord or '-' in w]
    return ('JA', ex) if ex else ('SALIKTENIS', m)


def para(x):
    L = VERB if x.ofl == 'so' else ADJ if x.ofl == 'lo' else NOUN
    d = {}
    for y in B.lookup_id(x.bin_id): d.setdefault(y.mark.rstrip('23'), y.bmynd)
    return ', '.join(f'{k} {d[k]}' for k in L if k in d)


def show(w, p=False):
    s, m = look(w)
    if not m: return f'{w}\tNEI'
    g = {}
    for x in m: g.setdefault((x.ord, x.ofl, x.bin_id), []).append(x)
    out = []
    for (o, ofl, i), xs in g.items():
        t = f'{o} ({OFL.get(ofl, ofl)}): ' + ', '.join(dict.fromkeys(x.mark for x in xs))
        if p and ofl in ('kk', 'kvk', 'hk', 'so', 'lo') and i: t += '  ⟦' + para(xs[0]) + '⟧'
        out.append(t)
    return f'{w}\t{s}\t' + ' | '.join(out[:6])


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--') and x != '-']
    if '-' in sys.argv: a += sys.stdin.read().split()
    for w in a:
        r = show(w, '--p' in sys.argv)
        if '--q' not in sys.argv or '\tJA\t' not in r: print(r)
