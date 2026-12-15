#!/usr/bin/env python3
"""lt_ord.py žodis … — lietuviešu vārda forma no čaulas, bez tīkla (Hunspell lt_LT, npm dictionary-lt = ispell-lt, VLKK norma + pašu locīšanas likumi).
Izvade: vārds<TAB>JA / NEI (Hunspell)<TAB>lemma (vārdšķira, dzimte): skaitlis+locījums | …
  --p  — paradigma: lietv. VNS/DGS × V K N G Įn Vt; īp. v. vyr./mot.; darb. v. — tā paša celma pamatformas (bendratis, esamasis 3, būtasis 3) no vārdnīcas
  --q  — tikai NEI rindas (garu sarakstu skenēšanai; vārdi arī no stdin ar „-”)
Locījumi: V vardininkas, K kilmininkas, N naudininkas, G galininkas, Įn įnagininkas, Vt vietininkas. VNS/DGS; vyr./mot.
NEI vēl nenozīmē kļūdu (vārdnīca nepazīst: precedentas, šeriotis u. c. jaunvārdus) — tad WebSearch (VLKK konsultacijos, DLKŽ, ekalba.lt).
Rekciju (valdymas) tā nedod — to pēc UZDEVUMS383 noteikuma 27 vai WebSearch."""
import os, pickle, re, sys
from collections import defaultdict
P = os.environ.get('HUNSPELL_CACHE', '/home/claude/cache') + '/lt/lt_LT'
CASES = ['V', 'K', 'N', 'G', 'Įn', 'Vt']


def soft(st):
    """t, d → č, dž pirms mīkstinātas galotnes"""
    return st[:-1] + 'č' if st.endswith('t') else st[:-1] + 'dž' if st.endswith('d') else st


