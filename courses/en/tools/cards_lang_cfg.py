#!/usr/bin/env python3
"""Pārbauda skaidrojošo kartīšu tulkojumu izejas valodā (cards/<l>/k-NN.json) pret LV oriģinālu (cards/lv/k-NN.json).

Lietošana:
  python3 tools/check_cards_lang.py <l> cards/<l>/k-01.json [...]          — pārbaude (kļūdas + aizdomīgais)
  python3 tools/check_cards_lang.py <l> --sample 10 --seed 1 cards/<l>/k-01.json [...]  — + nejauša izlase (%) ar roku lasīšanai

Pārbauda:
  E (kļūda)  — struktūra/lauki/skaits; spāņu lauki mainīti (id, level, de, es, type, forms, examples[].es,
               comparison[].word, comparison[].example ES daļa); netulkots teksts (= LV, LV burti, LV vārdi);
               explanation[0] prefikss; sectionAccents struktūra; akcents nav savā tekstā kā vesels vārds;
               zilais/zaļais akcents nav spāņu; violetais akcents nav mērķvalodā (Hunspell); zaļais ≠ comparison.word.
  W (aizdomīgi) — Hunspell nepazīst vārdu; spāņu vārds no LV teksta pazudis; garums pret LV (<0,5 vai >2,0);
               atkārtots teksts kartītē; vārds divreiz pēc kārtas; translation nesaskan ar 4. posma glosu
               (lang/<l>/vardi.tsv); piemēram nav zilā/violetā akcenta; LV oriģināls piemin latviešu/vācu/angļu valodu
               (jāpielāgo); mērķvalodas tekstā min latviešu valodu; nepareizas pēdiņas.
  Somu (fi): pareizrakstība ar Voikko (hun='voikko:fi'); W — galotne ar kolu pie spāņu vārda (ser:n), spāņu vārds + postpozīcija
               bez somu ģenitīva (ser jälkeen), prepozīcija + spāņu vārds (ilman se), puhekieli (mä, sä, tää), kalki (tulla olemaan, omata).
  Grieķu (gr, script='grk'): tas pats kā kirilicai, bet ar grieķu burtiem; kirilica, politoniskās zīmes, ς vārda vidū → E;
               W — „?” aiz grieķu vārda (jābūt „;”), σ vārda beigās.
  Kirilicas valodām (ru, uk, bg): E — jaukti kirilicas/latīņu burti vienā vārdā, teksts bez kirilicas (netulkots);
               uk: krievu burti ы э ъ ё; W — latīņu vārds, kas nav spāņu; lielais burts pēc „Главное:”/„Головна думка:”;
               uk: apostrofs ' vai ʼ (jābūt ’).
               pl: kirilica vai čehu/slovāku/franču burti → E; W — pēdiņas “ " ‚ ‘ (jābūt „…” un «…»), lielais burts pēc „Główna myśl:”.
Vajag: pip install --break-system-packages spylls; Hunspell vārdnīcas no
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/en/en_GB.{dic,aff} → $HUNSPELL_CACHE/en/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/de/de_DE_frami.{dic,aff} → $HUNSPELL_CACHE/de/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/ru_RU/ru_RU.{dic,aff} → $HUNSPELL_CACHE/ru/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/uk_UA/uk_UA.{dic,aff} → $HUNSPELL_CACHE/uk/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/pl_PL/pl_PL.{dic,aff} → $HUNSPELL_CACHE/pl/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/cs_CZ/cs_CZ.{dic,aff} → $HUNSPELL_CACHE/cs/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/sk_SK/sk_SK.{dic,aff} → $HUNSPELL_CACHE/sk/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/hr_HR/hr_HR.{dic,aff} → $HUNSPELL_CACHE/hr/
  https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.{dic,aff} → $ES_HUNSPELL (bez paplašinājuma)
  lb: https://raw.githubusercontent.com/wooorm/dictionaries/main/dictionaries/lb/index.{dic,aff} → $HUNSPELL_CACHE/lb/lb_LU.{dic,aff}
Ja Hunspell nav pieejams, pārējās pārbaudes notiek (Hunspell izlaista; ar zilo/violeto pārbaudi daļēji).
"""
import csv, json, os, random, re, sys
sys.path.append("/usr/lib/python3/dist-packages")  # libvoikko
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # courses/es
CACHE = os.environ.get('HUNSPELL_CACHE', '/home/claude/cache')  # <CACHE>/<l>/<xx_YY>.{dic,aff}
ES_HUN = os.environ.get('ES_HUNSPELL', '/home/claude/es/cache/es_ES')

