# UZDEVUMS: luksemburgiešu (LB) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/lb.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — LUKSEMBURGIEŠU (LB).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Luksemburgiešu valoda pēc LOD (lod.lu) un oficiālās ortogrāfijas; lietvārdi ar lielo burtu. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J682825 | die Disco | A1 | Disco | diskotēka |
| J607939 | der Opa | A1 | Bopi | vectētiņš |
| J670090 | der Geburtsort | A1 | Gebuertsuert | dzimšanas vieta |
| J748115 | später | A1 | méi spéit | vēlāk |
| J484429 | die Ansage | A1 | Ukënnegung | paziņojums |
| J630827 | die Woche | A1 | Woch | nedēļa |
| J424371 | das Einzelzimmer | A1 | Eenzelzëmmer | vienvietīgs numurs |
| J264415 | die Entschuldigung | A1 | Entschëllegung | atvainošanās |
| J182560 | das Ausland | A1 | Ausland | ārzemes |
| J679817 | das Fahrrad | A1 | Vëlo | velosipēds |
| J945488 | möchten | A1 | wëllen | vēlēties |
| J458450 | die Zeitung | A1 | Zeitung | avīze |
| J617388 | plus | A1 | plus | plus |
| J637745 | der Ehemann | A1 | Mann | vīrs |
| J963140 | die Hausaufgabe | A1 | Hausaufgab | mājasdarbs |
| J851480 | das Wort | A1 | Wuert | vārds |
| J217784 | circa | A1 | ongeféier | apmēram |
| J109457 | der/die Deutsche | A1 | Däitschen | vācietis |
| J477595 | minus | A1 | minus | mīnus |
| J871130 | der Arbeitsplatz | A1 | Aarbechtsplaz | darbavieta |
| J124692 | der Mexikaner | A1 | Mexikaner | meksikānis |
| J407900 | aussehen | A1 | ausgesinn | izskatīties |
| J801577 | der Vermieter | A1 | Proprietär | izīrētājs |
| J561509 | der Ausflug | A1 | Ausfluch | ekskursija |
| J292391 | die Durchsage | A1 | Duerchsoen | paziņojums pa skaļruni |
| J923170 | das Apartment | A1 | Appartement | apartaments |
| J430794 | der/die Erwachsene | A1 | Erwuessenen | pieaugušais |
| J939486 | woher | A1 | wouhier | no kurienes |
| J212987 | Mexiko | A1 | Mexiko | Meksika |
| J993248 | duschen | A1 | duschen | iet dušā |
| J562320 | das Studium | A1 | Studium | studijas |
| J345940 | Deutschland | A1 | Däitschland | Vācija |
| J453617 | das Praktikum | A1 | Stage | prakse |
| J759371 | der Verkäufer | A1 | Verkeefer | pārdevējs |
| J248419 | das Hobby | A1 | Hobby | hobijs |
| J753006 | geschlossen | A1 | zou | slēgts |
| J712487 | ausfüllen | A1 | ausfëllen | aizpildīt |
| J379205 | ausfüllen | A1 | Mexikaner | aizpildīt |
| J852350 | das Geburtsjahr | A1 | Gebuertsjoer | dzimšanas gads |
| J401809 | der Finne | A1 | Finn | soms |
| J873503 | die Entschuldigung | A1 | Entschëllegung • atvainošanās | atvainošanās |
| J868705 | die Fahrkarte | A1 | Billjee | braukšanas biļete |
| J240954 | die Aussage | A1 | Ausso | apgalvojums |
| J118404 | abfliegen | A1 | fortfléien | izlidot |
| J351014 | das Frühjahr | A1 | Fréijoer | pavasaris |
| J925600 | mitkommen | A1 | matkommen | nākt līdzi |
| J683512 | der Hausmann | A1 | Hausmann | mājsaimnieks |
| J252443 | man | A1 | een | (vispārīgs teikuma priekšmets) |
| J188736 | daneben | A1 | dernieft | blakus |
| J943921 | zahlen | A1 | bezuelen | maksāt |
| J259317 | der Familienname | A1 | Familljennumm | uzvārds |
| J263644 | das Doppelzimmer | A1 | Duebelzëmmer | divvietīgs numurs |
| J986518 | die Freizeit | A1 | Fräizäit | brīvais laiks |
| J438238 | die Papiere | A1 | Pabeieren | dokumenti |
| J901583 | überweisen | A1 | iwwerweisen | pārskaitīt |
| J567949 | einkaufen | A1 | akafen | iepirkties |
| J377810 | der Ausgang | A1 | Ausgang | izeja |
| J805026 | die Ehefrau | A1 | Fra | sieva |
| J791513 | die Wohnung | A1 | Wunneng | dzīvoklis |
| J420286 | kriegen | A1 | kréien | dabūt |
| J943665 | die Finnin | A1 | Finnin | soma |
| J150724 | der Ausländer | A1 | Auslänner | ārzemnieks |
| J245795 | wir | A1 | mir | mēs |
| J885498 | die Auskunft | A1 | Renseignement | uzziņa |
| J721205 | die Praxis | A1 | Cabinet | ārsta prakse |
| J936384 | der Türke | A1 | Tierk | turks |
| J537821 | das Baby | A1 | Puppelchen | zīdainis |
| J997224 | wunderbar | A1 | wonnerbar | brīnišķīgs |
| J942340 | wohnen | A1 | wunnen | dzīvot |
| J537670 | hallo | A1 | moien | sveiki |
| J396185 | danke | A1 | merci | paldies |
| J757503 | der Test | A1 | Test | tests |
| J660091 | das Doppelzimmer | A1 | Doppelzimmer | divvietīgs numurs |
| J390132 | wohin | A1 | wouhin | uz kurieni |
| J916085 | die Woche | A1 | kréien | nedēļa |
| J842551 | ausmachen | A1 | ausmaachen | izslēgt |
| J526880 | buchstabieren | A1 | buschtawéieren | nosaukt pa burtiem |
| J470505 | die Oma | A1 | Bomi | vecmāmiņa |
| J816719 | Finnland | A1 | Finnland | Somija |
| J848760 | mitbringen | A1 | matbréngen | atnest līdzi |
| J851861 | ankreuzen | A1 | ukräizen | atzīmēt ar krustiņu |
| J897772 | tschüss | A1 | äddi | atā |
| J142487 | geöffnet | A1 | op | atvērts |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J876627 | die Suppe | A2 | Zopp | zupa |
| J833291 | montags | A2 | méindes | pirmdienās |
| J577212 | das Taschengeld | A2 | Täschegeld | kabatas nauda |
| J724169 | der Zahn | A2 | Zant | zobs |
| J229421 | stressig | A2 | stresseg | saspringts |
| J866706 | online | A2 | online | tiešsaistē |
| J850214 | der Angestellter | A2 | Employé | darbinieks |
| J835455 | das Rezept | A2 | Rezept | recepte |
| J990574 | Europa | A2 | typesch | Eiropa |
| J552588 | die Suppe | A2 | hoffentlech | zupa |
| J167977 | die Wolke | A2 | Wollek | mākonis |
| J716340 | der Name | A2 | Tipp | vārds (personas) |
| J831475 | freitags | A2 | freides | piektdienās |
| J172063 | außer | A2 | ausser | izņemot |
| J195151 | der Ehepartner | A2 | Partner | laulātais draugs |
| J135923 | der Witz | A2 | Witz | joks |
| J835963 | die Ausbildung | A2 | Ausbildung | izglītība |
| J712414 | viermal | A2 | véiermol | četras reizes |
| J625678 | ausgehen | A2 | ausgoen | iziet (izklaidēties) |
| J526843 | nebenan | A2 | niewendrun | blakus |
| J122636 | der Mechaniker | A2 | Mecanicien | mehāniķis |
| J480703 | die Geldbörse | A2 | Portmonni | maks |
| J910371 | der Wunsch | A2 | Wonsch | vēlēšanās |
| J290269 | das Konzert | A2 | Concert | koncerts |
| J235906 | der Winter | A2 | Wanter | ziema |
| J947259 | das Quiz | A2 | Quiz | viktorīna |
| J471283 | komisch | A2 | komesch | dīvains |
| J252210 | basteln | A2 | bastelen | meistarot |
| J193124 | aufregend | A2 | spannend | aizraujošs |
| J624044 | der Zettel | A2 | Ziedel | zīmīte |
| J173496 | der Sportplatz | A2 | Sportsterrain | sporta laukums |
| J650167 | der Club | A2 | Club | klubs |
| J293966 | der Tipp | A2 | Tipp | padoms |
| J844606 | renovieren | A2 | renovéieren | remontēt |
| J115589 | surfen | A2 | surfen | sērfot |
| J834674 | vorn | A2 | vir | priekšā |
| J351598 | chatten | A2 | chatten | čatot |
| J610559 | der Luxemburger | A2 | Lëtzebuerger | luksemburgietis |
| J276098 | österreichisch | A2 | éisträichesch | austriešu |
| J934261 | das Festival | A2 | Festival | festivāls |
| J663036 | fantastisch | A2 | fantastesch | fantastisks |
| J906321 | mittwochs | A2 | mëttwochs | trešdienās |
| J755670 | die Zeitschrift | A2 | Zäitschrëft | žurnāls |
| J981457 | romantisch | A2 | romantesch | romantisks |
| J420997 | der Name | A2 | Numm | vārds (personas) |
| J854360 | preiswert | A2 | bëlleg | izdevīgs |
| J875806 | wenigstens | A2 | op d'mannst | vismaz |
| J115950 | der Auszubildender | A2 | Léierjong | māceklis |
| J893603 | schweizerisch | A2 | schwäizeresch | šveiciešu |
| J526851 | das Tablet | A2 | Tablet | planšetdators |
| J945346 | der/das Blog | A2 | Blog | blogs |
| J619826 | die Reinigung | A2 | Botzerei | ķīmiskā tīrītava |
| J150871 | wünschen | A2 | wënschen | vēlēt |
| J506786 | die Ermäßigung | A2 | Reduktioun | atlaide |
| J310087 | die Gabel | A2 | Forschett | dakša |
| J455195 | das Produkt | A2 | Produkt | produkts |
| J534706 | der Workshop | A2 | Workshop | darbnīca |
| J892949 | nächste | A2 | nächst | nākamais |
| J787985 | donnerstags | A2 | donneschdes | ceturtdienās |
| J105787 | der Krankenpfleger | A2 | Infirmier | medbrālis |
| J694788 | das Poster | A2 | Plakat | plakāts |
| J421541 | der Hamburger | A2 | Hamburger | hamburgers |
| J219833 | beenden | A2 | ofschléissen | pabeigt |
| J429865 | diskutieren | A2 | diskutéieren | diskutēt |
| J153549 | ausruhen | A2 | ausrouen | atpūsties |
| J951736 | das Zentrum | A2 | Zentrum | centrs |
| J358931 | der Fahrplan | A2 | Fuerplang | kustības saraksts |
| J252461 | der Stadtplan | A2 | Stadplang | pilsētas plāns |
| J100445 | der Hamburger | A2 | Hamburger • hamburgers | hamburgers |
| J128504 | der Babysitter | A2 | Babysitter | aukle |
| J354840 | das Radio | A2 | Radio | radio |
| J753499 | Europa | A2 | Europa | Eiropa |
| J592626 | die Nudel | A2 | Nuddel | nūdele |
| J877977 | beantworten | A2 | beäntweren | atbildēt |
| J843740 | sportlich | A2 | sportlech | sportisks |
| J669199 | dienstags | A2 | dënschdes | otrdienās |
| J877590 | leidtun | A2 | leed doen | būt žēl |
| J794532 | der Rundgang | A2 | Tour | apskates gājiens |
| J150409 | der Fotoapparat | A2 | Fotoapparat | fotoaparāts |
| J138310 | das Schlafzimmer | A2 | Schlofzëmmer | guļamistaba |
| J374386 | zeigen | A2 | weisen | rādīt |
| J910079 | der Supermarkt | A2 | Supermarché | lielveikals |
| J782629 | luxemburgisch | A2 | lëtzebuergesch | luksemburgiešu |
| J867417 | der Star | A2 | Star | zvaigzne |
| J446478 | der Handwerker | A2 | Handwierker | amatnieks |
| J240632 | fotografieren | A2 | fotograféieren | fotografēt |
| J129907 | Österreich | A2 | Éisträich | Austrija |
| J562173 | hoffentlich | A2 | hoffentlech | cerams |
| J413147 | blöd | A2 | domm | stulbs |
| J640241 | auspacken | A2 | auspaken | izsaiņot |
| J551974 | der/das Link | A2 | Link | saite |
| J744310 | die Baustelle | A2 | Chantier | būvlaukums |
| J743315 | der Arbeitstag | A2 | Aarbechtsdag | darbdiena |
| J828900 | witzig | A2 | witzeg | asprātīgs |
| J628945 | der Umzug | A2 | Plënner | pārcelšanās |
| J161228 | der Krankenpfleger | A2 | Infirmier • medbrālis | medbrālis |
| J275529 | die Kenntnisse | A2 | Wëssen | zināšanas |
| J526630 | samstags | A2 | samschdes | sestdienās |
| J451137 | sonntags | A2 | sonndes | svētdienās |
| J387513 | das Team | A2 | Equipe | komanda |
| J804629 | vorher | A2 | virdrun | iepriekš |
| J230712 | der Österreicher | A2 | Éisträicher | austrietis |
| J829755 | die Ahnung | A2 | Anung | nojauta |
| J665575 | Luxemburg | A2 | Lëtzebuerg | Luksemburga |
| J831082 | kontrollieren | A2 | kontrolléieren | pārbaudīt |
| J153382 | sympathisch | A2 | sympathesch | simpātisks |
| J274400 | die Verspätung | A2 | Verspéidung | kavēšanās |
| J341476 | wirklich | A2 | wierklech | tiešām |
| J779679 | die Wurst | A2 | Wurscht | desa |
| J983999 | das Wohnzimmer | A2 | Stuff | dzīvojamā istaba |
| J169608 | super | A2 | super | lielisks |
| J505250 | die Grippe | A2 | Gripp | gripa |
| J272899 | die Süßigkeiten | A2 | Kamellen | saldumi |
| J293034 | als | A2 | als | kā |
| J269230 | buchen | A2 | reservéieren | rezervēt |
| J994814 | der/das Laptop | A2 | Laptop | klēpjdators |
| J467432 | die Zahl | A2 | Zuel | skaitlis |
| J653310 | planen | A2 | plangen | plānot |
| J627905 | der Polizist | A2 | Polizist | policists |
| J113034 | typisch | A2 | typesch | tipisks |
| J797879 | der Motorroller | A2 | Scooter | motorollers |
| J652108 | der Schweizer | A2 | Schwäizer | šveicietis |
| J600964 | das Konzert | A2 | Schwäizer | koncerts |
| J445382 | die Ampel | A2 | Verkéiersluucht | luksofors |
| J204882 | ausgeben | A2 | ausginn | tērēt |
| J403574 | der Techniker | A2 | Techniker | tehniķis |
| J621569 | das Projekt | A2 | Projet | projekts |
| J653021 | das Zelt | A2 | Zelt | telts |
| J504270 | der Krimi | A2 | Krimi | detektīvfilma |
| J906048 | die Fundsachen | A2 | Fonnsaachen | atrastās mantas |
| J417884 | das Stockwerk | A2 | Stack | stāvs |
| J771729 | raus | A2 | eraus | ārā |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J750329 | zumindest | B1 | op d'mannst | vismaz |
| J777460 | die Unterhaltung | B1 | Ënnerhalung | saruna |
| J183121 | die Vermietung | B1 | Verlounung | izīrēšana |
| J601899 | das Forum | B1 | Forum | forums |
| J456439 | die Personalien | B1 | Personalien | personas dati |
| J553974 | die Zahncreme | B1 | Zännpasta | zobu pasta |
| J699048 | die Erhöhung | B1 | Erhéijung | paaugstinājums |
| J454448 | die Betreuung | B1 | Betreiung | aprūpe |
| J281059 | die Überweisung | B1 | Iwwerweisung | pārskaitījums |
| J952838 | die Zeichnung | B1 | Zeechnung | zīmējums |
| J692292 | das Kennzeichen | B1 | Plackennummer | numura zīme |
| J887459 | das Golf | B1 | Golf | golfs |
| J531470 | das Cola | B1 | Cola | kola |
| J681300 | soviel | B1 | souvill | cik |
| J263673 | zurechtkommen | B1 | eens ginn | tikt galā |
| J824121 | der Killer | B1 | Killer | slepkava |
| J881581 | das Erlebnis | B1 | Erliefnes | piedzīvojums |
| J577273 | zählen | B1 | zielen | skaitīt |
| J602022 | die Fitness | B1 | Fitness | fitness |
| J828763 | die Steckdose | B1 | Steckdous | kontaktligzda |
| J273242 | spüren | B1 | spieren | sajust |
| J646353 | hinweisen | B1 | drop hiweisen | norādīt |
| J183942 | die Rufnummer | B1 | Telefonsnummer | tālruņa numurs |
| J835957 | die Reportage | B1 | Reportage | reportāža |
| J648487 | zugehen | B1 | zugehen | notikt |
| J263125 | der Praktikant | B1 | Stagiaire | praktikants |
| J378840 | die Theorie | B1 | Theorie | teorija |
| J189561 | die Wirtschaft | B1 | Wirtschaft | saimniecība |
| J738076 | die Zange | B1 | Zaang | knaibles |
| J766757 | operieren | B1 | operéieren | operēt |
| J343061 | zuschauen | B1 | nokucken | skatīties |
| J256823 | geschieden | B1 | gescheet | šķīries |
| J282859 | die DVD | B1 | DVD | DVD |
| J651380 | der Zeitpunkt | B1 | Zäitpunkt | brīdis |
| J908735 | statistisch | B1 | statistesch | statistisks |
| J590297 | das Zertifikat | B1 | Zertifikat | sertifikāts |
| J554303 | das Hilfsmittel | B1 | Hëllefsmëttel | palīglīdzeklis |
| J452846 | tagsüber | B1 | am Dag | dienā |
| J630740 | die Mobilität | B1 | Mobilitéit | mobilitāte |
| J220022 | die Türkei | B1 | Tierkei | Turcija |
| J760065 | dekorieren | B1 | dekoréieren | dekorēt |
| J907608 | traditionell | B1 | traditionell | tradicionāls |
| J329613 | die Wolle | B1 | Woll | vilna |
| J727833 | genauso | B1 | genauso | tieši tāpat |
| J483885 | der Minister | B1 | Minister | ministrs |
| J914399 | rauf | B1 | erop | augšā |
| J229003 | die Klassenarbeit | B1 | Prüfung | kontroldarbs |
| J305980 | der Gehsteig | B1 | Trottoir | ietve |
| J583137 | die Wanderung | B1 | Wanderung | pārgājiens |
| J254682 | der Beleg | B1 | Quittung | čeks |
| J910449 | die Nachhilfe | B1 | Nohëllef | privātstundas |
| J431747 | digital | B1 | digital | digitāls |
| J490500 | sodass | B1 | sou datt | tā ka |
| J603146 | das Zeichen | B1 | Zeechen | zīme |
| J197905 | staubsaugen | B1 | staubsaugen | sūkt putekļus |
| J189814 | lila | B1 | mof | violets |
| J982206 | zugehen | B1 | zougoen | notikt |
| J926998 | die Umfrage | B1 | Ëmfro | aptauja |
| J753782 | virtuell | B1 | virtuell | virtuāls |
| J980276 | das Mobiltelefon | B1 | ok | mobilais tālrunis |
| J569179 | der Anspruch | B1 | Usproch | prasība |
| J137088 | der Ketschup | B1 | Ketchup | kečups |
| J489476 | betrunken | B1 | betrunken | piedzēries |
| J638381 | die Zutaten | B1 | Zutaten | sastāvdaļas |
| J459676 | der Umweltschutz | B1 | Ëmweltschutz | vides aizsardzība |
| J843968 | das Steak | B1 | Bifdeck | steiks |
| J993482 | die Terrasse | B1 | Terrass | terase |
| J804120 | feststehen | B1 | feststoen | būt noteiktam |
| J986203 | der/das Plastik | B1 | Plastik | plastmasa |
| J784756 | präsentieren | B1 | presentéieren | prezentēt |
| J636757 | anerkennen | B1 | unerkennen | atzīt |
| J405051 | fair | B1 | fair | godīgs |
| J538712 | die Berufsschule | B1 | Handwierkerschoul | arodskola |
| J918851 | die Wiederholung | B1 | Widderhuelung | atkārtojums |
| J304116 | anschließen | B1 | uschléissen | pieslēgt |
| J375067 | die Begründung | B1 | Begrënnung | pamatojums |
| J837840 | Ukraine | B1 | Ukrain | Ukraina |
| J831075 | wohl | B1 | wuel | laikam |
| J351776 | öfter | B1 | méi oft | biežāk |
| J478985 | vorne | B1 | vir | priekšā |
| J123615 | selber | B1 | selwer | pats |
| J108204 | die Aushilfe | B1 | Aushëllef | palīgstrādnieks |
| J934680 | ausfallen | B1 | ausfalen | nenotikt |
| J961677 | wiederholt | B1 | widderholl | atkārtoti |
| J327902 | betrunken | B1 | voll | piedzēries |
| J240832 | ernsthaft | B1 | eescht | nopietns |
| J933352 | der Bundespräsident | B1 | Bundespresident | federālais prezidents |
| J271333 | kritisch | B1 | kritesch | kritisks |
| J564113 | der Wohnort | B1 | Wunnuert | dzīvesvieta |
| J824803 | die Förderung | B1 | Fërderung | atbalsts |
| J175892 | die Realität | B1 | Realitéit | realitāte |
| J253890 | zelten | B1 | zelten | dzīvot teltī |
| J942441 | korrigieren | B1 | korrigéieren | labot |
| J741212 | zugänglich | B1 | zougänglech | pieejams |
| J307768 | der Spot | B1 | Spot | reklāmas klips |
| J895741 | der/die Tote | B1 | Doudegen | mirušais |
| J500152 | Tierpark | B1 | Déierepark | zooloģiskais dārzs |
| J312032 | die Bedienungsanleitung | B1 | Bedienungsuleedung | lietošanas instrukcija |
| J244607 | vergnügt | B1 | vergnügt | jautrs |
| J395814 | der Profi | B1 | Proffi | profesionālis |
| J612912 | der Respekt | B1 | Respekt | cieņa |
| J961436 | die Biologie | B1 | Biologie | bioloģija |
| J678444 | die Wunde | B1 | Wonn | brūce |
| J235132 | tippen | B1 | tippen | rakstīt (uz tastatūras) |
| J913633 | der Nationalfeiertag | B1 | Nationalfeierdag | valsts svētki |
| J937929 | der Pfleger | B1 | Fleeger | kopējs |
| J609803 | minimal | B1 | minimal | minimāls |
| J104265 | der Rechner | B1 | Computer | dators |
| J229751 | genauso | B1 | genee esou | tieši tāpat |
| J554218 | der Song | B1 | Lidd | dziesma |
| J370588 | die Integration | B1 | Integratioun | integrācija |
| J844820 | die Sauce | B1 | Zooss | mērce |
| J999443 | normalerweise | B1 | normalerweis | parasti |
| J219288 | die Überstunde | B1 | Iwwerstonn | virsstunda |
| J111660 | der Protest | B1 | Protest | protests |
| J555184 | Wunder | B1 | Wonner | brīnums |
| J859090 | der Kontinent | B1 | Kontinent | kontinents |
| J529315 | das Prost | B1 | prost | prieka! |
| J140652 | das Haustier | B1 | Hausdéier | mājdzīvnieks |
| J543581 | der Schreck | B1 | Schreck | izbīlis |
| J306589 | die Rückmeldung | B1 | Feedback | atgriezeniskā saite |
| J842168 | die Unterstützung | B1 | Ënnerstëtzung | atbalsts |
| J844147 | die Reklame | B1 | Reklamm | reklāma |
| J816108 | der Lerner | B1 | Léierender | apguvējs |
| J282863 | die Überzeugung | B1 | Iwwerzeegung | pārliecība |
| J653233 | schick | B1 | schick | elegants |
| J254903 | realistisch | B1 | realistesch | reālistisks |
| J768294 | der Profisportler | B1 | Profisportler | profesionāls sportists |
| J585142 | die City | B1 | Stadzentrum | pilsētas centrs |
| J157551 | die Überraschung | B1 | Iwwerraschung | pārsteigums |
| J129949 | der Bundestag | B1 | Bundesdag | Bundestāgs |
| J480768 | einzahlen | B1 | abezuelen | iemaksāt |
| J214608 | ausländisch | B1 | auslännesch | ārzemju |
| J617639 | konservativ | B1 | konservativ | konservatīvs |
| J892923 | der Snack | B1 | Snack | uzkoda |
| J744513 | stilistisch | B1 | stilistesch | stilistisks |
| J523541 | die Migration | B1 | Migratioun | migrācija |
| J893101 | beantragen | B1 | ufroen | pieprasīt |
| J514973 | maximal | B1 | maximal | maksimāli |
| J861353 | der Azubi | B1 | Léierjong | māceklis |
| J438588 | spätestens | B1 | spéitstens | vēlākais |
| J509787 | die Planung | B1 | Planifikatioun | plānošana |
| J468796 | die Kindertagesstätte | B1 | Crèche | bērnudārzs |
| J948199 | die Ausnahme | B1 | Ausnam | izņēmums |
| J236330 | der Swimmingpool | B1 | Schwämm | peldbaseins |
| J325925 | mittags | B1 | mëttes | pusdienlaikā |
| J621397 | einschließlich | B1 | inklusiv | ieskaitot |
| J462186 | die Statistik | B1 | Statistik | statistika |
| J181870 | der Bürgermeister | B1 | Buergermeeschter | mērs |
| J584499 | kaputtmachen | B1 | futti maachen | salauzt |
| J550794 | hochladen | B1 | eroplueden | augšupielādēt |
| J240387 | aufschreiben | B1 | opschreiwen | pierakstīt |
| J410597 | national | B1 | national | nacionāls |
| J691015 | der Kursleiter | B1 | Formateur | kursa vadītājs |
| J491098 | der/die Studierende | B1 | Student | students |
| J672585 | vermissen | B1 | vermëssen | ilgoties |
| J233399 | die Reservierung | B1 | Reservatioun | rezervācija |
| J309979 | das Tennis | B1 | Tennis | teniss |
| J129500 | die Forderung | B1 | Fuerderung | prasība |
| J118313 | der Transport | B1 | Transport | transports |
| J115750 | die Ausfahrt | B1 | Ausfaart | izbrauktuve |
| J688180 | rechtlich | B1 | rechtlech | juridisks |
| J479144 | erkältet | B1 | gepaakt | saaukstējies |
| J127298 | die Übersetzung | B1 | Iwwersetzung | tulkojums |
| J613991 | zentral | B1 | zentral | centrāls |
| J522414 | ausschließen | B1 | ausschléissen | izslēgt |
| J967219 | abwaschen | B1 | ofwäschen | mazgāt traukus |
| J769279 | der Rabatt | B1 | Rabatt | atlaide |
| J884708 | die Broschüre | B1 | Broschür | brošūra |
| J790062 | die Kneipe | B1 | Bistro | krogs |
| J774975 | waagerecht | B1 | horizontal | horizontāls |
| J967865 | okay | B1 | ok | labi |
| J686773 | vermissen | B1 | feststoen | ilgoties |
| J266451 | die Präsentation | B1 | Presentatioun | prezentācija |
| J436235 | Schweiz | B1 | Schwäiz | Šveice |
| J843170 | begrenzt | B1 | begrenzt | ierobežots |
| J943820 | beruflich | B1 | berufflech | profesionāls |
| J865987 | der Mieter | B1 | Locataire | īrnieks |
| J346766 | der Akku | B1 | Akku | akumulators |
| J220994 | runterwerfen | B1 | erofgeheien | nomest lejā |
| J621872 | ansprechen | B1 | uschwätzen | uzrunāt |
| J331170 | cool | B1 | cool | forši |
| J809067 | twittern | B1 | twitteren | tvītot |
| J745339 | spazieren | B1 | spadséieren | pastaigāties |
| J491300 | anzeigen | B1 | denoncéieren | ziņot (policijai) |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J194883 | ängstlich | B1 | ängschtlech | bailīgs |
| J731693 | die Verabredung | B1 | Rendez-vous | tikšanās |
| J617284 | die Ausnahme | B1 | vuneneen | izņēmums |
| J324204 | siezen | B1 | siezen | uzrunāt ar „Sie” |
| J548400 | der Geldautomat | B1 | Bancomat | bankomāts |
| J861336 | das Amt | B1 | Amt | iestāde |
| J492028 | die Zeugin | B1 | Zeien | lieciniece |
| J190409 | selber | B1 | selber | pats |
| J552469 | voraussichtlich | B1 | viraussiichtlech | paredzams |
| J416747 | googeln | B1 | googelen | meklēt Google |
| J503747 | der Metzger | B1 | Metzler | miesnieks |
| J568336 | die Fußgängerzone | B1 | Foussgängerzon | gājēju zona |
| J295753 | die Badewanne | B1 | Buedbidden | vanna |
| J165811 | der Kopierer | B1 | Kopéierer | kopētājs |
| J425683 | der Umweltschutz | B1 | Erhuelung | vides aizsardzība |
| J739900 | aufwachen | B1 | erwächen | pamosties |
| J751741 | jeweils | B1 | jeeweils | katrreiz |
| J124929 | der Fachmann | B1 | Fachmann | speciālists |
| J132505 | der Antwortbogen | B1 | Äntwertbogen | atbilžu lapa |
| J394015 | die Trennung | B1 | Trennung • šķiršanās | šķiršanās |
| J548983 | das Girokonto | B1 | Compte courant | norēķinu konts |
| J367841 | finanziell | B1 | finanziell | finansiāls |
| J154551 | das Modul | B1 | Modüll | modulis |
| J143803 | die Recherche | B1 | Recherche | izpēte |
| J369862 | ausschließlich | B1 | ausschliisslech | tikai |
| J501128 | das Wörterbuch | B1 | Dictionnaire | vārdnīca |
| J597542 | die Mahnung | B1 | Rappel | atgādinājums (par parādu) |
| J520366 | der Anbieter | B1 | Dokumenter | pakalpojumu sniedzējs |
| J622119 | die Schulden | B1 | Scholden | parādi |
| J320916 | neulich | B1 | deslescht | nesen |
| J901251 | die Halbpension | B1 | Hallefpensioun | pusiepansija |
| J866908 | chic | B1 | schick | elegants |
| J419664 | die Zweitsprache | B1 | Zweetsprooch | otrā valoda |
| J579050 | der Strafzettel | B1 | Avertissement taxé | soda kvīts |
| J845110 | der Manager | B1 | Manager | menedžeris |
| J942192 | alternativ | B1 | alternativ | alternatīvs |
| J757698 | die Trennung | B1 | Trennung | šķiršanās |
| J133682 | die Gitarre | B1 | Gittar | ģitāra |
| J392259 | der Abfalleimer | B1 | Dreckskëscht | atkritumu tvertne |
| J773282 | Reform | B1 | Reform | reforma |
| J780541 | jederzeit | B1 | zu all Moment | jebkurā laikā |
| J860856 | der Einbruch | B1 | Abroch | ielaušanās |
| J928523 | anschaffen | B1 | uschafen | iegādāties |
| J509403 | die Therapie | B1 | Therapie | terapija |
| J475463 | zuständig | B1 | zoustänneg | atbildīgs |
| J706904 | pauschal | B1 | pauschal | kopumā |
| J172145 | umso | B1 | ëmsou | jo |
| J147713 | die Ausgabe | B1 | Ausgab | izdevums |
| J568859 | die Couch | B1 | Kannapee | dīvāns |
| J583167 | das Kraftfahrzeug | B1 | Motorgefier | mehāniskais transportlīdzeklis |
| J305736 | die Unterlagen | B1 | Dokumenter | dokumenti |
| J950000 | feucht | B1 | fiicht | mitrs |
| J107967 | der Ausdruck | B1 | Ausdrock | izteiciens |
| J382203 | worüber | B1 | iwwer wat | par ko |
| J591300 | fällig | B1 | fälleg | maksājams |
| J396913 | die Lehrstelle | B1 | Léierplaz | mācekļa vieta |
| J969222 | die Technologie | B1 | Technologie | tehnoloģija |
| J499975 | das Golfspiel | B1 | Golfspill | golfa spēle |
| J786013 | der Ingenieur | B1 | Ingenieur | inženieris |
| J331914 | der Migrant | B1 | Migrant | migrants |
| J223442 | Medien | B1 | Medien • plašsaziņas līdzekļi | plašsaziņas līdzekļi |
| J753987 | Medien | B1 | Medien | plašsaziņas līdzekļi |
| J317059 | Ostsee | B1 | Ostsee | Baltijas jūra |
| J980369 | der Pinguin | B1 | Pinguin | pingvīns |
| J689342 | garantieren | B1 | garantéieren | garantēt |
| J633345 | hupen | B1 | tuten | taurēt |
| J844519 | Daten | B1 | Daten | dati |
| J106774 | die Forschung | B1 | Fuerschung | pētniecība |
| J609978 | ausdrucken | B1 | ausdrécken | izdrukāt |
| J568324 | abwärts | B1 | erof | lejup |
| J512367 | der Intensivkurs | B1 | Intensivcours | intensīvais kurss |
| J671957 | bloggen | B1 | bloggen | rakstīt blogu |
| J148783 | die Besprechung | B1 | Reunioun | apspriede |
| J390193 | der Notruf | B1 | Noutruff | ārkārtas izsaukums |
| J873888 | die Plattform | B1 | Plattform | platforma |
| J839290 | ausreichen | B1 | duergoen | pietikt |
| J100122 | der Radfahrer | B1 | Vëlosfuerer | velosipēdists |
| J952100 | jederzeit | B1 | Proffi | jebkurā laikā |
| J855911 | die Vollzeit | B1 | Vollzäit | pilna slodze |
| J633741 | die Fortbildung | B1 | Formatioun | kvalifikācijas celšana |
| J999730 | der Alltag | B1 | Alldag | ikdiena |
| J305729 | betreuen | B1 | betreien | aprūpēt |
| J478190 | abheben | B1 | ofhiewen | izņemt (naudu) |
| J246773 | der Lift | B1 | Lift | lifts |
| J604215 | nirgendwo | B1 | néierens | nekur |
| J755857 | ungewöhnlich | B1 | ongewéinlech | neparasts |
| J845135 | das Waschmittel | B1 | Wäschmëttel | mazgāšanas līdzeklis |
| J897872 | ausschließlich | B1 | ausschliisslech • tikai | tikai |
| J596614 | interkulturell | B1 | interkulturell | starpkultūru |
| J279104 | die Enttäuschung | B1 | Enttäuschung | vilšanās |
| J830005 | das Sandwich | B1 | Sandwich | sviestmaize |
| J937299 | das Abonnement | B1 | Abonnement | abonements |
| J301349 | der Friede | B1 | Fridden | miers |
| J478072 | die Einzahlung | B1 | Versement | iemaksa |
| J310235 | ausreichend | B1 | genuch | pietiekams |
| J999811 | der Sozialarbeiter | B1 | Sozialaarbechter | sociālais darbinieks |
| J243520 | sämtliche | B1 | sämtlech | visi |
| J616315 | die Akademie | B1 | Akademie | akadēmija |
| J844094 | die Versichertenkarte | B1 | CNS-Kaart | apdrošināšanas karte |
| J329377 | der Tagesablauf | B1 | Dagesoflaf | dienas kārtība |
| J903547 | kopieren | B1 | kopéieren | kopēt |
| J676246 | mailen | B1 | mailen | sūtīt e-pastu |
| J243689 | der Betreuer | B1 | Betreier | aprūpētājs |
| J492259 | die Bestätigung | B1 | Bestätegung | apstiprinājums |
| J322654 | gewöhnt | B1 | gewinnt | pieradis |
| J963292 | die Show | B1 | Show | šovs |
| J479358 | auseinander | B1 | auserneen | šķirti |
| J100359 | die Mittelschule | B1 | Lycée | vidusskola |
| J831456 | der Hausmeister | B1 | Concierge | apsaimniekotājs |
| J160093 | reduzieren | B1 | reduzéieren | samazināt |
| J906513 | violett | B1 | violett | violets |
| J539173 | türkisch | B1 | tierkesch | turku |
| J523832 | ankündigen | B1 | ukënnegen | paziņot |
| J128494 | ukrainisch | B1 | ukrainesch | ukraiņu |
| J113843 | der Einfall | B1 | Iddi | ideja |
| J760731 | der Tourismus | B1 | Tourismus | tūrisms |
| J847723 | der Wirt | B1 | Wiert | krodzinieks |
| J416298 | die Fantasie | B1 | Fantasie | fantāzija |
| J315815 | gucken | B1 | kucken | skatīties |
| J420689 | schminken | B1 | schminken | grimēties |
| J163330 | die Wirkung | B1 | Wierkung | iedarbība |
| J595588 | theoretisch | B1 | theoreetesch | teorētisks |
| J263891 | das Suchtmittel | B1 | Suchtmëttel | atkarību izraisoša viela |
| J282568 | das Souvenir | B1 | Souvenir | suvenīrs |
| J227001 | der Moderator | B1 | Presentateur | vadītājs (raidījuma) |
| J770303 | ausrichten | B1 | ausriichten | nodot (ziņu) |
| J816848 | anschließen | B1 | anschließen | pieslēgt |
| J473985 | begeistert | B1 | begeeschtert | sajūsmināts |
| J130443 | der Zeuge | B1 | Zeien | liecinieks |
| J397229 | farbig | B1 | faarweg | krāsains |
| J293580 | dauernd | B1 | dauernd | nepārtraukti |
| J308704 | überprüfen | B1 | iwwerpréiwen | pārbaudīt |
| J510995 | installieren | B1 | installéieren | instalēt |
| J833260 | die Zahnbürste | B1 | Zännbiischt | zobu birste |
| J587557 | das Mineralwasser | B1 | Mineralwaasser | minerālūdens |
| J212025 | das Verkehrszeichen | B1 | Stroosseschëld | ceļa zīme |
| J114350 | zukünftig | B1 | zukünfteg | nākotnes |
| J721909 | der Umtausch | B1 | Ëmtausch | apmaiņa |
| J104297 | wahnsinnig | B1 | wansinneg | traks |
| J274835 | konsumieren | B1 | konsuméieren | patērēt |
| J811059 | die Annonce | B1 | Annonce | sludinājums |
| J566971 | der Steward | B1 | Steward | stjuarts |
| J328699 | der Bikini | B1 | Bikini | bikini |
| J715260 | die Tastatur | B1 | Tastatur | tastatūra |
| J935846 | die Tradition | B1 | Traditioun | tradīcija |
| J663073 | die Arbeitsstelle | B1 | Aarbechtsplaz | darbavieta |
| J545964 | der Bundeskanzler | B1 | Bundeskanzler | federālais kanclers |
| J742936 | der Lift | B1 | Lift • lifts | lifts |
| J592311 | der Architekt | B1 | Architekt | arhitekts |
| J285509 | zahlreich | B1 | sëlleg | daudzi |
| J924943 | das Dessert | B1 | Dessert | deserts |
| J330599 | das Smartphone | B1 | Smartphone | viedtālrunis |
| J496517 | regional | B1 | regional | reģionāls |
| J971845 | der Wissenschaftler | B1 | Wëssenschaftler | zinātnieks |
| J402288 | das Lexikon | B1 | Lexikon | enciklopēdija |
| J146546 | der Kunststoff | B1 | Plastik | plastmasa |
| J580292 | der Trend | B1 | Trend | tendence |
| J671215 | die Anwältin | B1 | Affekotin | advokāte |
| J740703 | unterschiedlich | B1 | ënnerschiddlech | atšķirīgs |
| J961757 | der Elefant | B1 | Elefant | zilonis |
| J955795 | unheimlich | B1 | onheemlech | baismīgs |
| J207143 | die Software | B1 | Software | programmatūra |
| J155259 | die Müllabfuhr | B1 | Offallofhuelen | atkritumu izvešana |
| J326596 | die Kommunikation | B1 | Kommunikatioun | saziņa |
| J452252 | der Wohnsitz | B1 | Wunnsëtz | dzīvesvieta (deklarētā) |
| J435464 | der Swimmingpool | B1 | Fachmann | peldbaseins |
| J313785 | das Mobiltelefon | B1 | Handy | mobilais tālrunis |
| J524723 | der/das Terminal | B1 | Terminal | terminālis |
| J289850 | der Krankenwagen | B1 | Ambulanz | ātrā palīdzība |
| J301010 | nützen | B1 | notzen | noderēt |
| J747116 | die Mathe | B1 | Mathé | matemātika |
| J615959 | zuordnen | B1 | zouuerdnen | piekārtot |
| J925306 | die Übernachtung | B1 | Iwwernuechtung | nakšņošana |
| J846885 | tanken | B1 | tanken | uzpildīt degvielu |
| J275968 | der Knödel | B1 | Knidel | klimpa |
| J839318 | die Fortsetzung | B1 | Fortsetzung | turpinājums |
| J867964 | genehmigen | B1 | ofmaachen | atļaut |
| J229865 | entsorgen | B1 | entsuergen | utilizēt |
| J885916 | verliebt | B1 | verléift | iemīlējies |
| J384392 | das Jahrtausend | B1 | Joerdausend | gadu tūkstotis |
| J716778 | gleichfalls | B1 | gläichfalls | tāpat arī jums |
| J480654 | vormittags | B1 | moies | priekšpusdienā |
| J218844 | live | B1 | live | tiešraidē |
| J790757 | siezen | B1 | Dir soen | uzrunāt ar „Sie” |
| J664175 | taub | B1 | daf | kurls |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J352783 | abonnieren | B1 | abonéieren | abonēt |
| J407482 | die Uniform | B1 | Uniform | uniforma |
| J331338 | das Abo | B1 | Abo | abonements |
| J147099 | die Diskothek | B1 | Disco | diskotēka |
| J162675 | die Entlassung | B1 | Entloossung | atlaišana |
| J873568 | absolut | B1 | absolut | absolūti |
| J439775 | der/die Kranke | B1 | Kranken | slimnieks |
| J864247 | die Feuerwehr | B1 | Pompjeeën | ugunsdzēsēji |
| J572431 | die Zeile | B1 | Zeil | rinda |
| J622068 | vorhaben | B1 | virhunn | plānot |
| J277055 | städtisch | B1 | stättesch | pilsētas |
| J395595 | das Verständnis | B1 | Versteesdemech | sapratne |
| J825814 | das Trinkgeld | B1 | Drénkgeld | dzeramnauda |
| J455645 | die Teilzeit | B1 | Deelzäit | nepilna slodze |
| J557669 | zusätzlich | B1 | zousätzlech | papildu |
| J824792 | hinterher | B1 | duerno | pēc tam |
| J345734 | wirken | B1 | wierken | iedarboties |
| J400958 | der Laster | B1 | Camion | kravas automašīna |
| J937789 | irgendwann | B1 | iergendwann | kādreiz |
| J861952 | die Fachfrau | B1 | Fachfra | speciāliste |
| J310718 | der Einbrecher | B1 | Abriecher | kramplauzis |
| J347019 | der Bauernhof | B1 | Bauerenhaff | lauku sēta |
| J922751 | die Jugendherberge | B1 | Jugendherberg | jauniešu viesnīca |
| J980508 | die Zahlung | B1 | Bezuelung | maksājums |
| J973673 | die Lehrstelle | B1 | violett | mācekļa vieta |
| J392607 | das Mountainbike | B1 | Mountainbike | kalnu velosipēds |
| J690770 | das Studio | B1 | Studio | studija |
| J966824 | anhaben | B1 | unhunn | būt mugurā |
| J980053 | der Bundesrat | B1 | Bundesrot | Bundesrāts |
| J986435 | passiv | B1 | passiv | pasīvs |
| J489120 | der Übersetzer | B1 | Iwwersetzer | tulkotājs |
| J353995 | der Ukrainer | B1 | Ukrainer | ukrainis |
| J103671 | der Kloß | B1 | Knidel | klimpa |
| J427681 | die Infektion | B1 | Infektioun | infekcija |
| J972961 | das Buffet | B1 | Buffet | bufete |
| J362394 | die Grafik | B1 | Grafik | grafika |
| J743316 | flexibel | B1 | flexibel | elastīgs |
| J473015 | abbiegen | B1 | ofbéien | nogriezties |
| J287795 | genehmigen | B1 | geneemegen | atļaut |
| J268551 | salzig | B1 | salzeg | sāļš |
| J205679 | die Metropole | B1 | Metropol | metropole |
| J597184 | die Konkurrenz | B1 | Konkurrenz | konkurence |
| J662304 | der Klick | B1 | Klick | klikšķis |
| J262334 | die Betriebsrätin | B1 | Delegéiert vum Personal | uzņēmuma padomes locekle |
| J679953 | das Taschentuch | B1 | Nuesschnappech | kabatlakats |
| J316735 | speziell | B1 | speziell | īpašs |
| J163120 | zusagen | B1 | zousoen | piekrist |
| J974773 | das Müsli | B1 | Müüsli | musli |
| J565380 | die Erholung | B1 | Erhuelung | atpūta |
| J116116 | abmachen | B1 | ofmaachen | vienoties |
| J402829 | das Tram | B1 | Tram | tramvajs |
| J483818 | der Verlierer | B1 | Verléierer | zaudētājs |
| J273781 | sinnvoll | B1 | sënnvoll | jēgpilns |
| J893818 | die Entscheidung | B1 | Entscheedung | lēmums |
| J681736 | worum | B1 | ëm wat | par ko |
| J231609 | zerstören | B1 | zerstéieren | iznīcināt |
| J697914 | das Alphabet | B1 | Alphabet | alfabēts |
| J305665 | die Wissenschaft | B1 | Wëssenschaft | zinātne |
| J476489 | anschnallen | B1 | uschnallen | piesprādzēties |
| J886045 | das Hühnchen | B1 | Poulet | cālis |
| J892484 | das Kraftfahrzeug | B1 | finanziell | mehāniskais transportlīdzeklis |
| J617089 | inklusive | B1 | inklusiv | ieskaitot |
| J424996 | der Hersteller | B1 | Produzent | ražotājs |
| J900236 | die Mülltonne | B1 | Dreckskëscht | atkritumu konteiners |
| J354642 | die Forschung | B1 | Forschung | pētniecība |
| J150304 | die Veranstaltung | B1 | Manifestatioun | pasākums |
| J499057 | strafbar | B1 | strofbar | sodāms |
| J706652 | das Forum | B1 | Nationalfeierdag | forums |
| J279413 | das Netzwerk | B1 | Netzwierk | tīkls |
| J695577 | die Methode | B1 | Method | metode |
| J366981 | die Distanz | B1 | Distanz | attālums |
| J242133 | vorhin | B1 | virdrun | nupat |
| J876399 | die Qualifikation | B1 | Qualifikatioun | kvalifikācija |
| J236549 | verpflegen | B1 | verfleegen | ēdināt |
| J680407 | der Verbrecher | B1 | Verbriecher | noziedznieks |
| J259215 | der Faktor | B1 | Facteur | faktors |
| J507077 | befriedigend | B1 | zefriddestellend | apmierinošs |
| J174158 | der Anbieter | B1 | Ubidder | pakalpojumu sniedzējs |
| J825714 | die Struktur | B1 | Struktur | struktūra |
| J962248 | die Vermittlung | B1 | Vermëttlung | starpniecība |
| J105116 | außen | B1 | dobaussen | ārpusē |
| J344698 | die Milliarde | B1 | Milliard | miljards |
| J891253 | die Zustimmung | B1 | Zoustëmmung | piekrišana |
| J674606 | der Unternehmer | B1 | Entreprener | uzņēmējs |
| J175419 | der Anrufbeantworter | B1 | Repondeur | automātiskais atbildētājs |
| J281016 | verschmutzen | B1 | verknaschten | piesārņot |
| J244123 | wütend | B1 | rosen | nikns |
| J377891 | voneinander | B1 | vuneneen | vienam no otra |
| J920596 | viertens | B1 | véiertens | ceturtkārt |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J846936 | das Argument | B2 | Argument | arguments |
| J179007 | der Kumpel | B2 | Kolleeg | draugs |
| J186777 | der Teufel | B2 | Däiwel | velns |
| J228869 | reichlich | B2 | räichlech | bagātīgs |
| J599501 | hinfahren | B2 | hifueren | aizbraukt turp |
| J311275 | der Abdruck | B2 | Ofdrock | nospiedums |
| J950700 | die Bande | B2 | Band | banda |
| J909161 | drauf | B2 | drop | virsū |
| J779229 | definieren | B2 | definéieren | definēt |
| J816280 | die Konzentration | B2 | Konzentratioun | koncentrēšanās |
| J353230 | der Teddy | B2 | Petzi | rotaļu lācītis |
| J130893 | das Timing | B2 | Timing | laika izvēle |
| J965840 | der Flecken | B2 | Flecken • traips | traips |
| J294458 | ausstehen | B2 | ausstoen | ciest |
| J299111 | wegschicken | B2 | fortschécken | aizsūtīt prom |
| J566007 | primitiv | B2 | primitiv | primitīvs |
| J200549 | klassisch | B2 | gestéiert | klasisks |
| J121568 | verbannen | B2 | verbannen | izraidīt |
| J861255 | hinrichten | B2 | exekutéieren | sodīt ar nāvi |
| J545300 | mittlerweile | B2 | mëttlerweil | pa to laiku |
| J399218 | ausprobieren | B2 | elektronesch | izmēģināt |
| J458381 | heutzutage | B2 | haut den Dag | mūsdienās |
| J765494 | reinziehen | B2 | eranzéien | ievilkt |
| J310595 | die Crew | B2 | Equipage | apkalpe |
| J881945 | der Prinz | B2 | Prënz | princis |
| J954328 | der Amerikaner | B2 | Amerikaner | amerikānis |
| J537524 | die Einsamkeit | B2 | Einsamkeet | vientulība |
| J381350 | die Abreise | B2 | Ofrees | aizbraukšana |
| J459213 | selbe | B2 | selwecht | tas pats |
| J740747 | das Echo | B2 | Echo | atbalss |
| J648685 | der Leutnant | B2 | Leitnant | leitnants |
| J926280 | egoistisch | B2 | egoistesch | egoistisks |
| J166018 | der Raub | B2 | Iwwerfall | laupīšana |
| J506141 | der Knecht | B2 | Kniecht | kalps |
| J603485 | die Story | B2 | Geschicht | stāsts |
| J957325 | die Sirene | B2 | Sireen | sirēna |
| J714709 | die Galaxie | B2 | Galaxie | galaktika |
| J958464 | der Standort | B2 | Standuert | atrašanās vieta |
| J120299 | der/das Alien | B2 | Alien | citplanētietis |
| J438312 | wovon | B2 | vu wat | no kā |
| J399438 | vormachen | B2 | virmaachen | parādīt priekšā |
| J140066 | krass | B2 | krass | krass |
| J457432 | die Sicht | B2 | Siicht | redzamība |
| J419991 | weswegen | B2 | firwat | kāpēc |
| J361239 | anstarren | B2 | uglotzen | blenzt |
| J134678 | der Butler | B2 | Butler | sulainis |
| J131803 | der Revolver | B2 | Revolver | revolveris |
| J414649 | betreten | B2 | betrieden | ieiet |
| J604728 | die Wanze | B2 | Wanz | blakts |
| J666199 | riskant | B2 | riskant • riskants | riskants |
| J914999 | pusten | B2 | blosen | pūst |
| J220339 | die Mama | B2 | Mamm | mamma |
| J954815 | das Visier | B2 | Viséier | tēmeklis |
| J726056 | hinkommen | B2 | hikommen | nokļūt |
| J579101 | provozieren | B2 | provozéieren | provocēt |
| J612973 | pinkeln | B2 | pissen | čurāt |
| J155632 | talentiert | B2 | talentéiert | talantīgs |
| J533176 | der Kram | B2 | Krom | krāmi |
| J100458 | auflegen | B2 | ophänken | nolikt klausuli |
| J378512 | der Hit | B2 | Hit | hits |
| J740770 | zerrissen | B2 | fatzeg | saplēsts |
| J744791 | vergraben | B2 | vergruewen | aprakt |
| J461617 | andermal | B2 | en anert Mol | citreiz |
| J164514 | weglaufen | B2 | fortlafen | aizbēgt |
| J656455 | anspannen | B2 | uspanen | sasprindzināt |
| J621415 | der Tumor | B2 | Tumor | audzējs |
| J109388 | ermorden | B2 | ermorden | noslepkavot |
| J488109 | der/das Level | B2 | Niveau | līmenis |
| J527640 | das Halloween | B2 | Halloween | Helovīns |
| J116685 | der Check | B2 | Check | pārbaude |
| J269239 | die Emotion | B2 | Emotioun | emocija |
| J486945 | eingreifen | B2 | agräifen | iejaukties |
| J441859 | spanisch | B2 | spuenesch | spāņu |
| J758821 | der Spinner | B2 | Geck | trakulis |
| J194523 | erschaffen | B2 | erschafen | radīt |
| J659560 | japanisch | B2 | japanesch | japāņu |
| J179815 | die Perle | B2 | Pärel | pērle |
| J117447 | unsichtbar | B2 | onsiichtbar | neredzams |
| J147225 | herausfinden | B2 | erausfannen | noskaidrot |
| J796000 | rammen | B2 | rammen | ietriekties |
| J853383 | der Zaun | B2 | Zonk | žogs |
| J551127 | das Mail | B2 | Mail | e-pasts |
| J844658 | adoptieren | B2 | adoptéieren | adoptēt |
| J596420 | der Nachtisch | B2 | Dessert | deserts |
| J909890 | ausliefern | B2 | ausliwweren | izdot |
| J838852 | armselig | B2 | daachen | nožēlojams |
| J460526 | hochgehen | B2 | an d'Luucht goen | uzsprāgt |
| J364205 | der Zivilist | B2 | Zivilist | civiliedzīvotājs |
| J467534 | der Whisky | B2 | Whisky | viskijs |
| J233304 | zufolge | B2 | no | saskaņā ar |
| J466068 | die Allianz | B2 | Allianz | alianse |
| J419233 | vornehm | B2 | distinguéiert | cēls |
| J536866 | eigenartig | B2 | eegenaarteg | savāds |
| J957543 | womit | B2 | mat wat | ar ko |
| J167233 | die Munition | B2 | Munition | munīcija |
| J676331 | untergehen | B2 | ënnergoen | nogrimt |
| J353690 | flehen | B2 | bieden | lūgties |
| J124501 | der Zugriff | B2 | Zougrëff | piekļuve |
| J244916 | nirgendwohin | B2 | néierens hin | nekur |
| J389344 | psychologisch | B2 | psychologesch | psiholoģisks |
| J736107 | engagieren | B2 | engagéieren | angažēt |
| J191941 | involvieren | B2 | involvéieren | iesaistīt |
| J861358 | besagen | B2 | besoen | nozīmēt |
| J934585 | scannen | B2 | scannen | skenēt |
| J350673 | heikel | B2 | heikel | delikāts |
| J855730 | der Status | B2 | Status | statuss |
| J176087 | physisch | B2 | physesch | fizisks |
| J154424 | aufbewahren | B2 | versuergen | glabāt |
| J425410 | der Altar | B2 | Altor | altāris |
| J557894 | hingehen | B2 | higoen | aiziet turp |
| J422066 | keinerlei | B2 | keng | nekāds |
| J838686 | unfassbar | B2 | onfaassbar | neaptverams |
| J315589 | wozu | B2 | firwat | kam |
| J600313 | die Wende | B2 | Wendung | pagrieziens |
| J946956 | bewirken | B2 | bewierken | panākt |
| J527607 | der Spion | B2 | Spioun | spiegs |
| J856208 | die Flagge | B2 | Fändel | karogs |
| J874522 | der Kaiser | B2 | Keeser | ķeizars |
| J293224 | wehren | B2 | wieren | aizstāvēties |
| J982172 | biologisch | B2 | blosen | bioloģisks |
| J170747 | weitergeben | B2 | weiderginn | nodot tālāk |
| J702356 | beschneiden | B2 | beschneiden | apgriezt |
| J882932 | worauf | B2 | op wat | uz ko |
| J506818 | die Funktion | B2 | Funktioun | funkcija |
| J622621 | vorbeischauen | B2 | laanschtkommen | ienākt ciemos |
| J607317 | die Rakete | B2 | Rakéit | raķete |
| J328501 | das Universum | B2 | Universum | Visums |
| J467870 | sacht | B2 | weech | viegli |
| J848584 | die Melodie | B2 | Melodie | melodija |
| J847686 | der Anfall | B2 | Kris | lēkme |
| J710951 | erstechen | B2 | erstiechen | nodurt |
| J363455 | dreckig | B2 | dreckeg | netīrs |
| J584730 | wundervoll | B2 | wonnerbar | brīnišķīgs |
| J281190 | neidisch | B2 | neidesch | skaudīgs |
| J446906 | umlegen | B2 | ëmleeën | nolikt (citādi) |
| J509459 | verhungern | B2 | erhéngeren | nomirt badā |
| J624045 | das Zeug | B2 | Krom | lietas |
| J354337 | hoffnungslos | B2 | hoffnungslos | bezcerīgs |
| J291980 | der Gouverneur | B2 | Gouverneur | gubernators |
| J343361 | die Frequenz | B2 | Frequenz | frekvence |
| J672673 | die Ressource | B2 | Ressource | resurss |
| J907398 | verdorben | B2 | verduerwen | sabojāts |
| J511396 | der Rebell | B2 | Rebell | dumpinieks |
| J231080 | das Finale | B2 | Finale | fināls |
| J770423 | der Tiger | B2 | Tiger | tīģeris |
| J365621 | erstellen | B2 | erstellen | izveidot |
| J345754 | mittlerweile | B2 | mittlerweile | pa to laiku |
| J239208 | geheimnisvoll | B2 | geheimnisvoll | noslēpumains |
| J751742 | der Gestank | B2 | Gestank | smirdoņa |
| J603965 | das Casino | B2 | Casino | kazino |
| J910480 | hierhin | B2 | hierhin | šurp |
| J376134 | die Ewigkeit | B2 | Éiwegkeet | mūžība |
| J843495 | quasi | B2 | quasi | tā teikt |
| J605477 | einbauen | B2 | abauen | iebūvēt |
| J625236 | schwedisch | B2 | schweedesch | zviedru |
| J684737 | die Logik | B2 | Logik | loģika |
| J792577 | hierbei | B2 | hei | pie tam |
| J365520 | der Zentimeter | B2 | Zentimeter | centimetrs |
| J681003 | der Baseball | B2 | Baseball | beisbols |
| J363945 | abschneiden | B2 | ofschneiden | nogriezt |
| J426829 | hinlegen | B2 | hileeën | nolikt |
| J784990 | der Sensor | B2 | Sensor | sensors |
| J400446 | das Kompliment | B2 | Kompliment | kompliments |
| J924192 | zurecht | B2 | zu Recht | pareizi |
| J386741 | die Vision | B2 | Visioun | vīzija |
| J310457 | die Veranda | B2 | Veranda | veranda |
| J474522 | abhauen | B2 | verduften | aizlaisties |
| J578919 | vorsprechen | B2 | virspriechen | noklausīties (aktierim) |
| J122987 | der Schwachsinn | B2 | Quatsch | muļķības |
| J336158 | mexikanisch | B2 | mexikanesch | meksikāņu |
| J595545 | die Liga | B2 | Liga | līga |
| J931067 | die Ranch | B2 | Ranch | rančo |
| J670974 | der Anhang | B2 | Unhang | pielikums |
| J764915 | die Drohne | B2 | Dron | drons |
| J490301 | weggehen | B2 | fortgoen | aiziet |
| J285926 | die Ressource | B2 | Ressource • resurss | resurss |
| J835154 | der Sumpf | B2 | Mouer | purvs |
| J271727 | das Anwesen | B2 | Proprietéit | muiža |
| J452552 | ausflippen | B2 | ausflippen | zaudēt savaldību |
| J837201 | quietschen | B2 | quiitschen | čīkstēt |
| J274509 | flirten | B2 | flirten | flirtēt |
| J277311 | die Zivilisation | B2 | Zivilisatioun | civilizācija |
| J991798 | der Boss | B2 | Chef | boss |
| J969748 | der Henker | B2 | Henker | bende |
| J622718 | klammern | B2 | klameren | pieķerties |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J235302 | die Dankbarkeit | B2 | Dankbarkeet | pateicība |
| J538525 | der Trip | B2 | Rees | brauciens |
| J116578 | zur | B2 | zur | uz (zu + der) |
| J615716 | erstklassig | B2 | éischtklasseg | pirmklasīgs |
| J371173 | die Klippe | B2 | Klipp | klints |
| J324970 | widerstehen | B2 | widderstoen | pretoties |
| J202541 | der Ermittler | B2 | Enquêteur | izmeklētājs |
| J503989 | schmuggeln | B2 | schmuggelen | kontrabandēt |
| J199349 | ansetzen | B2 | usetzen | noteikt (laiku) |
| J126153 | mies | B2 | schlecht | slikts |
| J581117 | wollen | B2 | wëllen | gribēt |
| J907239 | segnen | B2 | seenen | svētīt |
| J685565 | der Sultan | B2 | Sultan | sultāns |
| J990578 | einfangen | B2 | afänken | noķert |
| J564426 | letztendlich | B2 | lescht Endes | galu galā |
| J630107 | der Kumpel | B2 | Kolleeg • draugs | draugs |
| J614532 | der Hai | B2 | Hai | haizivs |
| J252797 | ernennen | B2 | ernennen | iecelt |
| J644058 | der Prophet | B2 | Prophéit | pravietis |
| J690317 | fernhalten | B2 | ewechhalen | turēt pa gabalu |
| J320115 | wegkommen | B2 | ewechkommen | tikt prom |
| J582170 | der Wahnsinn | B2 | Wansinn | neprāts |
| J517222 | naiv | B2 | naiv | naivs |
| J996666 | charmant | B2 | charmant | burvīgs |
| J211547 | das Pony | B2 | Pony | ponijs |
| J402419 | erstaunlich | B2 | erstaunlech • pārsteidzošs | pārsteidzošs |
| J876829 | die Kutsche | B2 | Kutsch | kariete |
| J148836 | der Farmer | B2 | Bauer | fermeris |
| J471354 | durchdrehen | B2 | duerchdréien | zaudēt savaldību |
| J101536 | woran | B2 | un wat | pie kā |
| J928312 | moralisch | B2 | moralesch | morāls |
| J835387 | bedrohlich | B2 | bedrolech | draudīgs |
| J854138 | spirituell | B2 | spirituell | garīgs |
| J514177 | das Quartier | B2 | Quartier | mītne |
| J598042 | griechisch | B2 | griichesch | grieķu |
| J376970 | hopp | B2 | hopp | hop |
| J152734 | loslegen | B2 | lassleeën | ķerties klāt |
| J861506 | anonym | B2 | anonym | anonīms |
| J659727 | ausrauben | B2 | ausraiberen | aplaupīt |
| J691155 | rauskommen | B2 | erauskommen | iznākt ārā |
| J813837 | der Psychopath | B2 | Psychopath | psihopāts |
| J156543 | der Clown | B2 | Clown • klauns | klauns |
| J275386 | simpel | B2 | simpel | vienkāršs |
| J788731 | der Psychiater | B2 | Psychiater | psihiatrs |
| J733222 | der Orden | B2 | Uerden | ordenis |
| J794912 | die Parade | B2 | Parad | parāde |
| J697237 | wiedergutmachen | B2 | erëm gutt maachen | izlabot |
| J686194 | evakuieren | B2 | evakuéieren | evakuēt |
| J640039 | West | B2 | Westen | rietumi |
| J260527 | verfehlen | B2 | verfeelen | netrāpīt |
| J662312 | freigeben | B2 | fräiginn | atbrīvot |
| J860328 | erneut | B2 | erëm | atkal |
| J227053 | winzig | B2 | winzeg | sīks |
| J823719 | schnallen | B2 | schnallen | saprast (sarunvalodā) |
| J881699 | beeindrucken | B2 | beandrocken | atstāt iespaidu |
| J260476 | sicherlich | B2 | sécherlech | noteikti |
| J766823 | die Zauberei | B2 | Zauberei | burvestība |
| J927284 | die Zelle | B2 | Zell | kamera |
| J508081 | bedauerlich | B2 | bedauerlech | nožēlojams |
| J437393 | die Trompete | B2 | Trompett | trompete |
| J503526 | der Helikopter | B2 | Helikopter | helikopters |
| J338870 | die Prinzessin | B2 | Prinzessin | princese |
| J698182 | der Informant | B2 | Informant | informators |
| J749975 | wonach | B2 | no wat | pēc kā |
| J863514 | einbringen | B2 | abréngen | ienest |
| J487665 | sichergehen | B2 | sécher goen | pārliecināties |
| J381310 | nochmal | B2 | nach eng Kéier | vēlreiz |
| J595109 | exzellent | B2 | ausgezeechent | izcils |
| J532615 | bewaffnen | B2 | bewaffnen | apbruņot |
| J917063 | krachen | B2 | kraachen | brīkšķēt |
| J817208 | arabisch | B2 | arabesch | arābu |
| J220773 | katholisch | B2 | kathoulesch | katolisks |
| J570127 | der Single | B2 | Single | neprecēts cilvēks |
| J385547 | der Highway | B2 | Autobunn | šoseja |
| J177647 | angucken | B2 | ukucken | apskatīt |
| J199503 | der Admiral | B2 | Admirol | admirālis |
| J832769 | dastehen | B2 | do stoen | stāvēt |
| J419650 | die Depression | B2 | Depressioun | depresija |
| J141496 | bemerkenswert | B2 | bemierkenswäert | ievērojams |
| J682486 | deaktivieren | B2 | deaktivéieren | deaktivizēt |
| J370526 | lutschen | B2 | lutschen | sūkāt |
| J289927 | kontaktieren | B2 | kontaktéieren | sazināties |
| J135153 | die Schenke | B2 | Bistro | krogs |
| J507048 | taugen | B2 | daachen | derēt |
| J755780 | losgehen | B2 | lassgoen | sākties |
| J919314 | die Zeremonie | B2 | Zeremonie | ceremonija |
| J689775 | ausrasten | B2 | ausrasten | zaudēt savaldību |
| J409664 | das Exemplar | B2 | Exemplar | eksemplārs |
| J671299 | das Wrack | B2 | Wrack | vraks |
| J707243 | das Meeting | B2 | Reunioun | sanāksme |
| J672937 | hinkriegen | B2 | hikréien | padarīt |
| J879493 | drunter | B2 | drënner | apakšā |
| J650049 | beim | B2 | beim | pie (bei + dem) |
| J274724 | pennen | B2 | pennen | gulēt (sarunvalodā) |
| J291004 | durchziehen | B2 | duerchzéien | novest līdz galam |
| J829771 | der Transporter | B2 | Camionnette | furgons |
| J706661 | stundenlang | B2 | stonnelaang | stundām ilgi |
| J533330 | der Hintern | B2 | Hënneschten | dibens |
| J553427 | aufsetzen | B2 | zerbriechen | uzlikt |
| J367722 | auftauchen | B2 | optauchen | parādīties |
| J668292 | die Suche | B2 | Sich | meklēšana |
| J448566 | vergeben | B2 | verzeien | piedot |
| J277222 | das Kokain | B2 | Kokain | kokaīns |
| J720697 | aufwecken | B2 | erwächen | pamodināt |
| J340145 | der Kardinal | B2 | Kardinol | kardināls |
| J644524 | die Info | B2 | Info • informācija | informācija |
| J967695 | einzigartig | B2 | eenzegaarteg | unikāls |
| J338821 | antik | B2 | antik | antīks |
| J253009 | beeindruckend | B2 | beandrockend | iespaidīgs |
| J447601 | benennen | B2 | benennen | nosaukt |
| J926729 | pervers | B2 | pervers | perverss |
| J229245 | absehen | B2 | ofgesinn | paredzēt |
| J205693 | die Kombination | B2 | Kombinatioun | kombinācija |
| J782359 | aufgrund | B2 | wéinst | sakarā ar |
| J678457 | die Bande | B2 | Band • banda | banda |
| J367480 | zurecht | B2 | eekleg | pareizi |
| J768979 | technisch | B2 | Pasta | tehnisks |
| J431069 | bewusstlos | B2 | bewosstlos | bezsamaņā |
| J482020 | reinkommen | B2 | erakommen | ienākt |
| J974586 | das Anzeichen | B2 | Unzeechen | pazīme |
| J892800 | hinsetzen | B2 | sech sëtzen | apsēsties |
| J523047 | spendieren | B2 | spendéieren | izmaksāt |
| J780454 | die Mafia | B2 | Mafia | mafija |
| J720855 | englisch | B2 | englesch | angļu |
| J850463 | hegen | B2 | hegen | lolot |
| J132137 | rauskriegen | B2 | erauskréien | izdibināt |
| J986950 | betteln | B2 | biedelen | ubagot |
| J107948 | irgendwer | B2 | iergendeen | kāds |
| J672088 | das Komitee | B2 | Comité | komiteja |
| J140767 | der Krieger | B2 | Krieger | karotājs |
| J891778 | zerbrechen | B2 | zerbriechen | saplīst |
| J464037 | die Unschuld | B2 | Onschold | nevainība |
| J923358 | die Ehrlichkeit | B2 | Éierlechkeet | godīgums |
| J223460 | beinhalten | B2 | beinhalten • ietvert | ietvert |
| J290436 | vorerst | B2 | virleefeg | pagaidām |
| J235194 | britisch | B2 | brittesch | britu |
| J464293 | der Zauber | B2 | Zauber | burvība |
| J855964 | der Jet | B2 | Jet | reaktīvā lidmašīna |
| J852316 | der Liebhaber | B2 | Libhaber | mīlētājs |
| J274684 | russisch | B2 | russesch | krievu |
| J282199 | das Geschrei | B2 | Gejäiz | kliegšana |
| J300455 | der Karton | B2 | Kartrong | kartona kaste |
| J667250 | einmalig | B2 | eemoleg | vienreizējs |
| J336603 | flippen | B2 | flippen | uzsist (monētu) |
| J267530 | herrje | B2 | o jee | ak vai |
| J965220 | rummachen | B2 | knutschen | skūpstīties |
| J885653 | bluffen | B2 | bluffen | blefot |
| J462309 | hierbleiben | B2 | hei bleiwen | palikt šeit |
| J387819 | wiederhaben | B2 | erëmhunn | dabūt atpakaļ |
| J405603 | weitermachen | B2 | weidermaachen | turpināt |
| J485903 | der Applaus | B2 | Applaus | aplausi |
| J730248 | hiermit | B2 | hiermat | ar šo |
| J137707 | schiefgehen | B2 | schief goen | neizdoties |
| J693000 | rauslassen | B2 | erausloossen | izlaist ārā |
| J713756 | der Kommunist | B2 | Kommunist | komunists |
| J223253 | tragisch | B2 | tragesch | traģisks |
| J975492 | entgehen | B2 | entgoen | izvairīties |
| J122665 | auffangen | B2 | opfänken | noķert |
| J906214 | flirten | B2 | flirten • flirtēt | flirtēt |
| J329659 | winzig | B2 | winzig | sīks |
| J138104 | wiederkommen | B2 | erëmkommen | atnākt atpakaļ |
| J473580 | reinlegen | B2 | areleeën | piemānīt |
| J175907 | futtern | B2 | friessen | ēst (sarunvalodā) |
| J770671 | der Anblick | B2 | Ubléck | skats |
| J544285 | sehnen | B2 | verlaangeren | ilgoties |
| J221954 | staatlich | B2 | staatlech | valsts |
| J579343 | das Dynamit | B2 | Dynamit | dinamīts |
| J632904 | ablaufen | B2 | oflafen | noritēt |
| J452689 | zusammenarbeiten | B2 | zesummeschaffen | sadarboties |
| J796005 | die Nachbarschaft | B2 | Noperschaft | apkaime |
| J599630 | fies | B2 | fies | nejauks |
| J707168 | der Premierminister | B2 | zerbriechen | premjerministrs |
| J559436 | anheuern | B2 | uheieren | nolīgt |
| J923056 | das Schwert | B2 | Schwäert | zobens |
| J578149 | der Diener | B2 | Dénger | kalps |
| J385835 | die Heiligkeit | B2 | Hellegkeet | svētums |
| J788884 | zukommen | B2 | zoukommen | tuvoties |
| J261448 | der Abschaum | B2 | Krätz | padibenes |
| J391098 | ohnehin | B2 | souwisou | tā kā tā |
| J759325 | der Look | B2 | Look | izskats |
| J651625 | verflucht | B2 | verdäiwelt | nolādēts |
| J738337 | magisch | B2 | magesch | maģisks |
| J532083 | ticken | B2 | ticken | tikšķēt |
| J865375 | das Set | B2 | Set | komplekts |
| J521329 | ausreden | B2 | ausschwätzen | izrunāties |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J633756 | der/das Tattoo | B2 | Tattoo | tetovējums |
| J261615 | wobei | B2 | woubäi | pie kam |
| J891734 | die Bestie | B2 | Béischt | zvērs |
| J464494 | der Zwang | B2 | Zwang | piespiešana |
| J733734 | hilfreich | B2 | hëllefräich | noderīgs |
| J484936 | leidenschaftlich | B2 | passionéiert | kaislīgs |
| J676321 | die Kompanie | B2 | Kompanie | rota |
| J188629 | sicherstellen | B2 | sécherstellen | nodrošināt |
| J820616 | ausfindig | B2 | ausfindeg | atrodams (ausfindig machen) |
| J565499 | ausrechnen | B2 | ausrechnen | aprēķināt |
| J460388 | der Junior | B2 | Junior | juniors |
| J281353 | die Uhrzeit | B2 | Auerzäit | pulksteņa laiks |
| J436580 | der Kommandant | B2 | Kommandant | komandieris |
| J217218 | eklig | B2 | eekleg | pretīgs |
| J461975 | quitt | B2 | quitt | kvit |
| J895982 | recherchieren | B2 | recherchéieren | pētīt |
| J637121 | programmieren | B2 | programméieren | programmēt |
| J226071 | wissenschaftlich | B2 | wëssenschaftlech | zinātnisks |
| J657611 | der Italiener | B2 | Italieener | itālis |
| J523572 | die Munition | B2 | Munitioun | munīcija |
| J256527 | der Assistent | B2 | Assistent | asistents |
| J102296 | abgefahren | B2 | gestéiert | traks (sarunvalodā) |
| J820338 | der Master | B2 | Master | maģistra grāds |
| J931608 | der Chauffeur | B2 | Chauffeur | šoferis |
| J444886 | profitieren | B2 | profitéieren | gūt labumu |
| J349240 | das Turnier | B2 | Tournoi | turnīrs |
| J412595 | woanders | B2 | soss anzwousch | kaut kur citur |
| J898092 | komplex | B2 | komplex | komplekss |
| J704011 | aufbringen | B2 | opbréngen | sagādāt |
| J846949 | erstmal | B2 | fir d'éischt | vispirms |
| J311607 | ausnutzen | B2 | ausnotzen | izmantot |
| J452273 | das Ross | B2 | Päerd | zirgs |
| J968253 | inspirieren | B2 | inspiréieren | iedvesmot |
| J680512 | die Villa | B2 | Villa | villa |
| J542870 | biologisch | B2 | biologesch | bioloģisks |
| J222358 | unterliegen | B2 | ënnerleien | zaudēt |
| J484132 | hiervon | B2 | hivun | no šī |
| J757317 | der Freak | B2 | Freak | dīvainis |
| J194899 | chinesisch | B2 | chineesesch | ķīniešu |
| J587717 | nervig | B2 | nerveg | kaitinošs |
| J289707 | der/das Dschungel | B2 | Dschungel | džungļi |
| J354940 | hurra | B2 | hurra | urā |
| J801990 | die Pest | B2 | Pescht | mēris |
| J757086 | der Geier | B2 | Geier | grifs |
| J756058 | beinhalten | B2 | beinhalten | ietvert |
| J425890 | plagen | B2 | ploen | mocīt |
| J940909 | der Franzose | B2 | Fransous | francūzis |
| J162208 | zuschlagen | B2 | zouschloen | iesist |
| J606851 | zusammenhalten | B2 | zesummenhalen | turēties kopā |
| J763947 | der Krach | B2 | Kaméidi • troksnis | troksnis |
| J196766 | der Flieger | B2 | Fliger | lidmašīna |
| J267289 | verleihen | B2 | verléinen | aizdot |
| J126393 | offenbaren | B2 | offenbaren | atklāt |
| J403003 | die Korrektur | B2 | Korrektur | labojums |
| J897442 | die Dimension | B2 | Dimension | dimensija |
| J490636 | infrage | B2 | a Fro | apšaubāms |
| J783481 | schwindlig | B2 | schwindeleg | reibonīgs |
| J628358 | entfernt | B2 | ewech | attāls |
| J442510 | kichern | B2 | kickelen | ķiķināt |
| J864092 | aufsuchen | B2 | opsichen | apmeklēt |
| J220382 | davonlaufen | B2 | fortlafen | aizbēgt |
| J346535 | das Tagebuch | B2 | Tagebuch | dienasgrāmata |
| J668133 | die Info | B2 | Info | informācija |
| J142943 | wegnehmen | B2 | ewechhuelen | atņemt |
| J455580 | der Albtraum | B2 | Albdram | murgs |
| J425374 | der Bursche | B2 | Bouf | puisis |
| J660140 | der Papa | B2 | Papp | tētis |
| J126858 | die Magd | B2 | Mod | kalpone |
| J592510 | anderthalb | B2 | annerhallef | pusotra |
| J325153 | der Knabe | B2 | Jong | zēns |
| J631818 | offensichtlich | B2 | offensichtlech | acīmredzami |
| J507994 | das Experiment | B2 | Experiment | eksperiments |
| J117422 | anvertrauen | B2 | uvertrauen | uzticēt |
| J917076 | die Episode | B2 | Episod | sērija |
| J159320 | der Krach | B2 | Kaméidi | troksnis |
| J195412 | vorfahren | B2 | virfueren | piebraukt |
| J766707 | quietschen | B2 | ophänken | čīkstēt |
| J784184 | vertreiben | B2 | verdreiwen | padzīt |
| J206676 | lesbisch | B2 | lesbesch | lesbisks |
| J932025 | die Legende | B2 | Legend | leģenda |
| J289302 | die Lektion | B2 | Lektioun | mācība |
| J174652 | kreischen | B2 | kreeschen | spiegt |
| J301545 | weltweit | B2 | weltwäit | pasaulē |
| J138828 | irisch | B2 | iresch | īru |
| J201871 | dramatisch | B2 | dramatesch | dramatisks |
| J951795 | der Schuft | B2 | Lompekréimer | nelietis |
| J304215 | hierherkommen | B2 | heihikommen | atnākt šurp |
| J566112 | jedermann | B2 | jiddereen | ikviens |
| J362765 | aktivieren | B2 | aktivéieren | aktivizēt |
| J758348 | hinterlassen | B2 | hannerloossen | atstāt |
| J933908 | der Tempel | B2 | Tempel | templis |
| J593774 | christlich | B2 | chrëschtlech | kristīgs |
| J982054 | der Sektor | B2 | Secteur | sektors |
| J165298 | nachkommen | B2 | nokommen | nākt pakaļ |
| J660285 | die Wut | B2 | Roserei | niknums |
| J941579 | runter | B2 | erof | lejā |
| J446332 | hinweg | B2 | iwwer | pāri |
| J565351 | der Herzog | B2 | Herzog | hercogs |
| J122668 | der Herzinfarkt | B2 | Häerzinfarkt | infarkts |
| J200941 | die Substanz | B2 | Substanz | viela |
| J942744 | das Autogramm | B2 | Autogramm | autogrāfs |
| J913815 | rumlaufen | B2 | ronderëmlafen | staigāt apkārt |
| J379087 | armselig | B2 | aarmséileg | nožēlojams |
| J939537 | der Vetter | B2 | Koseng | brālēns |
| J626177 | die Statue | B2 | Statu | statuja |
| J545104 | der Cent | B2 | Cent | cents |
| J653598 | verschaffen | B2 | verschafen | sagādāt |
| J509057 | die Heirat | B2 | Bestietnes | laulības |
| J435274 | der Araber | B2 | Araber | arābs |
| J866992 | verfluchen | B2 | verfluchen | nolādēt |
| J292441 | der Zauberer | B2 | Zauberer | burvis |
| J932174 | die Kommode | B2 | Komoud | kumode |
| J619144 | die Dimension | B2 | Dimensioun | dimensija |
| J843965 | das Profil | B2 | Profil | profils |
| J531066 | psychisch | B2 | psychesch | psihisks |
| J765536 | der/das Kilo | B2 | Kilo | kilograms |
| J490839 | erstatten | B2 | zeréckbezuelen | atlīdzināt |
| J594802 | die Zigarre | B2 | Zigar | cigārs |
| J874013 | der Football | B2 | American Football | amerikāņu futbols |
| J211569 | das Pfund | B2 | Pond | mārciņa |
| J901954 | verstorben | B2 | verstuerwen | miris |
| J948356 | der/das Safe | B2 | Coffre-fort | seifs |
| J592497 | benommen | B2 | duseleg | apdullis |
| J188966 | hinsehen | B2 | hikucken | paskatīties |
| J290903 | der Altar | B2 | Altar | altāris |
| J577873 | der Therapeut | B2 | Therapeut | terapeits |
| J102115 | der Dollar | B2 | Dollar | dolārs |
| J733130 | auffliegen | B2 | opfléien | tikt atklātam |
| J404707 | die Fee | B2 | Fee | feja |
| J160951 | eiskalt | B2 | äiskal | ledusauksts |
| J975268 | wegwerfen | B2 | ewechgeheien | izmest |
| J220274 | der Donut | B2 | Donut | virtulis |
| J452345 | fesseln | B2 | fesselen | sasiet |
| J325715 | zueinander | B2 | zuenee | vienam pret otru |
| J875349 | das Dinner | B2 | Owesiessen | vakariņas |
| J379277 | abwischen | B2 | ofbotzen | noslaucīt |
| J999955 | bunkern | B2 | bunkeren | uzkrāt |
| J937990 | wund | B2 | wond | ievainots |
| J738947 | vorwerfen | B2 | virwerfen | pārmest |
| J441860 | die Wurzel | B2 | Wuerzel | sakne |
| J849733 | amerikanisch | B2 | amerikanesch | amerikāņu |
| J688158 | der Feigling | B2 | Feigling | gļēvulis |
| J152431 | der Fluch | B2 | Fluch | lāsts |
| J988665 | herumlaufen | B2 | ronderëmlafen | staigāt apkārt |
| J756237 | reinlassen | B2 | eraloossen | ielaist |
| J883722 | zart | B2 | zaart | maigs |
| J982253 | die Halluzination | B2 | Halluzinatioun | halucinācija |
| J831242 | die Division | B2 | Divisioun | divīzija |
| J783972 | die Enge | B2 | Engt | šaurība |
| J350045 | mitbekommen | B2 | matkréien | uztvert |
| J995400 | rausgehen | B2 | erausgoen | iziet ārā |
| J133862 | dahinter | B2 | dohannert | aiz tā |
| J460341 | der Mythos | B2 | Mythos | mīts |
| J357684 | die Auszeit | B2 | Paus | pārtraukums |
| J919509 | die Reichweite | B2 | Reechwäit | sniedzamība |
| J887685 | einjagen | B2 | ajoen | iedvest (bailes) |
| J348731 | italienisch | B2 | italieenesch | itāļu |
| J452864 | beichten | B2 | beichten | izsūdzēt grēkus |
| J985398 | albern | B2 | dabozeg | muļķīgs |
| J891867 | vorbeikommen | B2 | laanschtkommen | iegriezties |
| J345999 | schubsen | B2 | stoussen | pagrūst |
| J526799 | die Suite | B2 | Suite | luksusnumurs |
| J878491 | voreilig | B2 | vireileg | pārsteidzīgs |
| J756900 | antun | B2 | undoen | nodarīt |
| J347251 | der Chinese | B2 | Chinees | ķīnietis |
| J533518 | diesmal | B2 | dës Kéier | šoreiz |
| J205751 | auftreiben | B2 | opdreiwen | sadabūt |
| J283308 | beeindruckt | B2 | beandrockt | iespaidots |
| J281549 | der Impuls | B2 | Impuls | impulss |
| J891353 | entschieden | B2 | decidéiert | apņēmīgs |
| J363130 | zuliebe | B2 | zuléift | kāda labad |
| J301304 | die Pasta | B2 | Pasta | pasta (makaroni) |
| J689367 | das Medium | B2 | Medium | medijs |
| J646077 | verloren | B2 | verluer | pazudis |
| J825652 | infizieren | B2 | infizéieren | inficēt |
| J908429 | genetisch | B2 | geneetesch | ģenētisks |
| J487517 | ihretwegen | B2 | hirentwegen | viņas dēļ |
| J609726 | wiehern | B2 | wiheren | zviegt |
| J367620 | die Schublade | B2 | Tirang | atvilktne |
| J819404 | irgendetwas | B2 | iergendeppes | kaut kas |
| J678901 | der Abzug | B2 | Ofzuch | atvilkšana |
| J803352 | weiterhin | B2 | weiderhin | arī turpmāk |
| J373924 | die Chemikalie | B2 | Chemikalie | ķīmiska viela |
| J317700 | die Meile | B2 | Meil | jūdze |
| J740699 | professionell | B2 | professionell | profesionāls |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J313581 | das Privileg | B2 | Privileeg | privilēģija |
| J885350 | das Gebiss | B2 | Gebëss | zobi |
| J272159 | der Pool | B2 | Pool | baseins |
| J121836 | die Perspektive | B2 | Perspektiv | perspektīva |
| J215592 | ruinieren | B2 | ruinéieren | sabojāt |
| J403850 | klauen | B2 | klauen | zagt |
| J520916 | der Inspektor | B2 | Inspekter | inspektors |
| J656544 | piepen | B2 | piipsen | pīkstēt |
| J820590 | der Zwerg | B2 | Zwerg | rūķis |
| J536877 | das Motiv | B2 | Motiv | motīvs |
| J629564 | irgend | B2 | iergend | kaut |
| J184739 | stattdessen | B2 | amplaz | tā vietā |
| J888212 | futtern | B2 | Prophéit | ēst (sarunvalodā) |
| J684060 | der Jude | B2 | Judd | ebrejs |
| J605208 | igitt | B2 | bä | fui |
| J830211 | der Deal | B2 | Deal | darījums |
| J943520 | der Riese | B2 | Ris | milzis |
| J191615 | der Alkoholiker | B2 | Alkoholiker | alkoholiķis |
| J749965 | dran | B2 | drun | klāt |
| J339077 | heimkommen | B2 | heemkommen | pārnākt mājās |
| J852913 | anstatt | B2 | amplaz | tā vietā |
| J620745 | der Schurke | B2 | Crapule | nelietis |
| J505178 | aufwachsen | B2 | opwuessen | uzaugt |
| J501399 | der Premierminister | B2 | Premierminister | premjerministrs |
| J516409 | zehn | B2 | zéng | desmit |
| J551239 | der Graf | B2 | Graf | grāfs |
| J933664 | davonkommen | B2 | dervukommen | izsprukt |
| J307355 | der/das Radar | B2 | Radar | radars |
| J860786 | der Jeep | B2 | Jeep | džips |
| J564407 | apropos | B2 | apropos | starp citu |
| J963024 | der Japaner | B2 | Japaner | japānis |
| J862425 | der Pudel | B2 | Puddel | pūdelis |
| J575019 | nee | B2 | nee | nē |
| J303193 | der Wurm | B2 | Wuerm | tārps |
| J952372 | weitergehen | B2 | weidergoen | iet tālāk |
| J975115 | aufbauen | B2 | opbauen | uzbūvēt |
| J841896 | die Option | B2 | Optioun | iespēja |
| J860491 | der Eindringling | B2 | Andréngling | iebrucējs |
| J333882 | der Coach | B2 | Coach | treneris |
| J572142 | der Senator | B2 | Senator | senators |
| J758116 | vorgehen | B2 | virgoen | rīkoties |
| J203817 | anfassen | B2 | upaken | pieskarties |
| J235148 | aushalten | B2 | aushalen | izturēt |
| J724345 | verschonen | B2 | verschounen | saudzēt |
| J947216 | der Euro | B2 | Euro | eiro |
| J544986 | herbringen | B2 | erbäibréngen | atnest šurp |
| J782308 | der Produzent | B2 | Produzent | producents |
| J838827 | besorgt | B2 | besuergt | norūpējies |
| J170327 | das Klo | B2 | Toilette | tualete |
| J817240 | ausbrechen | B2 | ausbriechen | izbēgt |
| J190890 | nachsehen | B2 | nokucken | pārbaudīt |
| J242154 | rausholen | B2 | eraushuelen | izvilkt ārā |
| J959263 | homosexuell | B2 | homosexuell | homoseksuāls |
| J438817 | das Segel | B2 | Seegel | bura |
| J426796 | kassieren | B2 | kasséieren | iekasēt |
| J871329 | die Website | B2 | Internetsäit | tīmekļa vietne |
| J867631 | antreten | B2 | untrieden | stāties (amatā) |
| J643053 | auffinden | B2 | fannen | atrast |
| J755051 | schnattern | B2 | schnadderen | pļāpāt |
| J262552 | elektronisch | B2 | elektronesch | elektronisks |
| J434505 | der Charme | B2 | Charme | šarms |
| J349406 | wiedererkennen | B2 | erëmerkennen | atpazīt |
| J154974 | entspannen | B2 | entspanen | atslābināties |
| J291483 | der Berliner | B2 | Berliner | berlīnietis |
| J612865 | klassisch | B2 | klassesch | klasisks |
| J907881 | ausdenken | B2 | ausdenken | izdomāt |
| J681807 | der Herrgott | B2 | Härgott | Dievs Kungs |
| J969273 | widerstehen | B2 | widderstoen • pretoties | pretoties |
| J169321 | registrieren | B2 | registréieren | reģistrēt |
| J496994 | kommunizieren | B2 | kommunizéieren | sazināties |
| J559912 | stellvertretend | B2 | stellvertriedend | vietnieka |
| J294264 | der Reiz | B2 | Reiz | pievilcība |
| J858842 | ducken | B2 | ducken | pieliekties |
| J149426 | der Clown | B2 | Clown | klauns |
| J459537 | der Flecken | B2 | Flecken | traips |
| J648168 | die Mission | B2 | Missioun | misija |
| J603783 | die Version | B2 | Versioun | versija |
| J795965 | der Pirat | B2 | Pirat | pirāts |
| J653799 | die Karre | B2 | Kar | vecs auto |
| J603394 | doof | B2 | domm | stulbs |
| J356738 | runterkommen | B2 | erofkommen | nokāpt lejā |
| J208625 | vereinen | B2 | vereenen | apvienot |
| J841761 | der Dolch | B2 | Dolch | duncis |
| J260851 | lausig | B2 | lausseg | nožēlojams |
| J957548 | kooperieren | B2 | kooperéieren | sadarboties |
| J827320 | immerhin | B2 | ëmmerhin | tomēr |
| J157457 | obdachlos | B2 | obdachlos | bezpajumtnieks |
| J884253 | aufteilen | B2 | opdeelen | sadalīt |
| J821032 | mitfahren | B2 | matfueren | braukt līdzi |
| J740698 | aua | B2 | au | ai |
| J666605 | vermasseln | B2 | vermasselen | sabojāt |
| J883479 | vorgeben | B2 | virginn | izlikties |
| J126340 | der Besitz | B2 | Besëtz | īpašums |
| J779081 | reingehen | B2 | eragoen | ieiet iekšā |
| J326480 | massiv | B2 | massiv | masīvs |
| J791017 | die Phase | B2 | Phas | fāze |
| J975898 | der General | B2 | Generol | ģenerālis |
| J236246 | keineswegs | B2 | kengesweegs | nekādā ziņā |
| J534902 | das Archiv | B2 | Archiv | arhīvs |
| J617588 | das Tausend | B2 | Dausend | tūkstotis |
| J931369 | verziehen | B2 | verzéien | saviebt (seju) |
| J490645 | besoffen | B2 | voll | piedzēries |
| J463543 | die Medaille | B2 | Medail | medaļa |
| J103330 | der Samurai | B2 | Samurai | samurajs |
| J443429 | das Nickerchen | B2 | Schlëfchen | snauda |
| J620141 | der Brite | B2 | Britt | brits |
| J602746 | der Schwachkopf | B2 | Dommkapp | muļķis |
| J346159 | technisch | B2 | technesch | tehnisks |
| J289121 | der Diamant | B2 | Diamant | dimants |
| J258785 | klarmachen | B2 | kloer maachen | izskaidrot |
| J244305 | heulen | B2 | kräischen | raudāt |
| J378583 | die Trompete | B2 | Trompett • trompete | trompete |
| J424767 | der Priester | B2 | Priister | priesteris |
| J948935 | logisch | B2 | logesch | loģisks |
| J585937 | der Kurier | B2 | Coursier | kurjers |
| J345257 | der Thron | B2 | Troun | tronis |
| J265561 | durchstehen | B2 | duerchhalen | izturēt |
| J231173 | identisch | B2 | identesch | identisks |
| J181477 | die Strategie | B2 | Strategie | stratēģija |
| J361700 | der Teenager | B2 | Teenager | pusaudzis |
| J902456 | das Biest | B2 | Béischt | zvērs |
| J231665 | fertigmachen | B2 | fäerdeg maachen | pabeigt |
| J144585 | das Koma | B2 | Koma | koma |
| J367554 | ungern | B2 | net gär | negribīgi |
| J358608 | die Ausschau | B2 | Ausschau | raudzīšanās |
| J324262 | derzeit | B2 | zur Zäit | pašlaik |
| J626786 | der Terrorist | B2 | Terrorist | terorists |
| J338915 | irgendjemand | B2 | iergendeen | kāds |
| J115281 | verdecken | B2 | verdecken | aizsegt |
| J226559 | loswerden | B2 | lass ginn | tikt vaļā |
| J864379 | wovor | B2 | viru wat | no kā |
| J306585 | enorm | B2 | enorm | milzīgs |
| J689498 | vielmals | B2 | villmools | daudzkārt |
| J222153 | das Attentat | B2 | Attentat | atentāts |
| J478035 | der Astronaut | B2 | Astronaut | astronauts |
| J453469 | der Drink | B2 | Drëpp | dzēriens |
| J314549 | umbringen | B2 | ëmbréngen | nogalināt |
| J187284 | auslassen | B2 | ausloossen | izlaist |
| J263758 | wegtreten | B2 | ewechtrieden | atkāpties |
| J659031 | das Monster | B2 | Monster | briesmonis |
| J672801 | der Klient | B2 | Client | klients |
| J243755 | der Donut | B2 | duerchhalen | virtulis |
| J743880 | ergehen | B2 | ergoen | klāties |
| J804126 | der Mandant | B2 | Mandant | klients (advokāta) |
| J604979 | gigantisch | B2 | gigantesch | gigantisks |
| J694706 | das Motto | B2 | Motto | devīze |
| J456906 | der Yankee | B2 | Yankee | jenkijs |
| J195131 | sexuell | B2 | sexuell | seksuāls |
| J598760 | himmlisch | B2 | himmlesch | debešķīgs |
| J448925 | pur | B2 | reng | tīrs |
| J741607 | verwunden | B2 | verwonnen | ievainot |
| J953018 | der Engel | B2 | Engel | eņģelis |
| J571828 | der Cowboy | B2 | Cowboy | kovbojs |
| J116869 | der/das Shuttle | B2 | Navette | maršruta transports |
| J956812 | der Marsch | B2 | Marsch | maršs |
| J278665 | der Wolf | B2 | Wollef | vilks |
| J743884 | die Staffel | B2 | Staffel | sezona (seriāla) |
| J851620 | der Stopp | B2 | Stopp | stop |
| J454410 | der Abgeordneter | B2 | Deputéierten | deputāts |
| J971141 | riskant | B2 | riskant | riskants |
| J905662 | der Ausbruch | B2 | Ausbroch | izlaušanās |
| J115079 | klappern | B2 | klapperen | klabēt |
| J797857 | der Knast | B2 | Prisong | cietums |
| J819851 | erstaunlich | B2 | erstaunlech | pārsteidzošs |
| J604548 | liebevoll | B2 | léiwevoll | mīlošs |
| J855783 | der Bandit | B2 | Bandit | bandīts |
| J270599 | der Komplize | B2 | Kompliz | līdzdalībnieks |
| J991632 | der Kater | B2 | Kueder | runcis |
| J961489 | ausprobieren | B2 | ausprobéieren | izmēģināt |
| J753661 | die Folter | B2 | Folter • spīdzināšana | spīdzināšana |
| J842900 | weiterleben | B2 | weiderliewen | dzīvot tālāk |
| J828394 | beeindruckt | B2 | Schlëfchen | iespaidots |
| J574380 | der Ritter | B2 | Ritter | bruņinieks |
| J972041 | basieren | B2 | baséieren | balstīties |
| J451408 | anschreien | B2 | ubrëllen | uzkliegt |
| J261669 | das Ego | B2 | Ego | ego |
| J708659 | die Folter | B2 | Folter | spīdzināšana |
| J950830 | der Berliner | B2 | friessen | berlīnietis |
| J346399 | der Kommissar | B2 | Kommissär | komisārs |
| J204494 | bereithalten | B2 | bereethalen | turēt gatavībā |
| J912749 | der Angreifer | B2 | Ugräifer | uzbrucējs |
| J639580 | der Ranger | B2 | Fierschter | mežsargs |
| J661376 | aufsetzen | B2 | opsetzen | uzlikt |
| J732554 | das Motel | B2 | Motel | motelis |
| J576269 | ausleihen | B2 | léinen | aizņemties |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J535079 | das Schicksal | B2 | Schicksal | liktenis |
| J721879 | der Aufstand | B2 | Opstand | sacelšanās |
| J911394 | die Predigt | B2 | Priedegt | sprediķis |
| J654739 | aufdecken | B2 | opdecken | atklāt |
| J824341 | der Wal | B2 | Wal | valis |
| J249525 | die Mutti | B2 | Mammi | mammīte |
| J863892 | igitt | B2 | bä • fui | fui |
| J128804 | der Tower | B2 | Tour de contrôle | vadības tornis |
| J153118 | ahnen | B2 | anen | nojaust |
| J547015 | der Riese | B2 | Ris • milzis | milzis |
| J508121 | der Bischof | B2 | Bëschof | bīskaps |
| J209861 | hinbringen | B2 | hibréngen | aiznest |
| J522463 | definitiv | B2 | definitiv | noteikti |
| J537083 | zusammenbrechen | B2 | zesummebriechen | sabrukt |
| J718997 | die Formel | B2 | Formel | formula |
| J892324 | der Graf | B2 | Graf • grāfs | grāfs |
| J419867 | misstrauisch | B2 | mësstrauesch | neuzticīgs |
| J623331 | das Angesicht | B2 | Gesiicht | seja |
| J708790 | die Einsamkeit | B2 | o jee | vientulība |
| J365512 | das Outfit | B2 | Outfit | tērps |
| J443680 | der Trank | B2 | Dränk | dzēriens |
| J373573 | durchgeknallt | B2 | jaus | sajucis |
| J887679 | der Knall | B2 | Knall | blīkšķis |
| J588529 | der Gewinner | B2 | Gewënner | uzvarētājs |
| J785716 | die Witwe | B2 | Wittfra | atraitne |
| J833142 | ansonsten | B2 | soss | citādi |
| J277404 | medizinisch | B2 | medezinesch | medicīnisks |
| J265235 | schnappen | B2 | schnappen | sagrābt |
| J147325 | der Bock | B2 | Bock | āzis |
| J472607 | die Patrouille | B2 | Patrull | patruļa |
| J750042 | mitspielen | B2 | matspillen | spēlēt līdzi |
| J104322 | der Herrscher | B2 | Herrscher | valdnieks |
| J553561 | der Roboter | B2 | Roboter | robots |
| J731916 | der Fang | B2 | Fang | loms |
| J594376 | das Budget | B2 | Budget | budžets |
| J587495 | der Baron | B2 | Baron | barons |
| J403078 | woraus | B2 | aus wat | no kā |
| J700292 | der Pfeil | B2 | Feil | bulta |
| J450583 | die Wirklichkeit | B2 | Wierklechkeet | īstenība |
| J127051 | der Segen | B2 | Seegen | svētība |
| J948182 | die Autopsie | B2 | Autopsie | autopsija |
| J310041 | der Scherz | B2 | Spaass | joks |
| J575336 | aufsteigen | B2 | opstoen | pacelties |
| J767112 | bestens | B2 | beschtens | vislabāk |
| J173810 | hierhin | B2 | heihin | šurp |
| J968509 | der Generator | B2 | Generator | ģenerators |
| J547493 | wimmern | B2 | jéimeren | vaidēt |
| J722580 | scannen | B2 | scannen • skenēt | skenēt |
| J646133 | anfahren | B2 | ufueren | uzbraukt |
| J996541 | durchsuchen | B2 | duerchsichen | pārmeklēt |
| J405505 | die Invasion | B2 | Invasioun | iebrukums |
| J992832 | der Champion | B2 | Champion | čempions |
| J425516 | die Geisel | B2 | Geisel | ķīlnieks |
| J855229 | widerfahren | B2 | geschéien | notikt (ar kādu) |
| J629325 | der Verlass | B2 | Verlooss | paļaušanās |
| J849666 | festnehmen | B2 | festhuelen | aizturēt |
| J135851 | soweit | B2 | souwäit | ciktāl |
| J635776 | die Kreatur | B2 | Kreatur | radījums |