def noun(w, fl):
    """[(dzimte, {VNS: [6], DGS: [6]})] — lietvārda paradigmas pēc galotnes un Hunspell karogiem"""
    f = set(fl)
    def mk(s, p): return {'VNS': s, 'DGS': p}
    if 'V' in f or 'M' in f:
        if w.endswith('uo'):
            b = w[:-2] + ('er' if 'M' in f else 'en')
            return [('mot.' if 'M' in f else 'vyr.', mk([w, b + 's', b + 'iai' if 'M' in f else b + 'iui', b + 'į', b + ('imi' if 'M' in f else 'iu'), b + 'yje'], [b + 'ys', b + 'ų', b + 'ims', b + 'is', b + 'imis', b + 'yse']))]
        if w.endswith('tė') and 'M' in f:
            b = w[:-1] + 'er'
            return [('mot.', mk([w, b + 's', b + 'iai', b + 'į', b + 'imi', b + 'yje'], [b + 'ys', b + 'ų', b + 'ims', b + 'is', b + 'imis', b + 'yse']))]
        gp = lambda b: soft(b) + 'ių' if 'I' in f else b + 'ų'
        if w.endswith('is'):
            b = w[:-2]; m = 'V' in f
            return [('vyr.' if m else 'mot.', mk([w, b + 'ies', soft(b) + ('iui' if m else 'iai'), b + 'į', b + 'imi', b + 'yje'], [b + 'ys', gp(b), b + 'ims', b + 'is', b + 'imis', b + 'yse']))]
        if w.endswith('ys'):
            b = w[:-2]
            return [('vyr.' if 'V' in f else 'mot.', mk(None, [w, gp(b), b + 'ims', b + 'is', b + 'imis', b + 'yse']))]
    if 'D' not in f: return []
    m1p = lambda b: [b + 'ai', b + 'ų', b + 'ams', b + 'us', b + 'ais', b + 'uose']
    if w.endswith('jas'):
        b = w[:-2]; return [('vyr.', mk([w, b + 'o', b + 'ui', b + 'ą', b + 'u', b + 'uje'], m1p(b)))]
    if w.endswith('ias'):
        b = w[:-2]; return [('vyr.', mk([w, b + 'o', b + 'ui', b + 'ą', b + 'u', w[:-3] + 'yje'], m1p(b)))]
    if w.endswith('as'):
        b = w[:-2]; return [('vyr.', mk([w, b + 'o', b + 'ui', b + 'ą', b + 'u', b + 'e'], m1p(b)))]
    if w.endswith(('is', 'ys')):
        b = w[:-2]; s = b if b.endswith('j') else soft(b) + 'i'
        return [('vyr.', mk([w, s + 'o', s + 'ui', b + 'į', s + 'u', b + 'yje'], m1p(s)))]
    if w.endswith(('ius', 'jus')):
        b = w[:-2]; return [('vyr.', mk([w, b + 'aus', b + 'ui', b + 'ų', b + 'umi', b + 'uje'], m1p(b)))]
    if w.endswith('us'):
        b = w[:-2]; return [('vyr.', mk([w, b + 'aus', b + 'ui', b + 'ų', b + 'umi', b + 'uje'], [b + 'ūs', b + 'ų', b + 'ums', b + 'us', b + 'umis', b + 'uose']))]
    if w.endswith('a'):
        b = w[:-1]; return [('mot.', mk([w, b + 'os', b + 'ai', b + 'ą', w, b + 'oje'], [b + 'os', b + 'ų', b + 'oms', b + 'as', b + 'omis', b + 'ose']))]
    if w.endswith('ė'):
        b = w[:-1]; s = soft(b) + 'i' if not b.endswith('j') else b
        return [('mot.', mk([w, w + 's', b + 'ei', b + 'ę', b + 'e', b + 'ėje'], [w + 's', s + 'ų', w + 'ms', b + 'es', b + 'ėmis', b + 'ėse']))]
    if w.endswith('i') and not w.endswith('ai'):  # marti, pati
        b = soft(w[:-1]) + 'i'; return [('mot.', mk([w, b + 'os', b + 'ai', b + 'ą', b + 'a', b + 'oje'], [b + 'os', b + 'ų', b + 'oms', b + 'as', b + 'omis', b + 'ose']))]
    if w.endswith('ai'):
        return [('vyr.', mk(None, m1p(w[:-2])))]
    if w.endswith('os'):
        b = w[:-2]; return [('mot.', mk(None, [w, b + 'ų', b + 'oms', b + 'as', b + 'omis', b + 'ose']))]
    if w.endswith('ės'):
        b = w[:-2]; s = soft(b) + 'i'
        if w == 'žmonės': return [('vyr.', mk(None, ['žmonės', 'žmonių', 'žmonėms', 'žmones', 'žmonėmis', 'žmonėse']))]
        return [('mot.', mk(None, [w, s + 'ų', b + 'ėms', b + 'es', b + 'ėmis', b + 'ėse']))]
    if w.endswith('ūs'):
        b = w[:-2]; return [('vyr.', mk(None, [w, b + 'ų', b + 'ums', b + 'us', b + 'umis', b + 'uose']))]
    return []