# Mērķvalodu iestatījumi. hun — Hunspell ceļš bez paplašinājuma (LibreOffice/dictionaries);
# main — explanation[0] prefikss; quotes — atļautās pēdiņas; letters — mērķvalodā atļautie LV/DE burti;
# lvname — vārdi, kas nozīmē „latviešu” (mērķvalodas tekstā tiem parasti nav jābūt);
# strip — palīgvārdi glosas salīdzinājumam; badquotes — pēdiņas, kas mērķvalodā nav pareizas (W);
# script='cyr' — kirilicas valoda: latīņu vārdi drīkst būt tikai spāņu (W), jaukti burti vienā vārdā (E).
# main_lower — pēc prefiksa „…:” mazais burts (W, ja lielais); foreign — citas valodas burti (uk: krievu ы э ъ ё → E);
# apos — vienīgais pareizais apostrofs kirilicas vārda iekšā (uk ’ U+2019; ' un ʼ → W).
# badwords — regex vārdiem, kas nav mērķvalodas normā (hr: srbizmi hiljada, šta, da li, treba da …) → W.
# script='lat' — latīņu rakstības valoda: kirilicas burti tekstā → E; foreign arī latīņu burtiem (pl: čehu/slovāku/franču → E).
LANG = {
    'es': dict(hun=CACHE + '/es/es_ES', main='Idea principal:', quotes='«»“”', letters='', lvname=r'\b[Ll]et[óo]n|[Ll]etonia', strip=r'(?!)', badquotes='„"‘‚', main_lower=True, script='lat', foreign='ěřůąęłśźżńćčšžàèùâêîûçœãõ'),
    'en': dict(hun=CACHE + '/en/en_GB', main='Main idea:', quotes='“”‘’', letters='',
               lvname=r'\bLatvian\b'),
    'de': dict(hun=CACHE + '/de/de_DE_frami', main='Hauptgedanke:', quotes='„“‚‘', letters='äöüßÄÖÜ',
               lvname=r'\b(?:[Ll]ettisch|Lettland)', strip=r'(der|die|das|ein|eine|sich)'),
    'ru': dict(hun=CACHE + '/ru/ru_RU', main='Главное:', quotes='«»„“', letters='',
               lvname=r'[Лл]атыш|[Лл]атви', strip=r'(?!)', badquotes='”"‘’‚', script='cyr', main_lower=True),
    'uk': dict(hun=CACHE + '/uk/uk_UA', main='Головна думка:', quotes='«»„“', letters='',
               lvname=r'[Лл]атис|[Лл]атві', strip=r'(?!)', badquotes='”"‘‚', script='cyr', main_lower=True,
               foreign='ыэъёЫЭЪЁ', apos='’'),
    'pl': dict(hun=CACHE + '/pl/pl_PL', main='Główna myśl:', quotes='„”«»', letters='ąćęłńóśźżĄĆĘŁŃÓŚŹŻ',
               lvname=r'[Łł]otewsk|[Łł]otw', strip=r'(?!)', badquotes='“"‚‘', main_lower=True, script='lat',
               foreign='ěřůťďňľĺŕôàèùâêîûçœĚŘŮŤĎŇĽĹŔÔ'),
    'cs': dict(hun=CACHE + '/cs/cs_CZ', main='Hlavní myšlenka:', quotes='„“‚‘', letters='čšžČŠŽ',
               lvname=r'[Ll]otyš', strip=r'(?!)', badquotes='”"«»', main_lower=True, script='lat',
               foreign='ąęłśźżńćľĺŕôäàèùâêîûçœĄĘŁŚŹŻŃĆĽĹŔÔÄ'),
    'sk': dict(hun=CACHE + '/sk/sk_SK', main='Hlavná myšlienka:', quotes='„“‚‘', letters='čšžäČŠŽÄ',
               lvname=r'[Ll]otyš', strip=r'(?!)', badquotes='”"«»', main_lower=True, script='lat',
               foreign='ěřůąęłśźżńćàèùâêîûçœĚŘŮĄĘŁŚŹŻŃĆ'),
    'hr': dict(hun=CACHE + '/hr/hr_HR', main='Glavna ideja:', quotes='„”‚’', letters='čšžČŠŽ',
               lvname=r'[Ll]atvij|[Ll]etons', strip=r'(?!)', badquotes='“"«»‘', main_lower=True, script='lat',
               foreign='ěřůäôľĺŕťďňąęłśźżńàèùâêîûçœĚŘŮÄÔĽĹŔŤĎŇĄĘŁŚŹŻŃ',
               badwords=r'(?<![^\W\d_])(?:[Hh]iljad\w*|[Šš]ta|[Pp]orodic\w*|[Ss]edmic\w*|[Dd]a li|[Tt]reba da|[Mm]oraš da|[Mm]oram da|[Mm]ožeš da|[Mm]ogu da)(?![^\W\d_])'),
    # sr: latīņu raksts, ekavica (kā data/sr un 4. posms lang/sr). sr-Latn Hunspell pieņem arī ijekavicu un horvātu vārdus →
    # badwords (kroātismi, ijekavica, „pisat ću”) + ijek=True (vārds ar ije/je, kura ekavisks variants arī ir vārds → W).
    'sr': dict(hun=CACHE + '/sr/sr-Latn', main='Glavna ideja:', quotes='„”‚’', letters='čšžČŠŽ',
               lvname=r'[Ll]etonsk|[Ll]atvij', strip=r'(?!)', badquotes='“"«»‘', main_lower=True, script='lat',
               foreign='ěřůäôľĺŕťďňąęłśźżńàèùâêîûçœĚŘŮÄÔĽĹŔŤĎŇĄĘŁŚŹŻŃ', ijek=True,
               badwords=r'(?<![^\W\d_])(?:[Tt]ko|[Nn]etko|[Nn]itko|[Ii]tko|[Ss]vatko|[Kk]ruh\w*|[Vv]lak(?:a|u|om|ovi|ove|ova)?'
                        r'|[Tt]isuć\w*|[Tt]očn\w*|[Tt]očk\w*|[Uu]opće|[Kk]av(?:a|u|e|om)|[Pp]ovijest\w*|[Zz]nanost\w*|[Kk]emij\w*'
                        r'|[Ee]urop\w*|[Oo]bitelj\w*|[Tt]jed\w*|[Uu]vjet\w*|[Ll]iječni\w*|[Ll]jekarn\w*|[Kk]azališt\w*|[Oo]pćin\w*'
                        r'|[Nn]avečer|[Kk]rumpir\w*|[Rr]ajčic\w*|[Šš]panjolsk\w*|[Gg]lazb\w*|[Ss]retan|[Ss]retn\w*|[Jj]uh[aeiu]'
                        r'|[Žž]lic\w*|[Nn]ogomet\w*|[Ss]veučiliš\w*|[Rr]ačunal\w*|[Zz]rakoplov\w*|[Tt]vrtk\w*|[Pp]oduzeć\w*'
                        r'|[Tt]ijekom|u tijeku|[Tt]akođer|[Dd]ojam|[Dd]ojm\w*|[Pp]ogrešk\w*|[Ss]udjelov\w*|[Gg]lede|[Nn]azoč\w*'
                        r'|[Uu]porab\w*|[Vv]jerojatn\w*|[Tt]rebam|[Tt]rebaš|[Tt]rebamo|[Tt]rebate|[Ii]spričav\w*|[Oo]dgojitelj\w*'
                        r'|[Ss]iječ\w*|[Vv]eljač\w*|[Oo]žuj\w*|[Tt]ravanj|[Tt]ravnj(?:a|u|em)|[Ss]vib\w*|[Ll]ipanj|[Ll]ipnj\w*|[Ss]rpanj|[Ss]rpnj\w*'
                        r'|[Rr]ujan|[Rr]ujn\w*|[Pp]rosin\w*|[Oo]rganizira\w*|[Dd]efinira\w*'
                        r'|\w+t (?:ću|ćeš|će|ćemo|ćete)|\w+ti (?:ću|ćeš|ćemo|ćete)'
                        r'|[Rr]iječ\w*|[Pp]rijedlog\w*|[Zz]amjenic\w*|[Pp]ridjev\w*|[Vv]rijem\w*|[Mm]jest\w*|[Uu]vijek|[Pp]rije|[Pp]oslije'
                        r'|[Gg]dje|[Oo]vdje|[Oo]ndje|[Nn]igdje|[Ss]vugdje|[Dd]ijete|[Dd]jec\w*|[Ll]ijep\w*|[Vv]idje\w*|[Hh]tje\w*'
                        r'|[Mm]lijek\w*|[Bb]ijel\w*|[Rr]ijek\w*|[Cc]ijen\w*|[Ss]vijet\w*|[Vv]jer\w*|[Mm]jesec\w*|[Mm]jer\w*|[Pp]rimjer\w*'
                        r'|[Pp]romjen\w*|[Zz]amjen\w*|[Rr]azumje\w*|[Žž]elje(?:ti|la|lo|li)|[Dd]jevoj\w*|[Dd]jel\w*|[Ss]jeti\w*|[Cc]vijet\w*)(?![^\W\d_])'),
    # bs: latīņu raksts, ijekavica, bosniešu leksika (kā data/bs un 4. posms lang/bs). Hunspell bs_BA + hr_HR (bs_BA mazs).
    # badwords — kroātismi (tko, kruh, vlak, tisuća, tjedan, obitelj, povijest …), ekavica/srbismi (reč, predlog, lep, videti …),
    # serbu futūrs (pisaćemo), „pisati ću”.
    'bs': dict(hun=CACHE + '/bs/bs_BA|' + CACHE + '/hr/hr_HR', main='Glavna ideja:', quotes='„“‚‘', letters='čšžČŠŽ',
               lvname=r'[Ll]atvijsk|[Ll]etonsk|[Ll]atvij', strip=r'(?!)', badquotes='”"«»’', main_lower=True, script='lat',
               foreign='ěřůäôľĺŕťďňąęłśźżńàèùâêîûçœĚŘŮÄÔĽĹŔŤĎŇĄĘŁŚŹŻŃ',
               badwords=r'(?<![^\W\d_])(?:[Tt]ko|[Nn]etko|[Nn]itko|[Ii]tko|[Ss]vatko|[Kk]ruh\w*|[Vv]lak(?:a|u|om|ovi|ove|ova)?'
                        r'|[Tt]isuć\w*|[Tt]očn\w*|[Tt]očk(?!ov)\w*|[Kk]av(?:a|u|e|om)|[Pp]ovijest\w*|[Zz]nanost\w*|[Kk]emij\w*'
                        r'|[Ee]urop\w*|[Oo]bitelj\w*|[Tt]jed(?:an|na|nu|nom|ni|ne|nima)|[Uu]vjet\w*|[Ll]iječni\w*|[Kk]azališt\w*'
                        r'|[Nn]ogomet\w*|[Ss]veučiliš\w*|[Rr]ačunal\w*|[Zz]rakoplov\w*|[Tt]vrtk\w*|[Pp]oduzeć\w*|[Šš]panjolsk\w*|[Gg]lazb\w*'
                        r'|[Jj]uh[aeiu]|[Žž]lic\w*|[Tt]ijekom|u tijeku|[Gg]lede|[Nn]azoč\w*|[Uu]porab\w*|[Vv]jerojatn\w*|[Pp]ogrešk\w*'
                        r'|[Ss]udjelov\w*|[Dd]ojam|[Dd]ojm\w*|[Oo]bvez\w*|[Ii]zravn\w*|[Nn]eizravn\w*|[Ss]prež\w*|[Ss]prezanj\w*'
                        r'|[Ss]iječ\w*|[Vv]eljač\w*|[Oo]žuj\w*|[Tt]ravanj|[Tt]ravnj(?:a|u|em)|[Ss]vib\w*|[Ll]ipanj|[Ll]ipnj\w*|[Ss]rpanj|[Ss]rpnj\w*'
                        r'|[Rr]ujan|[Rr]ujn\w*|[Pp]rosin\w*|[Ss]rećan\w*|[Ss]rećn\w*|[Hh]leb\w*|[Ll]ekar\w*|[Nn]edelj\w*'
                        r'|[Rr]eč|[Rr]eči|[Rr]ečju|[Rr]ečima|[Pp]redlog\w*|[Zz]amenic\w*|[Pp]ridev\w*|[Vv]reme|[Mm]est[aoue]'
                        r'|[Uu]vek|[Pp]re|[Pp]osle|[Gg]de|[Oo]vde|[Oo]nde|[Nn]igde|[Dd]ete|[Dd]ec[aeiu]|[Ll]ep(?:a|o|i|e|u|ih|im|og|om)?'
                        r'|[Vv]ide(?:ti|o|la|lo|li)|[Hh]te(?:ti|o|la|lo|li)|[Mm]lek\w*|[Pp]rimer\w*|[Pp]romen\w*|[Zz]amen\w*|[Mm]esec\w*'
                        r'|[Dd]evojk\w*|[Rr]azume(?:ti|o|la|li)|[Žž]ele(?:ti|o|la|li)|[Ss]eti(?:ti|o|la|li) se|[Pp]eva(?:ti|o|la|li)'
                        r'|(?![Nn]e(?:ćeš|ćemo|ćete)(?!\w))\w+(?:aćeš|aćemo|aćete|ićeš|ićemo|ićete|ećeš|ećemo|ećete)|\w+ti (?:ću|ćeš|ćemo|ćete))(?![^\W\d_])'),
    # bg: kirilica (kā data/bg un 4. posms lang/bg), „Накратко:”, pēdiņas „…“ (iekšējās «…»). foreign — krievu/ukraiņu/serbu/maķedoniešu burti.
    # badwords — rusismi (когда, сейчас, только, очень, который, также, всегда, является, была …) un „не ще” (jābūt „няма да”).
    'bg': dict(hun=CACHE + '/bg/bg_BG', main='Накратко:', quotes='„“«»', letters='',
               lvname=r'(?<![^\W\d_])(?:[Лл]атвий|[Лл]атвия|[Лл]атиш)', strip=r'(?!)', badquotes='”"‘’‚', script='cyr', main_lower=True,
               foreign='ыэёіїєґђјљњћџѓќѕЫЭЁІЇЄҐЂЈЉЊЋЏЃЌЅ',
               badwords=r'(?<![^\W\d_])(?:[Кк]огда|[Сс]ейчас|[Тт]олько|[Оо]чень|[Хх]орошо|[Ее]сли|[Кк]отор\w*|[Тт]акже|[Вв]сегда'
                        r'|[Яя]вля\w*|[Бб]ыл\w*|[Бб]ыть|[Сс]егодня|[Зз]автра|[Мм]ожно|[Нн]ельзя|[Сс]лишком'
                        r'|[Нн]е ще|[Тт]ут же|[Пп]очему|[Пп]отому|[Чч]тобы|[Чч]то|[Гг]де|[Кк]уда|[Мм]ежду прочим)(?![^\W\d_])'),
    # sl: slovēņu (kā data/sl un 4. posms lang/sl): „Glavna misel:”, pēdiņas »…« (iekšējās „…“), č š ž; ć đ → E.
    # sl_SI Hunspell lielāko daļu kroātismu/srbismu nepazīst (W); badwords — tie, ko pieņem vai kas ir citā nozīmē (kad, sada, nego, glavna ideja …).
    'sl': dict(hun=CACHE + '/sl/sl_SI', main='Glavna misel:', quotes='»«„“', letters='čšžČŠŽ',
               lvname=r'[Ll]atvijsk|[Ll]atvij|[Ll]etonsk|[Ll]atvijšč', strip=r'(?!)', badquotes='”"‘’‚', main_lower=True, script='lat',
               foreign='ćđěřůäôľĺŕťďňąęłśźżńàèùâêîûçœĆĐĚŘŮÄÔĽĹŔŤĎŇĄĘŁŚŹŻŃ',
               badwords=r'(?<![^\W\d_])(?:[Kk]ad|[Ss]ada|[Nn]ego|[Gg]lavna ideja|[Mm]olim|[Dd]a li|[Šš]panjol\w*'
                        r'|[Rr]iječ\w*|[Zz]nači|[Šš]to|[Šš]ta|[Jj]er|[Tt]akođer|[Uu]vijek|[Gg]dje|[Ss]a|[Tt]ko|[Zz]amjenic\w*|[Pp]rijedlog\w*'
                        r'|[Ii]menic\w*|[Pp]ridjev\w*|[Rr]ečenic\w*|[Vv]eoma|[Pp]uno|[Zz]bog|[Kk]roz|[Ii]li|[Vv]eć|[Bb]aš|[Kk]ao|[Ss]ve|[Ss]vi'
                        r'|[Nn]ešto|[Nn]išta|[Nn]aglasak\w*|[Aa]kcenat\w*|[Hh]iljad\w*|[Ss]edmic\w*|[Pp]orodic\w*|[Tt]ačn\w*)(?![^\W\d_])'),
    # mk: maķedoniešu (kā data/mk un 4. posms lang/mk): kirilica, „Главна идеја:”, „Форми:”, pēdiņas „…“ (iekšējās «…»), ѓ ќ ѕ љ њ џ ј ѐ ѝ.
    # foreign — bulgāru ъ щ ю я й ь, krievu ы э ё, ukraiņu і ї є ґ, serbu ђ ћ → E; badwords — bulgārismi/serbismi, ko mk Hunspell pieņem vai kas nav MK norma.
    'mk': dict(hun=CACHE + '/mk/mk_MK', main='Главна идеја:', quotes='„“«»', letters='',
               lvname=r'(?<![^\W\d_])(?:[Лл]атвиј|[Лл]атвиск|[Лл]атиш)', strip=r'(?!)', badquotes='”"‘’‚', script='cyr', main_lower=True,
               foreign='ъщюяйьыэёіїєґђћЪЩЮЯЙЬЫЭЁІЇЄҐЂЋ',
               badwords=r'(?<![^\W\d_])(?:[Кк]е|[Мм]ного|[Тт]огава|[Кк]огато|[Чч]е|[Кк]оито|[Оо]знача\w*|[Ии]зполз\w*|[Вв]инаги|[Сс]лед'
                        r'|[Пп]реди|[Мм]ежду|[Вв]место|[Дд]окато|[Дд]ума|[Дд]умата|[Дд]уми|[Дд]умите|[Оо]тговор\w*|[Ии]зречени\w*|[Пп]рилагателн\w*'
                        r'|[Нн]аречи\w*|[Мм]естоимени\w*|[Уу]дарени\w*|[Нн]акратко|[Шш]та|[Кк]оји|[Дд]а ли|[Вв]еома|[Нн]е ќе|[Сс]пряг\w*|[Вв]о разговор(?:от)?|[Вв]ајка\w*|[Кк]онопец\w*|[Рр]уб|[Рр]убот|[Кк]укач\w*|[Оо]пцува\w*|[Ии]спружа|[Уу]спомен\w*|[Бб]љутав\w*|[Дд]ухом)(?![^\W\d_])'),
    # gr: grieķu raksts, monotoniskā ortogrāfija (Νέα Ελληνικά, Τριανταφυλλίδη), „Βασική ιδέα:” (kā visas 802 data/gr kartītes),
    # pēdiņas «…» (iekšējās “…”), jautājuma zīme „;”. Hunspell el_GR (LibreOffice, ISO-8859-7 → UTF-8: /home/claude/cache/el/el).
    # badwords — katharevousa/arhaismi un nepareizas futūra/nolieguma konstrukcijas.
    'gr': dict(hun=CACHE + '/el/el', main='Βασική ιδέα:', quotes='«»“”', letters='',
               lvname=r'(?<![^\W\d_])(?:[Λλ]ετον|[Λλ]εττον)', strip=r'(?!)', badquotes='„"‚‘', script='grk', main_lower=True,
               badwords=r'(?<![^\W\d_])(?:[Οο]υχί|[Εε]ιμί|[Εε]στί|[Θθ]α να|[Νν]α θα|[Δδ]εν να|[Μμ]η θα|[Εε]ις|[Ττ]ην αυτήν|[Δδ]ιά|[Ώώ]στε να μη|[Ττ]ω|[Ττ]ίνος|[Ττ]ίνα|[Εε]πί μακρόν|[Εε]πλήγη)(?![^\W\d_])'),
    # fi: somu kirjakieli (Kielitoimiston sanakirja), „Perusajatus:” (kā data/fi 679×), „Muodot:”, pēdiņas ”…” (nozīmēm ’…’).
    # Pareizrakstība — Voikko (hun='voikko:fi'). foreign — igauņu õ un citu valodu burti → E. badwords — puhekieli, kalki,
    # galotne ar kolu pie spāņu vārda („ser:n”, „agua:ta” → „verbin ser”, „sanaa agua”). postpos — spāņu vārds + postpozīcija
    # bez somu ģenitīva pirms tā („ser jälkeen” → „verbin ser jälkeen”), prepos — prepozīcija + spāņu vārds („ilman se” → „ilman pronominia se”).
    'fi': dict(hun='voikko:fi', main='Perusajatus:', quotes='”’', letters='äöåÄÖÅšžŠŽ',
               lvname=r'(?<![^\W\d_])[Ll]atvi', strip=r'(?!)', badquotes='“„«»"‘‚', main_lower=True, script='lat',
               foreign='õøæßčćđěřůąęłśźżńľĺŕťďňàèùâêîûçœÕØÆČĆĐĚŘŮĄĘŁŚŹŻŃĽĹŔŤĎŇ',
               badwords=r'(?<![^\W\d_])(?:[Mm]ä|[Ss]ä|[Mm]un|[Ss]un|[Mm]ulla|[Ss]ulla|[Mm]ulle|[Ss]ulle|[Mm]ulta|[Ss]ulta|[Mm]ua|[Ss]ua'
                        r'|[Tt]ää|[Nn]ää|[Nn]oi|[Nn]iinku|[Kk]ans|[Jj]oo|[Tt]ienat\w*|[Tt]ienaa\w*|[Ll]äppär\w*|[Rr]eput(?:taa|ti|tanut|tamista|in|it|tavat|taminen)\w*|[Ee]duskun\w*|[Kk]ännyk\w*|[Ff]iksu\w*|[Tt]osi (?:hyvä|paljon|kiva)\w*|olkaa hyvä(?=[.?])|[Mm]e \w+(?:aan|ään)|[Tt]ule\w* olemaan|[Oo]ma(?:ta|a|avat|si|ttu)'
                        r'|\w+ toimesta'
                        r'|(?![Nn]o )[^\W\d_]+ (?:ennen kuin|vaan|mutta|jotta|koska)'  # komats pirms palīgteikuma/mutta/vaan (noteikums 38)
                        r'|[A-Za-zÁÉÍÓÚÑáéíóúñü]+:(?:n|a|ä|ta|tä|ssa|ssä|sta|stä|lla|llä|lle|lta|ltä|na|nä|ksi|in|iin|ihin|t|ään|aan))(?![^\W\d_])',
               postpos=r'jälkeen|kanssa|edessä|edellä|takana|sijaan|asemesta|avulla|mukaan|takia|vuoksi|kautta|yhteydessä|lisäksi|perässä|välillä|sisällä|luona|puolesta|tilalla|tilalle',
               prepos=r'ennen|ilman|paitsi|kohti'),
    # tr: turku (Türkiye Türkçesi, TDK Yazım Kılavuzu; kā data/tr un 4. posms lang/tr): „Temel anlam:” (data/tr 82× pret „Kısaca:” 42×),
    # „Biçimler:”, pēdiņas „…” (data/tr 243× pret “…” 161×), iekšējās ‘…’; apostrofs ' tikai īpašvārdiem (İspanya'da, Juan'ın), NEKAD spāņu vārdam.
    # Hunspell tr_TR (LibreOffice) — cirkumfleksu (hâlâ, dâhil, resmî) nepazīst → circ=True (pārbauda bez ^).
    'tr': dict(hun=CACHE + '/tr/tr_TR', main='Temel anlam:', quotes='„”‘’', letters='öÖ', circ=True, agglut=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]eton)', strip=r'(?!)', badquotes='“«»"‚', main_lower=False, script='lat',
               foreign='ãõåøæœàèìòùäëïšžćđčřůęąłńśźżÃÕÅØÆŒÀÈÌÒÙÄËÏŠŽĆĐČŘŮĘĄŁŃŚŹŻ',
               badwords=r"(?<![^\W\d_])(?:[Hh]erşey\w*|[Bb]irşey\w*|[Hh]içbirşey\w*|[Hh]iç bir|[Hh]er hangi|[Bb]ir çok|[Bb]ir kaç|[Yy]anlız|[Yy]alnış\w*"
                        r"|[Hh]erkez|[Mm]alesef|[Yy]ada|[Pp]ekçok|[Bb]irsürü|[Dd]ahil\w*|(?:Türkçe|İspanyolca|İngilizce|Almanca|Letonca|Fransızca|İtalyanca|Latince|Portekizce)'\w+"
                        r"|[Ss]paince|[Ii]spanyolca|[Ii]spanya\w*|[Ii]spanyol\w*|[Kk]onuşmada|[Ss]ohbette)(?![^\W\d_])"),
    # sv: zviedru (rikssvenska; Svenska skrivregler, SAOL/SO; kā data/sv un 4. posms lang/sv): „Grundidé:” (data/sv 433× pret Huvudidé 164×, Grundtanke 121×),
    # „Former:”, pēdiņas ”…” (data/sv 415×), iekšējās ’…’; usted → „ni”; spāņu vārdam zviedru galotni nepievieno („sers”, „ser-et” ✗ → „verbet ser”, „formerna av verbet ser”).
    # Hunspell sv_SE (npm dictionary-sv 4.0.0, LGPL; LibreOffice dictionaries/sv_SE nav). letters åäö — ä/ö ir DE_LETTERS sarakstā (TR bez tā — 557 viltus E).
    'sv': dict(hun=CACHE + '/sv/sv_SE', main='Grundidé:', quotes='”’', letters='åäöÅÄÖ', svsuf=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]ettisk|[Ll]ettland|[Ll]ett(?:er|ern|erna)(?![^\W\d_]))', strip=r'(att|en|ett)',
               badquotes='“„«»"‘‚', main_lower=True, script='lat',
               foreign='æøõãßčćđěřůąęłśźżńľĺŕťďňâêîôûçœëïÆØÕÃČĆĐĚŘŮĄĘŁŚŹŻŃĽĹŔŤĎŇ',
               badwords=r'(?<![^\W\d_])(?:[Mm]ej|[Dd]ej|[Ss]ej|[Nn]åt|[Nn]ån|[Nn]åra|[Ss]ån|[Ss]ånt|[Ss]åna'  # talspråksstavning
                        r'|[Ii]kke|[Ii]kkje|[Jj]eg|[Hh]vad|[Hh]va|[Hh]vordan|[Hh]vorfor|[Hh]vis|[Hh]vem|[Mm]eget|[Nn]ogle|[Nn]ogen|[Oo]g|[Aa]f|[Tt]il|[Kk]un'  # danska/norska
                        r'|[Ii]dag|[Ii]morgon|[Ii]går|[Ii]kväll|[Ii]natt'  # data/sv: i dag, i morgon (71× / 0×)
                        r'|\w+, att(?= )'  # komma före att-sats (Svenska skrivregler: inget komma)
                        r'|(?<=[a-zåäö,;] )(?:Spansk\w*|Svensk\w*|Engelsk\w*|Lettisk\w*|Tysk\w*|Fransk\w*|Spanjor\w*|Måndag\w*|Tisdag\w*|Onsdag\w*|Torsdag\w*|Fredag\w*|Lördag\w*|Söndag\w*'
                        r'|Januari|Februari|April|Maj|Juni|Juli|Augusti|September|Oktober|November|December))(?![^\W\d_])'),
    # da: dāņu rigsdansk (Retskrivningsordbogen, Dansk Sprognævn, Den Danske Ordbog; kā data/da un 4. posms lang/da): „Hovedidé:” (data/da 310×),
    # „Former:” (202× pret „Bøjning:” 51×), pēdiņas »…« (iekšējās ›…‹), komati UDEN startkomma (komats pēc palīgteikuma, ne pirms tā).
    # Hunspell da_DK (LibreOffice). dan=True — spāņu vārdam dāņu galotne/ģenitīvs/artikuls nav pieļaujams („sers”, „ser'et”, „agua-en” → E;
    # „ser-verbet” → W, jābūt „verbet ser”). badwords — norvēģu/zviedru formas, startkomma (W), lielais burts valodām/tautībām/dienām/mēnešiem teikuma vidū.
    'da': dict(hun=CACHE + '/da/da_DK', main='Hovedidé:', quotes='»«›‹', letters='æøåÆØÅ', dan=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]ettisk\w*|Letland\w*)', strip=r'(at)', badquotes='“”„"‘’‚', main_lower=False, script='lat',
               foreign='äöõßðþčšžćđěřůąęłśźżńľĺŕťďňâêîôûçœãÄÖÕÐÞČŠŽĆĐĚŘŮĄĘŁŚŹŻŃ',
               badwords=r"(?<![^\W\d_])(?:[Hh]va|[Nn]oe|[Mm]ye|[Hh]verandre|[Kk]anskje|[Vv]eldig\w*|[Ii]kkje|[Gg]jerne|[Ss]pørsmål\w*|[Ss]pråk\w*|[Uu]ke|[Uu]ken|[Uu]ker"
                        r"|[Mm]ellom|[Dd]eg|[Mm]eg|[Ss]eg|[Ss]ånn|[Mm]ulighet\w*|[^\W\d_]+het(?:en|er|ene)?|[Oo]ch|[Ii]nte|[Oo]ckså|[Mm]ycket|[Kk]anske|[Vv]arför|[Ss]pråket"
                        r"|[^\W\d_]+, (?:at(?= (?:jeg|du|han|hun|den|det|vi|I|de|De|man|der|en|et|ingen|nogen|noget|alle|alt|hans|hendes|min|mit|din|dit|sin|sit|vores|jeres|deres|ikke|[A-ZÆØÅ]\w*)\b)|som|hvis|når|fordi|om|selvom|mens|hvorfor|hvordan|hvem|hvad|hvilke[nt]?|hvor|eftersom|idet|skønt|før|inden|efter at|så snart)"  # startkomma (uden startkomma)
                        r"|(?<=[a-zæøå,] )(?:Spansk\w*|Dansk\w*|Engelsk\w*|Tysk\w*|Lettisk\w*|Fransk\w*|Spanier\w*|Dansker\w*|Mandag|Tirsdag|Onsdag|Torsdag|Fredag|Lørdag|Søndag"
                        r"|Januar|Februar|Marts|April|Maj|Juni|Juli|August|September|Oktober|November|December)|[Ii] samtale\w*)(?![^\W\d_])"),
    # nb: norvēģu bokmål (Språkrådet, Bokmålsordboka, NAOB; kā data/nb un 4. posms lang/nb): „Hovedpoeng:” (data/nb 270× pret Hovedbetydning 180×,
    # Hovedtanke 150×, Hovedidé 52×), „Former:” (158×), pēdiņas «…» (data/nb 514 pāri), iekšējās ‘…’; komati pēc Språkrådet (komats pēc palīgteikuma,
    # kas stāv pirmais, pirms men, starp galvenajiem teikumiem; nav komata pirms at/som/hvis … teikuma beigās); usted → „du”.
    # Hunspell nb_NO (LibreOffice no/nb_NO) pieņem daļu dāņu (meget, efter, sprog, mig, blev, hedder) un nynorsk (kven, ho, frå, heile, kjem, gjekk) formu → badwords.
    # dan=True — norvēģu galotne/ģenitīvs/artikuls pie spāņu vārda (sers, ser-en, agua-a) → E; nbv2 — V2 bez inversijas, perfektum + noteikts pagātnes laiks,
    # kails spāņu de/se/en/som aiz prievārda/iekavās (lasās kā norvēģu vārds) → W.
    'nb': dict(hun=CACHE + '/nb/nb_NO', main='Hovedpoeng:', quotes='«»‘’', letters='æøåÆØÅ', dan=True, nbv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]atvisk\w*|Latvia\w*|[Ll]atvier\w*|[Ll]ettisk\w*|Lettland\w*)', strip=r'(å)', badquotes='“”„"‚›‹',
               main_lower=False, script='lat',
               foreign='äöõßðþčšžćđěřůąęłśźżńľĺŕťďňâêîûçœãÄÖÕÐÞČŠŽĆĐĚŘŮĄĘŁŚŹŻŃ',
               badwords=r"(?<![^\W\d_])(?:[Hh]vad|[Nn]oget|[Mm]eget|[Ee]fter|[Ss]prog\w*|[Mm]ig|[Dd]ig|[Ss]ig|[Ll]idt|[Hh]edder|[Hh]edde|[Ss]ige|[Bb]liver|[Bb]lev|[Bb]levet"
                        r"|[Nn]ogle|[Hh]inanden|[Mm]åske|[Uu]ge|[Uu]gen|[Uu]ger|[Ss]pørgsmål\w*|[Hh]vornår|[Nn]æste|[Nn]æsten"  # dansk
                        r"|[Ii]kkje|[Ee]g|[Kk]va|[Kk]orleis|[Kk]vifor|[Kk]ven|[Kk]var|[Bb]erre|[Ee]in|[Ee]it|[Vv]ere|[Gg]jere|[Mm]eir|[Mm]ykje|[Nn]oko|[Nn]okon|[Ss]jølv"
                        r"|[Dd]ei|[Dd]eira|[Kk]ome|[Kk]jem|[Gg]jekk|[Ff]ekk|[Ff]rå|[Hh]eile|[Hh]o|[Mm]ånad\w*"  # nynorsk
                        r"|[Oo]ch|[Ii]nte|[Oo]ckså|[Mm]ycket|[Vv]arför"  # svensk
                        r"|[^\W\d_]+, (?:at(?= (?:jeg|du|han|hun|den|det|vi|dere|de|De|man|ingen|noen|noe|alle|alt|hans|hennes|min|mitt|din|ditt|sin|sitt|vår|deres|ikke|[A-ZÆØÅ]\w*)\b)|hvis|dersom|når|fordi|om|selv om|før|etter at|så snart)"  # komma foran leddsetning til slutt
                        r"|[a-zæøå]+ men(?= [^\W\d_])"  # alltid komma foran men
                        r"|[Bb]ygd som|[a-zñ]-en|[Ii]ndikativ\w*|[Ss]ubjunktiv\w*|[Hh]vem tilhører|[Hh]vor hen|[Hh]vor fra|[Hh]vor til(?= [a-zæøå]+ (?:du|han|hun|vi|de|jeg)\b)|[Ss]var på en bønn|(?:sette|setter|satte|legge|legger|la|kle|kler|vaske|vasker) seg selv"  # hvorhen; bønn = lūgšana (Dievam) → forespørsel/anmodning
                        r"|(?:liker|prøver|prøvde|begynner|begynte|slutter|sluttet|pleier|pleide|fortsetter|elsker|hater|glemmer|glemte|husker|håper|lærer|lærte) og(?= [a-zæøå]+e(?![^\W\d_]))"  # og → å
                        r"|(?<=[a-zæøå,] )(?:Spansk\w*|Norsk\w*|Engelsk\w*|Tysk\w*|Latvisk\w*|Fransk\w*|Spanjol\w*|Nordm[ae]nn\w*|Mandag|Tirsdag|Onsdag|Torsdag|Fredag|Lørdag|Søndag"
                        r"|Januar|Februar|Mars|April|Mai|Juni|Juli|August|September|Oktober|November|Desember)|[Ii] samtale\w*)(?![^\W\d_])"),
    # nn: norvēģu nīnoršks (Språkrådet, Nynorskordboka — ord.uib.no, tools/claude_threads/nn_ord.py; kā data/nn un 4. posms lang/nn): „Hovudpoeng:”
    # (data/nn 104× pret Hovudtanke 30×), „Former:”, pēdiņas «…» (data/nn 257), iekšējās ‘…’; mērens nīnoršks kā data/nn (e-infinitīvs, ikkje, eg, kva, noko,
    # mykje, berre, frå, heile, framleis, medan, tyder, blir/vart, ein/ei/eit); usted → „du” (usted-kartītēs De/Dykk/Dykkar); se impersonal → „ein” (ne „man”).
    # Hunspell nn_NO (LibreOffice no/nn_NO, vecs) pieņem daļu bokmål (bare, mye, hele, fortsatt, uke, vann, ble, fikk, gikk, kommer, gjør, være, dem, hun, man, kun) → badwords.
    # ê ô ò â — nīnoršku burti (vêr, fôr, òg) → atļauti. dan=True — galotne/artikuls pie spāņu vārda → E; nnv2 — V2, perfektum + pagātnes apstāklis, kails spāņu vārds → W.
    'nn': dict(hun=CACHE + '/nn/nn_NO', main='Hovudpoeng:', quotes='«»‘’', letters='æøåÆØÅ', dan=True, nnv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]atvisk\w*|Latvia\w*|[Ll]atviar\w*|[Ll]ettisk\w*|Lettland\w*)', strip=r'(å)', badquotes='“”„"‚›‹',
               main_lower=False, script='lat',
               foreign='äöõßðþčšžćđěřůąęłśźżńľĺŕťďňîûçœãÄÖÕÐÞČŠŽĆĐĚŘŮĄĘŁŚŹŻŃ',
               badwords=r"(?<![^\W\d_])(?:[Ii]kke|[Jj]eg|[Hh]va|[Hh]vem|[Hh]vor\w*|[Hh]vilk\w*|[Hh]vis|[Bb]are|[Nn]oen|[Nn]oe|[Mm]ye|[Hh]ele|[Ss]elv|[Hh]verandre|[Ff]ra|[Uu]ten"
                        r"|[Ss]ammen|[Hh]jem|[Hh]jemme|[Ff]ortsatt|[Uu]ke|[Uu]ka|[Uu]ken|[Uu]ker|[Vv]ann|[Vv]annet|[Bb]le|[Ff]ikk|[Gg]ikk|[Kk]ommer|[Ss]ier|[Gg]jør|[Vv]ære|[Ss]pise\w*"
                        r"|[Dd]ere|[Dd]eres|[Hh]ennes|[Dd]em|[Hh]un|[Mm]an|[Kk]un|[Mm]er|[Ff]lere|[Hh]eter|[Vv]et|[Ss]jelden|[Ee]n|[Ee]t|[Ss]kriver|[Ll]eser|[Ll]iker|[Ss]nakker|[Jj]obber"
                        r"|[^\W\d_]+lig(?:e|t|ere|ste)?|[^\W\d_]+het(?:en|er|ene)?|[Ee]i[nt] [^\W\d_]+heit|[Ee]it (?:augeblink|auksjon)|[Ee]i[nt] (?:leilegheit|norm|tid|sak|bok|veke|klokke)|[Ee]i (?:augeblink|auksjon)|[Bb]od(?:en)?|[Uu]tstrål\w*|[Uu]bebygd\w*|[Ff]ørestell\w*|[Ii] morges|[Aa]lbog\w*|[Bb]lødning\w*|[Uu]testeng(?:e|er|te|d|de|t)\b|[Ss]trømspenning\w*"  # bokmål (nn: -leg, -heit); dzimtes slazdi (c1, c3, c4): -heit = hokjønn, ein augeblink, ein auksjon; bod → bu
                        r"|[Hh]vad|[Nn]oget|[Mm]eget|[Ee]fter|[Ss]prog\w*|[Mm]ig|[Dd]ig|[Ss]ig|[Ll]idt|[Hh]edder|[Hh]edde|[Ss]ige|[Bb]liver|[Bb]lev|[Bb]levet"
                        r"|[Nn]ogle|[Hh]inanden|[Mm]åske|[Uu]ge|[Uu]gen|[Uu]ger|[Ss]pørgsmål\w*|[Hh]vornår|[Nn]æste|[Nn]æsten"  # dansk
                        r"|[Oo]ch|[Ii]nte|[Oo]ckså|[Mm]ycket|[Vv]arför"  # svensk
                        r"|[^\W\d_]+, (?:at(?= (?:eg|du|han|ho|den|det|vi|de|dei|De|ein|ingen|nokon|noko|alle|alt|hans|hennar|min|mitt|din|ditt|sin|sitt|vår|deira|dykkar|ikkje|[A-ZÆØÅ]\w*)\b)|viss|dersom|når|fordi|av di|om|sjølv om|endå om|før|etter at|så snart)"  # komma framfor leddsetning til slutt
                        r"|[a-zæøå]+ men(?= [^\W\d_])"  # alltid komma framfor men
                        r"|[Bb]ygd som|[a-zñ]-en|[Ii]ndikativ\w*|[Ss]ubjunktiv\w*|(?:setje|set|sette|leggje|legg|legge|kle|vaske|vaskar) seg sjølv"
                        r"|(?:likar|prøver|prøvde|byrjar|byrja|sluttar|slutta|pleier|pla|pleidde|elskar|hatar|gløymer|gløymde|hugsar|håpar|lærer|lærte) og(?= [a-zæøå]+e(?![^\W\d_]))"  # og → å
                        r"|(?<=[a-zæøå,] )(?:Spansk\w*|Norsk\w*|Engelsk\w*|Tysk\w*|Latvisk\w*|Fransk\w*|Spanjol\w*|Nordm[ae]nn\w*|Måndag|Tysdag|Onsdag|Torsdag|Fredag|Laurdag|Sundag|Søndag"
                        r"|Januar|Februar|Mars|April|Mai|Juni|Juli|August|September|Oktober|November|Desember)|[Ii] samtale\w*)(?![^\W\d_])"),
    'nl': dict(hun=CACHE + '/nl/nl_NL', main='Kern:', quotes='“”‘’', letters='öÖ', nlv2=True,
               lvname=r'(?<![^\W\d_])(?:Letse?|Letland|Letten|een Let)(?![^\W\d_])', strip=r'(zich|te|de|het|een)', badquotes='„"«»‚‹›',
               main_lower=True, script='lat',
               foreign='æøåõßðþčšžćđěřůąęłśźżńľĺŕťďňãÆØÅÕÐÞČŠŽĆĐĚŘŮĄĘŁŚŹŻŃ',
               blue_e={'de', 'en', 'van', 'te', 'me', 'al', 'dan', 'ten', 'ver', 'leer', 'mes', 'pan', 'den', 'des', 'per', 'over', 'was', 'had', 'nu', 'om', 'door',
                       'tot', 'die', 'dit', 'sta', 'ga', 'hoe', 'ze', 'we', 'der', 'op', 'is', 'in'},  # nīderlandiešu palīgvārdi: zilais tos iekrāsotu visā tekstā → E
               badwords=r"(?<![^\W\d_])(?:spaanse?|spanjaard\w*|spanje|nederlandse?|nederlanders?|engelse?|engelsen|engelsman|duitse?|duitsers?|franse?|fransman|fransen|italiaanse?|italiaan|italianen"
                        r"|portugese?|portugees|catalaanse?|catalaan|letse?|europese?|europeaan|mexicaanse?|mexicaan|mexicanen|argentijnse?|argentijn|amerikaanse?|amerikaan|amerikanen|latijns-amerika\w*|[Ll]atijns [Aa]merika\w*"  # lielais burts
                        r"|(?<=[a-zë,] )(?:Maandag|Dinsdag|Woensdag|Donderdag|Vrijdag|Zaterdag|Zondag|Januari|Februari|Maart|April|Mei|Juni|Juli|Augustus|September|Oktober|November|December|Uw)"  # mazais burts
                        r"|[Gg]oesting|[Vv]oormiddag\w*|[Nn]amiddag\w*|[Nn]onkel\w*|[Pp]lezant\w*|[Cc]onfituur|[Aa]juin\w*|[Ff]rigo|[Mm]eermaals|[Vv]oltijds\w*|[Gg]ij|[Gg]azet|[Bb]eenhouwer\w*|[Bb]ankkaart\w*|[Dd]roogkuis|[Kk]leedje|[Vv]erdiep"  # beļģismi
                        r"|[Kk]ado\w*|[Zz]owiezo|[Zz]oiezo|[Ee]nigste|[Tt]esamen|[Nn]ogsteeds|[Tt]eveel|[Oo]nmiddelijk\w*|[Mm]ischien|[Ee]igelijk|[Pp]ersé|[Tt]en alle tijden|[Mm]iddels"  # pareizrakstība
                        r"|[Hh]un (?:hebben|gaan|willen|kunnen|moeten|doen|komen|zeggen|weten)"  # hun ≠ subjekts
                        r"|(?:[Gg]roter|[Kk]leiner|[Bb]eter|[Oo]uder|[Jj]onger|[Ll]anger|[Kk]orter|[Dd]uurder|[Gg]oedkoper|[Ss]neller|[Ll]iever|[Aa]nders|[Vv]aker|[Ee]rger|[Hh]oger|[Ll]ager|[Mm]ooier|[Ss]terker|[Zz]wakker|[Mm]akkelijker|[Mm]oeilijker|[Bb]elangrijker|[Ss]lechter) als"  # → dan
                        r"|(?:[Ee]ven|[Nn]et zo) [a-zë]+ dan"  # → als
                        r"|[Ii]k [a-zë]+dt|(?:[Hh]ij|[Zz]ij|[Zz]e|[Jj]ij|[Uu]|[Mm]en|[Ii]emand|[Nn]iemand) (?:word|vind|houd|rijd|bied|raad|antwoord|meld|snijd|vermijd|besteed|scheid)"  # dt
                        r"|(?:[Hh]et|[Dd]at|[Jj]e) (?:word|vind|houd|rijd|bied|vermijd)(?! (?:ik|je|jij)(?![^\W\d_]))|(?:[Ww]ordt|[Vv]indt|[Hh]oudt|[Rr]ijdt|[Bb]iedt|[Kk]omt|[Hh]ebt|[Bb]ent|[Gg]aat|[Ww]erkt|[Ww]oont|[Ss]preekt|[Dd]oet|[Zz]iet) jij"
                        r"|(?:[Hh]eeft|[Hh]ebben|[Hh]eb|[Ii]s|[Zz]ijn|[Ww]as) (?:gebeurt|verandert|betaalt|vertelt|herhaalt|bedoelt|verklaart)"
                        r"|[Mm]e (?:moeder|vader|broer|zus|vriend|vriendin|huis|auto|werk|hoofd|tas|fiets|ouders)"  # → mijn
                        r"|[Ii]n (?:een |het )?gesprek(?:ken)?"  # LV „sarunā” → in de spreektaal
                        r"|[a-zë]+(?<!alleen) maar (?:ik|hij|zij|wij|we|niet)"  # komats pirms maar
                        r"|[Ww]at denk je van|[Hh]et ligt aan (?:jou|je|jullie|u)|nieuwe orde|jong-zijn"  # c1, c3, c4: kalki/ģermānismi
                        r"|[Ii]ndicatief|[Ss]ubjunctief|[Cc]onjunctief|[Gg]erundium|[Kk]lemtoonteken|[Ss]ubstantie(?:f|ven)|[Aa]djectie(?:f|ven)"
                        r"|(?:was|wast|kleed|kleedt|scheer|scheert|verander|verandert) (?:me|je|zich)zelf|(?:zich|je|me)zelf (?:wassen|aankleden|scheren|veranderen|neerzetten|gaan zitten|aan te kleden|te wassen|te scheren|te veranderen))(?![^\W\d_])"),
    # is: islandiešu (íslenskar ritreglur 2016/2018, BÍN — tools/claude_threads/bin_ord.py; kā data/is): „Aðalatriðið:” + mazais burts (450×), „Myndir:” (161×), pēdiņas „…“ (585×),
    # iekšējās ‚…‘; usted → þú (usted-kartītēs þér); NAV komata pēc palīgteikuma un pirms að/ef/þegar/en (ritreglur § 21). isv2 — galotne pie spāņu vārda → E; kails spāņu en/sé/las …, V2, ekki, komati → W.
    'is': dict(hun='bin:' + CACHE + '/is/is_IS', main='Aðalatriðið:', quotes='„“‚‘', letters='öÖ', isv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]ettnesk\w*|Lettland\w*|Lett(?:i|a|ar|um|inn|ann|anum|ans|arnir))(?![^\W\d_])', strip=r'(að)', badquotes='”«»"›‹',
               main_lower=True, script='lat',
               foreign='äåøßõãčšžćđěřůąęłśźżńľĺŕťďňîûâêôëïçœàèìòùÄÅØÕÃČŠŽĆĐĚŘŮĄĘŁŚŹŻŃ',
               blue_e={'en', 'sé', 'él', 'las', 'ver', 'tal', 'son', 'sin', 'les', 'el', 'al', 'un', 'nota', 'gata', 'sala', 'var', 'mar', 'ha', 'sal', 'par'},  # islandiešu vārdi: zilais tos iekrāsotu → E
               badwords=r"(?<![^\W\d_])(?:(?<=[a-záéíóúýþæöð,] )(?:Spænsk\w*|Íslensk\w*|Ensk\w*|Þýsk\w*|Frönsk\w*|Fransk\w*|Lettnesk\w*|Ítalsk\w*|Evrópsk\w*|Mánudag\w*|Þriðjudag\w*|Miðvikudag\w*|Fimmtudag\w*|Föstudag\w*|Laugardag\w*|Sunnudag\w*"
                        r"|Janúar|Febrúar|Mars|Apríl|Maí|Júní|Júlí|Ágúst|September|Október|Nóvember|Desember)"  # mazais burts
                        r"|spánverj\w*|íslending\w*|þjóðverj\w*|englending\w*|norðm(?:aður|enn|ann)|ítal(?:i|ir)|portúgal(?:i|ir)"  # lielais burts
                        r"|[Aa]fhverju|[Ee]insog|[Aa]llskonar|[Aa]llstaðar|[Aa]llsstaðar|[Aa]nnars?staðar|[Ee]inhvers?staðar|[Ss]emsagt|[Ss]vosem|[Úú]taf|[Uu]ppá|[Ii]nná|[Íí]nní|[Ii]nní|[Aa]fþví|[Tt]ilað|[Ee]inhverntíman?n?|[Ee]nnþá|[Ff]yrirfram"
                        r"|[Hh]insvegar|[Aa]nnarsvegar|[Ee]inusinni|[Þþ]essvegna|[Hh]versvegna|[Íí]kring|[Íí]dag|[Íí]gær|[Áá]morgun|[Ee]itthver(?!t(?![^\W\d_]))\w*|[Ee]ikkað|[Bb]áðumegin|[Vv]erzl\w*|[Vv]itlaus(?=x)"  # saliktā rakstība (ritreglur 2.5–2.7)
                        r"|(?:[Mm]ér|[Þþ]ér|[Ss]ér|[Hh]onum|[Hh]enni|[Þþ]eim) (?:langar|langaði|vantar|vantaði|dreymir|dreymdi|grunar|grunaði|minnir|minnti)(?! á(?![^\W\d_]))"  # þágufallssýki
                        r"|(?:[Mm]ig|[Þþ]ig|[Hh]ana) (?:finnst|fannst|líður|líkar|líkaði|sýnist|leiðist)|(?:[Mm]ig|[Mm]ér|[Þþ]ig|[Þþ]ér|[Hh]ana|[Hh]onum|[Hh]enni|[Þþ]eim) (?:hlakk\w+|kvíð\w+)"
                        r"|[Ff]yrir [^\W\d_]+ (?:árum|dögum|vikum|mánuðum|tímum|mínútum) síðan|[Ee]f (?:ég|þú|hann|hún|það|við|þið|þeir|þær|þau|maður) (?:myndi\w*|mundi\w*)"
                        r"|(?:er|ert|erum|eruð|eru|var|varst|vorum|voru) (?:ekki )?að (?:skilja|vita|elska|þekkja|heita|kosta|vilja|trúa|halda að|vonast|sitja|standa|liggja|eiga heima|búa(?= (?:í|á|hér|þar|með)(?![^\W\d_])))"  # vera að + stāvokļa verbs
                        r"|(?:[Ss]agt|[Ss]ögð|[Ss]agður|[Ss]agðar|[Ss]agðir|[Pp]antað\w*|[Pp]öntuð|[Mm]yndað\w*) með(?: sögninni| orðinu)?|[Mm]eð klukkutíma|[Ee]r (?:verslunin|staðurinn|maðurinn) sem|[Hh]vorn annan|[Hh]vern annan|[Ss]ke|[Ss]keð\w*|[Ss]keður|[Óó]kei|[Ss]jens\w*|[Íí] samt(?:ali|ölum|ölunum|alinu)|[Íí] samræðum"
                        r"|[Gg]et (?:ekki )?(?:koma|fara|gera|sjá|vera|hafa|segja|tala|hjálpa|skilja|borða|sofa)|(?:[Ee]ins og )?byggt eins og|þvo (?:sjálf\w+ sér|sér sjálf\w+)|[Aa]ð ekki [^\W\d_]+(?:ir|ar|ur)|[Kk]lukkan hálf (?:eitt og|tvö og)"
                        r"|[^\W\d_]+, (?:en|heldur)(?= )|[^\W\d_]+, (?:ef|þegar|af því að|því að|hvort|þó að|þótt|áður en|eftir að|svo að|til þess að|nema)(?= )"  # komats pirms saikļa (ritreglur § 21)
                        r"|[^\W\d_]+, að(?= (?:ég|þú|hann|hún|það|við|þið|þeir|þær|þau|maður)(?![^\W\d_])))(?![^\W\d_])"),
    # lt: lietuviešu (VLKK, DLKŽ; kā data/lt): „Pagrindinė mintis:” + mazais burts (782×), „Formos:”, pēdiņas „…“ (599×), usted → jūs. ltv2 — galotne pie spāņu vārda → E; prievārds + spāņu vārds bez termina,
    # kails spāņu ir/o/su/dar/mes …, locījums aiz prievārda (lt_ord.py), komats pirms palīgteikuma, kad + bendratis → W. blue_ref — zilo slazdiem biežumu salīdzina ar EN/DE/FI (LV „ir/tu/par” arī ir LV vārdi).
    'lt': dict(hun=CACHE + '/lt/lt_LT', main='Pagrindinė mintis:', quotes='„“‚‘', letters='čšžūČŠŽŪ', ltv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]atvi(?:ų|šk\w*|s|ai|us|ams|ais|o|ui|e|u|uose)|[Ll]atvė\w*|Latvij\w*)(?![^\W\d_])', strip=r'(?!)', badquotes='”«»"›‹’',
               main_lower=True, script='lat', foreign='āēīģķļņäöüßåøæłńśźżćđěřůôàèìòùâêîôûëïőűÿçĀĒĪĢĶĻŅÄÖÜÅØÆŁŃŚŹŻĆĐ', blue_ref=('en', 'de', 'fi'),
               blue_e={'ir', 'o', 'su', 'tu', 'dar', 'mano', 'mes', 'ten', 'para', 'tos', 'a', 'jo', 'ne', 'nes', 'sau', 'sala', 'tema', 'forma', 'nota', 'mama', 'dama', 'pasas', 'gera', 'kas', 'te', 'per', 'lo', 'si', 'pora', 'gala', 'visa', 'kita', 'karta', 'tuo', 'bar', 'es'},
               badwords=r"(?<![^\W\d_])(?:(?<=[a-ząčęėįšųūž,] )(?:Ispan(?:ų|as|ai|ė|išk\w*)|Lietuvi(?:ų|s|šk\w*)|Angl(?:ų|as|išk\w*)|Vokie(?:čių|tis|išk\w*|tišk\w*)|Prancūz(?:ų|as|išk\w*)|Ital(?:ų|as|išk\w*)|Pirmadien\w*|Antradien\w*|Trečiadien\w*|Ketvirtadien\w*|Penktadien\w*|Šeštadien\w*|Sekmadien\w*"
                        r"|Saus(?:is|io|į)|Vasar(?:is|io|į)|Kov(?:as|o|ą)|Baland(?:is|žio|į)|Geguž(?:ė|ės|ę)|Biržel(?:is|io|į)|Liep(?:a|os|ą)|Rugpjū(?:tis|čio|tį)|Rugsėj(?:is|o|į)|Spal(?:is|io|į)|Lapkri(?:tis|čio|tį)|Gruod(?:is|žio|į))"  # mazais burts
                        r"|[Pp]ilnai|[Nn]epilnai|(?:[Pp]a|[Nn]e)?[Ss]kirti kainą|[Ff]iksuoti kainą|[Pp]areigose|[^\W\d_]+[ai]ma(?:si)? (?:pačiam|pačiai)|[Dd]ar\w+ skausmą|(?:[Nn]urodom|[Rr]eiškiam|[Žž]ymim)(?:a|as|os|i) su prielinksniu|[Pp]rieš asmenį vartojam\w+|(?:[Ss]u|[Ii]š|[Nn]uo|[Dd]ėl|[Įį]|[Pp]rie|[Aa]pie|[Uu]ž|[Pp]o) k\w+, nurodo(?!ma)|Kasdien(?= (?:[^\W\d_]+ ){0,3}– )|[Nn]ebėra [^\W\d_]{3,}an(?:tis|ti|tys|čios)|[Dd]ėl nieko nesigail\w+|[Pp]astoviai|[Ss]ekan(?:tis|čio|čiam|tį|čiu|ti|čios|čiai|čią|čia|tys|čių|čius)|[Įį]takoj\w*|[Įį]takoti|[Tt]ame tarpe|[Pp]asekoje|[Pp]asėkoje|[Kk]aip taisyklė|[Gg]aunasi|[Ss]kaitosi|[Dd]alinai|[Aa]pjung\w*|[Nn]eužilgo"
                        r"|[Šš]iai dienai|[Nn]ežiūrint|[Aa]nt kiek|[Aa]nt tiek|[Aa]nt galo|[Ii]šsireiškim\w*|[Bb]etk\w+|[Kk]ažkas tai|[Kk]ažkoks tai|[Uu]žtai|[Tt]urėti omeny(?!j)|[Šš]iame atvejyje|[Šš]iame atveju|[Tt]okiame atvejyje|[Tt]ame atvejyje|[Pp]riskaityti|[Aa]tseit|[Dd]avai|[Bb]iškį|[Nn]u|[Tt]ipo|[Nn]afig|[Čč]iut"
                        r"|[Vv]irš \d+|[Ss]u pagalba|[^\W\d_]+o pagalba|(?:[Bb]ėgyje|[Ee]igoje)|[Tt]alpin\w+|[Kk]varbin\w*|[Pp]rivalum\w* ir trūkum\w*(?=x)"  # didžiosios kalbos klaidos
                        r"|[Pp]as (?:mane|tave|jį|ją|mus|jus|juos|jas) (?:yra|buvo|nėra|bus)|[Yy]ra [^\W\d_]{3,}an(?:tis|ti|tys|čios)(?![^\W\d_])|[Ee]sti"
                        r"|[Nn]audoja(?:mas|ma|mi|mos)(?= (?:su (?:veiksmažo|daiktavar|prielinks|įvar|bendrat|artikel|būdvar|subj|indi)|kaip (?:daiktavard|būdvard|veiksmažod|prieveiksm|jungtuk|prielinks)|prieš (?:daikt|veiks|bal)|po (?:pri|veik)|(?:indefinido|imperfecto|subjuntivo|artikelis|prielinksnis|jungtukas|žodis|veiksmažodis|forma|įvardis)))"
                        r"|[Pp]okalbyje|[Pp]okalbiuose|[Pp]ašnekesyje"  # LV „sarunā” → šnekamojoje kalboje
                        r"|(?:[Ss]akoma|[Ii]šreiškiam[aoi]s?|[Pp]asakom[ao]s?|[Ss]akom[ei]?|[Rr]eiškiam[ao]s?|[Nn]usakom[ao]s?) su(?: (?:veiksmažodžiu|žodžiu|prielinksniu))?|(?:maty[gm]|kaip )?matomai|[Ii]ndikatyv\w*|[Ss]ubjunktyv\w*|[Kk]onjunktyv\w*|[Gg]erundij\w*|[Ii]nfinityv\w*|[Ii]mperfekt\w*|[Ii]ndefinid(?!o(?![^\W\d_]))\w+"
                        r"|[Įį]siminkite|[Nn]epainiokite|[Aa]tkreipkite|[Aa]kcento ženkl\w*|[Aa]kcentuojam\w*|[Ss]u (?:autobusu|traukiniu|lėktuvu|automobiliu|mašina|metro|dviračiu|pieštuku|peiliu|šaukštu|rašikliu|tušinuku)(?= |[.,!?])"  # įnagininkas bez su
                        r"|[Aa]nt (?:lietuvių|ispanų|gatvės kalb)|[Mm]an yra (?:draug|brol|šuo|katė|automob|laik)\w*|[Dd]ėl to, kad(?=x)"  # LV „man ir”
                        r"|(?:du|tris|keturis|penkis|šešis|septynis) metus|(?:du|trys|keturi|penki|šeši|septyni) metai|(?:du|trys|keturi|dvi|keturios) (?:durys|kelnės|akiniai|žirklės|marškiniai)|dviejų metų(?=x)"  # dauginiai skaitvardžiai
                        r"|[Vv]ard(?:as|ai|ą|us) (?:reiškia|vartojam\w*)|[Šš]is vardas|[Šš]io vardo|[Vv]isvien|[Vv]istiek|[Iį]štikrųjų|[Iį]štikro|[Ii]škarto|[Ii]šviso|[Bb]eto|[Tt]aippat|[Kk]aikur\w*|[Kk]aikas|[Kk]asnors|[Kk]ur nors(?=x)|[Vv]isdėlto|[Kk]olkas|[Nn]evienas(?=x)"
                        r"|[Pp]elyt(?:ė|ę)(?=x)|[Dd]ėka (?:lietaus|oro|technolog\w*)|[Pp]rie (?:mamos|tėvų|gydytojo|draug(?:o|ės|ų)|močiutės|senel\w+)(?= |[.,!?]))(?![^\W\d_])"),  # pie cilvēka → pas
    # et: igauņu (ÕS 2025, EKI; kā data/et): „Põhiidee:” (ui.js prefikss; data/et arī „Põhimõte:” = princips) + mazais burts, „Vormid:”, pēdiņas „…“ (iekšējās «…»), domuzīme „–”, usted → te.
    # Pareizrakstība — Vabamorf (hun='vm:', pip estnltk, bez tīkla). etv2 — igauņu galotne pie spāņu vārda (ser'i, ser-iga) → E; kaassõna + spāņu vārds bez termina, kails spāņu me/te/mis/tal/las …, locījums aiz kaassõna, skaitlis + osastav, komati → W.
    'et': dict(hun=CACHE + '/et/et_EE', main='Põhiidee:', quotes='„“«»', letters='äöÄÖšžŠŽ', etv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]äti|[Ll]ätlas\w*|[Ll]ätlan\w*|Läti\w*|Lätt\w*)(?![^\W\d_])', strip=r'(?!)', badquotes='”"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņūåøæßąćęłńśźżđěřůôàèìòùâêîôûëïőűÿçĀČĒĢĪĶĻŅŪÅØÆŁŃŚŹŻĆĐ', blue_ref=('en', 'de', 'lt'),
               blue_e={'me', 'te', 'mis', 'tema', 'tal', 'las', 'vale', 'era', 'mina', 'mida', 'meta', 'sala', 'ala', 'ta', 'ma', 'sa', 'see', 'on', 'ei', 'ka', 'no', 'sama', 'vara', 'osa', 'sea', 'toda', 'ema', 'pea', 'aula', 'foto', 'fotos', 'auto', 'kilo', 'pasta', 'persona', 'minu', 'sina', 'tee', 'kui'},
               badwords=r"(?<![^\W\d_])(?:(?<=[a-zõäöüšž,] )(?:(?:Hispaania|Eesti|Läti|Inglise|Saksa|Prantsuse|Itaalia|Vene) (?:keel\w*|sõna\w*)|Hispaanla\w+|Eestla\w+|Lätla\w+|Inglas\w*|Inglan\w*|Sakslas\w*|Sakslan\w*|Prantslas\w*|Prantslan\w*"
                        r"|(?:Esmas|Teisi|Kolma|Nelja)päev\w*|Reede(?:l|ti|st|ks|ni)?|Laupäev\w*|Pühapäev\w*|Jaanuar\w*|Veebruar\w*|Märts\w*|Aprill\w*|Juuni\w*|Juuli\w*|August(?:i|is|ist|iks|ini)?|September\w*|Septembri\w*|Oktoober|Oktoobri\w*|November|Novembri\w*|Detsember|Detsembri\w*|Jõulu\w*|Lihavõt\w*)"  # mazais burts
                        r"|[Oo]ma(?:b|vad|sin|sid|takse|da)|[Ss]aa(?:b|vad|n|d|me|te) olema|[Hh]akka(?:b|vad|n|d|me|te) olema|[Tt]uleb olema|[Ll]äb[ij] selle|[Tt]eosta\w+|[Oo]lulist rolli|[Ee]tte võtma|[Kk]äesolev\w*|[Aa]ntud (?:juhul|sõna|lause|teema)\w*|[Pp]ea aegu|[Vv]õibolla|[Üü]lesse|[Ee]nnem|[Mm]õndade\w*|[Ii]ga üks|[Üü]ks kõik|[Nn]iiet|[Kk]asvõi|[Ss]iiski aga|[Ee]ile õhtu(?!l|st|ne)|[Tt]äna õhtu(?!l|st|ne|ks)|[Hh]omme õhtu(?!l|st|ne|ks)|[Nn]atukene|[Aa]int|[Ss]uht|[Oo]kei|[Nn]unnu\w*|[Ll]uuser\w*|[Tt]elek(?:as|a|at|ast|asse|aga|al|ad|ate)?|[Ll]äppar\w*|[Tt]elku\w*|[Tt]elka\w*|[Nn]orm|[Mm]ega|[Hh]äppeni\w*|[Ss]itaks|[Tt]švärk|[Pp]omo\w*|[Kk]unagi ei tea"
                        r"|[Vv]estluses|[Vv]estlustes|[Jj]utuajamis\w*|[Kk]õneluses"  # LV „sarunā” → kõnekeeles
                        r"|(?:[Pp]idage|[Jj]ätke) meel\w+|[Ää]rge ajage segi|[Pp]ange tähele|[Kk]asutage(?= (?:tegusõna|eessõna|sõna|artikl))"  # uzruna sina
                        r"|[Vv]erb(?:i|id|iga|iks|is|ist|ile|il|idega|ide|e|ita)?|[Ss]ubstantiiv\w*|[Aa]djektiiv\w*|[Pp]ronoomen\w*|[Pp]repositsioon\w*|[Kk]onjunktsioon\w*|[Aa]dverb\w*|[Rr]efleksiiv\w*|[Ss]ubjunktiiv\w*|[Kk]onjunktiiv\w*|[Ii]ndikatiiv\w*|[Ii]mperfekt\w*|[Ii]ndefiniit\w*|[Gg]erundium\w*|[Vv]okaal\w*|[Kk]onsonant\w*|[Ss]ingular\w*|[Pp]luural\w*|[Aa]ktsendimär\w*|[Pp]öördumisvorm\w*"  # termini: tegusõna, nimisõna …, rõhumärk
                        r"|[Öö]eldakse (?:tegusõnaga|eessõnaga|sõnaga)|on (?:tegusõnaga|eessõnaga)|[Nn]äidatakse (?:eessõnaga|tegusõnaga)"  # LV „izsaka ar”
                        r"|[^\W\d_]+, näiteks,|[^\W\d_]+, (?:ja|ning|või|ehk|ega)(?= [^\W\d_]+[.!?]$)|(?:[Ss]uurem|[Vv]äiksem|[Pp]arem|[Hh]alvem|[Rr]ohkem|[Vv]ähem|[Vv]anem|[Nn]oorem|[Pp]ikem|[Kk]iirem), kui(?= [^\W\d_]+[.,!?])"
                        r"|[Kk]ellel on (?:vaja )?(?=x)|[Vv]ahetevahel(?=x)|[Nn]ädala vahetus\w*|[Tt]eada and\w+(?=x)|[Vv]iima läbi|[Ll]äbi viim\w+|[Kk]ujutab endast|[Ee]simene korrus(?=x)"
                        r"|[^\W\d_]+ poolt(?= [^\W\d_]+(?:tud|dud)(?![^\W\d_]))"  # poolt-tarind → omastav (õpetaja kirjutatud)
                        r"|(?:kaks|kolm|neli|viis|kuus) (?:pükse|püksid|prille|prillid|kääre|käärid))(?![^\W\d_])"),
    # hu: ungāru (AkH 12; kā data/hu): „A lényeg:” (361×) + mazais burts, „Alakjai:”, pēdiņas „…” (iekšējās »…«), domuzīme „–”, uzruna te, usted → ön. Pareizrakstība — hunspell -m (hun='huo:', hu_ord.py, bez tīkla).
    # huv2 — ungāru galotne pie spāņu vārda (ser-rel, subjuntivót) → E; a/az pēc spāņu izrunas (az hacer, a huevo), kails spāņu de/se/más/van/el …, komats pirms hogy/mert/ha/aki/mint, skaitlis + vienskaitlis, nem + igekötős ige → W.
    'hu': dict(hun='huo:', main='A lényeg:', quotes='„”»«', letters='öÖ', huv2=True,
               lvname=r'(?<![^\W\d_])(?:Lettország\w*|[Ll]ettül|[Ll]ett nyelv\w*|[Ll]ett (?:szó|állampolgár|turista|konzulátus)\w*|[Ll]etteket)(?![^\W\d_])', strip=r'(?!)', badquotes='“"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšžåøæßąćęłńśźżđěřůäãõôàèìòùâêîûëïÿçĀČĒĢĪĶĻŅŠŽÅØÆŁŃŚŹŻĆĐÄÕÔÛ', blue_ref=('en', 'de', 'et'),
               blue_e={'a', 'el', 'de', 'se', 'más', 'van', 'mi', 'ti', 'te', 'ha', 'le', 'este', 'no', 'nos', 'ver', 'mire', 'tan', 'mar', 'sí', 'ad', 'be', 'meg', 'is', 'ki', 'ez', 'tél', 'era', 'fia', 'bal', 'hat', 'para', 'lap', 'pap', 'papa', 'mama', 'ön', 'ott', 'és', 'hal', 'sor', 'tal', 'van', 'sal', 'aula', 'tema', 'persona', 'mesa', 'kilo', 'extra', 'radio', 'ideal', 'normal', 'total', 'motor', 'bar', 'taxi', 'real', 'general', 'el', 'fel', 'mint', 'ama', 'les', 'den', 'hó', 'ti', 'ni', 'ama', 'pasa', 'cola', 'pizza', 'hotel', 'final', 'local', 'mal', 'ir', 'ser', 'ven', 'fin', 'sin', 'con'},
               badwords=r"(?<![^\W\d_])(?:(?<=[a-záéíóöőúüű,] )(?:Spanyol(?:ul|ok|t|nak|os|ban)?(?![^\W\d_])|Magyar(?:ul|ok|t|ban)?(?![^\W\d_])|Angol(?:ul|ok|t)?(?![^\W\d_])|Német(?:ül|ek|et)?(?![^\W\d_])|Franci(?:a|ák|ául)|Olasz(?:ul|ok)?|Orosz(?:ul|ok)?|Lett(?:ek)?(?![^\W\d_])|Katalán\w*"
                        r"|Hétfő\w*|Kedd\w*|Szerd[aá]\w*|Csütörtök\w*|Péntek\w*|Szombat\w*|Vasárnap\w*|Január\w*|Február\w*|Március\w*|Április\w*|Május\w*|Június\w*|Július\w*|Augusztus\w*|Szeptember\w*|Október\w*|November\w*|December\w*|Karácsony\w*|Húsvét\w*|Szilveszter\w*|Önt?(?![^\W\d_])|Önök\w*|Önn[ea][kl]|Önhöz|Öné)"  # mazais burts
                        r"|[Ee]gyenlőre|[Mm]uszály|[Mm]indíg|[Áá]lltal|[Kk]ülömb\w*|[Kk]evésbbé|[Mm]égegy\w*|[Nn]em-e|[Nn]emtudom|[Mm]égha|[Tt]udniillik|[Kk]ettő (?=[a-záéíóöőúüű]{3,}(?![^\W\d_]))(?!darab|óra|kor|közül|és|vagy|van|az|nem|kell|volt|lesz)"
                        r"|[Mm]eg (?:lett|van lettek)|(?:[^\W\d_]+[áé]sra|[^\W\d_]+[áé]sre) kerül\w*|[Kk]épezi\w*|[Nn]em lett(?=x)|[Ll]egyél (?:kedves|szíves)(?=x)|[Dd]acára|[Kk]erül megrendezésre|[^\W\d_]+v[ae] lett(?:em|él|ek)?"
                        r"|[Bb]eszélgetés(?:ben|ekben|eknél)|[Tt]ársalgás(?:ban|okban)"  # LV „sarunā” → a beszélt nyelvben
                        r"|[Kk]öszi|[Cc]sá(?![^\W\d_])|[Tt]ök (?:jó|jól|mindegy)|[Aa]mugy|[Ss]zal|[Nn]aon|[Bb]azi|[Cc]uccos|[Ss]zupi|[Kk]aja(?:t)?(?![^\W\d_])"
                        r"|[Jj]egyezze meg|[Nn]e keverje|[Hh]asználja(?= (?:a|az) (?:igét|szót|elöljárószót))|[Nn]e feledje|[Ee]mlékezzen|[Ff]igyeljen|[Ee]mlékezzetek"  # uzruna te
                        r"|[Pp]repozíci\w*|[Ss]zubsztantív\w*|[Aa]djektív\w*|[Pp]ronom\w+|[Vv]erbum\w*|[Kk]onjunkció\w*|[Aa]dverbium\w*|[Rr]eflexív\w*|[Ss]zubjunktív\w*|[Kk]onjunktív\w*|[Ii]ndikatív\w*|[Ii]mperfektum\w*|[Ii]ndefinit\w*|[Ii]nfinitív\w*|[Gg]erundium\w*|[Aa]rtikulus\w*|[Mm]aszkulin\w*|[Ff]eminin\w*|[Nn]eutrum\w*|[Vv]okális\w*|[Kk]onzonáns\w*|[Ss]zinguláris\w*|[Pp]lurális\w*|[Aa]kcentus\w*|[Nn]émán(?=x)|[Ee]lőljáró\w*"  # termini
                        r"|(?:[Kk]ifejez(?:zük|ik|hető)|[Mm]ond(?:juk|ják)) (?:a|az) [a-záéíóúñ]+ (?:igén|szón) keresztül|(?:ez|az|aki|ami|amely) (?:nekem|neked) van(?=x)"
                        r"|[Vv]an nekem|[Éé]n v?agyok (?:egy )?(?:orvos|tanár|diák)|(?:én|Én) [^\W\d_]+n[áé]k(?<=nák)|[Nn]agyobb mint|[Kk]isebb mint|[Jj]obb mint|[Rr]osszabb mint"
                        r"|[A-ZÁÉÍÓÚ][a-záéíóúñ]+-(?:nak|nek|val|vel|t|ot|et|ra|re|ról|ről|tól|től|ban|ben|ba|be|ból|ből|hoz|hez|höz|nál|nél|ért|é|i)"  # īpašvārdam galotne bez defises (AkH)
                        r"|[^\W\d_]+, például,|(?:két|három|négy|öt|hat|hét|nyolc|kilenc|tíz) (?:szemüvegek|nadrágok|ollók))(?![^\W\d_])"),
    # ro: rumāņu (DOOM 3, DEX — dexonline.ro; kā data/ro): „Ideea principală:” (802×) + mazais burts, „Forme:” (252×), pēdiņas „…” (iekšējās «…»), uzruna tu, usted → dumneavoastră, vosotros → voi. Hunspell ro_RO (LibreOffice ro/).
    # rov2 — rumāņu artikuls/galotne pie spāņu vārda (ser-ul, subjuntivoul) → E; kails spāņu de/la/a/se/un/o pirms pieturzīmes, „20 ani” bez de, pe care, dar/însă/ci bez komata, kakofonija „că ca” → W.
    'ro': dict(hun=CACHE + '/ro/ro_RO', main='Ideea principală:', quotes='„”«»', letters='', rov2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]eton\w*)(?![^\W\d_])', strip=r'(?!)', badquotes='“"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšūžåøæßąćęłńśźżđěřůäöãõôàèìòùêûëïőűÿçşţĀČĒĢĪĶĻŅŠŪŽÅØÆŁŃŚŹŻĆĐÄÖÃÕÔÛŞŢ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'al', 'ai', 'ar', 'are', 'cu', 'da', 'de', 'din', 'e', 'el', 'ea', 'era', 'este', 'fi', 'fie', 'i', 'la', 'le', 'lo', 'mai', 'me', 'mi', 'ne', 'nu', 'o', 'or', 'pe', 'pot', 'sa', 'se', 'si', 'ta', 'te', 'ti', 'tu', 'un', 'una', 'va', 'vine', 'vino', 'ce', 'care', 'cine', 'cum', 'sus', 'pare', 'sare', 'casa', 'masa', 'mare', 'mama', 'papa', 'vara', 'forma', 'nota', 'ora', 'luna', 'persona', 'mira', 'mire', 'pierde', 'cere', 'face', 'vede', 'vale', 'sta', 'toca', 'tare', 'fine', 'plan', 'final', 'total', 'normal', 'general', 'real', 'ideal', 'local', 'motor', 'animal', 'hotel', 'bar', 'taxi', 'radio', 'metro', 'foto', 'kilo', 'doctor', 'actor', 'profesor', 'director', 'color', 'sol', 'mal', 'sal', 'cap', 'plata', 'rana', 'rata', 'pat', 'verde', 'acid', 'simple', 'familia', 'problema', 'tema', 'copia', 'limita', 'pleca', 'adopta', 'ajusta', 'suma', 'in', 'ir'},
               badwords=r"(?<![^\W\d_])(?:Form[aā]s:|(?<=[a-zăâîșț,] )(?:Spaniol\w*|Român\w*|Englez\w*|German[ăaei]?(?![^\W\d_])|Francez\w*|Italian\w*|Leton\w*(?<!Letonia)(?<!Letoniei)|Catalan\w*|Rus[ăa](?![^\W\d_])"
                        r"|Luni|Marți|Miercuri|Joi|Vineri|Sâmbătă|Duminică|Ianuarie|Februarie|Martie|Aprilie|Mai(?= \d)|Iunie|Iulie|August|Septembrie|Octombrie|Noiembrie|Decembrie|Dumneavoastră)"  # mazais burts
                        r"|[Ss]înt(?:em|eți)?|[Nn]ici un(?:a|ul)?(?= [a-zăâîșț]+)|[Nn]ici o(?= [a-zăâîșț]+)|[Vv]re-?o dată|[Dd]easemeni|[Dd]easemenea|[Dd]e asemeni|[Dd]eloc nu|[Vv]roia(?:m|i|u|ți)?|[Ss]ervici|[Îî]nnainte|[Tt]rebuiesc|[Tt]rebuiau|mi-ar place|ți-ar place|i-ar place|ar place|aș place|[Dd]ecît|[Cc]ît[ăe]?"
                        r"|[Ss]ă fi(?! (?:[a-zăâîșț]+(?:t|s|ut)|fost)(?![^\W\d_]))|nu fii|[Nn]u fă(?![^\W\d_])|[Nn]u du-te|[Nn]u vino|[Cc]el mai (?:optim|superior|bine(?= decât))|[Dd]ar însă|[Îî]nsă totuși|[Cc]a și (?=(?:profesor|medic|doctor|student|inginer|copil|director|coleg|prieten)(?![^\W\d_]))|[Vv]izavi de"
                        r"|[Ll]ocație|[Aa]plic(?:a|i|ă) (?:pentru|la) (?:un )?(?:job|post)|[Jj]ob(?:ul|uri|urile)?|[Mm]ișto|[Nn]asol\w*|[Ff]ain\w*"  # sarunvaloda, anglicismi
                        r"|[Îî]n conversați\w+|[Îî]n convorbire"  # LV „sarunā” → în limba vorbită
                        r"|[Rr]ețineți|[Nn]u confundați|[Ff]olosiți(?= (?:verbul|cuvântul|prepoziția))|[Nn]u uitați|[Oo]bservați"  # uzruna tu
                        r"|[Ss]ubjonctiv\w*|[Ss]ubjunctiv\w*|[Aa]ccent ascuțit"  # termini (subjuntivo — spāniski; rumāņu izteiksme = conjunctiv)
                        r"|(?:înseamnă|spune|spun|spui|știu|știi|știe|cred|crezi|crede|vreau|vrei|vrea|sper|speri|speră|zice|trebuie|pot|poți|poate), (?:că|să)"  # lieks komats
                        r"|(?:[Cc]artea|[Ff]ilmul|[Cc]asa|[Oo]mul|[Ff]emeia|[Bb]ărbatul|[Cc]uvântul|[Ll]ucrul|[Pp]ersoana|[Ff]orma) care (?:am|ai|ați|o|îl|i-am|le-am|l-am)"  # → pe care
                        r"|(?:prin|cu) (?:verbul|cuvântul|prepoziția) [a-záéíóúñ]+ (?:deschidem|umplem|prezentăm))(?![^\W\d_])"),
    # pt: portugāļu — Portugāles norma (pt-PT, AO90; Priberam; kā data/pt): „Ideia principal:” (802×) + mazais burts, „Formas:” (161×), pēdiņas «…» (iekšējās “…”), uzruna tu, vosotros → vocês, usted → 3. pers. (o senhor / a senhora). Hunspell pt_PT (LibreOffice).
    # ptv2 — neiztulkots spāņu vārds portugāļu teikumā, brazīlismi (estar + gerúndio, proklīze sākumā), enklīze aiz não/que, trūkstošas saplūšanas (em o), kails spāņu de/a/o/se pirms pieturzīmes → W.
    'pt': dict(hun=CACHE + '/pt/pt_PT', main='Ideia principal:', quotes='«»“”', letters='õÕ', ptv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]et(?:ão|ã|ãs|ões)|Letónia|Letônia)(?![^\W\d_])', strip=r'(?!)', badquotes='„"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšūžåøæßąćęłńśźżđěřůäöèìòùëïûîőűÿşţșțăĀČĒĢĪĶĻŅŠŪŽÅØÆŁŃŚŹŻĆĐÄÖÈÌÒÙËÏÛÎȘȚĂ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'as', 'o', 'os', 'de', 'da', 'das', 'do', 'dos', 'no', 'nos', 'na', 'se', 'me', 'te', 'que', 'e', 'em', 'um', 'uma', 'por', 'para', 'como', 'mas', 'nem', 'tu', 'eu', 'ele', 'ela', 'este', 'esta', 'esse', 'essa', 'isso', 'é', 'era', 'foi', 'ser', 'estar', 'ter', 'ir', 'vai', 'vamos', 'há', 'já', 'só', 'tão', 'tanto', 'todo', 'toda', 'todos', 'todas', 'nada', 'algo', 'cada', 'entre', 'sobre', 'contra', 'desde', 'até', 'forma', 'formas', 'persona', 'pessoa', 'verbo', 'plural', 'singular', 'tempo', 'lugar', 'casa', 'mesa', 'coisa', 'uso', 'caso', 'nota', 'outra', 'nome', 'pronto', 'largo', 'cerca', 'antes', 'junto', 'fora', 'final', 'geral', 'normal', 'igual', 'mal', 'bem', 'mais', 'muito', 'pouco', 'son', 'sin', 'si', 'lo', 'la', 'las', 'los', 'el', 'un', 'una', 'y', 'en', 'con'},
               badwords=r"(?<![^\W\d_])(?:(?<=[a-záàâãçéêíóôõú,] )(?:Espanhol(?:a|as)?|Espanhóis|Portugu[êe]s\w*|Ingl[êe]s\w*|Alem(?:ão|ã|ães)|Franc[êe]s\w*|Italian[oa]s?|Let(?:ão|ã|ões)"
                        r"|Segunda-feira|Terça-feira|Quarta-feira|Quinta-feira|Sexta-feira|Sábado|Domingo|Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro)"  # AO90 — mazais burts
                        r"|[Vv]ocê|[Tt]rem|[Tt]rens|[Ôô]nibus|[Cc]elular(?:es)?|[Cc]afé da manhã|[Bb]anheiro|[Gg]eladeira|[Ss]orvete|[Ss]uco|[Xx]ícara|[Aa]çougue|[Ee]sportes?|[Ee]sportiv\w+|[Ee]quipe|[Aa]luguel|[Pp]lanej\w+|[Rr]egistr(?:o|ar|ei|ou)|[Uu]suári\w+|[Dd]eletar|[Aa]eromoça|[Pp]edágio|[Tt]orcida|[Aa] gente vai|[Dd]e fato|[Oo] fato de|[Cc]ontatos?|[Ss]eção|[Ss]eções|[Pp]erguntar para|[Ll]egal!"  # brazīlismi
                        r"|[^\W\d_]*(?:ôn|ên)(?:ic|im|i[oa]|er)[^\W\d_]*"  # econômico, gênero, Antônio (pt-PT -ón-, -én-)
                        r"|[^\W\d_]*(?:acç|epç|óptim|adopt|baptiz|(?<!p)actua|(?<!f)actor|director|project[oa]|objecto|correct|exact|aspect)[^\W\d_]*|[Pp]ára(?![^\W\d_-])|[VvLlCc]êem|[Hh]ei-de|[Hh]á-de|[Dd]ia-a-dia|[Ff]im-de-semana|[Ff]ins-de-semana|[Cc]or-de-laranja"  # pirms AO90
                        r"|[Nn]a conversa|[Ee]m conversa"  # LV „sarunā” → na linguagem coloquial
                        r"|[Mm]odo subjuntivo|[Oo]bjeto (?:direto|indireto)"
                        r"|[Vv]ou a (?:[^\W\d_]+[aei]r)|[Vv]ais a (?:[^\W\d_]+[aei]r)|[Vv]ai a (?:[^\W\d_]+[aei]r)|[Vv]amos a (?:[^\W\d_]+[aei]r)|[Vv]ão a (?:[^\W\d_]+[aei]r)"  # ir a + infinitivo — hispānisms
                        r"|[Gg]ost(?:o|as|a|amos|am|ei|ou|ava) (?:o|os|as|muito o|muito a)(?= )"  # gostar DE
                        r"|[Tt]enho (?:falado|comido|visto|feito|chegado|perdido|comprado|lido|escrito) (?:hoje|ontem|já))(?![^\W\d_])"),
    # it: itāļu — standarta itāļu (Treccani, Accademia della Crusca; kā data/it): „Idea principale:” (676× pret „Idea chiave:” 126×) + mazais burts, „Forme:” (252×), pēdiņas «…» (iekšējās “…”), taisns apostrofs ', uzruna tu, usted → 3. pers. (Lei), vosotros/ustedes → voi. Hunspell it_IT (LibreOffice).
    # itv2 — neiztulkots spāņu vārds itāļu teikumā, artikuls (il/lo/l'/i/gli, un/uno/un'), trūkstošas saplūšanas (di il), palīgdarbības vārds (ha andato), credo che è, se avrei, mi piace i, la mia madre, kails spāņu a/o/e/se/la pirms pieturzīmes → W.
    'it': dict(hun=CACHE + '/it/it_IT', main='Idea principale:', quotes='«»“”', letters='', itv2=True, elis=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]etton[eia]|Lettonia)(?![^\W\d_])', strip=r'(?!)', badquotes='„"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšūžåøæßąćęłńśźżđěřůäöãõçêëïûîôâőűÿşţșțăĀČĒĢĪĶĻŅŠŪŽÅØÆŁŃŚŹŻĆĐÄÖÃÕÇÊËÏÛÎÔÂȘȚĂ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'al', 'alla', 'con', 'da', 'di', 'del', 'e', 'o', 'la', 'le', 'lo', 'un', 'una', 'uno', 'se', 'si', 'mi', 'me', 'te', 'ti', 'tu', 'ha', 'no', 'era', 'son', 'come', 'va', 'sale', 'vale', 'viene', 'tiene', 'sta', 'ama', 'amo', 'ora', 'siete', 'due', 'solo', 'sola', 'poco', 'poca', 'tanto', 'tanta', 'primo', 'prima', 'alto', 'alta', 'grande', 'verde', 'parte', 'casa', 'cosa', 'forma', 'nota', 'persona', 'problema', 'tema', 'idea', 'mano', 'madre', 'padre', 'libro', 'momento', 'uso', 'caso', 'visita', 'vista', 'lista', 'data', 'carta', 'porta', 'entra', 'sala', 'arte', 'gente', 'mare', 'sole', 'sera', 'cena', 'gusto', 'presente', 'futuro', 'imperativo', 'gerundio', 'participio', 'verbo', 'importante', 'normale', 'sentire', 'cantare', 'fine', 'mente', 'dove', 'cada', 'sino', 'contrario', 'insieme', 'lettera', 'stato', 'minuto', 'segundo', 'tipo', 'modo', 'centro', 'euro', 'litro', 'metro', 'radio', 'foto', 'auto', 'moto', 'vino', 'salsa', 'pasta', 'costa', 'resto', 'corto', 'largo', 'vaso', 'primavera', 'estate'},
               badwords=r"(?<![^\W\d_])(?:(?<=[a-zàèéìòù,] )(?:Spagnol[oaie]|Italian[oaie]|Ingles[ei]|Tedesc(?:o|a|hi|he)|Frances[ei]|Portoghes[ei]|Letton[ei]"
                        r"|Lunedì|Martedì|Mercoledì|Giovedì|Venerdì|Sabato|Domenica|Gennaio|Febbraio|Marzo|Aprile|Maggio|Giugno|Luglio|Agosto|Settembre|Ottobre|Novembre|Dicembre)"  # mazais burts
                        r"|[^\W\d_]*(?:[Pp]erch|[Pp]oich|finch|bench|affinch|cosicch|giacch|sicch|anzich|purch|nonch|fuorch)(?:è|e')|[Nn]è|[Ss]è|[Vv]entitrè|[Tt]rentatrè|é(?= [a-z]{2})|[Cc]ioé|[Cc]aff[é]|[Tt]é|[Pp]iú|[Gg]iá|[Cc]osí|[Ll]unedí|[Cc]ittá|[Pp]uó|[Ss]ará"  # akcenta virziens
                        r"|[Qq]ual'è|[Uu]n pò|[Pp]ò|[Ss]ù(?! per)|[Qq]uì|[Qq]uà|[Ff]à|[Ss]tà|[Ss]ò|[Nn]ò|[Dd]accordo|[Aa]pposto|[Pp]ropio|[Pp]ropiament\w*|[Ss]cenza|[Cc]oscenza|[Ee]ccezzional\w*|[Uu]n'(?:altro|amico|uomo|ora fa è|attimo|anno|esempio|errore|idiota|albero|articolo|aggettivo|avverbio|infinito|oggetto)"
                        r"|[Mm]a però|[Aa] me mi|[Aa] te ti|[Pp]iù meglio|[Pp]iù migliore|[Pp]iù peggio|[Mm]olto (?:ottimo|bellissimo)"
                        r"|[Nn]ella conversazione|[Ii]n conversazione|[Nn]el dialogo|[Nn]elle conversazioni"  # LV „sarunā” → nella lingua parlata
                        r"|[Ss]oggiuntiv\w*|[Mm]odo subjuntivo|[Oo]ggetto diretto|[Oo]ggetto indiretto|[Aa]ccento acuto|[Vv]erbo reflessivo"
                        r"|(?:[Hh]o|[Hh]ai|[Hh]a|[Aa]bbiamo|[Aa]vete|[Hh]anno|[Aa]veva|[Aa]vevo) (?:andat|venut|arrivat|partit|tornat|uscit|entrat|nat|mort|divent(?:at)|rimast|stat|cadut|successo|piaciut|costat|riuscit|sembrat|salit[oaie] (?:a|in|sul)|scappat)[oaie]?"  # → essere
                        r"|[Ss]e (?:avrei|avresti|avrebbe|avremmo|sarei|saresti|sarebbe|potrei|potresti|potrebbe|vorrei|farei|andrei|dovrei)(?! dovuto| potuto)"  # → se avessi
                        r"|(?:[Cc]redo|[Pp]enso|[Ss]pero|[Vv]oglio|[Tt]emo|[Dd]ubito|[Vv]orrei|[Pp]refer(?:isco|irei)|[Pp]are|[Ss]embra|[Pp]rima|[Ss]enza) che (?:[^\W\d_]+ ){0,2}(?:è|ha|sono|hanno|sei|hai|viene|vieni|puoi|può|deve|devi|abbiamo|siamo)(?= [^\W\d_]+)"  # → congiuntivo
                        r"|(?:[Bb]enché|[Ss]ebbene|[Aa]ffinché|[Pp]urché) (?:[^\W\d_]+ ){0,2}(?:è|ha|sono|hanno|sei|hai|viene|vieni|puoi|può|deve|devi|abbiamo|siamo)(?= [^\W\d_]+)"
                        r"|[Mm]i piace (?:i|gli|le|molto i|molto le)|[Tt]i piace (?:i|gli|le)|[Gg]li piace (?:i|gli|le)|[Cc]'è (?:molti|molte|due|tre|quattro|dei|degli|delle|alcuni|alcune|tanti|tante|pochi|poche)"
                        r"|[Ll]a gente (?:sono|hanno|dicono|pensano|vogliono|parlano|vanno)"
                        r"|(?:[Pp]ens(?:o|i|a|iamo|ate|ano|are|ando|ava|avo)) in(?= (?:te|me|lui|lei|voi|noi|mia|mio|un|una))|[Ss]ogn(?:o|i|a|are|ato|ando|avo|ava) con|[Dd]ipend(?:e|ono|eva|erà) di"  # rekcija — hispānismi
                        r"|[Ff]a (?:due|tre|molti|un) ann[io] che|[Dd]entro di (?:un|una|due|tre|poco)"
                        r"|[Ll]a (?:mia|tua|sua|nostra|vostra) (?:madre|sorella|nonna|moglie|figlia|zia|cugina|nipote|suocera)(?=[.,;:!?)»]|$| (?:è|ha|non|si|mi|ti|e|abita|vive|lavora|viene|sta|va|fa|dice|parla))"
                        r"|[Ii]l (?:mio|tuo|suo|nostro|vostro) (?:padre|fratello|nonno|marito|figlio|zio|cugino|nipote|suocero)(?=[.,;:!?)»]|$| (?:è|ha|non|si|mi|ti|e|abita|vive|lavora|viene|sta|va|fa|dice|parla)))(?![^\W\d_])"),
    # fr: franču — Francijas norma (Académie, TLFi/CNRTL, Larousse; kā data/fr): „Idée principale :” (802×) + mazais burts, „Formes :” (252×), pēdiņas « … » ar parastu atstarpi (iekšējās “…”), atstarpe pirms : ; ? !, taisns apostrofs ',
    # uzruna tu, usted / ustedes / vosotros → vous, tradicionālā ortogrāfija (connaître, août, événement), œ. Hunspell fr (LibreOffice zars libreoffice-25-8, fr_FR/fr.{dic,aff} → fr/fr_FR; master zarā faila vairs nav).
    # frv2 — claude_threads/fin_fr/fr_rules.py: neiztulkots spāņu vārds, elīzija (le eau, l'haricot), saplūšana (de le), pieturzīmju atstarpes, être/avoir, si + conditionnel, bien que + indicatif, vais à manger, uzruna vous, kails spāņu de/se/que/la → W.
    'fr': dict(hun=CACHE + '/fr/fr_FR', main='Idée principale :', quotes='«»“”', letters='', frv2=True, elis=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]etton(?:ne|nes|s)?|Lettonie)(?![^\W\d_])', strip=r'(?:le|la|les|un|une)', badquotes='„"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšūžåøßąćęłńśźżđěřůäöãõìòőűşţșțăĀČĒĢĪĶĻŅŠŪŽÅØŁŃŚŹŻĆĐÄÖÃÕÌÒȘȚĂ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'as', 'y', 'en', 'de', 'des', 'du', 'que', 'qui', 'si', 'se', 'me', 'te', 'la', 'le', 'les', 'un', 'tu', 'es', 'son', 'ni', 'on', 'nos', 'ce', 'par', 'sur', 'pour', 'sans', 'entre', 'contre', 'plus', 'tes', 'ses', 'mes', 'va', 'vas', 'sale', 'tarde', 'grande', 'mal', 'plan', 'sol', 'pan', 'dos', 'animal', 'total', 'final', 'normal', 'radio', 'piano', 'moto', 'taxi', 'libre', 'simple', 'triste', 'grave', 'noble', 'double', 'possible', 'horrible', 'terrible', 'venir', 'partir', 'sentir', 'servir', 'dormir', 'table', 'base', 'gratis', 'menu', 'coma', 'social', 'local', 'capital', 'original', 'principal', 'sensible', 'responsable', 'probable', 'culture', 'nature', 'port', 'lit', 'ton', 'ta', 'ma', 'sa', 'lui', 'ici', 'bien', 'rien', 'mois', 'tous', 'tout', 'ont', 'est', 'et', 'ou', 'il', 'ils', 'elle', 'nous', 'vous', 'singular', 'plural', 'verbo'},
               badwords=r"(?!)"),  # nevēlamās formas — fr_rules.BAD
    # sq: albāņu — standarta shqip (Drejtshkrimi 1973, FGJSH; kā data/sq): „Ideja kryesore:” (802×) + mazais burts, „Format:” (161×), pēdiņas „…“ (iekšējās «…»), domuzīme skaidrojumos „—”, taisns apostrofs ' (s'kam, ç'është, t'i),
    # uzruna ti, usted / ustedes / vosotros → ju (mazais burts) + 2. pers. daudzsk. Hunspell sq_AL (LibreOffice sq_AL/sq_AL.{dic,aff}). Formas/nozīmes: fjalorthi.com, claude_threads/sq_fj.py (fjale.al).
    # sqv2 — claude_threads/fin_sq/sq_rules.py: albāņu galotne pie spāņu vārda → E; neiztulkots spāņu vārds, të + īstenības izteiksme, të nuk, nyja (dzimte, trūkst), locījums aiz prievārda, pulksteņa/gadu hispānismi, uzruna ju, kails spāņu por/para/se/si, termini, pēdiņas → W.
    'sq': dict(hun=CACHE + '/sq/sq_AL', main='Ideja kryesore:', quotes='„“«»', letters='', sqv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]etonisht\w*|[Ll]etonez\w*|Letoni(?:në|së)?)(?![^\W\d_])', strip=r'(?:i|e|të|së)', badquotes='”"‘’‚‹›', main_lower=True, script='lat',
               foreign='āčēģīķļņšūžåøæßąćęłńśźżđěřůäöãõìòèàùïîôâêûőűÿşţșțăĀČĒĢĪĶĻŅŠŪŽÅØÆŁŃŚŹŻĆĐÄÖÃÕÌÒÈÀÙÏÎÔÂÊÛȘȚĂ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'e', 'i', 'o', 'u', 'y', 'me', 'te', 'ti', 'tu', 'se', 'si', 'mi', 'la', 'le', 'de', 'del', 'do', 'di', 'un', 'por', 'para', 'as', 'ha', 'he', 'mal', 'mar', 'mas', 'ora', 'hora', 'era', 'ama', 'va', 'ven', 've', 'ajo', 'ata', 'ato', 'sapo', 'mira', 'mire', 'mora', 'gota', 'copa', 'bota', 'nata', 'pata', 'rosa', 'pena', 'pare', 'fama', 'dele', 'vale', 'bien', 'nota', 'lista', 'festa', 'zona', 'persona', 'firma', 'fruta', 'data', 'vida', 'vela', 'radio', 'hotel', 'bar', 'film', 'tren', 'sport', 'euro', 'test', 'foto', 'video', 'temperatura', 'oferta', 'opera', 'porta', 'tableta', 'revista', 'ton', 'gris', 'litar', 'veto', 'vete', 'paga', 'vote', 'solo', 'gente', 'pasta', 'tres', 'ese', 'fin', 'plan', 'pro', 'pan', 'sal'},
               badwords=r"(?!)"),  # nevēlamās formas — sq_rules.BAD
    # lb: luksemburgiešu (LOD.lu — claude_threads/lod.py; 2019. g. ortogrāfija; kā data/lb): „Haaptiddi:” (802×) + mazais burts (lietvārdam lielais), „Formen:” (258×), pēdiņas „…“ (iekšējās ‚…‘), taisns apostrofs ',
    # uzruna du, usted / ustedes → Dir, vosotros → dir. Hunspell lb_LU — LibreOffice repo nav; wooorm/dictionaries dictionaries/lb/index.{dic,aff} → lb/lb_LU. ä ö ü ir DE_LETTERS sarakstā → letters (ß nav).
    # lbv2 — claude_threads/fin_lb/lb_rules.py: vācu vārds (+ vācu Hunspell, ja ir), neiztulkots spāņu vārds, n-likums, darbības vārda vieta, hunn/sinn, méi … als, personvārda artikuls, uzruna, kails spāņu a/de/en/se/no → W.
    'lb': dict(hun=CACHE + '/lb/lb_LU', main='Haaptiddi:', quotes='„“‚‘', letters='äöüÄÖÜ', lbv2=True,
               lvname=r'(?<![^\W\d_])(?:[Ll]ettesch\w*|Lettland|Lett(?:en?|in|innen))(?![^\W\d_])', strip=r"(?:d'|den|de|dat|en|e|eng|sech)", badquotes='”"«»‹›', main_lower=False, script='lat',
               foreign='āčēģīķļņšūžåøæąćęłńśźżđěřůãõìòőűşţșțăĀČĒĢĪĶĻŅŠŪŽÅØÆŁŃŚŹŻĆĐÃÕÌÒȘȚĂ', blue_ref=('en', 'de', 'hu'),
               blue_e={'a', 'de', 'en', 'un', 'es', 'no', 'se', 'si', 'mi', 'lo', 'al', 'da', 'di', 'do', 'ni', 'o', 'u', 'e', 'y', 'ha', 'has', 'su', 'dos', 'ir', 'pan', 'dar', 'sol', 'vas', 'dame', 'uno', 'lee', 'uso', 'gas', 'ven', 'des', 'in', 'por', 'par', 'late', 'gen', 'este',
                       'hotel', 'bar', 'foto', 'radio', 'metro', 'piano', 'kilo', 'taxi', 'plan', 'gratis', 'auto', 'moto', 'euro', 'café', 'pizza', 'club', 'internet', 'final', 'normal', 'total', 'social', 'genial', 'rival', 'legal', 'digital', 'original', 'fatal', 'personal', 'general', 'material', 'animal', 'tribunal', 'virus', 'motor', 'humor', 'festival', 'iris', 'base', 'liga', 'drama', 'dosis', 'trauma', 'diabetes', 'solar', 'bloc', 'cola', 'jersey', 'web', 'mantel', 'firma', 'examen', 'parte', 'causa', 'pastel', 'mango', 'aroma', 'agenda', 'camping', 'elegante', 'presente', 'urgente'},
               badwords=r"(?!)"),  # nevēlamās formas — lb_rules.BAD
}
# sr ijek: vārdi ar ije/je, kuriem ekavisks atvasinājums sakrīt ar citu vārdu (nav ijekavica)
IJEK_OK = {'nije', 'dobije', 'pije', 'bije', 'pobije', 'ubije', 'šije', 'krije', 'otkrije', 'pokrije', 'sakrije', 'umije',
           'vije', 'razvije', 'linije', 'objekat', 'subjekat', 'projekat', 'objekti', 'subjekti', 'projekti',
           'injekcija', 'trajekt', 'oružje', 'ptičje', 'popijete', 'piješ', 'dijeti', 'dijeta', 'dijetu'}
