#!/usr/bin/env python3
"""lb_rules.py — luksemburgiešu teksta pārbaudes spāņu kursa kartītēm (check_cards_lang.py, LANG['lb'] lbv2=True).
check(t, pure, S, SP, ES, DE, es_src, allowed_bare) → [brīdinājumi]. pure = tīri luksemburgiešu lauks (translation, meaning, piemēra tulkojums).
DE — vācu Hunspell (vai None): vārds, ko LB vārdnīca nepazīst, bet vācu pazīst → „vācu vārds”.
Norma: LOD.lu (formas pārbaudītas 2026-12-15 ar tools/claude_threads/lod.py) un 2019. g. ortogrāfija (n-likums).
Trokšņa mērīšana uz data/lb (vācu kursa luksemburgiešu teksti): python3 lb_rules.py [piemēru skaits]"""
import re

NB = r'(?<![^\W\d_])'; NE = r'(?![^\W\d_])'
PROPER = {'Riga', 'Madame', 'Canapé', 'Wien', 'Toledo', 'Berlin', 'Luis', 'Madrid'}
VND = 'aeiouyäëéèêöüAEIOUYÄËÉÈÊÖÜndtzhNDTZH'  # pirms šiem burtiem beigu -n paliek (Eifeler Regel)
# ---- n-likums: LOD nRuleForm. Kreisajā pusē forma ar -n, labajā — pirms citiem līdzskaņiem
NPAIR = {'den': 'de', 'en': 'e', 'een': 'ee', 'keen': 'kee', 'hunn': 'hu', 'ginn': 'gi', 'sinn': 'si', 'vun': 'vu', 'un': 'u', 'an': 'a', 'wann': 'wa', 'dann': 'da', 'hien': 'hie',
         'mäin': 'mäi', 'däin': 'däi', 'säin': 'säi', 'schonn': 'scho', 'schéin': 'schéi', 'gesinn': 'gesi', 'stinn': 'sti', 'dinn': 'di', 'eisen': 'eise', 'kengen': 'kenge'}
# pirms samaziļu formām „wa, da, u” daudzi raksta pilno — LOD dod abas; „un” = ieslēgts / pie → atstāj tikai drošos
NSTRICT = {'den', 'en', 'een', 'keen', 'hunn', 'ginn', 'sinn', 'vun', 'an', 'hien', 'mäin', 'däin', 'säin', 'gesinn', 'schonn', 'wann', 'dann'}
NKEEP = {'mann', 'enn', 'sonn', 'ronn', 'wäin', 'fein', 'neen', 'roman', 'telefon', 'zon', 'person', 'kann', 'bann', 'stonn', 'eleng', 'dann', 'hin', 'in', 'spuenien', 'argentinien', 'kolumbien', 'andalusien', 'katalounien'}
SHORT = {v: k for k, v in NPAIR.items() if k in {'en', 'een', 'keen', 'hunn', 'ginn', 'vun', 'hien', 'mäin', 'däin', 'säin', 'schonn', 'den'}}
EOK = {'ze', 'se', 'ne', 'le', 'de', 'me', 'te', 'large', 'rose', 'orange', 'beige', 'ville'}

