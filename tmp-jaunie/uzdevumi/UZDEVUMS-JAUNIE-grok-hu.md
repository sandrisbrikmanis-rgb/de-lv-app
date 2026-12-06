# UZDEVUMS: ungāru (HU) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/hu.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — UNGĀRU (HU).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — 3. personas vienskaitļa tagadne (vārdnīcas forma: vásárol, felhív). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J228757 | das Hobby | A1 | hobbi | hobijs |
| J753007 | das Fahrrad | A1 | kerékpár | velosipēds |
| J234283 | die Hausaufgabe | A1 | házi feladat | mājasdarbs |
| J730451 | das Doppelzimmer | A1 | kétágyas szoba | divvietīgs numurs |
| J895270 | die Freizeit | A1 | szabadidő | brīvais laiks |
| J369564 | die Ansage | A1 | bemondás | paziņojums |
| J714479 | der Geburtsort | A1 | születési hely | dzimšanas vieta |
| J990318 | der Ausflug | A1 | kirándulás | ekskursija |
| J686654 | einkaufen | A1 | bevásárol | iepirkties |
| J369272 | der Türke | A1 | török | turks |
| J856050 | der Test | A1 | teszt | tests |
| J168230 | das Wort | A1 | szó | vārds |
| J836480 | daneben | A1 | mellette | blakus |
| J593534 | Finnland | A1 | Finnország | Somija |
| J679197 | tschüss | A1 | szia | atā |
| J482407 | ankreuzen | A1 | bejelöl | atzīmēt ar krustiņu |
| J881430 | mitkommen | A1 | velünk jön | nākt līdzi |
| J736900 | die Woche | A1 | hét | nedēļa |
| J882405 | die Aussage | A1 | kijelentés | apgalvojums |
| J416516 | die Oma | A1 | nagymama | vecmāmiņa |
| J247325 | das Studium | A1 | tanulmányok | studijas |
| J525081 | das Baby | A1 | csecsemő | zīdainis |
| J377721 | die Praxis | A1 | rendelő | ārsta prakse |
| J205072 | wir | A1 | mi | mēs |
| J698953 | die Finnin | A1 | finn nő | soma |
| J522601 | der/die Erwachsene | A1 | felnőtt | pieaugušais |
| J351732 | aussehen | A1 | kinéz | izskatīties |
| J444104 | Deutschland | A1 | Németország | Vācija |
| J372663 | kriegen | A1 | kap | dabūt |
| J486299 | Mexiko | A1 | Mexikó | Meksika |
| J177506 | man | A1 | az ember | (vispārīgs teikuma priekšmets) |
| J822364 | geöffnet | A1 | nyitva | atvērts |
| J631464 | der Familienname | A1 | vezetéknév | uzvārds |
| J158925 | möchten | A1 | szeretne | vēlēties |
| J872134 | kriegen | A1 | kriegen | dabūt |
| J573303 | minus | A1 | mínusz | mīnus |
| J771815 | geschlossen | A1 | zárva | slēgts |
| J397378 | mitbringen | A1 | magával hoz | atnest līdzi |
| J358875 | überweisen | A1 | átutal | pārskaitīt |
| J799857 | die Zeitung | A1 | újság | avīze |
| J421170 | der Mexikaner | A1 | mexikói | meksikānis |
| J610904 | duschen | A1 | zuhanyozik | iet dušā |
| J581938 | abfliegen | A1 | elrepül | izlidot |
| J879715 | buchstabieren | A1 | betűz | nosaukt pa burtiem |
| J704061 | wohin | A1 | hová | uz kurieni |
| J731169 | hallo | A1 | szia | sveiki |
| J983611 | ausfüllen | A1 | kitölt | aizpildīt |
| J599033 | zahlen | A1 | fizet | maksāt |
| J261171 | der Opa | A1 | nagypapa | vectētiņš |
| J102355 | der Verkäufer | A1 | eladó | pārdevējs |
| J854660 | der Arbeitsplatz | A1 | munkahely | darbavieta |
| J331143 | circa | A1 | circa | apmēram |
| J875478 | circa | A1 | körülbelül | apmēram |
| J440481 | plus | A1 | plusz | plus |
| J679147 | das Frühjahr | A1 | tavasz | pavasaris |
| J906920 | danke | A1 | köszönöm | paldies |
| J873270 | die Disco | A1 | diszkó | diskotēka |
| J298046 | die Entschuldigung | A1 | bocsánatkérés | atvainošanās |
| J487350 | wohnen | A1 | lakik | dzīvot |
| J544940 | die Auskunft | A1 | felvilágosítás | uzziņa |
| J467440 | das Apartment | A1 | apartman | apartaments |
| J406750 | die Hausaufgabe | A1 | Hausaufgabe | mājasdarbs |
| J921070 | der/die Deutsche | A1 | német | vācietis |
| J651942 | später | A1 | később | vēlāk |
| J685203 | die Papiere | A1 | iratok | dokumenti |
| J691311 | der Ausländer | A1 | külföldi | ārzemnieks |
| J744740 | der Geburtsort | A1 | Geburtsort | dzimšanas vieta |
| J983804 | die Durchsage | A1 | hangosbemondás | paziņojums pa skaļruni |
| J630885 | wunderbar | A1 | csodálatos | brīnišķīgs |
| J496314 | der Vermieter | A1 | bérbeadó | izīrētājs |
| J956866 | das Praktikum | A1 | szakmai gyakorlat | prakse |
| J630905 | das Einzelzimmer | A1 | egyágyas szoba | vienvietīgs numurs |
| J654347 | die Fahrkarte | A1 | menetjegy | braukšanas biļete |
| J992405 | der Ehemann | A1 | férj | vīrs |
| J927144 | woher | A1 | honnan | no kurienes |
| J683076 | die Ehefrau | A1 | feleség | sieva |
| J412045 | das Ausland | A1 | külföld | ārzemes |
| J717704 | der Finne | A1 | finn férfi | soms |
| J729095 | ausmachen | A1 | kikapcsol | izslēgt |
| J984483 | die Wohnung | A1 | lakás | dzīvoklis |
| J845937 | der Ausgang | A1 | kijárat | izeja |
| J228051 | der Hausmann | A1 | háztartásbeli férfi | mājsaimnieks |
| J940192 | das Geburtsjahr | A1 | születési év | dzimšanas gads |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J463686 | der Rundgang | A2 | körséta | apskates gājiens |
| J120152 | diskutieren | A2 | megvitat | diskutēt |
| J717867 | raus | A2 | ki | ārā |
| J855116 | der Witz | A2 | vicc • joks | joks |
| J924658 | sympathisch | A2 | szimpatikus | simpātisks |
| J965126 | der Witz | A2 | vicc | joks |
| J452203 | online | A2 | online | tiešsaistē |
| J141577 | das Zelt | A2 | sátor | telts |
| J646198 | der Österreicher | A2 | osztrák | austrietis |
| J905373 | dienstags | A2 | keddenként | otrdienās |
| J225946 | der Schweizer | A2 | svájci | šveicietis |
| J716278 | der Motorroller | A2 | robogó | motorollers |
| J855515 | chatten | A2 | csetel | čatot |
| J893798 | das Taschengeld | A2 | zsebpénz | kabatas nauda |
| J765597 | der Workshop | A2 | műhely | darbnīca |
| J752825 | das Festival | A2 | fesztivál | festivāls |
| J156575 | surfen | A2 | szörfözik | sērfot |
| J285329 | das Team | A2 | csapat | komanda |
| J830131 | fantastisch | A2 | fantasztikus | fantastisks |
| J484484 | der Babysitter | A2 | bébiszitter | aukle |
| J520778 | romantisch | A2 | romantikus | romantisks |
| J572423 | sonntags | A2 | vasárnaponként | svētdienās |
| J224869 | der Zettel | A2 | cetli | zīmīte |
| J269725 | der Arbeitstag | A2 | munkanap | darbdiena |
| J383336 | die Grippe | A2 | influenza | gripa |
| J427929 | der Techniker | A2 | technikus | tehniķis |
| J824773 | das Quiz | A2 | kvíz | viktorīna |
| J459513 | wirklich | A2 | tényleg | tiešām |
| J678722 | der Umzug | A2 | költözés | pārcelšanās |
| J956641 | vorn | A2 | elöl | priekšā |
| J106416 | luxemburgisch | A2 | luxemburgi • luksemburgiešu | luksemburgiešu |
| J977728 | sportlich | A2 | sportos | sportisks |
| J889655 | der Auszubildender | A2 | tanonc | māceklis |
| J240649 | freitags | A2 | péntekenként | piektdienās |
| J308648 | beantworten | A2 | megválaszol | atbildēt |
| J133882 | die Kenntnisse | A2 | ismeretek | zināšanas |
| J395161 | typisch | A2 | tipikus | tipisks |
| J573562 | der Winter | A2 | tél | ziema |
| J458542 | stressig | A2 | rendőr | saspringts |
| J228790 | die Reinigung | A2 | vegytisztító • ķīmiskā tīrītava | ķīmiskā tīrītava |
| J651956 | beenden | A2 | befejez | pabeigt |
| J343972 | der Stadtplan | A2 | várostérkép | pilsētas plāns |
| J275967 | der Ehepartner | A2 | házastárs | laulātais draugs |
| J711931 | die Nudel | A2 | tészta | nūdele |
| J565749 | der Luxemburger | A2 | luxemburgi | luksemburgietis |
| J633038 | die Ahnung | A2 | sejtés | nojauta |
| J834207 | das Poster | A2 | plakát | plakāts |
| J350001 | nächste | A2 | következő | nākamais |
| J331645 | planen | A2 | tervez | plānot |
| J636872 | der Angestellter | A2 | alkalmazott | darbinieks |
| J461532 | mittwochs | A2 | szerdánként | trešdienās |
| J807231 | nebenan | A2 | a szomszédban | blakus |
| J541404 | der Club | A2 | klub | klubs |
| J123265 | ausgehen | A2 | szórakozni megy | iziet (izklaidēties) |
| J373392 | die Ausbildung | A2 | képzés | izglītība |
| J433074 | hoffentlich | A2 | remélhetőleg | cerams |
| J159073 | der/das Laptop | A2 | laptop | klēpjdators |
| J774079 | zeigen | A2 | mutat | rādīt |
| J970403 | als | A2 | mint | kā |
| J639410 | stressig | A2 | stresszes | saspringts |
| J602221 | das Radio | A2 | rádió | radio |
| J658170 | Österreich | A2 | Ausztria | Austrija |
| J793123 | die Gabel | A2 | villa | dakša |
| J221704 | der Tipp | A2 | tipp | padoms |
| J684223 | luxemburgisch | A2 | luxemburgi | luksemburgiešu |
| J482000 | das Tablet | A2 | táblagép | planšetdators |
| J475169 | vorher | A2 | előtte | iepriekš |
| J246563 | die Fundsachen | A2 | talált tárgyak | atrastās mantas |
| J878502 | der Name | A2 | név | vārds (personas) |
| J185697 | das Produkt | A2 | termék | produkts |
| J825849 | die Wurst | A2 | kolbász | desa |
| J983956 | viermal | A2 | négyszer | četras reizes |
| J708407 | die Reinigung | A2 | vegytisztító | ķīmiskā tīrītava |
| J387792 | der Wunsch | A2 | kívánság | vēlēšanās |
| J629548 | der Fotoapparat | A2 | fényképezőgép | fotoaparāts |
| J480603 | der Zahn | A2 | fog | zobs |
| J630663 | wünschen | A2 | kíván | vēlēt |
| J609480 | super | A2 | szuper | lielisks |
| J836419 | außer | A2 | kivéve | izņemot |
| J781321 | österreichisch | A2 | osztrák | austriešu |
| J351208 | das Wohnzimmer | A2 | nappali | dzīvojamā istaba |
| J391623 | donnerstags | A2 | csütörtökönként | ceturtdienās |
| J214043 | der Supermarkt | A2 | szupermarket | lielveikals |
| J630178 | samstags | A2 | szombatonként | sestdienās |
| J276212 | das Zentrum | A2 | központ | centrs |
| J413615 | der Fahrplan | A2 | menetrend | kustības saraksts |
| J507724 | das Schlafzimmer | A2 | hálószoba | guļamistaba |
| J235806 | der Handwerker | A2 | mesterember | amatnieks |
| J426417 | samstags | A2 | tanonc | sestdienās |
| J592291 | der Polizist | A2 | rendőr | policists |
| J599877 | das Konzert | A2 | koncert | koncerts |
| J690619 | auspacken | A2 | olcsó | izsaiņot |
| J295267 | der Krimi | A2 | krimi | detektīvfilma |
| J497556 | komisch | A2 | furcsa | dīvains |
| J685164 | das Projekt | A2 | projekt | projekts |
| J105509 | preiswert | A2 | olcsó | izdevīgs |
| J889824 | die Zahl | A2 | szám | skaitlis |
| J733113 | wenigstens | A2 | legalább | vismaz |
| J608162 | Europa | A2 | Európa | Eiropa |
| J720712 | der Sportplatz | A2 | sportpálya | sporta laukums |
| J541499 | das Rezept | A2 | recept | recepte |
| J339512 | leidtun | A2 | sajnál | būt žēl |
| J217918 | renovieren | A2 | felújít | remontēt |
| J255374 | ausgeben | A2 | költ | tērēt |
| J596133 | basteln | A2 | barkácsol | meistarot |
| J857646 | das Stockwerk | A2 | emelet | stāvs |
| J774791 | aufregend | A2 | izgalmas | aizraujošs |
| J674360 | ausruhen | A2 | pihen | atpūsties |
| J976480 | auspacken | A2 | kicsomagol | izsaiņot |
| J371398 | die Zeitschrift | A2 | folyóirat | žurnāls |
| J835307 | der/das Blog | A2 | blog | blogs |
| J366146 | fotografieren | A2 | fényképez | fotografēt |
| J782278 | die Baustelle | A2 | építkezés | būvlaukums |
| J125377 | die Wolke | A2 | felhő | mākonis |
| J220470 | kontrollieren | A2 | ellenőriz | pārbaudīt |
| J826236 | montags | A2 | hétfőnként | pirmdienās |
| J617003 | die Suppe | A2 | leves | zupa |
| J292085 | Luxemburg | A2 | Luxemburg | Luksemburga |
| J561773 | die Geldbörse | A2 | pénztárca | maks |
| J975323 | der Star | A2 | sztár | zvaigzne |
| J479275 | buchen | A2 | lefoglal | rezervēt |
| J349048 | die Ermäßigung | A2 | kedvezmény | atlaide |
| J974316 | witzig | A2 | vicces | asprātīgs |
| J536025 | schweizerisch | A2 | svájci | šveiciešu |
| J611149 | der Mechaniker | A2 | szerelő | mehāniķis |
| J362643 | die Verspätung | A2 | késés | kavēšanās |
| J434425 | blöd | A2 | buta | stulbs |
| J141395 | der Hamburger | A2 | hamburger | hamburgers |
| J256749 | der/das Link | A2 | link | saite |
| J707137 | der Krankenpfleger | A2 | ápoló | medbrālis |
| J527481 | die Süßigkeiten | A2 | édességek | saldumi |
| J410845 | die Ampel | A2 | közlekedési lámpa | luksofors |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J725847 | die Migration | B1 | migráció | migrācija |
| J904113 | spüren | B1 | érez | sajust |
| J643607 | das Mobiltelefon | B1 | mobiltelefon | mobilais tālrunis |
| J503716 | viertens | B1 | negyedszer | ceturtkārt |
| J947879 | überprüfen | B1 | ellenőriz | pārbaudīt |
| J501345 | der Nationalfeiertag | B1 | nemzeti ünnep | valsts svētki |
| J971499 | verliebt | B1 | szerelmes | iemīlējies |
| J615146 | der Bürgermeister | B1 | polgármester | mērs |
| J803254 | das Abo | B1 | előfizetés | abonements |
| J382123 | zentral | B1 | központi | centrāls |
| J418478 | einzahlen | B1 | befizet | iemaksāt |
| J508976 | flexibel | B1 | rugalmas | elastīgs |
| J635401 | die Zustimmung | B1 | beleegyezés | piekrišana |
| J178193 | der Fachmann | B1 | szakember | speciālists |
| J550441 | staubsaugen | B1 | porszívózik | sūkt putekļus |
| J802908 | die Berufsschule | B1 | szakiskola | arodskola |
| J386770 | der Song | B1 | dal | dziesma |
| J927486 | die Zeichnung | B1 | rajz | zīmējums |
| J427073 | wiederholt | B1 | többször | atkārtoti |
| J707613 | spätestens | B1 | legkésőbb | vēlākais |
| J991694 | siezen | B1 | magáz | uzrunāt ar „Sie” |
| J977095 | die Fantasie | B1 | fantázia | fantāzija |
| J906682 | rauf | B1 | fel | augšā |
| J800780 | ankündigen | B1 | bejelent | paziņot |
| J961921 | der Umtausch | B1 | csere | apmaiņa |
| J472432 | die Betreuung | B1 | gondozás | aprūpe |
| J991111 | der Bundespräsident | B1 | szövetségi elnök | federālais prezidents |
| J418843 | der Bauernhof | B1 | tanya | lauku sēta |
| J926342 | der Transport | B1 | szállítás | transports |
| J329993 | der Einfall | B1 | ötlet | ideja |
| J204053 | ukrainisch | B1 | ukrán | ukraiņu |
| J236880 | die Software | B1 | szoftver | programmatūra |
| J458993 | das Golfspiel | B1 | golfjáték | golfa spēle |
| J585182 | das Smartphone | B1 | okostelefon | viedtālrunis |
| J126675 | zusagen | B1 | elfogad | piekrist |
| J518849 | minimal | B1 | minimális | minimāls |
| J808607 | salzig | B1 | sós | sāļš |
| J346124 | genehmigen | B1 | engedélyez | atļaut |
| J356621 | die Kindertagesstätte | B1 | óvoda | bērnudārzs |
| J909669 | anhaben | B1 | visel | būt mugurā |
| J849667 | die Fußgängerzone | B1 | sétálóutca | gājēju zona |
| J920154 | kopieren | B1 | kopieren | kopēt |
| J418615 | das Abonnement | B1 | előfizetés | abonements |
| J172946 | aufwachen | B1 | felébred | pamosties |
| J810330 | das Mountainbike | B1 | hegyi kerékpár | kalnu velosipēds |
| J465913 | die Arbeitsstelle | B1 | munkahely | darbavieta |
| J700831 | der Hausmeister | B1 | gondnok | apsaimniekotājs |
| J847910 | die Ausgabe | B1 | kiadás | izdevums |
| J991380 | der Rabatt | B1 | árengedmény | atlaide |
| J638472 | die Fortbildung | B1 | továbbképzés • kvalifikācijas celšana | kvalifikācijas celšana |
| J492610 | umso | B1 | annál | jo |
| J785695 | taub | B1 | süket | kurls |
| J912255 | die Rückmeldung | B1 | visszajelzés | atgriezeniskā saite |
| J503883 | das Waschmittel | B1 | mosószer | mazgāšanas līdzeklis |
| J601738 | vorne | B1 | elöl | priekšā |
| J756271 | der Wohnsitz | B1 | állandó lakcím | dzīvesvieta (deklarētā) |
| J771054 | die DVD | B1 | DVD | DVD |
| J321647 | der Ukrainer | B1 | ukrán | ukrainis |
| J393970 | das Prost | B1 | egészségedre | prieka! |
| J381904 | die Entlassung | B1 | elbocsátás | atlaišana |
| J564538 | die Qualifikation | B1 | képesítés | kvalifikācija |
| J593620 | die Umfrage | B1 | felmérés | aptauja |
| J283181 | worum | B1 | miről | par ko |
| J328678 | die Überweisung | B1 | átutalás | pārskaitījums |
| J882044 | das Mineralwasser | B1 | ásványvíz | minerālūdens |
| J846635 | die Broschüre | B1 | brosúra | brošūra |
| J728354 | konservativ | B1 | konzervatív | konservatīvs |
| J195447 | die Statistik | B1 | statisztika | statistika |
| J102578 | auseinander | B1 | szét | šķirti |
| J949612 | der Ingenieur | B1 | mérnök | inženieris |
| J970696 | der Manager | B1 | menedzser | menedžeris |
| J356487 | die Anwältin | B1 | ügyvédnő | advokāte |
| J764369 | der Knödel | B1 | gombóc | klimpa |
| J776577 | der Anrufbeantworter | B1 | üzenetrögzítő | automātiskais atbildētājs |
| J198995 | der Snack | B1 | nasi | uzkoda |
| J256738 | die Kneipe | B1 | kocsma | krogs |
| J304391 | die Türkei | B1 | Törökország | Turcija |
| J577442 | die Nachhilfe | B1 | korrepetálás | privātstundas |
| J626963 | die Vermietung | B1 | bérbeadás | izīrēšana |
| J258572 | vergnügt | B1 | vidám | jautrs |
| J365042 | das Souvenir | B1 | szuvenír | suvenīrs |
| J806805 | der Bundeskanzler | B1 | szövetségi kancellár | federālais kanclers |
| J617706 | jeweils | B1 | mindenkor | katrreiz |
| J447189 | live | B1 | hivatal | tiešraidē |
| J647044 | öfter | B1 | gyakrabban • biežāk | biežāk |
| J300166 | der Kursleiter | B1 | tanfolyamvezető | kursa vadītājs |
| J903321 | die Halbpension | B1 | félpanzió | pusiepansija |
| J477815 | wirken | B1 | hat | iedarboties |
| J978743 | die Bedienungsanleitung | B1 | használati utasítás | lietošanas instrukcija |
| J752538 | das Buffet | B1 | büfé | bufete |
| J779365 | das Dessert | B1 | desszert | deserts |
| J292752 | genauso | B1 | ugyanúgy | tieši tāpat |
| J285828 | die Bestätigung | B1 | megerősítés | apstiprinājums |
| J491416 | der Anbieter | B1 | szolgáltató | pakalpojumu sniedzējs |
| J857922 | mittags | B1 | délben | pusdienlaikā |
| J458215 | mailen | B1 | e-mailt küld | sūtīt e-pastu |
| J111030 | das Girokonto | B1 | folyószámla | norēķinu konts |
| J462331 | die Unterhaltung | B1 | beszélgetés | saruna |
| J847074 | auseinander | B1 | auseinander | šķirti |
| J447046 | die Müllabfuhr | B1 | szemétszállítás | atkritumu izvešana |
| J635121 | spazieren | B1 | sétál | pastaigāties |
| J484938 | rechtlich | B1 | jogi | juridisks |
| J918083 | die Tastatur | B1 | billentyűzet | tastatūra |
| J735236 | der Knödel | B1 | Knödel | klimpa |
| J500474 | der Antwortbogen | B1 | válaszlap | atbilžu lapa |
| J606965 | die Trennung | B1 | szakítás | šķiršanās |
| J336357 | die Begründung | B1 | indoklás | pamatojums |
| J948386 | der Beleg | B1 | Beleg | čeks |
| J472074 | selber | B1 | maga | pats |
| J297493 | tippen | B1 | gépel | rakstīt (uz tastatūras) |
| J936693 | die Recherche | B1 | kutatás | izpēte |
| J333989 | voneinander | B1 | egymástól | vienam no otra |
| J113740 | runterwerfen | B1 | ledob | nomest lejā |
| J297712 | einschließlich | B1 | beleértve | ieskaitot |
| J982149 | abwaschen | B1 | mosogat | mazgāt traukus |
| J218233 | nirgendwo | B1 | sehol | nekur |
| J496048 | die Mathe | B1 | matek | matemātika |
| J454467 | ausreichend | B1 | elegendő | pietiekams |
| J606586 | hupen | B1 | dudál | taurēt |
| J225331 | die Mobilität | B1 | mobilitás | mobilitāte |
| J132550 | hinweisen | B1 | felhívja a figyelmet | norādīt |
| J885408 | der Umweltschutz | B1 | környezetvédelem | vides aizsardzība |
| J920202 | der Zeuge | B1 | tanú | liecinieks |
| J477041 | der Lift | B1 | lift | lifts |
| J779902 | der Wirt | B1 | kocsmáros | krodzinieks |
| J740737 | abheben | B1 | felvesz | izņemt (naudu) |
| J384518 | der Trend | B1 | trend | tendence |
| J964181 | die Einzahlung | B1 | befizetés | iemaksa |
| J677567 | unterschiedlich | B1 | különböző | atšķirīgs |
| J658497 | das Müsli | B1 | müzli | musli |
| J996730 | die Erhöhung | B1 | emelés | paaugstinājums |
| J261405 | das Studio | B1 | stúdió | studija |
| J765396 | die Reservierung | B1 | foglalás | rezervācija |
| J686986 | unheimlich | B1 | hátborzongató | baismīgs |
| J357476 | zurechtkommen | B1 | boldogul | tikt galā |
| J708670 | das Lexikon | B1 | lexikon | enciklopēdija |
| J858862 | ausreichen | B1 | elég | pietikt |
| J840957 | die Grafik | B1 | grafika | grafika |
| J247617 | die Konkurrenz | B1 | verseny | konkurence |
| J189349 | die Fortbildung | B1 | továbbképzés | kvalifikācijas celšana |
| J691260 | die Veranstaltung | B1 | rendezvény | pasākums |
| J605547 | das Netzwerk | B1 | hálózat | tīkls |
| J364391 | anschnallen | B1 | bekapcsolja a biztonsági övet • piesprādzēties | piesprādzēties |
| J725234 | voraussichtlich | B1 | várhatóan | paredzams |
| J782707 | begrenzt | B1 | korlátozott | ierobežots |
| J769646 | der Ketschup | B1 | ketchup | kečups |
| J168479 | ungewöhnlich | B1 | szokatlan | neparasts |
| J283500 | die Milliarde | B1 | milliárd | miljards |
| J468295 | das Suchtmittel | B1 | függőséget okozó szer | atkarību izraisoša viela |
| J239228 | vormittags | B1 | délelőtt | priekšpusdienā |
| J371440 | der Gehsteig | B1 | járda | ietve |
| J780620 | die Zeugin | B1 | tanú | lieciniece |
| J893672 | der Wohnort | B1 | lakóhely | dzīvesvieta |
| J442050 | der Anspruch | B1 | igény | prasība |
| J716434 | der Faktor | B1 | tényező | faktors |
| J989436 | das Taschentuch | B1 | zsebkendő | kabatlakats |
| J431387 | der Trend | B1 | kérelmez | tendence |
| J915946 | türkisch | B1 | török | turku |
| J398389 | beruflich | B1 | stilisztikai | profesionāls |
| J580337 | der Profi | B1 | profi | profesionālis |
| J168783 | sämtliche | B1 | összes | visi |
| J940150 | theoretisch | B1 | elméleti | teorētisks |
| J588795 | der/die Kranke | B1 | beteg | slimnieks |
| J287727 | Ostsee | B1 | Balti-tenger | Baltijas jūra |
| J829030 | Schweiz | B1 | Svájc | Šveice |
| J312658 | zuordnen | B1 | hozzárendel | piekārtot |
| J132377 | schick | B1 | elegáns | elegants |
| J783758 | Daten | B1 | adatok | dati |
| J422560 | gleichfalls | B1 | viszont | tāpat arī jums |
| J301234 | der Protest | B1 | tiltakozás | protests |
| J749929 | stilistisch | B1 | stilisztikai | stilistisks |
| J584212 | die Wirkung | B1 | hatás | iedarbība |
| J210717 | tagsüber | B1 | napközben | dienā |
| J774255 | der Tourismus | B1 | turizmus • tūrisms | tūrisms |
| J462216 | verschmutzen | B1 | szennyez • piesārņot | piesārņot |
| J846412 | kaputtmachen | B1 | tönkretesz | salauzt |
| J483302 | abbiegen | B1 | befordul | nogriezties |
| J675548 | das Erlebnis | B1 | élmény | piedzīvojums |
| J941477 | der Elefant | B1 | elefánt | zilonis |
| J888442 | die City | B1 | belváros | pilsētas centrs |
| J228519 | gucken | B1 | néz | skatīties |
| J729605 | der Mieter | B1 | bérlő | īrnieks |
| J546620 | das Cola | B1 | kóla | kola |
| J319417 | das Steak | B1 | steak | steiks |
| J472729 | sinnvoll | B1 | értelmes | jēgpilns |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J912565 | die Wanderung | B1 | túra | pārgājiens |
| J196975 | die Fachfrau | B1 | szakember | speciāliste |
| J358350 | das Haustier | B1 | háziállat | mājdzīvnieks |
| J981742 | die Übernachtung | B1 | éjszakázás | nakšņošana |
| J953104 | der Beleg | B1 | nyugta | čeks |
| J941942 | zusätzlich | B1 | további | papildu |
| J401703 | betrunken | B1 | részeg | piedzēries |
| J744233 | die Zeile | B1 | sor | rinda |
| J961776 | der Unternehmer | B1 | vállalkozó | uzņēmējs |
| J806595 | waagerecht | B1 | vízszintes | horizontāls |
| J887840 | der Krankenwagen | B1 | mentőautó | ātrā palīdzība |
| J267745 | hochladen | B1 | feltölt | augšupielādēt |
| J995317 | erkältet | B1 | megfázott | saaukstējies |
| J620082 | wahnsinnig | B1 | őrült | traks |
| J762006 | begeistert | B1 | lelkes | sajūsmināts |
| J892218 | die Mahnung | B1 | fizetési felszólítás | atgādinājums (par parādu) |
| J754371 | abwärts | B1 | lefelé | lejup |
| J336184 | ausrichten | B1 | átad | nodot (ziņu) |
| J520931 | kopieren | B1 | másol | kopēt |
| J254071 | die Planung | B1 | tervezés | plānošana |
| J799748 | feucht | B1 | nedves | mitrs |
| J858533 | der Steward | B1 | légiutas-kísérő | stjuarts |
| J181024 | lila | B1 | lila | violets |
| J742828 | entsorgen | B1 | ártalmatlanít | utilizēt |
| J831234 | ausländisch | B1 | külföldi | ārzemju |
| J469109 | anschaffen | B1 | beszerez | iegādāties |
| J800287 | die Zahncreme | B1 | fogkrém | zobu pasta |
| J211166 | städtisch | B1 | városi | pilsētas |
| J266135 | die Infektion | B1 | Infektion | infekcija |
| J328997 | der Kopierer | B1 | fénymásoló | kopētājs |
| J566353 | jederzeit | B1 | bármikor | jebkurā laikā |
| J306021 | zugehen | B1 | történik | notikt |
| J992344 | die Zahnbürste | B1 | fogkefe | zobu birste |
| J696305 | operieren | B1 | operál | operēt |
| J557907 | interkulturell | B1 | interkulturális | starpkultūru |
| J769023 | der Azubi | B1 | tanonc | māceklis |
| J144367 | die Förderung | B1 | támogatás | atbalsts |
| J892817 | Tierpark | B1 | állatkert | zooloģiskais dārzs |
| J811027 | die Wolle | B1 | gyapjú | vilna |
| J638007 | der Geldautomat | B1 | bankautomata | bankomāts |
| J214566 | hinterher | B1 | utána | pēc tam |
| J182538 | die Übersetzung | B1 | fordítás | tulkojums |
| J383852 | der Swimmingpool | B1 | úszómedence | peldbaseins |
| J285801 | das Tram | B1 | villamos | tramvajs |
| J858621 | der Zeitpunkt | B1 | időpont | brīdis |
| J538333 | präsentieren | B1 | bemutat | prezentēt |
| J787146 | anerkennen | B1 | elismer | atzīt |
| J760030 | Ukraine | B1 | Ukrajna | Ukraina |
| J306942 | twittern | B1 | tweetel | tvītot |
| J310921 | der Spot | B1 | reklámfilm | reklāmas klips |
| J553916 | fair | B1 | tisztességes | godīgs |
| J209995 | die Plattform | B1 | platform | platforma |
| J780638 | der Friede | B1 | béke | miers |
| J380996 | irgendwann | B1 | valamikor | kādreiz |
| J584903 | national | B1 | nemzeti | nacionāls |
| J550740 | ausschließlich | B1 | kizárólag | tikai |
| J453002 | außen | B1 | TAJ-kártya | ārpusē |
| J119843 | installieren | B1 | telepít | instalēt |
| J502954 | der Rechner | B1 | számítógép | dators |
| J576440 | der Strafzettel | B1 | büntetőcédula | soda kvīts |
| J606492 | realistisch | B1 | reális | reālistisks |
| J841661 | die Wiederholung | B1 | ismétlés | atkārtojums |
| J542350 | die Mülltonne | B1 | kuka | atkritumu konteiners |
| J746845 | finanziell | B1 | pénzügyi | finansiāls |
| J527568 | pauschal | B1 | átalány | kopumā |
| J419352 | zugänglich | B1 | hozzáférhető | pieejams |
| J150324 | der Tourismus | B1 | turizmus | tūrisms |
| J857747 | verpflegen | B1 | ellát | ēdināt |
| J972087 | alternativ | B1 | meglepetés | alternatīvs |
| J663832 | das Hilfsmittel | B1 | segédeszköz | palīglīdzeklis |
| J320091 | zelten | B1 | sátorozik | dzīvot teltī |
| J904942 | betreuen | B1 | gondoz | aprūpēt |
| J600170 | kritisch | B1 | kritikus | kritisks |
| J593579 | sodass | B1 | úgyhogy | tā ka |
| J831058 | das Tennis | B1 | tenisz | teniss |
| J856196 | der Bundesrat | B1 | Szövetségi Tanács | Bundesrāts |
| J864870 | okay | B1 | oké | labi |
| J271607 | der Migrant | B1 | migráns | migrants |
| J113392 | die Kommunikation | B1 | kommunikáció | saziņa |
| J862751 | das Amt | B1 | hivatal | iestāde |
| J713156 | die Gitarre | B1 | gitár | ģitāra |
| J552994 | das Sandwich | B1 | szendvics | sviestmaize |
| J977998 | die Biologie | B1 | biológia | bioloģija |
| J861402 | der Einbrecher | B1 | betörő | kramplauzis |
| J560544 | die Jugendherberge | B1 | ifjúsági szálló | jauniešu viesnīca |
| J228855 | die Personalien | B1 | személyi adatok | personas dati |
| J411105 | zahlreich | B1 | számos | daudzi |
| J977292 | virtuell | B1 | virtuális | virtuāls |
| J375597 | der Bikini | B1 | bikini | bikini |
| J162334 | der Kloß | B1 | gombóc | klimpa |
| J500759 | statistisch | B1 | statisztikai | statistisks |
| J997051 | die Forschung | B1 | kutatás | pētniecība |
| J979401 | die Klassenarbeit | B1 | dolgozat | kontroldarbs |
| J698493 | ernsthaft | B1 | komoly | nopietns |
| J475851 | der Laster | B1 | teherautó | kravas automašīna |
| J957667 | ausfallen | B1 | elmarad | nenotikt |
| J878369 | farbig | B1 | színes | krāsains |
| J715931 | der/das Terminal | B1 | terminál | terminālis |
| J891136 | anschließen | B1 | csatlakoztat | pieslēgt |
| J217958 | vorhin | B1 | az előbb | nupat |
| J710040 | Wunder | B1 | csoda | brīnums |
| J705430 | das Hühnchen | B1 | csirke | cālis |
| J307507 | der Alltag | B1 | hétköznapok | ikdiena |
| J706677 | der/die Tote | B1 | halott | mirušais |
| J101723 | der Verlierer | B1 | vesztes | zaudētājs |
| J124376 | das Trinkgeld | B1 | borravaló | dzeramnauda |
| J353765 | beantragen | B1 | kérelmez | pieprasīt |
| J999113 | das Wörterbuch | B1 | szótár | vārdnīca |
| J688827 | alternativ | B1 | alternatív | alternatīvs |
| J729471 | die Steckdose | B1 | konnektor | kontaktligzda |
| J263857 | ausschließen | B1 | kizár | izslēgt |
| J774400 | die Theorie | B1 | elmélet | teorija |
| J112893 | nützen | B1 | használ | noderēt |
| J692152 | chic | B1 | sikkes | elegants |
| J936045 | der Praktikant | B1 | gyakornok | praktikants |
| J401136 | das Verständnis | B1 | megértés | sapratne |
| J710928 | wohl | B1 | valószínűleg | laikam |
| J454480 | die Infektion | B1 | fertőzés | infekcija |
| J527161 | digital | B1 | digitális | digitāls |
| J107712 | aufschreiben | B1 | felír | pierakstīt |
| J169525 | das Modul | B1 | modul | modulis |
| J718461 | der Betreuer | B1 | gondozó | aprūpētājs |
| J347333 | der Akku | B1 | akkumulátor | akumulators |
| J880266 | befriedigend | B1 | kielégítő | apmierinošs |
| J542679 | das Kennzeichen | B1 | rendszám | numura zīme |
| J961435 | der Pinguin | B1 | pingvin | pingvīns |
| J181037 | zählen | B1 | számol | skaitīt |
| J214976 | schminken | B1 | sminkel | grimēties |
| J930828 | die Vermittlung | B1 | közvetítés | starpniecība |
| J474132 | die Therapie | B1 | terápia | terapija |
| J982597 | die Lehrstelle | B1 | tanoncállás | mācekļa vieta |
| J545429 | ansprechen | B1 | megszólít | uzrunāt |
| J464787 | der Kunststoff | B1 | műanyag | plastmasa |
| J652208 | die Arbeitsstelle | B1 | munkahely • darbavieta | darbavieta |
| J532447 | zerstören | B1 | elpusztít | iznīcināt |
| J412537 | neulich | B1 | nemrég | nesen |
| J578292 | die Zahlung | B1 | fizetés | maksājums |
| J541157 | die Realität | B1 | valóság | realitāte |
| J611371 | der Killer | B1 | gyilkos | slepkava |
| J650302 | konsumieren | B1 | fogyaszt | patērēt |
| J186848 | die Feuerwehr | B1 | tűzoltóság | ugunsdzēsēji |
| J937728 | der Moderator | B1 | műsorvezető | vadītājs (raidījuma) |
| J392151 | vermissen | B1 | hiányol | ilgoties |
| J125876 | die Show | B1 | show | šovs |
| J769005 | der Radfahrer | B1 | kerékpáros | velosipēdists |
| J695541 | der Hersteller | B1 | gyártó | ražotājs |
| J642965 | der Abfalleimer | B1 | szemetes | atkritumu tvertne |
| J315273 | die Diskothek | B1 | diszkó | diskotēka |
| J738751 | geschieden | B1 | elvált | šķīries |
| J205900 | garantieren | B1 | garantál | garantēt |
| J156659 | die Versichertenkarte | B1 | TAJ-kártya | apdrošināšanas karte |
| J149586 | die Struktur | B1 | szerkezet | struktūra |
| J558780 | der Verbrecher | B1 | bűnöző | noziedznieks |
| J304514 | verschmutzen | B1 | szennyez | piesārņot |
| J102529 | absolut | B1 | abszolút | absolūti |
| J621392 | ausdrucken | B1 | kinyomtat | izdrukāt |
| J864179 | passiv | B1 | passzív | pasīvs |
| J868538 | abmachen | B1 | megbeszél | vienoties |
| J612262 | die Distanz | B1 | távolság | attālums |
| J488293 | die Betriebsrätin | B1 | üzemi tanácstag | uzņēmuma padomes locekle |
| J458401 | der Übersetzer | B1 | fordító | tulkotājs |
| J282953 | das Zeichen | B1 | jel | zīme |
| J470870 | die Rufnummer | B1 | telefonszám | tālruņa numurs |
| J350364 | der Betreuer | B1 | Betreuer | aprūpētājs |
| J784784 | der Sozialarbeiter | B1 | szociális munkás | sociālais darbinieks |
| J916614 | violett | B1 | ibolyaszínű | violets |
| J712152 | reduzieren | B1 | csökkent | samazināt |
| J629099 | die Couch | B1 | kanapé | dīvāns |
| J533610 | die Wissenschaft | B1 | tudomány | zinātne |
| J857619 | die Zutaten | B1 | hozzávalók | sastāvdaļas |
| J524276 | die Reportage | B1 | riport | reportāža |
| J264439 | der Pfleger | B1 | ápoló | kopējs |
| J482110 | ängstlich | B1 | félénk | bailīgs |
| J719948 | Medien | B1 | média | plašsaziņas līdzekļi |
| J306275 | die Reklame | B1 | reklám | reklāma |
| J179729 | inklusive | B1 | beleértve | ieskaitot |
| J940123 | die Methode | B1 | módszer | metode |
| J378773 | die Besprechung | B1 | megbeszélés | apspriede |
| J746600 | die Wunde | B1 | seb | brūce |
| J992630 | normalerweise | B1 | általában | parasti |
| J484524 | der Kontinent | B1 | kontinens | kontinents |
| J867822 | das Alphabet | B1 | ábécé | alfabēts |
| J783392 | feststehen | B1 | biztos | būt noteiktam |
| J281411 | die Schulden | B1 | adósság | parādi |
| J376916 | die Annonce | B1 | hirdetés | sludinājums |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J450790 | beruflich | B1 | szakmai | profesionāls |
| J152194 | zuschauen | B1 | néz | skatīties |
| J661371 | die Tradition | B1 | hagyomány | tradīcija |
| J738574 | der Schreck | B1 | ijedtség | izbīlis |
| J938782 | worüber | B1 | miről | par ko |
| J733259 | zuständig | B1 | illetékes | atbildīgs |
| J132315 | korrigieren | B1 | javít | labot |
| J610817 | die Ausnahme | B1 | kivétel | izņēmums |
| J308924 | das Verkehrszeichen | B1 | közlekedési tábla | ceļa zīme |
| J966479 | der/das Plastik | B1 | műanyag | plastmasa |
| J500492 | das Golf | B1 | golf | golfs |
| J958928 | feucht | B1 | távolság | mitrs |
| J537883 | zumindest | B1 | legalábbis | vismaz |
| J198002 | die Entscheidung | B1 | döntés | lēmums |
| J188756 | die Technologie | B1 | technológia | tehnoloģija |
| J200456 | nirgendwo | B1 | nirgendwo | nekur |
| J268168 | die Wirtschaft | B1 | gazdaság | saimniecība |
| J403288 | die Präsentation | B1 | prezentáció | prezentācija |
| J225901 | der Notruf | B1 | segélyhívás | ārkārtas izsaukums |
| J734779 | Reform | B1 | reform | reforma |
| J231123 | der Klick | B1 | kattintás | klikšķis |
| J322915 | die Sauce | B1 | szósz | mērce |
| J159373 | der Wissenschaftler | B1 | tudós | zinātnieks |
| J185625 | googeln | B1 | guglizik | meklēt Google |
| J337027 | die Uniform | B1 | egyenruha | uniforma |
| J352765 | die Erholung | B1 | pihenés | atpūta |
| J780461 | die Integration | B1 | beilleszkedés | integrācija |
| J380650 | das Suchtmittel | B1 | függőséget okozó szer • atkarību izraisoša viela | atkarību izraisoša viela |
| J956976 | das Jahrtausend | B1 | évezred | gadu tūkstotis |
| J621575 | tanken | B1 | tankol | uzpildīt degvielu |
| J838729 | soviel | B1 | amennyire | cik |
| J460387 | der Minister | B1 | miniszter | ministrs |
| J660627 | die Metropole | B1 | metropolisz | metropole |
| J654008 | anzeigen | B1 | feljelent | ziņot (policijai) |
| J555798 | speziell | B1 | speciális | īpašs |
| J172045 | das Kraftfahrzeug | B1 | gépjármű | mehāniskais transportlīdzeklis |
| J821186 | zahlreich | B1 | zahlreich | daudzi |
| J884086 | strafbar | B1 | büntetendő | sodāms |
| J287089 | der Tagesablauf | B1 | napirend | dienas kārtība |
| J639422 | die Überstunde | B1 | túlóra | virsstunda |
| J290234 | fällig | B1 | esedékes | maksājams |
| J585982 | die Terrasse | B1 | terasz | terase |
| J323862 | die Vollzeit | B1 | teljes munkaidő | pilna slodze |
| J405632 | der Architekt | B1 | építész | arhitekts |
| J420927 | die Überraschung | B1 | meglepetés | pārsteigums |
| J248305 | cool | B1 | menő | forši |
| J125466 | der Ausdruck | B1 | kifejezés | izteiciens |
| J493293 | die Teilzeit | B1 | részmunkaidő | nepilna slodze |
| J145618 | der Metzger | B1 | hentes | miesnieks |
| J721205 | öfter | B1 | gyakrabban | biežāk |
| J649649 | der Lerner | B1 | tanuló | apguvējs |
| J264249 | der/die Studierende | B1 | hallgató | students |
| J456533 | live | B1 | élő | tiešraidē |
| J964945 | vorhaben | B1 | tervez | plānot |
| J406198 | die Forderung | B1 | követelés | prasība |
| J823442 | zukünftig | B1 | jövőbeli | nākotnes |
| J599220 | dekorieren | B1 | díszít | dekorēt |
| J553030 | maximal | B1 | legfeljebb | maksimāli |
| J893604 | das Forum | B1 | fórum | forums |
| J183804 | die Unterstützung | B1 | támogatás | atbalsts |
| J894834 | regional | B1 | regionális | reģionāls |
| J201932 | unheimlich | B1 | miről | baismīgs |
| J129234 | der Intensivkurs | B1 | intenzív tanfolyam | intensīvais kurss |
| J998725 | die Badewanne | B1 | fürdőkád | vanna |
| J383772 | das Zertifikat | B1 | bizonyítvány | sertifikāts |
| J377793 | die Zange | B1 | fogó | knaibles |
| J965834 | die Überzeugung | B1 | meggyőződés | pārliecība |
| J594557 | der Einbruch | B1 | betörés | ielaušanās |
| J999495 | anschnallen | B1 | bekapcsolja a biztonsági övet | piesprādzēties |
| J675678 | der Bundestag | B1 | Szövetségi Gyűlés | Bundestāgs |
| J812551 | dauernd | B1 | folyton | nepārtraukti |
| J505495 | die Fitness | B1 | fitnesz | fitness |
| J853967 | bloggen | B1 | blogol | rakstīt blogu |
| J962799 | die Enttäuschung | B1 | csalódás | vilšanās |
| J196044 | die Akademie | B1 | akadémia | akadēmija |
| J723905 | die Unterlagen | B1 | iratok | dokumenti |
| J218284 | die Zweitsprache | B1 | második nyelv | otrā valoda |
| J965428 | wütend | B1 | dühös | nikns |
| J117529 | gewöhnt | B1 | hozzászokott | pieradis |
| J690659 | die Fortsetzung | B1 | folytatás | turpinājums |
| J554187 | der Respekt | B1 | tisztelet | cieņa |
| J646308 | die Ausfahrt | B1 | kijárat | izbrauktuve |
| J184697 | die Mittelschule | B1 | középiskola | vidusskola |
| J180502 | der Profisportler | B1 | profi sportoló | profesionāls sportists |
| J206550 | abonnieren | B1 | előfizet | abonēt |
| J113059 | traditionell | B1 | hagyományos | tradicionāls |
| J129850 | die Verabredung | B1 | randevú | tikšanās |
| J240961 | die Aushilfe | B1 | kisegítő | palīgstrādnieks |
| J591978 | außen | B1 | kívül | ārpusē |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J365039 | talentiert | B2 | tehetséges | talantīgs |
| J107176 | hinkriegen | B2 | megold | padarīt |
| J576586 | das Meeting | B2 | megbeszélés | sanāksme |
| J222316 | auffangen | B2 | elkap | noķert |
| J628948 | weitergeben | B2 | továbbad | nodot tālāk |
| J207875 | die Kombination | B2 | komód | kombinācija |
| J450270 | der Italiener | B2 | olasz | itālis |
| J524387 | vorfahren | B2 | előáll | piebraukt |
| J455355 | die Ressource | B2 | erőforrás | resurss |
| J181701 | herumlaufen | B2 | körbejár | staigāt apkārt |
| J405278 | anfahren | B2 | elüt | uzbraukt |
| J846311 | der Vetter | B2 | unokatestvér | brālēns |
| J691869 | elektronisch | B2 | elektronikus | elektronisks |
| J522506 | nochmal | B2 | még egyszer | vēlreiz |
| J311438 | bedrohlich | B2 | fenyegető | draudīgs |
| J204112 | der Chinese | B2 | kínai | ķīnietis |
| J303464 | das Finale | B2 | döntő | fināls |
| J855351 | unsichtbar | B2 | láthatatlan | neredzams |
| J504384 | segnen | B2 | megáld | svētīt |
| J234958 | beeindrucken | B2 | lenyűgöz | atstāt iespaidu |
| J746267 | futtern | B2 | falatozik | ēst (sarunvalodā) |
| J457225 | das Tagebuch | B2 | napló | dienasgrāmata |
| J819295 | das Mail | B2 | e-mail | e-pasts |
| J478989 | ablaufen | B2 | lezajlik | noritēt |
| J754419 | magisch | B2 | varázslatos | maģisks |
| J231632 | nachsehen | B2 | megnéz | pārbaudīt |
| J175771 | die Ewigkeit | B2 | örökkévalóság | mūžība |
| J857535 | der Donut | B2 | fánk | virtulis |
| J690871 | die Funktion | B2 | funkció | funkcija |
| J145836 | das Pfund | B2 | font | mārciņa |
| J181752 | gigantisch | B2 | gigantikus • gigantisks | gigantisks |
| J650307 | das Dynamit | B2 | dinamit | dinamīts |
| J470675 | wozu | B2 | minek | kam |
| J625497 | das Kompliment | B2 | bók | kompliments |
| J726242 | der Bursche | B2 | legény | puisis |
| J446533 | die Abreise | B2 | elutazás | aizbraukšana |
| J513629 | der Knall | B2 | durranás • blīkšķis | blīkšķis |
| J567802 | hierherkommen | B2 | idejön | atnākt šurp |
| J235477 | die Bande | B2 | banda | banda |
| J467079 | der Alkoholiker | B2 | alkoholista | alkoholiķis |
| J149343 | das Dinner | B2 | vacsora | vakariņas |
| J806798 | der Boss | B2 | főnök | boss |
| J396161 | simpel | B2 | egyszerű | vienkāršs |
| J791856 | ausprobieren | B2 | kipróbál | izmēģināt |
| J239295 | klammern | B2 | kapaszkodik | pieķerties |
| J243123 | der Wurm | B2 | apa | tārps |
| J225935 | die Logik | B2 | logika | loģika |
| J642163 | die Staffel | B2 | évad | sezona (seriāla) |
| J297740 | die Wurzel | B2 | gyökér | sakne |
| J875186 | das Casino | B2 | kaszinó | kazino |
| J145453 | rausgehen | B2 | kimegy | iziet ārā |
| J168981 | die Rakete | B2 | rakéta | raķete |
| J630109 | klassisch | B2 | klasszikus | klasisks |
| J123079 | der Verlass | B2 | megbízhatóság | paļaušanās |
| J493228 | kreischen | B2 | visít | spiegt |
| J480619 | apropos | B2 | apropó | starp citu |
| J120799 | der Mythos | B2 | mítosz | mīts |
| J798510 | vertreiben | B2 | elűz | padzīt |
| J563295 | offensichtlich | B2 | nyilvánvalóan | acīmredzami |
| J529175 | die Dimension | B2 | dimenzió | dimensija |
| J814240 | hinsehen | B2 | odanéz | paskatīties |
| J964509 | anstarren | B2 | bámul | blenzt |
| J619273 | der Zentimeter | B2 | centiméter | centimetrs |
| J907019 | die Autopsie | B2 | boncolás | autopsija |
| J799963 | verfehlen | B2 | elhibáz | netrāpīt |
| J111626 | aushalten | B2 | kibír | izturēt |
| J277504 | primitiv | B2 | primitív | primitīvs |
| J253858 | der Kaiser | B2 | császár | ķeizars |
| J884586 | das Autogramm | B2 | autogram | autogrāfs |
| J501501 | der Abgeordneter | B2 | képviselő | deputāts |
| J609045 | der Spinner | B2 | bolond | trakulis |
| J914758 | der/das Radar | B2 | radar | radars |
| J676367 | chinesisch | B2 | kínai • ķīniešu | ķīniešu |
| J452377 | albern | B2 | ostoba | muļķīgs |
| J189204 | stattdessen | B2 | helyette | tā vietā |
| J161747 | quitt | B2 | kvittek | kvit |
| J478494 | schwedisch | B2 | svéd | zviedru |
| J957479 | wegschicken | B2 | elküld | aizsūtīt prom |
| J375653 | hochgehen | B2 | felrobban | uzsprāgt |
| J977556 | das Gebiss | B2 | fogsor | zobi |
| J446203 | wovor | B2 | mitől • no kā | no kā |
| J258450 | wonach | B2 | mi után | pēc kā |
| J634534 | hilfreich | B2 | hasznos | noderīgs |
| J973848 | reinlassen | B2 | beenged | ielaist |
| J837279 | der Sultan | B2 | szultán | sultāns |
| J167532 | irgendetwas | B2 | valami | kaut kas |
| J108228 | aufgrund | B2 | miatt | sakarā ar |
| J454764 | der Schwachsinn | B2 | hülyeség | muļķības |
| J352100 | andermal | B2 | máskor | citreiz |
| J111782 | der Assistent | B2 | asszisztens | asistents |
| J131819 | der Bandit | B2 | bandita | bandīts |
| J930429 | der Engel | B2 | angyal | eņģelis |
| J220022 | der Herrgott | B2 | Úristen | Dievs Kungs |
| J256053 | psychologisch | B2 | pszichológiai | psiholoģisks |
| J480062 | pusten | B2 | fúj | pūst |
| J171958 | der Informant | B2 | besúgó | informators |
| J700229 | das Echo | B2 | visszhang | atbalss |
| J916524 | der Flecken | B2 | folt | traips |
| J937296 | das Nickerchen | B2 | szundikálás | snauda |
| J659867 | pennen | B2 | alszik | gulēt (sarunvalodā) |
| J899115 | eingreifen | B2 | beavatkozik | iejaukties |
| J802889 | besagen | B2 | jelent | nozīmēt |
| J140856 | lesbisch | B2 | leszbikus | lesbisks |
| J332781 | flirten | B2 | flörtöl | flirtēt |
| J796099 | involvieren | B2 | bevon | iesaistīt |
| J701333 | das Anzeichen | B2 | jel | pazīme |
| J686647 | das Kompliment | B2 | dallam | kompliments |
| J792830 | woanders | B2 | máshol | kaut kur citur |
| J931180 | dreckig | B2 | piszkos | netīrs |
| J210435 | komplex | B2 | összetett | komplekss |
| J108947 | zukommen | B2 | közeledik | tuvoties |
| J955314 | die Folter | B2 | kínzás | spīdzināšana |
| J629188 | auflegen | B2 | leteszi a telefont | nolikt klausuli |
| J288673 | der Pirat | B2 | kalóz | pirāts |
| J126822 | der Jet | B2 | sugárhajtású gép | reaktīvā lidmašīna |
| J149112 | die Vision | B2 | látomás | vīzija |
| J577639 | bunkern | B2 | felhalmoz | uzkrāt |
| J174818 | die Wanze | B2 | poloska | blakts |
| J535305 | der Gestank | B2 | bűz | smirdoņa |
| J389070 | der/das Kilo | B2 | kiló | kilograms |
| J203279 | entspannen | B2 | pihen | atslābināties |
| J393239 | reinziehen | B2 | behúz | ievilkt |
| J469168 | der Single | B2 | szingli | neprecēts cilvēks |
| J719240 | das Quartier | B2 | szállás | mītne |
| J356305 | das Medium | B2 | médium | medijs |
| J267646 | der Anfall | B2 | roham | lēkme |
| J357983 | der Ermittler | B2 | nyomozó | izmeklētājs |
| J895524 | der Highway | B2 | autópálya | šoseja |
| J548132 | verstorben | B2 | elhunyt | miris |
| J857852 | der Albtraum | B2 | rémálom | murgs |
| J310206 | das Kokain | B2 | kokain | kokaīns |
| J164326 | der Flieger | B2 | repülő | lidmašīna |
| J620417 | der Jeep | B2 | terepjáró | džips |
| J220994 | herausfinden | B2 | kideríti | noskaidrot |
| J916316 | die Ehrlichkeit | B2 | őszinteség | godīgums |
| J126301 | freigeben | B2 | felszabadít | atbrīvot |
| J140943 | eklig | B2 | undorító | pretīgs |
| J583152 | durchgeknallt | B2 | dilis | sajucis |
| J386487 | der Deal | B2 | üzlet | darījums |
| J799719 | nee | B2 | nem | nē |
| J878147 | mitbekommen | B2 | észrevesz | uztvert |
| J335067 | hinrichten | B2 | kivégez | sodīt ar nāvi |
| J837812 | aufwecken | B2 | felébreszt | pamodināt |
| J105488 | schnappen | B2 | báj | sagrābt |
| J335711 | irgend | B2 | valamilyen | kaut |
| J323598 | wozu | B2 | lebukik | kam |
| J774607 | jedermann | B2 | mindenki | ikviens |
| J993677 | untergehen | B2 | elsüllyed | nogrimt |
| J413828 | die Perspektive | B2 | perspektíva | perspektīva |
| J182092 | der Wurm | B2 | féreg | tārps |
| J365888 | stundenlang | B2 | órákig | stundām ilgi |
| J334695 | ausdenken | B2 | kitalál | izdomāt |
| J309088 | die Mission | B2 | küldetés | misija |
| J822200 | der Trip | B2 | utazás | brauciens |
| J781362 | der Butler | B2 | komornyik | sulainis |
| J448375 | wiederhaben | B2 | visszakap | dabūt atpakaļ |
| J247358 | anonym | B2 | névtelen | anonīms |
| J505523 | der Angreifer | B2 | támadó | uzbrucējs |
| J219728 | heutzutage | B2 | manapság | mūsdienās |
| J794631 | der General | B2 | tábornok | ģenerālis |
| J742734 | der Berliner | B2 | berlini | berlīnietis |
| J802943 | hopp | B2 | hopp | hop |
| J855791 | der Krieger | B2 | harcos | karotājs |
| J155855 | verhungern | B2 | éhen hal | nomirt badā |
| J881970 | infrage | B2 | szóba | apšaubāms |
| J588331 | bereithalten | B2 | készenlétben tart | turēt gatavībā |
| J448073 | der Generator | B2 | generátor | ģenerators |
| J646254 | der Admiral | B2 | tengernagy | admirālis |
| J997041 | deaktivieren | B2 | deaktivál | deaktivizēt |
| J649061 | der Papa | B2 | apa | tētis |
| J867362 | der Abzug | B2 | levonás | atvilkšana |
| J886545 | der Diamant | B2 | gyémánt | dimants |
| J644280 | sicherstellen | B2 | biztosít | nodrošināt |
| J320106 | der Kommunist | B2 | kommunista | komunists |
| J591925 | entfernt | B2 | távoli | attāls |
| J226923 | spirituell | B2 | spirituális | garīgs |
| J708213 | der/das Level | B2 | szint | līmenis |
| J268611 | fertigmachen | B2 | befejez | pabeigt |
| J855959 | hierbei | B2 | eközben | pie tam |
| J248379 | keinerlei | B2 | semmilyen | nekāds |
| J902370 | der Scherz | B2 | tréfa | joks |
| J970177 | der Brite | B2 | brit | brits |
| J694093 | betteln | B2 | koldul | ubagot |
| J412459 | die Kreatur | B2 | teremtmény | radījums |
| J675787 | technisch | B2 | műszaki | tehnisks |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J988640 | verbannen | B2 | száműz | izraidīt |
| J591995 | der/das Safe | B2 | széf | seifs |
| J188611 | wundervoll | B2 | csodálatos | brīnišķīgs |
| J479992 | umlegen | B2 | áthelyez | nolikt (citādi) |
| J115443 | nirgendwohin | B2 | sehová | nekur |
| J725446 | derzeit | B2 | jelenleg | pašlaik |
| J956912 | wiedererkennen | B2 | felismer | atpazīt |
| J453803 | der Roboter | B2 | robot | robots |
| J106851 | der Produzent | B2 | producer | producents |
| J959821 | ruinieren | B2 | tönkretesz • sabojāt | sabojāt |
| J924793 | die Kompanie | B2 | század | rota |
| J304497 | das Koma | B2 | kóma | koma |
| J906093 | der Hai | B2 | cápa | haizivs |
| J519753 | zusammenbrechen | B2 | összeomlik | sabrukt |
| J444204 | zehn | B2 | tíz | desmit |
| J958048 | die Heiligkeit | B2 | szentség | svētums |
| J640772 | sacht | B2 | óvatosan | viegli |
| J595999 | der Teenager | B2 | tinédzser | pusaudzis |
| J854532 | physisch | B2 | fizikai | fizisks |
| J158663 | scannen | B2 | beszkennel | skenēt |
| J203435 | die Zeremonie | B2 | szertartás | ceremonija |
| J644980 | die Unschuld | B2 | ártatlanság | nevainība |
| J134848 | griechisch | B2 | görög | grieķu |
| J725099 | herrje | B2 | jaj istenem | ak vai |
| J644306 | die Zigarre | B2 | szivar | cigārs |
| J167722 | der Zugriff | B2 | hozzáférés | piekļuve |
| J847278 | ansetzen | B2 | kitűz | noteikt (laiku) |
| J270431 | das Halloween | B2 | halloween | Helovīns |
| J397907 | hinterlassen | B2 | hátrahagy | atstāt |
| J702416 | die Witwe | B2 | özvegy | atraitne |
| J681596 | benommen | B2 | kábult | apdullis |
| J679544 | widerstehen | B2 | ellenáll | pretoties |
| J463284 | das Angesicht | B2 | arc • seja | seja |
| J650741 | der Helikopter | B2 | helikopter | helikopters |
| J725992 | hierbleiben | B2 | itt marad | palikt šeit |
| J249171 | verziehen | B2 | elhúz | saviebt (seju) |
| J485497 | das Budget | B2 | költségvetés | budžets |
| J858527 | stellvertretend | B2 | helyettes | vietnieka |
| J110342 | der Knall | B2 | durranás | blīkšķis |
| J452066 | der Leutnant | B2 | hadnagy | leitnants |
| J747155 | das Ego | B2 | ego | ego |
| J309199 | einbringen | B2 | hoz | ienest |
| J793283 | sichergehen | B2 | megbizonyosodik • pārliecināties | pārliecināties |
| J759473 | unterliegen | B2 | alulmarad | zaudēt |
| J480137 | immerhin | B2 | mégis | tomēr |
| J799208 | der Coach | B2 | edző | treneris |
| J285319 | irgendjemand | B2 | valaki | kāds |
| J218257 | verleihen | B2 | kölcsönad | aizdot |
| J291220 | beichten | B2 | gyón | izsūdzēt grēkus |
| J953517 | das Motiv | B2 | indíték | motīvs |
| J688894 | hierbei | B2 | eközben • pie tam | pie tam |
| J717788 | kichern | B2 | vihog | ķiķināt |
| J160015 | der Thron | B2 | trón | tronis |
| J886864 | wovon | B2 | miből | no kā |
| J575954 | der Nachtisch | B2 | desszert | deserts |
| J551700 | West | B2 | nyugat | rietumi |
| J727482 | der Dollar | B2 | dollár | dolārs |
| J119713 | das Motel | B2 | motel | motelis |
| J477254 | schiefgehen | B2 | balul sül el | neizdoties |
| J895158 | dahinter | B2 | mögötte | aiz tā |
| J933076 | geheimnisvoll | B2 | titokzatos | noslēpumains |
| J875493 | ausrasten | B2 | kiakad | zaudēt savaldību |
| J443823 | davonkommen | B2 | megúszik | izsprukt |
| J377142 | weswegen | B2 | miért | kāpēc |
| J962574 | beinhalten | B2 | tartalmaz | ietvert |
| J199301 | zusammenhalten | B2 | összetart | turēties kopā |
| J569550 | das Tagebuch | B2 | napló • dienasgrāmata | dienasgrāmata |
| J383046 | der/das Dschungel | B2 | dzsungel | džungļi |
| J780249 | ausliefern | B2 | kiszolgáltat | izdot |
| J568762 | der Jude | B2 | zsidó | ebrejs |
| J640911 | der/das Shuttle | B2 | transzferjárat | maršruta transports |
| J669667 | beeindruckend | B2 | beeindruckend | iespaidīgs |
| J103343 | russisch | B2 | orosz | krievu |
| J879218 | das Argument | B2 | érv | arguments |
| J385954 | der Herzog | B2 | herceg | hercogs |
| J585331 | das Timing | B2 | időzítés | laika izvēle |
| J618477 | der/das Alien | B2 | földönkívüli | citplanētietis |
| J995337 | der Liebhaber | B2 | szerető | mīlētājs |
| J759078 | das Geschrei | B2 | kiabálás | kliegšana |
| J977881 | die Liga | B2 | liga | līga |
| J122621 | zueinander | B2 | egymáshoz | vienam pret otru |
| J240938 | die Kombination | B2 | kombináció | kombinācija |
| J172669 | erneut | B2 | újra | atkal |
| J865949 | vermasseln | B2 | elszúr | sabojāt |
| J832459 | runter | B2 | le | lejā |
| J532857 | durchdrehen | B2 | megőrül | zaudēt savaldību |
| J752807 | der Whisky | B2 | whisky | viskijs |
| J396613 | dran | B2 | soron | klāt |
| J258449 | aufteilen | B2 | feloszt | sadalīt |
| J350497 | die Formel | B2 | képlet | formula |
| J721069 | die Parade | B2 | felvonulás | parāde |
| J153969 | krachen | B2 | recseg | brīkšķēt |
| J408187 | weiterhin | B2 | továbbra is | arī turpmāk |
| J430930 | hinweg | B2 | keresztül | pāri |
| J189201 | hierhin | B2 | ide | šurp |
| J182307 | der Kurier | B2 | futár | kurjers |
| J873586 | homosexuell | B2 | homoszexuális | homoseksuāls |
| J371011 | bewusstlos | B2 | eszméletlen | bezsamaņā |
| J304345 | lutschen | B2 | szopogat | sūkāt |
| J136967 | medizinisch | B2 | orvosi | medicīnisks |
| J899265 | vergraben | B2 | elás | aprakt |
| J260392 | der Franzose | B2 | francia | francūzis |
| J708510 | der Therapeut | B2 | terapeuta | terapeits |
| J570574 | weiterleben | B2 | tovább él | dzīvot tālāk |
| J611870 | recherchieren | B2 | kutat | pētīt |
| J734438 | die Korrektur | B2 | javítás | labojums |
| J652056 | reichlich | B2 | bőséges | bagātīgs |
| J104042 | beeindruckend | B2 | lenyűgöző | iespaidīgs |
| J137442 | entschieden | B2 | határozott | apņēmīgs |
| J126386 | rammen | B2 | beleütközik | ietriekties |
| J544716 | schubsen | B2 | lök | pagrūst |
| J123553 | igitt | B2 | fúj | fui |
| J211647 | die Mama | B2 | anya | mamma |
| J678530 | die Mafia | B2 | maffia | mafija |
| J851329 | die Schenke | B2 | csárda | krogs |
| J384785 | rummachen | B2 | smárol | skūpstīties |
| J372200 | die Meile | B2 | mérföld | jūdze |
| J386169 | professionell | B2 | professzionális | profesionāls |
| J830518 | die Crew | B2 | legénység | apkalpe |
| J608298 | riskant | B2 | kockázatos | riskants |
| J381552 | erstklassig | B2 | első osztályú | pirmklasīgs |
| J394079 | piepen | B2 | sípol | pīkstēt |
| J758623 | pur | B2 | tiszta | tīrs |
| J265433 | mittlerweile | B2 | időközben | pa to laiku |
| J865194 | zuliebe | B2 | kedvéért | kāda labad |
| J620681 | der Schuft | B2 | gazember | nelietis |
| J246341 | der Baron | B2 | báró | barons |
| J552943 | erstatten | B2 | megtérít | atlīdzināt |
| J870043 | die Kutsche | B2 | hintó | kariete |
| J622972 | der Orden | B2 | kitüntetés | ordenis |
| J315759 | der Zwang | B2 | kényszer | piespiešana |
| J653903 | woran | B2 | mire | pie kā |
| J307774 | ansonsten | B2 | egyébként | citādi |
| J496189 | das Turnier | B2 | torna | turnīrs |
| J429556 | heulen | B2 | bőg | raudāt |
| J542459 | weltweit | B2 | világszerte | pasaulē |
| J523730 | die Perle | B2 | gyöngy | pērle |
| J727303 | flehen | B2 | könyörög | lūgties |
| J830897 | wissenschaftlich | B2 | tudományos | zinātnisks |
| J274901 | vielmals | B2 | nagyon | daudzkārt |
| J684612 | provozieren | B2 | provokál | provocēt |
| J426179 | verschaffen | B2 | szerez | sagādāt |
| J732243 | die Zauberei | B2 | varázslás | burvestība |
| J745365 | himmlisch | B2 | mennyei | debešķīgs |
| J127237 | der Ranger | B2 | vadőr | mežsargs |
| J699326 | registrieren | B2 | regisztrál | reģistrēt |
| J807383 | hurra | B2 | hurrá | urā |
| J635463 | die Galaxie | B2 | galaxis | galaktika |
| J250438 | schmuggeln | B2 | csempész | kontrabandēt |
| J434048 | tragisch | B2 | tragikus | traģisks |
| J647948 | umbringen | B2 | megöl | nogalināt |
| J884071 | der Teufel | B2 | ördög | velns |
| J835602 | der Clown | B2 | bohóc | klauns |
| J840699 | beim | B2 | -nál | pie (bei + dem) |
| J127121 | der Wal | B2 | bálna | valis |
| J898522 | durchdrehen | B2 | durchdrehen | zaudēt savaldību |
| J804169 | klauen | B2 | lop | zagt |
| J166898 | das Pony | B2 | póni | ponijs |
| J118847 | ausstehen | B2 | kiáll | ciest |
| J892328 | eiskalt | B2 | jéghideg | ledusauksts |
| J936830 | vorsprechen | B2 | meghallgatásra megy | noklausīties (aktierim) |
| J618864 | hingehen | B2 | odamegy | aiziet turp |
| J334769 | die Heirat | B2 | házasság | laulības |
| J373081 | die Dankbarkeit | B2 | hála | pateicība |
| J223114 | sichergehen | B2 | megbizonyosodik | pārliecināties |
| J192176 | moralisch | B2 | erkölcsi | morāls |
| J758164 | nervig | B2 | idegesítő | kaitinošs |
| J467224 | losgehen | B2 | elkezdődik | sākties |
| J388055 | die Sicht | B2 | látótávolság | redzamība |
| J518612 | die Munition | B2 | lőszer | munīcija |
| J160294 | vorwerfen | B2 | szemére hány | pārmest |
| J515862 | die Chemikalie | B2 | vegyszer | ķīmiska viela |
| J249983 | winzig | B2 | pici | sīks |
| J333544 | der Klient | B2 | ügyfél | klients |
| J401970 | profitieren | B2 | profitál | gūt labumu |
| J538432 | ausnutzen | B2 | kihasznál | izmantot |
| J447522 | die Frequenz | B2 | frekvencia | frekvence |
| J898682 | der Champion | B2 | bajnok | čempions |
| J171760 | die Pasta | B2 | tészta | pasta (makaroni) |
| J750286 | der Prinz | B2 | herceg | princis |
| J291703 | der Astronaut | B2 | űrhajós | astronauts |
| J720793 | der Bock | B2 | bak | āzis |
| J822039 | infizieren | B2 | megfertőz | inficēt |
| J771657 | das Universum | B2 | világegyetem | Visums |
| J422758 | irgendwer | B2 | valaki | kāds |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J711906 | die Sirene | B2 | sziréna | sirēna |
| J130765 | vornehm | B2 | előkelő | cēls |
| J768652 | erstaunlich | B2 | elképesztő | pārsteidzošs |
| J189348 | abhauen | B2 | lelép | aizlaisties |
| J666557 | liebevoll | B2 | szeretetteljes | mīlošs |
| J159130 | der Trank | B2 | főzet | dzēriens |
| J301940 | loslegen | B2 | belekezd | ķerties klāt |
| J267985 | leidenschaftlich | B2 | szenvedélyes | kaislīgs |
| J846844 | der Cowboy | B2 | cowboy | kovbojs |
| J275898 | spanisch | B2 | spanyol | spāņu |
| J249514 | der Yankee | B2 | jenki • jenkijs | jenkijs |
| J964550 | die Version | B2 | változat | versija |
| J242618 | wimmern | B2 | nyöszörög | vaidēt |
| J701195 | kassieren | B2 | beszed | iekasēt |
| J789031 | ruinieren | B2 | tönkretesz | sabojāt |
| J926368 | der Butler | B2 | megold | sulainis |
| J418421 | der Knast | B2 | sitt | cietums |
| J205888 | der Dolch | B2 | tőr | duncis |
| J921775 | durchziehen | B2 | végigvisz | novest līdz galam |
| J927165 | hinkommen | B2 | odaér | nokļūt |
| J394252 | das Exemplar | B2 | példány | eksemplārs |
| J693634 | das Attentat | B2 | merénylet | atentāts |
| J524127 | die Geisel | B2 | túsz | ķīlnieks |
| J661230 | die Info | B2 | infó | informācija |
| J181204 | die Prinzessin | B2 | hercegnő | princese |
| J148797 | der Standort | B2 | helyszín | atrašanās vieta |
| J856228 | wovor | B2 | mitől | no kā |
| J628939 | die Enge | B2 | szűkösség | šaurība |
| J279799 | chinesisch | B2 | kínai | ķīniešu |
| J847950 | runterkommen | B2 | lejön | nokāpt lejā |
| J642036 | das Angesicht | B2 | arc | seja |
| J592780 | sehnen | B2 | vágyik | ilgoties |
| J790616 | naiv | B2 | naiv | naivs |
| J597526 | der Kumpel | B2 | haver | draugs |
| J226089 | ergehen | B2 | megy | klāties |
| J366469 | wegtreten | B2 | oszolj | atkāpties |
| J350606 | davonlaufen | B2 | elfut | aizbēgt |
| J844043 | ihretwegen | B2 | miatta | viņas dēļ |
| J737837 | vorgehen | B2 | eljár | rīkoties |
| J752583 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J331851 | das Visier | B2 | célzóeszköz | tēmeklis |
| J674794 | der Schwachkopf | B2 | idióta | muļķis |
| J319601 | ahnen | B2 | sejt | nojaust |
| J720001 | das Klo | B2 | vécé | tualete |
| J739167 | die Halluzination | B2 | hallucináció | halucinācija |
| J762415 | der Dolch | B2 | Dolch | duncis |
| J709639 | die Division | B2 | hadosztály | divīzija |
| J962920 | womit | B2 | mivel | ar ko |
| J474351 | auftreiben | B2 | auftreiben | sadabūt |
| J481152 | die Melodie | B2 | dallam | melodija |
| J218182 | exzellent | B2 | kiváló | izcils |
| J579673 | verflucht | B2 | átkozott | nolādēts |
| J530662 | schnattern | B2 | fecseg | pļāpāt |
| J660614 | der Tumor | B2 | daganat | audzējs |
| J882563 | weglaufen | B2 | elszalad | aizbēgt |
| J738117 | der Prophet | B2 | próféta | pravietis |
| J583770 | betreten | B2 | belép | ieiet |
| J256730 | antik | B2 | antik | antīks |
| J771390 | einzigartig | B2 | egyedülálló | unikāls |
| J992943 | bemerkenswert | B2 | figyelemre méltó | ievērojams |
| J313768 | die Medaille | B2 | érem | medaļa |
| J102532 | die Veranda | B2 | veranda | veranda |
| J772110 | heimkommen | B2 | hazajön | pārnākt mājās |
| J193180 | absehen | B2 | előre lát | paredzēt |
| J571021 | das Outfit | B2 | öltözék | tērps |
| J264384 | vorgeben | B2 | színlel | izlikties |
| J277798 | die Website | B2 | weboldal | tīmekļa vietne |
| J707663 | der Riese | B2 | óriás | milzis |
| J331019 | kontaktieren | B2 | kapcsolatba lép | sazināties |
| J294619 | quietschen | B2 | nyikorog | čīkstēt |
| J439082 | verfluchen | B2 | megátkoz | nolādēt |
| J286181 | der Tempel | B2 | templom | templis |
| J156445 | die Strategie | B2 | stratégia | stratēģija |
| J348291 | kooperieren | B2 | együttműködik | sadarboties |
| J327257 | festnehmen | B2 | letartóztat | aizturēt |
| J715279 | mitfahren | B2 | vele utazik | braukt līdzi |
| J544164 | der Pudel | B2 | uszkár | pūdelis |
| J648286 | dastehen | B2 | ott áll | stāvēt |
| J382659 | der Look | B2 | Look | izskats |
| J877202 | die Suite | B2 | Suite | luksusnumurs |
| J110395 | die Fee | B2 | tündér | feja |
| J375404 | inspirieren | B2 | inspirál | iedvesmot |
| J416334 | die Wut | B2 | düh | niknums |
| J120808 | evakuieren | B2 | kiürít | evakuēt |
| J458188 | der Araber | B2 | arab | arābs |
| J439893 | einjagen | B2 | hoz | iedvest (bailes) |
| J203014 | auffinden | B2 | megtalál | atrast |
| J890090 | zart | B2 | gyengéd | maigs |
| J783703 | die Nachbarschaft | B2 | szomszédság | apkaime |
| J640496 | der Drink | B2 | ital | dzēriens |
| J393889 | die Option | B2 | lehetőség | iespēja |
| J906406 | auslassen | B2 | kihagy | izlaist |
| J887259 | der Tower | B2 | irányítótorony | vadības tornis |
| J331626 | die Chemikalie | B2 | kiszed | ķīmiska viela |
| J259315 | aufsuchen | B2 | felkeres | apmeklēt |
| J240402 | diesmal | B2 | ezúttal | šoreiz |
| J258285 | der Bischof | B2 | püspök | bīskaps |
| J901644 | der Fluch | B2 | átok | lāsts |
| J768933 | doof | B2 | hülye | stulbs |
| J836227 | das Zeug | B2 | cucc | lietas |
| J812066 | vorgehen | B2 | eljár • rīkoties | rīkoties |
| J223163 | wobei | B2 | miközben | pie kam |
| J421562 | der Ritter | B2 | lovag | bruņinieks |
| J107722 | die Story | B2 | sztori | stāsts |
| J297227 | der Teddy | B2 | plüssmaci | rotaļu lācītis |
| J512356 | anderthalb | B2 | másfél | pusotra |
| J383993 | durchsuchen | B2 | átkutat | pārmeklēt |
| J763465 | der Ausbruch | B2 | szökés | izlaušanās |
| J512013 | lausig | B2 | vacak | nožēlojams |
| J565144 | logisch | B2 | logikus | loģisks |
| J749393 | der Baseball | B2 | baseball | beisbols |
| J397499 | der Jet | B2 | vacak | reaktīvā lidmašīna |
| J530193 | der Kater | B2 | kandúr | runcis |
| J577659 | der Zwerg | B2 | törpe | rūķis |
| J157810 | der Revolver | B2 | revolver | revolveris |
| J446551 | der Status | B2 | státusz | statuss |
| J839490 | kommunizieren | B2 | kommunikál | sazināties |
| J875523 | der Geier | B2 | keselyű | grifs |
| J281837 | der Senator | B2 | szenátor | senators |
| J825961 | der Segen | B2 | áldás | svētība |
| J539208 | fesseln | B2 | megkötöz | sasiet |
| J479733 | der Pfeil | B2 | nyíl | bulta |
| J439377 | der Football | B2 | amerikai futball | amerikāņu futbols |
| J171154 | verloren | B2 | elveszett | pazudis |
| J775689 | rumlaufen | B2 | mászkál | staigāt apkārt |
| J513833 | das Schwert | B2 | kard | zobens |
| J638469 | die Ewigkeit | B2 | együttműködik | mūžība |
| J874558 | auftauchen | B2 | felbukkan | parādīties |
| J885334 | die Patrouille | B2 | járőr | patruļa |
| J904221 | amerikanisch | B2 | amerikai | amerikāņu |
| J342613 | spirituell | B2 | spirituell | garīgs |
| J987166 | die Drohne | B2 | drón | drons |
| J524073 | der Samurai | B2 | szamuráj | samurajs |
| J678579 | die Flagge | B2 | zászló • karogs | karogs |
| J676590 | der Sumpf | B2 | mocsár | purvs |
| J507352 | englisch | B2 | angol | angļu |
| J625662 | die Emotion | B2 | érzelem | emocija |
| J403971 | der Stopp | B2 | stop | stop |
| J500605 | rauskriegen | B2 | kiszed | izdibināt |
| J432271 | selbe | B2 | ugyanaz | tas pats |
| J398042 | der Herzinfarkt | B2 | szívroham | infarkts |
| J285184 | die Karre | B2 | tragacs | vecs auto |
| J652767 | japanisch | B2 | japán | japāņu |
| J812689 | definitiv | B2 | határozottan | noteikti |
| J159632 | anschreien | B2 | rákiabál | uzkliegt |
| J944733 | bewirken | B2 | előidéz | panākt |
| J626558 | der/das Tattoo | B2 | tetoválás | tetovējums |
| J904356 | sicherlich | B2 | bizonyára | noteikti |
| J200930 | psychisch | B2 | lelki | psihisks |
| J194357 | wegnehmen | B2 | wegnehmen | atņemt |
| J296147 | enorm | B2 | óriási | milzīgs |
| J836381 | offenbaren | B2 | felfed | atklāt |
| J611819 | abschneiden | B2 | levág | nogriezt |
| J212481 | der Aufstand | B2 | felkelés | sacelšanās |
| J287581 | ausstehen | B2 | rajta | ciest |
| J910434 | hiervon | B2 | ebből | no šī |
| J389894 | mies | B2 | pocsék | slikts |
| J494472 | bluffen | B2 | blöfföl | blefot |
| J402774 | die Episode | B2 | epizód | sērija |
| J859093 | zufolge | B2 | szerint | saskaņā ar |
| J887362 | armselig | B2 | szánalmas | nožēlojams |
| J714492 | die Schublade | B2 | fiók | atvilktne |
| J622767 | der Pirat | B2 | kalóz • pirāts | pirāts |
| J436147 | das Biest | B2 | fenevad | zvērs |
| J617735 | erstmal | B2 | először | vispirms |
| J860129 | quasi | B2 | úgyszólván | tā teikt |
| J430661 | der Kommandant | B2 | parancsnok | komandieris |
| J250074 | eigenartig | B2 | különös | savāds |
| J861026 | das Ross | B2 | paripa | zirgs |
| J982143 | definieren | B2 | meghatároz | definēt |
| J650577 | das Segel | B2 | vitorla | bura |
| J409481 | der Herrscher | B2 | uralkodó | valdnieks |
| J611186 | erstellen | B2 | elkészít | izveidot |
| J964646 | der Anhang | B2 | melléklet | pielikums |
| J489806 | vorbeikommen | B2 | benéz | iegriezties |
| J807851 | obdachlos | B2 | hajléktalan | bezpajumtnieks |
| J451472 | hegen | B2 | táplál | lolot |
| J441515 | besoffen | B2 | részeg | piedzēries |
| J329354 | das Archiv | B2 | archívum | arhīvs |
| J301562 | arabisch | B2 | arab | arābu |
| J585187 | das Motto | B2 | mottó | devīze |
| J314696 | charmant | B2 | bájos | burvīgs |
| J519196 | zuschlagen | B2 | lecsap | iesist |
| J879807 | die Kommode | B2 | komód | kumode |
| J102568 | massiv | B2 | masszív | masīvs |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J805996 | vergeben | B2 | megbocsát | piedot |
| J762059 | verdorben | B2 | romlott | sabojāts |
| J801456 | verwunden | B2 | megsebesít | ievainot |
| J864821 | der Look | B2 | külső | izskats |
| J868220 | wollen | B2 | akar | gribēt |
| J916599 | bewaffnen | B2 | felfegyverez | apbruņot |
| J301162 | verschonen | B2 | megkímél | saudzēt |
| J432131 | ducken | B2 | lebukik | pieliekties |
| J140429 | gigantisch | B2 | gigantikus | gigantisks |
| J149160 | adoptieren | B2 | örökbe fogad | adoptēt |
| J122177 | der Gouverneur | B2 | kormányzó | gubernators |
| J539835 | heikel | B2 | kényes | delikāts |
| J205597 | die Reichweite | B2 | hatótávolság | sniedzamība |
| J643519 | widerfahren | B2 | történik vele | notikt (ar kādu) |
| J654791 | das Experiment | B2 | kísérlet | eksperiments |
| J345526 | die Villa | B2 | villa | villa |
| J872266 | der Kardinal | B2 | bíboros | kardināls |
| J980960 | die Schublade | B2 | fiók • atvilktne | atvilktne |
| J913063 | worauf | B2 | mire | uz ko |
| J848016 | ausrechnen | B2 | kiszámít | aprēķināt |
| J741799 | zerbrechen | B2 | eltörik | saplīst |
| J800777 | basieren | B2 | alapul | balstīties |
| J521942 | angucken | B2 | megnéz | apskatīt |
| J118768 | die Lektion | B2 | lecke | mācība |
| J219786 | ungern | B2 | kelletlenül | negribīgi |
| J927236 | aufbauen | B2 | felépít | uzbūvēt |
| J627897 | der Yankee | B2 | jenki | jenkijs |
| J286556 | der Zauberer | B2 | varázsló | burvis |
| J271198 | taugen | B2 | jó valamire | derēt |
| J213057 | der Applaus | B2 | taps | aplausi |
| J319474 | beschneiden | B2 | megmetsz | apgriezt |
| J483814 | biologisch | B2 | biológiai | bioloģisks |
| J593864 | rausholen | B2 | kivesz | izvilkt ārā |
| J244058 | britisch | B2 | brit | britu |
| J742263 | auffliegen | B2 | lebukik | tikt atklātam |
| J243076 | die Galaxie | B2 | galaxis • galaktika | galaktika |
| J292479 | das Anwesen | B2 | birtok | muiža |
| J959899 | ermorden | B2 | meggyilkol | noslepkavot |
| J498832 | wiehern | B2 | nyerít | zviegt |
| J195075 | engagieren | B2 | szerződtet | angažēt |
| J105100 | pinkeln | B2 | pisil | čurāt |
| J827774 | der Karton | B2 | kartondoboz | kartona kaste |
| J626461 | reingehen | B2 | bemegy | ieiet iekšā |
| J813543 | die Uhrzeit | B2 | időpont | pulksteņa laiks |
| J973575 | durchstehen | B2 | kibír | izturēt |
| J272000 | der Amerikaner | B2 | amerikai | amerikānis |
| J740373 | aufsteigen | B2 | felemelkedik | pacelties |
| J807671 | hinlegen | B2 | letesz | nolikt |
| J914595 | der Abdruck | B2 | lenyomat | nospiedums |
| J377018 | ticken | B2 | ketyeg | tikšķēt |
| J114152 | loswerden | B2 | megszabadul | tikt vaļā |
| J457394 | der Chauffeur | B2 | sofőr | šoferis |
| J962453 | der Psychopath | B2 | pszichopata | psihopāts |
| J553112 | wegkommen | B2 | elszabadul | tikt prom |
| J472222 | ausbrechen | B2 | megszökik | izbēgt |
| J911449 | der Hintern | B2 | fenék | dibens |
| J945677 | der Kram | B2 | kacat | krāmi |
| J928854 | ausflippen | B2 | kiborul | zaudēt savaldību |
| J786701 | genetisch | B2 | genetikai | ģenētisks |
| J361540 | zur | B2 | -hoz | uz (zu + der) |
| J990546 | der Spion | B2 | kém | spiegs |
| J731107 | voreilig | B2 | elhamarkodott | pārsteidzīgs |
| J571654 | zurecht | B2 | joggal | pareizi |
| J970083 | wiederkommen | B2 | visszajön | atnākt atpakaļ |
| J390845 | aktivieren | B2 | aktivál | aktivizēt |
| J794363 | staatlich | B2 | állami | valsts |
| J715847 | schwindlig | B2 | szédülő | reibonīgs |
| J813237 | erschaffen | B2 | teremt | radīt |
| J646161 | vereinen | B2 | egyesít | apvienot |
| J269176 | das Profil | B2 | profil | profils |
| J358375 | irisch | B2 | ír | īru |
| J948728 | drunter | B2 | alatta | apakšā |
| J656434 | der Besitz | B2 | birtok | īpašums |
| J956894 | abgefahren | B2 | őrült | traks (sarunvalodā) |
| J199705 | die Predigt | B2 | prédikáció | sprediķis |
| J508368 | ausleihen | B2 | kölcsönvesz | aizņemties |
| J646020 | aua | B2 | jaj | ai |
| J913126 | flirten | B2 | perspektíva | flirtēt |
| J779957 | der Priester | B2 | pap | priesteris |
| J169120 | die Trompete | B2 | trombita | trompete |
| J272990 | anspannen | B2 | megfeszít | sasprindzināt |
| J336048 | misstrauisch | B2 | gyanakvó | neuzticīgs |
| J268402 | die Einsamkeit | B2 | magány | vientulība |
| J416587 | keineswegs | B2 | semmiképp | nekādā ziņā |
| J329674 | ausrauben | B2 | kirabol | aplaupīt |
| J450668 | mexikanisch | B2 | mexikói | meksikāņu |
| J714985 | schnallen | B2 | kapcsol | saprast (sarunvalodā) |
| J193959 | die Suite | B2 | lakosztály | luksusnumurs |
| J613467 | wund | B2 | sebes | ievainots |
| J881119 | ernennen | B2 | kinevez | iecelt |
| J841923 | plagen | B2 | gyötör | mocīt |
| J134594 | wiedergutmachen | B2 | jóvátesz | izlabot |
| J812807 | der Kommissar | B2 | felügyelő | komisārs |
| J285897 | der Graf | B2 | gróf | grāfs |
| J735043 | der Farmer | B2 | farmer | fermeris |
| J387651 | der Sektor | B2 | szektor | sektors |
| J253804 | der Transporter | B2 | kisteherautó | furgons |
| J824758 | ausfindig | B2 | felkutat | atrodams (ausfindig machen) |
| J651214 | die Bestie | B2 | fenevad | zvērs |
| J403006 | der Master | B2 | mesterképzés | maģistra grāds |
| J783389 | der Marsch | B2 | menetelés | maršs |
| J543274 | der Feigling | B2 | gyáva | gļēvulis |
| J690641 | ohnehin | B2 | amúgy is | tā kā tā |
| J221759 | der Wolf | B2 | farkas | vilks |
| J207916 | katholisch | B2 | katolikus | katolisks |
| J489375 | abwischen | B2 | letöröl | noslaucīt |
| J388480 | mitspielen | B2 | részt vesz | spēlēt līdzi |
| J205736 | bedauerlich | B2 | sajnálatos | nožēlojams |
| J277346 | antreten | B2 | elfoglal | stāties (amatā) |
| J612553 | die Konzentration | B2 | koncentráció | koncentrēšanās |
| J213611 | die Klippe | B2 | szikla | klints |
| J560740 | der Schurke | B2 | gonosztevő | nelietis |
| J270869 | der Altar | B2 | oltár | altāris |
| J233680 | reinlegen | B2 | átver | piemānīt |
| J809908 | klarmachen | B2 | tisztáz | izskaidrot |
| J472296 | die Staffel | B2 | Staffel | sezona (seriāla) |
| J371290 | aufbringen | B2 | előteremt | sagādāt |
| J754566 | die Ausschau | B2 | kémlelés | raudzīšanās |
| J331151 | die Substanz | B2 | anyag | viela |
| J744082 | wegwerfen | B2 | kidob | izmest |
| J580724 | der Impuls | B2 | impulzus | impulss |
| J213248 | vorfahren | B2 | vorfahren | piebraukt |
| J173702 | der Pool | B2 | medence | baseins |
| J687687 | egoistisch | B2 | önző | egoistisks |
| J242167 | die Suche | B2 | keresés | meklēšana |
| J857181 | die Zelle | B2 | cella | kamera |
| J566049 | der Clown | B2 | megőriz | klauns |
| J636001 | das Set | B2 | készlet | komplekts |
| J279239 | die Ranch | B2 | farm | rančo |
| J237251 | klappern | B2 | zörög | klabēt |
| J878723 | bestens | B2 | kitűnően | vislabāk |
| J960151 | vorerst | B2 | egyelőre | pagaidām |
| J154449 | beeindruckt | B2 | lenyűgözött | iespaidots |
| J549328 | anfassen | B2 | megérint | pieskarties |
| J669210 | hinsetzen | B2 | leül | apsēsties |
| J471038 | der Cent | B2 | cent | cents |
| J317710 | der Premierminister | B2 | miniszterelnök | premjerministrs |
| J803362 | besorgt | B2 | aggódó | norūpējies |
| J553768 | der Gewinner | B2 | győztes | uzvarētājs |
| J872623 | der Hit | B2 | sláger | hits |
| J639215 | krass | B2 | durva | krass |
| J134238 | die Invasion | B2 | invázió | iebrukums |
| J400831 | die Statue | B2 | szobor | statuja |
| J429973 | hinfahren | B2 | odautazik | aizbraukt turp |
| J811009 | der Freak | B2 | különc | dīvainis |
| J489819 | programmieren | B2 | programoz | programmēt |
| J299791 | aufwachsen | B2 | felnő | uzaugt |
| J140524 | der Mandant | B2 | ügyfél | klients (advokāta) |
| J297143 | entgehen | B2 | elkerül | izvairīties |
| J833181 | die Pest | B2 | pestis | mēris |
| J201169 | der Krach | B2 | zaj | troksnis |
| J767198 | der Japaner | B2 | japán | japānis |
| J100586 | aufbewahren | B2 | megőriz | glabāt |
| J927215 | sexuell | B2 | szexuális | seksuāls |
| J742121 | italienisch | B2 | italienisch | itāļu |
| J918484 | ausreden | B2 | végigmond | izrunāties |
| J329338 | die Zivilisation | B2 | civilizáció | civilizācija |
| J299663 | der Anblick | B2 | látvány | skats |
| J871291 | drauf | B2 | rajta | virsū |
| J520882 | die Magd | B2 | szolgálólány | kalpone |
| J546790 | weitermachen | B2 | folytat | turpināt |
| J736351 | aufsetzen | B2 | feltesz | uzlikt |
| J617540 | schnappen | B2 | elkap | sagrābt |
| J673637 | der Komplize | B2 | bűntárs | līdzdalībnieks |
| J718502 | der Knecht | B2 | szolga | kalps |
| J757407 | einfangen | B2 | elfog | noķert |
| J684782 | einmalig | B2 | egyszeri | vienreizējs |
| J727472 | anstatt | B2 | ahelyett | tā vietā |
| J452268 | der Diener | B2 | szolga | kalps |
| J123773 | der Fang | B2 | fogás | loms |
| J681253 | der Check | B2 | ellenőrzés | pārbaude |
| J189481 | christlich | B2 | keresztény | kristīgs |
| J252592 | fies | B2 | gonosz | nejauks |
| J698228 | anvertrauen | B2 | rábíz | uzticēt |
| J920690 | die Depression | B2 | depresszió | depresija |
| J520787 | die Wende | B2 | fordulat | pagrieziens |
| J571083 | einbauen | B2 | beépít | iebūvēt |
| J846136 | dramatisch | B2 | drámai | dramatisks |
| J678939 | der Junior | B2 | ifjabb | juniors |
| J930371 | verdecken | B2 | eltakar | aizsegt |
| J886887 | weitergehen | B2 | továbbmegy | iet tālāk |
| J921605 | wehren | B2 | védekezik | aizstāvēties |
| J581435 | spendieren | B2 | fizet | izmaksāt |
| J406973 | pervers | B2 | perverz | perverss |
| J371775 | soweit | B2 | amennyire | ciktāl |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J449370 | der Henker | B2 | hóhér | bende |
| J971130 | fernhalten | B2 | távol tart | turēt pa gabalu |
| J183694 | das Monster | B2 | szörny | briesmonis |
| J199002 | der Psychiater | B2 | pszichiáter | psihiatrs |
| J107593 | der Eindringling | B2 | betolakodó | iebrucējs |
| J767592 | der Terrorist | B2 | terrorista | terorists |
| J515776 | flippen | B2 | pénzt feldob | uzsist (monētu) |
| J504033 | anheuern | B2 | felbérel | nolīgt |
| J674018 | reinkommen | B2 | bejön | ienākt |
| J447974 | die Legende | B2 | legenda | leģenda |
| J633770 | der Reiz | B2 | vonzerő | pievilcība |
| J249544 | erstechen | B2 | leszúr | nodurt |
| J960890 | auftreiben | B2 | felhajt | sadabūt |
| J263170 | vormachen | B2 | megmutat | parādīt priekšā |
| J813581 | wegnehmen | B2 | elvesz | atņemt |
| J523158 | woraus | B2 | miből | no kā |
| J145463 | der Charme | B2 | báj | šarms |
| J393381 | aufdecken | B2 | leleplez | atklāt |
| J845614 | neidisch | B2 | irigy | skaudīgs |
| J193539 | das Privileg | B2 | kiváltság | privilēģija |
| J396152 | herbringen | B2 | idehoz | atnest šurp |
| J769144 | die Wirklichkeit | B2 | valóság | īstenība |
| J135111 | der Tiger | B2 | tigris | tīģeris |
| J958330 | der Sensor | B2 | érzékelő | sensors |
| J490301 | weggehen | B2 | elmegy | aiziet |
| J154110 | der Raub | B2 | rablás | laupīšana |
| J818515 | der Knabe | B2 | fiú | zēns |
| J370284 | vorbeischauen | B2 | benéz | ienākt ciemos |
| J929820 | zusammenarbeiten | B2 | együttműködik | sadarboties |
| J411166 | der Inspektor | B2 | felügyelő | inspektors |
| J313281 | der Abschaum | B2 | söpredék | padibenes |
| J156402 | die Allianz | B2 | szövetség | alianse |
| J297081 | nachkommen | B2 | utánajön | nākt pakaļ |
| J224364 | hinbringen | B2 | elvisz | aiznest |
| J866506 | die Phase | B2 | fázis | fāze |
| J284499 | hiermit | B2 | ezennel | ar šo |
| J590985 | die Auszeit | B2 | szünet | pārtraukums |
| J906617 | unfassbar | B2 | hihetetlen | neaptverams |
| J940075 | der Euro | B2 | euró | eiro |
| J557186 | rauslassen | B2 | kienged | izlaist ārā |
| J743313 | der Zauber | B2 | varázslat | burvība |
| J897371 | der Zaun | B2 | kerítés | žogs |
| J985835 | letztendlich | B2 | végső soron | galu galā |
| J939760 | italienisch | B2 | olasz | itāļu |
| J871090 | die Flagge | B2 | zászló | karogs |
| J942458 | das Schicksal | B2 | sors | liktenis |
| J650461 | identisch | B2 | azonos | identisks |
| J410419 | das Komitee | B2 | bizottság | komiteja |
| J389977 | der Rebell | B2 | lázadó | dumpinieks |
| J473753 | das Tausend | B2 | ezer | tūkstotis |
| J426726 | die Mutti | B2 | anyu | mammīte |
| J833314 | das Wrack | B2 | roncs | vraks |
| J532354 | der Wahnsinn | B2 | őrület | neprāts |
| J156401 | antun | B2 | tesz | nodarīt |
| J308006 | benennen | B2 | elnevez | nosaukt |
| J795457 | hoffnungslos | B2 | reménytelen | bezcerīgs |
| J635274 | rauskommen | B2 | kijön | iznākt ārā |
| J535551 | zerrissen | B2 | szakadt | saplēsts |
