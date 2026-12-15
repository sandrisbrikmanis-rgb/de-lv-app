#!/usr/bin/env python3
"""sq_rules.py — albāņu teksta pārbaudes spāņu kursa kartītēm (check_cards_lang.py, LANG['sq'] sqv2=True).
check(t, pure, S, SP, ES, es_src, lt, is_expl0) → [brīdinājumi]; suffix(t, S, SP, ES, lt) → [kļūdas] (albāņu galotne pie spāņu vārda).
pure = tīri albāņu lauks (translation, meaning, piemēra tulkojums); lt = tā paša lauka LV teksts.
Trokšņa mērīšana uz data/sq (vācu kursa albāņu teksti): HUNSPELL_CACHE=… python3 sq_rules.py [cik piemēru katram veidam]"""
import re

NB = r'(?<![^\W\d_])'; NE = r'(?![^\W\d_])'; W1 = r'[^\W\d_]+'
# spāņu vārdi, ko pieņem arī sq Hunspell, bet albāņu teikumā gandrīz noteikti ir neiztulkots spāņu vārds
ES_ONLY = {'un', 'y', 'de', 'tu', 'solo', 'gente', 'tres', 'hora'}
PART = r'[^\W\d_]+(?:uar|yer|ur|ar|rë|në|ënë|jtur|thur|lur)'  # pjesore: shkuar, thyer, hapur, marrë, dhënë
# īstenības izteiksme, kam lidhorē ir cita forma (shkon → të shkojë, është → të jetë); hap, mbyll, rri, lë, di … 1. pers. ir vienādas — nav sarakstā
IND3 = (r'(?:është|ka|jam|janë|kanë|vjen|bën|merr|jep|flet|sheh|hyn|del|shkruan|lexon|gjen|pret|vret|njeh|kthen'
        r'|(?!mund|thon|fton|zon|ton|son|on)[^\W\d_]{2,}on)')
CL = r"(?:(?:më|të|e|i|na|ju|u|ia|ma|ta|jua|ua) )?"
MONTH = r'Janar|Shkurt|Prill|Maj|Qershor|Korrik|Gusht|Shtator|Tetor|Nëntor|Dhjetor'

