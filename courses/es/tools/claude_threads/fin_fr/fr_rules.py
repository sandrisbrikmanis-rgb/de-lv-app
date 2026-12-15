#!/usr/bin/env python3
"""fr_rules.py — franču teksta pārbaudes spāņu kursa kartītēm (check_cards_lang.py, LANG['fr'] frv2=True).
check(t, pure, S, SP, ES, es_src) → [brīdinājumi]. pure = tīri franču lauks (translation, meaning, piemēra tulkojums).
Trokšņa mērīšana uz data/fr (vācu kursa franču teksti): python3 fr_rules.py"""
import re

NB = r'(?<![^\W\d_])'; NE = r'(?![^\W\d_])'
W1 = r"[^\W\d_]+"
# spāņu vārdi, ko pieņem arī fr Hunspell (reti vārdi), bet franču teikumā gandrīz noteikti ir neiztulkots spāņu vārds
ES_ONLY = {'las', 'al', 'con', 'sin', 'para', 'casa', 'gente', 'nota', 'forma', 'este', 'sino', 'mi', 'mis', 'sobre', 'largo', 'carta', 'mesa', 'mas', 'mucha', 'gracias', 'das', 'solo', 'sala', 'cena', 'puerta', 'agua', 'pero', 'muy', 'el', 'los', 'del', 'una', 'por', 'ser', 'estar'}
# h aspiré — bez elīzijas (le haricot, la honte, le héros)
HASP = (r'h(?:a(?:ch|ï|i[ens]|ll|lt|mac|mburg|mster|nch|nd|ngar|nt|pp|r(?:cel|d|eng|gn|icot|nais|p)|s(?:ard|ch)|t[ei]|u(?:sse|t)|v|y|sh|lo(?:$|s$|w)|le(?:t)|ra)|â[lt]|é(?:riss|ros$|ron|l(?:er|a))|er(?:ni|s)|eurt|êt|ibou|ide|iérarch|ipp|iss|it|o(?:bby|cher|ck|ld|ll|mard|ngr|nt|quet|rde|rs|t-?dog|tt|u(?:e|l|ss|x|bl|pp)|ve)|u(?:bl|ch|er|it$|iti|ll|rl|tt|lott|e$)|lm)')
NOEL = re.compile(r'^(?:' + HASP + r'|onz|oui$|ouist|uhlan|ululer|un$|une$|y[aeiouéè]|w|huit)', re.I)
VOW = re.compile(r'^[aeiouyhàâéèêëîïôùûœæ]', re.I)
INF = re.compile(r'(?:er|ir|re|oir)$')
PEOPLE = r'(?:espagnol|français|anglais|allemand|italien|letton|portugais|russe|mexicain|américain|européen|polonais|catalan|basque|andalou|argentin|colombien)(?:ne|e)?s?'

