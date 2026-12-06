# UZDEVUMS: maķedoniešu (MK) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/mk.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — MAĶEDONIEŠU (MK).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta maķedoniešu valoda. Darbības vārds — 3. personas vienskaitļa tagadne, aspektu pāris „несв. • св.” (купува • купи), „се” priekšā; lietvārds bez artikla. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
BAD ir: nepareiza nozīme (cita vārda nozīme, viltus draugs), rakstības/diakritikas kļūda, neesošs vārds, citas valodas vārds (latviešu, vācu, radniecīgas valodas), nepareiza forma pret konvenciju, novecojis vai nestandarta vārds neitrālam vācu vārdam. Ja vācu vārds pats ir sarunvalodas (latviešu nozīmē „(sarunvalodā)” vai vārdi kā Knast, pennen, abhauen), sarunvalodas atbilsme ir pareiza.
Pie katra BAD norādi kategoriju:
- TULKOJUMS — tulkojums neatbilst vācu vārdam vai latviešu nozīmei;
- VALODAS FAKTS — kļūda valodā (forma, rakstība, diakritika, nestandarta/novecojis vārds, citas valodas vārds);
- VĀCU FAKTS — kļūda vācu datos (artikuls, rakstība) vai latviešu nozīmē;
- STILS — tikai stils (gramatiski pareizs). Stilu atzīmē tikai, ja nozīme ir maldinoša.
piezime: precīzs fragments un minimāls labojums, latviski. Ja apgalvo, ka vārda nav normā vai tas ir sarunvalodas/novecojis, norādi avotu (valodas oficiālā vārdnīca).
Atbildi tikai kā CSV ar kolonnām: id,verdikts,kategorija,piezime
- verdikts: OK / BAD / UNSURE (UNSURE tikai ar konkrētu piezīmi)
- kategorija un piezime tikai pie BAD/UNSURE, citādi tukši.
NERAKSTI jaunus tulkojumus ārpus piezīmes. Atbildi par VISĀM rindām šajā partijā, bez paskaidrojumiem.