BAD = re.compile(NB + r"(?:"
    # trūkst ë: formas, ko Hunspell pieņem, vai vārdi ar citu nozīmi (ne = mēs / në = -ā; me = ar / më = man)
    r"[Ss]hume|[Qq]e(?= [a-zëç])|[Mm]e (?=(?:pëlqe|dhemb|duhe[tj]|vjen keq|duket|mungo))(?:" + W1 + r")|[Nn]e (?:shtëpi|orën|fund|fillim|spanjisht|shqip|punë|Madrid\w*|Spanjë|gjuhën|shumës|njëjës)"
    r"|asht|nji|tue|[Kk]am me [^\W\d_]+(?:ue|ur|ba|shku)"  # gegu formas
    r"|[Nn]ëqoftëse|[Ee]dhepse|[Aa]të here|[Mm]e gjithatë|[Mm]e që(?= [^\W\d_]+ )(?!të)|[Pp]ër veç|[Aa]s njëherë|[Çç]'farë|[Cc]'është|[Dd]ika"
    # noliegums: të mos (ne të nuk), nuk do të (ne do të mos), divkāršais noliegums
    r"|(?<!me )(?<!për )(?<!pa )(?<!te )(?<!tek )(?<!nga )(?<!Me )(?<!Për )të nuk|[Dd]o të mos|[Nn]uk (?:harro|thuaj|ngatërro)" + NE +
    # do të / duhet të / mund të / dua të / para se të / që të + lidhore (ne īstenības izteiksme)
    r"|(?:[Dd]o|[Dd]uhet|[Dd]uhej|[Mm]und|[Dd]ua|[Dd]o (?:të )?dua|[Dd]ëshiroj|[Pp]ara se|[Nn]ë vend që|[Pp]ërpiqem|[Mm]undohem|[Ff]illoj|[Vv]azhdoj) (?:që )?të " + CL + IND3 +
    r"|[Nn]ëse (?:do të )" + CL + r"[^\W\d_]+(?:ja|je|nte|nim|nit|nin|sha|she|shte|shim|shit|shin)"  # si tuviera → po të kisha / sikur të kisha
    r"|[Dd]uke (?:të |[^\W\d_]+(?:oj|on|ojnë|ojmë|oni)" + NE + r")|[Pp]a të [^\W\d_]+(?:ojë|osh|ojmë|esh)"
    # hispānismi rekcijā
    r"|[Mm]endo(?:j|n|jnë|jmë|va|i) në (?:ty|mua|atë|ju|ne|të ardhmen)|[Ëë]ndërro(?:j|n|jnë|jmë|va|i|ja) me|[Vv]are(?:t|n|sh|m) (?:në|me)(?= (?:moti\w*|ty|mua|ju|ai|ajo|rrethan\w*|çmimi\w*|koh\w*|situat\w*))|i dashuruar (?:nga|prej)|e dashuruar (?:nga|prej)"
    r"|[Bb]ën (?:një|dy|tre|tri|katër|pesë|gjashtë|shtatë|tetë|nëntë|dhjetë|shumë|disa) (?:vit|vjet|ditë|muaj|javë|orë|minuta)"
    r"|(?:[Kk]am|[Kk]e|[Kk]a|[Kk]emi|[Kk]eni|[Kk]anë|[Kk]isha|[Kk]ishte) (?:\d+|[^\W\d_]+mbëdhjetë|njëzet|tridhjetë|dyzet)(?: e [^\W\d_]+)? (?:vjet|vite)(?= ?[.!?,;]|$)"
    r"|[Ss]hko(?:j|n|jmë|jnë|ni) (?:në|për) (?:ha|fle|pi|blej|punoj)"
    # LV „sarunā”, termini
    r"|[Nn]ë bised(?:ë|a|at)" + NE + r"(?! (?:me|e|telefonike|të))|[Nn]ë bashkëbisedim"
    r"|[Rr]efleksiv\w*|[Ii]nfinitiv\w*|[Ss]ubjunktiv\w*|[Kk]onjunktiv\w*|[Ii]mperativ(?:i|in|it)?|[Ii]ndikativ\w*|[Aa]djektiv\w*|[Aa]dverb(?:i|in|e|et)?|[Pp]repozicion\w*|[Ss]ubstantiv\w*|[Pp]lural(?:i|in|it)?|[Ss]ingular(?:i|in|it)?"
    r"|[Aa]rtikull(?:i|in)? i (?:shquar|pashquar)|[Oo]bjekt(?:i|in|it)? i (?:drejtë|zhdrejtë)|[Vv]okal(?:i|e|et|ja|en)?|[Ss]ilab\w*|[Aa]kcent\w*|[Tt]heks(?:i|in|it)? (?:akut|grafik|i shkruar)"
    # mazie / lielie burti
    r"|(?<=[a-zëç,] )(?:Spanjisht\w*|Spanjoll\w*|Anglisht\w*|Anglez\w*|Frëngjisht\w*|Francez\w*|Gjermanisht\w*|Gjerman(?:in|e|ë|ët)|Italisht\w*|Shqip(?:en|e|es|ja)?|Letonisht\w*|Letonez\w*|" + MONTH + r"|E (?:Hënë|Martë|Mërkurë|Enjte|Premte|Shtunë|Diel)|e (?:Hënë|Martë|Mërkurë|Enjte|Premte|Shtunë|Diel))"
    r"|(?<=[a-zëç,] )(?:Ju|Juve|Juaj|Tuaj)"
    r")" + NE)