BAD = re.compile(NB + r"(?:"
    # ligatūra œ, tradicionālā ortogrāfija kā data/fr (connaître, août, événement)
    r"[Cc]oeurs?|[Ss]oeurs?|[Oo]eufs?|[Oo]eil|[Oo]euvres?|[Vv]oeux?|[Nn]oeuds?|[Bb]oeufs?|[Mm]oeurs|[Mm]anoeuvres?|[Cc]hoeurs?"
    r"|[Mm]aitres?|(?:re)?connaitre|[Pp]araitre|[Dd]isparaitre|[Aa]pparaitre|[Nn]aitre|[Aa]out|[Cc]out(?:er|e|ent|s|eux)?|[Gg]out(?:er|s)?|[Dd]iner|[Bb]ruler|[Bb]oites?|[Éé]vènements?|[Pp]lait|[Cc]haines?|[Cc]a(?= (?:va|ne|n'|me|te|se|y|fait|dépend|marche|suffit|sert|coûte))"
    r"|-t'(?:il|elle|on)|a t-il|a t'il|[Vv]a t-il|[Yy] a t-il|[Pp]arceque|[Qq]uelques? choses|[Mm]algré que|[Pp]allier (?:à|au)|[Vv]oire même|[Cc]omme même|[Aa]u jour d'aujourd'hui|[Dd]avantage que|[Pp]lus (?:bon|bonne|bons|bien)(?= |$|[.,])(?! marché)|[Pp]lus meilleur\w*|[Pp]lus pire"
    # être passé composé
    r"|(?:[Jj]'ai|[Tt]u as|[Ii]l a|[Ee]lle a|[Oo]n a|[Nn]ous avons|[Vv]ous avez|[Ii]ls ont|[Ee]lles ont|a|ont|avait|avaient) (?:pas |déjà |jamais |encore )?(?:allée?s?|venue?s?|arrivée?s?|partie?s?|revenue?s?|devenue?s?|restée?s?|née?s?|décédée?s?|tombée?s?)"
    r"|(?:m'|t'|s'|me |te |se )(?:ai|as|a|avons|avez|ont) (?:levé|couché|lavé|habillé|réveillé|assis|marié|trompé|perdu|souvenu|promené|inscrit)e?s?"
    # si + conditionnel
    r"|(?:[Ss]i (?:je|tu|on|l'on|nous|vous|elles?)|[Ss]i j'|[Ss]'ils?|[Ss]i [A-Z][a-zé]+) ?(?:n'|ne |me |te |l'|le |la |les |y |en )?(?:aur|ser|fer|ir|pourr|devr|voudr|viendr|saur|verr|prendr|achèter|gagner|trouver)(?:ais|ait|ions|iez|aient)"
    # subjonctif
    r"|(?:[Bb]ien que|[Qq]uoique|[Pp]our que|[Aa]fin que|[Aa]vant que|[Àà] moins que|[Jj]usqu'à ce que|[Pp]ourvu que|[Ss]ans que|[Ii]l faut que|[Vv]eux que|[Vv]eut que|[Vv]oudrais que|[Aa]imerais que|[Cc]ontent que|[Cc]ontente que|[Pp]eur que|[Ii]l est important que|[Ii]l est possible que|(?:bien|pour|afin|avant|faut|veux|veut) qu') ?(?:j'|je |tu |il |elle |on |nous |vous |ils |elles |ce |ça )(?:ne |n'|me |te |se |le |la |les |y |en |s')?(?:est|es|suis|sont|ai|as|a|ont|peut|peux|peuvent|fait|fais|font|vient|viens|viennes?t|va|vas|vont|sait|sais|savent|dois|doit|prend|prends|pars|part|dit|dis|finit|sort|sors|comprend|comprends)"
    r"|(?:[Qq]uand|[Dd]ès que|[Ll]orsque|[Aa]ussitôt que) (?:je |tu |il |elle |on |nous |vous |ils |elles |j')(?:sois|soit|soient|aies?|ait|aient|viennes?|viennent|fasses?|fassent|puisses?|puissent|ailles?|aillent|saches?|finisses?|finissent)"
    r"|[Ee]sp[èe]re que (?:tu |il |elle |vous |ils |elles |nous )(?:sois|soit|soyez|soient|aies|ait|ayez|viennes?|viennent|fasses?|puisses?|ailles?)"
    # noliegums bez ne
    r"|(?:[Cc]'est|[Jj]'ai|[Jj]e sais|[Ii]l y a|(?<!n')[Yy] a|[Jj]e veux|[Jj]e peux|[Jj]e suis|[Ii]l est|[Ee]lle est|[Tt]u as|[Tt]u es|[Tt]'as|[Tt]'es|[Çç]a va|[Jj]e crois|[Jj]'aime) (?:pas|jamais|rien|plus(?= de))"
    # hispānismi rekcijā
    r"|(?:[Pp]ens\w*) en(?= (?:toi|moi|lui|elle|vous|nous|ma|mon|mes|ses|sa|son|une?|les?|la))|[Rr]êv(?:e|es|er|é|ais|ait|ons|ez|ent) avec|[Dd]épend(?:s|re|ent|ait)? (?:à|au|aux) |[Jj]ou(?:e|es|er|ons|ez|ent|é|ait|ais) (?:à la guitare|au piano|au violon|de la guitarre|du foot\w*|du tennis)"
    r"|[Mm]e (?:lave|brosse|coupe|sèche|peigne) (?:mes|ma|mon)|[Tt]e (?:laves?|brosses?) (?:tes|ta|ton)|[Ss]e (?:lave|brosse) (?:ses|sa|son)"
    r"|(?:[Ll]es gens) (?:est|a|dit|pense|veut|parle|va|fait)|[Qq]uelqu'un de (?:les|mes)"
    r"|[ÀàÀ] (?:Espagne|France|Italie|Allemagne|Lettonie|Angleterre|Argentine|Colombie|Andalousie|Catalogne|Mexique|Portugal|Pérou|Chili|États-Unis)|[Ee]n (?:Mexique|Portugal|Pérou|Chili|Canada|Madrid|Paris|Barcelone|Séville|Valence|Londres|Rome|Riga|Berlin|Tolède)"
    # LV „sarunā”, termini
    r"|[Dd]ans (?:la|une) conversation|[Ee]n conversation|[Dd]ans les conversations"
    r"|(?<!complément )(?<!d')[Oo]bjet (?:direct|indirect)|[Aa]ccent (?:aigu|graphique)|[Aa]ccent orthographique|[Vv]erbe réflexif|[Pp]ronom réflexif|[Ss]ubjonctive"
    # lielie/mazie burti
    r"|(?:(?:[Pp]arl\w+|[Ee]n|[Aa]ppren\w*|[Ll]angue|[Ll]'|[Dd]') ?(?:l')?(?:Espagnol|Français|Anglais|Allemand|Italien|Letton|Russe|Portugais))(?= [a-z]|[.,;:]|$)(?! (?:qui|est arriv|m'a))"
    r"|(?<=[a-zàâéèêîôûç,] )(?:Lundi|Mardi|Mercredi|Jeudi|Vendredi|Samedi|Dimanche|Janvier|Février|Avril|Juin|Juillet|Août|Septembre|Octobre|Novembre|Décembre)"
    r")" + NE)