BAD = re.compile(NB + r"(?:"
    # 1. vācu vārdi, ko LB Hunspell pieņem vai kas biežāk iesprūk
    r"[Uu]nd|[Ii]st|[Nn]icht|[Ii]ch|[Aa]uch|[Ww]enn|[Dd]as|[Dd]ie|[Aa]ber|[Mm]it|[Vv]on|[Ff]ür|[Aa]uf|[Ee]ine[nmrs]?|[Ss]ind|[Hh]aben|[Ww]erden|[Ww]ird|[Ww]urde\w*|[Ww]ürde\w*|[Hh]eißt|[Hh]eute|[Ss]ehr|[Ss]chon|[Nn]och|[Nn]ur|[Ww]as|[Ww]er|[Ss]ondern|[Ii]mmer|[Oo]der auch nicht|[Dd]ieser|[Dd]iese[sn]?|[Ee]tw[ao]s?|[Kk]eine[nmrs]?|[Vv]iele|[Mm]ehr|[Zz]um Beispiel|[Dd]enn|[Dd]ass|[Ss]ich|[Dd]urch|[Ww]eil|[Gg]estern|[Ww]ährend|[Oo]hne|[Ss]o dass|[Mm]uß|[Ss]elbst"
    # 2. rakstība, kas nav LOD (labā forma — zināmo sarakstā UZDEVUMS391 2. punktā)
    r"|[Zz]réck\w*|[Tt]rotzdem|[Ww]ahrscheinlech\w*|[Rr]egelméisseg\w*|[Oo]nregelméisseg\w*|[Bb]aam|[Aa]xt|[Dd]unst|[Ee]rschéppt|[Ss]ervéieren|[Pp]räffung|[Pp]réifung|[Bb]ewosstlos|[Ff]réistéck\w*|[Ff]rühstück\w*|[Nn]ummerschëld|[Hh]ënner|[Vv]ielen? [Dd]ank|[Dd]éin|[Mm]éin|[Ww]atfir|[Ee]benso"
    # 4. Perfekt: sinn (ne hunn) kustībai un stāvokļa maiņai
    r"|(?:hunn|hu|hues|huet|hutt|hat|haten|hate) (?:(?:net|schonn|scho|ni|nach|gëschter|haut|och) ){0,3}(?:gaangen|gaang|komm|ukomm|zeréckkomm|bliwwen|opgestanen|opgestan|gestuerwen|gewuess|verschwonnen|geflunn|gewiescht|fortgaangen|fortgaang|erausgaangen|gesprongen|gefuer(?! huet))"
    # 5. salīdzinājums: méi … wéi (ne als)
    r"|[Mm]éi [^\W\d_]+ als|[Bb]esser als|[Aa]nescht als|[Ll]éiwer als|[Ee]sou [^\W\d_]+ als"
    # 6. LV „sarunā”, termini
    r"|[Aa]m Gespréich|[Aa]n (?:der|enger) Konversatioun|[Aa]m Dialog|[Aa]n der Ënnerhalung"
    r"|[Kk]onjunktiv\w*|[Ss]ubjunktiv\w*|[Zz]äitwuert|[Hh]aaptwuert|[Ee]egenschaftswuert|[Ff]irwuert|[Ee]enzuel|[Mm]éizuel|[Aa]kuten? Akzent|[Aa]kzentzeichen|[Dd]at Pronomen|[Dd]'Pronomen(?= (?:se|me|te|lo|la|le|nos|os|que|él|tú|usted)\b)"
    # 7. lielie / mazie burti: valoda kā lietvārds lielais, īpašības vārds mazais
    r"|(?:[Oo]p|[Aa]n|schwätz\w*|geschwat|léier\w*|kënn\w*|verst\w+) (?:spuenesch|däitsch|lëtzebuergesch|englesch|franséisch|portugisesch|italieenesch|lettesch)(?= [a-zäëé]|[.,;:!?)]|$)"
    r"|(?:[Ee]ng?|[Dd]éi|[Dd]en?|[Dd]'|[Dd]at|[Dd]er|[Vv]um|[Aa]m|[Ee]ngem|[Ee]nger|[Mm]at) ?(?:Spuenesch|Däitsch|Lëtzebuergesch|Englesch|Franséisch|Lettesch)(?:en|er|t|e)?(?= [A-ZÄËÉÖÜ][a-zäëéöü])(?! (?:Verb|Wuert) )"
    r"|(?<=[a-zäëé,] )(?:méindeg|dënschdeg|mëttwoch|donneschdeg|freideg|samschdeg|sonndeg|januar|februar|abrëll|juni|juli|august|september|oktober|november|dezember|spuenien|lëtzebuerg)"
    # 8. LV kalki
    r"|[Nn]et soen|[Ss]ot net|[Mm]erk dir|[Bb]enotze net|[Vv]erwiessele net"
    r"|[Ee]ch sinn \d+ Joer(?! al)|[Ee]t mécht kal|[Ee]s gëtt"
    r")" + NE)