JUV = re.compile(r'(?:^|[.;:!?—] )(?:Mos (?:e |i |t\'i |)(?:ngatërroni|thoni|harroni|përdorni|shkruani|përktheni|vendosni)|Përdorni|Mbani mend|Thoni|Shkruani|Mësoni|Kujtoni|Kujtohuni|Vini re|Zgjidhni|Vendosni|Shikoni|Shihni|Kontrolloni|Kini|Krahasoni|Lidheni|Mësojeni|Mendoni|Pyesni)' + NE)
# nyja e përparme: šie īpašības vārdi bez i / e / të / së nav iespējami
ART = r'(?:madh|madhe|mëdhenj|mëdha|vogël|vogla|rinj|vjetër|vjetra|kuqe|bardhë|bardha|verdhë|gjelbër|kaltër|rëndësishëm|rëndësishme|përditshëm|përditshme|zakonshëm|zakonshme|përgjithshëm|përgjithshme|nevojshëm|nevojshme|mundshëm|mundshme|rregullt|parregullt|shquar|pashquar|drejtpërdrejtë|lodhur|sëmurë)'
NOART = re.compile(NB + r'(' + W1 + r') (' + ART + r')' + NE)
ART_OK = {'i', 'e', 'të', 'së', 'më', 'shumë', 'pak', 'aq', 'kaq', 'dhe', 'ose', 'apo', 'a', 'jo', 'dikur', 'u', 'jam', 'je', 'është', 'jemi', 'jeni', 'janë', 'isha', 'ishte', 'qenë', 'duke', 'pa', 'kam', 'ke', 'ka', 'kemi', 'kanë', 'kishte', 'kisha', 'keni'}
TERM = re.compile(r'folj|parafjal|përem|nyj|fjal|shkronj|form|lidhëz|mbares|ndajfolj|mbiem|em[ëe]?r|rrokj|zanor|grup|parashtes|prapashtes|tingull|shprehj|ndërtim|togfjal|trajt|pjes|pasthirr|numëror|pyet|grimc|spanjisht(?:ja|es|en)?|barasvler|përgjigj|çift|\+|[\-–—/]\s*$', re.I)
BARE = re.compile(NB + r'(a|e|y|o|u|me|te|se|si|tu|mi|la|le|lo|de|del|al|un|por|para|mal|di|do|va|ven|era|ama|mira|sapo|bota|gota|copa|pena|pata|rosa|nata|dele|vale)(?=[.,;)!?]| ?:| — | \+|$)')
PREP_BARE = re.compile(NB + r'((?:[Mm]e|[Pp]as|[Nn]ga|[Pp]a|[Pp]ër|[Pp]ara|[Ss]i|[Nn]dërsa|[Kk]urse|[Dd]he|[Oo]se|[Jj]o) (?:por|para|se|si|me|te|a|e|y|o|de|la|mi|di|un|del))(?= (?:do të thotë|tregon|përdoret|shpreh|vendoset|shënon|përkthehet|lidh)|[.,;:)]|$)')
CASE_ABL = re.compile(NB + r'((?i:pas|para|përpara|prej|sipas|përveç|kundër|rreth|pranë|afër|larg|midis|ndërmjet|brenda|jashtë|krahas|përballë|mes)) (' + W1 + r'(?:in|un|ën))' + NE)
CASE_NOM = re.compile(NB + r'([Nn]ga|[Tt]e|[Tt]ek) (' + W1 + r'(?:in|un|ën|it|ut|ës|së))' + NE)
CASE_ACC = re.compile(NB + r'([Mm]e|[Nn]ë|[Pp]ër|[Pp]a|[Mm]bi|[Nn]ën|[Nn]dër) (' + W1 + r'(?:it|ut|isë|së))' + NE)
NUMW = r'(?:një|dy|tre|tri|katër|pesë|gjashtë|shtatë|tetë|nëntë|dhjetë|shumë|disa|pak|çdo|ca|gjithë|asnjë|njëri|tjetër)'
SUFF = ('it', 'in', 'ut', 'un', 'ës', 'ën', 'së', 'në', 've', 'ja', 'jes', 'jen', 'ra', 'i', 'u', 'ë')


def strip_es(t):
    return re.sub(r'[¿¡][^?!]*[?!]+', ' ', t)