PEOPLE_LOW = re.compile(NB + r"(?:(?:[Uu]n|[Uu]ne|[Ll]es|[Dd]es|[Dd]eux|[Aa]ux|[Cc]et|[Cc]ette|[Cc]es|[Bb]eaucoup d') ?)(" + PEOPLE + r")(?= (?:est|sont|a|ont|m'|qui|et|de|vit|vivent|habite\w*|parle\w*)" + NE + r"|[.,;:!?]|$)")
VOUS = re.compile(r'(?:^|[.;:!?—] )(?:(?:Ne |N\'|ne |n\')(?:confondez|utilisez|dites|oubliez|écrivez|mettez|traduisez|employez)|Utilisez|Employez|Dites|Écrivez|Retenez|Notez|Rappelez-vous|Souvenez-vous|Faites attention|Pensez à|Choisissez|Vérifiez|Regardez bien)' + NE)
TERM = re.compile(r'prépos|pronom|articl|mot|lettre|form|conjonc|termin|désin|partic|syllab|son|voyelle|consonne|groupe|suffixe|préfixe|verb|particip|infinitif|adverbe|adjectif|possessif|\+|[\-–—/]\s*$', re.I)
BARE = re.compile(r"(?<!['\w])(a|y|en|de|que|si|se|me|te|la|le|les|un|tu|es|son|sale|entre|sur|ni|les|par)(?=[.,;)]| ?:)")


def strip_es(t):
    """izņem spāņu citātus ¿…? ¡…! (pieturzīmes tur ir bez atstarpes) un pulksteņa laikus"""
    t = re.sub(r'[¿¡][^?!]*[?!]+', ' ', t)
    return re.sub(r'\d:\d', ' ', t)