IJEK = re.compile(r'(?<=[bcčćdđfghklmnprsštvzž])(?:ije|je)')


# spāņu vārdi, ko it_IT Hunspell arī pieņem (reti/cita nozīme), bet itāļu piemēra tulkojumā gandrīz noteikti ir spāņu
IT_ES_ONLY = {'pero', 'y', 'el', 'los', 'las', 'es', 'de', 'en', 'un poco', 'nada', 'todo', 'todos', 'muy', 'que', 'por', 'para', 'hay', 'este', 'esta', 'esto', 'donde', 'cuando', 'como', 'mas', 'son', 'ser', 'estar'}


def ijek_words(t, SP):
    """sr: vārdi ar ije/je pēc līdzskaņa, kuru ekavisks variants (ije/je → e) arī ir vārds — iespējama ijekavica"""
    out = []
    for w in toks(t):
        lw = w.lower()
        if lw in IJEK_OK or lw.startswith(('lj', 'nj')) and lw.count('je') == 1 and 'ije' not in lw:
            continue
        for m in IJEK.finditer(lw):
            if m.group() == 'je' and lw[m.start() - 1] in 'ln' and (m.start() < 2 or lw[m.start() - 2] != lw[m.start() - 1]):
                continue  # lj/nj + e — nav ijekavica (polje, znanje)
            if m.group() == 'ije' and m.end() == len(lw):
                continue  # -ije beigās: kasnije, ranije, partije (komparatīvs, ģen. -ija)
            e = lw[:m.start()] + 'e' + lw[m.end():]
            if len(e) > 2 and SP(e):
                out.append(w); break
    return out