# a, di, do u. c. — spāņu palīgvārdi, kas lasās kā LB vārdi
BARE = re.compile(NB + r"(a|de|en|es|no|se|si|un|o|y|lo|al|mi|ni|da|di|e|u)(?=[.,;)]| ?:|$)")
TERM = re.compile(r'präpos|pronom|artikel|wuert|wierder|buschtaf|form|konjunk|endung|partik|silb|laut|vokal|konsonant|grupp|suffix|prefix|verb|partizip|infinitiv|adverb|adjektiv|ausdrock|negatioun|substantiv|persounen|\+|[\-–—/]\s*$|=\s*$', re.I)
FIN = r"(?:sinn|si|bass|ass|sidd|war|waars|waren|ware|hunn|hu|hues|huet|hutt|hat|has|haten|hate|kann|kanns|kënnt|wëll|wëlls|wëllt|muss|musst|soll|solls|sollt|däerf|däerfs|däerft|ginn|gi|gees|geet|gitt|gëtt|gëss|kënns|kommen|komme|maacht|maachs|mécht|weess|wunnt|wunns|schafft|schaffs)"
SUBJ = r"(?:ech|du|de|hien|hie|hatt|si|se|mir|mer|dir|der|Dir|Der|et|een|ee|d'[A-ZÄËÉ][^\W\d_]+|de [A-ZÄËÉ][^\W\d_]+|den [A-ZÄËÉ][^\W\d_]+)"
SUBC = re.compile(NB + r"(datt|well|obwuel|ob|wann|bis|soubal|wärend|ier|nodeems|soulaang) (" + SUBJ + r") (" + FIN + r") ((?:net )?[^\W\d_']+)" )
VERBISH = re.compile(r'^(?:ge|be|ver|ent|er|zer|ëm|un|op|aus|of|zou|mat|fort|ukomm)|(?:en|nn|un|e|ss|mm|t)$')
ADVF = r"(?:Gëschter|Haut|Muer|Elo|Dacks|Dofir|Heiansdo|Ëmmer|Ni|Duerno|Lescht Joer|Lescht Woch|Geschwënn|Hei|Do|Leider|Vläicht|Op eemol|Endlech|Fir d'éischt|Spéider|All Dag|Haut den Owend|Fréier|Meeschtens|Normalerweis|Dann|Da)"
V2 = re.compile(r'(?:^|[.!?“] |: )(' + ADVF + r" (?:ech|du|hien|hie|hatt|si|mir|dir|Dir|et|een|ee) [a-zäëéöü]+)")
DIRI = re.compile(r'(?:^|[.;:!?—] )(?:Verwiesselt|Benotzt|Sot|Mierkt Iech|Schreift|Denkt|Vergiesst|Setzt|Iwwersetzt|Kuckt|Passt op|Huelt|Wielt|Stellt Iech)(?: net| iech| Iech|,| \w+)' )
NAMES = r"(?:Ana|Juan|María|Pedro|Luis|Carlos|Marta|Pablo|Carmen|José|Elena|Antonio|Laura|Sofía|Diego|Miguel|Lucía|Marcos|Javier|Isabel|Rosa|Manuel|Paula|Eva|Julia|Andrés|Jorge|Raúl|Teresa|Clara|Mario|Sara|Daniel|David|Alberto|Pilar|Irene)"
NAMEOK = re.compile(r"(?:[Dd]'|[Dd]en? |[Dd]em |[Dd]er |[Vv]um |[Bb]eim |[Mm]am |[Zz]um |[Uu]m |[Aa]m |[Hh]eeschen |[Hh]eescht |[Hh]eeschs |[Ss]inn |[Ss]i |[Aa]ss |[Nn]umm |[Mm]adame |[Hh]är |[Ff]ra |[Gg]enannt |[Ss]ant |[Ss]an |, |: |„|\(|[Mm]oien |[Ää]ddi |[Mm]erci |[Kk]omm |[Nn]een |[Jj]o |[Hh]allo |[A-ZÁÉÍÓÚ][^\W\d_]+ |’)$")


def w_toks(t): return re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*", t)


def strip_es(t):
    return re.sub(r'[¿¡][^?!]*[?!]+', ' ', t)