def adj(w):
    """{vyr.: {VNS, DGS}, mot.: …} + įvardžiuotinės formos"""
    out = {}
    def fem(b, a, nom=None):  # a = celms ar i, ja mīksts
        return {'VNS': [nom or a + 'a', a + 'os', a + 'ai', a + 'ą', a + 'a', a + 'oje'], 'DGS': [a + 'os', a + 'ų', a + 'oms', a + 'as', a + 'omis', a + 'ose']}
    if w.endswith('as'):
        b = w[:-2]; h = b[:-1] + '' if b.endswith('i') else b
        pl = 'ti' if b.endswith('či') else 'i'
        base = b[:-2] if b.endswith('či') else b[:-1] if b.endswith('i') else b
        out['vyr.'] = {'VNS': [w, b + 'o', b + 'am', b + 'ą', b + 'u', b + 'ame'], 'DGS': [base + pl, b + 'ų', (base + 't' if b.endswith('či') else base) + 'iems', b + 'us', b + 'ais', b + 'uose']}
        out['mot.'] = fem(b, b)
        if b.endswith('i'): return out
        out['vyr. įv.'] = {'VNS': [b + 'asis', b + 'ojo', b + 'ajam', b + 'ąjį', b + 'uoju', b + 'ajame'], 'DGS': [b + 'ieji', b + 'ųjų', b + 'iesiems', b + 'uosius', b + 'aisiais', b + 'uosiuose']}
        out['mot. įv.'] = {'VNS': [b + 'oji', b + 'osios', b + 'ajai', b + 'ąją', b + 'ąja', b + 'ojoje'], 'DGS': [b + 'osios', b + 'ųjų', b + 'osioms', b + 'ąsias', b + 'osiomis', b + 'osiose']}
    elif w.endswith('us'):
        b = w[:-2]; s = b if b.endswith('j') else soft(b) + 'i'
        out['vyr.'] = {'VNS': [w, b + 'aus', s + 'am', b + 'ų', s + 'u', s + 'ame'], 'DGS': [b + 'ūs', s + 'ų', b + 'iems', s + 'us', s + 'ais', s + 'uose']}
        out['mot.'] = fem(b, s, b + 'i')
        out['vyr. įv.'] = {'VNS': [b + 'usis', s + 'ojo', s + 'ajam', b + 'ųjį', s + 'uoju', s + 'ajame'], 'DGS': [b + 'ieji', s + 'ųjų', b + 'iesiems', s + 'uosius', s + 'aisiais', s + 'uosiuose']}
        out['mot. įv.'] = {'VNS': [s + 'oji', s + 'osios', s + 'ajai', s + 'ąją', s + 'ąja', s + 'ojoje'], 'DGS': [s + 'osios', s + 'ųjų', s + 'osioms', s + 'ąsias', s + 'osiomis', s + 'osiose']}
    elif w.endswith('is'):
        b = w[:-2]; s = b if b.endswith('j') else soft(b) + 'i'
        dide = w == 'didelis'
        out['vyr.'] = {'VNS': [w, s + 'o', s + 'am', b + 'į', s + 'u', s + 'ame'], 'DGS': ['dideli' if dide else s + 'ai', s + 'ų', ('dideliems' if dide else s + 'ams'), s + 'us', s + 'ais', s + 'uose']}
        out['mot.'] = {'VNS': [b + 'ė', b + 'ės', b + 'ei', b + 'ę', b + 'e', b + 'ėje'], 'DGS': [b + 'ės', s + 'ų', b + 'ėms', b + 'es', b + 'ėmis', b + 'ėse']}
    return out


def part_act(st, kind):
    """darāmās kārtas divdabji: -antis/-intis (esam.), -ęs (būt.)"""
    if kind == 'es':  # st: rašant / myliint / mylint
        s = soft(st) + 'i'
        return {'vyr.': {'VNS': [st + 'is', s + 'o', s + 'am', st + 'į', s + 'u', s + 'ame'], 'DGS': [st + 'ys', s + 'ų', st + 'iems', s + 'us', s + 'ais', s + 'uose']},
                'mot.': {'VNS': [st + 'i', s + 'os', s + 'ai', s + 'ą', s + 'a', s + 'oje'], 'DGS': [s + 'os', s + 'ų', s + 'oms', s + 'as', s + 'omis', s + 'ose']}}
    b, s = st
    return {'vyr.': {'VNS': [b + 'ęs', s + 'usio', s + 'usiam', s + 'usį', s + 'usiu', s + 'usiame'], 'DGS': [b + 'ę', s + 'usių', s + 'usiems', s + 'usius', s + 'usiais', s + 'usiuose']},
            'mot.': {'VNS': [s + 'usi', s + 'usios', s + 'usiai', s + 'usią', s + 'usia', s + 'usioje'], 'DGS': [s + 'usios', s + 'usių', s + 'usioms', s + 'usias', s + 'usiomis', s + 'usiose']}}