def check(t, pure, S, SP, ES, es_src='', allowed_bare=()):
    o = []
    tq = re.sub(r'«[^»]*»|\([^)]*\)', ' ', t)
    toks = re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*", tq)
    if pure:
        sw = [w for w in toks if w[:1].islower() and (w in ES_ONLY or not SP(w)) and (ES(w) or w in S)]
        sw = [w for w in sw if w not in ('mis', 'sobre')]  # a mis, être sobre — pareizi franču vārdi
        if sw: o.append(f'spāņu (ne franču) vārds franču tekstā {sw}: {t[:80]}')
    for m in BAD.finditer(t): o.append(f'nevēlami vārdi/forma „{m.group()}”: …{t[max(0, m.start() - 25):m.end() + 25]}…')
    for m in PEOPLE_LOW.finditer(t):
        if pure or not re.search(r'(?:mot|verbe|nom|article|pronom)s?\s*$', t[:m.start()]): o.append(f'tautība kā cilvēks — lielais burts (un Espagnol, les Français): „{m.group()}”')
    # pieturzīmes ar atstarpi (kā data/fr): « mot », mot :, mot ?, mot !, mot ;
    u = strip_es(t)
    if '\u00a0' in t or '\u202f' in t: o.append('nedalāmā atstarpe (jābūt parastai, kā data/fr)')
    if pure and (m := re.search(r'[^\s?!.…»][?!;:]', u)): o.append(f'trūkst atstarpes pirms „? ! ; :”: „{u[max(0, m.start() - 12):m.end()]}”')
    if not pure and (m := re.search(r'[^\s?!.…»][;:](?!\S)', u)): o.append(f'trūkst atstarpes pirms „; :”: „{u[max(0, m.start() - 12):m.end()]}”')
    if re.search(r'«\S|\S»', t): o.append(f'« mot » — vajag atstarpes pēdiņu iekšpusē: {t[:70]}')
    if re.search(r' [.,)]|\( ', t.replace(' …', '')): o.append(f'lieka atstarpe pirms „. , )”: {t[:80]}')
    if re.search(r"[^\W\d_]' [^\W\d_]", t): o.append(f'atstarpe aiz apostrofa: {t[:70]}')
    if '“' in re.sub(r'«[^»]*»', '', t): o.append(f'“…” ārpus « … »: {t[:70]}')
    if pure and re.search(r"(?:^|[.!?] )(?:A(?= [a-zéA-Z])|Ca |Etre |Etes|Etait|Ecout|Ecri|Etat|Etein|Etudi|Elève|Ecole|Evit|Eté)", t): o.append(f'lielais burts ar akcentu (À, Ça, Être, Écoute, État): {t[:60]}')
    # elīzija
    fr = lambda w: w.lower() not in S and not (ES(w) and not SP(w)) and SP(w)
    for m in re.finditer(NB + r"(je|me|te|se|le|la|de|ne|que|jusque|lorsque|puisque|quoique|ce(?= (?:est|était|étaient)))(?: )([^\W\d_]+(?:'[^\W\d_]+)?)", tq, re.I):
        a, w = m.group(1).lower(), m.group(2); lw = w.lower()
        if m.group(1) != a and not pure or not VOW.match(w) or NOEL.match(w) or len(lw) < 2 and lw not in ('à', 'a', 'y'): continue
        if not pure and (not fr(w) or ES(w) or a in S and ES(w)) or pure and not (SP(w) or w[:1].isupper()): continue
        if tq[:m.start()].endswith('-') or re.search(r'-' + a + r'$', tq[:m.end(1)].lower()): continue  # dis-le à Ana, prends-le avec toi
        if w[:1].isupper() and not pure: continue
        if not pure and TERM.search(tq[max(0, m.start() - 14):m.start()]): continue  # le pronom se est …, la préposition de exprime …
        o.append(f'trūkst elīzijas „{m.group()}” (l\', d\', qu\', j\', n\', s\', m\', t\', c\')')
    for m in re.finditer(NB + r"([Ss]i ils?)" + NE, tq): o.append(f'„{m.group()}” → s\'il / s\'ils')
    for m in re.finditer(NB + r"([ldjmtsnLDJ]|qu|Qu)'([^\W\d_]+)", t):
        w = m.group(2)
        if not (VOW.match(w) or w.lower() == 'on') or re.match(r'^(?:' + HASP + r'|onz|oui$)', w, re.I) and fr(w): o.append(f'elīzija pirms h aspiré / līdzskaņa „{m.group()}” (le haricot, la honte, le héros)')
    # saplūšana de + le(s), à + le(s)
    for m in re.finditer(NB + r"(de|à) (les?) ([^\W\d_]+)", tq, re.I):
        w = m.group(3)
        if not INF.search(w) and SP(w) and w.lower() not in ('lui', 'leur', 'faire', 'y', 'en') and not w[:1].isupper() and (pure or fr(w)): o.append(f'trūkst saplūšanas (du, des, au, aux) „{m.group()}”')
    # voy a comer → je vais manger; veo a Juan → je vois Juan
    for m in re.finditer(NB + r"(?:vais|vas|va|allons|allez|vont) à ([^\W\d_]+(?:er|ir|re|oir))" + NE, t):
        if m.group(1).islower() and m.group(1) not in ('terre', 'cidre'): o.append(f'ir a + infinitivo → aller + infinitif bez à: „{m.group()}”')
    if pure and (m := re.search(NB + r"(?:vois|voit|voyons|connais|connaît|cherche|cherches|attends|attend|aide|aides|visite|appelle|appelles|invite|invites|aime|aimes|salue|rencontré|vu|aidé|invité|attendu) à (?:[A-ZÉ][^\W\d_]+|ma|mon|mes|ta|ton|tes|sa|son|ses|la|l'|un|une)(?= |[.,!?]|$)(?! [^\W\d_]+er" + NE + ")", t)) and re.search(NB + r'a ', es_src):
        o.append(f'spāņu „a” pirms personas franciski nav (je vois Juan): „{m.group()}”')
    if not pure:
        if m := VOUS.search(strip_es(t)): o.append(f'uzruna „tu” (Retiens, Utilise, Dis, Ne confonds pas, Ne dis pas): „{m.group()}”')
        for m in BARE.finditer(t):
            pre = t[max(0, m.start() - 45):m.start()]
            if re.search(r'[«\-]\s?$', pre) or TERM.search(pre) or m.group(1) not in S: continue
            p0 = re.findall(W1, pre)[-1:]
            if any(re.search(NB + re.escape(f'{x} {m.group(1)}') + NE, e) for x in p0 for e in allowed_bare): continue
            o.append(f'kails spāņu „{m.group(1)}” lasās kā franču vārds — ar terminu („la préposition a”, „le pronom se”): …{t[max(0, m.start() - 25):m.end() + 5]}…')
        for m in re.finditer(NB + r"(?:construction|expression|verbe|mot|préposition|conjonction|pronom|nom|adjectif|forme|article|adverbe) ([A-ZÁÉÍÓÚÑ][a-záéíóúñü]*)(?= )", t):
            if m.group(1).lower() in S: o.append(f'spāņu vārds aiz termina ar lielo burtu „{m.group()}” (mazais)')
    return o


def _noise():
    import glob, json, os, sys, collections
    R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '../../../../..'))
    sys.path.insert(0, os.path.join(R, '../..')); import check_cards_lang as C
    SP = C.Spell(C.LANG['fr']['hun']); SP.elis = C.FR_ELIS; ES = lambda w: False
    n = 0; cnt = collections.Counter(); ex = collections.defaultdict(list)
    for f in sorted(glob.glob(ROOT + '/data/fr/*.js')):
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'"lv": ("(?:[^"\\]|\\.)*")', t):
            s = json.loads(m.group(1)).replace('\u00a0', ' ').replace('’', "'")
            if ' • ' in s or len(s) < 12: continue
            n += 1
            for x in check(s, True, set(), SP, ES):
                k = x[:22]; cnt[k] += 1; ex[k].append((x[:150], s[:110]))
    print(n, 'teksti', cnt.most_common())
    for k in ex:
        for x in ex[k][:int(sys.argv[1]) if len(sys.argv) > 1 else 12]: print('  ', *x, sep=' | ')


if __name__ == '__main__':
    _noise()
