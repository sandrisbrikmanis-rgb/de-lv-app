#!/usr/bin/env python3
"""hu_ord.py [--p] szó … — ungāru formas no čaulas, BEZ tīkla (apt hunspell + LibreOffice hu_HU ar morfoloģiju → /home/claude/cache/hu/hu_HU.{dic,aff}).
JA/SALIKTENIS/NEI, lemma, vārdšķira, locījums/persona; --p — paradigma (UniMorph, /home/claude/cache/hu/unimorph_hun, ja lemma tur ir).
Darb. v.: alanyi (nenoteiktā) / tárgyas (noteiktā) konjugācija. SALIKTENIS a+b — Hunspell pieņem daudzus; kopā/atsevišķi pārbauda hu_hely.py (helyesiras.mta.hu, tīkls)."""
import os, re, subprocess, sys
D = os.path.join(os.environ.get('HUNSPELL_CACHE', '/home/claude/cache'), 'hu', 'hu_HU')
UM = os.path.join(os.path.dirname(D), 'unimorph_hun')
CASE = {'ACC': '-t tárgyeset', 'DAT': '-nak/-nek', 'INSTR': '-val/-vel', 'CAUS/FIN': '-ért', 'TRANS': '-vá/-vé', 'TERM': '-ig', 'INE': '-ban/-ben', 'SUE': '-on/-en/-ön', 'ADE': '-nál/-nél', 'ILL': '-ba/-be', 'SBL': '-ra/-re',
        'ALL': '-hoz/-hez/-höz', 'ELA': '-ból/-ből', 'DEL': '-ról/-ről', 'ABL': '-tól/-től', 'ESS': '-ul/-ül', 'FOR': '-ként', 'ESS/FOR': '-ként', 'TEMP': '-kor', 'DIS': '-nként', 'NOM': 'alanyeset'}
POS = {'noun': 'főnév', 'noun_prs': 'tulajdonnév', 'noun_pron': 'névmás', 'adj': 'melléknév', 'adj_num': 'számnév', 'vrb': 'ige', 'adv': 'határozószó', 'conj': 'kötőszó', 'post': 'névutó', 'det': 'névelő/det.', 'intj': 'indulatszó', 'prep': 'segédszó'}
_C = {}; _BAD = {}