PRON = {  # lemma: (dzimte, VNS, DGS)
 'aš': [('', 'aš manęs man mane manimi manyje', 'mes mūsų mums mus mumis mumyse')], 'tu': [('', 'tu tavęs tau tave tavimi tavyje', 'jūs jūsų jums jus jumis jumyse')],
 'savęs': [('', '- savęs sau save savimi savyje', None)],
 'jis': [('vyr.', 'jis jo jam jį juo jame', 'jie jų jiems juos jais juose'), ('mot.', 'ji jos jai ją ja joje', 'jos jų joms jas jomis jose')],
 'šis': [('vyr.', 'šis šio šiam šį šiuo šiame', 'šie šių šiems šiuos šiais šiuose'), ('mot.', 'ši šios šiai šią šia šioje', 'šios šių šioms šias šiomis šiose')],
 'tas': [('vyr.', 'tas to tam tą tuo tame', 'tie tų tiems tuos tais tuose'), ('mot.', 'ta tos tai tą ta toje', 'tos tų toms tas tomis tose')],
 'kuris': [('vyr.', 'kuris kurio kuriam kurį kuriuo kuriame', 'kurie kurių kuriems kuriuos kuriais kuriuose'), ('mot.', 'kuri kurios kuriai kurią kuria kurioje', 'kurios kurių kurioms kurias kuriomis kuriose')],
 'kitas': [('vyr.', 'kitas kito kitam kitą kitu kitame', 'kiti kitų kitiems kitus kitais kituose'), ('mot.', 'kita kitos kitai kitą kita kitoje', 'kitos kitų kitoms kitas kitomis kitose')],
 'kas': [('', 'kas ko kam ką kuo kame', None)], 'pats': [('vyr.', 'pats paties pačiam patį pačiu pačiame', 'patys pačių patiems pačius pačiais pačiuose'), ('mot.', 'pati pačios pačiai pačią pačia pačioje', 'pačios pačių pačioms pačias pačiomis pačiose')],
 'visas': [('vyr.', 'visas viso visam visą visu visame', 'visi visų visiems visus visais visuose'), ('mot.', 'visa visos visai visą visa visoje', 'visos visų visoms visas visomis visose')],
 'du': [('vyr.', None, 'du dviejų dviem du dviem dviejuose'), ('mot.', None, 'dvi dviejų dviem dvi dviem dviejose')], 'abu': [('vyr.', None, 'abu abiejų abiem abu abiem abiejuose'), ('mot.', None, 'abi abiejų abiem abi abiem abiejose')],
 'trys': [('vyr.', None, 'trys trijų trims tris trimis trijuose'), ('mot.', None, 'trys trijų trims tris trimis trijose')],
 'viskas': [('', 'viskas visko viskam viską viskuo viskame', None)], 'moteris': [('mot.', 'moteris moters moteriai moterį moterimi moteryje', 'moterys moterų moterims moteris moterimis moteryse')],
 'žmogus': [('vyr.', 'žmogus žmogaus žmogui žmogų žmogumi žmoguje', None)], 'mėnuo': [('vyr.', 'mėnuo mėnesio mėnesiui mėnesį mėnesiu mėnesyje', 'mėnesiai mėnesių mėnesiams mėnesius mėnesiais mėnesiuose')],
 'viešpats': [('vyr.', 'viešpats viešpaties viešpačiui viešpatį viešpačiu viešpatyje', None)], 'didysis': [('vyr.', 'didysis didžiojo didžiajam didįjį didžiuoju didžiajame', 'didieji didžiųjų didiesiems didžiuosius didžiaisiais didžiuosiuose'), ('mot.', 'didžioji didžiosios didžiajai didžiąją didžiąja didžiojoje', 'didžiosios didžiųjų didžiosioms didžiąsias didžiosiomis didžiosiose')],
}


def read():
    D = defaultdict(set)
    for r in open(P + '.dic', encoding='utf-8').read().split('\n')[1:]:
        if r.strip():
            w, _, f = r.strip().partition('/'); D[w] |= set(f) or {''}
    return D


