#!/usr/bin/env python3
"""fall_lt.py [k-NN …] — gala skenēšana (lt_ord.py, bez tīkla): (1) SASKAŅA — īpašības vārds/divdabis/vietniekvārds + lietvārds blakus bez kopīgas dzimtes-skaitļa-locījuma;
(2) NOLIEGUMS — ne-verbs + lietvārds, kas var būt tikai galininkas (jābūt kilmininkas: „neturiu laiko”); (3) REKCIJA — verbs, kas prasa kilm./naud./įnag., + lietvārds tikai galininkā u. c.
(Locījumu aiz prievārda pārbauda check_cards_lang.py ltv2.) Viltus trauksmes iespējamas — skatīt ar aci."""
import glob, json, re, sys
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, lt_ord
E = '/home/claude/de-lv-app/courses/es'
ks = sys.argv[1:] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/lt/k-*.json'))
G = lambda g: g.replace(' įv.', '')
REK = {  # verba celms → prasītie locījumi tiešajam papildinātājam
 r'(?:nor(?:iu|i|ime|ite|ėjau|ėjo|ėčiau|ėtum|ėtų|ėti|s|ėsi)|ieško\w*|lauk(?:iu|i|ia|iame|iate|iau|ė|ti|siu|s|k|kite)|prašo\w*|prašau|bijo\w*|klausau|klausai|klauso|klausė|klausausi|klausosi|siek\w+|vengi\w*|reikia|reikėjo|reikės|reikėtų|trūksta|trūko|užtenka|užteko|mokausi|mokosi|mokėsi|mokytis|pasiilg\w+|ilgi\w*si|atsiprašau|atsiprašė|atsisak\w+|reikalau\w+)': {'K'},
 r'(?:pad(?:eda|edu|edi|ėjo|ėti|ės|ėk|ėtų|ėsiu)|skambin\w+|paskambin\w+|patinka|patiko|dėkoj\w+|trukdo|trukdė|pritari\w*|vadovauj\w+|atstovauj\w+|atleid\w+|atleisk|praneš\w+)': {'N', 'V'},
 r'(?:džiaug\w+|domi(?:uosi|si|masi)|domėjosi|domėtis|didžiuoj\w+|naudoj(?:uosi|asi|amės)|naudotis|rūpin\w+|tiki(?!uosi|masi|si)\w*|pasitik\w+|skundži\w+|žavi\w*si|naudokis|rizik\w+)': {'Įn', 'V', 'N'}}
n = 0
def rep(k, c, f, kind, frag):
    global n; n += 1; print(kind, k, c['id'], f, frag, sep='\t')
for k in ks:
    for c in json.load(open(f'{E}/cards/lt/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c)
        for f, t in C.texts(c):
            T = [(m.group(), m.start(), m.end()) for m in C.WORD.finditer(t)]
            for i in range(len(T) - 1):
                w, a, b = T[i]; v, a2, b2 = T[i + 1]
                if t[b:a2] != ' ' or w.lower() in S or v.lower() in S: continue
                frag = t[max(0, a - 25):b2 + 25]
                av = lt_ord.look(v); lw = w.lower()
                if not av or not all(x[1].startswith('lietv') and x[4] for x in av): continue
                aw = lt_ord.look(w)
                if aw and lw not in ('savo', 'tavo', 'mano', 'noriu', 'nori', 'labai', 'man', 'tau', 'jau', 'gerai', 'tiek', 'visai', 'reikia', 'tai', 'lietuviškai', 'ispaniškai', 'viso', 'visiškai') and not re.search(r'(?:iai|iau)$', lw) and all(x[1].startswith(('īp. v.', 'aukš', 'nev.', 'veik.')) or x[0] in ('tas', 'šis', 'kitas', 'kuris', 'visas') for x in aw):
                    A = {(G(x[2]), x[3], x[4]) for x in aw if x[4]}; B = {(x[2], x[3], x[4]) for x in av}
                    if A and not A & B: rep(k, c, f, 'SASKAŅA', frag)
                cv = {x[4] for x in av}
                if re.match(r'ne[^\W\d_]{3,}$', lw) and cv == {'G'} and not aw and lt_ord.spell(w) and lw not in ('nebent', 'netgi', 'nebe', 'neseniai', 'nebūtinai', 'nebūtina'): rep(k, c, f, 'NOLIEGUMS', frag)
                for rx, req in REK.items():
                    if re.fullmatch(r'(?:ne|nebe)?' + rx, lw) and not cv & req and not (cv <= {'G', 'Įn'} and re.match(r'(?:dien|nakt|valand|savait|mėnes|met|minut|vakar|ryt|vasar|žiem|ruden|pavasar|\w+dien)', v.lower())): rep(k, c, f, 'REKCIJA ' + '/'.join(sorted(req)), frag)
print('kopā', n, file=sys.stderr)
