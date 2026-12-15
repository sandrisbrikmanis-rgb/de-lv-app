#!/usr/bin/env python3
"""et_ord.py [--p] sõna … — igauņu formas no čaulas, BEZ tīkla (Vabamorf: pip install --break-system-packages estnltk).
JA/NEI (forma eksistē), lemma, vārdšķira, locījums/forma igauniski; --p — visa paradigma (lietv./īp.v.: 14 locījumi vsk./dsk.; darb. v.: galvenās formas).
Uzmanību: Vabamorf pieņem JEBKURU pareizi darinātu salikteni (atzīme SALIKTENIS a_b) — vai to tiešām lieto, pārbauda et_sv.py (Sõnaveeb, tīkls)."""
import sys
from estnltk.vabamorf.morf import Vabamorf, synthesize
V = Vabamorf.instance(); _C = {}
CASE = {'n': 'nimetav', 'g': 'omastav', 'p': 'osastav', 'adt': 'lühike sisseütlev', 'ill': 'sisseütlev', 'in': 'seesütlev', 'el': 'seestütlev', 'all': 'alaleütlev', 'ad': 'alalütlev', 'abl': 'alaltütlev',
        'tr': 'saav', 'ter': 'rajav', 'es': 'olev', 'ab': 'ilmaütlev', 'kom': 'kaasaütlev'}
POS = {'S': 'nimisõna', 'A': 'omadussõna', 'C': 'keskvõrre', 'U': 'ülivõrre', 'V': 'tegusõna', 'P': 'asesõna', 'N': 'arvsõna', 'O': 'järgarvsõna', 'D': 'määrsõna', 'K': 'kaassõna', 'J': 'sidesõna', 'H': 'pärisnimi', 'G': 'täiend (omastav)', 'I': 'hüüdsõna', 'X': 'ühendi osa', 'Y': 'lühend'}
VF = [('ma', 'ma-tegevusnimi'), ('da', 'da-tegevusnimi'), ('n', 'ma'), ('d', 'sa'), ('b', 'ta'), ('me', 'me'), ('te', 'te'), ('vad', 'nad'), ('sin', 'ma minev.'), ('s', 'ta minev.'), ('sid', 'nad minev.'), ('ks', 'tingiv'), ('nuks', 'tingiv minev.'),
      ('o', 'käskiv sina / eitus'), ('ge', 'käskiv teie'), ('gem', 'käskiv meie'), ('takse', 'umbisikuline'), ('ti', 'umbis. minev.'), ('ta', 'ei …ta (umbis. eitus)'), ('nud', 'nud'), ('tud', 'tud'), ('mas', 'mas'), ('mast', 'mast'), ('mata', 'mata'), ('des', 'des'), ('v', 'v'), ('tav', 'tav')]


def look(w):
    """[(lemma, vārdšķira, forma 'sg p' | 'ma' …, root)] — tukšs, ja formas nav"""
    if w not in _C:
        r = []
        for x in ({w, w.lower()} if w[:1].isupper() else {w}):
            for a in V.analyze([x], disambiguate=False, guess=False, propername=False)[0]['analysis']:
                t = (a['lemma'], a['partofspeech'], a['form'], a['root'])
                if t not in r and a['partofspeech'] != 'Z': r.append(t)
        _C[w] = r
    return _C[w]


def spell(w):
    return bool(look(w) or V.spellcheck([w], suggestions=False)[0]['spelling'])


def cases(w):
    """{'sg p', 'pl g', …} visām nomenu analīzēm ('adt' → 'sg adt')"""
    return {('sg adt' if a[2] == 'adt' else a[2]) for a in look(w) if a[1] in 'SACUPNOH'}


def name(p, f):
    if p != 'V':
        if f == 'adt': return CASE['adt']
        q = f.split()
        return (('ains. ' if q[0] == 'sg' else 'mitm. ') + CASE.get(q[1], q[1])) if len(q) == 2 else (f or 'muutumatu')
    return dict(VF).get(f, f)


if __name__ == '__main__':
    A = sys.argv[1:]; par = '--p' in A
    for w in [a for a in A if a != '--p']:
        an = look(w)
        if not an: print(w, 'NEI' if not spell(w) else 'JA (pareizrakstība)', sep='\t'); continue
        comp = any('_' in a[3] for a in an) and not any('_' not in a[3] for a in an)
        print(w, 'JA' + (f' SALIKTENIS {an[0][3]} — pārbaudi et_sv.py' if comp else ''), '; '.join(f'{l} {POS.get(p, p)}: {name(p, f)}' for l, p, f, _ in an), sep='\t')
        if par:
            for l, p in dict.fromkeys((a[0], a[1]) for a in an):
                if p == 'V': print('   ', l, '|', ', '.join(f'{n}: {"/".join(synthesize(l, f, "V"))}' for f, n in VF if synthesize(l, f, 'V')))
                elif p in 'SACUPNOH':
                    for num in ('sg', 'pl'):
                        print('   ', l, 'ains.' if num == 'sg' else 'mitm.', '|', ', '.join(f'{CASE[c]}: {"/".join(synthesize(l, (c if c == "adt" else num + " " + c), p))}' for c in CASE if not (c == 'adt' and num == 'pl') and synthesize(l, (c if c == 'adt' else num + ' ' + c), p)))