CYR = re.compile('[\u0400-\u04FF]'); LAT = re.compile('[A-Za-z\u00C0-\u024F]')
GRK = re.compile('[\u0370-\u03FF\u1F00-\u1FFF]')
POLY = re.compile('[\u1F00-\u1FFF\u0313\u0314\u0342\u0345]')  # politoniskās zīmes (monotoniskajā ortogrāfijā nav)
SCRIPT_RE = {'cyr': CYR, 'grk': GRK}
GR_LETTERS = {'ch', 'll', 'rr', 'qu', 'gu', 'gü', 'zc', 'ie', 'ue', 'ui', 'ei', 'ai', 'oi', 'ia', 'io', 'ña', 'ño', 'hi', 'ho', 'ge', 'gi', 'ce', 'ci', 'ca', 'co', 'cu', 'ga', 'go', 'ja', 'je', 'ji', 'jo', 'ju', 'ya', 'ye', 'yo-', 'au', 'eu', 'güe', 'güi', 'gue', 'gui', 'qui'}  # burti/zilbes (gr W prievārds + spāņu vārds)

WORD = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")
LV_LETTERS = set('āčēģīķļņšūžĀČĒĢĪĶĻŅŠŪŽ')
DE_LETTERS = set('äößÄÖ')
LV_WORDS = {'un', 'ir', 'nav', 'arī', 'kas', 'vai', 'bet', 'tikai', 'nozīmē', 'piemēram', 'lai', 'jo', 'ar', 'uz',
            'kā', 'tā', 'ja', 'pēc', 'no', 'par', 'to', 'šis', 'tas', 'viņš', 'viņa', 'mēs', 'jūs', 'kad', 'kur'}
LV_MENTION = re.compile(r'latvie|vācu|vāciski|angļu|angliski|Latvij', re.I)
SECTIONS = (('explanation', None), ('examples', 5), ('comparison', 3), ('tip', 2), ('important', 2))


class _Voikko:
    """fi: Voikko (apt install libvoikko1 voikko-fi python3-libvoikko) — LibreOffice somu Hunspell nav.
    Defises salikteni (ser-verbi, indefinido-aikamuoto): der, ja pēdējā daļa ir somu vārds."""
    def __init__(self, lang):
        import libvoikko
        self.v = libvoikko.Voikko(lang)
    def lookup(self, w):
        if self.v.spell(w): return True
        p = [x for x in w.split('-') if x]
        return len(p) > 1 and bool(self.v.spell(p[-1]))


class _Bin:
    """is: BÍN (pip install islenska; bez tīkla) + Hunspell is_IS. Vārds der, ja forma ir BÍN, to pieņem Hunspell vai BÍN saliktenis ar daļām ≥ 3 burti."""
    def __init__(self, path):
        from islenska import Bin
        from spylls.hunspell import Dictionary
        self.b = Bin(); self.h = Dictionary.from_files(path)
    def lookup(self, w):
        _, m = self.b.lookup(w)
        if any('-' not in x.ord for x in m) or self.h.lookup(w): return True
        return any(all(len(q) > 2 for q in x.bmynd.split('-')) and x.bmynd.count('-') <= 2 for x in m)