def build():
    D = read(); X = defaultdict(list); L = {}
    def add(lemma, kind, g, para):
        L.setdefault(lemma, []).append((kind, g, para))
        for n in ('VNS', 'DGS'):
            for c, w in zip(CASES, para.get(n) or []): X[w].append((lemma, kind, g, n, c))
    for lem, gs in PRON.items():
        for g, s, p in gs: add(lem, 'lietv.' if lem in ('žmogus', 'mėnuo', 'viešpats', 'moteris') else 'įv.', g, {'VNS': s.split() if s else None, 'DGS': p.split() if p else None})
    for w, f in D.items():
        if w in ('žmogus', 'mėnuo', 'moteris'): continue
        fs = ''.join(sorted(f))
        if f & set('DVMIK') and not f & set('BH'):
            for g, p in noun(w, fs): add(w, 'lietv.', g, p)
        if 'B' in f or (w.endswith('as') and 'H' in f):
            for g, p in adj(w).items(): add(w, 'īp. v.', g, p)
        if w.endswith('ti') and f & set('RST'):
            X[w].append((w, 'darb. v.', '', 'bendratis', ''))
            for suf, nm in (('tas', 'nev. būt. dalyvis'), ('damas', 'pusdalyvis')):
                st = w[:-2]
                if suf == 'damas': X[st + 'damas'].append((w, nm, 'vyr.', 'VNS', 'V')); X[st + 'dami'].append((w, nm, 'vyr.', 'DGS', 'V')); X[st + 'dama'].append((w, nm, 'mot.', 'VNS', 'V')); X[st + 'damos'].append((w, nm, 'mot.', 'DGS', 'V'))
                else:
                    for g, p in adj(st + 'tas').items(): [X[x].append((w, nm, g, n, c)) for n in ('VNS', 'DGS') for c, x in zip(CASES, p[n])]
        if 'E' in f and w[-1] in 'aio':
            X[w].append((w, 'darb. v.', '', 'esamasis 3', ''))
            for g, p in adj(w + 'mas').items(): [X[x].append((w, 'nev. esam. dalyvis', g, n, c)) for n in ('VNS', 'DGS') for c, x in zip(CASES, p[n])]
            st = w[:-1] + ('int' if w.endswith('i') else 'ant')
            for g, p in part_act(st, 'es').items(): [X[x].append((w, 'veik. esam. dalyvis', g, n, c)) for n in ('VNS', 'DGS') for c, x in zip(CASES, p[n])]
        if f & set('OP') and w[-1] in 'oė':
            X[w].append((w, 'darb. v.', '', 'būtasis 3', ''))
            b = w[:-1]
            for s in {b, soft(b) + 'i'} if w.endswith('ė') else {b}:  # vedė — vedusi, skaitė — skaičiusi, rašė — rašiusi (nederīgo atsijā Hunspell NEI)
                for g, p in part_act((b, s), 'bt').items(): [X[x].append((w, 'veik. būt. dalyvis', g, n, c)) for n in ('VNS', 'DGS') for c, x in zip(CASES, p[n])]
    return dict(X), L, {w: ''.join(sorted(f)) for w, f in D.items()}


_C = None
def data():
    global _C
    if _C is None:
        pk = P + '.lt_ord.pkl'
        if os.path.exists(pk) and os.path.getmtime(pk) > max(os.path.getmtime(P + '.dic'), os.path.getmtime(os.path.abspath(__file__))): _C = pickle.load(open(pk, 'rb'))
        else:
            _C = build(); pickle.dump(_C, open(pk + f'.{os.getpid()}', 'wb')); os.replace(pk + f'.{os.getpid()}', pk)
    return _C