def _run(ws):
    ws = [w for w in dict.fromkeys(ws) if w not in _C]
    if not ws: return
    p = subprocess.run(['hunspell', '-i', 'UTF-8', '-d', D, '-m'], input='\n'.join(ws) + '\n', capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C.UTF-8'})
    for w in ws: _C[w] = []
    for ln in p.stdout.split('\n'):
        if not ln.strip(): continue
        w, _, r = ln.partition(' ')
        if w not in _C or not re.search(r'(?:st|pa|po):', r): continue
        pre = ''.join(re.findall(r'sp:(\S+)', r)); parts = re.findall(r'pa:(\S+)', r)
        st = re.findall(r'st:(\S+)', r); po = re.findall(r'po:(\S+)', r)
        tail = r.rsplit('st:', 1)[-1]
        a = dict(pre=pre, lemma=pre + (st[-1] if st else (parts or [w])[-1]), pos=po[-1] if po else '', ds=re.findall(r'ds:(\S+)', tail), inf=re.findall(r'is:(\S+)', tail), ts=re.findall(r'ts:(\S+)', tail),
                 comp='+'.join(parts) if len(parts) > 1 or (parts and len(st) > 1) else '', sup='ip:leg' in r)
        if a not in _C[w]: _C[w].append(a)


def preload(ws):
    ws = list(dict.fromkeys(list(ws) + [w.lower() for w in ws if w[:1].isupper()])); _run(ws); _spell(ws)


def _spell(ws):
    ws = [w for w in ws if w not in _BAD]
    if not ws: return
    p = subprocess.run(['hunspell', '-i', 'UTF-8', '-d', D, '-l'], input='\n'.join(ws) + '\n', capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C.UTF-8'})
    bad = set(p.stdout.split('\n'))
    for w in ws: _BAD[w] = w in bad or ('-' in w and any(x in bad for x in w.split('-')))


def look(w):
    if w not in _C: _run([w])
    r = _C[w]
    if not r and w[:1].isupper():
        if w.lower() not in _C: _run([w.lower()])
        r = _C[w.lower()]
    return r


def spell(w):
    """vai Hunspell pieņem (arī bez analīzes)"""
    _spell([w]); return not _BAD[w]


def nomcase(w):
    """{'ACC', 'INE', 'NOM' …} nomenu analīzēm; daudzskaitlis kā 'PL'; ar piederību 'POSS'"""
    out = set()
    for a in look(w):
        if a['pos'] == 'vrb' and not any(re.search('noun|adj', d) for d in a['ds']): continue
        if not re.match('noun|adj', a['pos']) and a['pos'] != 'vrb': continue
        c = [x for x in a['inf'] if x in CASE]
        out.add(c[-1] if c else 'NOM')
        if any(x.startswith('PLUR') or x.startswith('POSS_PL') for x in a['inf'] + a['ts']): out.add('PL')
        if any(x.startswith('POSS') for x in a['inf']): out.add('POSS')
    return out


def verbs(w):
    """[(lemma, 'DEF'|'INDEF'|'OBJ2'|'INF', pilnā birka)]"""
    out = []
    for a in look(w):
        if a['pos'] != 'vrb' or a['ds'] and not re.search('vrb', a['ds'][-1]): continue
        t = (a['inf'] or a['ts'] or [''])[-1]
        if t.startswith('INF'): k = 'INF'
        elif '_INDEF' in t: k = 'INDEF'
        elif '_DEF' in t: k = 'DEF'
        elif 'OBJ_2' in t: k = 'OBJ2'
        else: k = ''
        out.append((a['lemma'], k, t))
    return out


def name(a):
    s = []
    for x in a['inf'] or (a['ts'][-1:] if a['pos'] == 'vrb' else []):
        if x in CASE: s.append(CASE[x]); continue
        x = x.replace('PRES_INDIC', 'jelen idő').replace('PAST_INDIC', 'múlt idő').replace('PRES_COND', 'feltételes').replace('SUBJ/IMPER', 'felszólító').replace('_INDEF', ' alanyi').replace('_DEF', ' tárgyas').replace('PLUR', 'többes sz.')
        x = re.sub(r'_(SG|PL)_(\d)', lambda m: f" {'E' if m.group(1) == 'SG' else 'T'}/{m.group(2)}", x).replace('POSS', 'birtokos').replace('INF', 'főnévi igenév')
        s.append(x)
    return ' '.join(['képz. ' + d for d in a['ds']] + s) or ('alanyeset' if re.match('noun|adj', a['pos']) else '')


if __name__ == '__main__':
    A = sys.argv[1:]; par = '--p' in A; W = [a for a in A if a != '--p']; preload(W)
    for w in W:
        an = look(w)
        if not an: print(w, 'JA (pareizrakstība)' if spell(w) else 'NEI', sep='\t'); continue
        comp = all(a['comp'] for a in an)
        print(w, f"SALIKTENIS {an[0]['comp']} — šaubās hu_hely.py" if comp else 'JA', '; '.join(dict.fromkeys(f"{a['lemma']} {POS.get(a['pos'], a['pos'])}: {name(a)}" for a in an)), sep='\t')
        if par:
            L = {a['lemma'] for a in an}; F = {}
            with open(UM, encoding='utf-8') as f:
                for ln in f:
                    p = ln.rstrip('\n').split('\t')
                    if len(p) == 3 and p[0] in L: F.setdefault((p[0], p[2].split(';')[0]), []).append(f'{p[2].split(";", 1)[-1]}: {p[1]}')
            for (l, q), v in F.items(): print('   ', l, q, '|', ', '.join(v))
            if not F: print('    (UniMorph paradigmas nav)')