def nrule(t, pure, S, SP, ES):
    """n-likums: n krīt pirms līdzskaņa (izņemot n d t z h); paliek pirms patskaņa, n d t z h un pieturzīmes"""
    o = []
    T = [(m.group(), m.start(), m.end()) for m in re.finditer(r"[^\W\d_]+", t)]
    for (a, s, e), (b, s2, e2) in zip(T, T[1:]):
        if t[e:s2] != ' ' or b in ('s', 'S'): continue  # „wann s de”, „deen s du”
        la, lb = a.lower(), b.lower()
        if not pure and la in S and (not SP(a) or lb in S or ES(b)): continue  # spāņu citāts; LB vārds pirms spāņu vārda — pēc rakstības („de Pronome se”, „de Pronomen os”)
        if t[s - 1:s] in ("'", '-', '’') and la != 'ass': continue
        if b[0] in VND:
            if la in SHORT and not (la == 'de' and (re.search(r"(?:s|t|ss|we|wéi|wat|datt|wou) $", t[:s]) or lb in S)) and not (not pure and (la in S)):
                if la == 'e' and a == 'E' and not pure: continue
                o.append(f'n-likums: „{a} {b}” → „{SHORT[la]} {b}” (n paliek pirms patskaņa un n, d, t, z, h)')
            elif len(la) > 3 and la.endswith('e') and a[:1].islower() and not la.endswith('ee') and la not in EOK and SP(a + 'n') and SP(a):
                o.append(f'n-likums: „{a} {b}” → „{a}n {b}”')
        elif b[0].isalpha():
            if la in NSTRICT and not (la in S and not pure):
                o.append(f'n-likums: „{a} {b}” → „{NPAIR[la]} {b}” (n krīt pirms citiem līdzskaņiem)')
            elif len(la) > 3 and la.endswith('en') and la not in NKEEP and not (a[:1].isupper() and (la in S or not SP(a) or a == 'Wien')) and SP(a) and SP(a[:-1]):
                o.append(f'n-likums: „{a} {b}” → „{a[:-1]} {b}”')
    return o