class _Vm:
    """et: Vabamorf (pip install estnltk; bez tīkla). Pieņem arī jebkuru pareizi darinātu salikteni — tos gala skenē fin_et/tokscan_et.py (Sõnaveeb)."""
    def lookup(self, w):
        return et_ord().spell(w)


class _Huo:
    """hu: hunspell hu_HU no čaulas (apt install hunspell; LibreOffice hu_HU) — spylls ar hu_HU avarē. Vārdus ielādē partijās (preload)."""
    def __init__(self):
        try:
            import hunspell; d = os.environ.get('HU_DIC', '/home/claude/cache/hu')  # pip install chunspell
            self.h = hunspell.Hunspell('hu_HU', hunspell_data_dir=d) if os.path.exists(d + '/hu_HU.dic') else None
        except ImportError:
            self.h = None

    def lookup(self, w):
        return self.h.spell(w) if self.h else hu_ord().spell(w)


def hu_ord():
    try:
        import hu_ord as M
    except ImportError:
        sys.path.insert(0, os.path.join(HERE, 'claude_threads')); import hu_ord as M
    return M


def et_ord():
    try:
        import et_ord as M
    except ImportError:
        sys.path.insert(0, os.path.join(HERE, 'claude_threads')); import et_ord as M
    return M


def load_dict(path):
    if path.startswith('vm:'):
        return _Vm()
    if path.startswith('huo:'):
        return _Huo()
    if path.startswith('bin:'):
        return _Bin(path.split(':', 1)[1])
    if path.startswith('voikko:'):
        return _Voikko(path.split(':', 1)[1])
    from spylls.hunspell import Dictionary
    return Dictionary.from_files(path)


class _Multi:
    def __init__(self, Ds): self.Ds = Ds
    def lookup(self, w): return any(D.lookup(w) for D in self.Ds)


IT_ELIS = {'l', 'un', 'd', 'c', 's', 'm', 't', 'v', 'n', 'dell', 'all', 'dall', 'nell', 'sull', 'coll', 'quell', 'quest', 'dov', 'com', 'cos', 'anch', 'sant', 'bell', 'mezz', 'tutt',
           'nient', 'qualcos', 'quand', 'qualcun', 'nessun', 'ciascun', 'grand', 'senz', 'altr', 'quant', 'ognun', 'null', 'buon', 'neanch', 'quattr', 'quarant', 'cinquant', 'vent', 'trent', 'sessant', 'settant', 'ottant', 'novant', 'cent', 'pover'}


FR_ELIS = {'l', 'd', 'j', 'm', 't', 's', 'n', 'c', 'qu', 'jusqu', 'lorsqu', 'puisqu', 'quoiqu', 'quelqu', 'presqu', 'entr'}


def fr_rules():
    p = os.path.join(HERE, 'claude_threads', 'fin_fr')
    if p not in sys.path: sys.path.insert(0, p)
    import fr_rules as M
    return M


def sq_rules():
    p = os.path.join(HERE, 'claude_threads', 'fin_sq')
    if p not in sys.path: sys.path.insert(0, p)
    import sq_rules as M
    return M


def lb_rules():
    p = os.path.join(HERE, 'claude_threads', 'fin_lb')
    if p not in sys.path: sys.path.insert(0, p)
    import lb_rules as M
    return M


_LB_DE = []
def lb_de():
    """lb: vācu Hunspell (vācu vārds luksemburgiešu tekstā → W); ja $HUNSPELL_CACHE/de nav, pārbaudi izlaiž"""
    if not _LB_DE:
        p = LANG['de']['hun']
        if not os.path.exists(p + '.dic'): print(f'! {p}.dic nav — vācu vārdu pārbaude izlaista')
        _LB_DE.append(Spell(p) if os.path.exists(p + '.dic') else None)
    return _LB_DE[0]


class Spell:
    def __init__(self, path, ok=(), cyr=False):
        self.cyr = cyr if hasattr(cyr, 'search') else (CYR if cyr else None)  # kirilicas/grieķu valodai vārds bez kirilicas nav mērķvalodas vārds (uk_UA spylls pieņem jebkuru latīņu vārdu)
        try:  # vairākas vārdnīcas ar „|” (bs: bs_BA|hr_HR) — vārds der, ja to pieņem kāda no tām
            Ds = [load_dict(x) for x in path.split('|')]
            self.D = Ds[0] if len(Ds) == 1 else _Multi(Ds)
        except Exception as e:  # noqa — bez Hunspell pārējās pārbaudes tik un tā notiek
            print(f'! Hunspell {path} nav pieejams ({e}) — Hunspell pārbaude izlaista')
            self.D = None
        self.ok = set(ok)
        self.cache = {}

    def __call__(self, w):
        if w in self.ok or w.lower() in self.ok:
            return True
        if self.D is None:
            return True
        if self.cyr and not self.cyr.search(w):
            return False
        if (E := getattr(self, 'elis', False)) and "'" in w and not (E is FR_ELIS and self.D.lookup(w)):  # it, fr: elīzija (l'acqua, un'amica; l'eau, qu'il) — abas daļas
            a, b = w.split("'", 1)
            return a.lower() in E and self(b)
        if w not in self.cache:
            D = self.D
            r = bool(D.lookup(w) or D.lookup(w.lower()) or D.lookup(w.capitalize()))
            if not r and '-' in w:
                r = all(D.lookup(x) or D.lookup(x.lower()) for x in w.split('-') if x)
            if not r and getattr(self, 'circ', False) and re.search('[âîûÂÎÛ]', w):  # tr: TDK cirkumflekss (hâlâ, dâhil, resmî)
                w2 = w.translate(str.maketrans('âîûÂÎÛ', 'aiuAIU'))
                r = bool(D.lookup(w2) or D.lookup(w2.lower()))
            if not r and ("'" in w or '’' in w):
                base = re.split(r"['’]", w)[0]
                r = bool(base) and bool(D.lookup(base) or D.lookup(base.lower()))
            self.cache[w] = r
        return self.cache[w]


def toks(t):
    return WORD.findall(t or '')


def nwhole(text, term):
    return len(re.findall(r'(?<![^\W\d_])' + re.escape(term) + r'(?![^\W\d_])', text or ''))


def whole(text, term):
    return re.search(r'(?<![^\W\d_])' + re.escape(term) + r'(?![^\W\d_])', text) is not None


def es_part(ex):
    """„ES teikums. – LV teikums.” → (ES, LV)"""
    p = ex.split(' – ', 1)
    return (p[0], p[1]) if len(p) == 2 else (ex, '')


def texts(c):
    """(ceļš, LV/ mērķvalodas teksts) visiem tulkojamajiem laukiem"""
    out = [('translation', c.get('translation', ''))]
    for i, t in enumerate(c.get('explanation', [])): out.append((f'explanation[{i}]', t))
    for i, e in enumerate(c.get('examples', [])): out.append((f'examples[{i}].lv', e.get('lv', '')))
    for i, x in enumerate(c.get('comparison', [])):
        out.append((f'comparison[{i}].meaning', x.get('meaning', '')))
        out.append((f'comparison[{i}].example', es_part(x.get('example', ''))[1]))
    for i, t in enumerate(c.get('tip', [])): out.append((f'tip[{i}]', t))
    for i, t in enumerate(c.get('important', [])): out.append((f'important[{i}]', t))
    return out


def spanish_tokens(c):
    s = set()
    for t in [c['es'], *c.get('forms', []), *[e['es'] for e in c['examples']],
              *[x['word'] for x in c['comparison']], *[es_part(x['example'])[0] for x in c['comparison']]]:
        s |= {w.lower() for w in toks(t)}
    return s


def glosses(l):
    by_id, by_es = {}, {}
    p = os.path.join(ROOT, 'lang', l, 'vardi.tsv')
    if not os.path.exists(p): return by_id, by_es
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        by_id[r['id']] = r['glosa']; by_es.setdefault(r['es'], r['glosa'])
    return by_id, by_es


def norm_alts(s, strip=r'(to|a|an|the)'):
    s = re.sub(r'\(.*?\)', ' ', s.lower().replace("'", '’').replace('ё', 'е'))
    out = set()
    for a in re.split(r'[•;,/]', s):
        a = re.sub(r'^\s*' + strip + r'\s+', '', a.strip()).strip(' .!?')
        if a: out.add(a)
    return out


def nblue(text, term):
    """lb: cik vietas zilais iekrāso — ui.js mazo sākumburtu salīdzina arī ar lielo (zilais „hotel” iekrāso arī LB lietvārdu „Hotel”)"""
    cap = term[:1].upper() + term[1:]
    return nwhole(text, term) + (nwhole(text, cap) if cap != term else 0)


_REF = {}
def blue_ref_n(l, cfg, cid, where, term, dflt):
    """cik reižu spāņu vārds tiešām ir tekstā — mazākais skaits atsauces valodu kartītēs (LV „ir/tu/par” ir arī LV vārdi)"""
    m = re.search(r'(explanation|tip|important)\[(\d+)\]', where)
    if not m or ((cfg.get('ptv2') or cfg.get('itv2') or cfg.get('frv2') or cfg.get('sqv2') or cfg.get('lbv2')) and term[:1].isupper()): return dflt  # pt: „Ser —” teikuma sākumā ir spāņu vārds kā LV
    if not _REF:
        import glob
        for r in cfg['blue_ref']:
            for f in glob.glob(os.path.join(ROOT, 'cards', r, 'k-*.json')):
                for c in json.load(open(f, encoding='utf-8')): _REF.setdefault(c['id'], []).append(c)
    v = [(nblue if cfg.get('lbv2') else nwhole)(c[m.group(1)][int(m.group(2))], term) for c in _REF.get(cid, [])]
    if cfg.get('lbv2') and v: v.append(dflt)
    return min(v) if v else dflt