## A1 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J387158 | hallo | A1 | здраво | sveiki |
| J990577 | später | A1 | подоцна | vēlāk |
| J942635 | das Praktikum | A1 | пракса | prakse |
| J450667 | circa | A1 | околу | apmēram |
| J901561 | der/die Deutsche | A1 | Германец | vācietis |
| J916751 | der Test | A1 | тест | tests |
| J313038 | Deutschland | A1 | Германија | Vācija |
| J331283 | ankreuzen | A1 | означува со крстче • означи со крстче | atzīmēt ar krustiņu |
| J222425 | die Ansage | A1 | соопштение | paziņojums |
| J828454 | der Vermieter | A1 | станодавец | izīrētājs |
| J442202 | der Geburtsort | A1 | место на раѓање | dzimšanas vieta |
| J562977 | die Oma | A1 | баба | vecmāmiņa |
| J148047 | das Studium | A1 | студии | studijas |
| J769054 | der Türke | A1 | Турчин | turks |
| J370712 | das Wort | A1 | збор | vārds |
| J914927 | überweisen | A1 | уплатува • уплати | pārskaitīt |
| J440989 | das Geburtsjahr | A1 | година на раѓање | dzimšanas gads |
| J992551 | die Durchsage | A1 | соопштение преку разглас | paziņojums pa skaļruni |
| J647330 | der Opa | A1 | дедо | vectētiņš |
| J341683 | kriegen | A1 | добива | dabūt |
| J396022 | duschen | A1 | се тушира | iet dušā |
| J513385 | die Zeitung | A1 | весник | avīze |
| J889061 | die Praxis | A1 | ординација | ārsta prakse |
| J511392 | ausmachen | A1 | исклучува • исклучи | izslēgt |
| J245271 | Mexiko | A1 | Мексико | Meksika |
| J832068 | buchstabieren | A1 | спелува | nosaukt pa burtiem |
| J803162 | wohnen | A1 | живее | dzīvot |
| J933144 | geöffnet | A1 | отворено | atvērts |
| J408872 | plus | A1 | плус | plus |
| J884626 | die Woche | A1 | недела | nedēļa |
| J131448 | der Verkäufer | A1 | продавач | pārdevējs |
| J366004 | der Finne | A1 | Финец | soms |
| J545702 | die Hausaufgabe | A1 | домашна задача | mājasdarbs |
| J493667 | der Hausmann | A1 | домаќин | mājsaimnieks |
| J337962 | abfliegen | A1 | полетува • полета | izlidot |
| J865023 | man | A1 | човек | (vispārīgs teikuma priekšmets) |
| J889842 | das Apartment | A1 | апартман | apartaments |
| J162475 | danke | A1 | благодарам | paldies |
| J964734 | kriegen | A1 | пополнува • пополни | dabūt |
| J162688 | das Fahrrad | A1 | велосипед | velosipēds |
| J831697 | mitbringen | A1 | донесува • донесе | atnest līdzi |
| J702468 | der/die Erwachsene | A1 | возрасен | pieaugušais |
| J783809 | das Frühjahr | A1 | пролет | pavasaris |
| J353268 | tschüss | A1 | чао | atā |
| J412928 | das Einzelzimmer | A1 | еднокреветна соба | vienvietīgs numurs |
| J227921 | der Ausländer | A1 | странец | ārzemnieks |
| J155409 | die Finnin | A1 | Финка | soma |
| J775241 | die Auskunft | A1 | информација | uzziņa |
| J204090 | die Fahrkarte | A1 | билет | braukšanas biļete |
| J278009 | die Aussage | A1 | изјава | apgalvojums |
| J523616 | möchten | A1 | сака | vēlēties |
| J380278 | das Baby | A1 | бебе | zīdainis |
| J417334 | zahlen | A1 | плаќа • плати | maksāt |
| J416443 | mitkommen | A1 | доаѓа со • дојде со | nākt līdzi |
| J554181 | minus | A1 | минус | mīnus |
| J858297 | die Ehefrau | A1 | сопруга | sieva |
| J914923 | ausfüllen | A1 | пополнува • пополни | aizpildīt |
| J996721 | der Familienname | A1 | презиме | uzvārds |
| J345111 | die Freizeit | A1 | слободно време | brīvais laiks |
| J926041 | die Wohnung | A1 | стан | dzīvoklis |
| J992350 | der Mexikaner | A1 | Мексиканец | meksikānis |
| J553259 | aussehen | A1 | изгледа | izskatīties |
| J497118 | die Auskunft | A1 | домашна задача | uzziņa |
| J932660 | das Ausland | A1 | странство | ārzemes |
| J876179 | das Doppelzimmer | A1 | двокреветна соба | divvietīgs numurs |
| J495279 | wir | A1 | ние | mēs |
| J843017 | die Disco | A1 | дискотека | diskotēka |
| J908810 | wohin | A1 | каде | uz kurieni |
| J138949 | der Arbeitsplatz | A1 | работно место | darbavieta |
| J946742 | die Entschuldigung | A1 | извинување | atvainošanās |
| J847919 | der Ausflug | A1 | излет | ekskursija |
| J219524 | einkaufen | A1 | купува | iepirkties |
| J400811 | das Hobby | A1 | хоби | hobijs |
| J115902 | daneben | A1 | покрај тоа | blakus |
| J632032 | Finnland | A1 | Финска | Somija |
| J474425 | woher | A1 | од каде | no kurienes |
| J370015 | wunderbar | A1 | прекрасен | brīnišķīgs |
| J735150 | der Ausgang | A1 | излез | izeja |
| J384967 | zahlen | A1 | сопруг | maksāt |
| J234880 | der Ausgang | A1 | изход | izeja |
| J857323 | der Ehemann | A1 | сопруг | vīrs |
| J765376 | die Papiere | A1 | документи | dokumenti |
| J765015 | geschlossen | A1 | затворено | slēgts |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J214697 | kontrollieren | A2 | контролира | pārbaudīt |
| J444947 | sportlich | A2 | спортски | sportisks |
| J316301 | der Witz | A2 | виц | joks |
| J260229 | mittwochs | A2 | во среда | trešdienās |
| J836083 | nächste | A2 | следен | nākamais |
| J833045 | der/das Laptop | A2 | лаптоп | klēpjdators |
| J798921 | wünschen | A2 | посакува • посака | vēlēt |
| J425164 | als | A2 | како | kā |
| J789002 | leidtun | A2 | жали • зажали | būt žēl |
| J268034 | der Fahrplan | A2 | возен ред | kustības saraksts |
| J866893 | ausgeben | A2 | троши • потроши | tērēt |
| J251882 | super | A2 | супер | lielisks |
| J687229 | das Festival | A2 | фестивал | festivāls |
| J979800 | österreichisch | A2 | австриски | austriešu |
| J357225 | planen | A2 | планира | plānot |
| J174659 | ausruhen | A2 | се одмора • се одмори | atpūsties |
| J473092 | der/das Link | A2 | линк | saite |
| J280835 | die Gabel | A2 | вилушка | dakša |
| J248601 | der/das Blog | A2 | блог | blogs |
| J939029 | ausgehen | A2 | излегува • излезе | iziet (izklaidēties) |
| J290688 | der Österreicher | A2 | Австриец | austrietis |
| J421111 | der Zettel | A2 | ливче | zīmīte |
| J676880 | vorn | A2 | спортски | priekšā |
| J667293 | die Geldbörse | A2 | паричник | maks |
| J651968 | der Name | A2 | име | vārds (personas) |
| J685939 | auspacken | A2 | распакува | izsaiņot |
| J785167 | der Krimi | A2 | криминалистички роман | detektīvfilma |
| J995667 | typisch | A2 | типичен | tipisks |
| J456307 | die Reinigung | A2 | хемиско чистење | ķīmiskā tīrītava |
| J947458 | wenigstens | A2 | барем | vismaz |
| J543895 | die Wolke | A2 | облак | mākonis |
| J610560 | die Fundsachen | A2 | пронајдени предмети | atrastās mantas |
| J118241 | beenden | A2 | завршува • заврши | pabeigt |
| J604399 | der Mechaniker | A2 | механичар | mehāniķis |
| J534352 | vorn | A2 | напред | priekšā |
| J767356 | der Motorroller | A2 | скутер | motorollers |
| J702549 | der Luxemburger | A2 | Луксембуржанец | luksemburgietis |
| J427644 | der Tipp | A2 | совет | padoms |
| J952744 | blöd | A2 | глупав | stulbs |
| J574611 | das Produkt | A2 | производ | produkts |
| J364283 | zeigen | A2 | покажува • покаже | rādīt |
| J390831 | die Ahnung | A2 | претчувство | nojauta |
| J345994 | die Zahl | A2 | број | skaitlis |
| J851081 | die Kenntnisse | A2 | знаења | zināšanas |
| J363804 | viermal | A2 | четири пати | četras reizes |
| J232029 | das Rezept | A2 | рецепт | recepte |
| J813042 | der Rundgang | A2 | обиколка | apskates gājiens |
| J438000 | chatten | A2 | чатува | čatot |
| J799608 | der Polizist | A2 | полицаец | policists |
| J321378 | der Krankenpfleger | A2 | медицински техничар | medbrālis |
| J244167 | der Auszubildender | A2 | чирак | māceklis |
| J985705 | donnerstags | A2 | во четврток | ceturtdienās |
| J165736 | das Projekt | A2 | проект | projekts |
| J862511 | das Zelt | A2 | шатор | telts |
| J343611 | der Techniker | A2 | техничар | tehniķis |
| J440588 | stressig | A2 | стресен | saspringts |
| J314746 | die Grippe | A2 | грип | gripa |
| J465560 | der Winter | A2 | зима | ziema |
| J222465 | fotografieren | A2 | работилница | fotografēt |
| J881491 | der Wunsch | A2 | желба | vēlēšanās |
| J487088 | der Sportplatz | A2 | спортско игралиште | sporta laukums |
| J771586 | der Babysitter | A2 | бебиситерка | aukle |
| J723076 | Luxemburg | A2 | Луксембург | Luksemburga |
| J227509 | hoffentlich | A2 | се надевам | cerams |
| J249407 | die Ampel | A2 | семафор | luksofors |
| J310709 | raus | A2 | надвор | ārā |
| J865770 | aufregend | A2 | возбудлив | aizraujošs |
| J673162 | der Stadtplan | A2 | мапа на градот | pilsētas plāns |
| J230597 | diskutieren | A2 | дискутира | diskutēt |
| J258174 | die Wurst | A2 | колбас | desa |
| J793247 | der Arbeitstag | A2 | работен ден | darbdiena |
| J324419 | das Quiz | A2 | квиз | viktorīna |
| J975588 | dienstags | A2 | во вторник | otrdienās |
| J687010 | der Star | A2 | ѕвезда | zvaigzne |
| J909436 | die Wolke | A2 | oblak | mākonis |
| J916074 | der Handwerker | A2 | занаетчија | amatnieks |
| J525237 | das Team | A2 | тим | komanda |
| J805557 | die Süßigkeiten | A2 | слатки | saldumi |
| J138946 | der Umzug | A2 | преселба | pārcelšanās |
| J138139 | preiswert | A2 | евтин | izdevīgs |
| J105254 | surfen | A2 | сурфа | sērfot |
| J227399 | freitags | A2 | во петок | piektdienās |
| J762312 | außer | A2 | освен | izņemot |
| J951616 | luxemburgisch | A2 | луксембуршки | luksemburgiešu |
| J423508 | komisch | A2 | чуден | dīvains |
| J287162 | raus | A2 | надвор • ārā | ārā |
| J115831 | der Ehepartner | A2 | брачен другар | laulātais draugs |
| J162003 | romantisch | A2 | романтичен | romantisks |
| J217119 | samstags | A2 | во сабота | sestdienās |
| J628967 | Europa | A2 | Европа | Eiropa |
| J750104 | das Taschengeld | A2 | џепарлак | kabatas nauda |
| J175557 | das Tablet | A2 | таблет | planšetdators |
| J133421 | das Zentrum | A2 | центар | centrs |
| J274310 | vorher | A2 | претходно | iepriekš |
| J611329 | die Baustelle | A2 | градилиште | būvlaukums |
| J368353 | basteln | A2 | мајсторира | meistarot |
| J727694 | der Schweizer | A2 | Швајцарец | šveicietis |
| J370832 | fotografieren | A2 | фотографира | fotografēt |
| J858416 | das Schlafzimmer | A2 | спална соба | guļamistaba |
| J736112 | das Poster | A2 | плакат | plakāts |
| J732716 | renovieren | A2 | реновира | remontēt |
| J543198 | fantastisch | A2 | фантастичен | fantastisks |
| J926099 | der Babysitter | A2 | број | aukle |
| J228821 | der Fotoapparat | A2 | фотоапарат | fotoaparāts |
| J274336 | der Club | A2 | клуб | klubs |
| J507914 | der Supermarkt | A2 | супермаркет | lielveikals |
| J249790 | die Nudel | A2 | јуфка | nūdele |
| J196925 | Österreich | A2 | Австрија | Austrija |
| J141381 | das Konzert | A2 | концерт | koncerts |
| J928158 | die Zeitschrift | A2 | списание | žurnāls |
| J687061 | montags | A2 | во понеделник | pirmdienās |
| J562085 | buchen | A2 | резервира | rezervēt |
| J595884 | fantastisch | A2 | фантастичен • fantastisks | fantastisks |
| J268927 | schweizerisch | A2 | швајцарски | šveiciešu |
| J697846 | das Wohnzimmer | A2 | дневна соба | dzīvojamā istaba |
| J168314 | sonntags | A2 | во недела | svētdienās |
| J380291 | der Hamburger | A2 | хамбургер | hamburgers |
| J102909 | online | A2 | онлајн | tiešsaistē |
| J636615 | der Workshop | A2 | работилница | darbnīca |
| J958644 | die Ausbildung | A2 | образование | izglītība |
| J196470 | sympathisch | A2 | симпатичен | simpātisks |
| J656081 | die Ermäßigung | A2 | попуст | atlaide |
| J585985 | der Angestellter | A2 | вработен | darbinieks |
| J148457 | beantworten | A2 | одговара на • одговори на | atbildēt |
| J327994 | das Radio | A2 | радио | radio |
| J455141 | wirklich | A2 | навистина | tiešām |
| J494557 | witzig | A2 | духовит | asprātīgs |
| J107048 | nebenan | A2 | во соседството | blakus |
| J647208 | der Zahn | A2 | заб | zobs |
| J646952 | die Suppe | A2 | супа | zupa |
| J731004 | die Verspätung | A2 | доцнење | kavēšanās |
| J245855 | das Stockwerk | A2 | кат | stāvs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J335948 | die Fußgängerzone | B1 | пешачка зона | gājēju zona |
| J309006 | speziell | B1 | посебен • īpašs | īpašs |
| J872194 | geschieden | B1 | разведен | šķīries |
| J557301 | der Killer | B1 | убиец | slepkava |
| J617363 | anhaben | B1 | носи | būt mugurā |
| J224301 | die Milliarde | B1 | милијарда | miljards |
| J937764 | der Betreuer | B1 | старател | aprūpētājs |
| J202671 | das Haustier | B1 | домашно милениче | mājdzīvnieks |
| J488020 | der Wohnsitz | B1 | живеалиште | dzīvesvieta (deklarētā) |
| J283346 | die DVD | B1 | DVD | DVD |
| J921105 | die Diskothek | B1 | дискотека | diskotēka |
| J704550 | die Jugendherberge | B1 | младински хостел | jauniešu viesnīca |
| J448465 | der Knödel | B1 | кнедла | klimpa |
| J459298 | das Erlebnis | B1 | доживување | piedzīvojums |
| J606559 | der Klick | B1 | клик | klikšķis |
| J868421 | einschließlich | B1 | вклучувајќи | ieskaitot |
| J330437 | reduzieren | B1 | намалува • намали | samazināt |
| J753014 | genehmigen | B1 | одобрува • одобри | atļaut |
| J980994 | die Entlassung | B1 | отпуштање | atlaišana |
| J631771 | das Sandwich | B1 | сендвич | sviestmaize |
| J435458 | das Verständnis | B1 | разбирање | sapratne |
| J760418 | die Mülltonne | B1 | канта за ѓубре | atkritumu konteiners |
| J690240 | voneinander | B1 | еден од друг | vienam no otra |
| J868814 | die Badewanne | B1 | када | vanna |
| J177234 | schick | B1 | елегантен | elegants |
| J508291 | anschaffen | B1 | набавува • набави | iegādāties |
| J791297 | salzig | B1 | солен | sāļš |
| J752534 | die Ausgabe | B1 | издание | izdevums |
| J356173 | die Ausnahme | B1 | исклучок | izņēmums |
| J707791 | das Tennis | B1 | тенис | teniss |
| J942573 | ausländisch | B1 | странски | ārzemju |
| J779470 | die Vermittlung | B1 | студент | starpniecība |
| J712034 | Daten | B1 | податоци | dati |
| J526808 | die Forderung | B1 | барање | prasība |
| J362036 | die Überraschung | B1 | изненадување | pārsteigums |
| J304199 | vormittags | B1 | претпладне | priekšpusdienā |
| J372058 | zugänglich | B1 | достапен | pieejams |
| J537974 | ausschließen | B1 | исклучува • исклучи | izslēgt |
| J527240 | zahlreich | B1 | многубројен | daudzi |
| J722750 | der Tourismus | B1 | туризам | tūrisms |
| J720388 | der Protest | B1 | протест | protests |
| J349888 | schminken | B1 | се шминка • се нашминка | grimēties |
| J644698 | ausreichen | B1 | е доволно | pietikt |
| J418901 | passiv | B1 | пасивен • pasīvs | pasīvs |
| J325674 | die Wirtschaft | B1 | стопанство | saimniecība |
| J658959 | digital | B1 | дигитален | digitāls |
| J528874 | der/die Kranke | B1 | болен | slimnieks |
| J826594 | die Wiederholung | B1 | повторување | atkārtojums |
| J797034 | die Mittelschule | B1 | средно училиште | vidusskola |
| J721925 | die Theorie | B1 | теорија | teorija |
| J813667 | die Broschüre | B1 | брошура | brošūra |
| J968759 | begrenzt | B1 | ограничен | ierobežots |
| J725114 | das Golf | B1 | голф | golfs |
| J443401 | die Klassenarbeit | B1 | писмена работа | kontroldarbs |
| J550982 | unheimlich | B1 | морничав | baismīgs |
| J388076 | ängstlich | B1 | плашлив | bailīgs |
| J257589 | rauf | B1 | горе | augšā |
| J351733 | die Couch | B1 | кауч | dīvāns |
| J391130 | die Erhöhung | B1 | зголемување | paaugstinājums |
| J819602 | twittern | B1 | твита | tvītot |
| J827721 | das Dessert | B1 | десерт | deserts |
| J657365 | installieren | B1 | инсталира | instalēt |
| J561593 | Schweiz | B1 | Швајцарија | Šveice |
| J216342 | das Sandwich | B1 | сандвич | sviestmaize |
| J445427 | ernsthaft | B1 | сериозен | nopietns |
| J423969 | worum | B1 | за што | par ko |
| J551475 | soviel | B1 | колку што | cik |
| J224310 | der/das Terminal | B1 | терминал | terminālis |
| J939070 | der Anbieter | B1 | давател на услуги | pakalpojumu sniedzējs |
| J686346 | die Infektion | B1 | инфекција | infekcija |
| J577898 | der Wirt | B1 | крчмар | krodzinieks |
| J891069 | befriedigend | B1 | задоволителен | apmierinošs |
| J212297 | spüren | B1 | чувствува • почувствува | sajust |
| J192864 | die Wunde | B1 | рана | brūce |
| J281960 | der Umweltschutz | B1 | заштита на животната средина | vides aizsardzība |
| J843703 | die Therapie | B1 | терапија | terapija |
| J595001 | der Bundesrat | B1 | Бундесрат | Bundesrāts |
| J473277 | das Jahrtausend | B1 | милениум | gadu tūkstotis |
| J995152 | der Pfleger | B1 | негувател | kopējs |
| J952240 | die Reservierung | B1 | резервација | rezervācija |
| J154085 | der Fachmann | B1 | стручњак | speciālists |
| J551984 | der Praktikant | B1 | практикант | praktikants |
| J634073 | der Kopierer | B1 | фотокопир | kopētājs |
| J407710 | die Fachfrau | B1 | стручно лице | speciāliste |
| J588786 | das Buffet | B1 | бюфет | bufete |
| J546219 | jeweils | B1 | секогаш | katrreiz |
| J198220 | der Bundespräsident | B1 | сојузен претседател | federālais prezidents |
| J771677 | der Unternehmer | B1 | претприемач | uzņēmējs |
| J151713 | stilistisch | B1 | стилистички | stilistisks |
| J991345 | absolut | B1 | апсолутно | absolūti |
| J149081 | der Pinguin | B1 | пингвин | pingvīns |
| J433654 | das Prost | B1 | наздравје | prieka! |
| J921764 | die Reklame | B1 | реклама | reklāma |
| J583659 | kaputtmachen | B1 | крши • скрши | salauzt |
| J972195 | die Zahlung | B1 | плаќање | maksājums |
| J670524 | das Zeichen | B1 | знак | zīme |
| J693323 | abwärts | B1 | надолу | lejup |
| J669451 | die Zeichnung | B1 | цртеж | zīmējums |
| J590066 | hupen | B1 | трупа | taurēt |
| J217053 | die Schulden | B1 | долгови | parādi |
| J731455 | das Lexikon | B1 | енциклопедија | enciklopēdija |
| J751942 | das Kraftfahrzeug | B1 | моторно возило | mehāniskais transportlīdzeklis |
| J254962 | das Müsli | B1 | мусли | musli |
| J482757 | die Unterhaltung | B1 | разговор | saruna |
| J815568 | der Zeitpunkt | B1 | момент | brīdis |
| J309886 | die Migration | B1 | миграција | migrācija |
| J823077 | der Steward | B1 | стјуард | stjuarts |
| J629705 | die Wirkung | B1 | дејство | iedarbība |
| J638175 | nützen | B1 | користи | noderēt |
| J152331 | der Transport | B1 | превоз | transports |
| J695137 | das Kennzeichen | B1 | регистарска таблица | numura zīme |
| J428218 | die Besprechung | B1 | состанок | apspriede |
| J297334 | ansprechen | B1 | се обраќа • се обрати | uzrunāt |
| J840434 | der Rechner | B1 | компјутер | dators |
| J442903 | das Verständnis | B1 | разбиране | sapratne |
| J675867 | der Alltag | B1 | секојдневие | ikdiena |
| J621795 | aufschreiben | B1 | запишува • запише | pierakstīt |
| J850484 | vergnügt | B1 | весел | jautrs |
| J784051 | der Wohnort | B1 | место на живеење | dzīvesvieta |
| J754855 | überprüfen | B1 | проверува • провери | pārbaudīt |
| J619882 | ausrichten | B1 | пренесува • пренесе | nodot (ziņu) |
| J755356 | die Realität | B1 | реалност | realitāte |
| J147342 | der Intensivkurs | B1 | интензивен курс | intensīvais kurss |
| J142749 | die Terrasse | B1 | тераса | terase |
| J395045 | der Ketschup | B1 | кечап | kečups |
| J199054 | spätestens | B1 | најдоцна | vēlākais |
| J596796 | die Struktur | B1 | структура | struktūra |
| J402390 | runterwerfen | B1 | фрла надолу • фрли надолу | nomest lejā |
| J553953 | aufwachen | B1 | се буди • се разбуди | pamosties |
| J957395 | kopieren | B1 | копира | kopēt |
| J342031 | Ukraine | B1 | Украина | Ukraina |
| J486322 | unterschiedlich | B1 | различен | atšķirīgs |
| J329918 | nirgendwo | B1 | никаде • nekur | nekur |
| J830001 | die Gitarre | B1 | гитара | ģitāra |
| J743006 | der Krankenwagen | B1 | брза помош | ātrā palīdzība |
| J597107 | das Studio | B1 | студио | studija |
| J139658 | realistisch | B1 | реалистичен | reālistisks |
| J618942 | die Kneipe | B1 | кафеана | krogs |
| J950833 | nirgendwo | B1 | никаде | nekur |
| J407183 | zuschauen | B1 | гледа | skatīties |
| J117983 | feststehen | B1 | е утврдено | būt noteiktam |
| J856542 | das Netzwerk | B1 | мрежа | tīkls |
| J227229 | die Zange | B1 | клешти | knaibles |
| J262015 | rechtlich | B1 | правен | juridisks |
| J196178 | die Statistik | B1 | статистика | statistika |
| J136512 | strafbar | B1 | казнив | sodāms |
| J580218 | zuständig | B1 | надлежен | atbildīgs |
| J743767 | die Planung | B1 | планирање | plānošana |
| J489065 | die Rückmeldung | B1 | повратна информација | atgriezeniskā saite |
| J561689 | das Lexikon | B1 | енциклопедија • enciklopēdija | enciklopēdija |
| J115894 | zelten | B1 | кампува | dzīvot teltī |
| J940110 | die Biologie | B1 | биологија | bioloģija |
| J194299 | die Reportage | B1 | репортажа | reportāža |
| J410404 | das Smartphone | B1 | паметен телефон | viedtālrunis |
| J662068 | die Wolle | B1 | волна | vilna |
| J315963 | die Planung | B1 | планиране | plānošana |
| J302788 | der Anrufbeantworter | B1 | телефонска секретарка | automātiskais atbildētājs |
| J250925 | das Mountainbike | B1 | планински велосипед | kalnu velosipēds |
| J292785 | der Kunststoff | B1 | пластика | plastmasa |
| J947190 | mittags | B1 | напладне | pusdienlaikā |
| J671056 | das Mobiltelefon | B1 | мобилен телефон | mobilais tālrunis |
| J547705 | der Rabatt | B1 | попуст | atlaide |
| J844156 | gucken | B1 | гледа • погледне | skatīties |
| J175654 | der Verbrecher | B1 | криминалец | noziedznieks |
| J683021 | der Antwortbogen | B1 | лист за одговори | atbilžu lapa |
| J261602 | die Veranstaltung | B1 | настан | pasākums |
| J910017 | die Plattform | B1 | платформа | platforma |
| J170231 | theoretisch | B1 | теоретски | teorētisks |
| J435473 | das Golfspiel | B1 | игра голф | golfa spēle |
| J729797 | der Spot | B1 | рекламен спот | reklāmas klips |
| J582135 | lila | B1 | виолетов | violets |
| J496508 | Medien | B1 | медиуми | plašsaziņas līdzekļi |
| J707477 | staubsaugen | B1 | чисти со правосмукалка • исчисти со правосмукалка | sūkt putekļus |
| J443270 | die Statistik | B1 | statistika | statistika |
| J431959 | das Modul | B1 | модул | modulis |
| J686443 | außen | B1 | надвор | ārpusē |
| J267536 | der Abfalleimer | B1 | корпа за отпадоци | atkritumu tvertne |
| J711157 | zumindest | B1 | барем | vismaz |
| J351122 | der Tagesablauf | B1 | дневен распоред | dienas kārtība |
| J208970 | die Versichertenkarte | B1 | здравствена картичка | apdrošināšanas karte |
| J156824 | ukrainisch | B1 | украински | ukraiņu |
| J194229 | das Girokonto | B1 | тековна сметка | norēķinu konts |
| J787595 | die Vermittlung | B1 | посредување | starpniecība |
| J507931 | städtisch | B1 | градски | pilsētas |
| J236645 | die Grafik | B1 | графика | grafika |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J664087 | der Azubi | B1 | чирак | māceklis |
| J788270 | hupen | B1 | кампува | taurēt |
| J779370 | abmachen | B1 | договара • договори | vienoties |
| J725803 | das Hilfsmittel | B1 | помагало | palīglīdzeklis |
| J951212 | chic | B1 | елегантен | elegants |
| J475594 | minimal | B1 | минимален | minimāls |
| J540218 | zuordnen | B1 | поврзува • поврзе | piekārtot |
| J446336 | abheben | B1 | подига • подигне | izņemt (naudu) |
| J880779 | normalerweise | B1 | обично | parasti |
| J386044 | die Tradition | B1 | традиција | tradīcija |
| J697534 | die Zutaten | B1 | состојки | sastāvdaļas |
| J440313 | absolut | B1 | апсолутно • absolūti | absolūti |
| J815502 | googeln | B1 | гугла | meklēt Google |
| J752872 | der Verlierer | B1 | губитник | zaudētājs |
| J170005 | die Überweisung | B1 | банкарски трансфер | pārskaitījums |
| J657189 | wohl | B1 | веројатно | laikam |
| J415050 | zentral | B1 | централен | centrāls |
| J359701 | der Nationalfeiertag | B1 | државен празник | valsts svētki |
| J930643 | die Show | B1 | шоу | šovs |
| J147123 | fällig | B1 | доспеан | maksājams |
| J888318 | wütend | B1 | бесен | nikns |
| J875048 | die Vermietung | B1 | издавање под закуп | izīrēšana |
| J217427 | die Unterstützung | B1 | поддршка | atbalsts |
| J467085 | ankündigen | B1 | најавува • најави | paziņot |
| J973966 | türkisch | B1 | турски | turku |
| J648969 | zerstören | B1 | уништува • уништи | iznīcināt |
| J202927 | jederzeit | B1 | во секое време | jebkurā laikā |
| J229450 | der Umtausch | B1 | замена | apmaiņa |
| J565800 | abonnieren | B1 | се претплатува • се претплати | abonēt |
| J939835 | begeistert | B1 | воодушевен | sajūsmināts |
| J219851 | der/die Studierende | B1 | student | students |
| J885413 | die Kindertagesstätte | B1 | детска градинка | bērnudārzs |
| J122790 | die Personalien | B1 | лични податоци | personas dati |
| J999192 | die Unterlagen | B1 | документи | dokumenti |
| J540521 | der Sozialarbeiter | B1 | социјален работник | sociālais darbinieks |
| J823788 | der/die Studierende | B1 | студент | students |
| J979381 | der/das Plastik | B1 | пластика | plastmasa |
| J568685 | der Lerner | B1 | ученик | apguvējs |
| J786052 | die Türkei | B1 | Турција | Turcija |
| J381113 | operieren | B1 | оперира | operēt |
| J158247 | die City | B1 | центар на градот | pilsētas centrs |
| J653547 | die Betreuung | B1 | грижа | aprūpe |
| J872649 | wiederholt | B1 | повеќепати | atkārtoti |
| J351101 | waagerecht | B1 | хоризонтален | horizontāls |
| J878967 | das Alphabet | B1 | азбука | alfabēts |
| J930445 | die Überzeugung | B1 | убедување | pārliecība |
| J136702 | das Wörterbuch | B1 | речник | vārdnīca |
| J109011 | die Sauce | B1 | сос • mērce | mērce |
| J166264 | beantragen | B1 | поднесува барање • поднесе барање | pieprasīt |
| J388776 | der Hersteller | B1 | производител | ražotājs |
| J661220 | erkältet | B1 | настинат | saaukstējies |
| J293822 | die Akademie | B1 | академија | akadēmija |
| J767764 | die Anwältin | B1 | адвокатка | advokāte |
| J295438 | der Geldautomat | B1 | банкомат | bankomāts |
| J833199 | die Technologie | B1 | технологија | tehnoloģija |
| J323846 | der Snack | B1 | закуска | uzkoda |
| J844088 | die Müllabfuhr | B1 | сам | atkritumu izvešana |
| J611903 | die Zeile | B1 | ред | rinda |
| J292462 | umso | B1 | толку повеќе | jo |
| J289727 | die Einzahlung | B1 | уплата | iemaksa |
| J101754 | die Vollzeit | B1 | полно работно време | pilna slodze |
| J576609 | anerkennen | B1 | признава • признае | atzīt |
| J298347 | der Song | B1 | песна | dziesma |
| J268176 | neulich | B1 | неодамна | nesen |
| J274686 | tanken | B1 | точи гориво • наточи гориво | uzpildīt degvielu |
| J317224 | abbiegen | B1 | свртува • сврти | nogriezties |
| J785611 | betrunken | B1 | пијан | piedzēries |
| J577232 | ausdrucken | B1 | печати • испечати | izdrukāt |
| J694542 | der Migrant | B1 | мигрант | migrants |
| J164277 | die Übersetzung | B1 | превод | tulkojums |
| J948181 | der Metzger | B1 | месар | miesnieks |
| J402422 | die Sauce | B1 | сос | mērce |
| J675742 | mittags | B1 | на обяд | pusdienlaikā |
| J982052 | die Distanz | B1 | растојание | attālums |
| J668852 | der Swimmingpool | B1 | базен | peldbaseins |
| J906019 | das Suchtmittel | B1 | средство за зависност | atkarību izraisoša viela |
| J753453 | Ostsee | B1 | Балтичко Море | Baltijas jūra |
| J215500 | die Fortsetzung | B1 | продолжение | turpinājums |
| J205508 | die Arbeitsstelle | B1 | работно место | darbavieta |
| J166247 | virtuell | B1 | виртуелен | virtuāls |
| J513580 | die Zweitsprache | B1 | втор јазик | otrā valoda |
| J265565 | Reform | B1 | реформа | reforma |
| J748291 | Tierpark | B1 | зоолошка градина | zooloģiskais dārzs |
| J819285 | der Bundestag | B1 | Бундестаг | Bundestāgs |
| J993427 | der Einfall | B1 | идеја | ideja |
| J705632 | anschnallen | B1 | се врзува со појас • се врзе со појас | piesprādzēties |
| J739687 | selber | B1 | сам | pats |
| J744484 | die Bedienungsanleitung | B1 | упатство за употреба | lietošanas instrukcija |
| J864014 | der Strafzettel | B1 | казна | soda kvīts |
| J793727 | zukünftig | B1 | иден | nākotnes |
| J736640 | die Ausfahrt | B1 | излез | izbrauktuve |
| J409096 | der Friede | B1 | мир | miers |
| J326239 | konservativ | B1 | конзервативен | konservatīvs |
| J101835 | die Fantasie | B1 | фантазија | fantāzija |
| J283498 | live | B1 | во живо | tiešraidē |
| J151189 | der Mieter | B1 | закупец | īrnieks |
| J355425 | die Uniform | B1 | униформа | uniforma |
| J668777 | sinnvoll | B1 | смислен | jēgpilns |
| J113660 | inklusive | B1 | вклучувајќи | ieskaitot |
| J945122 | die Metropole | B1 | метропола | metropole |
| J695572 | das Abonnement | B1 | претплата | abonements |
| J495107 | die Methode | B1 | метод | metode |
| J272894 | die Berufsschule | B1 | стручно училиште | arodskola |
| J300629 | die Zustimmung | B1 | согласност | piekrišana |
| J823173 | das Abonnement | B1 | абонамент | abonements |
| J156559 | die Überstunde | B1 | прекувремен час | virsstunda |
| J762774 | zusätzlich | B1 | дополнителен | papildu |
| J725623 | national | B1 | национален | nacionāls |
| J778662 | bloggen | B1 | пишува блог | rakstīt blogu |
| J966667 | verpflegen | B1 | храни • нахрани | ēdināt |
| J581301 | die Aushilfe | B1 | привремен работник | palīgstrādnieks |
| J886338 | der Bürgermeister | B1 | градоначалник | mērs |
| J636873 | der Zeuge | B1 | сведок | liecinieks |
| J637539 | der Radfahrer | B1 | велосипедист | velosipēdists |
| J125857 | regional | B1 | регионален | reģionāls |
| J887585 | die Betriebsrätin | B1 | членка на работничкиот совет | uzņēmuma padomes locekle |
| J121682 | hinterher | B1 | потоа | pēc tam |
| J482178 | die Integration | B1 | интеграција | integrācija |
| J865365 | die Trennung | B1 | разделба | šķiršanās |
| J523678 | der Moderator | B1 | водител | vadītājs (raidījuma) |
| J655644 | der Ausdruck | B1 | израз | izteiciens |
| J241951 | der Kloß | B1 | кнедла | klimpa |
| J861183 | der Profi | B1 | професионалец | profesionālis |
| J694659 | das Forum | B1 | форум | forums |
| J986481 | interkulturell | B1 | меѓукултурен | starpkultūru |
| J125956 | der Laster | B1 | камион | kravas automašīna |
| J395688 | entsorgen | B1 | отстранува • отстрани | utilizēt |
| J242916 | hinweisen | B1 | укажува • укаже | norādīt |
| J145988 | das Verkehrszeichen | B1 | сообраќаен знак | ceļa zīme |
| J988876 | präsentieren | B1 | претставува • претстави | prezentēt |
| J725190 | das Taschentuch | B1 | марамче | kabatlakats |
| J649747 | die Tastatur | B1 | тастатура | tastatūra |
| J443602 | traditionell | B1 | традиционален | tradicionāls |
| J413851 | die Kommunikation | B1 | комуникација | saziņa |
| J877291 | ausreichend | B1 | доволен | pietiekams |
| J764468 | das Waschmittel | B1 | детергент | mazgāšanas līdzeklis |
| J455092 | fällig | B1 | неодамна | maksājams |
| J482349 | der Elefant | B1 | слон | zilonis |
| J975908 | maximal | B1 | максимално | maksimāli |
| J968931 | der/die Tote | B1 | мртовец | mirušais |
| J828471 | der Gehsteig | B1 | тротоар | ietve |
| J961700 | die Annonce | B1 | оглас | sludinājums |
| J375186 | der Übersetzer | B1 | преведувач | tulkotājs |
| J227710 | die Übernachtung | B1 | ноќевање | nakšņošana |
| J618413 | viertens | B1 | четврто | ceturtkārt |
| J943282 | irgendwann | B1 | некогаш | kādreiz |
| J407607 | die Recherche | B1 | истражување | izpēte |
| J877321 | dekorieren | B1 | украсува • украси | dekorēt |
| J380922 | zusagen | B1 | се согласува • се согласи | piekrist |
| J454672 | die Wanderung | B1 | пешачење | pārgājiens |
| J230144 | der Kontinent | B1 | континент | kontinents |
| J507065 | die Fitness | B1 | фитнес | fitness |
| J934393 | ausschließlich | B1 | исклучиво | tikai |
| J345547 | der Profisportler | B1 | професионален спортист | profesionāls sportists |
| J339683 | die Konkurrenz | B1 | конкуренција | konkurence |
| J775947 | korrigieren | B1 | поправа • поправи | labot |
| J216025 | finanziell | B1 | финансиски | finansiāls |
| J322830 | die Feuerwehr | B1 | противпожарна служба | ugunsdzēsēji |
| J511084 | die Wissenschaft | B1 | наука | zinātne |
| J473055 | zurechtkommen | B1 | се снаоѓа • се снајде | tikt galā |
| J918868 | beruflich | B1 | професионален | profesionāls |
| J339053 | die Erholung | B1 | одмор | atpūta |
| J313688 | die Steckdose | B1 | штекер | kontaktligzda |
| J839446 | der Ingenieur | B1 | закупец | inženieris |
| J496677 | auseinander | B1 | разделено | šķirti |
| J532310 | die Zahnbürste | B1 | четка за заби | zobu birste |
| J711989 | vorhin | B1 | малку пред тоа | nupat |
| J376075 | das Amt | B1 | служба | iestāde |
| J726656 | die Zeugin | B1 | сведок | lieciniece |
| J721462 | das Zertifikat | B1 | сертификат | sertifikāts |
| J720195 | das Hühnchen | B1 | пилешко | cālis |
| J426489 | speziell | B1 | посебен | īpašs |
| J196919 | die Mahnung | B1 | опомена | atgādinājums (par parādu) |
| J402482 | die Förderung | B1 | поддршка | atbalsts |
| J838553 | spazieren | B1 | шета | pastaigāties |
| J225564 | violett | B1 | виолетов | violets |
| J705416 | öfter | B1 | почесто | biežāk |
| J616640 | verliebt | B1 | заљубен | iemīlējies |
| J538160 | die Qualifikation | B1 | квалификација | kvalifikācija |
| J826084 | betreuen | B1 | се грижи за • се погрижи за | aprūpēt |
| J303035 | dauernd | B1 | постојано | nepārtraukti |
| J257911 | anzeigen | B1 | пријавува • пријави | ziņot (policijai) |
| J758645 | der Ukrainer | B1 | Украинец | ukrainis |
| J385934 | die Teilzeit | B1 | скратено работно време | nepilna slodze |
| J308268 | garantieren | B1 | гарантира | garantēt |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J122174 | wirken | B1 | делува | iedarboties |
| J303937 | das Steak | B1 | стек | steiks |
| J766822 | kritisch | B1 | критичен | kritisks |
| J374921 | die Entscheidung | B1 | одлука | lēmums |
| J917540 | die Zahncreme | B1 | паста за заби | zobu pasta |
| J110637 | die Fortbildung | B1 | доусовршување | kvalifikācijas celšana |
| J769587 | die Müllabfuhr | B1 | одвоз на ѓубре | atkritumu izvešana |
| J534147 | pauschal | B1 | паушален | kopumā |
| J849197 | mailen | B1 | испраќа е-пошта • испрати е-пошта | sūtīt e-pastu |
| J641753 | gleichfalls | B1 | исто така | tāpat arī jums |
| J338396 | die Rufnummer | B1 | телефонски број | tālruņa numurs |
| J135176 | das Buffet | B1 | шведска маса | bufete |
| J351860 | der Bundeskanzler | B1 | сојузен канцелар | federālais kanclers |
| J979253 | genauso | B1 | исто така | tieši tāpat |
| J598791 | der Kursleiter | B1 | водител на курс | kursa vadītājs |
| J203106 | worüber | B1 | за што | par ko |
| J488725 | das Abo | B1 | претплата | abonements |
| J736341 | zugehen | B1 | се случува • се случи | notikt |
| J251592 | die Begründung | B1 | образложение | pamatojums |
| J782055 | das Cola | B1 | кола | kola |
| J608097 | konsumieren | B1 | консумира | patērēt |
| J686464 | statistisch | B1 | статистички | statistisks |
| J478181 | alternativ | B1 | алтернативен | alternatīvs |
| J307299 | verschmutzen | B1 | загадува • загади | piesārņot |
| J869746 | taub | B1 | глув | kurls |
| J236507 | der Akku | B1 | батерија | akumulators |
| J714774 | ausfallen | B1 | се откажува • се откаже | nenotikt |
| J193150 | anschließen | B1 | приклучува • приклучи | pieslēgt |
| J617372 | tagsüber | B1 | преку ден | dienā |
| J460997 | die Umfrage | B1 | анкета | aptauja |
| J291817 | vorne | B1 | напред | priekšā |
| J125124 | der Schreck | B1 | страв | izbīlis |
| J611159 | der Beleg | B1 | сметка | čeks |
| J281987 | ausfallen | B1 | отпадам • отпадна | nenotikt |
| J413040 | der Ingenieur | B1 | инженер | inženieris |
| J666917 | cool | B1 | кул | forši |
| J945862 | gewöhnt | B1 | навикнат | pieradis |
| J989674 | vermissen | B1 | му недостасува | ilgoties |
| J707912 | der Respekt | B1 | почит | cieņa |
| J895702 | der Lift | B1 | лифт | lifts |
| J860825 | der Spot | B1 | рекламен клип | reklāmas klips |
| J482865 | der Einbruch | B1 | провала | ielaušanās |
| J566079 | fair | B1 | фер | godīgs |
| J814032 | der Minister | B1 | министер | ministrs |
| J118897 | ungewöhnlich | B1 | необичен | neparasts |
| J150862 | vorhaben | B1 | намерава | plānot |
| J893446 | hochladen | B1 | прикачува • прикачи | augšupielādēt |
| J968119 | die Mobilität | B1 | мобилност | mobilitāte |
| J215281 | die Bestätigung | B1 | потврда | apstiprinājums |
| J439044 | tippen | B1 | типка | rakstīt (uz tastatūras) |
| J677163 | wahnsinnig | B1 | луд | traks |
| J333636 | das Tram | B1 | трамвај | tramvajs |
| J167318 | die Präsentation | B1 | презентација | prezentācija |
| J225776 | der Faktor | B1 | фактор | faktors |
| J734223 | das Trinkgeld | B1 | бакшиш | dzeramnauda |
| J484929 | siezen | B1 | персира | uzrunāt ar „Sie” |
| J865135 | der Bikini | B1 | бикини | bikini |
| J114491 | die Mathe | B1 | математика | matemātika |
| J789051 | abwaschen | B1 | мие садови • измие садови | mazgāt traukus |
| J786416 | der Manager | B1 | менаџер | menedžeris |
| J836867 | das Mineralwasser | B1 | минерална вода | minerālūdens |
| J585513 | die Forschung | B1 | истражување | pētniecība |
| J667323 | der Anspruch | B1 | право | prasība |
| J210474 | der Hausmeister | B1 | домар | apsaimniekotājs |
| J337151 | der Trend | B1 | тренд | tendence |
| J440200 | die Nachhilfe | B1 | приватни часови | privātstundas |
| J729660 | sodass | B1 | така што | tā ka |
| J266071 | Wunder | B1 | чудо | brīnums |
| J628093 | der Wissenschaftler | B1 | научник | zinātnieks |
| J850684 | flexibel | B1 | флексибилен | elastīgs |
| J140511 | die Lehrstelle | B1 | место за чирак | mācekļa vieta |
| J156012 | der Notruf | B1 | итен повик | ārkārtas izsaukums |
| J850685 | feucht | B1 | влажен | mitrs |
| J259842 | sämtliche | B1 | сите | visi |
| J775329 | die Verabredung | B1 | средба | tikšanās |
| J141220 | farbig | B1 | шарен | krāsains |
| J732049 | das Souvenir | B1 | сувенир | suvenīrs |
| J865106 | der Bauernhof | B1 | фарма | lauku sēta |
| J257043 | die Enttäuschung | B1 | разочарување | vilšanās |
| J925994 | voraussichtlich | B1 | веројатно | paredzams |
| J640016 | die Halbpension | B1 | полупансион | pusiepansija |
| J776192 | der Architekt | B1 | архитект | arhitekts |
| J532672 | der Einbrecher | B1 | провалник | kramplauzis |
| J242093 | passiv | B1 | пасивен | pasīvs |
| J486354 | okay | B1 | во ред | labi |
| J544275 | die Software | B1 | софтвер | programmatūra |
| J516358 | einzahlen | B1 | уплатува • уплати | iemaksāt |
| J724276 | zählen | B1 | брои • изброи | skaitīt |
| J244868 | zentral | B1 | паушален | centrāls |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J422770 | der Kommissar | B2 | комесар | komisārs |
| J570473 | der Revolver | B2 | револвер | revolveris |
| J157584 | die Ausschau | B2 | оглеждане | raudzīšanās |
| J118452 | klauen | B2 | краде • украде | zagt |
| J556218 | lesbisch | B2 | лезбејски | lesbisks |
| J254969 | einbringen | B2 | донесува • донесе | ienest |
| J523096 | wegwerfen | B2 | фрла • фрли | izmest |
| J167198 | staatlich | B2 | државен | valsts |
| J332841 | ducken | B2 | се наведнува • се наведне | pieliekties |
| J143462 | erneut | B2 | повторно | atkal |
| J583419 | eigenartig | B2 | необичен | savāds |
| J509207 | der Generator | B2 | генератор | ģenerators |
| J581915 | abschneiden | B2 | отсекува • отсече | nogriezt |
| J567637 | der Transporter | B2 | комбе | furgons |
| J176125 | der Boss | B2 | шеф | boss |
| J769898 | inspirieren | B2 | инспирира | iedvesmot |
| J603635 | gigantisch | B2 | гигантски | gigantisks |
| J443473 | ausbrechen | B2 | бега • избега | izbēgt |
| J922375 | plagen | B2 | мачи • измачи | mocīt |
| J494559 | der Diener | B2 | слуга | kalps |
| J686786 | das Tagebuch | B2 | dnevnik | dienasgrāmata |
| J786031 | hinrichten | B2 | погубува • погуби | sodīt ar nāvi |
| J521498 | die Predigt | B2 | проповед | sprediķis |
| J142750 | wollen | B2 | сака • gribēt | gribēt |
| J732391 | irisch | B2 | ирски | īru |
| J486386 | lutschen | B2 | цица | sūkāt |
| J121525 | sehnen | B2 | копнее | ilgoties |
| J504110 | die Perspektive | B2 | перспектива | perspektīva |
| J943369 | zuschlagen | B2 | удира • удри | iesist |
| J522737 | vormachen | B2 | покажува • покаже | parādīt priekšā |
| J580002 | der Zugriff | B2 | пристап | piekļuve |
| J994988 | der Samurai | B2 | самурај | samurajs |
| J306194 | riskant | B2 | ризичен | riskants |
| J804038 | der Cent | B2 | цент | cents |
| J162064 | die Mutti | B2 | мамичка | mammīte |
| J255398 | zerbrechen | B2 | се крши • се скрши | saplīst |
| J507350 | der Nachtisch | B2 | десерт | deserts |
| J600654 | rauslassen | B2 | пушта надвор • пушти надвор | izlaist ārā |
| J463905 | wegnehmen | B2 | одзема • одземе | atņemt |
| J176834 | eklig | B2 | одвратен | pretīgs |
| J499950 | abwischen | B2 | брише • избрише | noslaucīt |
| J710202 | der Gestank | B2 | смрдеа | smirdoņa |
| J961187 | technisch | B2 | краде • украде | tehnisks |
| J689218 | mitbekommen | B2 | забележува • забележи | uztvert |
| J116833 | der Thron | B2 | ехо | tronis |
| J989701 | widerfahren | B2 | се случува | notikt (ar kādu) |
| J869951 | vertreiben | B2 | протерува • протера | padzīt |
| J297340 | der/das Radar | B2 | радар | radars |
| J705284 | das Monster | B2 | чудовиште | briesmonis |
| J477634 | hinkriegen | B2 | успева • успее | padarīt |
| J368027 | adoptieren | B2 | посвојува • посвои | adoptēt |
| J486901 | wobei | B2 | при што | pie kam |
| J217162 | beeindruckt | B2 | импресиониран | iespaidots |
| J132872 | der Premierminister | B2 | премиер | premjerministrs |
| J872289 | vorwerfen | B2 | прекорува • прекори | pārmest |
| J257514 | soweit | B2 | колку што | ciktāl |
| J655603 | das Timing | B2 | тајминг | laika izvēle |
| J338227 | reichlich | B2 | обилен | bagātīgs |
| J514336 | untergehen | B2 | тоне • потоне | nogrimt |
| J879194 | der Sumpf | B2 | мочуриште | purvs |
| J367123 | hiermit | B2 | со ова | ar šo |
| J741328 | davonkommen | B2 | се извлекува • се извлече | izsprukt |
| J448527 | anschreien | B2 | вика на • викне на | uzkliegt |
| J738503 | beschneiden | B2 | поткаструва • поткастри | apgriezt |
| J116501 | bereithalten | B2 | држи подготвено | turēt gatavībā |
| J303638 | der Zauber | B2 | магија | burvība |
| J521578 | ihretwegen | B2 | поради неа | viņas dēļ |
| J569014 | die Schenke | B2 | крчма | krogs |
| J199556 | der/das Shuttle | B2 | шатл | maršruta transports |
| J237399 | der Chauffeur | B2 | шофер | šoferis |
| J179514 | der Angreifer | B2 | напаѓач | uzbrucējs |
| J754423 | umlegen | B2 | преместува • премести | nolikt (citādi) |
| J973776 | auffinden | B2 | пронаоѓа • пронајде | atrast |
| J371181 | der Abzug | B2 | одбиток | atvilkšana |
| J819702 | die Staffel | B2 | сезона | sezona (seriāla) |
| J582146 | nirgendwohin | B2 | никаде | nekur |
| J385802 | italienisch | B2 | италијански | itāļu |
| J192833 | klassisch | B2 | класичен | klasisks |
| J507983 | die Munition | B2 | муниција | munīcija |
| J939819 | fernhalten | B2 | држи подалеку | turēt pa gabalu |
| J824179 | anfassen | B2 | допира • допре | pieskarties |
| J565553 | flirten | B2 | флертува | flirtēt |
| J258388 | wiedererkennen | B2 | препознава • препознае | atpazīt |
| J989337 | naiv | B2 | наивен | naivs |
| J315421 | das Gebiss | B2 | заби | zobi |
| J879204 | wegtreten | B2 | се разотидува • се разотиде | atkāpties |
| J600892 | der Trank | B2 | напиток | dzēriens |
| J354960 | ausdenken | B2 | измислува • измисли | izdomāt |
| J671159 | egoistisch | B2 | себичен | egoistisks |
| J977106 | simpel | B2 | едноставен | vienkāršs |
| J429841 | entgehen | B2 | избегнува • избегне | izvairīties |
| J672005 | schwedisch | B2 | шведски | zviedru |
| J265364 | reinziehen | B2 | вовлекува • вовлече | ievilkt |
| J755135 | der Komplize | B2 | соучесник | līdzdalībnieks |
| J874027 | der Sektor | B2 | сектор | sektors |
| J144068 | der/das Safe | B2 | сеф | seifs |
| J398959 | diesmal | B2 | овој пат | šoreiz |
| J817418 | heimkommen | B2 | прибирам се • прибера се | pārnākt mājās |
| J950551 | der Fluch | B2 | клетва | lāsts |
| J905419 | runter | B2 | долу | lejā |
| J294965 | nervig | B2 | досаден | kaitinošs |
| J625485 | anfahren | B2 | удира со возило • удри со возило | uzbraukt |
| J505733 | ausprobieren | B2 | испробува • испроба | izmēģināt |
| J776641 | die Unschuld | B2 | невиност | nevainība |
| J124389 | der Besitz | B2 | имот | īpašums |
| J560278 | aufgrund | B2 | поради | sakarā ar |
| J657345 | auftreiben | B2 | набавува • набави | sadabūt |
| J252179 | der Prinz | B2 | принц | princis |
| J631945 | mies | B2 | лош | slikts |
| J565968 | vermasseln | B2 | упропастува • упропасти | sabojāt |
| J698277 | worauf | B2 | на што | uz ko |
| J369677 | der Prophet | B2 | пророк | pravietis |
| J588169 | derzeit | B2 | моментално • pašlaik | pašlaik |
| J882588 | hurra | B2 | ура | urā |
| J737049 | die Kommode | B2 | комода | kumode |
| J673319 | reinlegen | B2 | измамува • измами | piemānīt |
| J452062 | der Assistent | B2 | асистент | asistents |
| J711889 | die Suite | B2 | апартман | luksusnumurs |
| J719842 | ausrasten | B2 | се разбеснува • се разбесни | zaudēt savaldību |
| J212883 | weitergehen | B2 | продолжува • продолжи | iet tālāk |
| J435343 | auslassen | B2 | испушта • испушти | izlaist |
| J885143 | das Kompliment | B2 | комплимент | kompliments |
| J106849 | dramatisch | B2 | драматичен | dramatisks |
| J349132 | ergehen | B2 | му оди | klāties |
| J773420 | der Bock | B2 | јарец | āzis |
| J288358 | klappern | B2 | тропа | klabēt |
| J175240 | der Kurier | B2 | шета наоколу | kurjers |
| J448069 | der Zivilist | B2 | цивил | civiliedzīvotājs |
| J458633 | rausgehen | B2 | излегува • излезе | iziet ārā |
| J271388 | das Motel | B2 | мотел | motelis |
| J476666 | der Diamant | B2 | дијамант | dimants |
| J306019 | die Galaxie | B2 | галаксија | galaktika |
| J251656 | die Zeremonie | B2 | церемонија | ceremonija |
| J967853 | heikel | B2 | деликатен | delikāts |
| J514941 | der Gouverneur | B2 | гувернер | gubernators |
| J365114 | die Mafia | B2 | мафија | mafija |
| J375355 | wiederhaben | B2 | добива назад • добие назад | dabūt atpakaļ |
| J648011 | zueinander | B2 | еден кон друг | vienam pret otru |
| J473186 | das Finale | B2 | финале | fināls |
| J385502 | der Hintern | B2 | задник | dibens |
| J962051 | obdachlos | B2 | бездомен | bezpajumtnieks |
| J783851 | die Veranda | B2 | веранда | veranda |
| J297937 | schubsen | B2 | турка • турне | pagrūst |
| J224771 | durchgeknallt | B2 | шашав | sajucis |
| J262334 | klammern | B2 | се фаќа • се фати | pieķerties |
| J103659 | auffangen | B2 | фаќа • фати | noķert |
| J701551 | die Kutsche | B2 | кочија | kariete |
| J839655 | das Medium | B2 | медиум | medijs |
| J468100 | die Auszeit | B2 | пауза | pārtraukums |
| J708185 | entfernt | B2 | оддалечен | attāls |
| J996088 | der Orden | B2 | орден | ordenis |
| J443727 | der Helikopter | B2 | хеликоптер | helikopters |
| J145023 | aufbringen | B2 | собира • собере | sagādāt |
| J583965 | immerhin | B2 | сепак | tomēr |
| J938595 | verziehen | B2 | искривува • искриви | saviebt (seju) |
| J219393 | die Magd | B2 | слугинка | kalpone |
| J636578 | angucken | B2 | разгледува • разгледа | apskatīt |
| J912789 | der Psychiater | B2 | психијатар | psihiatrs |
| J933365 | infizieren | B2 | заразува • зарази | inficēt |
| J866655 | das Archiv | B2 | архива | arhīvs |
| J667286 | durchstehen | B2 | издржува • издржи | izturēt |
| J892932 | andermal | B2 | друг пат | citreiz |
| J570220 | hinsetzen | B2 | седнува • седне | apsēsties |
| J817716 | der Spinner | B2 | лудак | trakulis |
| J493834 | aufteilen | B2 | дели | sadalīt |
| J854029 | ansonsten | B2 | инаку | citādi |
| J368730 | die Crew | B2 | време | apkalpe |
| J574337 | einfangen | B2 | фаќа • фати | noķert |
| J761936 | albern | B2 | глупав | muļķīgs |
| J354866 | wovor | B2 | од што | no kā |
| J488491 | der Dolch | B2 | кама | duncis |
| J201869 | quietschen | B2 | крцка | čīkstēt |
| J811945 | die Allianz | B2 | алијанса | alianse |
| J369761 | armselig | B2 | беден | nožēlojams |
| J260302 | das Ego | B2 | его | ego |
| J419318 | die Villa | B2 | вила | villa |
| J167293 | der Anhang | B2 | прилог | pielikums |
| J779670 | der Coach | B2 | тренер | treneris |
| J142404 | die Kutsche | B2 | карета | kariete |
| J931361 | der Graf | B2 | гроф | grāfs |
| J907655 | die Ausschau | B2 | гледање | raudzīšanās |
| J648524 | worauf | B2 | продолжува да живее | uz ko |
| J727883 | genetisch | B2 | генетски | ģenētisks |
| J354912 | zehn | B2 | десет | desmit |
| J543678 | schmuggeln | B2 | шверцува | kontrabandēt |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J897025 | hinlegen | B2 | става • стави | nolikt |
| J708886 | der Liebhaber | B2 | љубовник | mīlētājs |
| J638650 | ruinieren | B2 | уништува • уништи | sabojāt |
| J229881 | der Herzinfarkt | B2 | срцев удар | infarkts |
| J778575 | die Enge | B2 | теснотија | šaurība |
| J957465 | der Schuft | B2 | никаквец | nelietis |
| J296300 | das Schwert | B2 | меч | zobens |
| J561961 | aufsuchen | B2 | посетува • посети | apmeklēt |
| J339174 | rauskriegen | B2 | открива • открие | izdibināt |
| J648549 | einbauen | B2 | вградува • вгради | iebūvēt |
| J489923 | die Wanze | B2 | стеница | blakts |
| J703612 | registrieren | B2 | регистрира | reģistrēt |
| J290916 | der Knabe | B2 | момче | zēns |
| J165462 | runterkommen | B2 | слегува • слезе | nokāpt lejā |
| J673169 | beeindruckend | B2 | импресивен | iespaidīgs |
| J631751 | die Sicht | B2 | видливост | redzamība |
| J192907 | der Admiral | B2 | адмирал | admirālis |
| J840343 | das Wrack | B2 | урнатини | vraks |
| J423894 | der Pool | B2 | базен | baseins |
| J669256 | die Fee | B2 | самовила • feja | feja |
| J671361 | der Mythos | B2 | мит | mīts |
| J414619 | aushalten | B2 | издржува • издржи | izturēt |
| J164881 | wehren | B2 | се брани • се одбрани | aizstāvēties |
| J750295 | deaktivieren | B2 | деактивира | deaktivizēt |
| J180748 | ausnutzen | B2 | искористува • искористи | izmantot |
| J421229 | die Pasta | B2 | тестенини | pasta (makaroni) |
| J921520 | spanisch | B2 | шпански | spāņu |
| J317499 | woran | B2 | на што | pie kā |
| J617969 | schnappen | B2 | грабнува • грабне | sagrābt |
| J365405 | der Anfall | B2 | напад | lēkme |
| J594272 | der Highway | B2 | автопат | šoseja |
| J968771 | die Kombination | B2 | комбинација | kombinācija |
| J443430 | rauskommen | B2 | излегува • излезе | iznākt ārā |
| J319685 | zart | B2 | нежен | maigs |
| J977683 | stundenlang | B2 | со часови | stundām ilgi |
| J521332 | verschaffen | B2 | обезбедува • обезбеди | sagādāt |
| J559306 | vergraben | B2 | закопува • закопа | aprakt |
| J388807 | die Dankbarkeit | B2 | благодарност | pateicība |
| J934370 | die Flagge | B2 | знаме | karogs |
| J857968 | ansetzen | B2 | долар | noteikt (laiku) |
| J597171 | infrage | B2 | под прашање | apšaubāms |
| J626037 | antreten | B2 | стапува • стапи | stāties (amatā) |
| J244472 | drunter | B2 | под тоа | apakšā |
| J886657 | der Teenager | B2 | тинејџер | pusaudzis |
| J875709 | der Schurke | B2 | негативец | nelietis |
| J598193 | der Hai | B2 | ајкула | haizivs |
| J681015 | das Motto | B2 | geslo | devīze |
| J824595 | der Master | B2 | магистратура | maģistra grāds |
| J503577 | verfehlen | B2 | промашува • промаши | netrāpīt |
| J768638 | derzeit | B2 | моментално | pašlaik |
| J541345 | katholisch | B2 | католички | katolisks |
| J590256 | das Pfund | B2 | фунта | mārciņa |
| J596041 | recherchieren | B2 | истражува | pētīt |
| J522460 | nachkommen | B2 | доаѓа подоцна • дојде подоцна | nākt pakaļ |
| J710428 | auffliegen | B2 | се разоткрива • се разоткрие | tikt atklātam |
| J898757 | offensichtlich | B2 | очигледно | acīmredzami |
| J173691 | letztendlich | B2 | на крајот | galu galā |
| J718766 | der Teddy | B2 | плишано мече | rotaļu lācītis |
| J630779 | wegschicken | B2 | испраќа • испрати | aizsūtīt prom |
| J530694 | das Casino | B2 | казино | kazino |
| J801304 | weltweit | B2 | ширум светот | pasaulē |
| J479476 | ausliefern | B2 | предава • предаде | izdot |
| J663378 | mitfahren | B2 | се вози со • се повози со | braukt līdzi |
| J748247 | der Euro | B2 | евро | eiro |
| J221583 | der Football | B2 | проповед | amerikāņu futbols |
| J690029 | West | B2 | запад | rietumi |
| J706262 | der Chinese | B2 | Кинез | ķīnietis |
| J823837 | leidenschaftlich | B2 | страстен | kaislīgs |
| J986596 | der Berliner | B2 | Берлинец | berlīnietis |
| J557412 | unterliegen | B2 | подлегнува • подлегне | zaudēt |
| J602330 | zurecht | B2 | со право | pareizi |
| J840150 | der Wolf | B2 | волк | vilks |
| J331063 | schnallen | B2 | сфаќа • сфати | saprast (sarunvalodā) |
| J550091 | die Perle | B2 | бисер | pērle |
| J601089 | wissenschaftlich | B2 | научен | zinātnisks |
| J237281 | die Kreatur | B2 | суштество | radījums |
| J620617 | das Ross | B2 | коњ | zirgs |
| J890651 | der Herzog | B2 | војвода | hercogs |
| J330162 | hoffnungslos | B2 | безнадежен | bezcerīgs |
| J516681 | mittlerweile | B2 | во меѓувреме | pa to laiku |
| J317814 | die Division | B2 | дивизија | divīzija |
| J117200 | das Biest | B2 | ѕвер | zvērs |
| J937847 | einjagen | B2 | втерува • втера | iedvest (bailes) |
| J150009 | weitergeben | B2 | препраќа • препрати | nodot tālāk |
| J485628 | der Whisky | B2 | виски | viskijs |
| J982233 | rauslassen | B2 | необичен | izlaist ārā |
| J398055 | hingehen | B2 | оди таму • отиде таму | aiziet turp |
| J142058 | christlich | B2 | христијански | kristīgs |
| J785600 | pervers | B2 | перверзен | perverss |
| J962059 | antik | B2 | антички | antīks |
| J479533 | vorgehen | B2 | постапува • постапи | rīkoties |
| J353170 | die Prinzessin | B2 | принцеза | princese |
| J504047 | der Italiener | B2 | Италијанец | itālis |
| J255646 | die Meile | B2 | милја | jūdze |
| J604445 | die Ressource | B2 | ресурс | resurss |
| J232854 | die Lektion | B2 | лекција | mācība |
| J610970 | entschieden | B2 | решителен | apņēmīgs |
| J163492 | hegen | B2 | негува | lolot |
| J372147 | selbe | B2 | ист | tas pats |
| J237671 | pur | B2 | чист | tīrs |
| J706581 | die Ehrlichkeit | B2 | искреност | godīgums |
| J181323 | die Medaille | B2 | медал | medaļa |
| J136131 | unfassbar | B2 | неверојатен | neaptverams |
| J550373 | der Verlass | B2 | доверба | paļaušanās |
| J866243 | sicherlich | B2 | секако | noteikti |
| J588766 | der Leutnant | B2 | поручник | leitnants |
| J650543 | das Dinner | B2 | вечера | vakariņas |
| J415772 | bunkern | B2 | трупа | uzkrāt |
| J565146 | die Reichweite | B2 | дострел | sniedzamība |
| J416144 | die Parade | B2 | парада | parāde |
| J736242 | futtern | B2 | лапа | ēst (sarunvalodā) |
| J433333 | die Geisel | B2 | заложник | ķīlnieks |
| J328988 | nochmal | B2 | уште еднаш | vēlreiz |
| J101627 | kassieren | B2 | наплатува • наплати | iekasēt |
| J658765 | der Segen | B2 | благослов | svētība |
| J516081 | riskant | B2 | пура | riskants |
| J199393 | sexuell | B2 | сексуален | seksuāls |
| J408426 | der Dollar | B2 | долар | dolārs |
| J221751 | sacht | B2 | нежно | viegli |
| J911381 | anstatt | B2 | наместо | tā vietā |
| J131634 | der Bursche | B2 | момче | puisis |
| J233678 | ernennen | B2 | назначува • назначи | iecelt |
| J248152 | der Schwachsinn | B2 | глупост | muļķības |
| J507247 | segnen | B2 | благословува • благослови | svētīt |
| J428173 | psychologisch | B2 | психолошки | psiholoģisks |
| J155035 | eingreifen | B2 | интервенира | iejaukties |
| J911671 | primitiv | B2 | примитивен | primitīvs |
| J453423 | bewusstlos | B2 | во несвест | bezsamaņā |
| J619918 | festnehmen | B2 | апси • уапси | aizturēt |
| J979357 | der Applaus | B2 | аплауз | aplausi |
| J334168 | durchziehen | B2 | спроведува • спроведе | novest līdz galam |
| J259296 | das Tausend | B2 | илјада | tūkstotis |
| J385050 | die Abreise | B2 | заминување | aizbraukšana |
| J684077 | vorsprechen | B2 | оди на аудиција | noklausīties (aktierim) |
| J275236 | herrje | B2 | леле | ak vai |
| J449604 | der Zauberer | B2 | волшебник | burvis |
| J440120 | hopp | B2 | хоп | hop |
| J650449 | pusten | B2 | дува • дувне | pūst |
| J128908 | erstechen | B2 | избодува до смрт • избоде до смрт | nodurt |
| J953177 | der Baseball | B2 | бејзбол | beisbols |
| J211796 | zerrissen | B2 | искинат | saplēsts |
| J205244 | die Konzentration | B2 | концентрација | koncentrēšanās |
| J234689 | der Champion | B2 | шампион | čempions |
| J976109 | die Wut | B2 | бес | niknums |
| J828483 | weggehen | B2 | заминува • замине | aiziet |
| J683642 | rumlaufen | B2 | шета наоколу | staigāt apkārt |
| J214930 | klarmachen | B2 | појаснува • појасни | izskaidrot |
| J976275 | liebevoll | B2 | љубезен | mīlošs |
| J463519 | der Knast | B2 | затвор | cietums |
| J943433 | wonach | B2 | по што | pēc kā |
| J771310 | irgend | B2 | некој | kaut |
| J491299 | der Ranger | B2 | шумар | mežsargs |
| J737886 | angucken | B2 | разглеждам • разгледам | apskatīt |
| J229797 | magisch | B2 | магичен | maģisks |
| J755312 | identisch | B2 | идентичен | identisks |
| J590471 | einmalig | B2 | еднократен | vienreizējs |
| J780078 | der Hit | B2 | хит | hits |
| J887779 | arabisch | B2 | арапски | arābu |
| J274963 | reinlassen | B2 | пушта внатре • пушти внатре | ielaist |
| J696962 | der Bischof | B2 | епископ | bīskaps |
| J862595 | wegkommen | B2 | се извлекува • се извлече | tikt prom |
| J684254 | der Astronaut | B2 | астронаут | astronauts |
| J187669 | die Wende | B2 | пресврт | pagrieziens |
| J888405 | der Baron | B2 | барон | barons |
| J521911 | hochgehen | B2 | експлодира | uzsprāgt |
| J261884 | der Wahnsinn | B2 | лудило | neprāts |
| J930458 | bedrohlich | B2 | заканувачки | draudīgs |
| J148698 | der Feigling | B2 | друг пат | gļēvulis |
| J768200 | die Rakete | B2 | ракета | raķete |
| J105024 | wiederkommen | B2 | се враќа • се врати | atnākt atpakaļ |
| J649692 | anspannen | B2 | затегнува • затегне | sasprindzināt |
| J513170 | der Herrgott | B2 | Господ Бог | Dievs Kungs |
| J932587 | woraus | B2 | од што | no kā |
| J690908 | der Wal | B2 | кит | valis |
| J726836 | das Mail | B2 | е-пошта | e-pasts |
| J400763 | stellvertretend | B2 | заменик | vietnieka |
| J404508 | psychisch | B2 | психички | psihisks |
| J907766 | der Thron | B2 | престол | tronis |
| J836159 | betteln | B2 | проси | ubagot |
| J850120 | der Marsch | B2 | марш | maršs |
| J914040 | verleihen | B2 | позајмува • позајми | aizdot |
| J673235 | hierhin | B2 | тука | šurp |
| J192316 | der Franzose | B2 | Французин | francūzis |
| J472195 | bedauerlich | B2 | жалосен | nožēlojams |
| J338026 | amerikanisch | B2 | американски | amerikāņu |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J949640 | elektronisch | B2 | електронски | elektronisks |
| J914953 | der Kram | B2 | ситници | krāmi |
| J833948 | die Klippe | B2 | карпа | klints |
| J585987 | betreten | B2 | влегува во | ieiet |
| J332556 | aufwecken | B2 | буди • разбуди | pamodināt |
| J829489 | das Motto | B2 | мото | devīze |
| J198199 | der Schwachkopf | B2 | глупак | muļķis |
| J213282 | der Krieger | B2 | воин | karotājs |
| J176363 | der Papa | B2 | тато | tētis |
| J583848 | das Universum | B2 | универзум | Visums |
| J116398 | der Single | B2 | самец | neprecēts cilvēks |
| J759049 | umbringen | B2 | убива • убие | nogalināt |
| J589223 | spirituell | B2 | духовен | garīgs |
| J995176 | loslegen | B2 | почнува • почне | ķerties klāt |
| J888378 | beichten | B2 | се исповеда | izsūdzēt grēkus |
| J955363 | der Standort | B2 | локација | atrašanās vieta |
| J335419 | logisch | B2 | логичен | loģisks |
| J339375 | vielmals | B2 | многу | daudzkārt |
| J317782 | das Exemplar | B2 | примерок | eksemplārs |
| J966333 | die Ranch | B2 | ранч | rančo |
| J807113 | der Yankee | B2 | јенки | jenkijs |
| J491488 | der Tiger | B2 | тигар | tīģeris |
| J523091 | der Junior | B2 | помлад | juniors |
| J808387 | die Fee | B2 | самовила | feja |
| J361708 | der Scherz | B2 | шега | joks |
| J737794 | die Zivilisation | B2 | цивилизација | civilizācija |
| J418027 | die Wurzel | B2 | корен | sakne |
| J665421 | mexikanisch | B2 | мексикански | meksikāņu |
| J544631 | der Drink | B2 | пијалак | dzēriens |
| J983477 | die Zelle | B2 | ќелија | kamera |
| J547980 | das Meeting | B2 | средба | sanāksme |
| J926937 | weitermachen | B2 | продолжува • продолжи | turpināt |
| J190544 | freigeben | B2 | ослободува • ослободи | atbrīvot |
| J579926 | vorbeischauen | B2 | навраќа • наврати | ienākt ciemos |
| J680999 | weiterleben | B2 | продолжува да живее | dzīvot tālāk |
| J777287 | der Charme | B2 | шарм | šarms |
| J859079 | das Geschrei | B2 | врева | kliegšana |
| J138941 | die Mission | B2 | мисија | misija |
| J223554 | die Crew | B2 | екипаж | apkalpe |
| J416072 | die Emotion | B2 | емоција | emocija |
| J372189 | loswerden | B2 | се ослободува од • се ослободи од | tikt vaļā |
| J241200 | der/das Kilo | B2 | килограм | kilograms |
| J589645 | ahnen | B2 | претчувствува | nojaust |
| J589149 | hierbleiben | B2 | останува тука • остане тука | palikt šeit |
| J468196 | mitspielen | B2 | учествува | spēlēt līdzi |
| J923249 | zukommen | B2 | се приближува • се приближи | tuvoties |
| J811322 | talentiert | B2 | талентиран | talantīgs |
| J337310 | der Tumor | B2 | тумор | audzējs |
| J425685 | der Jude | B2 | Евреин | ebrejs |
| J421247 | rummachen | B2 | се гушка | skūpstīties |
| J150538 | die Liga | B2 | лига | līga |
| J452272 | vorfahren | B2 | доаѓа со возило | piebraukt |
| J129831 | kontaktieren | B2 | контактира | sazināties |
| J128291 | das Experiment | B2 | експеримент | eksperiments |
| J698829 | der Altar | B2 | олтар | altāris |
| J610972 | vorgeben | B2 | се преправа | izlikties |
| J619728 | igitt | B2 | пфуј | fui |
| J316446 | der Stopp | B2 | стоп | stop |
| J289036 | spendieren | B2 | части • почасти | izmaksāt |
| J622064 | voreilig | B2 | избрзан | pārsteidzīgs |
| J180916 | pennen | B2 | спие | gulēt (sarunvalodā) |
| J958555 | der Produzent | B2 | продуцент | producents |
| J298395 | lausig | B2 | беден | nožēlojams |
| J339272 | wollen | B2 | сака | gribēt |
| J204244 | der Ritter | B2 | витез | bruņinieks |
| J752376 | massiv | B2 | масивен | masīvs |
| J382440 | chinesisch | B2 | кинески | ķīniešu |
| J945642 | der Priester | B2 | свештеник | priesteris |
| J834995 | der Trip | B2 | патување | brauciens |
| J864834 | die Vision | B2 | визија | vīzija |
| J183506 | schwindlig | B2 | зашеметен | reibonīgs |
| J841341 | der Bandit | B2 | разбојник | bandīts |
| J211826 | nachsehen | B2 | проверува • провери | pārbaudīt |
| J845587 | der Psychopath | B2 | психопат | psihopāts |
| J778643 | ermorden | B2 | убива • убие | noslepkavot |
| J793039 | die Strategie | B2 | стратегија | stratēģija |
| J993038 | verhungern | B2 | умира од глад • умре од глад | nomirt badā |
| J408303 | ausleihen | B2 | позајмува • позајми | aizņemties |
| J105180 | die Sirene | B2 | сирена | sirēna |
| J319597 | der Jeep | B2 | џип | džips |
| J410219 | hinkommen | B2 | стигнува • стигне | nokļūt |
| J389371 | die Formel | B2 | формула | formula |
| J855062 | ausfindig | B2 | пронаоѓа | atrodams (ausfindig machen) |
| J332902 | bestens | B2 | одлично | vislabāk |
| J553769 | die Auszeit | B2 | почивка | pārtraukums |
| J882584 | der Henker | B2 | џелат | bende |
| J212583 | hiervon | B2 | од ова | no šī |
| J804888 | japanisch | B2 | јапонски | japāņu |
| J638264 | engagieren | B2 | ангажира | angažēt |
| J469469 | wundervoll | B2 | прекрасен | brīnišķīgs |
| J746347 | die Info | B2 | информација | informācija |
| J745521 | dahinter | B2 | зад тоа | aiz tā |
| J848890 | die Zigarre | B2 | пура | cigārs |
| J747873 | der Drink | B2 | питие | dzēriens |
| J457438 | das Angesicht | B2 | лице | seja |
| J804513 | der Zwerg | B2 | џуџе | rūķis |
| J386238 | die Bande | B2 | банда | banda |
| J969197 | der Kater | B2 | мачор | runcis |
| J972443 | beeindrucken | B2 | импресионира | atstāt iespaidu |
| J595065 | professionell | B2 | професионален | profesionāls |
| J238053 | zusammenhalten | B2 | се држат заедно • turēties kopā | turēties kopā |
| J429350 | die Bestie | B2 | ѕвер | zvērs |
| J274713 | komplex | B2 | сложен | komplekss |
| J673886 | benommen | B2 | зашеметен | apdullis |
| J136168 | der Abgeordneter | B2 | пратеник | deputāts |
| J975486 | herbringen | B2 | донесува тука • донесе тука | atnest šurp |
| J483106 | der Pudel | B2 | пудлица | pūdelis |
| J897518 | offenbaren | B2 | открива • открие | atklāt |
| J224348 | vergeben | B2 | простува | piedot |
| J410255 | beim | B2 | кај | pie (bei + dem) |
| J898853 | kooperieren | B2 | соработува | sadarboties |
| J842688 | hierherkommen | B2 | доаѓа тука • дојде тука | atnākt šurp |
| J881225 | griechisch | B2 | грчки | grieķu |
| J920533 | heutzutage | B2 | денес | mūsdienās |
| J539468 | britisch | B2 | британски | britu |
| J856787 | der Araber | B2 | Арапин | arābs |
| J813333 | das Anzeichen | B2 | знак | pazīme |
| J774089 | die Suche | B2 | потрага | meklēšana |
| J832885 | erstaunlich | B2 | неверојатен | pārsteidzošs |
| J362003 | eiskalt | B2 | леден | ledusauksts |
| J910924 | zufolge | B2 | според | saskaņā ar |
| J394179 | verwunden | B2 | ранува • рани | ievainot |
| J663408 | die Melodie | B2 | мелодија | melodija |
| J769053 | bluffen | B2 | блефира | blefot |
| J302386 | der Pirat | B2 | пират | pirāts |
| J611523 | der Sensor | B2 | сензор | sensors |
| J360727 | durchsuchen | B2 | пребарува • пребара | pārmeklēt |
| J138739 | losgehen | B2 | почнува • почне | sākties |
| J626708 | das Timing | B2 | се појавува • се појави | laika izvēle |
| J358085 | tragisch | B2 | трагичен | traģisks |
| J741235 | arabisch | B2 | седнува • седне | arābu |
| J275986 | der Knall | B2 | тинејџер | blīkšķis |
| J702779 | die Dimension | B2 | димензија | dimensija |
| J552299 | der Knecht | B2 | слуга | kalps |
| J831712 | aufwachsen | B2 | израснува • израсне | uzaugt |
| J984605 | der Riese | B2 | џин | milzis |
| J865734 | die Autopsie | B2 | обдукција | autopsija |
| J118701 | doof | B2 | глупав | stulbs |
| J324670 | apropos | B2 | патем | starp citu |
| J448363 | hinweg | B2 | преку | pāri |
| J662296 | die Heiligkeit | B2 | светост | svētums |
| J605240 | der Kaiser | B2 | цар | ķeizars |
| J642398 | das Attentat | B2 | атентат | atentāts |
| J943262 | der Knall | B2 | тресок | blīkšķis |
| J482355 | neidisch | B2 | завидлив | skaudīgs |
| J611480 | fesseln | B2 | врзува • врзе | sasiet |
| J546193 | der/das Tattoo | B2 | тетоважа | tetovējums |
| J535746 | davonlaufen | B2 | бега • избега | aizbēgt |
| J870154 | verflucht | B2 | проклет | nolādēts |
| J979501 | wiehern | B2 | рже | zviegt |
| J638567 | der Mandant | B2 | клиент | klients (advokāta) |
| J621074 | involvieren | B2 | вклучува • вклучи | iesaistīt |
| J746950 | irgendetwas | B2 | нешто | kaut kas |
| J608864 | verloren | B2 | изгубен | pazudis |
| J243902 | der Terrorist | B2 | терорист | terorists |
| J337726 | ansetzen | B2 | закажува • закаже | noteikt (laiku) |
| J722959 | ausstehen | B2 | поднесува • поднесе | ciest |
| J833037 | programmieren | B2 | програмира | programmēt |
| J130037 | der Therapeut | B2 | терапевт | terapeits |
| J310452 | ablaufen | B2 | се одвива | noritēt |
| J523025 | der Spinner | B2 | успева • успее | trakulis |
| J602994 | flehen | B2 | моли | lūgties |
| J317196 | krachen | B2 | крцка | brīkšķēt |
| J722253 | fies | B2 | злобен | nejauks |
| J563107 | die Drohne | B2 | дрон | drons |
| J445763 | absehen | B2 | предвидува • предвиди | paredzēt |
| J373307 | erstechen | B2 | пушта внатре • пушти внатре | nodurt |
| J687033 | der Sultan | B2 | султан | sultāns |
| J524763 | das Zeug | B2 | работи | lietas |
| J316591 | anvertrauen | B2 | депресија | uzticēt |
| J668051 | der Kumpel | B2 | другар | draugs |
| J140649 | der Deal | B2 | договор | darījums |
| J676815 | der Albtraum | B2 | кошмар | murgs |
| J801542 | der Herrscher | B2 | владетел | valdnieks |
| J984264 | hinweg | B2 | оди таму • отиде таму | pāri |
| J836889 | hilfreich | B2 | корисен | noderīgs |
| J284524 | der Tower | B2 | контролна кула | vadības tornis |
| J455995 | fertigmachen | B2 | доработува • доработи | pabeigt |
| J955884 | flippen | B2 | фрла паричка • фрли паричка | uzsist (monētu) |
| J805967 | der/das Alien | B2 | вонземјанин | citplanētietis |
| J160152 | der Knabe | B2 | со што | zēns |
| J403611 | der Ermittler | B2 | истражител | izmeklētājs |
| J334470 | der Abdruck | B2 | отпечаток | nospiedums |
| J232762 | erstellen | B2 | изработува • изработи | izveidot |
| J468825 | die Schublade | B2 | фиока | atvilktne |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J380978 | medizinisch | B2 | медицински | medicīnisks |
| J596675 | wund | B2 | ранет | ievainots |
| J800608 | der Raub | B2 | грабеж | laupīšana |
| J907720 | verschonen | B2 | поштедува • поштеди | saudzēt |
| J226775 | keinerlei | B2 | никаков | nekāds |
| J378657 | das Kokain | B2 | кокаин | kokaīns |
| J805253 | irgendjemand | B2 | некој | kāds |
| J605773 | die Halluzination | B2 | халуцинација | halucinācija |
| J956760 | die Depression | B2 | депресија | depresija |
| J867756 | reinkommen | B2 | влегува • влезе | ienākt |
| J883290 | aufbauen | B2 | изградува • изгради | uzbūvēt |
| J930833 | reingehen | B2 | влегува • влезе | ieiet iekšā |
| J912225 | rammen | B2 | удира • удри | ietriekties |
| J187171 | scannen | B2 | скенира | skenēt |
| J987243 | anstarren | B2 | зјапа • зјапне | blenzt |
| J988709 | drauf | B2 | на тоа | virsū |
| J753523 | das Anwesen | B2 | имот | muiža |
| J369861 | biologisch | B2 | биолошки | bioloģisks |
| J507819 | der Impuls | B2 | импулс | impulss |
| J337696 | das Outfit | B2 | облека | tērps |
| J685674 | kichern | B2 | се кикоти | ķiķināt |
| J160355 | bewaffnen | B2 | вооружува • вооружи | apbruņot |
| J589064 | ungern | B2 | неволно | negribīgi |
| J218024 | ermorden | B2 | убивам • убия | noslepkavot |
| J618155 | die Karre | B2 | крш | vecs auto |
| J422665 | krass | B2 | жесток | krass |
| J618661 | die Ewigkeit | B2 | вечност | mūžība |
| J360780 | herumlaufen | B2 | шета наоколу | staigāt apkārt |
| J677208 | der Butler | B2 | батлер | sulainis |
| J789511 | taugen | B2 | вреди | derēt |
| J820892 | verfluchen | B2 | проколнува • проколне | nolādēt |
| J277774 | aktivieren | B2 | активира | aktivizēt |
| J453338 | profitieren | B2 | профитира | gūt labumu |
| J649849 | der Geier | B2 | мршојадец | grifs |
| J932087 | der Eindringling | B2 | натрапник | iebrucējs |
| J980615 | das Turnier | B2 | турнир | turnīrs |
| J687830 | wimmern | B2 | липа | vaidēt |
| J118988 | der Klient | B2 | клиент | klients |
| J972988 | der Kardinal | B2 | кардинал | kardināls |
| J897597 | russisch | B2 | руски | krievu |
| J204178 | entspannen | B2 | се опушта • се опушти | atslābināties |
| J242738 | aufdecken | B2 | разоткрива • разоткрие | atklāt |
| J253965 | ausrechnen | B2 | пресметува • пресмета | aprēķināt |
| J981822 | der General | B2 | генерал | ģenerālis |
| J918885 | das Segel | B2 | едро | bura |
| J970009 | die Nachbarschaft | B2 | соседство | apkaime |
| J307995 | anvertrauen | B2 | доверува • довери | uzticēt |
| J288753 | hierbei | B2 | притоа | pie tam |
| J779786 | der Japaner | B2 | Јапонец | japānis |
| J433630 | dran | B2 | на ред | klāt |
| J407170 | benennen | B2 | именува | nosaukt |
| J736885 | aufbewahren | B2 | чува | glabāt |
| J335781 | der Amerikaner | B2 | Американец | amerikānis |
| J769456 | der Karton | B2 | картонска кутија | kartona kaste |
| J730209 | die Kompanie | B2 | чета | rota |
| J573283 | der Gewinner | B2 | победник • uzvarētājs | uzvarētājs |
| J958260 | das Visier | B2 | нишан | tēmeklis |
| J437463 | die Invasion | B2 | инвазија | iebrukums |
| J977973 | schnattern | B2 | брбори | pļāpāt |
| J704109 | keineswegs | B2 | никако | nekādā ziņā |
| J799848 | physisch | B2 | физички | fizisks |
| J175826 | moralisch | B2 | морален | morāls |
| J510429 | das Profil | B2 | профил | profils |
| J345847 | das Quartier | B2 | сместување • mītne | mītne |
| J189858 | die Substanz | B2 | супстанција | viela |
| J927102 | der Senator | B2 | сенатор | senators |
| J573411 | das Motiv | B2 | мотив | motīvs |
| J732963 | das Nickerchen | B2 | дремка | snauda |
| J354422 | rausholen | B2 | вади • извади | izvilkt ārā |
| J314937 | durchdrehen | B2 | полудува • полуди | zaudēt savaldību |
| J272644 | der Freak | B2 | чудак | dīvainis |
| J825213 | der Ausbruch | B2 | бегство | izlaušanās |
| J363368 | auflegen | B2 | ја спушта слушалката • ја спушти слушалката | nolikt klausuli |
| J911679 | vorerst | B2 | засега | pagaidām |
| J772544 | widerstehen | B2 | одолева • одолее | pretoties |
| J522808 | zusammenbrechen | B2 | се урива • се урне | sabrukt |
| J782357 | heimkommen | B2 | се враќа дома • се врати дома | pārnākt mājās |
| J616549 | der Look | B2 | изглед | izskats |
| J203044 | womit | B2 | со што | ar ko |
| J481872 | ohnehin | B2 | и онака | tā kā tā |
| J979147 | dastehen | B2 | стои таму | stāvēt |
| J370241 | wovon | B2 | од што | no kā |
| J332738 | der Informant | B2 | информатор | informators |
| J193745 | weswegen | B2 | зошто | kāpēc |
| J236265 | verdorben | B2 | расипан | sabojāts |
| J732672 | der Tempel | B2 | храм | templis |
| J420372 | der Flecken | B2 | дамка | traips |
| J370129 | kommunizieren | B2 | комуницира | sazināties |
| J255400 | das Set | B2 | комплет | komplekts |
| J660354 | nachsehen | B2 | проверявам • проверя | pārbaudīt |
| J181279 | der Inspektor | B2 | инспектор | inspektors |
| J769998 | verdecken | B2 | покрива • покрие | aizsegt |
| J175917 | die Patrouille | B2 | патрола | patruļa |
| J665802 | charmant | B2 | шармантен | burvīgs |
| J782255 | himmlisch | B2 | небесен | debešķīgs |
| J202717 | hinsehen | B2 | погледнува • погледне | paskatīties |
| J313704 | der Status | B2 | статус | statuss |
| J997525 | schiefgehen | B2 | тргнува наопаку • тргне наопаку | neizdoties |
| J337778 | abgefahren | B2 | откачен | traks (sarunvalodā) |
| J350139 | der Reiz | B2 | привлечност | pievilcība |
| J130165 | vorbeikommen | B2 | навраќа • наврати | iegriezties |
| J581836 | aua | B2 | ау | ai |
| J669110 | der Engel | B2 | ангел | eņģelis |
| J563742 | ausreden | B2 | доискажува • доискаже | izrunāties |
| J617314 | irgendwer | B2 | некој | kāds |
| J929768 | englisch | B2 | англиски | angļu |
| J382834 | der Jet | B2 | млазен авион | reaktīvā lidmašīna |
| J214164 | der Aufstand | B2 | востание | sacelšanās |
| J644324 | geheimnisvoll | B2 | таинствен | noslēpumains |
| J805756 | zur | B2 | кон | uz (zu + der) |
| J898668 | hinfahren | B2 | оди таму | aizbraukt turp |
| J476351 | der Wurm | B2 | црв | tārps |
| J513156 | die Phase | B2 | фаза | fāze |
| J372661 | der Feigling | B2 | страшливец | gļēvulis |
| J563859 | der Check | B2 | проверка | pārbaude |
| J810000 | reingehen | B2 | влизам • вляза | ieiet iekšā |
| J432865 | das Budget | B2 | буџет | budžets |
| J341095 | die Witwe | B2 | вдовица | atraitne |
| J656691 | der Kommunist | B2 | комунист | komunists |
| J762187 | die Funktion | B2 | функција | funkcija |
| J682229 | der Kommandant | B2 | командант | komandieris |
| J696773 | heulen | B2 | плаче | raudāt |
| J921629 | vornehm | B2 | отмен | cēls |
| J297491 | definitiv | B2 | дефинитивно | noteikti |
| J345020 | das Autogramm | B2 | автограм | autogrāfs |
| J619232 | quitt | B2 | квит | kvit |
| J730314 | unsichtbar | B2 | невидлив | neredzams |
| J922727 | anderthalb | B2 | еден и пол | pusotra |
| J596364 | winzig | B2 | мал | sīks |
| J167549 | das Komitee | B2 | комитет | komiteja |
| J958104 | aufsetzen | B2 | става • стави | uzlikt |
| J355000 | der Rebell | B2 | бунтовник | dumpinieks |
| J807482 | anheuern | B2 | ангажира | nolīgt |
| J407411 | der Vetter | B2 | братучед | brālēns |
| J578749 | die Option | B2 | опција | iespēja |
| J550684 | kreischen | B2 | пищи • писне | spiegt |
| J485637 | der Clown | B2 | кловн | klauns |
| J266876 | provozieren | B2 | провоцира | provocēt |
| J305442 | pinkeln | B2 | пишка | čurāt |
| J768309 | die Uhrzeit | B2 | време | pulksteņa laiks |
| J849350 | woanders | B2 | на друго место | kaut kur citur |
| J275823 | verstorben | B2 | починат | miris |
| J294488 | der Zwang | B2 | принуда | piespiešana |
| J231229 | exzellent | B2 | одличен | izcils |
| J919890 | die Legende | B2 | легенда | leģenda |
| J394769 | die Folter | B2 | мачење | spīdzināšana |
| J228889 | beinhalten | B2 | британски | ietvert |
| J692330 | evakuieren | B2 | евакуира | evakuēt |
| J367762 | basieren | B2 | се базира | balstīties |
| J558160 | das Pony | B2 | пони | ponijs |
| J187700 | der Spion | B2 | шпион | spiegs |
| J776669 | die Einsamkeit | B2 | осаменост | vientulība |
| J285474 | die Website | B2 | веб-страница | tīmekļa vietne |
| J118769 | der Pfeil | B2 | стрела | bulta |
| J760595 | auftauchen | B2 | се појавува • се појави | parādīties |
| J786807 | erstmal | B2 | прво | vispirms |
| J703662 | wiedergutmachen | B2 | поправа • поправи | izlabot |
| J410003 | der Kurier | B2 | курир | kurjers |
| J705519 | hinterlassen | B2 | остава • остави | atstāt |
| J250939 | das Echo | B2 | ехо | atbalss |
| J925767 | der Anblick | B2 | глетка | skats |
| J633753 | antun | B2 | прави • направи | nodarīt |
| J255930 | besagen | B2 | значи | nozīmēt |
| J597294 | die Story | B2 | приказна | stāsts |
| J864801 | zusammenarbeiten | B2 | соработува | sadarboties |
| J346745 | herausfinden | B2 | дознава • дознае | noskaidrot |
| J636034 | definieren | B2 | дефинира | definēt |
| J392849 | der Flieger | B2 | авион | lidmašīna |
| J519764 | der Farmer | B2 | фармер | fermeris |
| J972493 | nee | B2 | не | nē |
| J985448 | jedermann | B2 | секој | ikviens |
| J938192 | die Frequenz | B2 | фреквенција | frekvence |
| J907150 | der Mandant | B2 | комесар | klients (advokāta) |
| J885416 | die Pest | B2 | чума | mēris |
| J431433 | der Fang | B2 | улов | loms |
| J459570 | technisch | B2 | технички | tehnisks |
| J247034 | die Zauberei | B2 | волшебство | burvestība |
| J586426 | die Statue | B2 | статуа | statuja |
| J616931 | wozu | B2 | зошто | kam |
| J354243 | vereinen | B2 | обединува • обедини | apvienot |
| J951289 | besoffen | B2 | пијан | piedzēries |
| J201781 | der Cowboy | B2 | каубој | kovbojs |
| J814548 | die Korrektur | B2 | корекција | labojums |
| J738571 | erstklassig | B2 | првокласен | pirmklasīgs |
| J230239 | hinbringen | B2 | однесува • однесе | aiznest |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J919538 | die Trompete | B2 | труба | trompete |
| J175496 | das Koma | B2 | кома | koma |
| J721478 | der Alkoholiker | B2 | алкохоличар | alkoholiķis |
| J852200 | verbannen | B2 | прогонува • прогони | izraidīt |
| J290693 | der Teufel | B2 | ѓавол | velns |
| J537894 | der Football | B2 | американски фудбал | amerikāņu futbols |
| J360697 | das Schicksal | B2 | судбина | liktenis |
| J856007 | ticken | B2 | чука | tikšķēt |
| J468784 | stattdessen | B2 | наместо тоа | tā vietā |
| J365488 | das Argument | B2 | аргумент | arguments |
| J440465 | weiterhin | B2 | и понатаму | arī turpmāk |
| J259445 | dreckig | B2 | валкан | netīrs |
| J844981 | der Krach | B2 | бучава | troksnis |
| J185256 | ausrauben | B2 | ограбува • ограби | aplaupīt |
| J104036 | misstrauisch | B2 | недоверлив | neuzticīgs |
| J612980 | die Wirklichkeit | B2 | стварност | īstenība |
| J502893 | sichergehen | B2 | се уверува • се увери | pārliecināties |
| J628315 | der Abschaum | B2 | олош | padibenes |
| J892684 | die Episode | B2 | епизода | sērija |
| J972381 | zusammenhalten | B2 | се држат заедно | turēties kopā |
| J558306 | der/das Dschungel | B2 | џунгла | džungļi |
| J818175 | erstatten | B2 | надоместува • надомести | atlīdzināt |
| J144962 | zuliebe | B2 | заради | kāda labad |
| J321997 | der Gewinner | B2 | победник | uzvarētājs |
| J799348 | homosexuell | B2 | хомосексуален | homoseksuāls |
| J908242 | das Dynamit | B2 | динамит | dinamīts |
| J202494 | der Zaun | B2 | ограда | žogs |
| J490353 | der Zentimeter | B2 | сантиметар | centimetrs |
| J112808 | der Donut | B2 | крофна | virtulis |
| J755917 | das Tagebuch | B2 | дневник | dienasgrāmata |
| J963068 | piepen | B2 | пиука | pīkstēt |
| J675928 | einzigartig | B2 | уникатен | unikāls |
| J802586 | enorm | B2 | огромен | milzīgs |
| J977642 | die Version | B2 | верзија | versija |
| J958210 | das Klo | B2 | тоалет | tualete |
| J471936 | erschaffen | B2 | создава | radīt |
| J823938 | die Heirat | B2 | венчавка | laulības |
| J393254 | bewirken | B2 | предизвикува • предизвика | panākt |
| J442932 | sicherstellen | B2 | обезбедува • обезбеди | nodrošināt |
| J224887 | das Halloween | B2 | Ноќ на вештерките | Helovīns |
| J772451 | misstrauisch | B2 | недоверчив | neuzticīgs |
| J475083 | weglaufen | B2 | бега • избега | aizbēgt |
| J836389 | das Quartier | B2 | сместување | mītne |
| J676281 | anonym | B2 | анонимен | anonīms |
| J871384 | abhauen | B2 | бега | aizlaisties |
| J973052 | besorgt | B2 | загрижен | norūpējies |
| J139686 | der/das Level | B2 | ниво | līmenis |
| J502644 | bemerkenswert | B2 | забележителен | ievērojams |
| J593952 | quasi | B2 | такаречи | tā teikt |
| J629773 | beinhalten | B2 | содржи | ietvert |
| J855990 | die Logik | B2 | логика | loģika |
| J230237 | die Chemikalie | B2 | хемикалија | ķīmiska viela |
| J638958 | aufsteigen | B2 | се искачува • се искачи | pacelties |
| J290932 | die Mama | B2 | мама | mamma |
| J809238 | ausflippen | B2 | полудува • полуди | zaudēt savaldību |
| J178334 | das Privileg | B2 | привилегија | privilēģija |
| J637900 | der Roboter | B2 | робот | robots |
| J775025 | der Brite | B2 | Британец | brits |
