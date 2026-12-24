#!/usr/bin/env python3
"""Spāņu kursa lekciju un gramatikas lapu tulkošana no latviešu valodas.

  python3 lesson_i18n.py extract          → lessons/i18n/lv.json  {atslēga: LV teksts}
  python3 lesson_i18n.py check  <l>       → pārbauda lessons/i18n/<l>.json pret lv.json
  python3 lesson_i18n.py build  <l>       → lessons/<l>/*.json un variants/mx/lessons/<l>/*.json

Tulko laukus lv, title, subtitle, intro, ipa un rule (rule: galotnes -ar, -ción u. c. paliek,
tulko tikai LV vārdus). Spāņu teksts (lauki es, answer, also) paliek burtu pa burtam. ipa un izruna iekavās LV tekstā ir rakstīta latviešu burtiem
(kuČIjo, ņ, č); citās valodās to pārraksta ar tās valodas burtiem (kā vācu kursā:
Schule (šūle) → EN (shoo-luh)), uzsvērto zilbi atstāj ar lielajiem burtiem. LV tekstā spāņu vārdi ir starp zvaigznītēm (*un*) —
tie tulkojumā jāatstāj nemainīti un tikpat reižu. Atslēga = sha1(LV teksts)[:12],
tāpēc vienāds LV teksts visur tiek tulkots vienādi.
"""
import glob, hashlib, json, os, re, sys

ES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
I18N = os.path.join(ES, 'lessons/i18n')
FIELDS = ('lv', 'title', 'subtitle', 'intro', 'ipa', 'rule')
SRC = [('lessons/lv', 'lessons/{l}'), ('variants/mx/lessons/lv', 'variants/mx/lessons/{l}')]


def key(t): return hashlib.sha1(t.encode('utf8')).hexdigest()[:12]


# Šie LV teksti ir gan nozīme, gan izruna („es” = yo un es [es]); tiem katram lietojumam sava atslēga.
DUAL = ('jo', 'no', 'ir', 'es')


# Vienāds LV teksts, bet cita spāņu forma (jūs = vosotros un os; mums = nos un para nosotros): sava atslēga pēc id.
BYID = {'page-pronouns.json': ('a.6', 'p.3', 'p.5', 'p.6', 'p.7')}


def split_ids(d, f):
    """Norādītajām rindām LV tekstam īslaicīgi priekšā liek „id|<id>|”, lai atslēga būtu sava."""
    ids = BYID.get(os.path.basename(f), ())
    def go(x):
        if isinstance(x, dict):
            if x.get('id') in ids and 'lv' in x: x['lv'] = f"id|{x['id']}|{x['lv']}"
            for v in x.values(): go(v)
        elif isinstance(x, list):
            for v in x: go(v)
    if ids: go(d)
    return d


def fkey(t, field): return key(('ipa|' if field == 'ipa' else 'txt|') + t) if t in DUAL else key(t)


def files():
    for src, dst in SRC:
        for f in sorted(glob.glob(os.path.join(ES, src, '*.json'))):
            yield f, dst


def walk(x, fn):
    if isinstance(x, dict):
        for k, v in list(x.items()):
            if k in FIELDS and isinstance(v, str) and v: x[k] = fn(v, k)
            else: walk(v, fn)
    elif isinstance(x, list):
        for v in x: walk(v, fn)


PRON = re.compile(r'\([^()]*[A-ZČŅ]{2,}[^()]*\)')  # izruna iekavās, piem. (kuČIjo)
STAR = re.compile(r'\*[^*]+\*')


def problems(lv, tr):
    lv = re.sub(r'^id\|[^|]*\|', '', lv)
    p = []
    if sorted(STAR.findall(lv)) != sorted(STAR.findall(tr)): p.append('spāņu vārdi *…* atšķiras')
    if tr.count('(') < lv.count('(') and PRON.search(lv): p.append('trūkst iekavu (izruna)')
    if re.search('[Ll]atvie|[Ll]atvisk', lv) is None and re.search('[Ll]atvi', tr): p.append('min latviešu valodu')
    if sorted(re.findall(r'\d+', lv)) != sorted(re.findall(r'\d+', tr)): p.append('skaitļi atšķiras')
    if lv.strip() and not tr.strip(): p.append('tukšs')
    return p


def extract():
    out = {}
    for f, _ in files():
        walk(split_ids(json.load(open(f, encoding='utf8')), f), lambda t, f: out.setdefault(fkey(t, f), t) and t)
    os.makedirs(I18N, exist_ok=True)
    json.dump(out, open(os.path.join(I18N, 'lv.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0, sort_keys=True)
    print(len(out), 'teksti,', sum(map(len, out.values())), 'zīmes')


def check(l):
    lv = json.load(open(os.path.join(I18N, 'lv.json'), encoding='utf8'))
    tr = json.load(open(os.path.join(I18N, f'{l}.json'), encoding='utf8'))
    err = [f'{k}: trūkst' for k in lv if k not in tr] + [f'{k}: lieka atslēga' for k in tr if k not in lv]
    err += [f'{k}: {", ".join(p)} | {lv[k]} | {tr[k]}' for k in lv if k in tr for p in [problems(lv[k], tr[k])] if p]
    for e in err[:200]: print(e)
    print(l, 'kļūdas:', len(err))
    return not err


def build(l):
    if not check(l): sys.exit(1)
    tr = json.load(open(os.path.join(I18N, f'{l}.json'), encoding='utf8'))
    for f, dst in files():
        d = split_ids(json.load(open(f, encoding='utf8')), f)
        walk(d, lambda t, f: tr[fkey(t, f)])
        o = os.path.join(ES, dst.format(l=l), os.path.basename(f))
        os.makedirs(os.path.dirname(o), exist_ok=True)
        json.dump(d, open(o, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(l, 'uzbūvēts')


if __name__ == '__main__':
    cmd = sys.argv[1]
    {'extract': lambda: extract(), 'check': lambda: check(sys.argv[2]), 'build': lambda: build(sys.argv[2])}[cmd]()
