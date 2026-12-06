# UZDEVUMS: slovāku (SK) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/sk.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — SLOVĀKU (SK).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme; reizēm divi veidi ar „•”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J654461 | das Fahrrad | A1 | bicykel | velosipēds |
| J711126 | Finnland | A1 | Fínsko | Somija |
| J290538 | das Hobby | A1 | koníček | hobijs |
| J498182 | wohin | A1 | kam | uz kurieni |
| J792482 | der Ausgang | A1 | východ | izeja |
| J600089 | der Opa | A1 | dedko | vectētiņš |
| J287276 | wir | A1 | my | mēs |
| J762897 | das Apartment | A1 | apartmán | apartaments |
| J221796 | duschen | A1 | sprchovať sa | iet dušā |
| J350077 | die Papiere | A1 | doklady | dokumenti |
| J768709 | der Mexikaner | A1 | Mexičan | meksikānis |
| J276748 | aussehen | A1 | vyzerať | izskatīties |
| J539449 | mitbringen | A1 | priniesť | atnest līdzi |
| J592908 | der Vermieter | A1 | prenajímateľ | izīrētājs |
| J474562 | die Oma | A1 | babka | vecmāmiņa |
| J873435 | die Praxis | A1 | ambulancia | ārsta prakse |
| J372202 | der Finne | A1 | Fín | soms |
| J934545 | geöffnet | A1 | otvorené | atvērts |
| J391153 | mitkommen | A1 | ísť s | nākt līdzi |
| J873185 | abfliegen | A1 | odletieť | izlidot |
| J966789 | das Einzelzimmer | A1 | jednoposteľová izba | vienvietīgs numurs |
| J578220 | die Ehefrau | A1 | manželka | sieva |
| J323889 | das Studium | A1 | štúdium | studijas |
| J677620 | der Ehemann | A1 | manžel | vīrs |
| J682946 | kriegen | A1 | dostať | dabūt |
| J808054 | tschüss | A1 | ahoj | atā |
| J232783 | das Wort | A1 | slovo | vārds |
| J384149 | die Ansage | A1 | hlásenie | paziņojums |
| J155094 | später | A1 | neskôr | vēlāk |
| J732085 | das Frühjahr | A1 | jar | pavasaris |
| J733882 | überweisen | A1 | previesť | pārskaitīt |
| J209162 | danke | A1 | ďakujem | paldies |
| J150646 | plus | A1 | plus | plus |
| J736859 | die Hausaufgabe | A1 | domáca úloha | mājasdarbs |
| J886716 | ankreuzen | A1 | zaškrtnúť | atzīmēt ar krustiņu |
| J570791 | die Durchsage | A1 | hlásenie z reproduktora | paziņojums pa skaļruni |
| J654644 | hallo | A1 | ahoj | sveiki |
| J401261 | der Ausflug | A1 | výlet | ekskursija |
| J816733 | der Verkäufer | A1 | predavač | pārdevējs |
| J857969 | der Geburtsort | A1 | miesto narodenia | dzimšanas vieta |
| J477507 | das Praktikum | A1 | prax | prakse |
| J841632 | Mexiko | A1 | Mexiko | Meksika |
| J372674 | ausfüllen | A1 | vyplniť | aizpildīt |
| J239804 | wunderbar | A1 | nádherný | brīnišķīgs |
| J175635 | das Ausland | A1 | zahraničie | ārzemes |
| J701559 | der Hausmann | A1 | muž v domácnosti | mājsaimnieks |
| J564886 | das Doppelzimmer | A1 | dvojposteľová izba | divvietīgs numurs |
| J855455 | ausmachen | A1 | vypnúť | izslēgt |
| J599332 | der Test | A1 | test | tests |
| J433650 | der Ausländer | A1 | cudzinec | ārzemnieks |
| J151200 | der/die Erwachsene | A1 | dospelý | pieaugušais |
| J478461 | daneben | A1 | vedľa | blakus |
| J258907 | das Geburtsjahr | A1 | rok narodenia | dzimšanas gads |
| J540595 | mitbringen | A1 | Přinést | atnest līdzi |
| J785469 | man | A1 | človek | (vispārīgs teikuma priekšmets) |
| J740029 | die Wohnung | A1 | byt | dzīvoklis |
| J633049 | der/die Deutsche | A1 | Nemec | vācietis |
| J117377 | zahlen | A1 | platiť | maksāt |
| J540882 | buchstabieren | A1 | hláskovať | nosaukt pa burtiem |
| J290478 | die Zeitung | A1 | noviny | avīze |
| J867747 | minus | A1 | mínus | mīnus |
| J487044 | woher | A1 | odkiaľ | no kurienes |
| J888666 | möchten | A1 | chcieť | vēlēties |
| J857165 | der Arbeitsplatz | A1 | pracovisko | darbavieta |
| J485661 | das Baby | A1 | Miminko | zīdainis |
| J124868 | die Finnin | A1 | Fínka | soma |
| J917282 | das Baby | A1 | bábätko | zīdainis |
| J573888 | der Familienname | A1 | priezvisko | uzvārds |
| J999484 | circa | A1 | asi | apmēram |
| J453781 | der Türke | A1 | Turek | turks |
| J620125 | die Freizeit | A1 | voľný čas | brīvais laiks |
| J461578 | die Auskunft | A1 | informácia | uzziņa |
| J293388 | die Fahrkarte | A1 | cestovný lístok | braukšanas biļete |
| J763232 | die Entschuldigung | A1 | ospravedlnenie | atvainošanās |
| J282854 | die Aussage | A1 | výpoveď | apgalvojums |
| J934093 | überweisen | A1 | Převést | pārskaitīt |
| J682863 | der Verkäufer | A1 | Prodavač | pārdevējs |
| J431513 | einkaufen | A1 | nakupovať | iepirkties |
| J110935 | Deutschland | A1 | Nemecko | Vācija |
| J849471 | die Woche | A1 | týždeň | nedēļa |
| J228624 | geschlossen | A1 | zatvorené | slēgts |
| J440064 | wohnen | A1 | bývať | dzīvot |
| J550815 | die Disco | A1 | diskotéka | diskotēka |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J988776 | der/das Laptop | A2 | notebook | klēpjdators |
| J923371 | das Poster | A2 | plagát | plakāts |
| J836807 | Europa | A2 | Európa | Eiropa |
| J711015 | der Mechaniker | A2 | mechanik | mehāniķis |
| J610792 | beantworten | A2 | odpovedať | atbildēt |
| J447566 | typisch | A2 | typický | tipisks |
| J973419 | der Supermarkt | A2 | supermarket | lielveikals |
| J822184 | der Babysitter | A2 | opatrovateľka detí | aukle |
| J295271 | die Verspätung | A2 | meškanie | kavēšanās |
| J210715 | das Festival | A2 | festival | festivāls |
| J250719 | das Zentrum | A2 | centrum | centrs |
| J512814 | fotografieren | A2 | Fotografovat | fotografēt |
| J191955 | der Polizist | A2 | policajt | policists |
| J455518 | die Baustelle | A2 | stavenisko | būvlaukums |
| J814131 | viermal | A2 | štyrikrát | četras reizes |
| J965985 | der Stadtplan | A2 | plán mesta | pilsētas plāns |
| J105190 | dienstags | A2 | v utorok | otrdienās |
| J265073 | raus | A2 | von | ārā |
| J400437 | sympathisch | A2 | rezanec | simpātisks |
| J918928 | hoffentlich | A2 | dúfajme | cerams |
| J211288 | beenden | A2 | ukončiť | pabeigt |
| J352989 | das Taschengeld | A2 | vreckové | kabatas nauda |
| J274594 | das Quiz | A2 | kvíz | viktorīna |
| J213492 | buchen | A2 | rezervovať | rezervēt |
| J304905 | der Wunsch | A2 | želanie | vēlēšanās |
| J866768 | super | A2 | super | lielisks |
| J701324 | nebenan | A2 | vedľa | blakus |
| J296690 | fantastisch | A2 | fantastický | fantastisks |
| J331731 | sonntags | A2 | v nedeľu | svētdienās |
| J194997 | leidtun | A2 | ľutovať | būt žēl |
| J617728 | diskutieren | A2 | diskutovať | diskutēt |
| J729317 | freitags | A2 | v piatok | piektdienās |
| J638669 | das Stockwerk | A2 | poschodie | stāvs |
| J361630 | witzig | A2 | vtipný | asprātīgs |
| J514278 | das Rezept | A2 | recept | recepte |
| J960976 | der Angestellter | A2 | zamestnanec | darbinieks |
| J373934 | das Team | A2 | tím | komanda |
| J783957 | wünschen | A2 | želať | vēlēt |
| J797760 | die Wolke | A2 | oblak | mākonis |
| J917907 | das Projekt | A2 | projekt | projekts |
| J569952 | die Wurst | A2 | klobása | desa |
| J437639 | die Geldbörse | A2 | peňaženka | maks |
| J724862 | typisch | A2 | typický • tipisks | tipisks |
| J187524 | ausgehen | A2 | ísť von | iziet (izklaidēties) |
| J363425 | sportlich | A2 | športový | sportisks |
| J239121 | schweizerisch | A2 | švajčiarsky | šveiciešu |
| J272284 | Österreich | A2 | Rakúsko | Austrija |
| J962894 | die Grippe | A2 | chrípka | gripa |
| J864749 | die Suppe | A2 | polievka | zupa |
| J557496 | das Zelt | A2 | stan | telts |
| J534548 | komisch | A2 | čudný | dīvains |
| J963048 | der Tipp | A2 | tip | padoms |
| J588195 | der Winter | A2 | zima | ziema |
| J251720 | der Fotoapparat | A2 | fotoaparát | fotoaparāts |
| J413919 | der Hamburger | A2 | hamburger | hamburgers |
| J921639 | renovieren | A2 | renovovať | remontēt |
| J850227 | der Zettel | A2 | lístok | zīmīte |
| J854916 | der Club | A2 | klub | klubs |
| J913168 | der Star | A2 | hviezda | zvaigzne |
| J560112 | montags | A2 | v pondelok | pirmdienās |
| J416327 | das Radio | A2 | rádio | radio |
| J975196 | der Auszubildender | A2 | učeň | māceklis |
| J494180 | der Umzug | A2 | chrípka | pārcelšanās |
| J192857 | der Krimi | A2 | detektívka | detektīvfilma |
| J773327 | die Ampel | A2 | semafor | luksofors |
| J515910 | ausgeben | A2 | minúť | tērēt |
| J676852 | nächste | A2 | nasledujúci | nākamais |
| J101124 | der Fahrplan | A2 | cestovný poriadok | kustības saraksts |
| J188016 | der Zahn | A2 | zub | zobs |
| J817767 | surfen | A2 | surfovať | sērfot |
| J361936 | der Ehepartner | A2 | manžel | laulātais draugs |
| J203724 | samstags | A2 | v sobotu | sestdienās |
| J474882 | donnerstags | A2 | vo štvrtok | ceturtdienās |
| J795757 | der Workshop | A2 | dielňa | darbnīca |
| J217491 | chatten | A2 | četovať | čatot |
| J460222 | stressig | A2 | stresujúci | saspringts |
| J392977 | mittwochs | A2 | v stredu | trešdienās |
| J277981 | Luxemburg | A2 | Luxembursko | Luksemburga |
| J539672 | der Name | A2 | meno | vārds (personas) |
| J491977 | die Zeitschrift | A2 | časopis | žurnāls |
| J750469 | das Produkt | A2 | výrobok | produkts |
| J549816 | basteln | A2 | majstrovať | meistarot |
| J256457 | die Ahnung | A2 | tušenie | nojauta |
| J505632 | der Schweizer | A2 | Švajčiar | šveicietis |
| J631530 | als | A2 | ako | kā |
| J802746 | der/das Link | A2 | odkaz | saite |
| J343463 | vorn | A2 | vpredu | priekšā |
| J240845 | der Handwerker | A2 | remeselník | amatnieks |
| J550116 | das Tablet | A2 | tablet | planšetdators |
| J795099 | die Ermäßigung | A2 | zľava | atlaide |
| J740262 | zeigen | A2 | ukázať | rādīt |
| J538898 | die Süßigkeiten | A2 | sladkosti | saldumi |
| J336659 | österreichisch | A2 | rakúsky | austriešu |
| J103819 | der Umzug | A2 | sťahovanie | pārcelšanās |
| J913404 | der Rundgang | A2 | prehliadka | apskates gājiens |
| J378877 | außer | A2 | okrem | izņemot |
| J622449 | der Krankenpfleger | A2 | ošetrovateľ | medbrālis |
| J583833 | luxemburgisch | A2 | luxemburský | luksemburgiešu |
| J267487 | romantisch | A2 | romantický | romantisks |
| J397656 | der Luxemburger | A2 | Luxemburčan | luksemburgietis |
| J268726 | die Ausbildung | A2 | vzdelanie | izglītība |
| J301481 | wenigstens | A2 | aspoň | vismaz |
| J945365 | die Gabel | A2 | vidlička | dakša |
| J351073 | aufregend | A2 | vzrušujúci | aizraujošs |
| J317071 | der/das Blog | A2 | blog | blogs |
| J212831 | der Techniker | A2 | technik | tehniķis |
| J117262 | preiswert | A2 | lacný | izdevīgs |
| J336839 | das Konzert | A2 | koncert | koncerts |
| J343735 | der Witz | A2 | vtip | joks |
| J488360 | die Zahl | A2 | číslo | skaitlis |
| J469964 | wirklich | A2 | naozaj | tiešām |
| J663840 | online | A2 | online | tiešsaistē |
| J573289 | kontrollieren | A2 | kontrolovať | pārbaudīt |
| J912594 | ausgeben | A2 | minúť • tērēt | tērēt |
| J783608 | vorher | A2 | predtým | iepriekš |
| J782266 | das Schlafzimmer | A2 | spálňa | guļamistaba |
| J919603 | blöd | A2 | hlúpy | stulbs |
| J823889 | fotografieren | A2 | fotografovať | fotografēt |
| J688625 | das Wohnzimmer | A2 | obývačka | dzīvojamā istaba |
| J670132 | sympathisch | A2 | sympatický | simpātisks |
| J469419 | planen | A2 | plánovať | plānot |
| J258729 | der Zettel | A2 | Lístek | zīmīte |
| J142770 | die Nudel | A2 | rezanec | nūdele |
| J881280 | der Österreicher | A2 | Rakúšan | austrietis |
| J893323 | auspacken | A2 | vybaliť | izsaiņot |
| J214933 | ausruhen | A2 | oddýchnuť si | atpūsties |
| J647776 | der Sportplatz | A2 | ihrisko | sporta laukums |
| J609431 | der Arbeitstag | A2 | pracovný deň | darbdiena |
| J696114 | die Reinigung | A2 | čistiareň | ķīmiskā tīrītava |
| J673775 | der Motorroller | A2 | skúter | motorollers |
| J690557 | die Fundsachen | A2 | straty a nálezy | atrastās mantas |
| J957311 | die Kenntnisse | A2 | znalosti | zināšanas |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J150738 | der Killer | B1 | zabijak | slepkava |
| J605593 | der Lerner | B1 | študent | apguvējs |
| J614540 | der Geldautomat | B1 | bankomat | bankomāts |
| J680261 | pauschal | B1 | paušálny | kopumā |
| J355268 | tippen | B1 | písať na klávesnici | rakstīt (uz tastatūras) |
| J617559 | die Lehrstelle | B1 | učňovské miesto | mācekļa vieta |
| J402308 | der Akku | B1 | batéria | akumulators |
| J982635 | der Snack | B1 | desiata | uzkoda |
| J943641 | die Betreuung | B1 | starostlivosť | aprūpe |
| J250767 | das Girokonto | B1 | bežný účet | norēķinu konts |
| J457941 | die Enttäuschung | B1 | sklamanie | vilšanās |
| J817535 | fair | B1 | férový | godīgs |
| J388379 | die Planung | B1 | plánovanie | plānošana |
| J471054 | zahlreich | B1 | početný | daudzi |
| J456600 | das Trinkgeld | B1 | prepitné | dzeramnauda |
| J322065 | die Betriebsrätin | B1 | členka podnikovej rady • uzņēmuma padomes locekle | uzņēmuma padomes locekle |
| J912052 | die Bestätigung | B1 | potvrdenie | apstiprinājums |
| J888456 | die DVD | B1 | DVD | DVD |
| J666234 | der Anrufbeantworter | B1 | odkazovač | automātiskais atbildētājs |
| J787881 | der Rechner | B1 | počítač | dators |
| J906634 | Reform | B1 | reforma | reforma |
| J175510 | vorhin | B1 | pred chvíľou | nupat |
| J662724 | ernsthaft | B1 | vážny | nopietns |
| J382869 | zuständig | B1 | príslušný | atbildīgs |
| J359882 | die Metropole | B1 | metropola | metropole |
| J580810 | selber | B1 | sám | pats |
| J709464 | der Anbieter | B1 | poskytovateľ | pakalpojumu sniedzējs |
| J907014 | vorhaben | B1 | mať v úmysle | plānot |
| J219832 | der Anspruch | B1 | nárok • prasība | prasība |
| J885467 | zuordnen | B1 | priradiť | piekārtot |
| J813697 | die Überstunde | B1 | nadčas | virsstunda |
| J341943 | unterschiedlich | B1 | rôzny | atšķirīgs |
| J544251 | abbiegen | B1 | odbočiť | nogriezties |
| J263464 | die Wunde | B1 | rana | brūce |
| J372238 | umso | B1 | o to | jo |
| J649713 | speziell | B1 | špeciálny | īpašs |
| J544257 | spazieren | B1 | prechádzať sa | pastaigāties |
| J816668 | der Mieter | B1 | Nájemník | īrnieks |
| J697231 | die Konkurrenz | B1 | konkurencia | konkurence |
| J870823 | soviel | B1 | pokiaľ viem | cik |
| J758757 | die Wissenschaft | B1 | veda | zinātne |
| J245985 | konsumieren | B1 | konzumovať | patērēt |
| J767816 | die Diskothek | B1 | diskotéka | diskotēka |
| J318970 | statistisch | B1 | štatistický | statistisks |
| J109318 | verliebt | B1 | zamilovaný | iemīlējies |
| J451770 | Daten | B1 | údaje | dati |
| J577607 | die Zahnbürste | B1 | zubná kefka | zobu birste |
| J583898 | der Beleg | B1 | doklad | čeks |
| J287772 | die Ausnahme | B1 | výnimka | izņēmums |
| J891965 | der Pinguin | B1 | tučniak | pingvīns |
| J836770 | der/das Plastik | B1 | plast | plastmasa |
| J839004 | theoretisch | B1 | teoretický | teorētisks |
| J448556 | Ostsee | B1 | Baltské more | Baltijas jūra |
| J376067 | das Netzwerk | B1 | sieť | tīkls |
| J591341 | die Überraschung | B1 | prekvapenie | pārsteigums |
| J826585 | normalerweise | B1 | zvyčajne | parasti |
| J488002 | auseinander | B1 | od seba | šķirti |
| J950295 | minimal | B1 | minimálny | minimāls |
| J608211 | ausreichen | B1 | stačiť | pietikt |
| J439496 | der Profi | B1 | profesionál | profesionālis |
| J819073 | gewöhnt | B1 | zvyknutý | pieradis |
| J822952 | der Bundeskanzler | B1 | spolkový kancelár | federālais kanclers |
| J230321 | die Couch | B1 | gauč | dīvāns |
| J334073 | das Mountainbike | B1 | horský bicykel | kalnu velosipēds |
| J386309 | rauf | B1 | hore | augšā |
| J605195 | der Einfall | B1 | nápad | ideja |
| J540401 | wiederholt | B1 | opakovane | atkārtoti |
| J890332 | die Klassenarbeit | B1 | písomka | kontroldarbs |
| J629791 | der Faktor | B1 | faktor | faktors |
| J646039 | irgendwann | B1 | niekedy | kādreiz |
| J846809 | die Unterstützung | B1 | podpora | atbalsts |
| J727776 | die Forderung | B1 | požiadavka | prasība |
| J613907 | die Vermietung | B1 | prenájom | izīrēšana |
| J743065 | der Kunststoff | B1 | plast | plastmasa |
| J462303 | zählen | B1 | počítať | skaitīt |
| J726491 | das Abonnement | B1 | predplatné | abonements |
| J175489 | maximal | B1 | maximálne | maksimāli |
| J191684 | die Terrasse | B1 | terasa | terase |
| J842890 | die Methode | B1 | metóda | metode |
| J272437 | mailen | B1 | poslať e-mail | sūtīt e-pastu |
| J535878 | die Betriebsrätin | B1 | členka podnikovej rady | uzņēmuma padomes locekle |
| J914054 | googeln | B1 | googliť | meklēt Google |
| J952063 | der Architekt | B1 | architekt | arhitekts |
| J277726 | das Sandwich | B1 | sendvič | sviestmaize |
| J910424 | die Rufnummer | B1 | telefónne číslo | tālruņa numurs |
| J693918 | der/das Terminal | B1 | terminál | terminālis |
| J547733 | abmachen | B1 | Domluvit se | vienoties |
| J537374 | finanziell | B1 | finančný | finansiāls |
| J606161 | viertens | B1 | po štvrté | ceturtkārt |
| J148860 | der Umtausch | B1 | výmena | apmaiņa |
| J655681 | zentral | B1 | centrálny | centrāls |
| J720866 | der Sozialarbeiter | B1 | sociálny pracovník | sociālais darbinieks |
| J798546 | der Manager | B1 | manažér | menedžeris |
| J450060 | das Jahrtausend | B1 | tisícročie | gadu tūkstotis |
| J703898 | die Anwältin | B1 | advokátka | advokāte |
| J494592 | die Teilzeit | B1 | čiastočný úväzok | nepilna slodze |
| J949814 | betreuen | B1 | starať sa o | aprūpēt |
| J778759 | realistisch | B1 | realistický | reālistisks |
| J482488 | beantragen | B1 | požiadať o | pieprasīt |
| J258802 | begrenzt | B1 | obmedzený | ierobežots |
| J305624 | tanken | B1 | tankovať | uzpildīt degvielu |
| J818881 | voneinander | B1 | od seba navzájom | vienam no otra |
| J364770 | der Steward | B1 | steward | stjuarts |
| J480052 | zelten | B1 | stanovať | dzīvot teltī |
| J853265 | die Vermittlung | B1 | sprostredkovanie | starpniecība |
| J973134 | türkisch | B1 | turecký | turku |
| J654117 | der Antwortbogen | B1 | odpoveďový hárok | atbilžu lapa |
| J177756 | die Zeugin | B1 | svedkyňa | lieciniece |
| J514864 | worüber | B1 | o čom | par ko |
| J643301 | die Schulden | B1 | Dluhy | parādi |
| J814274 | anerkennen | B1 | uznať | atzīt |
| J646386 | die Wirtschaft | B1 | hospodárstvo | saimniecība |
| J264575 | gucken | B1 | pozerať • skatīties | skatīties |
| J659642 | der Elefant | B1 | slon • zilonis | zilonis |
| J504677 | nützen | B1 | byť na úžitok | noderēt |
| J702341 | der Schreck | B1 | zľaknutie • izbīlis | izbīlis |
| J744802 | die Zweitsprache | B1 | druhý jazyk | otrā valoda |
| J393644 | der/die Tote | B1 | mŕtvy | mirušais |
| J281077 | das Zeichen | B1 | znamenie | zīme |
| J337996 | wirken | B1 | pôsobiť | iedarboties |
| J476884 | der/die Kranke | B1 | chorý | slimnieks |
| J956190 | der Bikini | B1 | bikiny | bikini |
| J683108 | die Überweisung | B1 | prevod | pārskaitījums |
| J269694 | passiv | B1 | pasívny | pasīvs |
| J262359 | ausschließen | B1 | vylúčiť | izslēgt |
| J458481 | der Abfalleimer | B1 | odpadkový kôš | atkritumu tvertne |
| J218629 | die Fortsetzung | B1 | Pokračování | turpinājums |
| J262413 | cool | B1 | super | forši |
| J142878 | die Unterhaltung | B1 | rozhovor | saruna |
| J388210 | das Wörterbuch | B1 | slovník | vārdnīca |
| J807037 | sodass | B1 | takže | tā ka |
| J247993 | okay | B1 | dobre | labi |
| J872516 | geschieden | B1 | rozvedený | šķīries |
| J531789 | der Kursleiter | B1 | lektor | kursa vadītājs |
| J451751 | zuschauen | B1 | prizerať sa | skatīties |
| J778580 | das Alphabet | B1 | abeceda • alfabēts | alfabēts |
| J995490 | das Modul | B1 | modul | modulis |
| J930347 | verschmutzen | B1 | znečistiť | piesārņot |
| J848613 | ungewöhnlich | B1 | nezvyčajný | neparasts |
| J356927 | die Begründung | B1 | zdôvodnenie | pamatojums |
| J472217 | die Rückmeldung | B1 | spätná väzba | atgriezeniskā saite |
| J328099 | der Lift | B1 | výťah | lifts |
| J227952 | der Mieter | B1 | nájomník | īrnieks |
| J802293 | die Ausgabe | B1 | vydanie | izdevums |
| J879942 | der Laster | B1 | nákladiak • kravas automašīna | kravas automašīna |
| J286145 | die Fantasie | B1 | fantázia | fantāzija |
| J984162 | die Kindertagesstätte | B1 | škôlka | bērnudārzs |
| J711552 | rechtlich | B1 | právny | juridisks |
| J652604 | die Mittelschule | B1 | stredná škola | vidusskola |
| J671270 | strafbar | B1 | trestný | sodāms |
| J129662 | kritisch | B1 | kritický | kritisks |
| J967887 | die Migration | B1 | migrácia | migrācija |
| J586475 | die Verabredung | B1 | stretnutie | tikšanās |
| J804393 | die Bedienungsanleitung | B1 | návod na obsluhu | lietošanas instrukcija |
| J236394 | dauernd | B1 | neustále | nepārtraukti |
| J946441 | der Azubi | B1 | učeň | māceklis |
| J441312 | wohl | B1 | asi | laikam |
| J571285 | lila | B1 | fialový | violets |
| J486373 | der Bundesrat | B1 | Spolková rada | Bundesrāts |
| J786770 | der Bürgermeister | B1 | starosta | mērs |
| J604923 | wütend | B1 | zúrivý | nikns |
| J796032 | zurechtkommen | B1 | poradiť si | tikt galā |
| J714362 | ausdrucken | B1 | vytlačiť | izdrukāt |
| J321626 | zusätzlich | B1 | dodatočný | papildu |
| J165887 | der Ingenieur | B1 | inžinier | inženieris |
| J669010 | der Übersetzer | B1 | prekladateľ | tulkotājs |
| J295430 | live | B1 | naživo | tiešraidē |
| J896617 | die Mobilität | B1 | mobilita | mobilitāte |
| J155406 | die Show | B1 | šou | šovs |
| J803632 | die Gitarre | B1 | gitara | ģitāra |
| J484514 | das Lexikon | B1 | encyklopédia | enciklopēdija |
| J592941 | runterwerfen | B1 | zhodiť dolu | nomest lejā |
| J556265 | worum | B1 | o čo | par ko |
| J844979 | anschließen | B1 | pripojiť | pieslēgt |
| J125896 | schminken | B1 | líčiť sa | grimēties |
| J502119 | alternativ | B1 | alternatívny | alternatīvs |
| J794645 | ausfallen | B1 | odpadnúť | nenotikt |
| J396613 | die Struktur | B1 | štruktúra | struktūra |
| J908449 | das Dessert | B1 | dezert • deserts | deserts |
| J696133 | der Bundestag | B1 | Spolkový snem | Bundestāgs |
| J829583 | die Statistik | B1 | štatistika | statistika |
| J991818 | zusagen | B1 | prisľúbiť | piekrist |
| J602411 | Wunder | B1 | zázrak • brīnums | brīnums |
| J780544 | das Mineralwasser | B1 | minerálka | minerālūdens |
| J372930 | die Tastatur | B1 | klávesnica | tastatūra |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J924057 | die Annonce | B1 | inzerát | sludinājums |
| J225648 | das Zertifikat | B1 | certifikát | sertifikāts |
| J858509 | der Kontinent | B1 | kontinent | kontinents |
| J866449 | zugehen | B1 | diať sa | notikt |
| J580609 | der Trend | B1 | trend | tendence |
| J245857 | Ukraine | B1 | Ukrajina | Ukraina |
| J437678 | der Song | B1 | pieseň | dziesma |
| J978338 | zerstören | B1 | zničiť | iznīcināt |
| J851178 | die Tradition | B1 | tradícia | tradīcija |
| J315389 | die Übernachtung | B1 | prenocovanie | nakšņošana |
| J394977 | der Friede | B1 | mier | miers |
| J535014 | die Personalien | B1 | osobné údaje | personas dati |
| J236329 | zukünftig | B1 | budúci | nākotnes |
| J881585 | die Reklame | B1 | reklama | reklāma |
| J985110 | die Türkei | B1 | Turecko | Turcija |
| J229880 | der Verbrecher | B1 | zločinec | noziedznieks |
| J882488 | der Umweltschutz | B1 | ochrana životného prostredia | vides aizsardzība |
| J347219 | das Smartphone | B1 | smartfón | viedtālrunis |
| J760342 | die Qualifikation | B1 | kvalifikácia | kvalifikācija |
| J259505 | der Hersteller | B1 | výrobca | ražotājs |
| J886329 | installieren | B1 | inštalovať | instalēt |
| J125104 | der Spot | B1 | reklamný spot | reklāmas klips |
| J468163 | aufschreiben | B1 | zapísať | pierakstīt |
| J583575 | der Hausmeister | B1 | domovník | apsaimniekotājs |
| J504155 | aufwachen | B1 | zobudiť sa | pamosties |
| J494381 | der Alltag | B1 | všedný deň | ikdiena |
| J753585 | die Software | B1 | softvér | programmatūra |
| J143705 | betrunken | B1 | opitý | piedzēries |
| J743555 | die Kommunikation | B1 | komunikácia | saziņa |
| J288149 | ankündigen | B1 | oznámiť | paziņot |
| J550231 | genauso | B1 | rovnako | tieši tāpat |
| J417525 | jeweils | B1 | vždy | katrreiz |
| J400063 | die Nachhilfe | B1 | doučovanie | privātstundas |
| J845289 | die Einzahlung | B1 | vklad | iemaksa |
| J138495 | twittern | B1 | tweetovať | tvītot |
| J351914 | spüren | B1 | cítiť | sajust |
| J667165 | unheimlich | B1 | strašidelný | baismīgs |
| J504766 | der Einbrecher | B1 | vlamač | kramplauzis |
| J776945 | die Technologie | B1 | technológia | tehnoloģija |
| J176673 | der Anspruch | B1 | nárok | prasība |
| J389645 | fällig | B1 | splatný | maksājams |
| J299707 | die Zange | B1 | kliešte | knaibles |
| J283605 | die Biologie | B1 | biológia | bioloģija |
| J144758 | die Besprechung | B1 | porada | apspriede |
| J449021 | das Abo | B1 | predplatné | abonements |
| J356103 | chic | B1 | elegantný | elegants |
| J109571 | die Wirkung | B1 | účinok | iedarbība |
| J720379 | die Reservierung | B1 | rezervácia | rezervācija |
| J144482 | die Wiederholung | B1 | opakovanie | atkārtojums |
| J169090 | genehmigen | B1 | schváliť | atļaut |
| J768819 | der Tourismus | B1 | cestovný ruch | tūrisms |
| J434607 | das Tram | B1 | električka | tramvajs |
| J887718 | konservativ | B1 | konzervatívny | konservatīvs |
| J424018 | der Kopierer | B1 | kopírka | kopētājs |
| J611692 | kopieren | B1 | kopírovať | kopēt |
| J676415 | der Laster | B1 | nákladiak | kravas automašīna |
| J885620 | der Notruf | B1 | tiesňové volanie | ārkārtas izsaukums |
| J761646 | die Badewanne | B1 | vaňa | vanna |
| J565246 | die Milliarde | B1 | miliarda | miljards |
| J130782 | feststehen | B1 | byť istý | būt noteiktam |
| J974422 | das Kennzeichen | B1 | evidenčné číslo | numura zīme |
| J239509 | anschnallen | B1 | pripútať sa | piesprādzēties |
| J823193 | wahnsinnig | B1 | šialený | traks |
| J600186 | farbig | B1 | farebný | krāsains |
| J798856 | vergnügt | B1 | veselý | jautrs |
| J192413 | national | B1 | národný | nacionāls |
| J517668 | die Fußgängerzone | B1 | pešia zóna | gājēju zona |
| J949448 | die City | B1 | centrum mesta | pilsētas centrs |
| J580032 | kaputtmachen | B1 | rozbiť | salauzt |
| J636255 | verpflegen | B1 | stravovať | ēdināt |
| J229760 | einzahlen | B1 | vložiť | iemaksāt |
| J749696 | die Mahnung | B1 | upomienka | atgādinājums (par parādu) |
| J713984 | feucht | B1 | vlhký | mitrs |
| J599716 | das Tennis | B1 | tenis | teniss |
| J189942 | die Schulden | B1 | dlhy | parādi |
| J718038 | das Verkehrszeichen | B1 | dopravná značka | ceļa zīme |
| J824889 | der Wirt | B1 | krčmár | krodzinieks |
| J826302 | das Verständnis | B1 | porozumenie | sapratne |
| J869967 | die Sauce | B1 | omáčka | mērce |
| J532594 | neulich | B1 | nedávno | nesen |
| J788806 | der Rabatt | B1 | zľava | atlaide |
| J865726 | der Nationalfeiertag | B1 | štátny sviatok | valsts svētki |
| J419609 | der Minister | B1 | minister | ministrs |
| J363053 | das Kraftfahrzeug | B1 | motorové vozidlo | mehāniskais transportlīdzeklis |
| J280565 | flexibel | B1 | flexibilný | elastīgs |
| J878853 | der Wohnort | B1 | bydlisko | dzīvesvieta |
| J945447 | ängstlich | B1 | bojazlivý | bailīgs |
| J671740 | überprüfen | B1 | preveriť | pārbaudīt |
| J354757 | regional | B1 | regionálny | reģionāls |
| J927534 | das Alphabet | B1 | abeceda | alfabēts |
| J574453 | die Wanderung | B1 | túra | pārgājiens |
| J409073 | das Steak | B1 | steak • steiks | steiks |
| J233978 | die Akademie | B1 | akadémia | akadēmija |
| J294302 | das Steak | B1 | steak | steiks |
| J889655 | anzeigen | B1 | udať | ziņot (policijai) |
| J228491 | städtisch | B1 | mestský | pilsētas |
| J797102 | die Zeichnung | B1 | kresba | zīmējums |
| J480656 | ausrichten | B1 | odkázať | nodot (ziņu) |
| J600335 | der Ukrainer | B1 | Ukrajinec | ukrainis |
| J547677 | das Forum | B1 | fórum | forums |
| J193648 | schick | B1 | elegantný | elegants |
| J409386 | die Veranstaltung | B1 | podujatie | pasākums |
| J550137 | absolut | B1 | absolútne | absolūti |
| J503611 | das Suchtmittel | B1 | návyková látka | atkarību izraisoša viela |
| J626404 | das Buffet | B1 | bufet | bufete |
| J610326 | Schweiz | B1 | Švajčiarsko | Šveice |
| J530486 | der Pfleger | B1 | ošetrovateľ | kopējs |
| J755660 | korrigieren | B1 | opraviť | labot |
| J277069 | die Mathe | B1 | matika | matemātika |
| J489632 | Tierpark | B1 | zoologická záhrada | zooloģiskais dārzs |
| J924188 | das Waschmittel | B1 | prací prášok | mazgāšanas līdzeklis |
| J610982 | bloggen | B1 | blogovať | rakstīt blogu |
| J760547 | die Therapie | B1 | terapia | terapija |
| J667698 | die Feuerwehr | B1 | hasiči | ugunsdzēsēji |
| J422733 | die Integration | B1 | integrácia | integrācija |
| J812118 | hochladen | B1 | nahrať | augšupielādēt |
| J892481 | die Trennung | B1 | rozchod | šķiršanās |
| J824262 | hupen | B1 | trúbiť | taurēt |
| J680024 | Wunder | B1 | zázrak | brīnums |
| J230669 | die Plattform | B1 | platforma | platforma |
| J895143 | gucken | B1 | pozerať | skatīties |
| J235634 | die Uniform | B1 | uniforma | uniforma |
| J325511 | außen | B1 | vonku | ārpusē |
| J668080 | entsorgen | B1 | zlikvidovať | utilizēt |
| J797514 | abwaschen | B1 | umyť riad | mazgāt traukus |
| J696768 | interkulturell | B1 | interkultúrny | starpkultūru |
| J833121 | die Fitness | B1 | fitnes | fitness |
| J108752 | der Klick | B1 | kliknutie | klikšķis |
| J360705 | das Golf | B1 | golf | golfs |
| J238709 | der Hausmeister | B1 | domovník • apsaimniekotājs | apsaimniekotājs |
| J823584 | staubsaugen | B1 | vysávať | sūkt putekļus |
| J364236 | der Bauernhof | B1 | statok | lauku sēta |
| J863077 | das Prost | B1 | na zdravie | prieka! |
| J452102 | ausschließlich | B1 | výhradne | tikai |
| J114857 | der Protest | B1 | protest | protests |
| J679139 | reduzieren | B1 | znížiť | samazināt |
| J273413 | der Schreck | B1 | zľaknutie | izbīlis |
| J289172 | der Zeuge | B1 | svedok | liecinieks |
| J487711 | der Transport | B1 | doprava | transports |
| J282189 | der Ausdruck | B1 | výraz | izteiciens |
| J431907 | die Versichertenkarte | B1 | preukaz poistenca | apdrošināšanas karte |
| J779415 | der Praktikant | B1 | praktikant | praktikants |
| J581363 | der Metzger | B1 | mäsiar | miesnieks |
| J896278 | das Studio | B1 | štúdio | studija |
| J797929 | abonnieren | B1 | predplatiť si | abonēt |
| J782959 | das Hilfsmittel | B1 | pomôcka | palīglīdzeklis |
| J764699 | das Erlebnis | B1 | zážitok | piedzīvojums |
| J830616 | dekorieren | B1 | dekorovať | dekorēt |
| J176516 | die Infektion | B1 | infekcia | infekcija |
| J876626 | gleichfalls | B1 | podobne | tāpat arī jums |
| J368507 | traditionell | B1 | tradičný | tradicionāls |
| J739317 | vermissen | B1 | chýbať | ilgoties |
| J567596 | taub | B1 | hluchý | kurls |
| J105877 | siezen | B1 | vykať | uzrunāt ar „Sie” |
| J112922 | das Taschentuch | B1 | vreckovka | kabatlakats |
| J839068 | der Zeitpunkt | B1 | okamih | brīdis |
| J528867 | die Kneipe | B1 | krčma | krogs |
| J929331 | die Berufsschule | B1 | odborná škola | arodskola |
| J838408 | garantieren | B1 | zaručiť | garantēt |
| J522673 | anhaben | B1 | mať na sebe | būt mugurā |
| J739388 | die Aushilfe | B1 | výpomoc | palīgstrādnieks |
| J434041 | der Einbruch | B1 | vlámanie | ielaušanās |
| J127655 | der Tagesablauf | B1 | denný program | dienas kārtība |
| J108937 | vormittags | B1 | dopoludnia | priekšpusdienā |
| J717009 | die Erholung | B1 | Zotavení | atpūta |
| J464081 | die Zeile | B1 | riadok | rinda |
| J908811 | das Taschentuch | B1 | vreckovka • kabatlakats | kabatlakats |
| J121606 | begeistert | B1 | nadšený | sajūsmināts |
| J375881 | Medien | B1 | médiá | plašsaziņas līdzekļi |
| J401220 | sämtliche | B1 | všetky | visi |
| J654344 | die Erholung | B1 | zotavenie | atpūta |
| J776417 | violett | B1 | fialový | violets |
| J522327 | die Förderung | B1 | podpora | atbalsts |
| J131849 | der/die Studierende | B1 | študent | students |
| J875265 | der Strafzettel | B1 | pokuta | soda kvīts |
| J997492 | voraussichtlich | B1 | predpokladaný | paredzams |
| J546439 | befriedigend | B1 | uspokojivý | apmierinošs |
| J647520 | waagerecht | B1 | vodorovný | horizontāls |
| J966942 | die Zutaten | B1 | prísady | sastāvdaļas |
| J345136 | die Entlassung | B1 | prepustenie | atlaišana |
| J749686 | der Migrant | B1 | migrant | migrants |
| J178184 | die Jugendherberge | B1 | mládežnícka ubytovňa | jauniešu viesnīca |
| J614417 | beruflich | B1 | profesijný | profesionāls |
| J468347 | die Zahncreme | B1 | zubná pasta | zobu pasta |
| J478359 | der Bundespräsident | B1 | spolkový prezident | federālais prezidents |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J310882 | der Wohnsitz | B1 | trvalý pobyt | dzīvesvieta (deklarētā) |
| J923084 | ansprechen | B1 | osloviť | uzrunāt |
| J693996 | abwärts | B1 | nadol | lejup |
| J870226 | das Dessert | B1 | dezert | deserts |
| J536532 | die Steckdose | B1 | zásuvka | kontaktligzda |
| J931750 | die Zustimmung | B1 | súhlas | piekrišana |
| J724180 | die Fortbildung | B1 | ďalšie vzdelávanie | kvalifikācijas celšana |
| J267542 | hinweisen | B1 | upozorniť | norādīt |
| J562087 | ausländisch | B1 | zahraničný | ārzemju |
| J407947 | der Moderator | B1 | moderátor | vadītājs (raidījuma) |
| J414594 | die Halbpension | B1 | polpenzia | pusiepansija |
| J790393 | tagsüber | B1 | cez deň | dienā |
| J979046 | der Swimmingpool | B1 | bazén | peldbaseins |
| J976172 | vorne | B1 | vpredu | priekšā |
| J279707 | die Entscheidung | B1 | rozhodnutie | lēmums |
| J740910 | die Unterlagen | B1 | podklady | dokumenti |
| J935240 | die Mülltonne | B1 | smetná nádoba | atkritumu konteiners |
| J654300 | ausreichend | B1 | dostatočný | pietiekams |
| J959204 | sinnvoll | B1 | zmysluplný | jēgpilns |
| J676490 | zumindest | B1 | aspoň | vismaz |
| J225156 | operieren | B1 | operovať | operēt |
| J642363 | spätestens | B1 | najneskôr | vēlākais |
| J323615 | die Broschüre | B1 | brožúra | brošūra |
| J826940 | abmachen | B1 | dohodnúť sa | vienoties |
| J645685 | erkältet | B1 | prechladnutý | saaukstējies |
| J599958 | öfter | B1 | častejšie | biežāk |
| J848161 | der Betreuer | B1 | opatrovateľ | aprūpētājs |
| J651258 | der Kloß | B1 | knedľa | klimpa |
| J469619 | die Wolle | B1 | vlna | vilna |
| J452755 | die Umfrage | B1 | prieskum | aptauja |
| J685902 | einschließlich | B1 | vrátane | ieskaitot |
| J885516 | nirgendwo | B1 | nikde | nekur |
| J391490 | abheben | B1 | vybrať | izņemt (naudu) |
| J525523 | hinterher | B1 | potom | pēc tam |
| J501869 | das Souvenir | B1 | suvenír | suvenīrs |
| J394227 | die Müllabfuhr | B1 | odvoz odpadu | atkritumu izvešana |
| J120169 | das Cola | B1 | kola | kola |
| J541264 | die Fortsetzung | B1 | pokračovanie | turpinājums |
| J876556 | der Verlierer | B1 | porazený | zaudētājs |
| J827045 | das Mobiltelefon | B1 | mobilný telefón | mobilais tālrunis |
| J752993 | der Knödel | B1 | knedľa | klimpa |
| J120161 | zugänglich | B1 | prístupný | pieejams |
| J762580 | präsentieren | B1 | prezentovať | prezentēt |
| J865486 | die Theorie | B1 | teória | teorija |
| J583788 | der Fachmann | B1 | odborník | speciālists |
| J642292 | der Krankenwagen | B1 | sanitka | ātrā palīdzība |
| J870024 | das Müsli | B1 | müsli | musli |
| J981722 | inklusive | B1 | vrátane | ieskaitot |
| J904251 | digital | B1 | digitálny | digitāls |
| J857139 | die Erhöhung | B1 | zvýšenie | paaugstinājums |
| J479392 | das Hühnchen | B1 | kura | cālis |
| J169662 | der Profisportler | B1 | profesionálny športovec | profesionāls sportists |
| J498761 | der Ketschup | B1 | kečup | kečups |
| J835195 | Daten | B1 | údaje • dati | dati |
| J228801 | die Ausfahrt | B1 | výjazd | izbrauktuve |
| J664759 | alternativ | B1 | fialový | alternatīvs |
| J421370 | die Recherche | B1 | rešerš | izpēte |
| J562443 | der Radfahrer | B1 | cyklista | velosipēdists |
| J173348 | die Fachfrau | B1 | odborníčka | speciāliste |
| J839381 | ukrainisch | B1 | ukrajinský | ukraiņu |
| J542026 | jederzeit | B1 | kedykoľvek | jebkurā laikā |
| J207695 | die Forschung | B1 | výskum | pētniecība |
| J331363 | die Wunde | B1 | cez deň | brūce |
| J978504 | die Übersetzung | B1 | preklad | tulkojums |
| J444339 | die Präsentation | B1 | prezentácia | prezentācija |
| J942009 | die Reportage | B1 | reportáž | reportāža |
| J909420 | der Elefant | B1 | slon | zilonis |
| J977540 | das Golfspiel | B1 | hra golfu | golfa spēle |
| J302325 | die Zahlung | B1 | platba | maksājums |
| J789576 | der Pfleger | B1 | hore | kopējs |
| J823822 | der Wissenschaftler | B1 | vedec | zinātnieks |
| J905452 | die Arbeitsstelle | B1 | pracovné miesto | darbavieta |
| J829035 | das Haustier | B1 | domáce zviera | mājdzīvnieks |
| J878103 | mittags | B1 | na obed | pusdienlaikā |
| J503119 | der Respekt | B1 | rešpekt | cieņa |
| J599339 | die Distanz | B1 | vzdialenosť | attālums |
| J426139 | der Intensivkurs | B1 | intenzívny kurz | intensīvais kurss |
| J174255 | die Überzeugung | B1 | presvedčenie | pārliecība |
| J444487 | anschaffen | B1 | zaobstarať | iegādāties |
| J362508 | der Unternehmer | B1 | podnikateľ | uzņēmējs |
| J470433 | die Grafik | B1 | grafika | grafika |
| J427340 | die Realität | B1 | realita | realitāte |
| J948485 | die Vollzeit | B1 | plný úväzok | pilna slodze |
| J139604 | virtuell | B1 | virtuálny | virtuāls |
| J180254 | salzig | B1 | slaný | sāļš |
| J132516 | der Gehsteig | B1 | chodník | ietve |
| J115043 | stilistisch | B1 | štylistický | stilistisks |
| J925155 | das Buffet | B1 | terasa | bufete |
| J344738 | das Amt | B1 | úrad | iestāde |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J202165 | der Abdruck | B2 | odtlačok | nospiedums |
| J884336 | die Dankbarkeit | B2 | vďačnosť | pateicība |
| J198060 | der Teufel | B2 | diabol | velns |
| J947697 | physisch | B2 | fyzický | fizisks |
| J540947 | das Privileg | B2 | výsada | privilēģija |
| J285019 | der Farmer | B2 | farmár | fermeris |
| J108858 | hinlegen | B2 | položiť | nolikt |
| J146965 | der Kardinal | B2 | kardinál | kardināls |
| J204932 | die Enge | B2 | tesnosť | šaurība |
| J330515 | erstaunlich | B2 | úžasný | pārsteidzošs |
| J255754 | der Jeep | B2 | džíp | džips |
| J155664 | unsichtbar | B2 | neviditeľný | neredzams |
| J842418 | zur | B2 | k | uz (zu + der) |
| J571948 | der Dollar | B2 | dolár | dolārs |
| J584738 | erstmal | B2 | najprv | vispirms |
| J937946 | das Universum | B2 | vesmír | Visums |
| J909349 | heutzutage | B2 | v dnešnej dobe | mūsdienās |
| J368230 | kommunizieren | B2 | komunikovať | sazināties |
| J286603 | aufdecken | B2 | odhaliť | atklāt |
| J110991 | der Terrorist | B2 | terorista | terorists |
| J420411 | der Stopp | B2 | stop | stop |
| J249512 | der Coach | B2 | tréner | treneris |
| J137520 | das Visier | B2 | mieridlo | tēmeklis |
| J851747 | infizieren | B2 | nakaziť | inficēt |
| J882773 | der Chinese | B2 | Číňan | ķīnietis |
| J707196 | wimmern | B2 | kňučať | vaidēt |
| J733615 | der Standort | B2 | umiestnenie | atrašanās vieta |
| J665576 | aufsuchen | B2 | vyhľadať | apmeklēt |
| J242671 | die Kommode | B2 | komoda | kumode |
| J958638 | weltweit | B2 | celosvetovo • pasaulē | pasaulē |
| J328006 | die Flagge | B2 | vlajka | karogs |
| J470935 | simpel | B2 | jednoduchý | vienkāršs |
| J703184 | der Fang | B2 | úlovok | loms |
| J817102 | winzig | B2 | drobný | sīks |
| J970392 | auffinden | B2 | nájsť | atrast |
| J400606 | wegnehmen | B2 | vziať | atņemt |
| J331941 | verstorben | B2 | predviesť | miris |
| J627133 | die Zigarre | B2 | cigara | cigārs |
| J360111 | lutschen | B2 | cmúľať | sūkāt |
| J989088 | vorbeikommen | B2 | zastaviť sa | iegriezties |
| J444930 | die Kutsche | B2 | koč | kariete |
| J227168 | der Zaun | B2 | plot | žogs |
| J230970 | vorgehen | B2 | postupovať | rīkoties |
| J807325 | zusammenarbeiten | B2 | spolupracovať | sadarboties |
| J841341 | schmuggeln | B2 | pašovať | kontrabandēt |
| J875876 | der Prinz | B2 | princ • princis | princis |
| J959318 | der Zauberer | B2 | čarodejník | burvis |
| J413668 | vergeben | B2 | odpustiť | piedot |
| J853690 | die Wirklichkeit | B2 | skutočnosť | īstenība |
| J671376 | aufbewahren | B2 | uschovať | glabāt |
| J969139 | wegkommen | B2 | dostať sa preč | tikt prom |
| J822294 | das Mail | B2 | e-mail | e-pasts |
| J942125 | der Teddy | B2 | plyšový macko | rotaļu lācītis |
| J642780 | der Alkoholiker | B2 | alkoholik | alkoholiķis |
| J693582 | vorfahren | B2 | pristaviť | piebraukt |
| J476735 | die Strategie | B2 | stratégia | stratēģija |
| J899767 | erstklassig | B2 | prvotriedny | pirmklasīgs |
| J791443 | ausleihen | B2 | požičať si | aizņemties |
| J409291 | zehn | B2 | desať | desmit |
| J454302 | widerfahren | B2 | prihodiť sa | notikt (ar kādu) |
| J602433 | der Kommunist | B2 | viesť sa | komunists |
| J940419 | irisch | B2 | írsky | īru |
| J582799 | antik | B2 | antický | antīks |
| J468211 | staatlich | B2 | štátny | valsts |
| J259559 | der Ermittler | B2 | vyšetrovateľ | izmeklētājs |
| J395470 | der Zwerg | B2 | trpaslík | rūķis |
| J742557 | hinrichten | B2 | popraviť | sodīt ar nāvi |
| J554726 | schiefgehen | B2 | nevyjsť | neizdoties |
| J948909 | der Kater | B2 | kocúr | runcis |
| J245894 | bluffen | B2 | blafovať | blefot |
| J778525 | das Turnier | B2 | turnaj | turnīrs |
| J879755 | die Allianz | B2 | aliancia | alianse |
| J401991 | der Tempel | B2 | kyvadlová doprava | templis |
| J767792 | betteln | B2 | žobrať | ubagot |
| J413535 | neidisch | B2 | závistlivý | skaudīgs |
| J246624 | die Meile | B2 | míľa | jūdze |
| J231690 | scannen | B2 | skenovať | skenēt |
| J651815 | der Priester | B2 | kňaz | priesteris |
| J406773 | der Brite | B2 | Brit | brits |
| J958209 | das Outfit | B2 | oblečenie | tērps |
| J521596 | rausgehen | B2 | ísť von | iziet ārā |
| J478560 | das Angesicht | B2 | tvár | seja |
| J475842 | wiederkommen | B2 | vrátiť sa | atnākt atpakaļ |
| J913776 | der Herzog | B2 | vojvoda | hercogs |
| J717465 | das Anwesen | B2 | sídlo | muiža |
| J965892 | vorsprechen | B2 | ísť na konkurz | noklausīties (aktierim) |
| J199823 | hierbei | B2 | pritom | pie tam |
| J602786 | das Profil | B2 | profil | profils |
| J857101 | reichlich | B2 | hojný | bagātīgs |
| J427315 | weitermachen | B2 | pokračovať | turpināt |
| J272138 | der Teenager | B2 | tínedžer | pusaudzis |
| J714777 | der Dollar | B2 | lekcia | dolārs |
| J184552 | bewaffnen | B2 | ozbrojiť | apbruņot |
| J557100 | lesbisch | B2 | lesbický | lesbisks |
| J629526 | schnattern | B2 | štebotať | pļāpāt |
| J965740 | die Reichweite | B2 | dosah | sniedzamība |
| J152960 | segnen | B2 | žehnať | svētīt |
| J530598 | loswerden | B2 | zbaviť sa | tikt vaļā |
| J764767 | schwindlig | B2 | závratný • reibonīgs | reibonīgs |
| J422839 | herausfinden | B2 | zistiť | noskaidrot |
| J763017 | die Kreatur | B2 | tvor | radījums |
| J544872 | wonach | B2 | po čom | pēc kā |
| J510858 | psychisch | B2 | psychický | psihisks |
| J519396 | worauf | B2 | na čo | uz ko |
| J123276 | der Orden | B2 | rad | ordenis |
| J380556 | beeindruckt | B2 | ohromený | iespaidots |
| J538667 | aufgrund | B2 | kvôli | sakarā ar |
| J657466 | wovon | B2 | z čoho | no kā |
| J798715 | schnappen | B2 | chňapnúť | sagrābt |
| J200049 | profitieren | B2 | profitovať | gūt labumu |
| J970419 | nervig | B2 | otravný | kaitinošs |
| J781232 | auftauchen | B2 | objaviť sa | parādīties |
| J589274 | herbringen | B2 | priniesť sem | atnest šurp |
| J612671 | dran | B2 | na rade | klāt |
| J462197 | die Wut | B2 | hnev | niknums |
| J400032 | der Knall | B2 | tresk | blīkšķis |
| J909445 | der Marsch | B2 | pochod | maršs |
| J235668 | fies | B2 | zlý | nejauks |
| J710898 | untergehen | B2 | potopiť sa | nogrimt |
| J286955 | die Pest | B2 | mor | mēris |
| J303694 | ausnutzen | B2 | využiť | izmantot |
| J220979 | die Staffel | B2 | séria | sezona (seriāla) |
| J493851 | ahnen | B2 | tušiť | nojaust |
| J494913 | vorgeben | B2 | predstierať | izlikties |
| J224897 | bereithalten | B2 | mať pripravené | turēt gatavībā |
| J695965 | bedauerlich | B2 | poľutovaniahodný | nožēlojams |
| J438876 | abwischen | B2 | utrieť | noslaucīt |
| J389859 | die Auszeit | B2 | prestávka | pārtraukums |
| J283560 | das Pony | B2 | poník | ponijs |
| J864906 | bunkern | B2 | hromadiť | uzkrāt |
| J611691 | freigeben | B2 | uvoľniť | atbrīvot |
| J595358 | ausrasten | B2 | vybuchnúť | zaudēt savaldību |
| J563440 | weitergeben | B2 | odovzdať ďalej | nodot tālāk |
| J268470 | der Spinner | B2 | blázon | trakulis |
| J563696 | zusammenhalten | B2 | držať spolu | turēties kopā |
| J662226 | das Dynamit | B2 | dynamit | dinamīts |
| J434773 | wegschicken | B2 | poslať preč | aizsūtīt prom |
| J396079 | abgefahren | B2 | šialený | traks (sarunvalodā) |
| J374095 | die Folter | B2 | mučenie | spīdzināšana |
| J757750 | das Finale | B2 | finále | fināls |
| J434497 | unterliegen | B2 | podľahnúť | zaudēt |
| J172636 | der Drink | B2 | drink | dzēriens |
| J620949 | die Prinzessin | B2 | princezná | princese |
| J457874 | der Zauber | B2 | kúzlo | burvība |
| J556195 | der Sektor | B2 | sektor | sektors |
| J451589 | katholisch | B2 | katolícky | katolisks |
| J760897 | der Franzose | B2 | Francúz | francūzis |
| J810942 | der Vetter | B2 | bratranec | brālēns |
| J706497 | die Suche | B2 | hľadanie | meklēšana |
| J653165 | das Wrack | B2 | vrak | vraks |
| J395144 | der Informant | B2 | informátor | informators |
| J656737 | die Suite | B2 | apartmán | luksusnumurs |
| J652103 | japanisch | B2 | japonský | japāņu |
| J229336 | der Mandant | B2 | klient | klients (advokāta) |
| J566134 | biologisch | B2 | biologický | bioloģisks |
| J789560 | erschaffen | B2 | stvoriť | radīt |
| J278573 | anonym | B2 | anonymný | anonīms |
| J666857 | die Wanze | B2 | ploštica | blakts |
| J407726 | quasi | B2 | prakticky | tā teikt |
| J109775 | mitspielen | B2 | hrať sa s | spēlēt līdzi |
| J289241 | genetisch | B2 | genetický | ģenētisks |
| J578803 | einzigartig | B2 | jedinečný | unikāls |
| J285868 | evakuieren | B2 | evakuovať | evakuēt |
| J878374 | der Thron | B2 | trón | tronis |
| J593770 | hinsetzen | B2 | sadnúť si | apsēsties |
| J195995 | einbauen | B2 | zabudovať • iebūvēt | iebūvēt |
| J910036 | eingreifen | B2 | zasiahnuť | iejaukties |
| J889672 | einbringen | B2 | kúzlo | ienest |
| J675652 | sacht | B2 | jemne | viegli |
| J728066 | der Zugriff | B2 | prístup | piekļuve |
| J157041 | womit | B2 | čím | ar ko |
| J881277 | derzeit | B2 | v súčasnosti | pašlaik |
| J343184 | abschneiden | B2 | odrezať | nogriezt |
| J186305 | weggehen | B2 | odísť | aiziet |
| J956168 | hinterlassen | B2 | zanechať | atstāt |
| J179125 | wund | B2 | odretý | ievainots |
| J947819 | ruinieren | B2 | zruinovať | sabojāt |
| J847993 | umlegen | B2 | preložiť | nolikt (citādi) |
| J939735 | verfluchen | B2 | prekliať | nolādēt |
| J605751 | der Albtraum | B2 | nočná mora | murgs |
| J637631 | sexuell | B2 | sexuálny | seksuāls |
| J261900 | der Pirat | B2 | pirát | pirāts |
| J912166 | ausstehen | B2 | zniesť | ciest |
| J669305 | der Hintern | B2 | zadok | dibens |
| J868585 | weswegen | B2 | prečo | kāpēc |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J357556 | der Mythos | B2 | mýtus | mīts |
| J613824 | ducken | B2 | prikrčiť sa | pieliekties |
| J619335 | der Bischof | B2 | biskup | bīskaps |
| J434546 | naiv | B2 | naivný | naivs |
| J279153 | das Echo | B2 | ozvena | atbalss |
| J653180 | das Medium | B2 | médium | medijs |
| J673410 | der Clown | B2 | klaun | klauns |
| J255783 | wovor | B2 | čoho | no kā |
| J814256 | der Sultan | B2 | sultán | sultāns |
| J315604 | wiederhaben | B2 | dostať späť | dabūt atpakaļ |
| J940312 | der Graf | B2 | gróf | grāfs |
| J504147 | anfahren | B2 | zraziť | uzbraukt |
| J751683 | der Flieger | B2 | lietadlo | lidmašīna |
| J660277 | pur | B2 | čistý | tīrs |
| J145969 | der Roboter | B2 | robot | robots |
| J414527 | beinhalten | B2 | obsahovať | ietvert |
| J516055 | der Henker | B2 | kat | bende |
| J145417 | rummachen | B2 | maznať sa | skūpstīties |
| J940403 | verhungern | B2 | umrieť od hladu | nomirt badā |
| J225257 | ausliefern | B2 | vydať | izdot |
| J756181 | der Wal | B2 | veľryba | valis |
| J414363 | besoffen | B2 | opitý | piedzēries |
| J606443 | vorwerfen | B2 | vyčítať | pārmest |
| J837924 | hochgehen | B2 | vybuchnúť | uzsprāgt |
| J785837 | hinkriegen | B2 | zvládnuť | padarīt |
| J294326 | der Zentimeter | B2 | centimeter | centimetrs |
| J401202 | reinziehen | B2 | vtiahnuť | ievilkt |
| J845389 | hierhin | B2 | sem | šurp |
| J638722 | aktivieren | B2 | aktivovať | aktivizēt |
| J433881 | der Pudel | B2 | pudel | pūdelis |
| J728493 | russisch | B2 | ruský | krievu |
| J639945 | der Liebhaber | B2 | milenec | mīlētājs |
| J711910 | die Frequenz | B2 | frekvencia | frekvence |
| J645389 | der Knast | B2 | basa | cietums |
| J972751 | inspirieren | B2 | inšpirovať | iedvesmot |
| J909294 | irgendjemand | B2 | niekto | kāds |
| J471823 | der Boss | B2 | šéf | boss |
| J187024 | das Timing | B2 | načasovanie | laika izvēle |
| J831747 | der Assistent | B2 | asistent | asistents |
| J540899 | der Klient | B2 | klient | klients |
| J308074 | hiermit | B2 | týmto | ar šo |
| J163235 | hinfahren | B2 | Jet tam | aizbraukt turp |
| J254033 | abhauen | B2 | zmiznúť | aizlaisties |
| J672589 | verwunden | B2 | zraniť | ievainot |
| J476756 | der Look | B2 | vzhľad | izskats |
| J720514 | der Gouverneur | B2 | guvernér | gubernators |
| J323536 | medizinisch | B2 | lekársky | medicīnisks |
| J897551 | der Pudel | B2 | pudel • pūdelis | pūdelis |
| J355127 | der Prinz | B2 | princ | princis |
| J466306 | die Info | B2 | info | informācija |
| J602436 | wundervoll | B2 | nádherný | brīnišķīgs |
| J168522 | moralisch | B2 | morálny | morāls |
| J372851 | entgehen | B2 | uniknúť | izvairīties |
| J308819 | beeindruckend | B2 | pôsobivý | iespaidīgs |
| J955816 | hierherkommen | B2 | prísť sem | atnākt šurp |
| J266557 | der Abgeordneter | B2 | poslanec | deputāts |
| J636976 | der Transporter | B2 | drsný | furgons |
| J837050 | der Tiger | B2 | tiger | tīģeris |
| J154514 | der Impuls | B2 | podnet | impulss |
| J267232 | der Knecht | B2 | paholok | kalps |
| J946483 | der Euro | B2 | euro | eiro |
| J557978 | der Abschaum | B2 | spodina | padibenes |
| J369568 | hilfreich | B2 | užitočný | noderīgs |
| J561230 | der Produzent | B2 | producent | producents |
| J512692 | der Samurai | B2 | samuraj | samurajs |
| J563371 | stellvertretend | B2 | zastupujúci | vietnieka |
| J381912 | anheuern | B2 | najať | nolīgt |
| J272134 | der Herzinfarkt | B2 | infarkt | infarkts |
| J138031 | hinbringen | B2 | doniesť | aiznest |
| J369171 | runterkommen | B2 | zísť dolu | nokāpt lejā |
| J914985 | piepen | B2 | pípať | pīkstēt |
| J768788 | der Butler | B2 | komorník | sulainis |
| J650790 | dahinter | B2 | za tým | aiz tā |
| J947188 | einmalig | B2 | jedinečný | vienreizējs |
| J482068 | kreischen | B2 | vrieskať | spiegt |
| J275075 | der Therapeut | B2 | terapeut | terapeits |
| J644668 | charmant | B2 | očarujúci | burvīgs |
| J727862 | der Generator | B2 | generátor | ģenerators |
| J395424 | rumlaufen | B2 | pobehovať | staigāt apkārt |
| J266741 | ihretwegen | B2 | kvôli nej | viņas dēļ |
| J527545 | der Rebell | B2 | rebel | dumpinieks |
| J210545 | apropos | B2 | mimochodom | starp citu |
| J569792 | klarmachen | B2 | objasniť | izskaidrot |
| J332817 | reinkommen | B2 | vojsť | ienākt |
| J918174 | antreten | B2 | nastúpiť | stāties (amatā) |
| J506627 | die Uhrzeit | B2 | čas | pulksteņa laiks |
| J457591 | der Prophet | B2 | prorok | pravietis |
| J591353 | auffinden | B2 | nájsť • atrast | atrast |
| J893610 | doof | B2 | hlúpy | stulbs |
| J973149 | der Krieger | B2 | bojovník | karotājs |
| J783668 | woraus | B2 | z čoho | no kā |
| J724873 | ablaufen | B2 | prebiehať | noritēt |
| J678073 | weglaufen | B2 | utiecť | aizbēgt |
| J921362 | unfassbar | B2 | neuveriteľný | neaptverams |
| J774115 | der Baron | B2 | barón | barons |
| J372435 | der Cowboy | B2 | kovboj | kovbojs |
| J837248 | der Wurm | B2 | červ | tārps |
| J472086 | technisch | B2 | technický | tehnisks |
| J928034 | das Experiment | B2 | experiment | eksperiments |
| J462202 | der Baseball | B2 | bejzbal | beisbols |
| J934751 | die Website | B2 | webová stránka | tīmekļa vietne |
| J342539 | diesmal | B2 | tentoraz | šoreiz |
| J767488 | die Halluzination | B2 | halucinácia | halucinācija |
| J377909 | anstatt | B2 | namiesto | tā vietā |
| J651899 | die Ewigkeit | B2 | večnosť | mūžība |
| J812214 | schnallen | B2 | pochopiť | saprast (sarunvalodā) |
| J905319 | bewusstlos | B2 | v bezvedomí | bezsamaņā |
| J575190 | zerrissen | B2 | roztrhaný | saplēsts |
| J853216 | pusten | B2 | fúkať | pūst |
| J230611 | der Komplize | B2 | spolupáchateľ | līdzdalībnieks |
| J594298 | erstatten | B2 | preplatiť | atlīdzināt |
| J151609 | die Abreise | B2 | odchod | aizbraukšana |
| J612099 | erstechen | B2 | ubodať | nodurt |
| J135948 | herrje | B2 | ježišmária | ak vai |
| J341315 | die Crew | B2 | posádka | apkalpe |
| J524940 | eiskalt | B2 | ľadový | ledusauksts |
| J932657 | das Attentat | B2 | atentát | atentāts |
| J500456 | vorbeischauen | B2 | zastaviť sa | ienākt ciemos |
| J774336 | bedrohlich | B2 | hrozivý | draudīgs |
| J971594 | das Motto | B2 | heslo | devīze |
| J661431 | der Kaiser | B2 | cisár | ķeizars |
| J394504 | nochmal | B2 | ešte raz • vēlreiz | vēlreiz |
| J230992 | nochmal | B2 | ešte raz | vēlreiz |
| J412786 | der Champion | B2 | šampión | čempions |
| J844718 | wegwerfen | B2 | vyhodiť | izmest |
| J202908 | worauf | B2 | fyzický | uz ko |
| J882324 | erneut | B2 | znova | atkal |
| J320071 | nachsehen | B2 | pozrieť sa | pārbaudīt |
| J172529 | der Sensor | B2 | senzor | sensors |
| J192837 | heikel | B2 | chúlostivý | delikāts |
| J747710 | die Ranch | B2 | ranč | rančo |
| J528599 | identisch | B2 | totožný | identisks |
| J953572 | flirten | B2 | flirtovať | flirtēt |
| J398816 | die Division | B2 | divízia | divīzija |
| J622057 | sicherstellen | B2 | zabezpečiť | nodrošināt |
| J532948 | die Rakete | B2 | raketa | raķete |
| J811600 | verfehlen | B2 | minúť | netrāpīt |
| J824815 | der Ranger | B2 | strážca | mežsargs |
| J398143 | der Anfall | B2 | záchvat | lēkme |
| J101917 | auftreiben | B2 | zohnať | sadabūt |
| J389724 | antun | B2 | urobiť | nodarīt |
| J563364 | massiv | B2 | masívny | masīvs |
| J282364 | die Nachbarschaft | B2 | susedstvo | apkaime |
| J511572 | egoistisch | B2 | sebecký | egoistisks |
| J566392 | rauskriegen | B2 | vypátrať | izdibināt |
| J127346 | das Tagebuch | B2 | denník | dienasgrāmata |
| J371786 | kooperieren | B2 | spolupracovať | sadarboties |
| J775680 | die Bestie | B2 | beštia | zvērs |
| J881550 | der Wolf | B2 | vlk | vilks |
| J800156 | ducken | B2 | Přikrčit se | pieliekties |
| J542564 | ergehen | B2 | viesť sa | klāties |
| J577012 | die Depression | B2 | depresia | depresija |
| J519041 | ihretwegen | B2 | Kvůli ní | viņas dēļ |
| J920784 | ausdenken | B2 | vymyslieť | izdomāt |
| J387776 | das Archiv | B2 | archív | arhīvs |
| J109069 | recherchieren | B2 | pátrať | pētīt |
| J326818 | verloren | B2 | stratený | pazudis |
| J208475 | plagen | B2 | trápiť | mocīt |
| J845269 | beichten | B2 | spovedať sa | izsūdzēt grēkus |
| J864695 | professionell | B2 | profesionálny | profesionāls |
| J414549 | der Jude | B2 | Žid | ebrejs |
| J192322 | die Fee | B2 | víla | feja |
| J760121 | gigantisch | B2 | gigantický | gigantisks |
| J226691 | aushalten | B2 | vydržať | izturēt |
| J849110 | der Senator | B2 | senátor | senators |
| J685463 | drunter | B2 | pod tým | apakšā |
| J259216 | dramatisch | B2 | dramatický | dramatisks |
| J122711 | beeindrucken | B2 | zapôsobiť | atstāt iespaidu |
| J453521 | das Motiv | B2 | motív | motīvs |
| J868115 | das Ego | B2 | ego | ego |
| J397331 | der Angreifer | B2 | útočník | uzbrucējs |
| J421382 | West | B2 | západ | rietumi |
| J499326 | irgendetwas | B2 | niečo | kaut kas |
| J123452 | die Ehrlichkeit | B2 | čestnosť | godīgums |
| J289161 | das Autogramm | B2 | autogram | autogrāfs |
| J255885 | kichern | B2 | chichotať sa | ķiķināt |
| J714567 | wund | B2 | odretý • ievainots | ievainots |
| J486774 | festnehmen | B2 | zatknúť | aizturēt |
| J703942 | die Unschuld | B2 | nevinnosť | nevainība |
| J423022 | stundenlang | B2 | celé hodiny | stundām ilgi |
| J304355 | die Parade | B2 | prehliadka | parāde |
| J525589 | zukommen | B2 | blížiť sa | tuvoties |
| J637869 | der Zwang | B2 | nátlak | piespiešana |
| J592430 | die Patrouille | B2 | hliadka | patruļa |
| J573186 | das Gebiss | B2 | chrup | zobi |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J660713 | der Berliner | B2 | Berlínčan | berlīnietis |
| J761857 | zerbrechen | B2 | rozbiť sa | saplīst |
| J126406 | die Trompete | B2 | trúbka | trompete |
| J928162 | die Wende | B2 | obrat | pagrieziens |
| J342135 | der Hai | B2 | žralok | haizivs |
| J493700 | durchstehen | B2 | bazén | izturēt |
| J308282 | der Ritter | B2 | rytier | bruņinieks |
| J839220 | der Scherz | B2 | žart | joks |
| J845062 | quietschen | B2 | vŕzgať | čīkstēt |
| J309761 | der Kumpel | B2 | kamarát | draugs |
| J378270 | drauf | B2 | navrchu | virsū |
| J258010 | der Wal | B2 | Velryba | valis |
| J996000 | definieren | B2 | definovať | definēt |
| J757594 | weiterleben | B2 | žiť ďalej | dzīvot tālāk |
| J530643 | der Gestank | B2 | smrad | smirdoņa |
| J621938 | christlich | B2 | kresťanský | kristīgs |
| J875854 | der Sumpf | B2 | močiar | purvs |
| J475433 | wobei | B2 | pričom | pie kam |
| J357434 | der Donut | B2 | šiška | virtulis |
| J587731 | der General | B2 | generál | ģenerālis |
| J864223 | der Herrscher | B2 | vládca | valdnieks |
| J398970 | der/das Kilo | B2 | kilo | kilograms |
| J473128 | schwedisch | B2 | švédsky | zviedru |
| J956073 | das Monster | B2 | monštrum | briesmonis |
| J398689 | amerikanisch | B2 | americký | amerikāņu |
| J385080 | absehen | B2 | predvídať | paredzēt |
| J424592 | auslassen | B2 | vynechať | izlaist |
| J852985 | hinweg | B2 | cez | pāri |
| J542533 | der Anblick | B2 | pohľad | skats |
| J639581 | der Trank | B2 | elixír | dzēriens |
| J820682 | hoffnungslos | B2 | beznádejný | bezcerīgs |
| J693703 | registrieren | B2 | registrovať | reģistrēt |
| J539625 | heulen | B2 | plakať | raudāt |
| J586909 | kassieren | B2 | inkasovať | iekasēt |
| J207091 | soweit | B2 | pokiaľ | ciktāl |
| J402255 | die Bande | B2 | banda | banda |
| J788446 | der Nachtisch | B2 | dezert | deserts |
| J468324 | die Einsamkeit | B2 | samota | vientulība |
| J242440 | die Heiligkeit | B2 | svätosť | svētums |
| J636529 | woran | B2 | na čom | pie kā |
| J584749 | anderthalb | B2 | jeden a pol | pusotra |
| J483700 | der Diener | B2 | sluha | kalps |
| J555189 | elektronisch | B2 | elektronický | elektronisks |
| J601109 | vertreiben | B2 | vyhnať | padzīt |
| J660147 | das Schicksal | B2 | osud | liktenis |
| J573274 | die Phase | B2 | fáza | fāze |
| J215140 | durchsuchen | B2 | prehľadať | pārmeklēt |
| J979261 | durchziehen | B2 | dotiahnuť | novest līdz galam |
| J213746 | adoptieren | B2 | adoptovať | adoptēt |
| J458489 | klappern | B2 | klepotať | klabēt |
| J311919 | der Freak | B2 | podivín | dīvainis |
| J370995 | besagen | B2 | znamenať | nozīmēt |
| J905762 | die Drohne | B2 | dron | drons |
| J962359 | offenbaren | B2 | odhaliť | atklāt |
| J317595 | die Schenke | B2 | krčma | krogs |
| J441629 | das Zeug | B2 | veci | lietas |
| J956340 | logisch | B2 | logický | loģisks |
| J636253 | die Legende | B2 | legenda | leģenda |
| J434708 | lausig | B2 | mizerný | nožēlojams |
| J455135 | benommen | B2 | omámený | apdullis |
| J514260 | reingehen | B2 | ísť dnu | ieiet iekšā |
| J801797 | primitiv | B2 | primitívny | primitīvs |
| J643642 | auffangen | B2 | zachytiť | noķert |
| J915302 | anfassen | B2 | dotknúť sa | pieskarties |
| J747753 | der/das Safe | B2 | trezor | seifs |
| J952532 | der Zwerg | B2 | trpaslík • rūķis | rūķis |
| J488466 | zart | B2 | jemný | maigs |
| J144537 | durchdrehen | B2 | zblázniť sa | zaudēt savaldību |
| J896764 | die Karre | B2 | kraksňa | vecs auto |
| J514016 | die Liga | B2 | liga | līga |
| J345568 | sichergehen | B2 | uistiť sa | pārliecināties |
| J931554 | der Amerikaner | B2 | Američan | amerikānis |
| J204346 | engagieren | B2 | angažovať | angažēt |
| J708752 | voreilig | B2 | unáhlený | pārsteidzīgs |
| J417649 | misstrauisch | B2 | nedôverčivý | neuzticīgs |
| J128072 | der Eindringling | B2 | prehľadať | iebrucējs |
| J682053 | die Sirene | B2 | siréna | sirēna |
| J400323 | liebevoll | B2 | láskavý | mīlošs |
| J961710 | der Segen | B2 | požehnanie | svētība |
| J141656 | hinsehen | B2 | pozrieť sa | paskatīties |
| J475131 | verziehen | B2 | skriviť | saviebt (seju) |
| J765556 | spendieren | B2 | zaplatiť | izmaksāt |
| J665236 | magisch | B2 | magický | maģisks |
| J996246 | umbringen | B2 | zabiť | nogalināt |
| J474744 | der/das Level | B2 | úroveň | līmenis |
| J742048 | besorgt | B2 | ustarostený | norūpējies |
| J899824 | ticken | B2 | tikať | tikšķēt |
| J444391 | ausrechnen | B2 | vypočítať | aprēķināt |
| J715734 | pervers | B2 | perverzný | perverss |
| J699457 | spirituell | B2 | duchovný | garīgs |
| J392388 | der Chauffeur | B2 | šofér | šoferis |
| J680910 | die Mutti | B2 | mamička | mammīte |
| J305653 | die Zivilisation | B2 | civilizácia | civilizācija |
| J677051 | definitiv | B2 | definitívne | noteikti |
| J565326 | der Psychiater | B2 | psychiater | psihiatrs |
| J443682 | zuschlagen | B2 | udrieť | iesist |
| J615958 | der Italiener | B2 | Talian | itālis |
| J449825 | mies | B2 | mizerný | slikts |
| J968191 | der Raub | B2 | lúpež | laupīšana |
| J867205 | keineswegs | B2 | vôbec nie | nekādā ziņā |
| J985797 | die Munition | B2 | munícia | munīcija |
| J310250 | der Jet | B2 | tryskáč | reaktīvā lidmašīna |
| J828415 | verflucht | B2 | prekliaty | nolādēts |
| J102010 | die Funktion | B2 | funkcia | funkcija |
| J782047 | wissenschaftlich | B2 | vedecký | zinātnisks |
| J300820 | rammen | B2 | naraziť | ietriekties |
| J279867 | wiedererkennen | B2 | spoznať | atpazīt |
| J977020 | verstorben | B2 | zosnulý | miris |
| J456255 | das Exemplar | B2 | exemplár | eksemplārs |
| J436730 | der Tower | B2 | riadiaca veža | vadības tornis |
| J649747 | runter | B2 | dolu | lejā |
| J393952 | der Eindringling | B2 | votrelec | iebrucējs |
| J341902 | entschieden | B2 | rozhodný | apņēmīgs |
| J223196 | reinkommen | B2 | vojsť • ienākt | ienākt |
| J692476 | auflegen | B2 | zložiť | nolikt klausuli |
| J428475 | chinesisch | B2 | čínsky | ķīniešu |
| J831306 | der Herrgott | B2 | Pánboh | Dievs Kungs |
| J937850 | die Galaxie | B2 | galaxia | galaktika |
| J792839 | provozieren | B2 | provokovať | provocēt |
| J263739 | die Zeremonie | B2 | obrad | ceremonija |
| J888209 | aufsetzen | B2 | nasadiť | uzlikt |
| J173605 | vergraben | B2 | zakopať | aprakt |
| J353672 | der Araber | B2 | Arab | arābs |
| J928758 | der Karton | B2 | kartón | kartona kaste |
| J442870 | armselig | B2 | úbohý | nožēlojams |
| J127423 | verschaffen | B2 | zaobstarať | sagādāt |
| J715462 | mitbekommen | B2 | postrehnúť | uztvert |
| J345343 | klauen | B2 | ukradnúť | zagt |
| J989474 | der Ausbruch | B2 | útek | izlaušanās |
| J957606 | woanders | B2 | inde | kaut kur citur |
| J216405 | letztendlich | B2 | nakoniec | galu galā |
| J460975 | entfernt | B2 | vzdialený | attāls |
| J942687 | eklig | B2 | nechutný | pretīgs |
| J422105 | der Papa | B2 | otec | tētis |
| J454659 | aua | B2 | au | ai |
| J149791 | der Premierminister | B2 | premiér | premjerministrs |
| J156102 | die Option | B2 | možnosť | iespēja |
| J785553 | angucken | B2 | pozrieť si | apskatīt |
| J895459 | hegen | B2 | chovať | lolot |
| J279941 | weitergeben | B2 | experiment | nodot tālāk |
| J975678 | die Wurzel | B2 | koreň | sakne |
| J942567 | aufwecken | B2 | zobudiť | pamodināt |
| J892201 | ermorden | B2 | zavraždiť | noslepkavot |
| J273953 | soweit | B2 | diabol | ciktāl |
| J238936 | vereinen | B2 | zjednotiť | apvienot |
| J999149 | das Anzeichen | B2 | známka | pazīme |
| J517451 | der Whisky | B2 | whisky | viskijs |
| J969340 | nee | B2 | nie | nē |
| J985775 | weltweit | B2 | celosvetovo | pasaulē |
| J297044 | klammern | B2 | držať sa | pieķerties |
| J845323 | der Diamant | B2 | diamant | dimants |
| J683042 | rausholen | B2 | vytiahnuť | izvilkt ārā |
| J486176 | jedermann | B2 | každý | ikviens |
| J664261 | das Schwert | B2 | meč | zobens |
| J254580 | kontaktieren | B2 | kontaktovať | sazināties |
| J694835 | die Predigt | B2 | kázeň | sprediķis |
| J362090 | der Spion | B2 | špión | spiegs |
| J983766 | offensichtlich | B2 | zjavne | acīmredzami |
| J263966 | der Highway | B2 | diaľnica | šoseja |
| J115745 | der/das Shuttle | B2 | kyvadlová doprava | maršruta transports |
| J341344 | der Applaus | B2 | potlesk | aplausi |
| J893143 | entspannen | B2 | uvoľniť sa | atslābināties |
| J930716 | das Kompliment | B2 | kompliment | kompliments |
| J155345 | die Geisel | B2 | rukojemník | ķīlnieks |
| J876889 | eigenartig | B2 | zvláštny | savāds |
| J157799 | der Abzug | B2 | zrážka | atvilkšana |
| J675141 | hierbleiben | B2 | zostať tu | palikt šeit |
| J287196 | das Geschrei | B2 | krik | kliegšana |
| J503912 | exzellent | B2 | vynikajúci | izcils |
| J968980 | immerhin | B2 | predsa len | tomēr |
| J950683 | schubsen | B2 | strčiť | pagrūst |
| J272060 | sehnen | B2 | túžiť | ilgoties |
| J297999 | der Freak | B2 | podivín • dīvainis | dīvainis |
| J663506 | die Villa | B2 | vila | villa |
| J403183 | ausnutzen | B2 | škvrna | izmantot |
| J680919 | der Yankee | B2 | jenky | jenkijs |
| J633240 | der/das Alien | B2 | mimozemšťan | citplanētietis |
| J628265 | die Dimension | B2 | rozmer | dimensija |
| J227833 | die Kombination | B2 | kombinácia | kombinācija |
| J785131 | die Magd | B2 | slúžka | kalpone |
| J512047 | die Perspektive | B2 | perspektíva | perspektīva |
| J943008 | der Fluch | B2 | kliatba | lāsts |
| J989312 | arabisch | B2 | arabský | arābu |
| J338739 | die Story | B2 | príbeh | stāsts |
| J310953 | ausfindig | B2 | paholok | atrodams (ausfindig machen) |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J208613 | der Pool | B2 | bazén | baseins |
| J191048 | pennen | B2 | spať | gulēt (sarunvalodā) |
| J439176 | nachkommen | B2 | prísť neskôr | nākt pakaļ |
| J928489 | flippen | B2 | hodiť si mincou | uzsist (monētu) |
| J703464 | verdecken | B2 | zakryť | aizsegt |
| J717707 | die Heirat | B2 | sobáš | laulības |
| J358965 | wiedergutmachen | B2 | napraviť | izlabot |
| J601955 | der Krach | B2 | hluk | troksnis |
| J488347 | der Gewinner | B2 | víťaz | uzvarētājs |
| J256452 | die Version | B2 | verzia | versija |
| J605702 | offenbaren | B2 | odhaliť • atklāt | atklāt |
| J504227 | wiederkommen | B2 | Vrátit se | atnākt atpakaļ |
| J539909 | fertigmachen | B2 | dokončiť | pabeigt |
| J724569 | das Segel | B2 | plachta | bura |
| J291941 | dreckig | B2 | špinavý | netīrs |
| J861100 | irgend | B2 | nejaký | kaut |
| J186769 | das Nickerchen | B2 | zdriemnutie | snauda |
| J306927 | das Ross | B2 | kôň | zirgs |
| J288177 | der Knabe | B2 | chlapec | zēns |
| J782224 | andermal | B2 | inokedy | citreiz |
| J313680 | auffliegen | B2 | prasknúť | tikt atklātam |
| J409530 | britisch | B2 | britský | britu |
| J331721 | davonlaufen | B2 | utiecť | aizbēgt |
| J385016 | das Casino | B2 | kasíno | kazino |
| J682769 | der Besitz | B2 | majetok | īpašums |
| J870547 | weiterhin | B2 | naďalej | arī turpmāk |
| J215260 | die Melodie | B2 | melódia | melodija |
| J656999 | ausflippen | B2 | vyšiliť | zaudēt savaldību |
| J949480 | der Kram | B2 | haraburdie | krāmi |
| J585902 | reinlegen | B2 | napáliť | piemānīt |
| J326936 | das Halloween | B2 | Halloween | Helovīns |
| J366849 | riskant | B2 | riskantný | riskants |
| J260886 | der Football | B2 | americký futbal | amerikāņu futbols |
| J350173 | der Anhang | B2 | príloha | pielikums |
| J506414 | igitt | B2 | fuj | fui |
| J138278 | ernennen | B2 | vymenovať | iecelt |
| J598432 | ansetzen | B2 | stanoviť | noteikt (laiku) |
| J154304 | ausbrechen | B2 | utiecť | izbēgt |
| J857353 | anspannen | B2 | napnúť | sasprindzināt |
| J558170 | das Pfund | B2 | libra | mārciņa |
| J582523 | involvieren | B2 | zapojiť | iesaistīt |
| J454908 | der Reiz | B2 | pôvab | pievilcība |
| J461907 | taugen | B2 | hodiť sa | derēt |
| J856442 | beschneiden | B2 | prerezať | apgriezt |
| J206738 | englisch | B2 | anglický | angļu |
| J445302 | infrage | B2 | do úvahy | apšaubāms |
| J472202 | klassisch | B2 | klasický | klasisks |
| J320946 | mexikanisch | B2 | mexický | meksikāņu |
| J471433 | der Bandit | B2 | bandita | bandīts |
| J765028 | der Astronaut | B2 | astronaut | astronauts |
| J977611 | aufbauen | B2 | vybudovať | uzbūvēt |
| J430041 | fernhalten | B2 | držať ďalej | turēt pa gabalu |
| J881625 | der Kommandant | B2 | veliteľ | komandieris |
| J659809 | der Kommunist | B2 | komunista | komunists |
| J178306 | pinkeln | B2 | cikať | čurāt |
| J566802 | das Set | B2 | súprava | komplekts |
| J768656 | die Korrektur | B2 | oprava | labojums |
| J946011 | das Kokain | B2 | kokaín | kokaīns |
| J806451 | die Logik | B2 | logika | loģika |
| J226773 | futtern | B2 | papať | ēst (sarunvalodā) |
| J268547 | der Riese | B2 | obor | milzis |
| J165793 | talentiert | B2 | talentovaný | talantīgs |
| J364993 | der Wahnsinn | B2 | šialenstvo | neprāts |
| J869398 | der Revolver | B2 | revolver | revolveris |
| J366227 | der Zivilist | B2 | civilista | civiliedzīvotājs |
| J750603 | der Transporter | B2 | dodávka | furgons |
| J545436 | losgehen | B2 | začať | sākties |
| J148863 | ausfindig | B2 | vypátrať | atrodams (ausfindig machen) |
| J179931 | der Junior | B2 | junior | juniors |
| J757887 | krass | B2 | drsný | krass |
| J349286 | loslegen | B2 | pustiť sa do toho | ķerties klāt |
| J313468 | verdorben | B2 | pokazený | sabojāts |
| J555207 | vornehm | B2 | vznešený | cēls |
| J446576 | die Emotion | B2 | emócia | emocija |
| J436083 | einfangen | B2 | chytiť | noķert |
| J259127 | flehen | B2 | prosiť | lūgties |
| J901272 | programmieren | B2 | programovať | programmēt |
| J999216 | die Autopsie | B2 | pitva | autopsija |
| J177640 | die Sicht | B2 | viditeľnosť | redzamība |
| J767793 | komplex | B2 | zložitý | komplekss |
| J989977 | der Altar | B2 | oltár | altāris |
| J243529 | bemerkenswert | B2 | pozoruhodný | ievērojams |
| J747692 | der Bock | B2 | cap | āzis |
| J348298 | der Schurke | B2 | zloduch | nelietis |
| J574766 | das Budget | B2 | rozpočet | budžets |
| J244638 | rauskommen | B2 | vyjsť | iznākt ārā |
| J988746 | aufteilen | B2 | rozdeliť | sadalīt |
| J331214 | zurecht | B2 | právom | pareizi |
| J544445 | der Bursche | B2 | mládenec | puisis |
| J883087 | der Aufstand | B2 | povstanie | sacelšanās |
| J532123 | die Formel | B2 | vzorec | formula |
| J222647 | der Dolch | B2 | dýka | duncis |
| J859256 | das Koma | B2 | kóma | koma |
| J685182 | der Single | B2 | slobodný | neprecēts cilvēks |
| J566745 | der Helikopter | B2 | vrtuľník | helikopters |
| J206993 | wehren | B2 | brániť sa | aizstāvēties |
| J106852 | verbannen | B2 | vyhostiť | izraidīt |
| J497064 | die Medaille | B2 | medaila | medaļa |
| J323986 | einbauen | B2 | zabudovať | iebūvēt |
| J633483 | wozu | B2 | načo | kam |
| J485349 | die Lektion | B2 | lekcia | mācība |
| J777343 | der Kurier | B2 | kuriér | kurjers |
| J709632 | die Ressource | B2 | zdroj | resurss |
| J790689 | zuliebe | B2 | kvôli | kāda labad |
| J199465 | beim | B2 | pri | pie (bei + dem) |
| J515896 | der Feigling | B2 | zbabelec | gļēvulis |
| J610456 | das Biest | B2 | beštia | zvērs |
| J796163 | hopp | B2 | po čom | hop |
| J908055 | der Psychopath | B2 | psychopat | psihopāts |
| J928916 | die Chemikalie | B2 | chemikália | ķīmiska viela |
| J166299 | wollen | B2 | chcieť | gribēt |
| J876407 | ungern | B2 | nerád | negribīgi |
| J654810 | die Episode | B2 | epizóda | sērija |
| J294935 | geheimnisvoll | B2 | tajomný | noslēpumains |
| J403492 | psychologisch | B2 | psychologický | psiholoģisks |
| J951479 | vorerst | B2 | zatiaľ | pagaidām |
| J825200 | das Turnier | B2 | turnaj • turnīrs | turnīrs |
| J567385 | der Kommissar | B2 | komisár | komisārs |
| J476633 | spanisch | B2 | španielsky | spāņu |
| J217676 | der Deal | B2 | dohoda | darījums |
| J846673 | zueinander | B2 | k sebe | vienam pret otru |
| J638553 | griechisch | B2 | grécky | grieķu |
| J832409 | die Zelle | B2 | cela | kamera |
| J360675 | irgendwer | B2 | niekto | kāds |
| J847154 | das Quartier | B2 | ubytovanie | mītne |
| J377579 | die Veranda | B2 | veranda | veranda |
| J867290 | aufbringen | B2 | zohnať | sagādāt |
| J900896 | zusammenbrechen | B2 | zrútiť sa | sabrukt |
| J453654 | einbringen | B2 | vyniesť | ienest |
| J274519 | der Schuft | B2 | darebák | nelietis |
| J878193 | ausprobieren | B2 | vyskúšať | izmēģināt |
| J462457 | betreten | B2 | vstúpiť | ieiet |
| J226243 | die Witwe | B2 | vdova | atraitne |
| J880123 | leidenschaftlich | B2 | vášnivý | kaislīgs |
| J953144 | mittlerweile | B2 | medzitým | pa to laiku |
| J577364 | das Tausend | B2 | tisíc | tūkstotis |
| J991861 | die Ausschau | B2 | vyhliadanie | raudzīšanās |
| J493193 | homosexuell | B2 | homosexuálny | homoseksuāls |
| J830281 | die Mafia | B2 | mafia | mafija |
| J830371 | benennen | B2 | pomenovať | nosaukt |
| J659866 | basieren | B2 | zakladať sa | balstīties |
| J387237 | der Inspektor | B2 | inšpektor | inspektors |
| J175463 | der Verlass | B2 | spoľahnutie | paļaušanās |
| J914123 | das Komitee | B2 | výbor | komiteja |
| J749392 | der Schwachsinn | B2 | nezmysel | muļķības |
| J840200 | krachen | B2 | praskať | brīkšķēt |
| J495637 | italienisch | B2 | taliansky | itāļu |
| J294363 | dastehen | B2 | stáť tam | stāvēt |
| J632868 | hiervon | B2 | z toho | no šī |
| J145750 | der Engel | B2 | anjel | eņģelis |
| J150720 | zufolge | B2 | podľa | saskaņā ar |
| J141742 | einjagen | B2 | nahnať | iedvest (bailes) |
| J940697 | rauslassen | B2 | pustiť von | izlaist ārā |
| J904089 | heimkommen | B2 | prísť domov | pārnākt mājās |
| J462788 | das Anzeichen | B2 | zachytiť | pazīme |
| J210065 | davonkommen | B2 | vykĺznuť | izsprukt |
| J229488 | himmlisch | B2 | nebeský | debešķīgs |
| J198757 | durchstehen | B2 | prečkať | izturēt |
| J186485 | der Admiral | B2 | admirál | admirālis |
| J645374 | anvertrauen | B2 | zveriť | uzticēt |
| J213416 | die Perle | B2 | perla | pērle |
| J212678 | schwindlig | B2 | závratný | reibonīgs |
| J620397 | die Zauberei | B2 | čarodejníctvo | burvestība |
| J109972 | nirgendwohin | B2 | nikam | nekur |
| J601017 | der Trip | B2 | výlet | brauciens |
| J967693 | enorm | B2 | obrovský | milzīgs |
| J746159 | der Hit | B2 | hit | hits |
| J219526 | das Motel | B2 | motel | motelis |
| J282103 | vermasseln | B2 | pokaziť | sabojāt |
| J922132 | die Vision | B2 | vízia | vīzija |
| J186055 | der Flecken | B2 | škvrna | traips |
| J816189 | mitfahren | B2 | ísť s | braukt līdzi |
| J301056 | erschaffen | B2 | utiecť | radīt |
| J308143 | ohnehin | B2 | aj tak | tā kā tā |
| J249338 | anstarren | B2 | civieť na | blenzt |
| J348641 | das Klo | B2 | záchod | tualete |
| J343332 | fesseln | B2 | spútať | sasiet |
| J988262 | bewirken | B2 | spôsobiť | panākt |
| J236928 | der Geier | B2 | sup | grifs |
| J209346 | durchgeknallt | B2 | šibnutý | sajucis |
| J156314 | vielmals | B2 | veľmi | daudzkārt |
| J610791 | der/das Tattoo | B2 | tetovanie | tetovējums |
| J686431 | die Schublade | B2 | zásuvka | atvilktne |
| J721269 | die Mama | B2 | mama | mamma |
| J710823 | die Konzentration | B2 | sústredenie | koncentrēšanās |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J273466 | erstellen | B2 | vytvoriť | izveidot |
| J704798 | der Charme | B2 | šarm | šarms |
| J747151 | die Statue | B2 | socha | statuja |
| J528143 | sicherlich | B2 | iste | noteikti |
| J147581 | hingehen | B2 | ísť tam | aiziet turp |
| J204185 | weitergehen | B2 | pokračovať | iet tālāk |
| J437956 | stattdessen | B2 | namiesto toho | tā vietā |
| J152592 | die Kompanie | B2 | rota | rota |
| J600709 | der/das Radar | B2 | radar | radars |
| J388260 | hinfahren | B2 | ísť tam | aizbraukt turp |
| J875129 | ausrauben | B2 | vylúpiť | aplaupīt |
| J210982 | der Tempel | B2 | chrám | templis |
| J447107 | die Mission | B2 | misia | misija |
| J416287 | wiehern | B2 | erdžať | zviegt |
| J790223 | die Klippe | B2 | útes | klints |
| J863999 | hurra | B2 | hurá | urā |
| J836391 | der Trank | B2 | Lektvar | dzēriens |
| J562395 | der Leutnant | B2 | poručík | leitnants |
| J703165 | aufwachsen | B2 | vyrastať | uzaugt |
| J955844 | ausreden | B2 | dohovoriť | izrunāties |
| J218283 | albern | B2 | hlúpy | muļķīgs |
| J305611 | der Pfeil | B2 | šíp | bulta |
| J676293 | die Reichweite | B2 | výbor | sniedzamība |
| J603637 | herbringen | B2 | držať spolu | atnest šurp |
| J790906 | herumlaufen | B2 | pobehovať | staigāt apkārt |
| J890074 | der Check | B2 | kontrola | pārbaude |
| J194480 | ansonsten | B2 | inak | citādi |
| J917651 | verschonen | B2 | ušetriť | saudzēt |
| J287943 | der Tumor | B2 | nádor | audzējs |
| J356307 | quitt | B2 | kvit | kvit |
| J486935 | tragisch | B2 | tragický | traģisks |
| J655253 | das Argument | B2 | argument | arguments |
| J725311 | deaktivieren | B2 | deaktivovať | deaktivizēt |
| J273146 | hopp | B2 | hop | hop |
| J445817 | der Schwachkopf | B2 | hlupák | muļķis |
| J881214 | der Master | B2 | magisterský titul | maģistra grāds |
| J115159 | widerstehen | B2 | odolať | pretoties |
| J492873 | bunkern | B2 | hromadiť • uzkrāt | uzkrāt |
| J719595 | aufsteigen | B2 | stúpať | pacelties |
| J791840 | der Status | B2 | status | statuss |
| J416935 | die Pasta | B2 | cestoviny | pasta (makaroni) |
| J306198 | anschreien | B2 | kričať na | uzkliegt |
| J525070 | obdachlos | B2 | bez domova | bezpajumtnieks |
| J384696 | keinerlei | B2 | žiadny | nekāds |
| J350749 | der/das Dschungel | B2 | džungľa | džungļi |
| J258699 | der Japaner | B2 | Japonec | japānis |
| J416386 | selbe | B2 | ten istý | tas pats |
| J486850 | verleihen | B2 | požičať | aizdot |
| J564363 | bestens | B2 | výborne | vislabāk |
| J339811 | reinlassen | B2 | pustiť dnu | ielaist |
| J269817 | die Substanz | B2 | látka | viela |
| J516903 | das Dinner | B2 | večera | vakariņas |
| J963403 | das Meeting | B2 | stretnutie | sanāksme |
| J603805 | hinkommen | B2 | dostať sa tam | nokļūt |
| J299877 | der Cent | B2 | cent | cents |
| J466534 | wegtreten | B2 | rozchod | atkāpties |
| J623828 | die Invasion | B2 | invázia | iebrukums |
| J456386 | vormachen | B2 | predviesť | parādīt priekšā |