def suffix(t, S, SP, ES, lt=''):
    """E — albāņu galotne pie spāņu vārda: „ser-i”, „ser'it”, „estarin”, „indefinidoja”. Īpašvārdi (Juanit, Anën) drīkst."""
    o = []; L = set(re.findall(W1, lt))
    for m in re.finditer(NB + r"(" + W1 + r")['’\-](it|in|i|un|ut|u|a|n|t|në|së|ën|ës|ja|jes|jen|ve|et|e)" + NE, t):
        b = m.group(1)
        if b[:1].islower() and len(b) > 1 and (b.lower() in S or ES(b) and not SP(b)) and not SP(m.group()): o.append(f'albāņu galotne pie spāņu vārda „{m.group()}” (vajag: „folja {b}”, „foljes {b}”, „parafjalën {b}”)')
    for w in re.findall(W1, t):
        if len(w) < 4 or not w[:1].islower() or w in L or w.lower() in S or SP(w) or ES(w): continue
        for s in SUFF:
            b = w[:-len(s)]
            if w.endswith(s) and len(b) > 1 and (b in S or len(b) > 3 and ES(b) and not SP(b)): o.append(f'albāņu galotne pie spāņu vārda „{w}” = {b} + -{s} (vajag: „folja {b}”, „fjala {b}”)'); break
    return o


def gender(n, SP):
    """m / f / None pēc noteiktās formas Hunspell vārdnīcā ; nav viennozīmīgi → None"""
    if n.endswith('ër') and SP(n[:-2] + 'ri'): return 'm'  # libër → libri
    if n.endswith('i') and len(n) > 3: return 'm' if SP(n + 'u') else 'f' if SP(n + 'a') else None  # njeriu, shtëpia
    if n.endswith('ë') and len(n) > 3:
        m, f = SP(n[:-1] + 'i'), SP(n[:-1] + 'a')
        return 'm' if m and not f else 'f' if f and not m else None
    if n.endswith('e') and SP(n + 'ja') or n.endswith('je'): return 'f'
    if n[-1] not in 'aeiouyë' and SP(n + 'i') and not SP(n + 'a'): return 'm'
    return None


