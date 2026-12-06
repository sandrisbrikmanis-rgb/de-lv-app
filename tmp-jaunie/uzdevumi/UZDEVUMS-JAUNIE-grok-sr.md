# UZDEVUMS: serbu (SR) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/sr.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — SERBU (SR).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta serbu valoda, EKAVICA, LATĪŅU raksts (ne kirilica). Darbības vārds — nenoteiksme. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J472684 | das Ausland | A1 | inozemstvo | ārzemes |
| J415318 | woher | A1 | odakle | no kurienes |
| J786463 | der Arbeitsplatz | A1 | radno mesto | darbavieta |
| J378705 | später | A1 | kasnije | vēlāk |
| J508630 | die Ehefrau | A1 | supruga | sieva |
| J427269 | kriegen | A1 | dobiti | dabūt |
| J253166 | die Entschuldigung | A1 | izvinjenje | atvainošanās |
| J127457 | wohin | A1 | kuda | uz kurieni |
| J462339 | die Praxis | A1 | ordinacija | ārsta prakse |
| J895731 | das Baby | A1 | beba | zīdainis |
| J901927 | zahlen | A1 | platiti | maksāt |
| J265057 | der Opa | A1 | deda | vectētiņš |
| J660921 | man | A1 | čovek | (vispārīgs teikuma priekšmets) |
| J750174 | mitkommen | A1 | poći s | nākt līdzi |
| J356665 | der Finne | A1 | Finac | soms |
| J989254 | wir | A1 | mi | mēs |
| J967185 | die Oma | A1 | baka | vecmāmiņa |
| J498855 | ausmachen | A1 | ugasiti | izslēgt |
| J454887 | die Disco | A1 | disko | diskotēka |
| J262007 | der Ausflug | A1 | izlet | ekskursija |
| J882448 | plus | A1 | plus | plus |
| J948385 | der Hausmann | A1 | domaćin | mājsaimnieks |
| J375547 | die Aussage | A1 | izjava | apgalvojums |
| J985596 | ausfüllen | A1 | ispuniti | aizpildīt |
| J328512 | das Doppelzimmer | A1 | dvokrevetna soba | divvietīgs numurs |
| J922740 | aussehen | A1 | izgledati | izskatīties |
| J490788 | die Papiere | A1 | dokumenti | dokumenti |
| J655999 | Finnland | A1 | Finska | Somija |
| J181155 | duschen | A1 | tuširati se | iet dušā |
| J357380 | das Studium | A1 | studij | studijas |
| J172809 | der Vermieter | A1 | stanodavac | izīrētājs |
| J571041 | der Ausländer | A1 | stranac | ārzemnieks |
| J455697 | die Freizeit | A1 | slobodno vreme | brīvais laiks |
| J574433 | das Geburtsjahr | A1 | godina rođenja | dzimšanas gads |
| J713489 | das Hobby | A1 | hobi | hobijs |
| J523186 | die Durchsage | A1 | radno mesto | paziņojums pa skaļruni |
| J786643 | mitbringen | A1 | doneti | atnest līdzi |
| J439863 | der Türke | A1 | Turčin | turks |
| J855590 | die Woche | A1 | nedelja | nedēļa |
| J684874 | die Ansage | A1 | najava | paziņojums |
| J676322 | minus | A1 | minus | mīnus |
| J437991 | daneben | A1 | pokraj toga | blakus |
| J519695 | Mexiko | A1 | Meksiko | Meksika |
| J161508 | der Mexikaner | A1 | Meksikanac | meksikānis |
| J461711 | abfliegen | A1 | odleteti | izlidot |
| J715441 | das Frühjahr | A1 | proljeće | pavasaris |
| J879325 | das Einzelzimmer | A1 | jednokrevetna soba | vienvietīgs numurs |
| J914159 | überweisen | A1 | dobiti | pārskaitīt |
| J777550 | Deutschland | A1 | Nemačka | Vācija |
| J635635 | das Praktikum | A1 | zatvoreno | prakse |
| J427130 | das Praktikum | A1 | praksa | prakse |
| J402724 | hallo | A1 | zdravo | sveiki |
| J170477 | tschüss | A1 | zdravo | atā |
| J678941 | einkaufen | A1 | kupovati | iepirkties |
| J659239 | der Ehemann | A1 | suprug | vīrs |
| J287948 | geöffnet | A1 | otvoreno | atvērts |
| J749268 | möchten | A1 | željeti | vēlēties |
| J122410 | der Test | A1 | test | tests |
| J332493 | wunderbar | A1 | divan | brīnišķīgs |
| J924558 | das Fahrrad | A1 | bicikl | velosipēds |
| J859144 | die Fahrkarte | A1 | karta | braukšanas biļete |
| J204940 | geschlossen | A1 | zatvoreno | slēgts |
| J570100 | die Zeitung | A1 | novine | avīze |
| J238661 | die Finnin | A1 | Finkinja | soma |
| J106857 | buchstabieren | A1 | spelovati | nosaukt pa burtiem |
| J343248 | kriegen | A1 | dobiti • dabūt | dabūt |
| J644157 | der Verkäufer | A1 | prodavac | pārdevējs |
| J114598 | die Wohnung | A1 | stan | dzīvoklis |
| J978896 | der/die Erwachsene | A1 | odrasla osoba | pieaugušais |
| J477977 | das Wort | A1 | reč | vārds |
| J194039 | überweisen | A1 | uplatiti | pārskaitīt |
| J810605 | der Familienname | A1 | prezime | uzvārds |
| J303401 | die Hausaufgabe | A1 | domaći zadatak | mājasdarbs |
| J459071 | der/die Deutsche | A1 | Nemac | vācietis |
| J414186 | circa | A1 | otprilike | apmēram |
| J476993 | die Auskunft | A1 | informacija | uzziņa |
| J173720 | danke | A1 | hvala | paldies |
| J549609 | die Durchsage | A1 | obaveštenje preko razglasa | paziņojums pa skaļruni |
| J424490 | wohnen | A1 | stanovati | dzīvot |
| J123124 | das Apartment | A1 | apartman | apartaments |
| J556713 | der Geburtsort | A1 | mesto rođenja | dzimšanas vieta |
| J863203 | der Ausgang | A1 | izlaz | izeja |
| J649275 | ankreuzen | A1 | označiti krstićem | atzīmēt ar krustiņu |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J992686 | der Name | A2 | ime | vārds (personas) |
| J320461 | diskutieren | A2 | raspravljati | diskutēt |
| J147259 | der Stadtplan | A2 | plan grada | pilsētas plāns |
| J694570 | der Ehepartner | A2 | bračni partner | laulātais draugs |
| J176434 | die Wolke | A2 | oblak | mākonis |
| J280343 | vorn | A2 | spreda | priekšā |
| J950191 | das Poster | A2 | plakat | plakāts |
| J134681 | samstags | A2 | subotom | sestdienās |
| J658404 | preiswert | A2 | jeftin | izdevīgs |
| J840528 | der Techniker | A2 | tehničar | tehniķis |
| J860021 | chatten | A2 | raspakovati | čatot |
| J162976 | die Wurst | A2 | kobasica | desa |
| J622997 | die Fundsachen | A2 | izgubljene stvari | atrastās mantas |
| J729500 | beantworten | A2 | odgovoriti na | atbildēt |
| J720877 | der Hamburger | A2 | hamburger | hamburgers |
| J833940 | chatten | A2 | čavrljati | čatot |
| J469558 | der Österreicher | A2 | Austrijanac | austrietis |
| J200586 | der Sportplatz | A2 | sportsko igralište | sporta laukums |
| J471810 | buchen | A2 | rezervisati | rezervēt |
| J270971 | kontrollieren | A2 | kontrolisati | pārbaudīt |
| J794677 | leidtun | A2 | žao biti | būt žēl |
| J549092 | der Fahrplan | A2 | vozni red | kustības saraksts |
| J197482 | die Zeitschrift | A2 | časopis | žurnāls |
| J585667 | nebenan | A2 | u susedstvu | blakus |
| J743320 | das Projekt | A2 | projekat | projekts |
| J588036 | der Polizist | A2 | policajac | policists |
| J392613 | der Zettel | A2 | ceduljica | zīmīte |
| J503966 | das Zentrum | A2 | središte | centrs |
| J102478 | das Tablet | A2 | tablet | planšetdators |
| J762145 | der Fotoapparat | A2 | fotoaparat | fotoaparāts |
| J423122 | zeigen | A2 | pokazati | rādīt |
| J414153 | der Auszubildender | A2 | pripravnik | māceklis |
| J375306 | der Babysitter | A2 | bebisiterka | aukle |
| J716085 | der Mechaniker | A2 | mehaničar | mehāniķis |
| J563289 | der Umzug | A2 | selidba | pārcelšanās |
| J935066 | surfen | A2 | surfovati | sērfot |
| J216705 | die Geldbörse | A2 | novčanik | maks |
| J398918 | das Konzert | A2 | koncert | koncerts |
| J116211 | das Radio | A2 | radio | radio |
| J235044 | aufregend | A2 | uzbudljiv | aizraujošs |
| J624644 | nächste | A2 | sljedeći | nākamais |
| J259485 | das Wohnzimmer | A2 | dnevna soba | dzīvojamā istaba |
| J724476 | die Ermäßigung | A2 | popust | atlaide |
| J521851 | fantastisch | A2 | fantastičan | fantastisks |
| J432751 | der/das Laptop | A2 | laptop | klēpjdators |
| J206113 | planen | A2 | planirati | plānot |
| J828238 | die Nudel | A2 | rezanac | nūdele |
| J758593 | sonntags | A2 | nedeljom | svētdienās |
| J658850 | dienstags | A2 | utorkom | otrdienās |
| J893188 | Österreich | A2 | Austrija | Austrija |
| J325458 | raus | A2 | van | ārā |
| J651135 | der Witz | A2 | vic | joks |
| J192497 | sportlich | A2 | sportski | sportisks |
| J164892 | die Baustelle | A2 | gradilište | būvlaukums |
| J141427 | der Motorroller | A2 | skuter | motorollers |
| J542104 | wirklich | A2 | stvarno | tiešām |
| J129849 | der Krimi | A2 | kriminalistički roman | detektīvfilma |
| J768853 | das Festival | A2 | festival | festivāls |
| J921202 | basteln | A2 | praviti rukotvorine | meistarot |
| J568018 | wenigstens | A2 | barem | vismaz |
| J846025 | der Rundgang | A2 | obilazak | apskates gājiens |
| J798377 | die Verspätung | A2 | kašnjenje | kavēšanās |
| J219570 | österreichisch | A2 | austrijski | austriešu |
| J523508 | sympathisch | A2 | simpatičan | simpātisks |
| J257956 | das Stockwerk | A2 | sprat | stāvs |
| J642638 | typisch | A2 | tipičan | tipisks |
| J556967 | der Zahn | A2 | zub | zobs |
| J941047 | die Grippe | A2 | gripa | gripa |
| J414200 | ausruhen | A2 | odmoriti se | atpūsties |
| J919437 | die Ermäßigung | A2 | popust • atlaide | atlaide |
| J536470 | die Ahnung | A2 | slutnja | nojauta |
| J727186 | der Star | A2 | zvezda | zvaigzne |
| J716999 | fotografieren | A2 | fotografisati | fotografēt |
| J294075 | außer | A2 | osim | izņemot |
| J767969 | stressig | A2 | stresan | saspringts |
| J136274 | das Team | A2 | tim | komanda |
| J704624 | die Ausbildung | A2 | obrazovanje | izglītība |
| J574309 | luxemburgisch | A2 | luksemburški | luksemburgiešu |
| J776843 | renovieren | A2 | renovirati | remontēt |
| J161967 | die Gabel | A2 | viljuška | dakša |
| J359364 | die Kenntnisse | A2 | znanje | zināšanas |
| J785853 | das Taschengeld | A2 | džeparac | kabatas nauda |
| J899034 | das Schlafzimmer | A2 | spavaća soba | guļamistaba |
| J625227 | das Zelt | A2 | šator | telts |
| J946762 | donnerstags | A2 | četvrtkom | ceturtdienās |
| J220068 | schweizerisch | A2 | švajcarski | šveiciešu |
| J190787 | das Quiz | A2 | kviz | viktorīna |
| J486731 | blöd | A2 | glup | stulbs |
| J116944 | der Wunsch | A2 | želja | vēlēšanās |
| J824268 | der Supermarkt | A2 | supermarket | lielveikals |
| J817940 | montags | A2 | ponedeljkom | pirmdienās |
| J349047 | der Krankenpfleger | A2 | medicinski tehničar | medbrālis |
| J653562 | der Tipp | A2 | savet | padoms |
| J411391 | der Schweizer | A2 | Švajcarac | šveicietis |
| J191227 | beantworten | A2 | zub | atbildēt |
| J212173 | komisch | A2 | čudan | dīvains |
| J679652 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J714786 | witzig | A2 | duhovit | asprātīgs |
| J342468 | ausgeben | A2 | potrošiti | tērēt |
| J484102 | vorher | A2 | pre | iepriekš |
| J743463 | die Zahl | A2 | broj | skaitlis |
| J394109 | der/das Blog | A2 | blog | blogs |
| J512911 | wünschen | A2 | željeti | vēlēt |
| J586113 | der Winter | A2 | zima | ziema |
| J784222 | der Handwerker | A2 | zanatlija | amatnieks |
| J583463 | der Club | A2 | klub | klubs |
| J405771 | hoffentlich | A2 | nadam se | cerams |
| J970562 | der Workshop | A2 | radionica | darbnīca |
| J613452 | der Luxemburger | A2 | Luksemburžanin | luksemburgietis |
| J804523 | viermal | A2 | četiri puta | četras reizes |
| J277758 | romantisch | A2 | romantičan | romantisks |
| J928856 | Europa | A2 | Evropa | Eiropa |
| J900495 | auspacken | A2 | raspakovati | izsaiņot |
| J162220 | beenden | A2 | završiti | pabeigt |
| J292326 | online | A2 | onlajn | tiešsaistē |
| J137837 | freitags | A2 | petkom | piektdienās |
| J325902 | raus | A2 | van • ārā | ārā |
| J730254 | das Rezept | A2 | recept | recepte |
| J519782 | das Produkt | A2 | proizvod | produkts |
| J724000 | ausgehen | A2 | izaći | iziet (izklaidēties) |
| J844389 | die Reinigung | A2 | hemijsko čišćenje | ķīmiskā tīrītava |
| J441704 | der Angestellter | A2 | zaposleni | darbinieks |
| J452668 | der/das Link | A2 | link | saite |
| J561601 | die Süßigkeiten | A2 | slatkiši | saldumi |
| J938798 | die Ampel | A2 | semafor | luksofors |
| J205837 | samstags | A2 | subotom • sestdienās | sestdienās |
| J728885 | die Suppe | A2 | supa | zupa |
| J249650 | als | A2 | kao | kā |
| J621514 | mittwochs | A2 | sredom | trešdienās |
| J211506 | der Arbeitstag | A2 | radni dan | darbdiena |
| J595624 | super | A2 | super | lielisks |
| J557135 | das Wohnzimmer | A2 | van | dzīvojamā istaba |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J512201 | ängstlich | B1 | plašljiv | bailīgs |
| J487071 | die Wiederholung | B1 | ponavljanje | atkārtojums |
| J965134 | der Faktor | B1 | faktor | faktors |
| J615566 | garantieren | B1 | garantovati | garantēt |
| J240741 | das Tram | B1 | tramvaj | tramvajs |
| J954129 | cool | B1 | kul | forši |
| J145464 | abheben | B1 | podići | izņemt (naudu) |
| J615110 | der Fachmann | B1 | stručnjak | speciālists |
| J968545 | spazieren | B1 | šetati | pastaigāties |
| J697335 | die Nachhilfe | B1 | privatni časovi | privātstundas |
| J977628 | der Architekt | B1 | arhitekta | arhitekts |
| J255918 | national | B1 | nacionalni | nacionāls |
| J525791 | die Jugendherberge | B1 | omladinski hostel | jauniešu viesnīca |
| J591764 | wahnsinnig | B1 | lud | traks |
| J261583 | die Vermittlung | B1 | posredovanje | starpniecība |
| J956591 | der Lerner | B1 | učenik | apguvējs |
| J379941 | vormittags | B1 | prepodne | priekšpusdienā |
| J729919 | der Geldautomat | B1 | bankomat | bankomāts |
| J611828 | präsentieren | B1 | predstaviti | prezentēt |
| J112398 | das Dessert | B1 | desert | deserts |
| J777824 | der Abfalleimer | B1 | kanta za đubre | atkritumu tvertne |
| J612036 | gleichfalls | B1 | također | tāpat arī jums |
| J284986 | der Strafzettel | B1 | kazna • soda kvīts | soda kvīts |
| J467722 | die Betreuung | B1 | briga | aprūpe |
| J751766 | der Manager | B1 | menadžer | menedžeris |
| J581425 | zusagen | B1 | pristati | piekrist |
| J122441 | Daten | B1 | podaci | dati |
| J307345 | ankündigen | B1 | najaviti | paziņot |
| J211931 | der Schreck | B1 | strah | izbīlis |
| J288951 | der Bundespräsident | B1 | savezni predsednik | federālais prezidents |
| J742174 | staubsaugen | B1 | usisavati | sūkt putekļus |
| J354630 | die Show | B1 | šou | šovs |
| J153289 | das Zertifikat | B1 | certifikat | sertifikāts |
| J489259 | die Mobilität | B1 | mobilnost | mobilitāte |
| J633662 | die Bestätigung | B1 | potvrda | apstiprinājums |
| J454923 | die Wirtschaft | B1 | privreda | saimniecība |
| J716780 | reduzieren | B1 | smanjiti | samazināt |
| J360828 | die Vermietung | B1 | priključiti | izīrēšana |
| J970312 | vorne | B1 | spreda | priekšā |
| J538459 | der Gehsteig | B1 | trotoar | ietve |
| J359277 | zurechtkommen | B1 | snaći se | tikt galā |
| J286287 | abwärts | B1 | nadolje | lejup |
| J845812 | zuschauen | B1 | gledati | skatīties |
| J493337 | die Ausfahrt | B1 | izlaz | izbrauktuve |
| J823545 | das Modul | B1 | modul | modulis |
| J529433 | ausrichten | B1 | preneti | nodot (ziņu) |
| J588249 | voneinander | B1 | jedan od drugoga | vienam no otra |
| J822671 | okay | B1 | u redu | labi |
| J972605 | zählen | B1 | brojati | skaitīt |
| J720179 | ausschließen | B1 | isključiti | izslēgt |
| J819572 | das Smartphone | B1 | pametni telefon | viedtālrunis |
| J663031 | betreuen | B1 | brinuti se | aprūpēt |
| J908221 | installieren | B1 | instalirati | instalēt |
| J298421 | der Rechner | B1 | računar | dators |
| J547485 | die Vermittlung | B1 | danju | starpniecība |
| J930130 | genauso | B1 | jednako tako • tieši tāpat | tieši tāpat |
| J119917 | runterwerfen | B1 | baciti dolje | nomest lejā |
| J879388 | der Bundesrat | B1 | Savezni savet | Bundesrāts |
| J812311 | betrunken | B1 | pijan | piedzēries |
| J528696 | entsorgen | B1 | zbrinuti | utilizēt |
| J115378 | der Transport | B1 | prevoz | transports |
| J201324 | der Anbieter | B1 | pružalac usluga | pakalpojumu sniedzējs |
| J426451 | theoretisch | B1 | teoretski | teorētisks |
| J547000 | der Krankenwagen | B1 | hitna pomoć | ātrā palīdzība |
| J697591 | vorhin | B1 | malopre | nupat |
| J552366 | die Couch | B1 | kauč | dīvāns |
| J381009 | abwaschen | B1 | prati suđe | mazgāt traukus |
| J121829 | der Beleg | B1 | račun | čeks |
| J982227 | schminken | B1 | šminkati se | grimēties |
| J739988 | das Kraftfahrzeug | B1 | motorno vozilo | mehāniskais transportlīdzeklis |
| J392248 | zählen | B1 | brojati • skaitīt | skaitīt |
| J449065 | live | B1 | uživo | tiešraidē |
| J894039 | die Tradition | B1 | tradicija | tradīcija |
| J693903 | statistisch | B1 | statistički | statistisks |
| J739438 | die Vermietung | B1 | iznajmljivanje | izīrēšana |
| J485109 | der Tourismus | B1 | turizam | tūrisms |
| J416574 | der Elefant | B1 | slon | zilonis |
| J830727 | spüren | B1 | osetiti | sajust |
| J717540 | das Erlebnis | B1 | doživljaj | piedzīvojums |
| J518978 | der Bikini | B1 | danju | bikini |
| J835813 | die Tastatur | B1 | tastatura | tastatūra |
| J673339 | die Zutaten | B1 | sastojci | sastāvdaļas |
| J311661 | mittags | B1 | u podne | pusdienlaikā |
| J297307 | der Laster | B1 | kamion | kravas automašīna |
| J570321 | die Wissenschaft | B1 | nauka | zinātne |
| J406191 | die Fachfrau | B1 | stručnjakinja | speciāliste |
| J948678 | irgendwann | B1 | jednom | kādreiz |
| J113247 | unheimlich | B1 | jeziv | baismīgs |
| J619408 | die Fortbildung | B1 | usavršavanje | kvalifikācijas celšana |
| J393820 | die Biologie | B1 | biologija | bioloģija |
| J169679 | das Abonnement | B1 | pretplata | abonements |
| J362717 | die Fußgängerzone | B1 | pešačka zona | gājēju zona |
| J980499 | der Ukrainer | B1 | Ukrajinac | ukrainis |
| J601878 | das Forum | B1 | forum | forums |
| J541228 | das Lexikon | B1 | enciklopedija | enciklopēdija |
| J574222 | der Lift | B1 | lift | lifts |
| J140184 | kopieren | B1 | kopirati | kopēt |
| J899131 | die Kindertagesstätte | B1 | vrtić | bērnudārzs |
| J879036 | speziell | B1 | poseban | īpašs |
| J842811 | der Intensivkurs | B1 | intenzivni kurs | intensīvais kurss |
| J322963 | die Gitarre | B1 | gitara | ģitāra |
| J193215 | die Technologie | B1 | tehnologija | tehnoloģija |
| J753176 | verschmutzen | B1 | zagaditi | piesārņot |
| J922356 | der Akku | B1 | baterija | akumulators |
| J183308 | das Mountainbike | B1 | brdski bicikl | kalnu velosipēds |
| J107325 | anschaffen | B1 | nabaviti | iegādāties |
| J882569 | der Alltag | B1 | svakodnevica | ikdiena |
| J463843 | das Golf | B1 | golf | golfs |
| J584173 | auseinander | B1 | razdvojeno | šķirti |
| J874570 | worüber | B1 | o čemu | par ko |
| J860137 | der/die Tote | B1 | mrtvac | mirušais |
| J412547 | das Buffet | B1 | švedski stol | bufete |
| J841305 | begeistert | B1 | oduševljen | sajūsmināts |
| J312930 | abbiegen | B1 | skrenuti | nogriezties |
| J234724 | städtisch | B1 | gradski | pilsētas |
| J887960 | die Planung | B1 | planiranje | plānošana |
| J768425 | die Entlassung | B1 | otkaz | atlaišana |
| J856181 | wiederholt | B1 | više puta | atkārtoti |
| J506673 | die City | B1 | središte grada | pilsētas centrs |
| J706849 | die Metropole | B1 | metropola • metropole | metropole |
| J572436 | virtuell | B1 | kada | virtuāls |
| J606697 | normalerweise | B1 | obično | parasti |
| J633077 | zahlreich | B1 | brojan | daudzi |
| J169843 | die Anwältin | B1 | advokatica | advokāte |
| J101963 | das Mobiltelefon | B1 | mobilni telefon | mobilais tālrunis |
| J791001 | die Übersetzung | B1 | prevod | tulkojums |
| J236099 | pauschal | B1 | paušalni | kopumā |
| J882992 | der Umweltschutz | B1 | zaštita životne sredine | vides aizsardzība |
| J265292 | sinnvoll | B1 | smislen | jēgpilns |
| J763145 | die Zweitsprache | B1 | drugi jezik | otrā valoda |
| J710584 | der Unternehmer | B1 | preduzetnik | uzņēmējs |
| J817088 | das Müsli | B1 | musli | musli |
| J525299 | konsumieren | B1 | konzumirati | patērēt |
| J654302 | anerkennen | B1 | priznati | atzīt |
| J406337 | das Verkehrszeichen | B1 | prometni znak | ceļa zīme |
| J505675 | tippen | B1 | kucati | rakstīt (uz tastatūras) |
| J447915 | der Verlierer | B1 | gubitnik | zaudētājs |
| J594923 | nirgendwo | B1 | nigde | nekur |
| J823322 | die Halbpension | B1 | polupansion | pusiepansija |
| J402272 | die Zeile | B1 | redak | rinda |
| J868178 | die Reklame | B1 | reklama | reklāma |
| J818434 | Ukraine | B1 | Ukrajina | Ukraina |
| J508310 | die Mahnung | B1 | opomena | atgādinājums (par parādu) |
| J538169 | das Jahrtausend | B1 | milenijum | gadu tūkstotis |
| J451306 | neulich | B1 | nedavno | nesen |
| J548311 | der Bundeskanzler | B1 | savezni kancelar | federālais kanclers |
| J481347 | aufwachen | B1 | probuditi se | pamosties |
| J587742 | die Wanderung | B1 | planinarenje | pārgājiens |
| J116376 | die Präsentation | B1 | prezentacija | prezentācija |
| J206866 | die Mülltonne | B1 | kanta za đubre | atkritumu konteiners |
| J986448 | spazieren | B1 | šetati • pastaigāties | pastaigāties |
| J731452 | aufschreiben | B1 | zapisati | pierakstīt |
| J547476 | anschließen | B1 | priključiti | pieslēgt |
| J698039 | der Song | B1 | pesma | dziesma |
| J264939 | absolut | B1 | apsolutno | absolūti |
| J452437 | rechtlich | B1 | pravni | juridisks |
| J549800 | wirken | B1 | delovati | iedarboties |
| J950711 | der Friede | B1 | mir | miers |
| J924000 | der Verbrecher | B1 | poslati imejl | noziedznieks |
| J864270 | zugehen | B1 | odvijati se | notikt |
| J674370 | die Kindertagesstätte | B1 | isključiti | bērnudārzs |
| J660590 | die Überstunde | B1 | prekovremeni sat | virsstunda |
| J472077 | stilistisch | B1 | stilistički | stilistisks |
| J381038 | waagerecht | B1 | vodoravan | horizontāls |
| J223410 | zelten | B1 | kampovati | dzīvot teltī |
| J784433 | flexibel | B1 | fleksibilan | elastīgs |
| J235720 | befriedigend | B1 | zadovoljavajući | apmierinošs |
| J804882 | alternativ | B1 | alternativan | alternatīvs |
| J294764 | der Einfall | B1 | ideja | ideja |
| J196896 | die Distanz | B1 | udaljenost | attālums |
| J738818 | einschließlich | B1 | uključujući • ieskaitot | ieskaitot |
| J617238 | die Lehrstelle | B1 | mesto za šegrta | mācekļa vieta |
| J108691 | die Erhöhung | B1 | povećanje | paaugstinājums |
| J788995 | passiv | B1 | pasivan | pasīvs |
| J208770 | die Türkei | B1 | Turska | Turcija |
| J760212 | der Respekt | B1 | poštovanje | cieņa |
| J609681 | der Killer | B1 | ubojica | slepkava |
| J316488 | die Realität | B1 | stvarnost | realitāte |
| J908481 | der Tourismus | B1 | pesma | tūrisms |
| J312555 | die Kneipe | B1 | kafana | krogs |
| J727868 | die Zeugin | B1 | svedokinja | lieciniece |
| J923583 | hupen | B1 | trubiti | taurēt |
| J409388 | Schweiz | B1 | Švajcarska | Šveice |
| J520343 | ausdrucken | B1 | ispisati | izdrukāt |
| J833945 | die DVD | B1 | DVD | DVD |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J459213 | die Versichertenkarte | B1 | kartica zdravstvenog osiguranja | apdrošināšanas karte |
| J759455 | digital | B1 | digitalan | digitāls |
| J260037 | die Überweisung | B1 | bankovni transfer | pārskaitījums |
| J283864 | die Statistik | B1 | statistika | statistika |
| J373590 | die Theorie | B1 | teorija | teorija |
| J634774 | dauernd | B1 | stalno | nepārtraukti |
| J114070 | die Sauce | B1 | sos | mērce |
| J931627 | der Pinguin | B1 | pingvin | pingvīns |
| J404431 | hinterher | B1 | posle | pēc tam |
| J995055 | maximal | B1 | najviše | maksimāli |
| J402141 | der Einbruch | B1 | provala | ielaušanās |
| J798473 | genauso | B1 | jednako tako | tieši tāpat |
| J995883 | virtuell | B1 | virtuelan | virtuāls |
| J161201 | gucken | B1 | gledati | skatīties |
| J702139 | das Alphabet | B1 | abeceda | alfabēts |
| J605788 | der Kontinent | B1 | kontinent | kontinents |
| J338863 | die Forschung | B1 | istraživanje | pētniecība |
| J154516 | gewöhnt | B1 | naviknut | pieradis |
| J367647 | fällig | B1 | dospio | maksājams |
| J211676 | der Klick | B1 | klik | klikšķis |
| J353167 | salzig | B1 | slan | sāļš |
| J636180 | die Feuerwehr | B1 | vatrogasci | ugunsdzēsēji |
| J976262 | anzeigen | B1 | prijaviti | ziņot (policijai) |
| J347564 | feucht | B1 | vlažan | mitrs |
| J402341 | ausfallen | B1 | otpasti | nenotikt |
| J178483 | das Steak | B1 | odrezak | steiks |
| J953532 | die Zange | B1 | klešta | knaibles |
| J884974 | die Metropole | B1 | metropola | metropole |
| J423362 | zukünftig | B1 | budući | nākotnes |
| J587984 | das Prost | B1 | živeli | prieka! |
| J765379 | das Trinkgeld | B1 | bakšiš | dzeramnauda |
| J816583 | taub | B1 | gluv | kurls |
| J295901 | die Arbeitsstelle | B1 | radno mesto | darbavieta |
| J382051 | die Förderung | B1 | podrška | atbalsts |
| J698971 | zuständig | B1 | nadležan | atbildīgs |
| J418243 | die Aushilfe | B1 | pomoćni radnik | palīgstrādnieks |
| J842846 | außen | B1 | vani | ārpusē |
| J381596 | der Migrant | B1 | migrant | migrants |
| J283011 | violett | B1 | ljubičast | violets |
| J951970 | rauf | B1 | gore | augšā |
| J961972 | der Hausmeister | B1 | domar | apsaimniekotājs |
| J536382 | kritisch | B1 | kritičan | kritisks |
| J643182 | der Tagesablauf | B1 | dnevni raspored | dienas kārtība |
| J247314 | die Berufsschule | B1 | stručna škola | arodskola |
| J958025 | das Netzwerk | B1 | mreža | tīkls |
| J673148 | fair | B1 | pošten | godīgs |
| J435866 | Tierpark | B1 | zoološki vrt | zooloģiskais dārzs |
| J319424 | beruflich | B1 | profesionalan | profesionāls |
| J842952 | zugänglich | B1 | pristupačan | pieejams |
| J920079 | der Wissenschaftler | B1 | naučnik | zinātnieks |
| J706610 | die Bedienungsanleitung | B1 | uputstvo za upotrebu | lietošanas instrukcija |
| J611403 | die Terrasse | B1 | terasa | terase |
| J816282 | twittern | B1 | tvitovati | tvītot |
| J824810 | der Strafzettel | B1 | kazna | soda kvīts |
| J528387 | das Souvenir | B1 | suvenir | suvenīrs |
| J739142 | abonnieren | B1 | pretplatiti se | abonēt |
| J894452 | die Klassenarbeit | B1 | pismeni zadatak | kontroldarbs |
| J603195 | wütend | B1 | besan | nikns |
| J193502 | der Anspruch | B1 | pravo | prasība |
| J278729 | das Hilfsmittel | B1 | pomagalo | palīglīdzeklis |
| J289199 | der Hersteller | B1 | proizvođač | ražotājs |
| J347534 | die Zahncreme | B1 | pasta za zube | zobu pasta |
| J137495 | die Besprechung | B1 | sastanak | apspriede |
| J134302 | die Enttäuschung | B1 | razočaranje | vilšanās |
| J589744 | die Betriebsrätin | B1 | članica radničkog veća | uzņēmuma padomes locekle |
| J827885 | die Umfrage | B1 | anketa | aptauja |
| J154571 | der Bürgermeister | B1 | gradonačelnik | mērs |
| J205342 | die Recherche | B1 | istraživanje | izpēte |
| J326572 | hinweisen | B1 | upozoriti | norādīt |
| J308871 | vorhaben | B1 | nameravati | plānot |
| J861538 | die Veranstaltung | B1 | priredba | pasākums |
| J568476 | der Protest | B1 | protest | protests |
| J193803 | die Reportage | B1 | reportaža | reportāža |
| J700710 | die Milliarde | B1 | milijarda | miljards |
| J346645 | das Cola | B1 | kola | kola |
| J946317 | die Mittelschule | B1 | srednja škola | vidusskola |
| J378572 | beantragen | B1 | podneti zahtev | pieprasīt |
| J877778 | begrenzt | B1 | ograničen | ierobežots |
| J663743 | chic | B1 | elegantan | elegants |
| J745519 | der Sozialarbeiter | B1 | socijalni radnik | sociālais darbinieks |
| J226390 | der Trend | B1 | trend | tendence |
| J614125 | der Metzger | B1 | mesar | miesnieks |
| J360958 | der/die Kranke | B1 | bolesnik | slimnieks |
| J545441 | verliebt | B1 | zaljubljen | iemīlējies |
| J210963 | ausreichend | B1 | dovoljan | pietiekams |
| J641672 | die Struktur | B1 | struktura | struktūra |
| J917191 | traditionell | B1 | tradicionalan | tradicionāls |
| J228604 | das Kennzeichen | B1 | registarska tablica | numura zīme |
| J313586 | ukrainisch | B1 | ukrajinski | ukraiņu |
| J852421 | wohl | B1 | verovatno | laikam |
| J142407 | der Betreuer | B1 | staratelj | aprūpētājs |
| J992343 | der Praktikant | B1 | pripravnik | praktikants |
| J970287 | lila | B1 | ljubičast | violets |
| J739258 | die Rufnummer | B1 | telefonski broj | tālruņa numurs |
| J175178 | finanziell | B1 | finansijski | finansiāls |
| J152854 | die Rückmeldung | B1 | povratna informacija | atgriezeniskā saite |
| J738464 | das Zeichen | B1 | znak | zīme |
| J205969 | die Zutaten | B1 | sastojci • sastāvdaļas | sastāvdaļas |
| J198503 | bloggen | B1 | pisati blog | rakstīt blogu |
| J115870 | der Azubi | B1 | pripravnik | māceklis |
| J442767 | die Fantasie | B1 | mašta | fantāzija |
| J544587 | der/die Studierende | B1 | student | students |
| J589437 | der/das Terminal | B1 | terminal | terminālis |
| J168442 | die Uniform | B1 | uniforma | uniforma |
| J521512 | worum | B1 | o čemu | par ko |
| J595267 | die Integration | B1 | integracija | integrācija |
| J637897 | die Müllabfuhr | B1 | odvoz đubreta | atkritumu izvešana |
| J418908 | der Kloß | B1 | knedla | klimpa |
| J835316 | die Konkurrenz | B1 | konkurencija | konkurence |
| J475099 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J312106 | anhaben | B1 | imati na sebi | būt mugurā |
| J400026 | der Bauernhof | B1 | farma | lauku sēta |
| J746609 | die Reservierung | B1 | rezervacija | rezervācija |
| J316478 | der Spot | B1 | reklamni spot | reklāmas klips |
| J536167 | vergnügt | B1 | veseo | jautrs |
| J206369 | der Ausdruck | B1 | izraz | izteiciens |
| J192632 | die Zustimmung | B1 | saglasnost | piekrišana |
| J153415 | die Verabredung | B1 | dogovor | tikšanās |
| J396596 | das Golfspiel | B1 | igra golfa | golfa spēle |
| J147069 | das Haustier | B1 | kućni ljubimac | mājdzīvnieks |
| J906665 | die Wirkung | B1 | učinak | iedarbība |
| J529748 | realistisch | B1 | realističan | reālistisks |
| J557329 | spätestens | B1 | najkasnije | vēlākais |
| J341311 | Wunder | B1 | čudo | brīnums |
| J287109 | feststehen | B1 | biti utvrđen | būt noteiktam |
| J748601 | das Taschentuch | B1 | maramica | kabatlakats |
| J955012 | hochladen | B1 | učitati | augšupielādēt |
| J948292 | selber | B1 | sam | pats |
| J170588 | die Begründung | B1 | obrazloženje | pamatojums |
| J305142 | korrigieren | B1 | ispraviti | labot |
| J497378 | die Wolle | B1 | vuna | vilna |
| J513257 | einzahlen | B1 | uplatiti | iemaksāt |
| J542247 | der Nationalfeiertag | B1 | državni praznik | valsts svētki |
| J188419 | ausländisch | B1 | strani | ārzemju |
| J101749 | die Badewanne | B1 | kada | vanna |
| J910027 | der Ketschup | B1 | kečap | kečups |
| J467174 | der Kopierer | B1 | fotokopir aparat | kopētājs |
| J732637 | die Einzahlung | B1 | uplata | iemaksa |
| J398505 | Medien | B1 | mediji | plašsaziņas līdzekļi |
| J745940 | der Übersetzer | B1 | prevodilac | tulkotājs |
| J413028 | der Mieter | B1 | stanar | īrnieks |
| J237147 | unterschiedlich | B1 | različit | atšķirīgs |
| J427540 | die Therapie | B1 | terapija | terapija |
| J834391 | zumindest | B1 | barem | vismaz |
| J111565 | die Qualifikation | B1 | kvalifikacija | kvalifikācija |
| J241792 | die Annonce | B1 | oglas | sludinājums |
| J550355 | die Zahlung | B1 | plaćanje | maksājums |
| J170285 | geschieden | B1 | razveden | šķīries |
| J118380 | die Unterstützung | B1 | podrška | atbalsts |
| J832416 | die Personalien | B1 | osobni podaci | personas dati |
| J145812 | voraussichtlich | B1 | verovatno | paredzams |
| J550895 | erkältet | B1 | prehlađen | saaukstējies |
| J690397 | die Steckdose | B1 | utičnica | kontaktligzda |
| J400849 | die Wunde | B1 | rana | brūce |
| J745536 | verpflegen | B1 | hraniti | ēdināt |
| J168332 | die Ausgabe | B1 | izdanje | izdevums |
| J123531 | die Mathe | B1 | matematika | matemātika |
| J159277 | der Radfahrer | B1 | biciklist | velosipēdists |
| J841125 | ungewöhnlich | B1 | neobičan | neparasts |
| J541899 | das Tennis | B1 | tenis | teniss |
| J486632 | anschnallen | B1 | vezati se | piesprādzēties |
| J733703 | umso | B1 | utoliko | jo |
| J942152 | der Profi | B1 | profesionalac | profesionālis |
| J320218 | tagsüber | B1 | danju | dienā |
| J189457 | der Radfahrer | B1 | delovati | velosipēdists |
| J520633 | operieren | B1 | operisati | operēt |
| J410848 | die Zeichnung | B1 | crtež | zīmējums |
| J396944 | der Pfleger | B1 | negovatelj | kopējs |
| J188594 | der Verbrecher | B1 | zločinac | noziedznieks |
| J509562 | der Minister | B1 | ministar | ministrs |
| J909068 | die Türkei | B1 | Turska • Turcija | Turcija |
| J594079 | googeln | B1 | guglati | meklēt Google |
| J299589 | die Methode | B1 | metoda | metode |
| J773318 | der Kunststoff | B1 | plastika | plastmasa |
| J772363 | die Akademie | B1 | akademija | akadēmija |
| J874133 | schick | B1 | elegantan | elegants |
| J371570 | die Broschüre | B1 | brošura | brošūra |
| J751053 | die Überzeugung | B1 | ubeđenje | pārliecība |
| J111664 | das Girokonto | B1 | tekući račun | norēķinu konts |
| J666718 | viertens | B1 | četvrto | ceturtkārt |
| J413499 | minimal | B1 | minimalan | minimāls |
| J379552 | der Umtausch | B1 | zamena | apmaiņa |
| J343722 | vermissen | B1 | nedostajati | ilgoties |
| J718999 | die Zahncreme | B1 | pasta za zube • zobu pasta | zobu pasta |
| J231327 | ausreichen | B1 | biti dovoljan | pietikt |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J146463 | die Entscheidung | B1 | odluka | lēmums |
| J816281 | der Kursleiter | B1 | predavač na kursu | kursa vadītājs |
| J588997 | siezen | B1 | obraćati se sa Vi | uzrunāt ar „Sie” |
| J848481 | kaputtmachen | B1 | pokvariti | salauzt |
| J511269 | die Teilzeit | B1 | nepuno radno vreme | nepilna slodze |
| J249622 | der Wohnort | B1 | mesto stanovanja | dzīvesvieta |
| J941537 | die Schulden | B1 | dugovi | parādi |
| J731023 | ausschließlich | B1 | isključivo | tikai |
| J511261 | abmachen | B1 | dogovoriti | vienoties |
| J303809 | interkulturell | B1 | obično | starpkultūru |
| J546577 | türkisch | B1 | turski | turku |
| J261590 | zentral | B1 | središnji | centrāls |
| J881391 | sämtliche | B1 | svi | visi |
| J718313 | der Einbrecher | B1 | provalnik | kramplauzis |
| J710969 | die Erholung | B1 | odmor | atpūta |
| J796175 | das Wörterbuch | B1 | rečnik | vārdnīca |
| J332442 | interkulturell | B1 | međukulturni | starpkultūru |
| J783105 | zuordnen | B1 | pridružiti | piekārtot |
| J182906 | das Studio | B1 | studio | studija |
| J731151 | überprüfen | B1 | proveriti | pārbaudīt |
| J725766 | der Wirt | B1 | krčmar | krodzinieks |
| J132010 | öfter | B1 | češće | biežāk |
| J288981 | die Unterlagen | B1 | dokumentacija | dokumenti |
| J578683 | die Fortsetzung | B1 | nastavak | turpinājums |
| J830253 | konservativ | B1 | konzervativan | konservatīvs |
| J659453 | zerstören | B1 | uništiti | iznīcināt |
| J585151 | der Moderator | B1 | voditelj | vadītājs (raidījuma) |
| J369957 | Reform | B1 | reforma | reforma |
| J290655 | das Abo | B1 | pretplata | abonements |
| J883281 | die Diskothek | B1 | diskoteka | diskotēka |
| J257465 | ernsthaft | B1 | ozbiljan | nopietns |
| J978790 | der Profisportler | B1 | profesionalni sportaš | profesionāls sportists |
| J778562 | beruflich | B1 | profesionalan • profesionāls | profesionāls |
| J491496 | der Zeitpunkt | B1 | trenutak | brīdis |
| J399527 | ankündigen | B1 | najaviti • paziņot | paziņot |
| J784251 | der Swimmingpool | B1 | bazen | peldbaseins |
| J423802 | der Ingenieur | B1 | inženjer | inženieris |
| J324824 | der Notruf | B1 | hitni poziv | ārkārtas izsaukums |
| J529055 | dekorieren | B1 | ukrasiti | dekorēt |
| J297476 | das Sandwich | B1 | sendvič | sviestmaize |
| J225441 | das Verständnis | B1 | razumevanje | sapratne |
| J809602 | die Plattform | B1 | platforma | platforma |
| J598052 | regional | B1 | regionalni | reģionāls |
| J811655 | der Antwortbogen | B1 | list za odgovore | atbilžu lapa |
| J319962 | farbig | B1 | šaren | krāsains |
| J142536 | die Trennung | B1 | rastanak | šķiršanās |
| J891488 | der Anrufbeantworter | B1 | telefonska sekretarica | automātiskais atbildētājs |
| J911343 | der Snack | B1 | grickalica | uzkoda |
| J419410 | das Waschmittel | B1 | deterdžent | mazgāšanas līdzeklis |
| J754499 | soviel | B1 | koliko | cik |
| J389729 | zusätzlich | B1 | dodatni | papildu |
| J191505 | tanken | B1 | natočiti gorivo | uzpildīt degvielu |
| J254702 | die Forderung | B1 | zahtev | prasība |
| J904158 | die Grafik | B1 | grafika | grafika |
| J292320 | die Vollzeit | B1 | puno radno vreme | pilna slodze |
| J870240 | einschließlich | B1 | uključujući | ieskaitot |
| J330845 | der Knödel | B1 | knedla | klimpa |
| J584821 | der Rabatt | B1 | popust | atlaide |
| J690440 | das Suchtmittel | B1 | sredstvo ovisnosti | atkarību izraisoša viela |
| J534479 | das Mineralwasser | B1 | mineralna voda | minerālūdens |
| J535591 | die Fitness | B1 | fitnes | fitness |
| J636329 | die Wunde | B1 | rana • brūce | brūce |
| J370803 | mailen | B1 | poslati imejl | sūtīt e-pastu |
| J235126 | ansprechen | B1 | osloviti | uzrunāt |
| J737568 | die Überraschung | B1 | iznenađenje | pārsteigums |
| J612619 | der Wohnsitz | B1 | prebivalište | dzīvesvieta (deklarētā) |
| J136048 | die Unterhaltung | B1 | razgovor | saruna |
| J149599 | inklusive | B1 | uključujući | ieskaitot |
| J395485 | nützen | B1 | koristiti | noderēt |
| J936382 | die Übernachtung | B1 | noćenje | nakšņošana |
| J981561 | strafbar | B1 | kažnjiv | sodāms |
| J309002 | der Zeuge | B1 | svedok | liecinieks |
| J835355 | sodass | B1 | tako da | tā ka |
| J136070 | die Zahnbürste | B1 | četkica za zube | zobu birste |
| J932757 | die Infektion | B1 | infekcija | infekcija |
| J668963 | die Software | B1 | softver | programmatūra |
| J401363 | jeweils | B1 | svaki put | katrreiz |
| J287907 | die Software | B1 | softver • programmatūra | programmatūra |
| J470925 | der Bikini | B1 | bikini | bikini |
| J511193 | das Hühnchen | B1 | piletina | cālis |
| J555897 | das Amt | B1 | kancelarija | iestāde |
| J887301 | Ostsee | B1 | Baltičko more | Baltijas jūra |
| J346089 | die Ausnahme | B1 | izuzetak | izņēmums |
| J617947 | jederzeit | B1 | u bilo koje vreme | jebkurā laikā |
| J386603 | die Kommunikation | B1 | komunikacija | saziņa |
| J770946 | der Steward | B1 | stjuard | stjuarts |
| J216212 | der/das Plastik | B1 | plastika | plastmasa |
| J356647 | die Migration | B1 | migracija | migrācija |
| J582577 | genehmigen | B1 | odobriti | atļaut |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J383193 | der Jude | B2 | Jevrejin | ebrejs |
| J731655 | die Suche | B2 | potraga | meklēšana |
| J886157 | ablaufen | B2 | odvijati se | noritēt |
| J853706 | losgehen | B2 | početi | sākties |
| J976388 | der Bandit | B2 | razbojnik | bandīts |
| J241582 | festnehmen | B2 | uhapsiti | aizturēt |
| J430604 | der Wolf | B2 | vuk | vilks |
| J928524 | ausliefern | B2 | izručiti | izdot |
| J304478 | das Segel | B2 | jedro | bura |
| J887051 | anfassen | B2 | dodirnuti | pieskarties |
| J717878 | der/das Radar | B2 | radar | radars |
| J312149 | die Website | B2 | veb-sajt | tīmekļa vietne |
| J159384 | worauf | B2 | na što | uz ko |
| J743193 | das Anzeichen | B2 | znak | pazīme |
| J592646 | die Legende | B2 | legenda | leģenda |
| J945369 | zehn | B2 | deset | desmit |
| J813292 | der Pfeil | B2 | strela | bulta |
| J492014 | das Visier | B2 | nišan | tēmeklis |
| J578795 | die Perspektive | B2 | perspektiva | perspektīva |
| J262533 | anstatt | B2 | umesto | tā vietā |
| J273309 | quasi | B2 | takoreći | tā teikt |
| J520423 | die Vision | B2 | vizija | vīzija |
| J550667 | der Dollar | B2 | dolar | dolārs |
| J155075 | die Witwe | B2 | udovica • atraitne | atraitne |
| J832279 | sichergehen | B2 | uveriti se | pārliecināties |
| J571591 | ausrasten | B2 | pobesneti | zaudēt savaldību |
| J913233 | der Amerikaner | B2 | Amerikanac | amerikānis |
| J950863 | identisch | B2 | istovetan | identisks |
| J121106 | deaktivieren | B2 | deaktivirati | deaktivizēt |
| J273506 | abwischen | B2 | obrisati | noslaucīt |
| J550285 | ansonsten | B2 | inače | citādi |
| J292060 | kontaktieren | B2 | kontaktirati | sazināties |
| J727270 | der Ermittler | B2 | istražitelj | izmeklētājs |
| J359977 | das Kokain | B2 | kokain | kokaīns |
| J321674 | diesmal | B2 | ovaj put | šoreiz |
| J216626 | die Perle | B2 | biser | pērle |
| J190340 | die Mutti | B2 | mama | mammīte |
| J207089 | winzig | B2 | sićušan | sīks |
| J461590 | chinesisch | B2 | kineski | ķīniešu |
| J728597 | leidenschaftlich | B2 | strastven | kaislīgs |
| J742794 | die Villa | B2 | vila | villa |
| J630850 | hilfreich | B2 | koristan | noderīgs |
| J276572 | der Herzog | B2 | vojvoda | hercogs |
| J614890 | vormachen | B2 | pokazati | parādīt priekšā |
| J314310 | ausreden | B2 | završiti govor | izrunāties |
| J768086 | wollen | B2 | hteti | gribēt |
| J572646 | der Informant | B2 | doušnik | informators |
| J877822 | psychologisch | B2 | psihološki | psiholoģisks |
| J115439 | der Alkoholiker | B2 | alkoholičar | alkoholiķis |
| J838413 | zurecht | B2 | s pravom | pareizi |
| J411275 | der Krach | B2 | buka | troksnis |
| J309957 | kassieren | B2 | naplatiti | iekasēt |
| J716069 | die Zelle | B2 | ćelija | kamera |
| J591790 | der Marsch | B2 | marš | maršs |
| J625820 | das Motel | B2 | motel | motelis |
| J981681 | weswegen | B2 | zašto | kāpēc |
| J811950 | widerfahren | B2 | dogoditi se | notikt (ar kādu) |
| J419449 | das Nickerchen | B2 | dremež | snauda |
| J687861 | der Admiral | B2 | admiral | admirālis |
| J549902 | drauf | B2 | na tome | virsū |
| J355268 | durchstehen | B2 | izdržati | izturēt |
| J266294 | die Heiligkeit | B2 | svetost | svētums |
| J855474 | erschaffen | B2 | stvoriti | radīt |
| J952889 | stundenlang | B2 | satima | stundām ilgi |
| J383631 | wovon | B2 | od čega | no kā |
| J158682 | die Invasion | B2 | invazija | iebrukums |
| J138964 | drunter | B2 | ispod | apakšā |
| J791085 | der Prophet | B2 | prorok | pravietis |
| J609074 | der Besitz | B2 | posed | īpašums |
| J895996 | andermal | B2 | drugi put | citreiz |
| J552929 | das Tausend | B2 | hiljada | tūkstotis |
| J732176 | zuschlagen | B2 | udariti | iesist |
| J408384 | die Sicht | B2 | vidljivost | redzamība |
| J739535 | dramatisch | B2 | dramatičan | dramatisks |
| J786635 | eingreifen | B2 | intervenisati | iejaukties |
| J283105 | der Drink | B2 | piće | dzēriens |
| J123164 | neidisch | B2 | zavidan | skaudīgs |
| J537076 | physisch | B2 | fizički | fizisks |
| J817127 | charmant | B2 | šarmantan | burvīgs |
| J577976 | der Impuls | B2 | poticaj | impulss |
| J707955 | der Herrscher | B2 | vladar | valdnieks |
| J523584 | klarmachen | B2 | razjasniti | izskaidrot |
| J462017 | hingehen | B2 | otići tamo | aiziet turp |
| J855882 | der Look | B2 | izgled | izskats |
| J124608 | der Samurai | B2 | samuraj | samurajs |
| J748635 | verhungern | B2 | umreti od gladi | nomirt badā |
| J936482 | der Pirat | B2 | pirat | pirāts |
| J110900 | schmuggeln | B2 | švercovati | kontrabandēt |
| J390522 | hegen | B2 | gajiti | lolot |
| J549707 | wundervoll | B2 | predivan | brīnišķīgs |
| J626618 | magisch | B2 | čaroban | maģisks |
| J420455 | womit | B2 | čime | ar ko |
| J525096 | der Assistent | B2 | asistent | asistents |
| J653860 | die Dimension | B2 | dimenzija | dimensija |
| J970321 | der Segen | B2 | blagoslov | svētība |
| J505430 | vorerst | B2 | zasad | pagaidām |
| J855018 | mitfahren | B2 | voziti se s • braukt līdzi | braukt līdzi |
| J327245 | vielmals | B2 | puno | daudzkārt |
| J847109 | griechisch | B2 | grčki | grieķu |
| J394993 | arabisch | B2 | arapski | arābu |
| J648573 | der Henker | B2 | dželat | bende |
| J838687 | flehen | B2 | preklinjati | lūgties |
| J964232 | der Hai | B2 | morski pas • haizivs | haizivs |
| J886145 | enorm | B2 | ogroman | milzīgs |
| J327960 | das Meeting | B2 | sastanak | sanāksme |
| J485466 | futtern | B2 | klopati | ēst (sarunvalodā) |
| J509405 | die Unschuld | B2 | nevinost | nevainība |
| J274805 | die Depression | B2 | depresija | depresija |
| J181696 | die Frequenz | B2 | frekvencija | frekvence |
| J562525 | kooperieren | B2 | surađivati | sadarboties |
| J134657 | die Fee | B2 | vila | feja |
| J114028 | die Karre | B2 | krntija | vecs auto |
| J815084 | der Gouverneur | B2 | guverner | gubernators |
| J356617 | die Wirklichkeit | B2 | stvarnost • īstenība | īstenība |
| J218998 | egoistisch | B2 | sebičan | egoistisks |
| J709938 | der Brite | B2 | Britanac | brits |
| J612338 | quitt | B2 | kvit | kvit |
| J434334 | die Story | B2 | priča | stāsts |
| J713898 | zuliebe | B2 | radi | kāda labad |
| J753304 | mitfahren | B2 | voziti se s | braukt līdzi |
| J646318 | die Sirene | B2 | sirena | sirēna |
| J353833 | hiermit | B2 | ovime | ar šo |
| J593377 | amerikanisch | B2 | američki | amerikāņu |
| J114208 | besoffen | B2 | pijan | piedzēries |
| J355506 | aufgrund | B2 | zbog | sakarā ar |
| J287051 | der Bischof | B2 | biskup | bīskaps |
| J401464 | woraus | B2 | jadan | no kā |
| J381580 | herbringen | B2 | doneti ovamo | atnest šurp |
| J979769 | das Turnier | B2 | turnir | turnīrs |
| J528023 | der Yankee | B2 | Jenki | jenkijs |
| J225540 | anschreien | B2 | vikati na | uzkliegt |
| J348894 | der Bock | B2 | jarac | āzis |
| J587509 | der Gestank | B2 | smrad | smirdoņa |
| J594868 | biologisch | B2 | biološki | bioloģisks |
| J477625 | vorgehen | B2 | postupati | rīkoties |
| J288338 | ausflippen | B2 | poludeti | zaudēt savaldību |
| J896222 | bedrohlich | B2 | preteći | draudīgs |
| J494792 | die Crew | B2 | posada | apkalpe |
| J139982 | der Psychiater | B2 | psihijatar | psihiatrs |
| J564815 | aufwachsen | B2 | odrasti | uzaugt |
| J907625 | schiefgehen | B2 | poći po zlu | neizdoties |
| J324511 | die Magd | B2 | sluškinja | kalpone |
| J752319 | auftauchen | B2 | pojaviti se • parādīties | parādīties |
| J697403 | das Set | B2 | komplet • komplekts | komplekts |
| J435045 | heulen | B2 | plakati | raudāt |
| J411481 | der Angreifer | B2 | napadač | uzbrucējs |
| J296598 | bestens | B2 | izvrsno | vislabāk |
| J160573 | der Diamant | B2 | dijamant | dimants |
| J885995 | die Enge | B2 | tesnost | šaurība |
| J139117 | selbe | B2 | isti | tas pats |
| J491620 | technisch | B2 | tehnički | tehnisks |
| J848844 | russisch | B2 | ruski | krievu |
| J295633 | heikel | B2 | škakljiv | delikāts |
| J854488 | der Cent | B2 | cent | cents |
| J148899 | klammern | B2 | grčevito se držati | pieķerties |
| J679398 | der Farmer | B2 | farmer | fermeris |
| J298300 | die Zivilisation | B2 | civilizacija | civilizācija |
| J304870 | zerbrechen | B2 | razbiti se | saplīst |
| J725002 | der Transporter | B2 | kombi | furgons |
| J988511 | die Kompanie | B2 | četa | rota |
| J774049 | pervers | B2 | perverzan | perverss |
| J340359 | ticken | B2 | kucati | tikšķēt |
| J518434 | rauskommen | B2 | izaći | iznākt ārā |
| J986385 | die Ressource | B2 | resurs | resurss |
| J428975 | erstaunlich | B2 | neverovatan | pārsteidzošs |
| J155027 | freigeben | B2 | osloboditi | atbrīvot |
| J356121 | das Profil | B2 | profil | profils |
| J385055 | zusammenbrechen | B2 | srušiti se | sabrukt |
| J301334 | christlich | B2 | hrišćanski | kristīgs |
| J160304 | lesbisch | B2 | lezbijski • lesbisks | lesbisks |
| J279418 | irgendetwas | B2 | nešto | kaut kas |
| J662720 | zusammenhalten | B2 | držati se zajedno • turēties kopā | turēties kopā |
| J184127 | der Zentimeter | B2 | centimetar | centimetrs |
| J962218 | der Clown | B2 | klaun | klauns |
| J326740 | die Medaille | B2 | medalja | medaļa |
| J166779 | heutzutage | B2 | danas | mūsdienās |
| J759532 | ausrechnen | B2 | izračunati | aprēķināt |
| J287762 | das Geschrei | B2 | vika | kliegšana |
| J860176 | hegen | B2 | gajiti • lolot | lolot |
| J911477 | das Biest | B2 | zver | zvērs |
| J870649 | pusten | B2 | puhati | pūst |
| J864010 | der Schuft | B2 | supstanca | nelietis |
| J770071 | misstrauisch | B2 | nepoverljiv | neuzticīgs |
| J128912 | der Berliner | B2 | Berlinčanin | berlīnietis |
| J614029 | der Papa | B2 | tata | tētis |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J732787 | schwindlig | B2 | ošamućen | reibonīgs |
| J166811 | kichern | B2 | hihotati se | ķiķināt |
| J952677 | die Suite | B2 | apartman | luksusnumurs |
| J440601 | das Experiment | B2 | eksperiment | eksperiments |
| J296458 | ausnutzen | B2 | iskoristiti | izmantot |
| J187367 | wegkommen | B2 | pobeći | tikt prom |
| J244107 | die Meile | B2 | milja | jūdze |
| J509971 | West | B2 | zapad | rietumi |
| J214942 | verwunden | B2 | raniti | ievainot |
| J438552 | der Sultan | B2 | sultan | sultāns |
| J795379 | der Applaus | B2 | aplauz | aplausi |
| J389316 | der Hintern | B2 | stražnjica | dibens |
| J493408 | sicherlich | B2 | sigurno | noteikti |
| J804982 | vorsprechen | B2 | ići na audiciju | noklausīties (aktierim) |
| J833164 | beinhalten | B2 | sadržavati | ietvert |
| J837786 | rumlaufen | B2 | motati se | staigāt apkārt |
| J795618 | der Roboter | B2 | robot | robots |
| J757805 | die Formel | B2 | formula | formula |
| J372344 | der Baseball | B2 | bejzbol | beisbols |
| J890661 | die Folter | B2 | mučenje | spīdzināšana |
| J497683 | die Patrouille | B2 | ophodnja | patruļa |
| J201057 | der Spinner | B2 | luđak | trakulis |
| J296990 | das Komitee | B2 | odbor | komiteja |
| J815433 | das Autogramm | B2 | autogram | autogrāfs |
| J736397 | wegschicken | B2 | poslati | aizsūtīt prom |
| J402410 | nachsehen | B2 | proveriti | pārbaudīt |
| J368735 | das Schwert | B2 | mač | zobens |
| J968373 | der Butler | B2 | batler | sulainis |
| J681153 | das Argument | B2 | argument | arguments |
| J773603 | der Priester | B2 | sveštenik | priesteris |
| J401223 | die Reichweite | B2 | doseg | sniedzamība |
| J865619 | die Veranda | B2 | veranda | veranda |
| J936567 | die Schenke | B2 | kafana | krogs |
| J157949 | der Knecht | B2 | sluga • kalps | kalps |
| J714498 | der Leutnant | B2 | poručnik | leitnants |
| J361015 | der Geier | B2 | sup | grifs |
| J371524 | flippen | B2 | baciti novčić | uzsist (monētu) |
| J577093 | ansetzen | B2 | odrediti | noteikt (laiku) |
| J187290 | hinrichten | B2 | pogubiti | sodīt ar nāvi |
| J358495 | woraus | B2 | od čega | no kā |
| J992409 | absehen | B2 | predvideti | paredzēt |
| J953758 | wovor | B2 | od čega | no kā |
| J297302 | zur | B2 | k | uz (zu + der) |
| J801888 | weltweit | B2 | širom sveta | pasaulē |
| J242823 | der Altar | B2 | oltar | altāris |
| J339722 | der Charme | B2 | šarm | šarms |
| J724427 | entfernt | B2 | udaljen | attāls |
| J613931 | nochmal | B2 | još jednom | vēlreiz |
| J223918 | igitt | B2 | fuj | fui |
| J741785 | letztendlich | B2 | naposletku | galu galā |
| J985145 | heimkommen | B2 | doći kući | pārnākt mājās |
| J387163 | stellvertretend | B2 | zamenski | vietnieka |
| J643409 | offensichtlich | B2 | očito | acīmredzami |
| J738359 | auffangen | B2 | uhvatiti | noķert |
| J365872 | vergeben | B2 | oprostiti | piedot |
| J897270 | weggehen | B2 | otići | aiziet |
| J854661 | der Deal | B2 | dogovor | darījums |
| J544678 | das Klo | B2 | toalet | tualete |
| J249713 | krass | B2 | žestok | krass |
| J821112 | der Ranger | B2 | čuvar parka | mežsargs |
| J768925 | englisch | B2 | engleski | angļu |
| J474265 | bemerkenswert | B2 | izvanredan | ievērojams |
| J649586 | schnallen | B2 | provera | saprast (sarunvalodā) |
| J662282 | sexuell | B2 | seksualan | seksuāls |
| J694654 | der Kater | B2 | mačak | runcis |
| J798256 | herrje | B2 | jao | ak vai |
| J324321 | die Patrouille | B2 | patrola | patruļa |
| J714099 | die Strategie | B2 | strategija | stratēģija |
| J633322 | antreten | B2 | preuzeti | stāties (amatā) |
| J705103 | keinerlei | B2 | nikakav | nekāds |
| J392326 | bewaffnen | B2 | naoružati | apbruņot |
| J111848 | ungern | B2 | nerado • negribīgi | negribīgi |
| J404150 | der Zwang | B2 | motati se | piespiešana |
| J984520 | bewirken | B2 | prouzročiti | panākt |
| J760019 | mexikanisch | B2 | meksički | meksikāņu |
| J754974 | der Italiener | B2 | Italijan | itālis |
| J727928 | rammen | B2 | udariti | ietriekties |
| J959720 | der Coach | B2 | trener | treneris |
| J764589 | die Ranch | B2 | ranč | rančo |
| J327819 | der Champion | B2 | prvak | čempions |
| J384888 | der Euro | B2 | evro | eiro |
| J812986 | der Tiger | B2 | tigar | tīģeris |
| J210324 | vertreiben | B2 | proterati | padzīt |
| J244640 | der Abschaum | B2 | ološ | padibenes |
| J408097 | aufsteigen | B2 | uzdići se | pacelties |
| J361920 | zueinander | B2 | jedan prema drugome | vienam pret otru |
| J690311 | weitergehen | B2 | ići dalje | iet tālāk |
| J573300 | das Motiv | B2 | motiv | motīvs |
| J228155 | nirgendwohin | B2 | nikamo | nekur |
| J588860 | das Timing | B2 | tajming | laika izvēle |
| J906016 | unterliegen | B2 | podleći | zaudēt |
| J873219 | die Wende | B2 | preokret | pagrieziens |
| J923988 | medizinisch | B2 | medicinski | medicīnisks |
| J552856 | benommen | B2 | ošamućen | apdullis |
| J974669 | immerhin | B2 | ipak | tomēr |
| J466659 | erstellen | B2 | izraditi • izveidot | izveidot |
| J216217 | aktivieren | B2 | aktivirati | aktivizēt |
| J123640 | letztendlich | B2 | naposletku • galu galā | galu galā |
| J955461 | sacht | B2 | nježno | viegli |
| J459851 | das Quartier | B2 | smeštaj | mītne |
| J458504 | der Sumpf | B2 | močvara | purvs |
| J447545 | die Kutsche | B2 | kočija | kariete |
| J506771 | der Helikopter | B2 | helikopter | helikopters |
| J801083 | die Division | B2 | divizija | divīzija |
| J861157 | wegnehmen | B2 | oduzeti | atņemt |
| J126954 | naiv | B2 | naivan | naivs |
| J795848 | der Abgeordneter | B2 | zastupnik | deputāts |
| J870071 | obdachlos | B2 | bez krova nad glavom | bezpajumtnieks |
| J322486 | die Statue | B2 | kip | statuja |
| J572213 | der Herzinfarkt | B2 | srčani udar | infarkts |
| J611504 | auflegen | B2 | spustiti slušalicu | nolikt klausuli |
| J284603 | der Produzent | B2 | producent | producents |
| J862204 | der Vetter | B2 | bratić • brālēns | brālēns |
| J446937 | bedauerlich | B2 | žalostan | nožēlojams |
| J323907 | vorgeben | B2 | pretvarati se | izlikties |
| J234922 | hinsehen | B2 | pogledati | paskatīties |
| J683609 | verflucht | B2 | proklet | nolādēts |
| J208677 | flirten | B2 | flertovati | flirtēt |
| J712001 | die Bestie | B2 | zver | zvērs |
| J428897 | lausig | B2 | jadan | nožēlojams |
| J771049 | die Konzentration | B2 | koncentracija | koncentrēšanās |
| J731141 | staatlich | B2 | državni | valsts |
| J616184 | die Kombination | B2 | kombinacija | kombinācija |
| J801860 | krachen | B2 | tresnuti | brīkšķēt |
| J571257 | der Freak | B2 | čudak | dīvainis |
| J985372 | das Ego | B2 | ego | ego |
| J518631 | rummachen | B2 | maziti se | skūpstīties |
| J483524 | verbannen | B2 | prognati | izraidīt |
| J214856 | ducken | B2 | sagnuti se | pieliekties |
| J934480 | aushalten | B2 | izdržati | izturēt |
| J563369 | der Rebell | B2 | pobunjenik | dumpinieks |
| J726181 | der Trank | B2 | napitak | dzēriens |
| J247594 | loslegen | B2 | krenuti | ķerties klāt |
| J826801 | klappern | B2 | zveckati | klabēt |
| J491206 | verdecken | B2 | prekriti | aizsegt |
| J533601 | die Ausschau | B2 | vrebanje | raudzīšanās |
| J728845 | inspirieren | B2 | nadahnuti | iedvesmot |
| J373009 | segnen | B2 | blagosloviti | svētīt |
| J339448 | wissenschaftlich | B2 | naučni | zinātnisks |
| J690026 | vereinen | B2 | ujediniti | apvienot |
| J261813 | definitiv | B2 | definitivno | noteikti |
| J579027 | besorgt | B2 | zabrinut | norūpējies |
| J486592 | der Engel | B2 | anđeo | eņģelis |
| J849497 | psychisch | B2 | psihički | psihisks |
| J492692 | wiedererkennen | B2 | prepoznati | atpazīt |
| J944633 | betreten | B2 | ući u | ieiet |
| J821268 | der Fluch | B2 | kletva | lāsts |
| J708283 | das Motto | B2 | geslo | devīze |
| J427872 | weglaufen | B2 | pobeći | aizbēgt |
| J898587 | die Bande | B2 | banda | banda |
| J294032 | der Kumpel | B2 | prijatelj • draugs | draugs |
| J893131 | eiskalt | B2 | ledeno hladan | ledusauksts |
| J767052 | einmalig | B2 | jedinstven | vienreizējs |
| J744292 | aufbringen | B2 | skupiti | sagādāt |
| J598121 | das Anwesen | B2 | imanje | muiža |
| J901450 | anstarren | B2 | buljiti | blenzt |
| J415689 | durchdrehen | B2 | poludeti | zaudēt savaldību |
| J472952 | das Archiv | B2 | arhiv | arhīvs |
| J963535 | apropos | B2 | usput | starp citu |
| J453036 | taugen | B2 | valjati | derēt |
| J536504 | talentiert | B2 | talentiran | talantīgs |
| J859540 | der Feigling | B2 | kukavica | gļēvulis |
| J502946 | angucken | B2 | pogledati | apskatīt |
| J720532 | der Nachtisch | B2 | desert | deserts |
| J609557 | die Logik | B2 | logika | loģika |
| J148164 | der Teddy | B2 | plišani meda | rotaļu lācītis |
| J863579 | die Substanz | B2 | supstanca | viela |
| J771349 | armselig | B2 | jadan | nožēlojams |
| J378880 | tragisch | B2 | tragičan | traģisks |
| J864303 | ernennen | B2 | imenovati | iecelt |
| J196357 | anvertrauen | B2 | poveriti | uzticēt |
| J134351 | der Berliner | B2 | Berlinac | berlīnietis |
| J403094 | hinfahren | B2 | odvesti se tamo | aizbraukt turp |
| J980336 | das Medium | B2 | medijum | medijs |
| J703273 | der Sensor | B2 | senzor | sensors |
| J448193 | irisch | B2 | irski | īru |
| J275580 | durchziehen | B2 | provesti | novest līdz galam |
| J122141 | das Mail | B2 | imejl | e-pasts |
| J542280 | dastehen | B2 | stajati tamo | stāvēt |
| J982752 | die Nachbarschaft | B2 | susedstvo | apkaime |
| J941634 | die Witwe | B2 | udovica | atraitne |
| J857670 | ausdenken | B2 | izmisliti | izdomāt |
| J778386 | die Liga | B2 | liga | līga |
| J665618 | herumlaufen | B2 | hodati okolo | staigāt apkārt |
| J802919 | herausfinden | B2 | saznati | noskaidrot |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J210499 | die Info | B2 | informacija | informācija |
| J549027 | die Einsamkeit | B2 | samoća | vientulība |
| J407581 | ausrauben | B2 | opljačkati | aplaupīt |
| J163863 | besagen | B2 | značiti | nozīmēt |
| J268254 | die Mission | B2 | misija | misija |
| J851455 | eklig | B2 | odvratan | pretīgs |
| J333853 | die Pasta | B2 | testenina | pasta (makaroni) |
| J177081 | der Chinese | B2 | Kinez | ķīnietis |
| J544917 | irgendwer | B2 | netko | kāds |
| J963097 | der Raub | B2 | pljačka | laupīšana |
| J246271 | schnallen | B2 | shvatiti | saprast (sarunvalodā) |
| J412202 | die Episode | B2 | epizoda • sērija | sērija |
| J375709 | der Vetter | B2 | bratić | brālēns |
| J803987 | hiervon | B2 | od ovoga | no šī |
| J353010 | mies | B2 | loš | slikts |
| J778910 | verschonen | B2 | poštedeti | saudzēt |
| J324525 | vorbeikommen | B2 | navratiti | iegriezties |
| J626908 | hinlegen | B2 | položiti | nolikt |
| J612331 | der Brite | B2 | revolver | brits |
| J299104 | die Kommode | B2 | komoda | kumode |
| J915579 | der Karton | B2 | kartonska kutija | kartona kaste |
| J382029 | der Wurm | B2 | crv | tārps |
| J576274 | recherchieren | B2 | istraživati | pētīt |
| J551919 | wegtreten | B2 | raspustiti se | atkāpties |
| J149279 | der Bursche | B2 | momak | puisis |
| J285819 | der Knast | B2 | zatvor | cietums |
| J411268 | beeindruckt | B2 | impresioniran | iespaidots |
| J238542 | die Halluzination | B2 | halucinacija | halucinācija |
| J820834 | vermasseln | B2 | zabrljati | sabojāt |
| J845942 | die Version | B2 | verzija | versija |
| J431612 | der Kumpel | B2 | prijatelj | draugs |
| J619340 | medizinisch | B2 | otkriti | medicīnisks |
| J802662 | der Abzug | B2 | odbitak | atvilkšana |
| J653716 | das Pfund | B2 | funta | mārciņa |
| J384113 | vorfahren | B2 | dovesti se | piebraukt |
| J746416 | das Mail | B2 | imejl • e-pasts | e-pasts |
| J805165 | fesseln | B2 | svezati | sasiet |
| J303132 | der Riese | B2 | div | milzis |
| J329495 | der General | B2 | general | ģenerālis |
| J751129 | kreischen | B2 | vrištati | spiegt |
| J898025 | die Trompete | B2 | truba | trompete |
| J669049 | exzellent | B2 | izvrstan | izcils |
| J255838 | durchsuchen | B2 | pretražiti | pārmeklēt |
| J747721 | der Zwerg | B2 | patuljak | rūķis |
| J735542 | das Pony | B2 | poni | ponijs |
| J409078 | der Thron | B2 | presto | tronis |
| J254094 | der/das Safe | B2 | sef | seifs |
| J771496 | der Dolch | B2 | bodež | duncis |
| J612488 | der Zauberer | B2 | čarobnjak | burvis |
| J825340 | der Ausbruch | B2 | beg | izlaušanās |
| J827179 | sicherstellen | B2 | osigurati | nodrošināt |
| J251990 | der Teenager | B2 | tinejdžer | pusaudzis |
| J833401 | hierbei | B2 | pritom | pie tam |
| J972896 | schwedisch | B2 | švedski | zviedru |
| J873220 | wiedergutmachen | B2 | ispraviti | izlabot |
| J379735 | der Knecht | B2 | sluga | kalps |
| J335819 | der Kaiser | B2 | car | ķeizars |
| J410304 | evakuieren | B2 | evakuisati | evakuēt |
| J756226 | beeindrucken | B2 | impresionirati | atstāt iespaidu |
| J965546 | der Terrorist | B2 | terorist | terorists |
| J219576 | nachkommen | B2 | doći posle | nākt pakaļ |
| J376566 | der Zwang | B2 | prisila | piespiešana |
| J131373 | registrieren | B2 | registrovati | reģistrēt |
| J367797 | das Casino | B2 | kasino | kazino |
| J572480 | spanisch | B2 | španski | spāņu |
| J686178 | die Dankbarkeit | B2 | zahvalnost | pateicība |
| J444564 | das Budget | B2 | budžet | budžets |
| J202109 | hinsetzen | B2 | sesti | apsēsties |
| J508414 | der Liebhaber | B2 | ljubavnik | mīlētājs |
| J563266 | der Pool | B2 | bazen | baseins |
| J537700 | ihretwegen | B2 | zbog nje | viņas dēļ |
| J569056 | mitspielen | B2 | igrati s | spēlēt līdzi |
| J200386 | dran | B2 | na redu | klāt |
| J358656 | der Komplize | B2 | saučesnik | līdzdalībnieks |
| J334250 | der Teufel | B2 | đavo | velns |
| J999927 | definieren | B2 | definisati | definēt |
| J453736 | aufbewahren | B2 | čuvati | glabāt |
| J978988 | der Knall | B2 | prasak | blīkšķis |
| J773823 | der Flieger | B2 | avion | lidmašīna |
| J763737 | italienisch | B2 | italijanski | itāļu |
| J531337 | hoffnungslos | B2 | beznadan | bezcerīgs |
| J682575 | britisch | B2 | britanski | britu |
| J888390 | der Graf | B2 | grof | grāfs |
| J781492 | rauskriegen | B2 | otkriti | izdibināt |
| J127414 | der Baron | B2 | baron | barons |
| J771983 | verstorben | B2 | preminuo | miris |
| J432745 | der Fang | B2 | ulov | loms |
| J136242 | die Mafia | B2 | mafija | mafija |
| J220031 | das Kompliment | B2 | kompliment | kompliments |
| J613951 | die Prinzessin | B2 | princeza | princese |
| J851901 | die Kreatur | B2 | stvorenje | radījums |
| J313174 | einbringen | B2 | doneti | ienest |
| J685895 | die Mama | B2 | mama | mamma |
| J257734 | dahinter | B2 | iza toga | aiz tā |
| J860990 | die Funktion | B2 | funkcija | funkcija |
| J429324 | die Geisel | B2 | talac | ķīlnieks |
| J968988 | auffinden | B2 | pronaći | atrast |
| J211325 | aufteilen | B2 | podeliti | sadalīt |
| J660148 | die Zauberei | B2 | čarobnjaštvo | burvestība |
| J865998 | woanders | B2 | negde drugde | kaut kur citur |
| J149615 | kommunizieren | B2 | komunicirati | sazināties |
| J785108 | der Football | B2 | američki fudbal | amerikāņu futbols |
| J878955 | weitergeben | B2 | proslediti | nodot tālāk |
| J804333 | umlegen | B2 | premestiti | nolikt (citādi) |
| J894937 | dreckig | B2 | prljav | netīrs |
| J834919 | entschieden | B2 | odlučan | apņēmīgs |
| J251780 | das Schicksal | B2 | sudbina | liktenis |
| J985425 | hierhin | B2 | ovamo | šurp |
| J961191 | der Jeep | B2 | džip | džips |
| J415984 | scannen | B2 | skenirati | skenēt |
| J816980 | albern | B2 | blesav | muļķīgs |
| J321226 | der Single | B2 | samac | neprecēts cilvēks |
| J578293 | der Prinz | B2 | princ | princis |
| J860146 | der Spion | B2 | špijun | spiegs |
| J362938 | riskant | B2 | riskantan | riskants |
| J385339 | die Parade | B2 | parada | parāde |
| J181624 | rauslassen | B2 | pustiti van | izlaist ārā |
| J387616 | aufdecken | B2 | razotkriti | atklāt |
| J582522 | stattdessen | B2 | umesto toga | tā vietā |
| J653216 | ungern | B2 | nerado | negribīgi |
| J569403 | der/das Dschungel | B2 | džungla | džungļi |
| J596803 | der Senator | B2 | senator | senators |
| J496532 | hierbleiben | B2 | ostati ovde | palikt šeit |
| J489656 | auffliegen | B2 | biti razotkriven | tikt atklātam |
| J206194 | der Pool | B2 | bazen • baseins | baseins |
| J862842 | loswerden | B2 | rešiti se | tikt vaļā |
| J395004 | wimmern | B2 | cviliti | vaidēt |
| J794092 | erstellen | B2 | izraditi | izveidot |
| J600142 | massiv | B2 | masivan | masīvs |
| J733123 | die Galaxie | B2 | galaksija | galaktika |
| J174435 | das Zeug | B2 | stvari | lietas |
| J320532 | weiterleben | B2 | nastaviti živeti | dzīvot tālāk |
| J454375 | der Kommandant | B2 | komandant | komandieris |
| J124233 | der Zaun | B2 | ograda | žogs |
| J664022 | das Set | B2 | komplet | komplekts |
| J757685 | der Schwachsinn | B2 | glupost | muļķības |
| J441850 | weitermachen | B2 | nastaviti | turpināt |
| J995760 | mittlerweile | B2 | u međuvremenu | pa to laiku |
| J180457 | anspannen | B2 | napeti | sasprindzināt |
| J366939 | die Wurzel | B2 | koren | sakne |
| J820603 | der Schuft | B2 | nitkov | nelietis |
| J105468 | der Japaner | B2 | Japanac | japānis |
| J630293 | beichten | B2 | ispovediti se | izsūdzēt grēkus |
| J457412 | der Stopp | B2 | stop | stop |
| J315275 | simpel | B2 | jednostavan | vienkāršs |
| J575310 | anheuern | B2 | unajmiti | nolīgt |
| J299850 | wiederkommen | B2 | vratiti se | atnākt atpakaļ |
| J636240 | davonkommen | B2 | izvući se | izsprukt |
| J115102 | der Therapeut | B2 | terapeut | terapeits |
| J777658 | wiehern | B2 | rzati | zviegt |
| J204268 | die Pest | B2 | kuga | mēris |
| J742579 | die Allianz | B2 | savez | alianse |
| J427690 | das Outfit | B2 | odeća | tērps |
| J369124 | klassisch | B2 | klasičan | klasisks |
| J403404 | das Dynamit | B2 | dinamit | dinamīts |
| J555596 | besagen | B2 | nadoknaditi | nozīmēt |
| J826643 | engagieren | B2 | angažovati | angažēt |
| J883274 | reinkommen | B2 | ući | ienākt |
| J163575 | abschneiden | B2 | odrezati | nogriezt |
| J522811 | nee | B2 | ne | nē |
| J649108 | der Ritter | B2 | vitez | bruņinieks |
| J528614 | piepen | B2 | pištati | pīkstēt |
| J105314 | aufsuchen | B2 | posetiti | apmeklēt |
| J513199 | vorbeischauen | B2 | navratiti | ienākt ciemos |
| J197317 | der Nachtisch | B2 | otmen | deserts |
| J519263 | verfluchen | B2 | prokleti | nolādēt |
| J217345 | der Master | B2 | magisterij | maģistra grāds |
| J284463 | umbringen | B2 | ubiti | nogalināt |
| J610690 | anonym | B2 | anoniman | anonīms |
| J890213 | bunkern | B2 | gomilati | uzkrāt |
| J681966 | das Universum | B2 | vasiona | Visums |
| J622423 | auftreiben | B2 | nabaviti | sadabūt |
| J295994 | der Krieger | B2 | ratnik | karotājs |
| J239935 | die Klippe | B2 | litica | klints |
| J255426 | sehnen | B2 | čeznuti | ilgoties |
| J143499 | auslassen | B2 | izostaviti | izlaist |
| J834652 | durchgeknallt | B2 | šašav | sajucis |
| J388590 | der Status | B2 | status | statuss |
| J691237 | infizieren | B2 | zaraziti | inficēt |
| J288711 | spirituell | B2 | duhovan | garīgs |
| J608589 | betteln | B2 | prosjačiti | ubagot |
| J567365 | der Schwachkopf | B2 | glupan | muļķis |
| J219773 | die Munition | B2 | municija | munīcija |
| J137764 | das Echo | B2 | jeka | atbalss |
| J473903 | der/das Alien | B2 | vanzemaljac | citplanētietis |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J545276 | offenbaren | B2 | otkriti | atklāt |
| J403315 | die Staffel | B2 | sezona | sezona (seriāla) |
| J788648 | untergehen | B2 | potonuti | nogrimt |
| J194957 | ausprobieren | B2 | isprobati | izmēģināt |
| J928124 | schnattern | B2 | brbljati | pļāpāt |
| J538285 | aufwecken | B2 | probuditi | pamodināt |
| J847778 | der Orden | B2 | odlikovanje | ordenis |
| J707732 | der Abdruck | B2 | otisak | nospiedums |
| J928843 | pennen | B2 | spavati | gulēt (sarunvalodā) |
| J233877 | profitieren | B2 | profitirati | gūt labumu |
| J362682 | woran | B2 | na što | pie kā |
| J981766 | der Boss | B2 | šef | boss |
| J222792 | die Uhrzeit | B2 | vreme | pulksteņa laiks |
| J860840 | bunkern | B2 | dron | uzkrāt |
| J980947 | antik | B2 | antički | antīks |
| J264072 | entspannen | B2 | opustiti se | atslābināties |
| J639732 | die Korrektur | B2 | ispravak | labojums |
| J869753 | der Anfall | B2 | napadaj | lēkme |
| J333815 | der Kommunist | B2 | komunist | komunists |
| J255014 | der Standort | B2 | lokacija | atrašanās vieta |
| J672162 | reinlegen | B2 | prevariti | piemānīt |
| J336926 | die Wut | B2 | bes | niknums |
| J452596 | hierhin | B2 | ovamo • šurp | šurp |
| J863948 | schubsen | B2 | gurnuti | pagrūst |
| J971621 | gigantisch | B2 | ogroman | gigantisks |
| J338445 | das Monster | B2 | čudovište | briesmonis |
| J453229 | das Tagebuch | B2 | dnevnik | dienasgrāmata |
| J665951 | basieren | B2 | temeljiti se | balstīties |
| J804412 | weiterhin | B2 | i dalje | arī turpmāk |
| J436390 | das Privileg | B2 | privilegija | privilēģija |
| J588797 | beeindruckend | B2 | impresivan | iespaidīgs |
| J674631 | wiederhaben | B2 | dobiti natrag | dabūt atpakaļ |
| J408407 | ausfindig | B2 | pronaći | atrodams (ausfindig machen) |
| J746247 | ausbrechen | B2 | pobeći | izbēgt |
| J624478 | unfassbar | B2 | neverovatan | neaptverams |
| J637663 | einfangen | B2 | uhvatiti | noķert |
| J306368 | einjagen | B2 | uterati | iedvest (bailes) |
| J482526 | die Rakete | B2 | raketa | raķete |
| J976859 | wozu | B2 | imanje | kam |
| J875457 | die Wirklichkeit | B2 | stvarnost | īstenība |
| J728090 | nervig | B2 | dosadan | kaitinošs |
| J976111 | quietschen | B2 | škripati | čīkstēt |
| J944681 | der/das Tattoo | B2 | tetovaža | tetovējums |
| J758012 | hierherkommen | B2 | doći ovamo | atnākt šurp |
| J679907 | elektronisch | B2 | elektronski | elektronisks |
| J472588 | aufsetzen | B2 | staviti | uzlikt |
| J640628 | ausstehen | B2 | podnositi | ciest |
| J731190 | der Anblick | B2 | prizor | skats |
| J720959 | keineswegs | B2 | nikako | nekādā ziņā |
| J938723 | der Highway | B2 | autocesta | šoseja |
| J932241 | die Emotion | B2 | emocija | emocija |
| J161613 | der Revolver | B2 | revolver | revolveris |
| J804017 | ausleihen | B2 | posuditi | aizņemties |
| J248254 | wehren | B2 | braniti se | aizstāvēties |
| J290949 | verziehen | B2 | iskriviti | saviebt (seju) |
| J633796 | verdorben | B2 | pokvaren | sabojāts |
| J481547 | hopp | B2 | hop | hop |
| J918578 | pur | B2 | čist | tīrs |
| J240933 | logisch | B2 | logičan | loģisks |
| J253824 | eigenartig | B2 | osebujan | savāds |
| J211385 | programmieren | B2 | programirati | programmēt |
| J331562 | der Mythos | B2 | mit | mīts |
| J673741 | das Angesicht | B2 | lice | seja |
| J560455 | die Drohne | B2 | dron | drons |
| J808038 | hinkriegen | B2 | uspeti | padarīt |
| J929646 | die Phase | B2 | faza | fāze |
| J505017 | rausgehen | B2 | izaći | iziet ārā |
| J752140 | die Abreise | B2 | odlazak | aizbraukšana |
| J420031 | der Schurke | B2 | zlikovac | nelietis |
| J396672 | benennen | B2 | imenovati | nosaukt |
| J256487 | der Angreifer | B2 | napadač • uzbrucējs | uzbrucējs |
| J236241 | das Wrack | B2 | olupina | vraks |
| J924961 | vornehm | B2 | otmen | cēls |
| J789244 | der Wal | B2 | kit | valis |
| J654428 | klauen | B2 | ukrasti | zagt |
| J721141 | der Tumor | B2 | tumor | audzējs |
| J206746 | die Melodie | B2 | melodija | melodija |
| J571575 | vorwerfen | B2 | predbacivati | pārmest |
| J584543 | die Chemikalie | B2 | hemikalija | ķīmiska viela |
| J502814 | zusammenhalten | B2 | držati se zajedno | turēties kopā |
| J697446 | bluffen | B2 | blefirati | blefot |
| J728414 | wund | B2 | ranjav | ievainots |
| J257246 | unsichtbar | B2 | nevidljiv | neredzams |
| J231214 | moralisch | B2 | moralan | morāls |
| J625671 | der Reiz | B2 | draž | pievilcība |
| J238223 | voreilig | B2 | ishitren | pārsteidzīgs |
| J421662 | der Knabe | B2 | dečak | zēns |
| J421583 | der/das Shuttle | B2 | šatl | maršruta transports |
| J435674 | der Anhang | B2 | prilog | pielikums |
| J431579 | zusammenarbeiten | B2 | surađivati | sadarboties |
| J625782 | erstmal | B2 | najpre | vispirms |
| J603819 | erneut | B2 | ponovno | atkal |
| J744649 | reinlassen | B2 | pustiti unutra | ielaist |
| J354240 | eiskalt | B2 | ledeno hladan • ledusauksts | ledusauksts |
| J786762 | abhauen | B2 | pobeći | aizlaisties |
| J957431 | hurra | B2 | hura | urā |
| J277775 | der Generator | B2 | generator | ģenerators |
| J361273 | anderthalb | B2 | jedan i pol | pusotra |
| J308864 | hinbringen | B2 | odneti | aiznest |
| J481348 | das Attentat | B2 | atentat | atentāts |
| J930339 | katholisch | B2 | katolički | katolisks |
| J522073 | erstechen | B2 | izbosti nasmrt | nodurt |
| J922119 | der/das Level | B2 | nivo | līmenis |
| J135423 | aufbauen | B2 | izgraditi | uzbūvēt |
| J401843 | japanisch | B2 | japanski | japāņu |
| J639515 | das Koma | B2 | koma | koma |
| J581511 | der Gewinner | B2 | pobednik | uzvarētājs |
| J198927 | der Whisky | B2 | viski | viskijs |
| J743673 | runterkommen | B2 | sići | nokāpt lejā |
| J759920 | einzigartig | B2 | jedinstven | unikāls |
| J308585 | fernhalten | B2 | držati podalje | turēt pa gabalu |
| J703529 | der Tower | B2 | kontrolni toranj | vadības tornis |
| J295317 | homosexuell | B2 | homoseksualan | homoseksuāls |
| J638479 | das Exemplar | B2 | primerak | eksemplārs |
| J210700 | der Zugriff | B2 | pristup | piekļuve |
| J194921 | adoptieren | B2 | usvojiti | adoptēt |
| J390403 | der Kommissar | B2 | inspektor | komisārs |
| J207057 | der Trip | B2 | putovanje | brauciens |
| J539939 | der Klient | B2 | klijent | klients |
| J972634 | runter | B2 | dolje | lejā |
| J700619 | das Gebiss | B2 | zubi | zobi |
| J296574 | involvieren | B2 | uključiti | iesaistīt |
| J504012 | die Flagge | B2 | zastava | karogs |
| J774128 | lesbisch | B2 | lezbijski | lesbisks |
| J984508 | wonach | B2 | za čim | pēc kā |
| J844721 | professionell | B2 | profesionalan | profesionāls |
| J821431 | die Heirat | B2 | venčanje | laulības |
| J376512 | das Dinner | B2 | večera | vakariņas |
| J187361 | ruinieren | B2 | upropastiti | sabojāt |
| J665333 | davonlaufen | B2 | pobeći | aizbēgt |
| J605290 | zufolge | B2 | prema | saskaņā ar |
| J723380 | der Albtraum | B2 | noćna mora | murgs |
| J463963 | der Sektor | B2 | sektor | sektors |
| J442521 | der Kardinal | B2 | kardinal | kardināls |
| J560285 | entfernt | B2 | udaljen • attāls | attāls |
| J738032 | entgehen | B2 | izmaknuti | izvairīties |
| J652791 | provozieren | B2 | provocirati | provocēt |
| J295084 | fies | B2 | zločest | nejauks |
| J136612 | die Flagge | B2 | zastava • karogs | karogs |
| J680095 | komplex | B2 | složen | komplekss |
| J904013 | der Mandant | B2 | klijent | klients (advokāta) |
| J487252 | das Halloween | B2 | Noć veštica | Helovīns |
| J582781 | ermorden | B2 | ubiti | noslepkavot |
| J227872 | lutschen | B2 | sisati | sūkāt |
| J160761 | auftauchen | B2 | pojaviti se | parādīties |
| J404874 | beim | B2 | kod | pie (bei + dem) |
| J125243 | rausholen | B2 | izvući | izvilkt ārā |
| J278722 | der Pudel | B2 | pudl | pūdelis |
| J720796 | bewusstlos | B2 | bez svesti | bezsamaņā |
| J376806 | der Scherz | B2 | terorist | joks |
| J657782 | die Episode | B2 | epizoda | sērija |
| J500381 | schnappen | B2 | zgrabiti | sagrābt |
| J868439 | der Verlass | B2 | pouzdanost | paļaušanās |
| J995159 | der Jet | B2 | mlažnjak | reaktīvā lidmašīna |
| J743098 | derzeit | B2 | trenutačno | pašlaik |
| J667768 | der Flecken | B2 | mrlja | traips |
| J310460 | zur | B2 | k • uz | uz (zu + der) |
| J936668 | der Diener | B2 | sluga | kalps |
| J562342 | genetisch | B2 | genetski | ģenētisks |
| J850163 | zukommen | B2 | približiti se | tuvoties |
| J781348 | der Tempel | B2 | hram | templis |
| J838759 | verfehlen | B2 | promašiti | netrāpīt |
| J741415 | der Herrgott | B2 | Gospod Bog | Dievs Kungs |
| J901601 | die Schublade | B2 | ladica | atvilktne |
| J493009 | ahnen | B2 | slutiti | nojaust |
| J303805 | plagen | B2 | mučiti | mocīt |
| J552609 | zerrissen | B2 | poderan | saplēsts |
| J251386 | der Hit | B2 | hit | hits |
| J146396 | erstklassig | B2 | prvoklasan | pirmklasīgs |
| J446960 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J401246 | reinziehen | B2 | uvući | ievilkt |
| J223598 | hinweg | B2 | preko | pāri |
| J320392 | der Inspektor | B2 | inspektor | inspektors |
| J570923 | irgend | B2 | neki | kaut |
| J269498 | die Predigt | B2 | propoved | sprediķis |
| J376522 | die Ewigkeit | B2 | večnost | mūžība |
| J712872 | reichlich | B2 | obilan | bagātīgs |
| J204452 | antun | B2 | učiniti | nodarīt |
| J581698 | pinkeln | B2 | piškiti | čurāt |
| J488242 | abgefahren | B2 | otkačen | traks (sarunvalodā) |
| J850820 | das Ross | B2 | konj | zirgs |
| J448749 | verleihen | B2 | posuditi | aizdot |
| J782231 | einbauen | B2 | ugraditi | iebūvēt |
| J946304 | das Finale | B2 | finale | fināls |
| J342941 | der Wahnsinn | B2 | ludilo | neprāts |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J335387 | fertigmachen | B2 | dovršiti | pabeigt |
| J519935 | hinkommen | B2 | stići | nokļūt |
| J325350 | die Option | B2 | opcija | iespēja |
| J303302 | erstatten | B2 | nadoknaditi | atlīdzināt |
| J583250 | der Psychopath | B2 | psihopat | psihopāts |
| J245150 | aua | B2 | au | ai |
| J910411 | der Eindringling | B2 | uljez | iebrucējs |
| J444978 | spendieren | B2 | častiti | izmaksāt |
| J964094 | anfahren | B2 | udariti autom | uzbraukt |
| J968586 | ergehen | B2 | proći | klāties |
| J430149 | mitbekommen | B2 | primetiti | uztvert |
| J447425 | der Zauber | B2 | čarolija | burvība |
| J752888 | der Kram | B2 | krš | krāmi |
| J786768 | der Scherz | B2 | šala | joks |
| J379377 | der Donut | B2 | krofna | virtulis |
| J998131 | wozu | B2 | čemu | kam |
| J953239 | irgendjemand | B2 | netko | kāds |
| J297863 | widerstehen | B2 | odoljeti | pretoties |
| J144197 | primitiv | B2 | primitivan | primitīvs |
| J391024 | wegwerfen | B2 | baciti | izmest |
| J605583 | der Check | B2 | provera | pārbaude |
| J977878 | ohnehin | B2 | ionako | tā kā tā |
| J692039 | die Ehrlichkeit | B2 | poštenje | godīgums |
| J760774 | die Wanze | B2 | stenica | blakts |
| J861911 | der Franzose | B2 | Francuz | francūzis |
| J723951 | soweit | B2 | koliko | ciktāl |
| J566188 | die Auszeit | B2 | stanka | pārtraukums |
| J107285 | jedermann | B2 | svatko | ikviens |
| J266535 | die Lektion | B2 | lekcija | mācība |
| J251968 | verloren | B2 | izgubljen | pazudis |
| J574260 | wobei | B2 | pri čemu | pie kam |
| J286259 | der Hai | B2 | morski pas | haizivs |
| J388744 | der/das Kilo | B2 | kilogram | kilograms |
| J205066 | der Spinner | B2 | pojaviti se | trakulis |
| J389906 | die Zigarre | B2 | cigara | cigārs |
| J649400 | zart | B2 | nježan | maigs |
| J638046 | reingehen | B2 | ući | ieiet iekšā |
| J989908 | die Autopsie | B2 | obdukcija | autopsija |
| J647045 | doof | B2 | glup | stulbs |
| J748492 | der Chauffeur | B2 | vozač | šoferis |
| J169776 | liebevoll | B2 | nježan | mīlošs |
| J409586 | der Kurier | B2 | kurir | kurjers |
| J221557 | der Aufstand | B2 | ustanak | sacelšanās |
| J218884 | beschneiden | B2 | obrezati | apgriezt |
| J277722 | infrage | B2 | u pitanje | apšaubāms |
| J923854 | vergraben | B2 | zakopati | aprakt |
| J526200 | der Premierminister | B2 | premijer | premjerministrs |
| J154391 | bereithalten | B2 | držati spremnim | turēt gatavībā |
| J805326 | die Zeremonie | B2 | ceremonija | ceremonija |
| J765445 | der Junior | B2 | junior | juniors |
| J542957 | der Araber | B2 | Arapin | arābs |
| J823834 | hinterlassen | B2 | ostaviti | atstāt |
| J839968 | der Cowboy | B2 | kauboj | kovbojs |
| J820790 | himmlisch | B2 | nebeski | debešķīgs |
| J159365 | geheimnisvoll | B2 | tajanstven | noslēpumains |
| J553670 | der Astronaut | B2 | astronaut | astronauts |
| J667036 | verschaffen | B2 | pribaviti | sagādāt |
| J711415 | hochgehen | B2 | eksplodirati | uzsprāgt |