def check_file(l, path, cfg, SP, ES, G, report):
    globals()['ES'] = ES
    lvpath = os.path.join(ROOT, 'cards', 'lv', os.path.basename(path))
    lvc = json.load(open(lvpath, encoding='utf-8'))
    try:
        tc = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        report('E', path, '-', f'JSON nelasāms: {e}'); return []
    if [c.get('id') for c in tc] != [c['id'] for c in lvc]:
        report('E', path, '-', f'id saraksts/secība nesakrīt ar LV ({len(tc)} pret {len(lvc)})')
    lvmap = {c['id']: c for c in lvc}
    gid, ges = G
    if cfg.get('huv2'):  # hunspell vienā izsaukumā visam failam
        W0 = {w for c in tc for w in toks(json.dumps(c, ensure_ascii=False))}; hu_ord().preload(W0 | {w.lower() for w in W0} | {w.capitalize() for w in W0} | {x for w in W0 if '-' in w for x in w.split('-') if x})
    for c in tc:
        cid = c.get('id'); L = lvmap.get(cid)
        if not L:
            report('E', path, cid, 'nav LV kartītes'); continue
        R = lambda kind, msg: report(kind, path, cid, msg)
        # 1. struktūra un spāņu lauki
        want = set(L) - {'check'} | {'sectionAccents'}
        if set(c) != want:
            R('E', f'lauki: trūkst {sorted(want - set(c))}, lieki {sorted(set(c) - want)}')
        for k in ('id', 'level', 'de', 'es', 'type', 'forms'):
            if c.get(k) != L.get(k): R('E', f'{k} mainīts: {c.get(k)!r} ≠ {L.get(k)!r}')
        ok = True
        for k, _ in SECTIONS:
            if not isinstance(c.get(k), list) or len(c[k]) != len(L[k]):
                R('E', f'{k}: {len(c.get(k) or [])} ≠ LV {len(L[k])}'); ok = False
        if not ok: continue
        for i, (e, le) in enumerate(zip(c['examples'], L['examples'])):
            if set(e) != {'es', 'lv'}: R('E', f'examples[{i}] atslēgas {sorted(e)} (jābūt es, lv)')
            if e.get('es') != le['es']: R('E', f'examples[{i}].es mainīts: {e.get("es")!r}')
        for i, (x, lx) in enumerate(zip(c['comparison'], L['comparison'])):
            if set(x) != {'word', 'meaning', 'example'}: R('E', f'comparison[{i}] atslēgas {sorted(x)}')
            if x.get('word') != lx['word']:
                # atļauts tulkot tikai LV daļas (iekavās vai LV termins, piem. „volver a + infinitīvs”)
                sw = lambda w: [t for t in toks(re.sub(r'\(.*?\)', ' ', w)) if ES(t) and t.lower() not in ('infinitivo', 'infinito') and not re.search('[āčēģīķļņšūž]', t.lower())]
                if sw(x.get('word', '')) != sw(lx['word']) or not re.search(r'[\(āčēģīķļņšūž]', lx['word'], re.I):
                    R('E', f'comparison[{i}].word mainīts: {x.get("word")!r}')
            if x.get('example', '').count(' – ') != 1: R('E', f'comparison[{i}].example: jābūt vienai „ – ”')
            if es_part(x.get('example', ''))[0] != es_part(lx['example'])[0]:
                R('E', f'comparison[{i}].example ES daļa mainīta: {es_part(x.get("example", ""))[0]!r}')
        if not c['explanation'][0].startswith(cfg['main']):
            R('E', f'explanation[0] nesākas ar „{cfg["main"]}”')
        elif cfg.get('main_lower') and re.match(r'\s*[^\W\d_]', c['explanation'][0][len(cfg['main']):]) \
                and c['explanation'][0][len(cfg['main']):].lstrip()[:1].isupper():
            R('W', f'explanation[0]: pēc „{cfg["main"]}” lielais burts (jābūt mazajam, ja nav īpašvārds)')
        if cfg.get('lbv2') and (m0 := re.match(r"\s*([^\W\d_]+)", c['explanation'][0][len(cfg['main']):])) and m0.group(1)[:1].isupper() and (SP(m0.group(1).lower()) or m0.group(1).lower() in spanish_tokens(c)):  # lb: lietvārdam un īpašvārdam lielais ir pareizi
            R('W', f'explanation[0]: pēc „{cfg["main"]}” lielais burts (jābūt mazajam, ja nav lietvārds/īpašvārds): {m0.group(1)}')
        if cfg.get('agglut'):  # tr: pēc „Temel anlam:” turku vārds — lielais burts (TDK), spāņu vārds — kā LV
            m0 = re.match(r'\s*([^\W\d_]+)', c['explanation'][0][len(cfg['main']):])
            if m0 and m0.group(1)[:1].islower() and m0.group(1).lower() not in spanish_tokens(c) and not ES(m0.group(1)):
                R('W', f'explanation[0]: pēc „{cfg["main"]}” turku vārds ar mazo burtu (TDK — lielais): {m0.group(1)}')
        # 2. teksti
        S = spanish_tokens(c)
        T = dict(texts(c)); LT = dict(texts(L))
        seen = Counter(v.strip() for k, v in T.items() if len(v) > 20)
        for k, v in seen.items():
            if v2 := [x for x in T if T[x].strip() == k] if v > 1 else None:
                if len({LT[x] for x in v2}) > 1: R('W', f'atkārtots teksts {v2}: {k[:60]}')
        if LV_MENTION.search(' '.join(LT.values())):
            R('W', 'LV oriģināls piemin latviešu/vācu/angļu valodu — pārbaudīt pielāgojumu')
        for k, t in T.items():
            lt = LT.get(k, '')
            if not t.strip(): R('E', f'{k}: tukšs'); continue
            if t == lt and toks(lt) and any(w.lower() not in S for w in toks(lt)) \
                    and not ((cfg.get('rov2') or cfg.get('ptv2') or cfg.get('itv2') or cfg.get('frv2') or cfg.get('sqv2') or cfg.get('lbv2')) and all(w.lower() in S or ES(w) for w in toks(lt))) \
                    and not all(SP(w) for w in toks(t)):  # pl „astma” = LV „astma”
                R('E', f'{k}: netulkots (= LV): {t[:70]}')
            bad_l = {ch for ch in t if (ch in LV_LETTERS or ch in DE_LETTERS) and ch not in cfg['letters']}
            if bad_l: R('E', f'{k}: LV/DE burti {"".join(sorted(bad_l))}: {t[:70]}')
            lvs = [w for w in toks(t) if w.lower() in LV_WORDS and w.lower() not in S and not SP(w) and not ES(w)]
            if lvs: R('E', f'{k}: LV vārdi {lvs}')
            if '„' in t and '„' not in cfg['quotes']: R('W', f'{k}: pēdiņas „ (jābūt {cfg["quotes"]})')
            if bq := sorted({ch for ch in t if ch in cfg.get('badquotes', '')}):
                R('W', f'{k}: pēdiņas {"".join(bq)} (jābūt {cfg["quotes"]})')
            if cfg.get('script') in SCRIPT_RE:
                NAT = SCRIPT_RE[cfg['script']]
                mix = [w for w in toks(t) if NAT.search(w) and LAT.search(w)]
                if mix: R('E', f'{k}: jaukti {cfg["script"]} un latīņu burti vienā vārdā {mix}')
                if toks(t) and not NAT.search(t) and any(w.lower() not in S and not ES(w) for w in toks(lt)):
                    R('E', f'{k}: nav neviena {cfg["script"]} burta — netulkots? {t[:70]}')
                lat = [w for w in toks(t) if LAT.search(w) and not NAT.search(w) and w.lower() not in S
                       and not ES(w) and w not in SP.ok and w.lower() not in SP.ok
                       and not re.search(r'-' + re.escape(w) + r'\b', t)  # -ito, -mente (piedēkļi)
                       and w not in set(toks(lt))]  # burtiski no LV (mijas ie/ue/zc, kļūdainās formas, zilbes)
                if lat: R('W', f'{k}: latīņu burtiem, bet nav spāņu vārds {lat}')
            if cfg.get('script') == 'grk':
                if CYR.search(t): R('E', f'{k}: kirilicas burti grieķu tekstā {[w for w in toks(t) if CYR.search(w)]}')
                if POLY.search(t): R('E', f'{k}: politoniskās zīmes (jābūt monotoniskajai ortogrāfijai) {[w for w in toks(t) if POLY.search(w)]}')
                if bs := [w for w in toks(t) if re.search('ς(?=[\u0370-\u03FF])', w)]: R('E', f'{k}: ς vārda vidū {bs}')
                if bs := [w for w in toks(t) if GRK.search(w) and len(w) > 1 and w.endswith('σ')]: R('W', f'{k}: σ vārda beigās (ς?) {bs}')
                for m in re.finditer(r'(?<![^\W\d_])(?:σε|σ’|με|για|από|απ’|χωρίς|μετά|πριν|ως|προς|κατά|αντί|μέχρι|σαν|εκτός)\s+[«“]?([A-Za-zÁÉÍÓÚÜÑáéíóúüñ][^\s,.;:»”)]*)', t, flags=re.I):
                    if len(m.group(1)) > 1 and m.group(1).lower() not in GR_LETTERS and not re.search(r'-\W*$|/', m.group(1)):
                        R('W', f'{k}: grieķu prievārds tieši pirms spāņu vārda (vajag artikulu/vārdu: „με το …”, „με την πρόθεση …”): …{t[max(0, m.start() - 20):m.end() + 15]}…')
                if re.search('[\u0370-\u03FF\u1F00-\u1FFF][»”)]?\\?', t): R('W', f'{k}: grieķu jautājuma zīme ir „;”, ne „?”: {t[:70]}')
            if cfg.get('script') == 'lat' and CYR.search(t):
                R('E', f'{k}: kirilicas burti latīņu rakstības valodā {[w for w in toks(t) if CYR.search(w)]}')
            if cfg.get('foreign') and cfg.get('script') != 'grk':
                fw = [w for w in toks(t) if set(w) & set(cfg['foreign']) and not ES(w)]
                if fw: R('E', f'{k}: citas valodas burti ({cfg["foreign"]}) {fw}')
            if cfg.get('apos'):
                ba = re.findall(r"[\u0400-\u04FF]['\u02BC][\u0400-\u04FF]", t)
                if ba: R('W', f'{k}: apostrofs jābūt {cfg["apos"]} {ba}')
            if re.search(cfg['lvname'], t): R('W', f'{k}: min latviešu valodu: {t[:80]}')
            if cfg.get('badwords') and (bw := [x for x in re.findall(cfg['badwords'], t) if x.lower() not in S and not (cfg.get('isv2') and x.endswith(', en') and x[:-4].lower() in S)]):
                R('W', f'{k}: nevēlami vārdi/konstrukcijas (citas valodas normas) {bw}')
            if cfg.get('postpos'):  # fi: spāņu vārdam galotni nevar pielikt → vajag somu vārdu ģenitīvā/partitīvā (verbin ser jälkeen, ilman pronominia se)
                for m in re.finditer(r'(?<![^\W\d_])([^\W\d_]+(?:-[^\W\d_]+)*)\s+([^\W\d_]+)\s+(?:' + cfg['postpos'] + r')(?![^\W\d_])', t):
                    if m.group(2).lower() in S and not SP(m.group(2)) and not m.group(1).lower().endswith('n'):
                        R('W', f'{k}: spāņu vārds + postpozīcija bez somu vārda ģenitīvā („verbin ser jälkeen”): …{m.group()}…')
                for m in re.finditer(r'(?<![^\W\d_])(?:' + cfg['prepos'] + r')\s+([^\W\d_]+)(?![^\W\d_])', t, flags=re.I):
                    if m.group(1).lower() in S and not SP(m.group(1)):
                        R('W', f'{k}: prepozīcija + spāņu vārds bez somu vārda („ilman pronominia se”, „ennen verbiä ser”): …{m.group()}…')
            if cfg.get('agglut'):  # tr: turku galotnes spāņu vārdam nepievieno („ser'i” → „ser fiilini”)
                for m in re.finditer(r"(?<![^\W\d_])([^\W\d_]+)['’-]([a-zçğıöşüâîû]+)(?![^\W\d_])", t):
                    b = m.group(1)
                    if b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS \
                            and (m.group()[len(b)] != '-' or not (ES(m.group(2)) or m.group(2) in S)):
                        R('E', f'{k}: turku galotne pie spāņu vārda „{m.group()}” (vajag turku vārdu ar galotni: „{b} fiilini”, „{b} sözcüğünden”)')
                for m in re.finditer(r"(?<![^\W\d_])([a-záéíóúüñ]+)\s+(sonra|önce|göre|beri|itibaren|dolayı|ötürü|başka|karşın|rağmen|doğru)(?![^\W\d_])", t):
                    if m.group(1) in S and not SP(m.group(1)) and len(m.group(1)) > 1 and m.group(1) not in GR_LETTERS:
                        R('W', f'{k}: spāņu vārds bez turku vārda pirms „{m.group(2)}” (vajag: „{m.group(1)} fiilinden {m.group(2)}”): …{t[max(0, m.start() - 15):m.end() + 10]}…')
            if cfg.get('rov2'):  # ro: spāņu vārdam rumāņu artikulu/galotni nepievieno („ser-ul”, „subjuntivoului” → „verbul ser”, „formele verbului ser”)
                SUF = r'(?:ul|ului|uri|urile|urilor|lui|lor|ei|ii|ua|le|a)'
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)([-’'])(" + SUF[3:-1] + r")(?![^\W\d_])", t):
                    b = m.group(1)
                    if b[:1].islower() and len(b) > 1 and (b.lower() in S or ES(b) and m.group(3) in ('ul', 'ului')) and b.lower() not in GR_LETTERS \
                            and (not SP(b) or m.group(3) in ('ul', 'ului', 'uri', 'urile', 'urilor')):  # „mi-a”, „s-a” — rumāņu
                        R('E', f'{k}: rumāņu galotne/artikuls pie spāņu vārda „{m.group()}” (vajag: „verbul {b}”, „cuvântul {b}”, „formele verbului {b}”)')
                for w in toks(t):  # bez atdalītāja: „serul”, „subjuntivoului”, „indefinidoul”
                    if len(w) > 4 and w[:1].islower() and w.lower() not in S and not SP(w) and not ES(w):
                        for suf in ('urile', 'ului', 'ul', 'lui', 'lor', 'ei', 'ua'):
                            b = w[:-len(suf)]
                            if w.endswith(suf) and len(b) > 1 and b in (S | {'presente', 'indefinido', 'imperfecto', 'futuro', 'condicional', 'subjuntivo', 'participio', 'gerundio', 'infinitivo', 'imperativo', 'pluscuamperfecto'}):
                                R('E', f'{k}: rumāņu galotne pie spāņu vārda „{w}” = {b} + -{suf} (vajag: „verbul {b}”, „cuvântul {b}”, „timpul {b}”)'); break
                # kails spāņu de/la/a/se/un/o … pirms pieturzīmes lasās kā rumāņu vārds → ar terminu („prepoziția de”, „pronumele se”)
                for m in re.finditer(r'(?<![^\W\d_])(de|la|a|se|un|o|al|le|mi|y|en)(?=[.,;:)])', '' if k == 'translation' or k.endswith('.meaning') else t):
                    pre = t[max(0, m.start() - 45):m.start()]
                    if not pre.endswith('„') \
                            and not re.search(r'prepozi|pronum|articol|cuv[âi]nt|liter|form|conjunc|termina|particul|silab|sunet|vocal|grup|sufix|prefix|\+|[\-–—/]\s*$', pre, re.I) \
                            and not any(whole(e, f'{p0} {m.group(1)}') for p0 in toks(pre)[-1:] for e in [c['es'], *c['forms'], lt]):
                        R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā rumāņu vārds — ar terminu („prepoziția de”, „pronumele se”, „articolul la”): …{t[max(0, m.start() - 25):m.end() + 5]}…')
                for m in re.finditer(r'(?<![\d.,:])(\d{2,})\s+(ani|euro|minute|secunde|kilometri|grade|lei|persoane|oameni|zile|ore|metri|kilograme|grame|pagini|elevi|studenți|locuitori|cărți|copii|luni|săptămâni)(?![^\W\d_])', t):
                    n2 = int(m.group(1)) % 100
                    if n2 >= 20 or n2 == 0: R('W', f'{k}: skaitlis ≥ 20 + lietvārds — vajag „de”: „{m.group(1)} de {m.group(2)}”')
                for m in re.finditer(r'(?<![^\W\d_])((?:două|trei|patru|cinci|șase|șapte|opt|nouă)zeci(?: și [^\W\d_]+)?|o sută|două sute|o mie|două mii)\s+(ani|euro|minute|kilometri|grade|lei|persoane|oameni|zile|ore|metri|pagini|elevi|studenți|cărți|copii)(?![^\W\d_])', t):
                    R('W', f'{k}: skaitlis ≥ 20 + lietvārds — vajag „de”: „{m.group(1)} de {m.group(2)}”')
                for m in re.finditer(r'(?<![^\W\d_])([^\W\d_]+) (dar|însă|ci)(?= [^\W\d_])', t):
                    if m.group(1).lower() not in ('un', 'și', 'în', 'ca', 'cu', 'de', 'din', 'frumos', 'conjuncția', 'cuvântul', 'sau', 'înseamnă', 'este', 'e', 'prin') and not (m.group(2) == 'însă' and re.search(r'(?:^|[,.;:] )[^,.;:]{0,30}$', t[:m.start(2)])):
                        R('W', f'{k}: trūkst komata pirms „{m.group(2)}”: „{m.group()}”')
                if kk := re.findall(r'(?<![^\W\d_])(?:c[aă]|dacă|[^\W\d_]*ic[aă]|adică|fiindcă|încă|parcă) (?:ca|că|caca|cac|cacao|cap|cam|car|cas|cal|can)[^\W\d_]*', t, re.I):
                    R('W', f'{k}: kakofonija (pārfrāzē, ja var) {kk}')
                for m in re.finditer(r'(?<![^\W\d_])(?:lui (?:Ana|María|Lucía|Marta|Elena|Laura|Paula|Julia|Sara|Teresa))(?![^\W\d_])', t):
                    R('W', f'{k}: sieviešu vārds uz -a — ģenitīvs/datīvs ar galotni („Anei”, „Martei”), ne „{m.group()}”')
                if '«' in re.sub(r'„[^”]*”', '', t): R('W', f'{k}: «…» ārpus „…” (jābūt „…”): {t[:70]}')
            if cfg.get('ptv2'):  # pt: tuva spāņu valodai — neiztulkoti spāņu vārdi, brazīlismi, vietniekvārda vieta
                pure = k.startswith('examples') or k.endswith('.example') or k.endswith('.meaning') or k == 'translation'
                tq = re.sub(r'«[^»]*»|\([^)]*\)', ' ', t)
                if pure and (sw := [w for w in toks(tq) if (not SP(w) or w in ('la', 'las', 'los', 'lo', 'y', 'pero', 'una', 'un', 'nada más')) and (w[:1].islower() and (ES(w) or w.lower() in S))]):
                    R('W', f'{k}: spāņu (ne portugāļu) vārds portugāļu tekstā {sw}: {t[:80]}')
                if pure and (m := re.search(r'(?:^|[.!?—–] )(?:Me|Te|Lhe|Lhes) [a-záâãéêíóôõúç]+', t)):
                    R('W', f'{k}: vietniekvārds teikuma sākumā (pt-PT enklīze: „Chamo-me”): „{m.group()}”')
                if (m := re.search(r'(?<![^\W\d_])(?:[Ee]st(?:ou|ás|á|amos|ão|ava|avas|avam|ive|eve))(?: [^\W\d_]+)? ([^\W\d_]+[aei]ndo)(?![^\W\d_])', t)) and pure:
                    R('W', f'{k}: estar + gerúndio (pt-PT: „estar a + infinitivo”): „{m.group()}”')
                for m in re.finditer(r'(?<![^\W\d_])(não|nunca|ninguém|que|quem|quando|porque|onde|também|já|talvez|ainda|só|enquanto|embora) ([^\W\d_]+)-(me|te|se|lhe|lhes|nos|vos|o|a|os|as|no|na)(?![^\W\d_])', t, re.I):
                    if not m.group(2).lower().endswith('r') and m.group(2).lower() != 'segunda': R('W', f'{k}: aiz „{m.group(1)}” vietniekvārds ir PIRMS darbības vārda (próclise): „{m.group()}”')
                if sw := re.findall(r'(?<![^\W\d_])(?:em (?:os|as|este|esta|estes|estas|esse|essa|isso|isto|aquele|aquela|aquilo|ele|ela)|em o(?= [^\W\d_]+)|de (?:isto|isso|aquilo|ele|ela|eles|elas)(?! [^\W\d_]+r(?![^\W\d_])))(?![^\W\d_])', t):
                    R('W', f'{k}: trūkst saplūšanas (no, neste, disso, dele) {sw}')
                if not pure and (m := re.search(r'(?:^|[.:;!] )(?:Lembre-se|Não confunda|Não esqueça|Não use|Não diga|Não escreva|Utilize|Repare|Note|Use|Diga|Escreva)(?![^\W\d_])', t)):
                    R('W', f'{k}: uzruna „tu” (Lembra-te, Não confundas, Não digas, Usa, Diz): „{m.group()}”')
                for m in re.finditer(r'(?<![^\W\d_])(de|a|o|se|e|por|para)(?=[.,;:)])', '' if pure else t):
                    pre = t[max(0, m.start() - 45):m.start()]
                    if not pre.endswith('«') and not re.search(r'preposi|pronom|artigo|palavra|letra|form|conjun|termina|part[íi]|s[íi]lab|som|vogal|grupo|sufix|prefix|\+|[\-–—/]\s*$', pre, re.I) \
                            and not any(whole(e, f'{p0} {m.group(1)}') for p0 in toks(pre)[-1:] for e in [c['es'], *c['forms'], lt]):
                        R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā portugāļu vārds — ar terminu („a preposição de”, „o pronome se”): …{t[max(0, m.start() - 25):m.end() + 5]}…')
                for m in re.finditer(r'(?<![^\W\d_])(?:construção|expressão|verbo|palavra|preposição|conjunção|pronome|substantivo|adjetivo|forma|artigo|advérbio) ([A-ZÁÉÍÓÚÑ][a-záéíóúñü]*)(?= )', t):
                    if m.group(1).lower() in S: R('W', f'{k}: spāņu vārds aiz termina ar lielo burtu „{m.group()}” (mazais)')
                if '“' in re.sub(r'«[^»]*»', '', t): R('W', f'{k}: “…” ārpus «…» (jābūt «…»): {t[:70]}')
            if cfg.get('itv2'):  # it: tuva spāņu valodai — neiztulkoti spāņu vārdi, artikuli, saplūšanas, uzruna
                pure = k.startswith('examples') or k.endswith('.example') or k.endswith('.meaning') or k == 'translation'
                tq = re.sub(r'«[^»]*»|\([^)]*\)', ' ', t)
                itw = lambda w: w.lower() not in S and not (ES(w) and not SP(w)) and SP(w)  # drošs itāļu vārds (ne spāņu citāts)
                if pure and (sw := [w for w in toks(tq) if w[:1].islower() and "'" not in w and (not SP(w) or w in IT_ES_ONLY) and (ES(w) or w.lower() in S)]):
                    R('W', f'{k}: spāņu (ne itāļu) vārds itāļu tekstā {sw}: {t[:80]}')
                es_src = c['examples'][int(k[9])]['es'] if k.startswith('examples') else es_part(c['comparison'][int(k[11])]['example'])[0] if k.endswith('.example') else ''
                if re.search(r'(?<![^\W\d_])(?:voy|vas|va|vamos|vais|van) a [^\W\d_]+r(?:me|te|se|nos|os|lo|la|los|las|le|les)?(?![^\W\d_])', es_src, re.I) \
                        and (m := re.search(r'(?<![^\W\d_])(?:vado|vai|va|andiamo|andate|vanno) (?:a|ad) [^\W\d_]+(?:are|ere|ire|rre|rmi|rti|rsi|rci|rvi|rlo|rla|rli|rle)(?![^\W\d_])', t, re.I)):
                    R('W', f'{k}: ir a + infinitivo → „{m.group()}” der tikai, ja kāds tiešām dodas; citādi futuro / presente / stare per: {t[:80]}')
                if not pure and (m := re.search(r'(?:^|[.;:!?—] )(?:Non (?:confondi|usi|usa|dici|dica|dite|dimentica|dimentichi|scrivi|scriva|metti|traduci|confonda|confondete|usate)|Ricordi|Ricordate|Ricordatevi|Si ricordi|Usi|Usate|Noti|Notate|Dica|Dite|Scriva|Scrivete|Faccia attenzione|Fate attenzione|Tenga presente)(?![^\W\d_])', t)):
                    R('W', f'{k}: uzruna „tu” (Ricorda, Usa, Di\'; noliegums ar nenoteiksmi: Non confondere, Non dire): „{m.group()}”')
                V = 'aeiouàèéìòùAEIOUÀÈÉÌÒÙ'
                IMP = r'(?:s[^aeiouàèéìòùh\W\d_]|z|gn|ps|pn|x|y)'  # s + līdzskanis, z, gn, ps …
                for m in re.finditer(r"(?i)(?<![^\W\d_'])(il|un|del|al|dal|nel|sul|quel|bel|i|dei|ai|dai|nei|sui|quei|bei|lo|uno|dello|allo|dallo|nello|sullo|quello|gli|degli|agli|dagli|negli|sugli|quegli|begli|una|la|della|alla|dalla|nella|sulla|quella) ([^\W\d_]+)", t):
                    a, w = m.group(1).lower(), m.group(2); lw = w.lower()
                    if not SP(w) or len(w) < 3 or not pure and (lw in S or ES(w)) or a == 'la' and not pure or w[:1].isupper() and ES(w): continue
                    vow, imp = lw[0] in V or lw[0] == 'h', bool(re.match(IMP, lw))
                    bad = None
                    if a in ('il', 'del', 'al', 'dal', 'nel', 'sul', 'quel', 'bel') and (vow or imp): bad = "lo / l'"
                    elif a == 'un' and imp: bad = 'uno'
                    elif a in ('i', 'dei', 'ai', 'dai', 'nei', 'sui', 'quei', 'bei') and (vow or imp): bad = 'gli / degli / quegli'
                    elif a in ('uno', 'dello', 'allo', 'dallo', 'nello', 'sullo') and not (imp or lw[0] in 'ij' or lw in ('sci', 'scià', 'pneumatico')) and not re.match(r'sc', lw) and lw not in ('più', 'dei', 'degli', 'delle', 'che', 'non', 'per', 'con', 'solo', 'stesso', 'dopo', 'meno', 'alla', 'dalla', 'accanto', 'sopra', 'sotto', 'contro', 'dietro', 'nuovo', 'vicino'): bad = 'un / il'
                    elif a in ('gli', 'degli', 'agli', 'dagli', 'negli', 'sugli', 'quegli', 'begli') and a != 'gli' and not (vow or imp or lw == 'dei' or re.match(r'sc', lw)): bad = 'i / dei / quei'
                    elif a in ('una', 'la', 'della', 'alla', 'dalla', 'nella', 'sulla', 'quella') and lw[0] in 'aeiouàèé' and not re.match(r'i[aeou]|u[aeio]', lw): bad = "un' / l' / dell'"
                    if bad: R('W', f'{k}: artikuls „{m.group()}” (jābūt {bad})')
                if pure and (sw := re.findall(r"(?<![^\W\d_'])(?:di|da|in|su|a) (?:(?:il|lo|la|i|gli|le)(?= [^\W\d_])|l'(?=[^\W\d_]))", tq)):
                    R('W', f'{k}: trūkst saplūšanas (del, al, nel, sulla, dall\') {sw}')
                for m in re.finditer(r'(?<![^\W\d_])([Ee]d|[Aa]d) ([^\W\d_]+)', t):
                    if m.group(2)[0].lower() not in {'ed': 'eèé', 'ad': 'aàh'}[m.group(1).lower()] and m.group(2) not in ('esempio', 'eccezione', 'ogni', 'essere', 'esso', 'essa', 'essi', 'ora', 'oggi') and m.group(2).lower() not in S:
                        R('W', f'{k}: „{m.group()}” — d eufonica tikai pirms tā paša patskaņa (Crusca): „{m.group(1)[0]} {m.group(2)}”')
                if re.search(r"[^\W\d_]' [^\W\d_]", re.sub(r"(?<![^\W\d_])(?:po|[Dd]i|[Ff]a|[Dd]a|[Vv]a|[Ss]ta|mo)' ", '', t)): R('W', f'{k}: atstarpe aiz apostrofa: {t[:70]}')
                for m in re.finditer(r'(?<![^\W\d_])(a|o|e|se|si|la|lo|le|un|una|mi|con|come|da|di)(?=[.,;:)])', '' if pure else t):
                    pre = t[max(0, m.start() - 45):m.start()]
                    if not pre.endswith('«') and not re.search(r'preposi|pronom|articol|parol|letter|form|congiun|desinen|termina|partic|sillab|suon|vocal|grupp|suffis|prefis|verb|\+|[\-–—/]\s*$', pre, re.I) \
                            and not any(whole(e, f'{p0} {m.group(1)}') for p0 in toks(pre)[-1:] for e in [c['es'], *c['forms'], lt]):
                        R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā itāļu vārds — ar terminu („la preposizione a”, „il pronome se”): …{t[max(0, m.start() - 25):m.end() + 5]}…')
                for m in re.finditer(r'(?<![^\W\d_])(?:costruzione|espressione|verbo|parola|preposizione|congiunzione|pronome|sostantivo|aggettivo|forma|articolo|avverbio) ([A-ZÁÉÍÓÚÑ][a-záéíóúñü]*)(?= )', t):
                    if m.group(1).lower() in S: R('W', f'{k}: spāņu vārds aiz termina ar lielo burtu „{m.group()}” (mazais)')
                if '“' in re.sub(r'«[^»]*»', '', t): R('W', f'{k}: “…” ārpus «…» (jābūt «…»): {t[:70]}')
            if cfg.get('frv2'):  # fr: fin_fr/fr_rules.py
                pure = k.startswith('examples') or k.endswith('.example') or k.endswith('.meaning') or k == 'translation'
                es_src = c['examples'][int(k[9])]['es'] if k.startswith('examples') else es_part(c['comparison'][int(k[11])]['example'])[0] if k.endswith('.example') else ''
                for x in fr_rules().check(t, pure, S, SP, ES, es_src, [c['es'], *c['forms'], lt]): R('W', f'{k}: {x}')
            if cfg.get('sqv2'):  # sq: fin_sq/sq_rules.py
                pure = k.startswith('examples') or k.endswith('.example') or k.endswith('.meaning') or k == 'translation'
                es_src = c['examples'][int(k[9])]['es'] if k.startswith('examples') else es_part(c['comparison'][int(k[11])]['example'])[0] if k.endswith('.example') else ''
                for x in sq_rules().suffix(t, S, SP, ES, lt): R('E', f'{k}: {x}')
                for x in sq_rules().check(t, pure, S, SP, ES, es_src, lt, k == 'explanation[0]', [c['es'], *c['forms'], lt]): R('W', f'{k}: {x}')
            if cfg.get('lbv2'):  # lb: fin_lb/lb_rules.py
                pure = k.startswith('examples') or k.endswith('.example') or k.endswith('.meaning') or k == 'translation'
                es_src = c['examples'][int(k[9])]['es'] if k.startswith('examples') else es_part(c['comparison'][int(k[11])]['example'])[0] if k.endswith('.example') else ''
                for x in lb_rules().check(t, pure, S, SP, ES, lb_de(), es_src, [c['es'], *c['forms'], lt]): R('W', f'{k}: {x}')
            if cfg.get('svsuf'):  # sv: zviedru galotne/artikuls/ģenitīvs pie spāņu vārda („sers”, „ser-et”, „ser:s” ✗ → „verbet ser”, „formerna av verbet ser”)
                for m in re.finditer(r"(?<![^\W\d_])([A-Za-záéíóúüñÁÉÍÓÚÑ]+)[-:'’](s|n|t|en|et|na|ns|ens|ets|nas|arna|erna|orna|ar|er|or|ns)(?![^\W\d_])", t):
                    b = m.group(1)
                    if b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS and not SP(m.group()):
                        R('E', f'{k}: zviedru galotne pie spāņu vārda „{m.group()}” (vajag: „verbet {b}”, „ordet {b}”, „formerna av verbet {b}”)')
                for w in toks(t):  # bez atdalītāja: „sers”, „aguan”, „aguat”
                    if len(w) > 3 and w.lower() not in S and not SP(w) and not ES(w):
                        for suf in ('arna', 'erna', 'orna', 'ens', 'ets', 'en', 'et', 'na', 'ns', 's', 'n', 't'):
                            b = w[:-len(suf)]
                            if w.lower().endswith(suf) and len(b) > 1 and b.lower() in S and b.lower() not in GR_LETTERS \
                                    and not (suf == 's' and w[:1].isupper()):  # īpašvārda ģenitīvs (Juans, Marías) — pareizi
                                R('E', f'{k}: zviedru galotne pie spāņu vārda „{w}” = {b} + -{suf} (vajag: „verbet {b}”, „formerna av verbet {b}”)'); break
            if cfg.get('dan'):  # da: spāņu vārdam dāņu galotni/ģenitīvu/artikulu nepievieno („sers”, „ser'et” → „verbet ser”, „bøjningen af verbet ser”)
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-zæøå]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS):
                        continue
                    if sep != '-' or suf in ('s', 'en', 'et', 'ens', 'ets', 'ne', 'erne', 'ene', 'er', 'e', 'n', 't', 'a', 'as', 'ar', 'ane'):
                        R('E', f'{k}: {l} galotne/artikuls pie spāņu vārda „{m.group()}” (vajag: „verbet {b}”, „ordet {b}”)')
                    elif not (ES(suf) or suf in S):
                        R('W', f'{k}: saliktenis ar spāņu vārdu „{m.group()}” — raksti „…et {b}” (verbet {b}, ordet {b})')
                for w in toks(t):
                    if len(w) > 2 and w.endswith('s') and w[:1].islower() and w[:-1].lower() in S \
                            and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):  # LV citē kļūdainu spāņu formu (álbums)
                        R('E', f'{k}: {l} ģenitīvs -s pie spāņu vārda „{w}” (vajag: „bøjningen af verbet {w[:-1]}” / „bøyingen av verbet {w[:-1]}”)')
            if cfg.get('nbv2'):  # nb: V2 inversija pēc apstākļa; perfektum + noteikts pagātnes laiks; kails spāņu de/se/en/som lasās kā norvēģu vārds
                for m in re.finditer(r'(?:^|[.!?»]\s+|:\s+)((?:I går|I dag|I morgen|I kveld|I forgårs|Nå|Ofte|Derfor|Noen ganger|Av og til|Alltid|Aldri|Etterpå|I fjor|Snart|Allerede|Her|Der|Dessverre|Kanskje|Plutselig|Til slutt|Først|Senere|Hver dag|I helgen)\s+(?:jeg|du|han|hun|vi|dere|de|det|man|den)\s+[a-zæøå]+)', t):
                    if not re.search(r'\s(?:ikke|aldri|alltid|også|bare|ofte|nettopp|egentlig)$', m.group(1)):
                        R('W', f'{k}: V2 — pēc apstākļa teikuma sākumā vajag inversiju („I går spiste jeg”): „{m.group(1)}”')
                if re.search(r'(?<![^\W\d_])(?:har|hadde)(?: ikke)?(?![^\W\d_])[^.!?;]{0,40}(?<![^\W\d_])(?<!siden )(?:i går|i forgårs|i fjor|forrige (?:uke|måned|år|sommer|vinter)|for \w+ \w+ siden|i \d{4})(?![^\W\d_])', t, flags=re.I) \
                        or re.search(r'(?:I går|I forgårs|I fjor|Forrige (?:uke|måned|år))\s+(?:har|er)\s', t):
                    R('W', f'{k}: perfektum ar noteiktu pagātnes laika apstākli — norvēģiski preteritum („I går skrev jeg”): {t[:80]}')
                if not k.startswith('examples'):
                    for m in re.finditer(r'^Hovedpoeng:\s+(de|se|en|si|mi|som|man|han|den|vi|sin|far|te|le|lo)\s+([a-zæøå]+)', t):
                        if m.group(1) in S and m.group(2) not in S and not ES(m.group(2)):
                            R('W', f'{k}: kails spāņu „{m.group(1)}” teikuma/frāzes sākumā lasās kā norvēģu vārds — „Preposisjonen {m.group(1)} …”, „Ordet {m.group(1)} …”: …{t[max(0, m.start() - 10):m.end() + 15]}…')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Mm]ed|[Ee]tter|[Ff]ør|[Uu]ten|[Aa]v|[Ff]ra|[Tt]il|[Ii]kke|[Ee]nn|[Ss]om|[Oo]g|[Ee]ller|[Ii]|[Pp]å|[Oo]m)\s+|\()'
                                         r'(de|se|en|si|mi|som|man|far|sol|vi|han|den|da|del|sin|te|le|ti|tal|fin|me|el|la|lo|y|o|a|que|un|al)(?=[.:,;)!?]|\s[—–(]|\seller\s|\si presens|$)', t):
                        if m.group(1) in S:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā norvēģu vārds — raksti „preposisjonen {m.group(1)}”, „pronomenet {m.group(1)}”, „ordet {m.group(1)}”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
            if cfg.get('nnv2'):  # nn: tas pats nīnorškā — V2, perfektum + noteikts pagātnes laiks, kails spāņu vārds (arī „no” — nn „no” = tagad)
                for m in re.finditer(r'(?:^|[.!?»]\s+|:\s+)((?:I går|I dag|I morgon|I kveld|I forgårs|No|Nå|Ofte|Difor|Derfor|Nokre gonger|Av og til|Alltid|Aldri|Etterpå|I fjor|Snart|Allereie|Her|Der|Dessverre|Kanskje|Plutseleg|Til slutt|Først|Seinare|Kvar dag|I helga)\s+(?:eg|du|han|ho|vi|de|dei|det|ein|den)\s+[a-zæøå]+)', t):
                    if not re.search(r'\s(?:ikkje|aldri|alltid|òg|også|berre|ofte|nettopp|eigentleg)$', m.group(1)):
                        R('W', f'{k}: V2 — pēc apstākļa teikuma sākumā vajag inversiju („I går åt eg”): „{m.group(1)}”')
                if re.search(r'(?<![^\W\d_])(?:har|hadde)(?: ikkje)?(?![^\W\d_])[^.!?;]{0,40}(?<![^\W\d_])(?<!sidan )(?:i går|i forgårs|i fjor|førre (?:veke|månad|år|sommar|vinter)|for \w+ \w+ sidan|i \d{4})(?![^\W\d_])', t, flags=re.I) \
                        or re.search(r'(?:I går|I forgårs|I fjor|Førre (?:veke|månad|år))\s+(?:har|er)\s', t):
                    R('W', f'{k}: perfektum ar noteiktu pagātnes laika apstākli — nīnorškā preteritum („I går skreiv eg”): {t[:80]}')
                if not k.startswith('examples'):
                    for m in re.finditer(r'(?:(?:^|[.!?:]\s+)(?:Ein|Ei|Eit)|(?<![^\W\d_])(?:ei|eit))\s+([a-záéíóúüñ]+)(?![^\W\d_])', t):  # „Eit atentado er …” (c4)
                        if m.group(1) in S and not SP(m.group(1)) and len(m.group(1)) > 2:
                            R('W', f'{k}: nīnoršku artikuls pie spāņu vārda „{m.group()}” — „Ordet {m.group(1)} …” (noteikums 4)')
                    for m in re.finditer(r'(?<![^\W\d_])(?:ein|du)\s+(?:ut\s+)?med\s+([a-záéíóúüñ]+)(?![^\W\d_])', t):  # kalks „X gjer ein med <spāņu vārds>” (c4)
                        if m.group(1) in S and not SP(m.group(1)):
                            R('W', f'{k}: kalks „… ein med {m.group(1)}” — „Om å X bruker ein {m.group(1)}” / „X heiter {m.group(1)}”: …{t[max(0, m.start() - 30):m.end()]}…')
                    if re.match(r'^Hovudpoeng: Å [^\s(]+(?: [^\s(]+){0,3} [—–] ', t):  # fragments „Å sjå på tv — …” → mazais burts (c2)
                        R('W', f'{k}: pēc „Hovudpoeng:” fragments (å + infinitīvs — …) jāraksta ar mazo burtu: {t[:60]}')
                    for m in re.finditer(r'^Hovudpoeng:\s+(de|se|en|si|mi|di|me|no|som|han|den|vi|sin|far|te|le|lo|ha)\s+([a-zæøå]+)', t):
                        if m.group(1) in S and m.group(2) not in S and not ES(m.group(2)):
                            R('W', f'{k}: kails spāņu „{m.group(1)}” teikuma/frāzes sākumā lasās kā nīnoršku vārds — „Preposisjonen {m.group(1)} …”, „Ordet {m.group(1)} …”: …{t[max(0, m.start() - 10):m.end() + 15]}…')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Mm]ed|[Ee]tter|[Ff]ør|[Uu]tan|[Aa]v|[Ff]rå|[Tt]il|[Ii]kkje|[Ee]nn|[Ss]om|[Oo]g|[Ee]ller|[Ii]|[Pp]å|[Oo]m)\s+|\()'
                                         r'(de|se|en|si|mi|di|me|no|som|far|sol|vi|han|den|da|del|sin|te|le|ti|tal|fin|el|la|lo|y|o|a|ha|que|un|al)(?=[.:,;)!?]|\s[—–(]|\seller\s|\si presens|$)', t):
                        if m.group(1) in S:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā nīnoršku vārds — raksti „preposisjonen {m.group(1)}”, „pronomenet {m.group(1)}”, „ordet {m.group(1)}”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
            if cfg.get('nlv2'):  # nl: galotne/artikuls pie spāņu vārda, kails spāņu de/en/van/te, V2, palīgteikuma kārtība, komats, pēdiņas/apostrofs
                TEMP = {'indefinido', 'imperfecto', 'subjuntivo', 'indicativo', 'gerundio', 'participio', 'presente', 'futuro', 'condicional', 'infinitivo', 'imperativo', 'pretérito', 'perfecto', 'pluscuamperfecto'}
                NLOK = {'radio', 'foto', 'auto', 'taxi', 'hotel', 'video', 'metro', 'piano', 'kilo', 'gas', 'euro', 'sol', 'café', 'menu', 'la', 'pan', 'van', 'al', 'plan'}
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-zë]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS) or b in NLOK: continue
                    if m.group() in lt: continue
                    if sep != '-' or suf in ('s', 'en', 'je', 'tje', 'tjes', 'jes', 't', 'de', 'te'):
                        if not (sep != '-' and SP(b)): R('E', f'{k}: nl galotne pie spāņu vārda „{m.group()}” (vajag: „het werkwoord {b}”, „het woord {b}”)')
                    elif not (ES(suf) or suf in S):
                        R('W', f'{k}: saliktenis ar spāņu vārdu „{m.group()}” — raksti „het werkwoord {b}”, „de vorm {b}”')
                for w in toks(t):
                    if len(w) > 2 and w.endswith('s') and w[:1].islower() and w[:-1].lower() in S and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):
                        R('E', f'{k}: nl galotne -s pie spāņu vārda „{w}” (vajag: „de vervoeging van {w[:-1]}”)')
                if not k.startswith('examples') and not k.endswith('.example'):
                    for m in re.finditer(r'(?<![^\W\d_])(?:[Ee]en|[Hh]et|[Dd]e)\s+([a-záéíóúüñ]+)(?![^\W\d_])', t):
                        if m.group(1) in S and m.group(1) not in TEMP and not SP(m.group(1)) and m.group() not in lt:
                            R('W', f'{k}: nīderlandiešu artikuls pie spāņu vārda „{m.group()}” — „het woord {m.group(1)}” (noteikums 4)')
                    for m in re.finditer(r'^Kern:\s+(de|en|van|te|me|al|dan|ver|leer|mes|pan|ten|la|el|tal|da|nada|por|mi|solo|os|es|o|a|y|se|no|si|lo|le|las|los|un|que|con|para)\s+(betekent|is|staat|geeft|drukt|wordt|hoort|kan|heeft|—|–|\(|komt|verwijst|vervangt|verbindt)', t):
                        if m.group(1) in S: R('W', f'{k}: kails spāņu „{m.group(1)}” aiz „Kern:” — „Kern: het voorzetsel/woord/lidwoord {m.group(1)} …”')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Mm]et|[Nn]a|[Vv]oor|[Zz]onder|[Vv]an|[Nn]aar|[Nn]iet|[Dd]an|[Aa]ls|[Oo]f|[Ee]n|[Dd]oor|[Oo]p|[Ii]n|[Bb]ij|[Gg]een)\s+|\()'
                                         r'(de|en|van|te|me|al|dan|ver|leer|mes|pan|ten|la|el|lo|se|si|mi|no|un|o|y|a|os|es|tal|da|solo)(?=[.:,;)!?]|\s[—–(]|\sof\s|$)', t):
                        if m.group(1) in S and m.group() not in lt:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā nīderlandiešu vārds — „het voorzetsel {m.group(1)}”, „het voornaamwoord {m.group(1)}”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
                    for m in re.finditer(r'(?<![^\W\d_])(?:je|men)\s+(?:[a-zë]+\s+)?met\s+([a-záéíóúüñ]+)(?![^\W\d_])', t):
                        if m.group(1) in S and not SP(m.group(1)):
                            R('W', f'{k}: iespējams kalks „… je met {m.group(1)}” — „Voor X gebruik je {m.group(1)}” / „X is in het Spaans {m.group(1)}”: …{t[max(0, m.start() - 30):m.end()]}…')
                for m in re.finditer(r'(?:^|[.!?”]\s+|:\s+)((?:Gisteren|Vandaag|Morgen|Nu|Vaak|Daarom|Soms|Altijd|Nooit|Daarna|Vorig jaar|Vorige week|Binnenkort|Hier|Helaas|Misschien|Plotseling|Eindelijk|Eerst|Later|Elke dag|Vanavond|Vanochtend|Vroeger|Meestal|Dan)\s+(?:ik|je|jij|hij|ze|zij|we|wij|jullie|het|men|u)\s+[a-zë]+)', t):
                    R('W', f'{k}: V2 — pēc apstākļa teikuma sākumā vajag inversiju („Gisteren at ik”): „{m.group(1)}”')
                for m in re.finditer(r'(?<![^\W\d_])(?:omdat|doordat|zodat|terwijl|hoewel|voordat|nadat|zodra|dat|als|wanneer|toen) (?:ik|je|jij|hij|ze|zij|we|wij|jullie|u|het|er) (?:ben|bent|is|zijn|was|waren|heb|hebt|heeft|hebben|had|hadden|wil|wilt|kan|kunt|moet|moeten|ga|gaat|gaan|kom|komt|zal|zou) (?!ge|be|ver|ont|her|[a-zë]+en(?![^\W\d_])|(?:gaan|te|en|of|dan|maar)(?![^\W\d_]))[a-zë]+', t):
                    R('W', f'{k}: palīgteikumā darbības vārds beigās („omdat ik moe ben”): „{m.group()}”')
                for m in re.finditer(r'(?:^|[.!?”]\s+)(?:Als|Wanneer|Toen|Omdat|Hoewel|Terwijl|Zodra|Nadat|Voordat) (?:ik|je|jij|hij|ze|zij|we|wij|jullie|u|het|men|er|de|mijn) [^,.!?;:—–]*[.!?]', t):
                    R('W', f'{k}: komats starp palīgteikumu un galveno teikumu („Als je komt, bel ik”): {m.group()[:70]}')
                if re.search(r"[^\W\d_]’[^\W\d_]|(?:^|\s)[’‘][snt]\s", t): R('W', f"{k}: apostrofs jābūt ' (foto's, 's ochtends): {t[:70]}")
                if '‘' in re.sub(r'“[^”]*”', '', t): R('W', f'{k}: ‘…’ ārpus “…” (jābūt “…”): {t[:70]}')
                if re.search(r"(?:^|[\s(])'(?![snt]\s)[^']{1,60}'(?![^\W\d_])", t): R('W', f"{k}: '…' kā pēdiņas (jābūt “…”): {t[:70]}")
            if cfg.get('isv2'):  # is: galotne/artikuls pie spāņu vārda, kails spāņu en/sé/las…, V2, ekki palīgteikumā, perfekts + pagātnes laiks, komats pēc palīgteikuma
                ISUF = ('unum', 'inum', 'unni', 'inni', 'unnar', 'innar', 'anna', 'inn', 'ið', 'inu', 'ins', 'ina', 'una', 'num', 'nni', 'ur', 'ar', 'ir', 'um', 'ið', 'in', 'nu', 's')
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-záéíóúýþæöð]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS) or m.group() in lt: continue
                    if sep != '-' or suf in ISUF: R('E', f'{k}: islandiešu galotne pie spāņu vārda „{m.group()}” (vajag: „sögnin {b}”, „orðið {b}”)')
                    elif not (ES(suf) or suf in S): R('W', f'{k}: saliktenis ar spāņu vārdu „{m.group()}” — raksti „sögnin {b}”, „orðið {b}”')
                for w in toks(t):
                    if len(w) > 3 and w[:1].islower() and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):
                        for suf in ISUF:
                            if w.endswith(suf) and len(w) - len(suf) > 1 and w[:-len(suf)] in S and w[:-len(suf)] not in GR_LETTERS:
                                R('E', f'{k}: islandiešu galotne pie spāņu vārda „{w}” = {w[:-len(suf)]} + -{suf} (vajag: „sögnin …”, „orðið …”)'); break
                if not k.startswith('examples') and not k.endswith('.example'):
                    BARE = r'(en|sé|él|las|los|son|sin|tal|ver|les|el|al|a|o|y|e|u|de|se|si|la|lo|le|me|te|no|mi|un|ha|he|da|es)'
                    for m in re.finditer(r'^Aðalatriðið:\s+' + BARE + r'\s+([^\W\d_]+|—|–)', t):
                        if m.group(1) in S and m.group(2).lower() not in S and not ES(m.group(2)):
                            R('W', f'{k}: kails spāņu „{m.group(1)}” aiz „Aðalatriðið:” — „Aðalatriðið: forsetningin/fornafnið/orðið {m.group(1)} …”')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Mm]eð|[Ee]ftir|[Áá] undan|[Áá]n|[Aa]f|[Ff]rá|[Tt]il|[Ee]kki|[Ee]n|[Ss]em|[Oo]g|[Ee]ða|[Íí]|[Áá]|[Uu]m|[Vv]ið|[Ff]yrir)\s+|\()' + BARE + r'(?=[.:,;)!?]|\s[—–(]|\s(?:eða|og|en)\s|$)', t):
                        if m.group(1) in S and m.group() not in lt:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” — „forsetningin {m.group(1)}”, „fornafnið {m.group(1)}”, „greinirinn {m.group(1)}” pareizā locījumā: …{t[max(0, m.start() - 20):m.end() + 5]}…')
                    for m in re.finditer(r'(?<![^\W\d_])(?:maður|þú)\s+(?:[^\W\d_]+\s+){0,2}með\s+([a-záéíóúüñ]+)(?![^\W\d_])', t):
                        if m.group(1) in S and not SP(m.group(1)):
                            R('W', f'{k}: iespējams kalks „… maður með {m.group(1)}” — „Um X er notað {m.group(1)}” / „X er {m.group(1)} á spænsku”: …{t[max(0, m.start() - 30):m.end()]}…')
                PN = r'(?:ég|þú|hann|hún|við|þið|þau|þeir|þær|það|maður)'
                for m in re.finditer(r'(?:^|[.!?“]\s+|:\s+)((?:Í gær|Í dag|Á morgun|Í kvöld|Í fyrradag|Núna|Oft|Þess vegna|Stundum|Alltaf|Aldrei|Í fyrra|Bráðum|Hér|Hérna|Þar|Því miður|Skyndilega|Loksins|Seinna|Vonandi|Venjulega|Yfirleitt|Á hverjum degi|Um helgina|Á sumrin|Á veturna)\s+' + PN + r'\s+[a-záéíóúýþæöð]+)', t):
                    R('W', f'{k}: V2 — pēc apstākļa teikuma sākumā vajag inversiju („Í gær fór ég”): „{m.group(1)}”')
                for m in re.finditer(r'(?<![^\W\d_])(?:að|sem|ef|þegar|hvort|þótt|meðan) (?:' + PN + r' )ekki (?!einu|bara|aðeins|heldur|lengur|alltaf|enn|neitt|síst)[a-záéíóúýþæöð]+', t):
                    R('W', f'{k}: „ekki” palīgteikumā stāv AIZ darbības vārda („af því að hann kemur ekki”): „{m.group()}”')
                PAST = r'(?:í gær|í gærkvöldi|í fyrradag|í fyrra|í fyrrasumar|í síðustu viku|í síðasta mánuði|árið \d{4}|[Ff]yrir [^\W\d_]+ (?:árum|dögum|vikum|mánuðum|klukkutímum))'
                if re.search(r'(?<![^\W\d_])(?:hef|hefur|höfum|hafið|hafa)(?![^\W\d_])[^.!?;„]{0,45}(?<![^\W\d_])(?<!síðan )' + PAST + r'(?![^\W\d_])', t) \
                        or re.search(r'(?:Í gær|Í fyrradag|Í fyrra|Í síðustu viku)\s+(?:hef|hefur|höfum|hafa)\s', t):
                    R('W', f'{k}: hef/hefur + noteikts pagātnes laiks — islandiski þátíð („Í gær skrifaði ég”): {t[:80]}')
                for m in re.finditer(r'(?:^|[.!?“:]\s+)(?:Ef|Þegar|Þótt|Þó að|Áður en|Eftir að|Um leið og|Meðan|Á meðan|Af því að|Þar sem|Síðan) (?:' + PN + r'|[A-ZÞÁÉÍÓÚÝÆÖ][^\W\d_]+|[^\W\d_]+(?:inn|in|ið|nar|nir)) [^,.!?;:—–„]{2,70}, ', t):
                    R('W', f'{k}: lieks komats pēc palīgteikuma (ritreglur § 21: „Þegar veðrið er gott líður mér vel”): {m.group()[:70]}')
                if re.search(r'“[^\s.,;:!?)—–“‘\]]|(?:^|[\s(])“[^\W\d_]', t): R('W', f'{k}: atverošās pēdiņas jābūt „ (…“ tikai beigās): {t[:70]}')
                if '‚' in re.sub(r'„[^“]*“', '', t): R('W', f'{k}: ‚…‘ ārpus „…“ (jābūt „…“): {t[:70]}')
                if re.search(r"(?:^|[\s(])'[^']{1,60}'(?![^\W\d_])", t): R('W', f"{k}: '…' kā pēdiņas (jābūt „…“): {t[:70]}")
            if cfg.get('ltv2'):  # lt: galotne pie spāņu vārda, prievārds + spāņu vārds bez termina, kails ir/o/su…, locījums aiz prievārda, komati, kad + bendratis
                LSUF = ('uose', 'iuose', 'iams', 'iais', 'iaus', 'omis', 'ėmis', 'imis', 'ams', 'ais', 'oms', 'oje', 'ėje', 'yje', 'uje', 'iui', 'iai', 'aus', 'ius', 'ias', 'ios', 'ose', 'as', 'is', 'us', 'ys', 'os', 'ės', 'ui', 'ai', 'ei', 'ą', 'ę', 'į', 'ų', 'io', 'iu', 'ė')
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-ząčęėįšųūž]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS) or m.group() in lt: continue
                    if sep != '-' or suf in LSUF or suf in ('o', 'u', 'a', 'e'): R('E', f'{k}: lietuviešu galotne pie spāņu vārda „{m.group()}” (vajag: „veiksmažodžio {b}”, „žodis {b}”)')
                LTW = {x.lower() for x in toks(c['es'] + ' ' + ' '.join(c['forms']))} | {'subjuntivo', 'indicativo', 'indefinido', 'imperfecto', 'gerundio', 'participio', 'infinitivo', 'imperativo', 'futuro'}
                for w in toks(t):
                    if len(w) > 3 and w[:1].islower() and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):
                        for suf in LSUF:
                            b = w[:-len(suf)]
                            if w.endswith(suf) and len(b) > 1 and b not in GR_LETTERS and (b in S or len(b) > 2 and {b + 'o', b + 'a'} & LTW):
                                R('E', f'{k}: lietuviešu galotne pie spāņu vārda „{w}” (vajag: „veiksmažodis …”, „žodis …”, „subjuntivo nuosaka”)'); break
                if not k.startswith('examples') and not k.endswith('.example'):
                    BARE = r'(ir|o|su|tu|dar|mano|mes|para|ten|tos|jo|a|y|e|u|de|se|si|la|lo|le|me|te|no|en|el|mi|un|ha|he|da|es|ya|al|sala|nota)'
                    for m in re.finditer(r'^Pagrindinė mintis:\s+' + BARE + r'\s+([^\W\d_]+|—|–)', t):
                        if m.group(1) in S and m.group(2).lower() not in S and not ES(m.group(2)):
                            R('W', f'{k}: kails spāņu „{m.group(1)}” aiz „Pagrindinė mintis:” — „prielinksnis/įvardis/veiksmažodis {m.group(1)} …”')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Nn]e|[Oo]|[Ii]r|[Aa]r|[Aa]rba|[Kk]aip|[Bb]et|[Nn]ei|[Tt]ik|[Yy]ra)\s+|\()' + BARE + r'(?=[.:,;)!?]|\s[—–(]|\s(?:arba|ir|bet|reiškia|yra|vartojam\w+)\s|$)', t):
                        if m.group(1) in S and m.group() not in lt:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā lietuviešu vārds — „prielinksnis {m.group(1)}”, „įvardis {m.group(1)}”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
                    for m in re.finditer(r'(?<![^\W\d_])(be|iš|nuo|po|prie|iki|dėl|prieš|į|apie|už|pagal|tarp|vietoj|per|su|ant)\s+([a-záéíóúüñ]+)(?![^\W\d_\-])', t, flags=re.I):
                        v = m.group(2)
                        if v in S and (not SP(v) or v in ('ir', 'o', 'tu', 'dar', 'mes', 'para', 'ten', 'tos', 'se', 'de', 'a', 'si', 'la', 'lo', 'le', 'no', 'en', 'el')) and m.group(1) not in S and m.group() not in lt \
                                and not (m.group(1) == 'su' and re.search(r'[Nn]epainio[kj]\w*[^.:;]{0,60}$|painioja\w*[^.:;]{0,50}$|painioti[^.:;]{0,50}$', t[:m.start()])):
                            R('W', f'{k}: lietuviešu prievārds tieši pirms spāņu vārda — vajag terminu locījumā („po prielinksnio {v}”, „su veiksmažodžiu {v}”): …{t[max(0, m.start() - 20):m.end() + 12]}…')
                try:
                    import lt_ord
                except ImportError:
                    sys.path.insert(0, os.path.join(HERE, 'claude_threads')); import lt_ord
                REQ = {'be': {'K'}, 'iš': {'K'}, 'nuo': {'K'}, 'iki': {'K'}, 'prie': {'K'}, 'dėl': {'K'}, 'tarp': {'K'}, 'vietoj': {'K'}, 'šalia': {'K'}, 'ant': {'K'}, 'virš': {'K'}, 'anot': {'K'}, 'pasak': {'K'},
                       'į': {'G'}, 'apie': {'G'}, 'pagal': {'G'}, 'pas': {'G'}, 'per': {'G'}, 'prieš': {'G'}, 'pro': {'G'}, 'aplink': {'G'}, 'su': {'Įn'}, 'ties': {'Įn'}, 'po': {'K', 'G', 'Įn'}, 'už': {'K', 'G'}}
                for m in re.finditer(r'(?<![^\W\d_-])(' + '|'.join(REQ) + r')\s+([^\W\d_]+)(?![^\W\d_-])', t, flags=re.I):
                    p0, v = m.group(1).lower(), m.group(2)
                    if v.lower() in S: continue
                    bad = None
                    for q in re.finditer(r'\s*([^\W\d_]+|[^\w\s]|\d+)', t[m.end(1):m.end(1) + 120]):  # kilmininko virkne: „apie pastato nugriovimą”
                        v = q.group(1)
                        if not v.isalpha() or v.lower() in S or v.lower() in ('tai', 'tam', 'toli', 'čia', 'kur', 'pat', 'tiek', 'kiek', 'ten', 'tada', 'dabar', 'šiol', 'tol', 'ne', 'nei', 'ir', 'kai', 'daug', 'labai', 'tik', 'jau', 'maždaug', 'šimtą', 'šimtas', 'tūkstantis', 'arti', 'pusę', 'kitados', 'aukšto', 'mažai', 'seniai', 'anksti', 'vėlai'): break
                        an = lt_ord.look(v); cs = {x[4] for x in an if x[4]}
                        if not an or not all(x[4] for x in an) or v.lower() in ('kelis', 'kelias') or p0 == 'per' and any(x[1].startswith(('īp', 'nev')) for x in an) or re.search(r'dam(?:as|a|i|os)$', v): break  # „per didelis”, „prieš valgydamas”
                        if cs & REQ[p0]: break
                        if 'K' not in cs: bad = v; break
                    if bad and not re.search(r'(?:iau|ai)$', bad):
                        R('W', f'{k}: locījums aiz prievārda „{p0}” (vajag {"/".join(sorted(REQ[p0]))}): …{t[max(0, m.start() - 15):m.end() + 30]}…')
                for m in re.finditer(r'(?<![^\W\d_])([^\W\d_]+) (kad|nes|jei|jeigu|nors|kadangi|kuris|kuri|kurie|kurios|kurį|kurią|kuriam|kuriai|kuriame|kurioje|kuriuo|kuria|kuriuos|kurias|bet|tačiau)(?= [^\W\d_])', t):
                    if m.group(1).lower() not in ('ir', 'o', 'kad', 'ne', 'tik', 'bet', 'arba', 'net', 'ar', 'vien', 'todėl', 'kai', 'nebent', 'ypač', 'būtent', 'tada', 'taip', 'tam', 'kol', 'vis', 'nei', 'iš', 'į', 'su', 'be', 'už', 'po', 'prie', 'per', 'dėl', 'nuo', 'apie', 'pas', 'jungtukas', 'jungtuko', 'jungtuką', 'jungtuku', 'žodis', 'žodžio', 'žodį', 'žodžiu', 'lietuviškas', 'lietuvišką', 'lietuviško', 'lietuviškai', 'reiškia', 'kaip', 'tai', 'nesvarbu', 'nežinia', 'turbūt', 'galbūt', 'juolab', 'tarsi', 'lyg', 'tarp', 'iki', 'ant', 'prieš', 'atitinka', 'kai', 'kas', 'bet', 'dabar') \
                            and not (m.group(2).startswith('kur') and m.group(1).lower() in ('bet', 'kai')) and m.group(1).lower() not in S \
                            and not (m.group(2) == 'nors' and re.match(r'(?:k[aąou]\w{0,2}|kieno|kok\w+|kur\w*|kada|kaip|kiek|kelint\w+|katr\w+)$', m.group(1).lower())) and not (m.group(2) == 'bet' and re.match(r' (?:k[aąou]\w{0,2}|kok\w+|kur\w*|kada|kaip|kuri\w*)(?![^\W\d_])', t[m.end():])):
                        R('W', f'{k}: trūkst komata pirms „{m.group(2)}”: …{t[max(0, m.start() - 15):m.end() + 15]}…')
                for m in re.finditer(r'(?<![^\W\d_])kad (?:ne)?([^\W\d_]+ti|[^\W\d_]+tis)(?![^\W\d_])', t):
                    an = lt_ord.look(m.group(1)) or lt_ord.look(re.sub('is$', '', m.group(1)))
                    if (any(x[3] == 'bendratis' for x in an) or not an and SP(m.group(1))) and not re.match(r'[^.,;!?]*(?<![^\W\d_])(?:reik|gal|tur|nor|sunk|leng|svarb|tek|draud|verta|privalo|pavyk|būt|laik|malon|blog|ger|metas|teks|nustoj|pradė|ketin|bijo|mėgst|patin|yra)', t[m.end():]):
                        R('W', f'{k}: „kad” + bendratis — vajag tariamoji („kad nusipirktų”) vai bendratis bez kad: …{t[max(0, m.start() - 20):m.end() + 15]}…')
                if re.search(r'“[^\s.,;:!?)—–“‘\]…]|(?:^|[\s(])“[^\W\d_]', t): R('W', f'{k}: atverošās pēdiņas jābūt „ (…“ tikai beigās): {t[:70]}')
                if '‚' in re.sub(r'„[^“]*“', '', t): R('W', f'{k}: ‚…‘ ārpus „…“ (jābūt „…“): {t[:70]}')
                if ' — ' in t: R('W', f'{k}: domuzīme „—” (lietuviski „–”): {t[:60]}')
            if cfg.get('huv2'):  # hu: galotne pie spāņu vārda, a/az, kails spāņu vārds, komati, skaitlis + vienskaitlis, igekötő pēc nem
                HO = hu_ord()
                HSUF = ('ként', 'ból', 'ből', 'ról', 'ről', 'tól', 'től', 'hoz', 'hez', 'höz', 'nál', 'nél', 'nak', 'nek', 'val', 'vel', 'ban', 'ben', 'ért', 'kor', 'jük', 'juk', 'nyi', 'ba', 'be', 'ra', 're', 'ig', 'on', 'en', 'ön', 'ot', 'et', 'öt', 'at', 'ok', 'ek', 'ök', 'ja', 'je', 'ás', 'os', 'es', 'ös', 't', 'n', 'k', 'i', 's')
                HTW = S | {'subjuntivo', 'indicativo', 'indefinido', 'imperfecto', 'gerundio', 'participio', 'infinitivo', 'imperativo', 'futuro', 'condicional', 'presente', 'perfecto', 'pluscuamperfecto'} | {w.lower() for w in toks(lt) if len(w) > 1 and ES(w) and not SP(w)}
                HTW -= {'paella', 'flamenco', 'tapas', 'siesta', 'churro', 'gazpacho', 'tortilla', 'sangría', 'torero', 'matador', 'sombrero'}  # ungāru aizguvumi — piedēklis pareizs (paellát)
                def hbase(b): return {b, b[:-1] + {'á': 'a', 'é': 'e', 'ó': 'o', 'í': 'i', 'ú': 'u'}.get(b[-1], b[-1])} if b else set()
                for m in re.finditer(r'(?=(?<![^\W\d_])([a-záéíóúüñ]{2,}) a ([a-záéíóúüñ]{2,})(?![^\W\d_]))', lt):  # spāņu a nejauši pārvērsts ungāru artikulā („poner az hervir”)
                    if ES(m.group(1)) and ES(m.group(2)) and f'{m.group(1)} az {m.group(2)}' in t: R('E', f'{k}: sabojāta spāņu frāze „{m.group(1)} az {m.group(2)}” (jābūt „{m.group(1)} a {m.group(2)}”)')
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-záéíóöőúüű]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and hbase(b.lower()) & HTW and len(b) > 1 and b.lower() not in GR_LETTERS) or m.group() in lt or SP(b) and SP(m.group()): continue
                    if sep != '-' or suf in HSUF or re.fullmatch(r'([bcdfghjklmnprstvz]{1,2})[ae]l', suf) or re.fullmatch(r'(?:sz|zs|cs|ny|ly|gy)(?:[ae]l)', suf): R('E', f'{k}: ungāru galotne pie spāņu vārda „{m.group()}” (vajag: „a {b} ige”, „a {b} igével”, „a {b} szót”)')
                for w in toks(t):
                    if len(w) > 3 and w[:1].islower() and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):
                        for suf in HSUF + tuple(x * 2 + v + 'l' for x in 'rnlszd' for v in 'ae'):
                            b = w[:-len(suf)]
                            if suf[-1] == 'l' and len(suf) == 4 and suf[0] == suf[1]: b += suf[0]
                            if w.endswith(suf) and len(b) > 2 and hbase(b) & HTW:
                                R('E', f'{k}: ungāru galotne pie spāņu vārda „{w}” (vajag: „a … ige/szó” + galotne, „indefinido alak”, „subjuntivo módban”)'); break
                for m in re.finditer(r'(?<![^\W\d_])([Aa]z?) ([„»¡¿]*)([^\W_]+)(?![^\W\d_])', t):  # a/az pēc izrunas
                    art, w = m.group(1).lower(), m.group(3); l0 = w.lower(); esw = l0 in HTW and not SP(w) or l0 in ('hacer', 'haber', 'hay', 'hasta', 'he', 'ha', 'hace')
                    if art == 'a' and t[m.end():m.end() + 1] == '-' and len(l0) < 3: continue
                    if ES(w) and m.group() in lt: continue  # spāņu frāze „voy a estudiar”
                    if w.isdigit(): vow = w[0] == '5' or w in ('1',) or (w[0] == '1' and len(w) in (4, 7))
                    elif len(l0) == 1 and t[m.end():m.end() + 1] != '’': vow = l0 in 'aáeéiíoóöőuúüűflmnñrsxy'
                    elif esw and l0.startswith('h'): vow = not re.match('h(?:ie|ue|ia|ui)', l0)
                    elif l0.startswith('y'): vow = False
                    else: vow = l0[0] in 'aáeéiíoóöőuúüű'
                    if art == 'az' and (l0 in ('nem', 'spanyolul', 'nálam', 'nálad', 'nála') or '¿' in (m.group(2) or '') or '¡' in (m.group(2) or '')) and (l0[0] != 'h' or '¿' in m.group(2) or '¡' in m.group(2)): continue
                    if l0 == 'ha' and '„' in (m.group(2) or ''): continue
                    if art == 'a' and vow: R('W', f'{k}: „a” patskaņa priekšā — „az {w}”: …{t[max(0, m.start() - 10):m.end() + 12]}…')
                    elif art == 'az' and not vow and (esw or any(x['pos'].startswith('noun') for x in HO.look(w)) and not any(x['pos'] in ('adv', 'conj', 'vrb') for x in HO.look(w))): R('W', f'{k}: „az” līdzskaņa priekšā — „a {w}”: …{t[max(0, m.start() - 10):m.end() + 12]}…')
                if not k.startswith('examples') and not k.endswith('.example'):
                    BARE = r'(de|se|más|van|el|mi|ti|te|ha|le|este|no|nos|ver|mire|tan|mar|sí|a|y|o|e|u|es|la|lo)'
                    if (m := re.search(r'^A lényeg:\s+' + BARE + r'\s+([^\W\d_]+|–)', t)) and m.group(1) in S and m.group(2).lower() not in S and not ES(m.group(2)):
                        R('W', f'{k}: kails spāņu „{m.group(1)}” aiz „A lényeg:” — „a/az {m.group(1)} elöljárószó/névmás/szó …”')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Éé]s|[Vv]agy|[Nn]em|[Mm]int|[Dd]e|[Cc]sak|[Hh]anem|[Ii]nkább)\s+|\()' + BARE[:-1] + r')(?=[.:,;)!?]|\s[–(]|\s(?:és|vagy|jelentése|is)\s|$)', t):
                        if m.group(1) in S and m.group() not in lt: R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā ungāru vārds — „a(z) {m.group(1)} elöljárószó/névmás/szó”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
                if m := re.search(r'(?<![^\W\d_])(?:igével|igékkel) (?!fejez|mond|írj|kérdez|él|alkot|képez|használ)(?:nem )?[^\W\d_]+(?:unk|ünk|juk|jük)(?![^\W\d_])', t): R('W', f'{k}: kalks „X-et a … igével nyitunk/töltünk ki” → „X nyitására a … igét használjuk”: …{t[max(0, m.start() - 35):m.end()]}…')
                if m := re.search(r'(?<![^\W\d_])(?:[Vv]éghezv\w+|[Aa]z [^\W\d_]{1,2} betű(?:vel|kapcsolattal) (?:írjuk|és))', t): R('W', f'{k}: „{m.group()}” — véghez visz atsevišķi (AkH 12); „a szót x betűvel írjuk”')
                if m := re.search(r'(?<![^\W\d_])[Aa]nyád(?:at|nak|dal|ra|ról|hoz)?(?![^\W\d_])', t): R('W', f'{k}: „{m.group()}” skan rupji — „anyukád”')
                if not k.startswith('examples') and not k.endswith('.example'):
                    if m := re.search(r'(?<![Aa] )(?<!visszaható )(?<![^\W\d_])[Ss]e névmás\w*', t): R('W', f'{k}: „{m.group()}” bez artikula — „a se névmás…”: …{t[max(0, m.start() - 15):m.end() + 5]}…')
                    if (m := re.search(r'(?<![^\W\d_])([a-záéíóúüñ]+) a jelentése', t)) and m.group(1) in HTW and m.group(1) not in ('se', 'de'): R('W', f'{k}: artikuls jāliek PIRMS spāņu frāzes („az asombrar a alguien jelentése”): …{t[max(0, m.start() - 25):m.end()]}…')
                    if m := re.search(r'(?<![^\W\d_])(?:aki|ami(?!kor)|amely|amelyik)\w*[^.;()]{0,12}\(kötőszó|(?:quien|el cual|cuyo) kötőszó', t): R('W', f'{k}: aki/ami/amely, quien = vonatkozó névmás, ne kötőszó: …{m.group()}…')
                    for m in re.finditer(r'[,;–] de (a|el|la|los|las|un|una|en|con|pie|mi|su|tu|que|no|se|lo)(?= [^\W\d_])', t):
                        nx = re.match(r' ([^\W\d_]+)', t[m.end():]).group(1)
                        if ES(nx) and not SP(nx) and m.group() not in lt and (m.group(1) != 'a' or nx in ('pie', 'caballo', 'la', 'las', 'los', 'partir', 'veces', 'menudo')): R('W', f'{k}: ungāru „de” spāņu vārdu priekšā lasās spāniski — „viszont”/„pedig”: …{t[max(0, m.start() - 15):m.end() + 15]}…')
                for m in re.finditer(r'(?<![^\W\d_])([^\W\d_]+) (hogy|mert|mivel|aki|akit|akik|akinek|akivel|ami|amit|amik|aminek|amivel|amely|amelyet|amelyek|amelynek|amellyel|amelyben|amikor|ahol|ahova|ahová|ahonnan|amíg|mielőtt|miután|mintha|nehogy|hanem|mint|ha|habár|noha|míg|bár)(?= [^\W\d_„])', t):
                    pv, cj = m.group(1).lower(), m.group(2)
                    if pv in S and not SP(pv) and (cj in ('ha', 'mint') or True) and ES(cj): continue
                    if pv in ('és', 'vagy', 'de', 'hogy', 'mint', 'mert', 'ha', 'sem', 'se', 'csak', 'még', 'mintsem', 'a', 'nem', 'meg', 'akár', 'illetve', 'valamint', 'ahogy', 'attól', 'kivéve', 'főleg', 'különösen', 'például', 'pont', 'éppen', 'épp', 'mivel', 'bár', 'szó', 'kötőszó') or cj == 'mint' and pv in ('több', 'kevesebb', 'annyi') or cj == 'bár' and m.group(1)[0].isupper(): continue
                    R('W', f'{k}: trūkst komata pirms „{cj}”: …{t[max(0, m.start() - 15):m.end() + 15]}…')
                for m in re.finditer(r'(?<![^\W\d_])(két|kettő|három|négy|öt|hat|hét|nyolc|kilenc|tíz|húsz|harminc|száz|ezer|sok|néhány|hány|pár|kevés|minden|több|számos|ennyi|annyi|mennyi) ([^\W\d_]+)(?![^\W\d_])', t, flags=re.I):
                    an = [x for x in HO.look(m.group(2)) if x['pos'] in ('noun',) and not x['ds']]
                    if m.group(2).lower() not in S and an and all('PLUR' in x['inf'] and not any(y.startswith('POSS') for y in x['inf']) for x in an) and len(an) == len(HO.look(m.group(2))): R('W', f'{k}: skaitlis/daudzums + vienskaitlis („két könyv”, „sok ember”): …{m.group()}…')
                for m in re.finditer(r'(?<![^\W\d_])([Nn]em|[Nn]e|[Ss]enki sem|[Ss]emmi sem|[Ss]oha nem|[Ss]oha ne) ([^\W\d_]+)(?![^\W\d_])', t):
                    an = HO.look(m.group(2))
                    if an and m.group(2).lower() not in S and all(x['pre'] and x['pos'] == 'vrb' and 'INF' not in ''.join(x['inf']) for x in an) and HO.verbs(m.group(2)): R('W', f'{k}: pēc „{m.group(1)}” igekötő aiz darb. vārda („nem írta meg”): …{t[max(0, m.start() - 5):m.end() + 12]}…')
                for m in re.finditer(r'(?:^|[.!?–„] ?)((?:De |És )?(?:Ki|Kit|Mi|Mit|Hol|Hova|Hová|Honnan|Mikor|Miért|Hogyan|Hogy|Hány|Melyik|Mennyi|Mennyit|Mennyibe)) ([^\W\d_]+)(?=[^.!?]*\?)', t):
                    an = HO.look(m.group(2))
                    if an and m.group(1) != 'Hogy' and all(x['pre'] and x['pos'] == 'vrb' and 'INF' not in ''.join(x['inf']) for x in an) and HO.verbs(m.group(2)): R('W', f'{k}: pēc jautājuma vārda igekötő aiz darb. vārda („Mikor jött meg?”): …{m.group()}…')
                if '»' in re.sub(r'„[^”]*”', '', t): R('W', f'{k}: »…« ārpus „…” (jābūt „…”): {t[:70]}')
                if t.count('„') != t.count('”'): R('W', f'{k}: nesabalansētas pēdiņas „…”: {t[:70]}')
                if ' — ' in t: R('W', f'{k}: domuzīme „—” (ungāriski „–”): {t[:60]}')
            if cfg.get('etv2'):  # et: galotne pie spāņu vārda, kaassõna + spāņu vārds bez termina, kails me/te/mis…, locījums aiz kaassõna, skaitlis + osastav, komati
                EO = et_ord()
                ESUF = ('desse', 'dest', 'dele', 'delt', 'dega', 'deks', 'deta', 'isse', 'ist', 'ile', 'ilt', 'iks', 'ini', 'ina', 'ita', 'iga', 'sse', 'ide', 'del', 'des', 'st', 'le', 'lt', 'ks', 'ni', 'na', 'ta', 'ga', 'de', 'id', 'is', 'il', 'it', 'i', 'd', 's', 't', 'l')
                for m in re.finditer(r"(?<![^\W\d_\-])([^\W\d_]+)(['’\-])([a-zõäöüšž]+)(?![^\W\d_])", t):
                    b, sep, suf = m.groups()
                    if not (b[:1].islower() and b.lower() in S and len(b) > 1 and b.lower() not in GR_LETTERS) or m.group() in lt: continue
                    if sep != '-' or suf in ESUF: R('E', f'{k}: igauņu galotne pie spāņu vārda „{m.group()}” (vajag: „tegusõna {b}”, „tegusõnaga {b}”, „eessõna {b} järel”)')
                ETW = S | {'subjuntivo', 'indicativo', 'indefinido', 'imperfecto', 'gerundio', 'participio', 'infinitivo', 'imperativo', 'futuro', 'condicional'}
                for w in toks(t):
                    if len(w) > 3 and w[:1].islower() and w.lower() not in S and not ES(w) and not SP(w) and w not in set(toks(lt)):
                        for suf in ESUF:
                            b = w[:-len(suf)]
                            if w.endswith(suf) and len(b) > 2 and b in ETW:
                                R('E', f'{k}: igauņu galotne pie spāņu vārda „{w}” (vajag: „tegusõna …”, „sõna …”, „indefinido vormis”)'); break
                if not k.startswith('examples') and not k.endswith('.example'):
                    BARE = r'(me|te|mis|tal|las|tema|era|vale|no|a|y|e|o|u|de|se|si|la|lo|le|en|el|mi|un|ha|he|da|es|ya|al|su|tu|sala|ala|aula|para)'
                    for m in re.finditer(r'^Põhiidee:\s+' + BARE + r'\s+([^\W\d_]+|—|–)', t):
                        if m.group(1) in S and m.group(1) in ('me', 'te', 'mis', 'tal', 'las', 'tema', 'era', 'vale', 'no', 'a', 'e', 'o', 'sala', 'ala', 'aula') and m.group(2).lower() not in S and not ES(m.group(2)):
                            R('W', f'{k}: kails spāņu „{m.group(1)}” aiz „Põhiidee:” — „eessõna/asesõna/sõna {m.group(1)} …”')
                    for m in re.finditer(r'(?:(?<![^\W\d_])(?:[Ee]i|[Jj]a|[Vv]õi|[Nn]agu|[Aa]ga|[Ee]ga|[Aa]inult|[Oo]n|[Mm]itte)\s+|\()(me|te|mis|tal|las|tema|era|vale|no|ala|sala|aula)(?=[.:,;)!?]|\s[—–(]|\s(?:ja|või|aga|tähendab|on)\s|$)', t):
                        if m.group(1) in S and m.group() not in lt:
                            R('W', f'{k}: kails spāņu „{m.group(1)}” lasās kā igauņu vārds — „asesõna {m.group(1)}”, „sõna {m.group(1)}”: …{t[max(0, m.start() - 20):m.end() + 5]}…')
                    for m in re.finditer(r'(?<![^\W\d_])(koos|ilma|pärast|enne|peale|kuni|alates)\s+([a-záéíóúüñ]+)(?![^\W\d_\-])', t, flags=re.I):
                        v = m.group(2)
                        if v in S and (not SP(v) or v in ('me', 'te', 'se', 'de', 'a', 'la', 'no', 'mis', 'las')) and m.group() not in lt:
                            R('W', f'{k}: igauņu eessõna tieši pirms spāņu vārda — vajag terminu locījumā („koos eessõnaga {v}”, „ilma asesõnata {v}”, „pärast tegusõna {v}”): …{t[max(0, m.start() - 20):m.end() + 12]}…')
                    for m in re.finditer(r'(?<![^\W\d_])(?:([^\W\d_]+)\s+)?([a-záéíóúüñ]+)\s+(järel|järele|ees|ette|taga|asemel|asemele|abil|kohta|puhul|tõttu|jaoks|kaudu|kõrval|kõrvale|vahel|vahele|juures|juurde|külge|lõpus|lõppu)(?![^\W\d_])', t):
                        pv, v = m.group(1) or '', m.group(2)
                        if v in S and not SP(v) and not (EO.cases(pv) & {'sg g', 'pl g'} or pv.lower() in S or pv.lower() in ('ja', 'või', 'ning', 'ega')) and m.group() not in lt:
                            R('W', f'{k}: spāņu vārds + tagasõna bez termina omastavā („eessõna {v} {m.group(3)}”, „tegusõna {v} {m.group(3)}”): …{t[max(0, m.start() - 15):m.end() + 10]}…')
                REQ = {'ilma': {'sg ab', 'pl ab'}, 'koos': {'sg kom', 'pl kom'}, 'enne': {'sg p', 'pl p'}, 'alates': {'sg el', 'pl el'}, 'keset': {'sg p', 'pl p'}, 'mööda': {'sg p', 'pl p'}, 'kuni': {'sg ter', 'pl ter'}, 'vastu': {'sg p', 'pl p'}}
                for m in re.finditer(r'(?<![^\W\d_-])(' + '|'.join(REQ) + r')\s+(?=[^\W\d_])', t, flags=re.I):
                    p0 = m.group(1).lower()
                    if p0 in ('vastu', 'mööda', 'kuni') and re.search(r'[^\W\d_]\s$', t[:m.start()]) and p0 != 'kuni': continue  # tagasõna / ühendtegusõna
                    ok0 = None; last = ''
                    for q in re.finditer(r'\s*([^\W\d_]+(?:-[^\W\d_]+)*|[^\w\s]|\d+)', t[m.end():m.end() + 90]):
                        v = q.group(1)
                        if not v[:1].isalpha() or v.lower() in S: break
                        cs = EO.cases(v)
                        if cs & REQ[p0]: ok0 = True; break
                        if not cs or not cs & {'sg g', 'pl g', 'sg n'} : ok0 = ok0 if not cs else False; last = v; break
                        last = v
                    if ok0 is False and last.lower() not in ('et', 'kui', 'seda', 'siis', 'hiljem', 'ka', 'mitte'):
                        R('W', f'{k}: locījums aiz „{p0}” (vajag {"/".join(sorted(x[3:] for x in REQ[p0] if x[:2] == "sg"))}): …{t[max(0, m.start() - 15):m.end() + 30]}…')
                for m in re.finditer(r'(?<![^\W\d_])(kaks|kolm|neli|viis|kuus|seitse|kaheksa|üheksa|kümme|sada|mitu|kakskümmend|kolmkümmend|\w+teist) ([^\W\d_]+)(?![^\W\d_])', t, flags=re.I):
                    cs = EO.cases(m.group(2))
                    if m.group(2).lower() not in S and cs and not cs & {'sg p'} and all(a[1] in 'SA' for a in EO.look(m.group(2))) and (cs & {'sg n', 'pl n', 'pl p'}) and not re.search(r'(?:kell|pool|veerand|numbe\w+|aastal|klass\w*)\s*$', t[:m.start()]):
                        R('W', f'{k}: skaitlis + ainsuse osastav („kolm raamatut”): …{m.group()}…')
                for m in re.finditer(r'(?<![^\W\d_])([^\W\d_]+) (et|sest|kuna|kuigi|ehkki|kes|kelle|keda|kellel|kellele|kellega|kellest|mille|millel|millele|millest|milles|millega|kuid|vaid|kuhu|kust|millal)(?= [^\W\d_])', t):
                    if m.group(1).lower() not in ('ja', 'ning', 'või', 'ega', 'ehk', 'aga', 'kuid', 'vaid', 'et', 'nii', 'selleks', 'seepärast', 'sellepärast', 'ilma', 'vaatamata', 'sidesõna', 'sidesõnaga', 'sidesõnata', 'asesõna', 'küsisõna', 'sõna', 'sõnaga', 'sõnu', 'ükskõik', 'mitte', 'ainult', 'ka', 'kui', 'siis', 'nagu', 'eriti', 'olgu', 'peaasi', 'tähendab', 'selle', 'see', 'on', 'näiteks', 'just', 'isegi', 'enne', 'pärast', 'üle', 'alles', 'koos', 'vastab', 'eestikeelne', 'eesti', 'mis', 'kes', 'igal', 'a', 'nimelt'):
                        R('W', f'{k}: trūkst komata pirms „{m.group(2)}”: …{t[max(0, m.start() - 15):m.end() + 15]}…')
                if not k.startswith('examples') and not k.endswith('.example'):  # citēts ma-tegevusnimi kā teikuma priekšmets: „Ostlema minema“ on ir de compras
                    for m in re.finditer(r'(?:^|(?<=[.;:,–] ))([^„“.;:,–]*?([^\W\d_]+ma)) (?:on|tähendab|öeldakse) (?:hispaania keeles )?([^\W\d_]+)', t):
                        an = EO.look(m.group(2))
                        if any(a[2] == 'ma' for a in an) and (m.group(3).lower() in S or ES(m.group(3)) and not SP(m.group(3))):
                            R('W', f'{k}: ma-tegevusnimi teikuma priekšmetā — pēdiņās („Ostlema minema“ on …): …{m.group()}…')
                    if m := re.search(r'(?<![^\W\d_])(?:[Ii]nimese|[Ii]siku|[Ss]õiduki|[Ll]ooma|[Kk]oha) ees(?![^\W\d_])[^.;:]{0,60}eessõna', t): R('W', f'{k}: „{m.group()}” — divdomīgi (= cilvēka priekšā): „Inimest tähistava sihitise ees …” / „Kellega …, näitab eessõna …”')
                    if m := re.search(r'(?:^|[.;:] )(?:Kel\w+|Mil\w+|Keda|Mida|mil\w+|kel\w+)(?: (?:või|ja) \w+)?(?: (?:vastu|eest|üle|pärast|järgi|otsa|kohta|peale|juurde|poole|jaoks|\([^)]*\)))*, näitab', t): R('W', f'{k}: aprauts „{m.group()}” — ar darbības vārdu: „Mille vastu protesteeritakse, näitab …”')
                    if m := re.search(r'(?:^|[.!?] )Väga ebareeglipära\w+:', t): R('W', f'{k}: aprauts teikums „{m.group().strip()}” → „Tegusõna on väga ebareeglipärane:”')
                if re.search(r'“[^\s.,;:!?)—–“»\]…-]|(?:^|[\s(])“[^\W\d_]', t): R('W', f'{k}: atverošās pēdiņas jābūt „ (…“ tikai beigās): {t[:70]}')
                if '«' in re.sub(r'„[^“]*“', '', t): R('W', f'{k}: «…» ārpus „…“ (jābūt „…“): {t[:70]}')
                if ' — ' in t: R('W', f'{k}: domuzīme „—” (igauniski „–”): {t[:60]}')
            if cfg.get('svsuf'):  # sv: V2 — pēc teikuma sākumā stāvoša apstākļa vajag inversiju („I går såg jag”, ne „I går jag såg”); perfekt + noteikts pagātnes laiks
                for m in re.finditer(r'(?:^|[.!?»”]\s+|:\s+)((?:I går|I dag|I morgon|I kväll|I förrgår|Nu|Ofta|Därför|Ibland|Alltid|Aldrig|Efter det|Förra året|Förra veckan|I fjol|Snart|Redan|Här|Där|Tyvärr|Kanske|Plötsligt|Till slut|Först|Senare)\s+(?:jag|du|han|hon|vi|ni|de|det|man|den)\s+[a-zåäö]+)', t):
                    R('W', f'{k}: V2 — pēc apstākļa teikuma sākumā vajag inversiju („I går såg jag”): „{m.group(1)}”')
                if re.search(r'(?<![^\W\d_])(?:har|hade inte|har inte)(?![^\W\d_])[^.!?;]{0,40}(?<![^\W\d_])(?<!sedan )(?<!ända )(?:i går|i förrgår|förra (?:året|veckan|månaden|sommaren)|i fjol|för \w+ \w+ sedan|år \d{4}|i \d{4})(?![^\W\d_])', t, flags=re.I) \
                        or re.search(r'(?:I går|I förrgår|Förra (?:året|veckan|månaden)|I fjol)\s+har\s', t):
                    R('W', f'{k}: perfekt (har + supinum) ar noteiktu pagātnes laika apstākli — zviedriski preteritum („I går åt jag”): {t[:80]}')
            if cfg.get('ijek') and (ij := ijek_words(t, SP)):
                R('W', f'{k}: iespējama ijekavica (ekavisks variants arī ir vārds) {ij}')
            if re.search(r'\b(\w+) \1\b', re.sub(r'\b(?:[Nn]ous nous|[Vv]ous vous|se se)\b', ' ', t) if cfg.get('frv2') else t, re.I): R('W', f'{k}: vārds divreiz: {t[:80]}')
            if len(lt) >= 25 and not (0.5 <= len(t) / len(lt) <= 2.0):
                R('W', f'{k}: garums {len(t)}/{len(lt)}: {t[:70]}')
            # Hunspell: mērķvalodas vārds vai spāņu vārds no kartītes / LV teksta
            lv_es = {w.lower() for w in toks(lt) if ES(w)}
            lv_same = set(toks(lt))  # burtiski no LV teksta (spāņu kļūdainās formas, zilbes) — LV vārdus ķer LV burtu/vārdu pārbaude
            unk = [w for w in toks(t) if not SP(w) and w.lower() not in S and w.lower() not in lv_es and w not in lv_same
                   and not (cfg.get('agglut') and re.search(r"['’]", w) and w[:1].isupper()
                            and (re.split(r"['’]", w)[0].lower() in S or ES(re.split(r"['’]", w)[0])))]
            if cfg.get('ltv2'):  # lt: spāņu īpašvārds ar lietuviešu galotni (Juanas, Juano, Maríos) — pareizi
                unk = [w for w in unk if not (w[:1].isupper() and any(w.lower().startswith(x.rstrip('a')) and len(x) > 2 and len(w) - len(x.rstrip('a')) <= 4 for x in S))]
            if cfg.get('etv2'):  # et: spāņu īpašvārds ar igauņu galotni (Juanile, Anaga, Lópezi) — pareizi
                unk = [w for w in unk if not (w[:1].isupper() and any(w.lower().startswith(x) and len(x) > 2 and len(w) - len(x) <= 5 for x in S))]
            if cfg.get('rov2'):  # ro: spāņu īpašvārds ar rumāņu galotni (Anei, Maríei, Madridului) — pareizi
                unk = [w for w in unk if not (w[:1].isupper() and any(w.lower().startswith(x[:-1]) and len(x) > 2 and len(w) - len(x) <= 4 for x in S))]
            if cfg.get('sqv2'):  # sq: spāņu īpašvārds ar albāņu galotni (Juanin, Anës, Marías, Lópezit) — pareizi
                unk = [w for w in unk if not (w[:1].isupper() and any(w.lower().startswith(x[:-1]) and len(x) > 2 and len(w) - len(x) <= 3 for x in S))]
            if cfg.get('huv2'):  # hu: spāņu īpašvārds ar ungāru galotni (Juannak, Anával, Lópezzel) — pareizi
                unk = [w for w in unk if not (w[:1].isupper() and any(w.lower().startswith(x[:-1]) and len(x) > 2 and len(w) - len(x) <= 6 for x in S))]
            if cfg.get('elis'):  # it: itāļu artikuls + spāņu termins (nell'indefinido, l'imperfecto) — pareizi
                unk = [w for w in unk if not ("'" in w and w.split("'", 1)[0].lower() in SP.elis and (w.split("'", 1)[1].lower() in S or ES(w.split("'", 1)[1])))]
            if unk: R('W', f'{k}: Hunspell {l} nepazīst {unk}')
            # spāņu vārdi no LV teksta jāpatur
            lost = [w for w in toks(lt) if len(w) > 3 and w.lower() in S and not SP(w) and not whole(t, w) and not whole(t, w.lower())]
            if lost and not k.startswith(('translation', 'comparison')):
                R('W', f'{k}: pazuduši spāņu vārdi {sorted(set(lost))}')
        # 3. saskaņa ar 4. posma glosu
        g = gid.get(cid) or ges.get(c['es'])
        st = cfg.get('strip', r'(to|a|an|the)')
        if g and not (norm_alts(g, st) & norm_alts(c['translation'], st)):
            R('W', f'translation „{c["translation"]}” ≠ glosa „{g}”')
        # 4. akcenti
        A = c.get('sectionAccents')
        if not isinstance(A, dict): R('E', 'nav sectionAccents'); continue
        def acc_check(where, rules, text, allowed, src=None):
            if rules in (None, {}): return
            if not isinstance(rules, dict): R('E', f'{where}: akcenti nav objekts'); return
            tc_ = text; NW = nblue if cfg.get('lbv2') else nwhole
            if cfg.get('ptv2') or cfg.get('itv2') or cfg.get('frv2') or cfg.get('lbv2'):  # violetais „«programa»” sedz portugāļu vārdu — zilais „programa” to neiekrāso (fin_pt/homograph_pt.py, fin_it/homograph_it.py)
                for x in rules.get('purple', []) or []:
                    if '«' in str(x): tc_ = tc_.replace(x, ' ')
            if cfg.get('sqv2') or cfg.get('lbv2'):  # sq, lb: violetais „„radio“” (fin_sq/homograph_sq.py, fin_lb/homograph_lb.py)
                for x in rules.get('purple', []) or []:
                    if '„' in str(x): tc_ = tc_.replace(x, ' ')
            for col, terms in rules.items():
                if col == 'none' and terms is True: continue
                if col not in allowed: R('E', f'{where}: krāsa {col} nav atļauta'); continue
                if not isinstance(terms, list) or not terms: R('E', f'{where}.{col}: tukšs/nav saraksts'); continue
                for term in terms:
                    if not isinstance(term, str) or not term.strip(): R('E', f'{where}.{col}: tukšs termins'); continue
                    if not whole(text, term): R('E', f'{where}.{col}: „{term}” nav tekstā kā vesels vārds'); continue
                    tw = toks(term)
                    if col in ('blue', 'green'):
                        nes = [w for w in tw if w.lower() not in S and not ES(w)]
                        if nes: R('E', f'{where}.{col}: „{term}” nav spāņu ({nes})')
                        elif term.lower() in cfg.get('blue_e', ()) and src is not None and NW(tc_, term) > (blue_ref_n(l, cfg, cid, where, term, NW(src, term)) if cfg.get('blue_ref') else NW(src, term)):
                            R('E', f'{where}.{col}: „{term}” iekrāso {l} palīgvārdu — izņem no zilā (fin_{l}/blue_{l}.py) vai liec garāku spāņu virkni („{term} casa”)')
                        elif all(SP(w) for w in tw) and src is not None and NW(tc_, term) > NW(src, term):
                            R('W', f'{where}.{col}: „{term}” ir arī {l} vārds un tekstā ir biežāk nekā LV — vai neiekrāso {l} vārdu?')
                    if col == 'purple':
                        if cfg.get('huv2') and term.lower() in ('hogy', 'mint', 'nem', 'is', 'és', 'a', 'az', 'egy', 'van', 'hogy azt', 'meg', 'el') and term.lower() not in norm_alts(c['translation'], r'(?!)') and len(c['comparison'][0]) and term.lower() not in {y for x in c['comparison'] for y in norm_alts(x['meaning'], r'(?!)')}:
                            R('W', f'{where}.purple: viens palīgvārds „{term}” (saiklis kopā: „amellett, hogy”)')
                        if term.count('(') != term.count(')'): R('E', f'{where}.purple: „{term}” — nesabalansētas iekavas (sadali/izmet iekavu piezīmi)')
                        if all(w.lower() in S for w in tw) and not all(SP(w) for w in tw):
                            R('E', f'{where}.purple: „{term}” ir spāņu, nevis {l}')
                        else:
                            un = [w for w in tw if not SP(w)]
                            if un: R('W', f'{where}.purple: Hunspell nepazīst {un}')
        for sec, _ in SECTIONS:
            v = A.get(sec)
            if not isinstance(v, list) or len(v) != len(c[sec]):
                R('E', f'sectionAccents.{sec}: jābūt sarakstam ar {len(c[sec])} elementiem'); continue
            for i, r in enumerate(v):
                w = f'sectionAccents.{sec}[{i}]'
                if sec == 'examples':
                    if not isinstance(r, dict) or set(r) - {'es', 'lv'}: R('E', f'{w}: jābūt {{es, lv}}'); continue
                    acc_check(w + '.es', r.get('es'), c['examples'][i]['es'], {'blue'})
                    acc_check(w + '.lv', r.get('lv'), c['examples'][i]['lv'], {'purple'})
                    if not (r.get('es') or {}).get('blue'): R('W', f'{w}.es: nav zilā akcenta')
                    if not (r.get('lv') or {}).get('purple'):
                        if (r.get('lv') or {}).get('none') is True:
                            R('W', f'{w}.lv: violetā nav (none: true — tulkojumā tiešām nav atbilsmes)')
                        elif (r.get('es') or {}).get('blue'):
                            R('E', f'{w}.lv: spāņu teikumā ir zilais {r["es"]["blue"]}, bet tulkojumā nav violetā — iekrāso tā atbilsmi')
                        else: R('W', f'{w}.lv: nav violetā akcenta')
                elif sec == 'comparison':
                    if not isinstance(r, dict) or set(r) - {'word', 'meaning'}: R('E', f'{w}: jābūt {{word, meaning}}'); continue
                    if (r.get('word') or {}).get('green') != [c['comparison'][i]['word']]:
                        R('E', f'{w}.word: green jābūt [{c["comparison"][i]["word"]!r}]')
                    acc_check(w + '.meaning', r.get('meaning'), c['comparison'][i]['meaning'], {'purple'})
                    if not (r.get('meaning') or {}).get('purple'): R('W', f'{w}.meaning: nav violetā akcenta')
                else:
                    acc_check(w, r, c[sec][i], {'blue', 'green', 'purple'}, L[sec][i])
    return tc