def check(t, pure, S, SP, ES, es_src='', lt='', expl0=False, allowed=()):
    o = []; u = strip_es(t)
    if pure:
        tq = re.sub(r'\([^)]*\)|„[^“]*“', ' ', t)
        sw = [w for w in re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", tq) if w[:1].islower() and (w in ES_ONLY or not SP(w)) and (ES(w) or w in S)]
        if sw: o.append(f'spāņu (ne albāņu) vārds albāņu tekstā {sw}: {t[:80]}')
    for m in BAD.finditer(u):
        if not pure and all(w.lower() in S for w in re.findall(W1, m.group())): continue
        o.append(f'nevēlami vārdi/forma „{m.group()}”: …{u[max(0, m.start() - 25):m.end() + 25]}…')
    for m in NOART.finditer(u):
        a, w = m.groups()
        if a.lower() in ART_OK or w in ('lodhur', 'sëmurë', 'shquar') and a.lower() in ('u', 'jam'): continue
        o.append(f'trūkst nyja e përparme (i / e / të / së) „{m.group()}”')
    for m in re.finditer(NB + r'një (' + W1 + r') (i|e) (' + W1 + r')', u):
        n, a, x = m.groups(); g = gender(n, SP) if n.islower() else None
        if g and (g == 'm') != (a == 'i') and not re.match(NUMW + '$', x) and x not in ('nuk', 'ka', 'kam', 'ke', 'ky', 'kjo'):
            o.append(f'nyja nesaskan ar dzimti: „{m.group()}” ({n} — {"vīr." if g == "m" else "siev."} dz.: një {n} {"i" if g == "m" else "e"} …)')
    for R, need in ((CASE_ABL, 'rrjedhore (-it/-ut/-ës/-së)'), (CASE_NOM, 'emërore (nga shtëpia, te mjeku)'), (CASE_ACC, 'kallëzore (me Juanin, në shtëpi)')):
        for m in R.finditer(u):
            w = m.group(2); p = m.group(1).lower()
            nm = w[:1].isupper() and any(w.lower() == x + y for x in S if len(x) > 2 for y in ('it', 'in', 'ut', 'un')) or w[:1].isupper() and any(x.endswith('a') and w.lower() in (x[:-1] + 'ës', x[:-1] + 'ën', x + 's', x + 'n') for x in S)
            if w.lower() in S and not w[:1].isupper() or w.lower() in CASE_OK or not nm and not SP(w): continue
            if w.endswith('së') and SP(w[:-1] + 'a') or w.endswith('it') and (SP(w[:-2] + 've') or SP(w[:-1] + 've')) or w.endswith('ët'): continue  # klasë → klasa; vëllezërit (dsk. noteiktā kallëzore)
            if R is CASE_NOM and (w.endswith('ës') and SP(w + 'i') or w.endswith(('in', 'un', 'it', 'ut', 'ën')) and SP(w + 'i') and not w[:1].isupper()): continue
            if R is CASE_ABL and w.endswith(('in', 'un')) and SP(w + 'i') and not w[:1].isupper(): continue
            if R is CASE_ACC and (SP(w + 'i') or SP(w + 'in')) and not w[:1].isupper(): continue
            o.append(f'locījums aiz „{p}” — vajag {need}: „{m.group()}”')
    # pieturzīmes, pēdiņas
    if re.search(r'(?:^|[\s(])“', t): o.append(f'atverošās pēdiņas jābūt „ (…“ tikai beigās): {t[:70]}')
    if t.count('„') != t.count('“'): o.append(f'nesabalansētas pēdiņas „…“: {t[:70]}')
    if '«' in re.sub(r'„[^“]*“', '', t): o.append(f'«…» ārpus „…“ (jābūt „…“): {t[:70]}')
    if re.search(r' [.,;:!?)](?!\.)|\( ', re.sub(r' (?:…|\.\.\.)', '', t)): o.append(f'lieka atstarpe pirms pieturzīmes: {t[:80]}')
    if re.search(r"[^\W\d_]' [^\W\d_]", t): o.append(f"atstarpe aiz apostrofa (s'kam, ç'është, t'i): {t[:70]}")
    if not pure and ' – ' in t: o.append(f'domuzīme „–” (skaidrojumos „—”, kā LV): {t[:70]}')
    body = t.split(':', 1)[1] if expl0 and ':' in t else t
    for s in re.split(r'[.!?;](?:\s|$)', body):
        if len(re.findall(r':(?=\s)', re.sub(r'\([^)]*\)', '', s))) > 1: o.append(f'divi koli vienā teikumā: {s.strip()[:90]}')
    if not pure:
        if m := JUV.search(u): o.append(f'uzruna „ti” (Përdor, Mbaj mend, Thuaj, Mos e ngatërro, Mos harro): „{m.group()}”')
        for m in BARE.finditer(u):
            w = m.group(1); pre = u[max(0, m.start() - 45):m.start()]
            if w not in S and w.lower() not in S or re.search(r'[„«]\s?$', pre) or TERM.search(pre) or not re.search(NB + re.escape(w) + NE, lt): continue
            p0 = re.findall(W1, pre)[-1:]
            if any(re.search(NB + re.escape(f'{x} {w}') + NE, e) for x in p0 for e in allowed): continue
            o.append(f'kails spāņu „{w}” lasās kā albāņu vārds — ar terminu („parafjala por”, „përemri se”): …{u[max(0, m.start() - 25):m.end() + 5]}…')
        for m in PREP_BARE.finditer(u):
            w = m.group(1).split()[-1]
            if w in S and re.search(NB + w + NE, lt): o.append(f'kails spāņu „{w}” lasās kā albāņu vārds — ar terminu („parafjala {w}”, „fjala {w}”): „{u[max(0, m.start() - 10):m.end() + 15]}”')
        for m in re.finditer(r'(?:^|[.;:!?—] )(Por|Para|Me|Se|Si|Te|Mi|La|Le|De|Del|Un|A|E|O|Y|Di|Mal|Era|Tu) (?=(?:do të thotë|tregon|përdoret|shpreh|vendoset|shënon|qëndron|përkthehet|nuk|është|vjen|lidh|ka|\+|—))', u):
            if m.group(1).lower() in S and re.search(NB + m.group(1) + NE, lt): o.append(f'teikuma sākumā spāņu „{m.group(1)}” lasās kā albāņu vārds — „Parafjala {m.group(1).lower()} …”, „Përemri se …”: {u[m.start():m.end() + 25]}')
        for m in re.finditer(NB + r'(?i:folj|parafjal|përemr|nyj|fjal|lidhëz|mbiemr|emr|ndajfolj|shprehj|form)(?:a|ja|i|ën|es|ës|en|in|it|e)? ([A-ZÁÉÍÓÚÑ][a-záéíóúñü]*)(?= )', u):
            if m.group(1).lower() in S: o.append(f'spāņu vārds aiz termina ar lielo burtu „{m.group()}” (mazais)')
    if pure and es_src:
        e = es_src
        if re.search(NB + r'[Tt](?:engo|ienes?|enemos|ienen|enía|uv\w+) \w+(?: y \w+)? años', e) and 'vjeç' not in t: o.append(f'tener … años → „jam … vjeç”: {t[:70]}')
        if re.search(r'gusta(?:n|ban|ron)' + NE, e) and not re.search(r'pëlqe(?:jnë|nin|yen|jn)|[Dd]ua|[Dd]uan', t): o.append(f'gustan → „më pëlqejnë” (daudzskaitlis): {t[:70]}')
        if re.search(r'duele[n]' + NE, e) and not re.search(r'dhemb(?:in|nin|ën|jnë)', t): o.append(f'duelen → „më dhembin” (daudzskaitlis): {t[:70]}')
        if re.search(NB + r'[Uu]sted', e) and re.search(NB + r'(?:ti|ty|[Tt]ë lutem|yt|jote|je|ke|ishe|kishe)' + NE, t): o.append(f'usted / ustedes → „ju” + 2. pers. daudzskaitlis: {t[:70]}')
        if re.search(NB + r'(?:[Tt]ú|contigo)' + NE, e) and re.search(NB + r'(?:[Jj]u lutem|juaj|tuaj)' + NE, t): o.append(f'tú → „ti”: {t[:70]}')
        if re.search(NB + r'(?:[Vv]oy|[Vv]as|[Vv]a|[Vv]amos|[Vv]ais|[Vv]an) a [^\W\d_]+(?:ar|er|ir)(?:me|te|se|nos|lo|la|le)?' + NE, e) and re.search(NB + r'shko(?:j|n|jmë|ni|jnë)' + NE, t, re.I): o.append(f'ir a + infinitivo → „do të + lidhore” (ne shkoj): {t[:70]}')
        if re.search(NB + r'(?:[Aa]yer|[Aa]noche|[Aa]nteayer|pasad[oa]|en \d{4})' + NE, e) and re.search(NB + r'(?:kam|ke|ka|kemi|keni|kanë) (?:' + PART + r')' + NE, t, re.I) and not re.search(NB + r'(?:[Hh]e|[Hh]as|[Hh]a|[Hh]emos|[Hh]an|[Hh]abéis)' + NE, e): o.append(f'noteikts pagātnes laiks (dje, vitin e kaluar) → e kryera e thjeshtë (shkova, fola): {t[:70]}')
        if not t.rstrip().endswith('?') and re.search(NB + r'[Kk]ur do të' + NE, t): o.append(f'cuando + subjuntivo → „kur të + lidhore” (Kur të vish): {t[:70]}')
    return o


CASE_OK = {'in', 'un', 'kuptimin', 'vet', 'gjithë', 'së', 'së', 'kësaj', 'asaj', 'ditën', 'natën', 'shpejtësi', 'kështu', 'nisën', 'ishin', 'bën', 'zbresin'}


def _noise():
    import collections, glob, json, os, sys
    R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '../../../../..'))
    sys.path.insert(0, os.path.join(R, '../..')); import check_cards_lang as C
    SP = C.Spell(C.LANG['sq']['hun']); ES = lambda w: False
    n = 0; cnt = collections.Counter(); ex = collections.defaultdict(list)
    for f in sorted(glob.glob(ROOT + '/data/sq/*.js')):
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'"lv": ("(?:[^"\\]|\\.)*")', t):
            s = json.loads(m.group(1)).replace('”', '“')
            if ' • ' in s or len(s) < 12: continue
            n += 1
            for x in check(s, True, set(), SP, ES): k = x[:26]; cnt[k] += 1; ex[k].append((x[:170], s[:110]))
    print(n, 'teksti', sum(cnt.values()), cnt.most_common())
    for k in ex:
        for x in ex[k][:int(sys.argv[1]) if len(sys.argv) > 1 else 12]: print('  ', *x, sep=' | ')


if __name__ == '__main__':
    _noise()