_DV = None
def deriv(w):
    """atvasinājumi, ko vārdnīca glabā kā karogus: -imas/-ymas/-umas (arī -imasis), -esnis, -iausias, toks/koks/joks; formu derīgumu lemj Hunspell"""
    global _DV
    if _DV is None:
        _DV = []
        def put(para, k, g):
            for n in ('VNS', 'DGS'):
                for c, x in zip(CASES, para.get(n) or []): _DV.append((x, k, g, n, c))
        for e in ('imas', 'ymas', 'umas', 'ėjas', 'tojas'): put(noun(e, 'D')[0][1], 'lietv.', 'vyr.')
        for e in ('imasis', 'ymasis'):
            b = e[:-4]
            _DV.extend((b + x, 'lietv. sngr.', 'vyr.', 'VNS', c) for c, x in (('V', 'masis'), ('K', 'mosi'), ('G', 'mąsi'), ('Įn', 'musi')))
        for g, p in adj('esnis').items(): put(p, 'aukšt. laipsn.', g)
        for g, p in adj('iausias').items(): put(p, 'aukšč. laipsn.', g)
        for q in ('toks', 'koks', 'joks', 'šioks', 'anoks', 'visoks', 'kažkoks'):
            b = q[:-1]
            for x, g, n, c in zip('s io iam į iu iame ie ių iems ius iais iuose ia ios iai ią ia ioje ios ių ioms ias iomis iose'.split(), ['vyr.'] * 12 + ['mot.'] * 12, (['VNS'] * 6 + ['DGS'] * 6) * 2, CASES * 4): _DV.append(('=' + b + x, 'įv.', g, n, c))
        _DV.sort(key=lambda z: -len(z[0]))
    out = []
    for x, k, g, n, c in _DV:
        if x[0] == '=':
            if w == x[1:]: out.append((w, k, g, n, c))
        elif w.endswith(x) and len(w) - len(x) > 1: out.append((w[:len(w) - len(x)] + '…', k, g, n, c))
    return out if out and spell(w) else []


NE = re.compile(r'^(?:nebe|ne)(?=...)')
def look(w):
    """[(lemma, vārdšķira, dzimte, skaitlis, locījums)] — visas analīzes (arī ar ne-)"""
    X = data()[0]
    r = X.get(w) or X.get(w.lower()) or X.get(w.capitalize()) or []
    if not r and NE.match(w.lower()): r = X.get(NE.sub('', w.lower())) or []
    if not r: r = deriv(w.lower())
    if not r and NE.match(w.lower()): r = deriv(NE.sub('', w.lower()))
    return list(dict.fromkeys(r))


_H = None
def spell(w):
    global _H
    if _H is None:
        from spylls.hunspell import Dictionary
        _H = Dictionary.from_files(P)
    return bool(_H.lookup(w) or _H.lookup(w.lower()) or _H.lookup(w.capitalize()))


def show(w, p=False):
    ok = 'JA' if spell(w) else 'NEI'
    g = defaultdict(list)
    for lem, k, gd, n, c in look(w): g[(lem, k, gd)].append((n + ' ' + c).strip())
    out = [f'{lem} ({k}{" " + gd if gd else ""}): ' + ', '.join(v) for (lem, k, gd), v in g.items()]
    if p:
        X, L, D = data()
        for lem in dict.fromkeys(k[0] for k in g):
            for k, gd, para in L.get(lem, []):
                out.append(f'⟦{lem} {gd} ' + ' / '.join(f'{n} ' + ' '.join(para[n]) for n in ('VNS', 'DGS') if para.get(n)) + '⟧')
            if lem.endswith('ti'):
                st = re.sub('(?:y|ė|o|uo|au|en|in)?ti$', '', lem)
                if len(st) > 2: out.append('⟦celms: ' + ', '.join(x for x, f in D.items() if x.startswith(st) and len(x) <= len(st) + 4 and set(f) & set('EOP') and x[-1] in 'aoiė')[:200] + '⟧')
    return f'{w}\t{ok}\t' + ' | '.join(out[:10])


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--') and x != '-']
    if '-' in sys.argv: a += sys.stdin.read().split()
    for w in a:
        r = show(w, '--p' in sys.argv)
        if '--q' not in sys.argv or '\tNEI' in r: print(r)