def check(t, pure, S, SP, ES, DE=None, es_src='', allowed_bare=()):
    o = []
    tq = re.sub(r'\([^)]*\)|„[^“]*“', ' ', t) if not pure else re.sub(r'\([^)]*\)', ' ', t)
    u = strip_es(t)
    # vācu vai neiztulkots spāņu vārds
    for w in dict.fromkeys(w_toks(u)):
        if SP(w) or w.lower() in S or "'" in w or w in PROPER: continue
        if DE is not None and DE(w) and not (ES(w) and not pure): o.append(f'vācu (ne luksemburgiešu) vārds „{w}”: {t[:80]}')
        elif pure and w[:1].islower() and ES(w): o.append(f'spāņu (ne luksemburgiešu) vārds „{w}”: {t[:80]}')
    if pure:
        sw = [w for w in w_toks(tq) if w[:1].islower() and w.lower() in S and not SP(w) and ES(w)]
        if sw: o.append(f'neiztulkots spāņu vārds {sw}: {t[:80]}')
    for m in BAD.finditer(u):
        x = m.group()
        if x.lower() in S or not pure and x.lower() in {a.lower() for a in allowed_bare}: continue
        o.append(f'nevēlams vārds/forma „{x}”: …{u[max(0, m.start() - 25):m.end() + 25]}…')
    if re.search(r"(?<![^\W\d_])[Dd]['’] \w", t): o.append(f"atstarpe aiz d' („d'Haus“): {t[:70]}")
    if 'ß' in t: o.append(f'burts ß luksemburgiešu valodā nav (ss): {t[:70]}')
    o += nrule(u, pure, S, SP, ES)
    for m in SUBC.finditer(u):
        nx = m.group(4).split()[-1]
        if t[m.end():m.end() + 1] in '.,;:!?)“' and VERBISH.search(nx): continue
        if VERBISH.search(nx) and re.match(r"(?: [^\W\d_]+(?:en|nn|t|e))?[.,;:!?)“]", u[m.end():]): continue
        if nx in ('an', 'a', 'oder') or u[m.end():m.end() + 1] == "'" and 0: continue
        o.append(f'palīgteikumā darbības vārds beigās („datt hie muer kënnt”): „{m.group()}”')
    for m in V2.finditer(u): o.append(f'V2 — pēc apstākļa vispirms darbības vārds („Gëschter hunn ech …”): „{m.group(1)}”')
    # pēdiņas, apostrofs, atstarpes
    if re.search(r"(?:^|[\s(])'(?!t\s)[^']{1,60}'(?![^\W\d_])", t): o.append(f"'…' kā pēdiņas (jābūt „…“): {t[:70]}")
    if '‚' in re.sub(r'„[^“]*“', '', t): o.append(f'‚…‘ ārpus „…“: {t[:70]}')
    if '”' in t or t.count('„') != t.count('“'): o.append(f'pēdiņas „…“ — aizverošā ir “ (U+201C): {t[:70]}')
    if re.search(r' [.,;:!?)]|\( ', t.replace(' …', '')): o.append(f'lieka atstarpe pirms pieturzīmes: {t[:80]}')
    if '’' in t: o.append(f"apostrofs jābūt taisnais ': {t[:70]}")
    # personvārds ar artikulu (d'Ana, de Juan)
    if pure:
        for m in re.finditer(NB + NAMES + NE, t):
            if m.start() == 0 and re.match(r' ?[,!?]', t[m.end():]) or NAMEOK.search(t[:m.start()]): continue
            o.append(f"personvārds bez artikula „{m.group()}” (d'Ana, de Juan, mam Juan; bez artikula tikai uzrunā un aiz heeschen/sinn): {t[:70]}")
    if not pure:
        if m := DIRI.search(u): o.append(f'uzruna „du” (Mierk dir, Benotz, So, Verwiessel net, Vergiess net): „{m.group()}”')
        for m in BARE.finditer(t):
            w = m.group(1); pre = t[max(0, m.start() - 45):m.start()]
            if w not in S or re.search(r"[„\-']\s?$", pre) or TERM.search(pre): continue
            p0 = re.findall(r'[^\W\d_]+', pre)[-1:]
            if p0 and any(re.search(NB + re.escape(f'{p0[0]} {w}') + NE, e) for e in allowed_bare): continue
            o.append(f'kails spāņu „{w}” lasās kā luksemburgiešu vārds — ar terminu (d\'Präpositioun a, de Pronomen se): …{t[max(0, m.start() - 25):m.end() + 5]}…')
        for m in re.finditer(NB + r"(?:Verb|Wuert|Präpositioun|Konjunktioun|Pronomen|Substantiv|Adjektiv|Form|Artikel|Adverb|Ausdrock) ([A-ZÁÉÍÓÚÑ][a-záéíóúñü]*)(?= )", t):
            if m.group(1).lower() in S and not SP(m.group(1)): o.append(f'spāņu vārds aiz termina ar lielo burtu „{m.group()}” (mazais)')
        for m in re.finditer(r"(?<![^\W\d_\-])([a-záéíóúñü]+)-(Verb|Form|Wuert|Saz|Endung|Konstruktioun)\w*", t):
            if m.group(1) in S: o.append(f'saliktenis ar spāņu vārdu „{m.group()}” — „d\'Verb {m.group(1)}”, „d\'Form {m.group(1)}”')
    return o


def _noise():
    import glob, json, os, sys, collections
    R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '../../../../..'))
    sys.path.insert(0, os.path.join(R, '../..')); import check_cards_lang as C
    SP = C.Spell(C.LANG['lb']['hun']) if 'lb' in C.LANG else C.Spell(C.CACHE + '/lb/lb_LU'); DE = C.Spell(C.CACHE + '/de/de_DE_frami')
    n = 0; cnt = collections.Counter(); ex = collections.defaultdict(list)
    for f in sorted(glob.glob(ROOT + '/data/lb/*.js')):
        for m in re.finditer(r'"lv": ("(?:[^"\\]|\\.)*")', open(f, encoding='utf-8').read()):
            s = json.loads(m.group(1))
            if ' • ' in s or len(s) < 12: continue
            n += 1
            for x in check(s, True, set(), SP, lambda w: False, DE):
                k = x[:14]; cnt[k] += 1; ex[k].append((x[:150], s[:110]))
    print(n, 'teksti', cnt.most_common())
    for k in ex:
        for x in ex[k][:int(sys.argv[1]) if len(sys.argv) > 1 else 12]: print('  ', *x, sep=' | ')


if __name__ == '__main__':
    _noise()