def main():
    a = sys.argv[1:]
    if not a or a[0] not in LANG:
        sys.exit(__doc__ + f'\nValodas: {", ".join(LANG)}')
    l = a.pop(0); cfg = LANG[l]
    sample = seed = None
    while a and a[0].startswith('--'):
        o = a.pop(0)
        if o == '--sample': sample = float(a.pop(0))
        elif o == '--seed': seed = int(a.pop(0))
    okp = os.path.join(HERE, 'check_cards_lang_ok', f'{l}.txt')
    ok = {w.strip() for w in open(okp, encoding='utf-8')} if os.path.exists(okp) else set()
    es_ok = {w.strip() for w in open(os.path.join(HERE, 'check_cards_ok.txt'), encoding='utf-8')} \
        if os.path.exists(os.path.join(HERE, 'check_cards_ok.txt')) else set()
    SP = Spell(cfg['hun'], ok, cyr=SCRIPT_RE.get(cfg.get('script'))); ES = Spell(ES_HUN, es_ok); G = glosses(l)
    SP.circ = cfg.get('circ', False); SP.elis = (FR_ELIS if l == 'fr' else IT_ELIS) if cfg.get('elis') else False
    cnt = Counter(); flagged = set(); allc = []
    def report(kind, path, cid, msg):
        cnt[kind] += 1; flagged.add(cid)
        print(f'{kind} {os.path.basename(path)} {cid}: {msg}')
    for p in a:
        allc += [(p, c) for c in check_file(l, p, cfg, SP, ES, G, report)]
    print(f'\nKOPĀ: {len(allc)} kartītes; kļūdas E {cnt["E"]}; aizdomīgi W {cnt["W"]}; atzīmētas kartītes {len(flagged - {"-"})}')
    if sample:
        rnd = random.Random(seed)
        pool = [x for x in allc if x[1].get('id') not in flagged]
        pick = rnd.sample(pool, max(1, round(len(allc) * sample / 100))) if pool else []
        print(f'\nIZLASE ({sample} %, seed {seed}): ' + ', '.join(c['id'] for _, c in pick))


if __name__ == '__main__':
    main()
