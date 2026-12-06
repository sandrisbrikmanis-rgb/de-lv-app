# UZDEVUMS: bosniešu (BS) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/bs.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — BOSNIEŠU (BS).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta bosniešu valoda (ijekavica, latīņu raksts). Darbības vārds — nenoteiksme. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J360655 | die Ansage | A1 | najava | paziņojums |
| J482396 | die Oma | A1 | baka | vecmāmiņa |
| J640253 | die Praxis | A1 | ordinacija | ārsta prakse |
| J515473 | das Frühjahr | A1 | proljeće | pavasaris |
| J249870 | Mexiko | A1 | Meksiko | Meksika |
| J271907 | das Studium | A1 | studij | studijas |
| J385858 | der Ausflug | A1 | izlet | ekskursija |
| J487969 | die Papiere | A1 | dokumenti | dokumenti |
| J934861 | der Ausländer | A1 | izjava | ārzemnieks |
| J523620 | die Auskunft | A1 | informacija | uzziņa |
| J517482 | der/die Erwachsene | A1 | odrasla osoba | pieaugušais |
| J920268 | der Türke | A1 | Turčin | turks |
| J356278 | wunderbar | A1 | divan | brīnišķīgs |
| J842835 | der Vermieter | A1 | stanodavac | izīrētājs |
| J608346 | das Praktikum | A1 | praksa | prakse |
| J178870 | der Familienname | A1 | prezime | uzvārds |
| J628454 | einkaufen | A1 | kupovati | iepirkties |
| J949525 | der Ausgang | A1 | izlaz | izeja |
| J251742 | woher | A1 | odakle | no kurienes |
| J934100 | der Verkäufer | A1 | prodavac | pārdevējs |
| J688089 | mitbringen | A1 | donijeti | atnest līdzi |
| J581017 | abfliegen | A1 | odletjeti | izlidot |
| J683603 | ausfüllen | A1 | ispuniti | aizpildīt |
| J764934 | der Ausländer | A1 | stranac | ārzemnieks |
| J736803 | hallo | A1 | zdravo | sveiki |
| J924510 | der Mexikaner | A1 | Meksikanac | meksikānis |
| J143441 | das Apartment | A1 | apartman | apartaments |
| J429537 | der Hausmann | A1 | domaćin | mājsaimnieks |
| J986942 | das Ausland | A1 | inozemstvo | ārzemes |
| J267538 | die Aussage | A1 | izjava | apgalvojums |
| J793884 | wohin | A1 | kuda | uz kurieni |
| J423684 | geschlossen | A1 | zatvoreno | slēgts |
| J361491 | das Fahrrad | A1 | bicikl | velosipēds |
| J787638 | der/die Deutsche | A1 | Nijemac | vācietis |
| J836117 | zahlen | A1 | platiti | maksāt |
| J380191 | kriegen | A1 | dobiti | dabūt |
| J444543 | tschüss | A1 | zdravo | atā |
| J657784 | wohnen | A1 | stanovati | dzīvot |
| J106645 | ankreuzen | A1 | označiti krstićem | atzīmēt ar krustiņu |
| J740856 | möchten | A1 | željeti | vēlēties |
| J267913 | der Test | A1 | test | tests |
| J246217 | ausmachen | A1 | ugasiti | izslēgt |
| J488191 | die Disco | A1 | disko | diskotēka |
| J927455 | das Wort | A1 | riječ | vārds |
| J527399 | buchstabieren | A1 | spelovati | nosaukt pa burtiem |
| J806069 | Finnland | A1 | Finska | Somija |
| J412982 | das Einzelzimmer | A1 | jednokrevetna soba | vienvietīgs numurs |
| J761930 | die Entschuldigung | A1 | izvinjenje | atvainošanās |
| J569383 | später | A1 | kasnije | vēlāk |
| J355751 | das Baby | A1 | beba | zīdainis |
| J706020 | die Ehefrau | A1 | supruga | sieva |
| J300100 | geöffnet | A1 | otvoreno | atvērts |
| J767236 | die Freizeit | A1 | slobodno vrijeme | brīvais laiks |
| J177738 | die Woche | A1 | sedmica | nedēļa |
| J656963 | duschen | A1 | tuširati se | iet dušā |
| J255288 | die Praxis | A1 | kupovati | ārsta prakse |
| J830476 | wir | A1 | mi | mēs |
| J686024 | man | A1 | čovjek | (vispārīgs teikuma priekšmets) |
| J847762 | minus | A1 | minus | mīnus |
| J327284 | der Geburtsort | A1 | mjesto rođenja | dzimšanas vieta |
| J735199 | das Doppelzimmer | A1 | dvokrevetna soba | divvietīgs numurs |
| J244428 | minus | A1 | minus • mīnus | mīnus |
| J433466 | plus | A1 | plus | plus |
| J806874 | der Finne | A1 | Finac | soms |
| J107579 | möchten | A1 | željeti • vēlēties | vēlēties |
| J311164 | der Opa | A1 | djed | vectētiņš |
| J702504 | mitkommen | A1 | poći s | nākt līdzi |
| J426585 | das Hobby | A1 | hobi | hobijs |
| J470837 | daneben | A1 | pokraj toga | blakus |
| J209588 | der Ehemann | A1 | suprug | vīrs |
| J345080 | aussehen | A1 | izgledati | izskatīties |
| J845297 | die Fahrkarte | A1 | karta | braukšanas biļete |
| J298829 | die Finnin | A1 | Finkinja | soma |
| J259281 | die Zeitung | A1 | novine | avīze |
| J612693 | Deutschland | A1 | Njemačka | Vācija |
| J389002 | die Hausaufgabe | A1 | zadaća | mājasdarbs |
| J403403 | die Durchsage | A1 | obavještenje preko razglasa | paziņojums pa skaļruni |
| J320328 | der Arbeitsplatz | A1 | radno mjesto | darbavieta |
| J667247 | überweisen | A1 | uplatiti | pārskaitīt |
| J463368 | das Geburtsjahr | A1 | godina rođenja | dzimšanas gads |
| J160989 | die Wohnung | A1 | stan | dzīvoklis |
| J986996 | danke | A1 | hvala | paldies |
| J881170 | circa | A1 | otprilike | apmēram |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J557380 | der Umzug | A2 | selidba | pārcelšanās |
| J233837 | samstags | A2 | subotom | sestdienās |
| J669454 | renovieren | A2 | renovirati | remontēt |
| J521778 | buchen | A2 | rezervisati | rezervēt |
| J800975 | die Zeitschrift | A2 | časopis | žurnāls |
| J528276 | vorn | A2 | sprijeda | priekšā |
| J595073 | die Ausbildung | A2 | obrazovanje | izglītība |
| J888064 | der Tipp | A2 | savjet | padoms |
| J973554 | der Club | A2 | klub | klubs |
| J376745 | der Hamburger | A2 | hamburger | hamburgers |
| J629771 | der/das Blog | A2 | blog | blogs |
| J451041 | planen | A2 | planirati | plānot |
| J946620 | dienstags | A2 | utorkom | otrdienās |
| J802842 | das Quiz | A2 | kviz | viktorīna |
| J922837 | beantworten | A2 | odgovoriti na | atbildēt |
| J467716 | nächste | A2 | sljedeći | nākamais |
| J702109 | die Suppe | A2 | supa | zupa |
| J996927 | super | A2 | super | lielisks |
| J581974 | raus | A2 | van • ārā | ārā |
| J727256 | der Zettel | A2 | cedulja | zīmīte |
| J193743 | luxemburgisch | A2 | luksemburški | luksemburgiešu |
| J928821 | zeigen | A2 | pokazati | rādīt |
| J945971 | der Krimi | A2 | kriminalistički roman | detektīvfilma |
| J355517 | stressig | A2 | stresan | saspringts |
| J516723 | die Ermäßigung | A2 | popust | atlaide |
| J628189 | sportlich | A2 | sportski | sportisks |
| J322127 | die Wurst | A2 | kobasica | desa |
| J186544 | Österreich | A2 | Austrija | Austrija |
| J881477 | mittwochs | A2 | srijedom | trešdienās |
| J487278 | viermal | A2 | četiri puta | četras reizes |
| J815828 | der Star | A2 | zvijezda | zvaigzne |
| J635819 | die Kenntnisse | A2 | znanje | zināšanas |
| J126695 | wenigstens | A2 | barem | vismaz |
| J859059 | romantisch | A2 | romantičan | romantisks |
| J965771 | der Schweizer | A2 | Švajcarac | šveicietis |
| J904048 | der/das Link | A2 | link • saite | saite |
| J418631 | die Ahnung | A2 | slutnja | nojauta |
| J594846 | ausgehen | A2 | izaći | iziet (izklaidēties) |
| J251802 | der Fahrplan | A2 | vozni red | kustības saraksts |
| J190013 | der Winter | A2 | zima | ziema |
| J569514 | chatten | A2 | čavrljati | čatot |
| J329529 | montags | A2 | ponedjeljkom | pirmdienās |
| J467957 | sympathisch | A2 | simpatičan | simpātisks |
| J388797 | das Zentrum | A2 | središte | centrs |
| J682759 | das Konzert | A2 | koncert | koncerts |
| J864852 | fantastisch | A2 | fantastičan | fantastisks |
| J132068 | das Team | A2 | tim | komanda |
| J238949 | wirklich | A2 | stvarno | tiešām |
| J196953 | das Festival | A2 | festival | festivāls |
| J981316 | der Stadtplan | A2 | plan grada | pilsētas plāns |
| J579363 | nächste | A2 | recept | nākamais |
| J864635 | kontrollieren | A2 | kontrolisati | pārbaudīt |
| J978895 | der Krankenpfleger | A2 | medicinski tehničar | medbrālis |
| J124012 | die Geldbörse | A2 | novčanik | maks |
| J111134 | das Rezept | A2 | recept | recepte |
| J585741 | der/das Laptop | A2 | laptop | klēpjdators |
| J696715 | ausruhen | A2 | odmoriti se | atpūsties |
| J961914 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J292650 | das Zelt | A2 | šator | telts |
| J472572 | der Witz | A2 | vic | joks |
| J684577 | basteln | A2 | praviti rukotvorine | meistarot |
| J203858 | die Ampel | A2 | semafor | luksofors |
| J585970 | die Süßigkeiten | A2 | slatkiši | saldumi |
| J352877 | beenden | A2 | završiti | pabeigt |
| J921463 | der Motorroller | A2 | skuter | motorollers |
| J841349 | die Baustelle | A2 | gradilište | būvlaukums |
| J695027 | die Wolke | A2 | oblak | mākonis |
| J819662 | der Auszubildender | A2 | pripravnik | māceklis |
| J807211 | aufregend | A2 | uzbudljiv | aizraujošs |
| J885204 | das Radio | A2 | radio | radio |
| J636573 | komisch | A2 | čudan | dīvains |
| J956430 | das Wohnzimmer | A2 | dnevna soba | dzīvojamā istaba |
| J732462 | freitags | A2 | petkom | piektdienās |
| J699316 | das Schlafzimmer | A2 | spavaća soba | guļamistaba |
| J932950 | online | A2 | online | tiešsaistē |
| J252521 | der Workshop | A2 | radionica | darbnīca |
| J388381 | ausgeben | A2 | potrošiti | tērēt |
| J798264 | typisch | A2 | tipičan | tipisks |
| J279240 | das Taschengeld | A2 | džeparac | kabatas nauda |
| J157174 | donnerstags | A2 | četvrtkom | ceturtdienās |
| J705241 | außer | A2 | osim | izņemot |
| J458067 | leidtun | A2 | žao biti | būt žēl |
| J707284 | der Zahn | A2 | zub | zobs |
| J319267 | die Nudel | A2 | rezanac | nūdele |
| J648949 | das Quiz | A2 | kviz • viktorīna | viktorīna |
| J528151 | wünschen | A2 | željeti | vēlēt |
| J429933 | als | A2 | kao | kā |
| J191736 | hoffentlich | A2 | nadam se | cerams |
| J387931 | das Projekt | A2 | projekat | projekts |
| J224667 | preiswert | A2 | jeftin | izdevīgs |
| J276411 | auspacken | A2 | raspakirati | izsaiņot |
| J764448 | der Österreicher | A2 | Austrijanac | austrietis |
| J362382 | schweizerisch | A2 | švajcarski | šveiciešu |
| J791876 | vorher | A2 | prije | iepriekš |
| J854915 | das Tablet | A2 | tablet | planšetdators |
| J401024 | der Sportplatz | A2 | sportsko igralište | sporta laukums |
| J242102 | vorn | A2 | rezanac | priekšā |
| J196582 | der Ehepartner | A2 | bračni partner | laulātais draugs |
| J384343 | die Grippe | A2 | gripa | gripa |
| J350466 | die Zahl | A2 | broj | skaitlis |
| J274553 | sonntags | A2 | nedjeljom | svētdienās |
| J505998 | der/das Link | A2 | link | saite |
| J462422 | der Supermarkt | A2 | supermarket | lielveikals |
| J372093 | der Mechaniker | A2 | mehaničar | mehāniķis |
| J356574 | freitags | A2 | petkom • piektdienās | piektdienās |
| J761816 | der Name | A2 | ime | vārds (personas) |
| J784126 | die Verspätung | A2 | kašnjenje | kavēšanās |
| J782213 | witzig | A2 | duhovit | asprātīgs |
| J315616 | blöd | A2 | glup | stulbs |
| J976973 | der Luxemburger | A2 | Luksemburžanin | luksemburgietis |
| J994423 | der Babysitter | A2 | dadilja | aukle |
| J142140 | fotografieren | A2 | fotografisati | fotografēt |
| J930860 | raus | A2 | van | ārā |
| J598739 | das Produkt | A2 | proizvod | produkts |
| J661939 | Europa | A2 | Evropa | Eiropa |
| J512493 | österreichisch | A2 | austrijski | austriešu |
| J692415 | das Poster | A2 | plakat | plakāts |
| J569035 | der Angestellter | A2 | zaposleni | darbinieks |
| J341899 | die Reinigung | A2 | hemijsko čišćenje | ķīmiskā tīrītava |
| J465088 | der Polizist | A2 | policajac | policists |
| J724312 | nebenan | A2 | u susjedstvu | blakus |
| J883002 | der Rundgang | A2 | obilazak | apskates gājiens |
| J229340 | diskutieren | A2 | raspravljati | diskutēt |
| J427839 | der Fotoapparat | A2 | fotoaparat | fotoaparāts |
| J394484 | der Techniker | A2 | tehničar | tehniķis |
| J371021 | der Arbeitstag | A2 | radni dan | darbdiena |
| J718399 | das Stockwerk | A2 | sprat | stāvs |
| J770395 | die Gabel | A2 | viljuška | dakša |
| J816666 | der Wunsch | A2 | želja | vēlēšanās |
| J499396 | der Handwerker | A2 | zanatlija | amatnieks |
| J994235 | die Fundsachen | A2 | izgubljene stvari | atrastās mantas |
| J619026 | surfen | A2 | surfati | sērfot |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J713541 | abheben | B1 | podići | izņemt (naudu) |
| J862798 | ausschließen | B1 | isključiti | izslēgt |
| J914210 | ungewöhnlich | B1 | neobičan | neparasts |
| J855471 | das Mineralwasser | B1 | mineralna voda | minerālūdens |
| J911913 | das Haustier | B1 | kućni ljubimac | mājdzīvnieks |
| J699992 | zuschauen | B1 | gledati | skatīties |
| J413991 | die Infektion | B1 | infekcija | infekcija |
| J306474 | die Bestätigung | B1 | potvrda | apstiprinājums |
| J594920 | der Antwortbogen | B1 | list za odgovore | atbilžu lapa |
| J142150 | worüber | B1 | o čemu | par ko |
| J993868 | das Netzwerk | B1 | mreža | tīkls |
| J757536 | die Entlassung | B1 | ljubičast | atlaišana |
| J110582 | betreuen | B1 | brinuti se | aprūpēt |
| J776900 | der Respekt | B1 | poštovanje | cieņa |
| J343228 | die Software | B1 | softver | programmatūra |
| J109212 | entsorgen | B1 | zbrinuti | utilizēt |
| J261398 | verliebt | B1 | zaljubljen | iemīlējies |
| J762522 | anschaffen | B1 | nabaviti | iegādāties |
| J926133 | unheimlich | B1 | jeziv | baismīgs |
| J413815 | der Killer | B1 | ubojica | slepkava |
| J596142 | die Ausfahrt | B1 | izlaz | izbrauktuve |
| J186221 | begeistert | B1 | oduševljen | sajūsmināts |
| J995615 | die Broschüre | B1 | brošura | brošūra |
| J143277 | die Unterstützung | B1 | podrška | atbalsts |
| J924016 | die Ausnahme | B1 | izuzetak | izņēmums |
| J741189 | zugänglich | B1 | pristupačan | pieejams |
| J652464 | interkulturell | B1 | međukulturalni | starpkultūru |
| J453502 | das Kennzeichen | B1 | registarska tablica | numura zīme |
| J790657 | der Bundesrat | B1 | Savezno vijeće | Bundesrāts |
| J871111 | der Kunststoff | B1 | plastika | plastmasa |
| J715280 | nützen | B1 | koristiti | noderēt |
| J525143 | aufschreiben | B1 | zapisati | pierakstīt |
| J408279 | gleichfalls | B1 | također | tāpat arī jums |
| J990309 | überprüfen | B1 | provjeriti | pārbaudīt |
| J145701 | der Elefant | B1 | slon | zilonis |
| J490993 | die Begründung | B1 | obrazloženje | pamatojums |
| J293476 | der Klick | B1 | klik | klikšķis |
| J464362 | der Anbieter | B1 | pružalac usluga | pakalpojumu sniedzējs |
| J224274 | die Förderung | B1 | podrška | atbalsts |
| J594800 | der Pinguin | B1 | pingvin | pingvīns |
| J679017 | der Kloß | B1 | knedla | klimpa |
| J261468 | das Tennis | B1 | tenis | teniss |
| J101987 | anhaben | B1 | imati na sebi | būt mugurā |
| J457413 | ausländisch | B1 | strani | ārzemju |
| J539616 | feucht | B1 | vlažan | mitrs |
| J449248 | der/das Terminal | B1 | terminal | terminālis |
| J864879 | beruflich | B1 | profesionalan | profesionāls |
| J391545 | die Überraschung | B1 | iznenađenje | pārsteigums |
| J719862 | kritisch | B1 | kritičan | kritisks |
| J495815 | die Distanz | B1 | udaljenost | attālums |
| J844581 | der Betreuer | B1 | staratelj | aprūpētājs |
| J175604 | die Zeugin | B1 | svjedokinja | lieciniece |
| J487311 | die Jugendherberge | B1 | omladinski hostel | jauniešu viesnīca |
| J378195 | die Unterlagen | B1 | dokumentacija | dokumenti |
| J577433 | ernsthaft | B1 | ozbiljan | nopietns |
| J271668 | die Fußgängerzone | B1 | pješačka zona | gājēju zona |
| J306191 | staubsaugen | B1 | usisavati | sūkt putekļus |
| J647096 | die Badewanne | B1 | kada | vanna |
| J606812 | die Verabredung | B1 | dogovor | tikšanās |
| J960020 | fair | B1 | pošten | godīgs |
| J992667 | siezen | B1 | persirati | uzrunāt ar „Sie” |
| J201930 | wohl | B1 | vjerovatno | laikam |
| J344438 | das Hilfsmittel | B1 | pomagalo | palīglīdzeklis |
| J651564 | der Intensivkurs | B1 | intenzivni kurs | intensīvais kurss |
| J604462 | die Türkei | B1 | Turska | Turcija |
| J727240 | das Mountainbike | B1 | brdski bicikl | kalnu velosipēds |
| J879768 | die Fortsetzung | B1 | nastavak | turpinājums |
| J263284 | die Betreuung | B1 | briga | aprūpe |
| J300845 | neulich | B1 | nedavno | nesen |
| J993853 | voneinander | B1 | jedan od drugoga | vienam no otra |
| J348433 | der/das Plastik | B1 | plastika | plastmasa |
| J577565 | verpflegen | B1 | hraniti | ēdināt |
| J713554 | der Abfalleimer | B1 | kanta za smeće | atkritumu tvertne |
| J523649 | das Girokonto | B1 | tekući račun • norēķinu konts | norēķinu konts |
| J764985 | das Alphabet | B1 | abeceda | alfabēts |
| J509810 | die Ausgabe | B1 | izdanje | izdevums |
| J511374 | genauso | B1 | jednako tako | tieši tāpat |
| J800143 | die Zustimmung | B1 | saglasnost | piekrišana |
| J332453 | die Mahnung | B1 | opomena | atgādinājums (par parādu) |
| J576406 | der Hausmeister | B1 | domar | apsaimniekotājs |
| J369405 | die Gitarre | B1 | gitara | ģitāra |
| J208183 | die Personalien | B1 | osobni podaci | personas dati |
| J976541 | die Zange | B1 | kliješta | knaibles |
| J141217 | theoretisch | B1 | teoretski | teorētisks |
| J921072 | unterschiedlich | B1 | različit | atšķirīgs |
| J879781 | die Trennung | B1 | rastanak | šķiršanās |
| J638772 | der Praktikant | B1 | pripravnik | praktikants |
| J480882 | abmachen | B1 | dogovoriti | vienoties |
| J678427 | farbig | B1 | šaren | krāsains |
| J423116 | anschnallen | B1 | vezati se | piesprādzēties |
| J110044 | ausreichend | B1 | dovoljan | pietiekams |
| J402139 | ausschließlich | B1 | isključivo | tikai |
| J799489 | salzig | B1 | slan | sāļš |
| J919253 | die Tastatur | B1 | tastatura | tastatūra |
| J640740 | alternativ | B1 | alternativan | alternatīvs |
| J554980 | spätestens | B1 | najkasnije | vēlākais |
| J698143 | das Lexikon | B1 | enciklopedija | enciklopēdija |
| J728696 | Wunder | B1 | čudo | brīnums |
| J921554 | die Struktur | B1 | struktura | struktūra |
| J779131 | zugehen | B1 | odvijati se | notikt |
| J160091 | das Tram | B1 | tramvaj | tramvajs |
| J711597 | die Schulden | B1 | dugovi | parādi |
| J714792 | die Überweisung | B1 | bankovni transfer | pārskaitījums |
| J424432 | live | B1 | uživo | tiešraidē |
| J331524 | die Wissenschaft | B1 | nauka | zinātne |
| J650456 | hinterher | B1 | poslije | pēc tam |
| J276488 | die Präsentation | B1 | prezentacija | prezentācija |
| J526972 | der Pfleger | B1 | njegovatelj | kopējs |
| J747593 | der Notruf | B1 | hitni poziv | ārkārtas izsaukums |
| J220589 | der Song | B1 | pesma | dziesma |
| J252590 | das Mobiltelefon | B1 | mobilni telefon | mobilais tālrunis |
| J607635 | konservativ | B1 | konzervativan | konservatīvs |
| J856054 | konsumieren | B1 | konzumirati | patērēt |
| J957809 | das Hühnchen | B1 | piletina | cālis |
| J386170 | die DVD | B1 | DVD | DVD |
| J239840 | die Fortbildung | B1 | usavršavanje | kvalifikācijas celšana |
| J486553 | ängstlich | B1 | plašljiv | bailīgs |
| J881868 | die Zahlung | B1 | plaćanje | maksājums |
| J542809 | die Tradition | B1 | tradicija | tradīcija |
| J393929 | regional | B1 | regionalni | reģionāls |
| J674146 | der Transport | B1 | prijevoz | transports |
| J490274 | die Reservierung | B1 | rezervacija | rezervācija |
| J427429 | türkisch | B1 | turski | turku |
| J816673 | tanken | B1 | natočiti gorivo • uzpildīt degvielu | uzpildīt degvielu |
| J782238 | realistisch | B1 | realističan | reālistisks |
| J112153 | der Sozialarbeiter | B1 | socijalni radnik | sociālais darbinieks |
| J795802 | der Nationalfeiertag | B1 | državni praznik | valsts svētki |
| J134030 | die Zahnbürste | B1 | četkica za zube | zobu birste |
| J224905 | die Halbpension | B1 | polupansion | pusiepansija |
| J320485 | die Biologie | B1 | biologija | bioloģija |
| J485696 | pauschal | B1 | paušalan | kopumā |
| J324961 | die Wirkung | B1 | učinak | iedarbība |
| J429852 | tippen | B1 | kucati | rakstīt (uz tastatūras) |
| J762562 | die Entscheidung | B1 | odluka | lēmums |
| J476637 | der Umweltschutz | B1 | zaštita okoline | vides aizsardzība |
| J505539 | korrigieren | B1 | ispraviti | labot |
| J849419 | Schweiz | B1 | Švajcarska | Šveice |
| J673974 | der Wohnort | B1 | mjesto stanovanja | dzīvesvieta |
| J808729 | anerkennen | B1 | priznati | atzīt |
| J494746 | Tierpark | B1 | zoološki vrt | zooloģiskais dārzs |
| J589686 | der Rabatt | B1 | popust | atlaide |
| J949548 | taub | B1 | gluh | kurls |
| J519281 | die Rufnummer | B1 | telefonski broj | tālruņa numurs |
| J860151 | der Tourismus | B1 | turizam | tūrisms |
| J212059 | das Dessert | B1 | desert | deserts |
| J644172 | wiederholt | B1 | više puta | atkārtoti |
| J866206 | der Krankenwagen | B1 | hitna pomoć | ātrā palīdzība |
| J230835 | ausdrucken | B1 | ispisati | izdrukāt |
| J319538 | zukünftig | B1 | budući | nākotnes |
| J656989 | der Minister | B1 | ministar | ministrs |
| J388469 | cool | B1 | kul | forši |
| J619580 | der Bürgermeister | B1 | gradonačelnik | mērs |
| J522933 | soviel | B1 | koliko | cik |
| J643418 | fällig | B1 | dospio | maksājams |
| J853854 | der Migrant | B1 | migrant | migrants |
| J571352 | der Kursleiter | B1 | voditelj kursa | kursa vadītājs |
| J231818 | der Hersteller | B1 | proizvođač | ražotājs |
| J537321 | das Girokonto | B1 | tekući račun | norēķinu konts |
| J485186 | die Rückmeldung | B1 | povratna informacija | atgriezeniskā saite |
| J567889 | der Rechner | B1 | računar | dators |
| J834577 | das Golf | B1 | golf | golfs |
| J918691 | verschmutzen | B1 | zagaditi | piesārņot |
| J569404 | lila | B1 | ljubičast | violets |
| J966663 | Ukraine | B1 | Ukrajina | Ukraina |
| J806016 | beantragen | B1 | podnijeti zahtjev | pieprasīt |
| J582380 | die Berufsschule | B1 | stručna škola | arodskola |
| J789315 | betrunken | B1 | pijan | piedzēries |
| J400260 | die Fitness | B1 | fitnes | fitness |
| J696401 | jederzeit | B1 | u bilo koje vrijeme | jebkurā laikā |
| J158456 | einschließlich | B1 | uključujući • ieskaitot | ieskaitot |
| J800137 | viertens | B1 | četvrto | ceturtkārt |
| J558381 | ankündigen | B1 | najaviti | paziņot |
| J630518 | nirgendwo | B1 | nigdje | nekur |
| J383275 | die Zeichnung | B1 | crtež • zīmējums | zīmējums |
| J342777 | das Studio | B1 | studio | studija |
| J976025 | das Abo | B1 | pretplata | abonements |
| J374468 | vorne | B1 | sprijeda | priekšā |
| J995890 | die Recherche | B1 | bankomat | izpēte |
| J367694 | die Übernachtung | B1 | noćenje | nakšņošana |
| J218169 | das Golfspiel | B1 | igra golfa | golfa spēle |
| J665658 | die Nachhilfe | B1 | instrukcije | privātstundas |
| J247260 | der/die Kranke | B1 | bolesnik | slimnieks |
| J371345 | bloggen | B1 | pisati blog | rakstīt blogu |
| J960838 | die Teilzeit | B1 | nepuno radno vrijeme | nepilna slodze |
| J284804 | statistisch | B1 | statistički | statistisks |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J326866 | aufwachen | B1 | probuditi se | pamosties |
| J764182 | die Grafik | B1 | grafika | grafika |
| J894556 | der Einfall | B1 | ideja | ideja |
| J879015 | der Übersetzer | B1 | prevodilac | tulkotājs |
| J233882 | waagerecht | B1 | vodoravan | horizontāls |
| J183837 | das Forum | B1 | forum | forums |
| J128181 | selber | B1 | sam | pats |
| J639715 | die Terrasse | B1 | terasa | terase |
| J893740 | zusätzlich | B1 | dodatni | papildu |
| J463242 | die Betriebsrätin | B1 | članica radničkog vijeća | uzņēmuma padomes locekle |
| J117010 | die Wirtschaft | B1 | privreda | saimniecība |
| J240575 | der Akku | B1 | baterija | akumulators |
| J277906 | der Ausdruck | B1 | izraz | izteiciens |
| J439933 | die Einzahlung | B1 | uplata | iemaksa |
| J949224 | der Bundeskanzler | B1 | savezni kancelar | federālais kanclers |
| J119798 | städtisch | B1 | gradski | pilsētas |
| J366882 | die Zweitsprache | B1 | drugi jezik | otrā valoda |
| J597384 | die Anwältin | B1 | advokatica | advokāte |
| J150518 | der Tagesablauf | B1 | dnevni raspored | dienas kārtība |
| J373028 | abwärts | B1 | nadolje | lejup |
| J751770 | das Müsli | B1 | musli | musli |
| J541844 | violett | B1 | ljubičast | violets |
| J495322 | das Abonnement | B1 | pretplata | abonements |
| J297046 | okay | B1 | u redu | labi |
| J410506 | der/die Studierende | B1 | student | students |
| J840217 | abonnieren | B1 | pretplatiti se | abonēt |
| J673633 | irgendwann | B1 | jednom | kādreiz |
| J577729 | national | B1 | nacionalni | nacionāls |
| J837773 | die Planung | B1 | planiranje | plānošana |
| J424313 | schminken | B1 | šminkati se | grimēties |
| J709886 | vermissen | B1 | nedostajati | ilgoties |
| J154813 | twittern | B1 | tvitovati | tvītot |
| J118439 | garantieren | B1 | garantovati | garantēt |
| J512689 | zahlreich | B1 | brojan | daudzi |
| J673580 | worum | B1 | o čemu | par ko |
| J583877 | das Trinkgeld | B1 | bakšiš | dzeramnauda |
| J447216 | die Fachfrau | B1 | stručnjakinja | speciāliste |
| J644634 | passiv | B1 | pasivan | pasīvs |
| J591085 | spüren | B1 | osjetiti | sajust |
| J198489 | runterwerfen | B1 | baciti dolje • nomest lejā | nomest lejā |
| J771837 | die Klassenarbeit | B1 | pismena zadaća | kontroldarbs |
| J230783 | die Therapie | B1 | terapija | terapija |
| J997572 | kaputtmachen | B1 | pokvariti | salauzt |
| J231650 | das Taschentuch | B1 | maramica | kabatlakats |
| J610323 | googeln | B1 | guglati | meklēt Google |
| J767904 | das Wörterbuch | B1 | rječnik | vārdnīca |
| J143672 | die Kindertagesstätte | B1 | dječji vrtić | bērnudārzs |
| J479317 | der Geldautomat | B1 | bankomat | bankomāts |
| J621979 | das Zertifikat | B1 | certifikat | sertifikāts |
| J701138 | die Plattform | B1 | platforma | platforma |
| J348666 | die Recherche | B1 | istraživanje | izpēte |
| J392940 | der Verlierer | B1 | gubitnik | zaudētājs |
| J965098 | der Lift | B1 | lift | lifts |
| J775818 | das Erlebnis | B1 | doživljaj | piedzīvojums |
| J887045 | sodass | B1 | tako da | tā ka |
| J648231 | der Trend | B1 | trend | tendence |
| J783973 | zusagen | B1 | pristati | piekrist |
| J203845 | die Müllabfuhr | B1 | odvoz smeća | atkritumu izvešana |
| J111952 | hinweisen | B1 | upozoriti | norādīt |
| J449368 | die Reportage | B1 | reportaža | reportāža |
| J262288 | vergnügt | B1 | veseo | jautrs |
| J931669 | der Profisportler | B1 | profesionalni sportaš | profesionāls sportists |
| J487652 | die Erholung | B1 | odmor | atpūta |
| J971677 | der Ingenieur | B1 | inženjer | inženieris |
| J994790 | der Manager | B1 | menadžer | menedžeris |
| J679412 | die Milliarde | B1 | milijarda | miljards |
| J568933 | das Waschmittel | B1 | deterdžent | mazgāšanas līdzeklis |
| J347758 | außen | B1 | vani | ārpusē |
| J193354 | die Statistik | B1 | statistika | statistika |
| J949298 | geschieden | B1 | razveden | šķīries |
| J812309 | finanziell | B1 | finansijski | finansiāls |
| J411928 | die Diskothek | B1 | diskoteka | diskotēka |
| J967871 | hochladen | B1 | učitati | augšupielādēt |
| J266511 | maximal | B1 | najviše | maksimāli |
| J952116 | die Vermittlung | B1 | posredovanje | starpniecība |
| J642468 | der Moderator | B1 | voditelj | vadītājs (raidījuma) |
| J345701 | die Feuerwehr | B1 | vatrogasci | ugunsdzēsēji |
| J848749 | der Elefant | B1 | slon • zilonis | zilonis |
| J395147 | der Anrufbeantworter | B1 | telefonska sekretarica | automātiskais atbildētājs |
| J305446 | die Realität | B1 | stvarnost | realitāte |
| J732782 | der Ausdruck | B1 | izraz • izteiciens | izteiciens |
| J131960 | die Besprechung | B1 | sastanak | apspriede |
| J187949 | voraussichtlich | B1 | vjerovatno | paredzams |
| J417147 | der Mieter | B1 | stanar | īrnieks |
| J240128 | zumindest | B1 | barem | vismaz |
| J207691 | zuordnen | B1 | pridružiti | piekārtot |
| J488224 | das Prost | B1 | živjeli | prieka! |
| J285143 | die Zeichnung | B1 | crtež | zīmējums |
| J847494 | feststehen | B1 | biti utvrđen | būt noteiktam |
| J268194 | tanken | B1 | natočiti gorivo | uzpildīt degvielu |
| J950794 | das Verständnis | B1 | razumijevanje | sapratne |
| J583232 | das Verkehrszeichen | B1 | prometni znak | ceļa zīme |
| J712586 | die Lehrstelle | B1 | mjesto za šegrta | mācekļa vieta |
| J532064 | die Wunde | B1 | rana | brūce |
| J424622 | der Wirt | B1 | krčmar | krodzinieks |
| J562355 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J292802 | ausrichten | B1 | prenijeti | nodot (ziņu) |
| J164764 | der Verbrecher | B1 | zločinac | noziedznieks |
| J688971 | der Faktor | B1 | faktor | faktors |
| J865556 | die Überstunde | B1 | prekovremeni sat | virsstunda |
| J316362 | der Alltag | B1 | svakodnevica | ikdiena |
| J624358 | der Laster | B1 | kamion | kravas automašīna |
| J935375 | die Überweisung | B1 | modul | pārskaitījums |
| J553106 | der Beleg | B1 | račun | čeks |
| J370742 | der Schreck | B1 | strah | izbīlis |
| J908314 | die Integration | B1 | integracija | integrācija |
| J994376 | spazieren | B1 | šetati | pastaigāties |
| J324315 | rechtlich | B1 | pravni | juridisks |
| J399996 | speziell | B1 | poseban | īpašs |
| J905545 | die Vollzeit | B1 | puno radno vrijeme | pilna slodze |
| J976879 | hupen | B1 | trubiti | taurēt |
| J856969 | die Forschung | B1 | istraživanje | pētniecība |
| J451792 | der Friede | B1 | mir | miers |
| J175855 | die Veranstaltung | B1 | priredba | pasākums |
| J916593 | die Forderung | B1 | zahtjev | prasība |
| J513230 | die Theorie | B1 | teorija | teorija |
| J605902 | der Strafzettel | B1 | kazna | soda kvīts |
| J469629 | die Fantasie | B1 | mašta | fantāzija |
| J202590 | die Kneipe | B1 | kafana | krogs |
| J228131 | die Zweitsprache | B1 | drugi jezik • otrā valoda | otrā valoda |
| J450605 | die Metropole | B1 | metropola | metropole |
| J170296 | der Snack | B1 | grickalica | uzkoda |
| J106680 | das Jahrtausend | B1 | dovoljan | gadu tūkstotis |
| J210619 | mittags | B1 | u podne | pusdienlaikā |
| J267870 | der Unternehmer | B1 | preduzetnik | uzņēmējs |
| J474675 | der Metzger | B1 | mesar | miesnieks |
| J339203 | wirken | B1 | djelovati | iedarboties |
| J259302 | jeweils | B1 | svaki put | katrreiz |
| J337391 | Medien | B1 | mediji | plašsaziņas līdzekļi |
| J291515 | der Profi | B1 | profesionalac | profesionālis |
| J832372 | der Architekt | B1 | arhitekta | arhitekts |
| J786659 | vorhin | B1 | maloprije | nupat |
| J890439 | taub | B1 | barem | kurls |
| J526010 | sämtliche | B1 | svi | visi |
| J147020 | der Einbruch | B1 | provala | ielaušanās |
| J951008 | auseinander | B1 | razdvojeno | šķirti |
| J563210 | die Methode | B1 | metoda | metode |
| J513307 | absolut | B1 | apsolutno | absolūti |
| J226988 | das Tram | B1 | omladinski hostel | tramvajs |
| J136959 | die Mittelschule | B1 | srednja škola | vidusskola |
| J762433 | stilistisch | B1 | stilistički | stilistisks |
| J882714 | ausfallen | B1 | otpasti | nenotikt |
| J391373 | das Modul | B1 | modul | modulis |
| J212499 | befriedigend | B1 | zadovoljavajući | apmierinošs |
| J126069 | ukrainisch | B1 | ukrajinski | ukraiņu |
| J540841 | der Bikini | B1 | bikini | bikini |
| J474262 | genehmigen | B1 | odobriti | atļaut |
| J526902 | begrenzt | B1 | ograničen | ierobežots |
| J266840 | die Show | B1 | šou | šovs |
| J634425 | die Unterhaltung | B1 | razgovor | saruna |
| J213493 | Reform | B1 | reforma | reforma |
| J560347 | der Wohnsitz | B1 | prebivalište | dzīvesvieta (deklarētā) |
| J996380 | die Mathe | B1 | matematika | matemātika |
| J812999 | die Überzeugung | B1 | uvjerenje | pārliecība |
| J525334 | das Haustier | B1 | kućni ljubimac • mājdzīvnieks | mājdzīvnieks |
| J597259 | die Zahncreme | B1 | pasta za zube | zobu pasta |
| J940202 | sinnvoll | B1 | smislen | jēgpilns |
| J244813 | das Jahrtausend | B1 | milenij | gadu tūkstotis |
| J700450 | die Wiederholung | B1 | ponavljanje | atkārtojums |
| J120030 | traditionell | B1 | tradicionalan | tradicionāls |
| J648147 | der Protest | B1 | protest | protests |
| J207510 | Daten | B1 | podaci | dati |
| J458696 | die Annonce | B1 | oglas | sludinājums |
| J115956 | der Knödel | B1 | knedla | klimpa |
| J864442 | der Umtausch | B1 | zamjena | apmaiņa |
| J173145 | umso | B1 | utoliko | jo |
| J643389 | gewöhnt | B1 | naviknut | pieradis |
| J799330 | die Übersetzung | B1 | prijevod | tulkojums |
| J189818 | der Azubi | B1 | pripravnik | māceklis |
| J241458 | die Mobilität | B1 | mobilnost | mobilitāte |
| J438744 | wahnsinnig | B1 | lud | traks |
| J614775 | der/die Tote | B1 | mrtvac | mirušais |
| J518876 | der Lerner | B1 | učenik | apguvējs |
| J644462 | die Zutaten | B1 | sastojci | sastāvdaļas |
| J220229 | der Beleg | B1 | svjedok | čeks |
| J295861 | dauernd | B1 | stalno | nepārtraukti |
| J879763 | der Wissenschaftler | B1 | naučnik | zinātnieks |
| J327875 | zuständig | B1 | nadležan | atbildīgs |
| J598642 | einzahlen | B1 | uplatiti | iemaksāt |
| J835374 | das Buffet | B1 | švedski stol | bufete |
| J841373 | das Smartphone | B1 | pametni telefon | viedtālrunis |
| J892713 | erkältet | B1 | prehlađen | saaukstējies |
| J175659 | der Radfahrer | B1 | biciklist | velosipēdists |
| J653541 | die Mülltonne | B1 | kanta za đubre | atkritumu konteiners |
| J349566 | das Steak | B1 | odrezak | steiks |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J215106 | mailen | B1 | poslati e-mail | sūtīt e-pastu |
| J288435 | die Vermietung | B1 | iznajmljivanje | izīrēšana |
| J100551 | die Umfrage | B1 | anketa | aptauja |
| J288581 | der Gehsteig | B1 | trotoar | ietve |
| J751309 | vorhaben | B1 | namjeravati | plānot |
| J288690 | der Ketschup | B1 | kečap | kečups |
| J962825 | der Song | B1 | pjesma | dziesma |
| J182046 | zerstören | B1 | uništiti | iznīcināt |
| J418529 | der Steward | B1 | stjuard | stjuarts |
| J827946 | die Versichertenkarte | B1 | kartica zdravstvenog osiguranja | apdrošināšanas karte |
| J729557 | das Souvenir | B1 | suvenir | suvenīrs |
| J216195 | abbiegen | B1 | skrenuti | nogriezties |
| J802409 | der Kopierer | B1 | fotokopir aparat | kopētājs |
| J924862 | das Zeichen | B1 | znak | zīme |
| J104582 | die Konkurrenz | B1 | konkurencija | konkurence |
| J720042 | der Spot | B1 | reklamni spot | reklāmas klips |
| J112401 | die Steckdose | B1 | utičnica | kontaktligzda |
| J187272 | kopieren | B1 | kopirati | kopēt |
| J167225 | öfter | B1 | češće | biežāk |
| J720717 | zählen | B1 | brojati | skaitīt |
| J270433 | der Kontinent | B1 | kontinent | kontinents |
| J113371 | die Konkurrenz | B1 | konkurencija • konkurence | konkurence |
| J574502 | operieren | B1 | operisati | operēt |
| J501852 | tagsüber | B1 | danju | dienā |
| J715463 | inklusive | B1 | uključujući | ieskaitot |
| J855891 | der Zeitpunkt | B1 | trenutak | brīdis |
| J618683 | der Anspruch | B1 | pravo | prasība |
| J350852 | normalerweise | B1 | obično | parasti |
| J576611 | installieren | B1 | instalirati | instalēt |
| J732048 | runterwerfen | B1 | baciti dolje | nomest lejā |
| J492767 | das Sandwich | B1 | sendvič | sviestmaize |
| J520181 | einschließlich | B1 | uključujući | ieskaitot |
| J136282 | ansprechen | B1 | osloviti | uzrunāt |
| J535087 | der Kontinent | B1 | kontinent • kontinents | kontinents |
| J209776 | die Entlassung | B1 | otkaz | atlaišana |
| J547671 | die Couch | B1 | kauč | dīvāns |
| J568303 | zelten | B1 | kampovati | dzīvot teltī |
| J571426 | das Suchtmittel | B1 | sredstvo ovisnosti | atkarību izraisoša viela |
| J360100 | vormittags | B1 | prijepodne | priekšpusdienā |
| J569561 | schick | B1 | elegantan | elegants |
| J671339 | die Reklame | B1 | reklama | reklāma |
| J302341 | zentral | B1 | središnji | centrāls |
| J927660 | die City | B1 | središte grada | pilsētas centrs |
| J318272 | reduzieren | B1 | smanjiti | samazināt |
| J210157 | flexibel | B1 | fleksibilan | elastīgs |
| J540657 | der Bundespräsident | B1 | savezni predsjednik | federālais prezidents |
| J551870 | das Kennzeichen | B1 | registarska tablica • numura zīme | numura zīme |
| J903245 | die Arbeitsstelle | B1 | radno mjesto | darbavieta |
| J857414 | anzeigen | B1 | prijaviti | ziņot (policijai) |
| J576341 | ausreichen | B1 | biti dovoljan | pietikt |
| J723268 | rauf | B1 | gore | augšā |
| J994623 | der Einbrecher | B1 | provalnik | kramplauzis |
| J920760 | die Erhöhung | B1 | povećanje | paaugstinājums |
| J330267 | wütend | B1 | bijesan | nikns |
| J481332 | das Kraftfahrzeug | B1 | motorno vozilo | mehāniskais transportlīdzeklis |
| J399607 | minimal | B1 | minimalan | minimāls |
| J716131 | der Zeuge | B1 | svjedok | liecinieks |
| J681796 | zurechtkommen | B1 | snaći se | tikt galā |
| J316528 | die Migration | B1 | migracija | migrācija |
| J470977 | die Uniform | B1 | uniforma | uniforma |
| J840373 | das Amt | B1 | kancelarija | iestāde |
| J518618 | die Aushilfe | B1 | pomoćni radnik | palīgstrādnieks |
| J137056 | die Technologie | B1 | tehnologija | tehnoloģija |
| J926324 | die Enttäuschung | B1 | razočaranje | vilšanās |
| J359048 | die Zeile | B1 | redak | rinda |
| J316000 | der Fachmann | B1 | stručnjak | speciālists |
| J315436 | die Akademie | B1 | akademija | akadēmija |
| J820083 | anschließen | B1 | priključiti | pieslēgt |
| J283401 | der Swimmingpool | B1 | bazen | peldbaseins |
| J972905 | die Qualifikation | B1 | kvalifikacija | kvalifikācija |
| J666219 | Ostsee | B1 | Baltičko more | Baltijas jūra |
| J717561 | der Ukrainer | B1 | Ukrajinac | ukrainis |
| J678709 | die Bedienungsanleitung | B1 | uputstvo za upotrebu | lietošanas instrukcija |
| J960011 | die Sauce | B1 | sos | mērce |
| J988561 | chic | B1 | elegantan | elegants |
| J385230 | die Wolle | B1 | vuna | vilna |
| J639250 | präsentieren | B1 | predstaviti | prezentēt |
| J789961 | abheben | B1 | središte grada | izņemt (naudu) |
| J435658 | virtuell | B1 | virtualan | virtuāls |
| J593543 | das Cola | B1 | kola | kola |
| J909319 | abwaschen | B1 | prati suđe | mazgāt traukus |
| J852511 | die Kommunikation | B1 | komunikacija | saziņa |
| J766789 | strafbar | B1 | kažnjiv | sodāms |
| J262897 | die Wanderung | B1 | planinarenje | pārgājiens |
| J507507 | digital | B1 | digitalan | digitāls |
| J511054 | die Mülltonne | B1 | kanta za smeće | atkritumu konteiners |
| J328740 | gucken | B1 | gledati | skatīties |
| J316676 | dekorieren | B1 | ukrasiti | dekorēt |
| J463719 | der Bauernhof | B1 | farma | lauku sēta |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J884863 | auslassen | B2 | izostaviti | izlaist |
| J903732 | hinsehen | B2 | pogledati | paskatīties |
| J916201 | der Ermittler | B2 | istražitelj | izmeklētājs |
| J832109 | aufwecken | B2 | probuditi | pamodināt |
| J243434 | die Option | B2 | opcija | iespēja |
| J414812 | hoffnungslos | B2 | beznadan | bezcerīgs |
| J140364 | plagen | B2 | mučiti | mocīt |
| J692810 | aufgrund | B2 | zbog | sakarā ar |
| J142119 | herrje | B2 | jao | ak vai |
| J262431 | neidisch | B2 | dinamit | skaudīgs |
| J396209 | fesseln | B2 | svezati | sasiet |
| J842444 | lausig | B2 | jadan | nožēlojams |
| J707006 | die Episode | B2 | epizoda | sērija |
| J779297 | anfahren | B2 | udariti autom | uzbraukt |
| J194535 | identisch | B2 | identičan | identisks |
| J747867 | der Kumpel | B2 | prijatelj | draugs |
| J256703 | einjagen | B2 | utjerati | iedvest (bailes) |
| J310259 | der Spion | B2 | špijun | spiegs |
| J952718 | irgendetwas | B2 | nešto | kaut kas |
| J795941 | rammen | B2 | udariti | ietriekties |
| J367497 | der Herrgott | B2 | Gospodin Bog | Dievs Kungs |
| J766079 | der Karton | B2 | kartonska kutija | kartona kaste |
| J998836 | die Unschuld | B2 | municija | nevainība |
| J271893 | beeindrucken | B2 | impresionirati | atstāt iespaidu |
| J126738 | entgehen | B2 | izmaknuti | izvairīties |
| J169784 | die Melodie | B2 | melodija | melodija |
| J557817 | ruinieren | B2 | upropastiti • sabojāt | sabojāt |
| J289054 | drauf | B2 | na tome | virsū |
| J502865 | deaktivieren | B2 | deaktivirati | deaktivizēt |
| J143005 | die Kreatur | B2 | stvorenje | radījums |
| J973765 | erstklassig | B2 | prvoklasan | pirmklasīgs |
| J383349 | hopp | B2 | hop | hop |
| J643629 | ticken | B2 | kucati | tikšķēt |
| J697396 | reichlich | B2 | obilan | bagātīgs |
| J380130 | psychisch | B2 | psihički | psihisks |
| J401898 | bemerkenswert | B2 | izvanredan | ievērojams |
| J895401 | der Dollar | B2 | dolar | dolārs |
| J937826 | der Coach | B2 | trener • treneris | treneris |
| J954924 | vergraben | B2 | zakopati | aprakt |
| J854573 | leidenschaftlich | B2 | strastven | kaislīgs |
| J713444 | sicherlich | B2 | sigurno | noteikti |
| J532446 | klarmachen | B2 | razjasniti | izskaidrot |
| J928611 | das Motto | B2 | geslo | devīze |
| J900949 | nee | B2 | ne | nē |
| J608645 | die Galaxie | B2 | galaksija | galaktika |
| J940877 | weiterhin | B2 | i dalje | arī turpmāk |
| J266964 | ausprobieren | B2 | isprobati | izmēģināt |
| J594690 | entfernt | B2 | udaljen | attāls |
| J660361 | der/das Dschungel | B2 | džungla | džungļi |
| J307550 | das Mail | B2 | e-mail | e-pasts |
| J161671 | die Medaille | B2 | medalja | medaļa |
| J931437 | klassisch | B2 | klasičan | klasisks |
| J626269 | der Graf | B2 | grof | grāfs |
| J575086 | die Phase | B2 | faza | fāze |
| J692901 | profitieren | B2 | profitirati | gūt labumu |
| J936392 | riskant | B2 | riskantan | riskants |
| J447086 | die Flagge | B2 | zastava | karogs |
| J656916 | die Liga | B2 | liga | līga |
| J706395 | spendieren | B2 | častiti | izmaksāt |
| J919742 | doof | B2 | glup | stulbs |
| J219507 | das Autogramm | B2 | autogram | autogrāfs |
| J115427 | der Prinz | B2 | princ | princis |
| J685759 | kontaktieren | B2 | kontaktirati | sazināties |
| J443798 | herbringen | B2 | donijeti ovamo | atnest šurp |
| J503001 | die Substanz | B2 | supstanca | viela |
| J697069 | der Trip | B2 | putovanje | brauciens |
| J595474 | inspirieren | B2 | nadahnuti | iedvesmot |
| J170150 | das Dynamit | B2 | dinamit | dinamīts |
| J825447 | irgendwer | B2 | netko | kāds |
| J827008 | die Wende | B2 | preokret | pagrieziens |
| J689368 | ausrechnen | B2 | izračunati | aprēķināt |
| J543711 | der Admiral | B2 | admiral | admirālis |
| J479437 | das Budget | B2 | budžet | budžets |
| J858678 | soweit | B2 | koliko | ciktāl |
| J635978 | der Berliner | B2 | Berlinac | berlīnietis |
| J848293 | professionell | B2 | profesionalan | profesionāls |
| J636007 | der Dolch | B2 | bodež | duncis |
| J564023 | der Eindringling | B2 | uljez | iebrucējs |
| J209207 | die Rakete | B2 | raketa | raķete |
| J257949 | auffangen | B2 | uhvatiti | noķert |
| J297928 | durchgeknallt | B2 | šašav | sajucis |
| J737433 | aufteilen | B2 | podijeliti | sadalīt |
| J803008 | der Wal | B2 | kit | valis |
| J987270 | der Zauber | B2 | čarolija | burvība |
| J902576 | der Applaus | B2 | aplauz | aplausi |
| J198142 | der Zaun | B2 | ograda | žogs |
| J515194 | der Kardinal | B2 | pobunjenik | kardināls |
| J255814 | provozieren | B2 | provocirati | provocēt |
| J242233 | entschieden | B2 | odlučan | apņēmīgs |
| J575631 | die Geisel | B2 | talac | ķīlnieks |
| J194658 | die Lektion | B2 | lekcija | mācība |
| J482099 | reinziehen | B2 | uvući | ievilkt |
| J301292 | weitermachen | B2 | nastaviti • turpināt | turpināt |
| J508896 | weggehen | B2 | otići | aiziet |
| J154495 | rauskommen | B2 | izaći | iznākt ārā |
| J982495 | wiehern | B2 | rzati | zviegt |
| J871565 | hinterlassen | B2 | ostaviti | atstāt |
| J881667 | das Visier | B2 | zlikovac | tēmeklis |
| J834549 | der Teenager | B2 | tinejdžer | pusaudzis |
| J339185 | ruinieren | B2 | upropastiti | sabojāt |
| J382787 | das Tausend | B2 | hiljada | tūkstotis |
| J276044 | bedrohlich | B2 | prijeteći | draudīgs |
| J882177 | der Zwang | B2 | prisila | piespiešana |
| J919291 | der Highway | B2 | autocesta | šoseja |
| J771638 | der Football | B2 | američki fudbal | amerikāņu futbols |
| J880212 | der Senator | B2 | senator | senators |
| J710826 | wonach | B2 | za čim | pēc kā |
| J594206 | massiv | B2 | masivan | masīvs |
| J557115 | heutzutage | B2 | danas | mūsdienās |
| J741504 | verflucht | B2 | proklet | nolādēts |
| J824688 | bereithalten | B2 | držati spremnim | turēt gatavībā |
| J228676 | die Wirklichkeit | B2 | stvarnost | īstenība |
| J834731 | besorgt | B2 | zabrinut • norūpējies | norūpējies |
| J393154 | biologisch | B2 | biološki | bioloģisks |
| J186688 | das Archiv | B2 | arhiv | arhīvs |
| J239894 | pennen | B2 | spavati | gulēt (sarunvalodā) |
| J889610 | geheimnisvoll | B2 | tajanstven | noslēpumains |
| J844946 | nirgendwohin | B2 | nikamo | nekur |
| J504714 | der Krach | B2 | buka | troksnis |
| J446100 | der Butler | B2 | batler | sulainis |
| J401484 | sicherstellen | B2 | osigurati | nodrošināt |
| J336728 | wegkommen | B2 | pobjeći | tikt prom |
| J410821 | schiefgehen | B2 | poći po zlu | neizdoties |
| J612194 | eingreifen | B2 | intervenisati | iejaukties |
| J203148 | vornehm | B2 | otmjen | cēls |
| J995590 | der Informant | B2 | doušnik | informators |
| J296732 | hinkriegen | B2 | uspjeti | padarīt |
| J969463 | weglaufen | B2 | pobjeći | aizbēgt |
| J522810 | das Geschrei | B2 | vika | kliegšana |
| J937100 | erneut | B2 | ponovno | atkal |
| J725382 | runterkommen | B2 | sići | nokāpt lejā |
| J534708 | ausbrechen | B2 | pobjeći | izbēgt |
| J849628 | offenbaren | B2 | otkriti | atklāt |
| J587411 | die Meile | B2 | milja | jūdze |
| J587925 | das Motel | B2 | motel | motelis |
| J863427 | der Segen | B2 | blagoslov | svētība |
| J712253 | ansonsten | B2 | inače | citādi |
| J356795 | der Knecht | B2 | sluga | kalps |
| J340711 | der Baseball | B2 | bejzbol | beisbols |
| J733624 | der Gouverneur | B2 | guverner | gubernators |
| J742514 | flirten | B2 | flertovati | flirtēt |
| J503570 | die Kreatur | B2 | stvorenje • radījums | radījums |
| J263651 | die Trompete | B2 | truba | trompete |
| J229126 | bewaffnen | B2 | naoružati | apbruņot |
| J455014 | zerbrechen | B2 | razbiti se | saplīst |
| J414911 | der Rebell | B2 | pobunjenik • dumpinieks | dumpinieks |
| J859571 | womit | B2 | čime | ar ko |
| J126280 | ausleihen | B2 | posuditi | aizņemties |
| J514965 | der Tempel | B2 | hram | templis |
| J731761 | heimkommen | B2 | doći kući | pārnākt mājās |
| J675101 | das Klo | B2 | toalet | tualete |
| J572158 | schnallen | B2 | shvatiti | saprast (sarunvalodā) |
| J836450 | der Standort | B2 | lokacija | atrašanās vieta |
| J338513 | moralisch | B2 | moralan | morāls |
| J311003 | stundenlang | B2 | satima | stundām ilgi |
| J337861 | ausdenken | B2 | izmisliti | izdomāt |
| J242075 | die Mafia | B2 | mafija | mafija |
| J752675 | spirituell | B2 | duhovan • garīgs | garīgs |
| J522785 | davonlaufen | B2 | pobjeći | aizbēgt |
| J804207 | erstmal | B2 | najprije | vispirms |
| J351551 | der Herrscher | B2 | vladar | valdnieks |
| J854024 | ohnehin | B2 | ionako | tā kā tā |
| J548753 | charmant | B2 | šarmantan | burvīgs |
| J291877 | fertigmachen | B2 | dovršiti | pabeigt |
| J225432 | auffinden | B2 | pronaći | atrast |
| J709295 | schmuggeln | B2 | švercovati | kontrabandēt |
| J640666 | der Herzog | B2 | vojvoda | hercogs |
| J358538 | der Ausbruch | B2 | bijeg | izlaušanās |
| J939594 | vermasseln | B2 | zabrljati | sabojāt |
| J110507 | das Argument | B2 | argument | arguments |
| J435118 | schwedisch | B2 | švedski | zviedru |
| J564905 | der Vetter | B2 | bratić | brālēns |
| J643528 | nachkommen | B2 | doći poslije | nākt pakaļ |
| J975559 | die Heirat | B2 | vjenčanje | laulības |
| J987664 | die Logik | B2 | logika | loģika |
| J793494 | tragisch | B2 | tragičan | traģisks |
| J851858 | igitt | B2 | fuj | fui |
| J715451 | die Konzentration | B2 | koncentracija | koncentrēšanās |
| J339562 | die Autopsie | B2 | obdukcija | autopsija |
| J220760 | das Dinner | B2 | večera | vakariņas |
| J812132 | bunkern | B2 | gomilati | uzkrāt |
| J972185 | der Mandant | B2 | klijent | klients (advokāta) |
| J637528 | der Schwachkopf | B2 | glupan | muļķis |
| J928081 | kassieren | B2 | naplatiti | iekasēt |
| J736608 | die Korrektur | B2 | ispravak | labojums |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J853239 | die Kutsche | B2 | kočija | kariete |
| J785286 | unsichtbar | B2 | nevidljiv | neredzams |
| J164049 | fernhalten | B2 | držati podalje | turēt pa gabalu |
| J905426 | das Visier | B2 | nišan | tēmeklis |
| J878082 | ausrauben | B2 | opljačkati | aplaupīt |
| J129745 | der Helikopter | B2 | helikopter | helikopters |
| J804403 | reinlassen | B2 | pustiti unutra | ielaist |
| J369679 | auflegen | B2 | spustiti slušalicu | nolikt klausuli |
| J554399 | die Nachbarschaft | B2 | susjedstvo | apkaime |
| J538257 | der Yankee | B2 | Jenki | jenkijs |
| J221872 | die Vision | B2 | vizija | vīzija |
| J582544 | der Kurier | B2 | kurir | kurjers |
| J354376 | zuschlagen | B2 | udariti | iesist |
| J120655 | die Zauberei | B2 | čarobnjaštvo | burvestība |
| J312085 | die Ehrlichkeit | B2 | poštenje | godīgums |
| J545396 | die Bestie | B2 | zvijer | zvērs |
| J411960 | die Division | B2 | divizija | divīzija |
| J467638 | definieren | B2 | definisati | definēt |
| J463295 | drunter | B2 | ispod | apakšā |
| J667367 | die Zigarre | B2 | cigara | cigārs |
| J522095 | der Nachtisch | B2 | desert | deserts |
| J220256 | scannen | B2 | skenirati | skenēt |
| J867205 | einbringen | B2 | donijeti | ienest |
| J797119 | die Story | B2 | priča | stāsts |
| J554700 | der Inspektor | B2 | inspektor | inspektors |
| J746955 | rumlaufen | B2 | motati se | staigāt apkārt |
| J104140 | wiederhaben | B2 | dobiti natrag | dabūt atpakaļ |
| J951631 | der Psychopath | B2 | psihopat | psihopāts |
| J389221 | einbauen | B2 | ugraditi | iebūvēt |
| J333312 | aufdecken | B2 | razotkriti | atklāt |
| J878536 | der Whisky | B2 | viski | viskijs |
| J224657 | die Patrouille | B2 | patrola | patruļa |
| J383914 | durchdrehen | B2 | poludjeti | zaudēt savaldību |
| J490044 | aua | B2 | au | ai |
| J217078 | plagen | B2 | mučiti • mocīt | mocīt |
| J126233 | der General | B2 | general | ģenerālis |
| J676372 | flehen | B2 | preklinjati | lūgties |
| J229421 | beschneiden | B2 | obrezati | apgriezt |
| J951769 | klauen | B2 | ukrasti | zagt |
| J828838 | die Magd | B2 | sluškinja | kalpone |
| J699781 | quitt | B2 | kvit | kvit |
| J440945 | woran | B2 | na što | pie kā |
| J678762 | die Ranch | B2 | ranč | rančo |
| J869790 | der Schwachsinn | B2 | glupost | muļķības |
| J525904 | der/das Radar | B2 | radar | radars |
| J434845 | der/das Alien | B2 | vanzemaljac | citplanētietis |
| J388101 | chinesisch | B2 | kineski | ķīniešu |
| J365522 | der Verlass | B2 | pouzdanost | paļaušanās |
| J192318 | besoffen | B2 | pijan | piedzēries |
| J990921 | aufbauen | B2 | izgraditi | uzbūvēt |
| J132057 | vorfahren | B2 | dovesti se | piebraukt |
| J935676 | apropos | B2 | usput | starp citu |
| J384165 | hierhin | B2 | ovamo | šurp |
| J841500 | ergehen | B2 | proći | klāties |
| J442301 | der Bischof | B2 | biskup | bīskaps |
| J286052 | untergehen | B2 | potonuti | nogrimt |
| J256186 | hegen | B2 | gajiti | lolot |
| J357098 | auftreiben | B2 | nabaviti | sadabūt |
| J307868 | pusten | B2 | puhati | pūst |
| J725826 | derzeit | B2 | trenutačno | pašlaik |
| J706472 | das Medium | B2 | medij | medijs |
| J117187 | enorm | B2 | ogroman | milzīgs |
| J390040 | die Prinzessin | B2 | princeza | princese |
| J740680 | besorgt | B2 | zabrinut | norūpējies |
| J652401 | verstorben | B2 | preminuo | miris |
| J510657 | der Orden | B2 | odlikovanje | ordenis |
| J627675 | pur | B2 | čist | tīrs |
| J890659 | griechisch | B2 | grčki | grieķu |
| J143968 | der Abgeordneter | B2 | zastupnik | deputāts |
| J606493 | die Ausschau | B2 | vrebanje | raudzīšanās |
| J381426 | hinfahren | B2 | odvesti se tamo | aizbraukt turp |
| J540888 | der Tiger | B2 | tigar | tīģeris |
| J526315 | der Zentimeter | B2 | centimetar | centimetrs |
| J626903 | der Bursche | B2 | momak | puisis |
| J903863 | liebevoll | B2 | nježan | mīlošs |
| J379062 | der Psychiater | B2 | obilan | psihiatrs |
| J228095 | verdecken | B2 | prekriti | aizsegt |
| J240725 | medizinisch | B2 | medicinski | medicīnisks |
| J191460 | aushalten | B2 | izdržati | izturēt |
| J908381 | hinkommen | B2 | stići | nokļūt |
| J837375 | der Boss | B2 | šef | boss |
| J759167 | der Altar | B2 | oltar | altāris |
| J793254 | das Pfund | B2 | funta | mārciņa |
| J880447 | das Quartier | B2 | smještaj | mītne |
| J256677 | der Freak | B2 | čudak | dīvainis |
| J393649 | beeindruckend | B2 | impresivan | iespaidīgs |
| J684190 | der Scherz | B2 | šala | joks |
| J690477 | jedermann | B2 | svatko | ikviens |
| J256774 | der Terrorist | B2 | terorist | terorists |
| J231508 | auffliegen | B2 | biti razotkriven | tikt atklātam |
| J483308 | heikel | B2 | škakljiv | delikāts |
| J737905 | das Gebiss | B2 | zubi | zobi |
| J364017 | ihretwegen | B2 | zbog nje | viņas dēļ |
| J796684 | das Biest | B2 | zvijer | zvērs |
| J794972 | programmieren | B2 | programirati | programmēt |
| J680319 | weswegen | B2 | zašto | kāpēc |
| J224519 | die Reichweite | B2 | doseg | sniedzamība |
| J846140 | die Fee | B2 | vila | feja |
| J459935 | die Pest | B2 | kuga | mēris |
| J439546 | der Fang | B2 | ulov | loms |
| J552091 | betteln | B2 | prosjačiti | ubagot |
| J858061 | das Exemplar | B2 | primjerak | eksemplārs |
| J971862 | der Assistent | B2 | asistent | asistents |
| J172099 | die Mama | B2 | mama | mamma |
| J184950 | der Angreifer | B2 | napadač | uzbrucējs |
| J863773 | schnappen | B2 | zgrabiti | sagrābt |
| J386099 | wozu | B2 | čemu | kam |
| J986673 | anstatt | B2 | umjesto | tā vietā |
| J177807 | heulen | B2 | plakati | raudāt |
| J447762 | der Geier | B2 | sup | grifs |
| J723883 | verdorben | B2 | pokvaren | sabojāts |
| J648225 | der Pfeil | B2 | strijela | bulta |
| J536852 | zerrissen | B2 | poderan | saplēsts |
| J796254 | der Papa | B2 | opcija | tētis |
| J258963 | die Veranda | B2 | veranda | veranda |
| J353836 | erschaffen | B2 | stvoriti | radīt |
| J394924 | festnehmen | B2 | uhapsiti | aizturēt |
| J475861 | die Ewigkeit | B2 | vječnost | mūžība |
| J526641 | die Kommode | B2 | komoda | kumode |
| J420625 | der Abzug | B2 | odbitak | atvilkšana |
| J712102 | der Kommissar | B2 | inspektor | komisārs |
| J384759 | der Clown | B2 | klaun | klauns |
| J891514 | hinrichten | B2 | pogubiti | sodīt ar nāvi |
| J847759 | eklig | B2 | odvratan | pretīgs |
| J483981 | wollen | B2 | htjeti | gribēt |
| J735840 | abgefahren | B2 | otkačen | traks (sarunvalodā) |
| J116393 | das Attentat | B2 | atentat | atentāts |
| J671766 | der Liebhaber | B2 | ljubavnik | mīlētājs |
| J395935 | quietschen | B2 | škripati | čīkstēt |
| J522964 | der Marsch | B2 | marš | maršs |
| J185143 | ermorden | B2 | ubiti | noslepkavot |
| J217361 | physisch | B2 | fizički | fizisks |
| J267778 | der Baron | B2 | baron | barons |
| J685364 | der Zwerg | B2 | patuljak | rūķis |
| J680573 | aufsteigen | B2 | uzdići se | pacelties |
| J645365 | pervers | B2 | perverzan | perverss |
| J443633 | sehnen | B2 | čeznuti | ilgoties |
| J439968 | die Zivilisation | B2 | civilizacija | civilizācija |
| J535444 | diesmal | B2 | ovaj put | šoreiz |
| J541367 | der Deal | B2 | dogovor | darījums |
| J524999 | die Villa | B2 | vila | villa |
| J374131 | erstechen | B2 | izbosti nasmrt | nodurt |
| J799504 | die Zelle | B2 | ćelija | kamera |
| J160497 | erstatten | B2 | nadoknaditi | atlīdzināt |
| J642677 | der Krieger | B2 | ratnik | karotājs |
| J979955 | das Anzeichen | B2 | znak | pazīme |
| J260678 | infrage | B2 | u pitanje | apšaubāms |
| J570976 | lesbisch | B2 | lezbijski | lesbisks |
| J885116 | der Spinner | B2 | luđak | trakulis |
| J109304 | weitergehen | B2 | ići dalje | iet tālāk |
| J602763 | armselig | B2 | jadan | nožēlojams |
| J594364 | der Coach | B2 | trener | treneris |
| J861676 | letztendlich | B2 | naposljetku | galu galā |
| J982928 | der Astronaut | B2 | astronaut | astronauts |
| J814808 | talentiert | B2 | talentiran | talantīgs |
| J102356 | bedauerlich | B2 | žalostan | nožēlojams |
| J775034 | ablaufen | B2 | odvijati se | noritēt |
| J697623 | anstarren | B2 | čarobnjaštvo | blenzt |
| J321704 | vorbeischauen | B2 | navratiti | ienākt ciemos |
| J201851 | zart | B2 | nježan | maigs |
| J510664 | rauskriegen | B2 | otkriti | izdibināt |
| J921221 | der Diamant | B2 | dijamant | dimants |
| J968262 | eigenartig | B2 | osebujan | savāds |
| J603117 | immerhin | B2 | ipak | tomēr |
| J799906 | verschaffen | B2 | pribaviti | sagādāt |
| J598682 | kreischen | B2 | vrištati | spiegt |
| J445326 | die Klippe | B2 | litica | klints |
| J668683 | durchdrehen | B2 | biskup | zaudēt savaldību |
| J259911 | die Perspektive | B2 | perspektiva | perspektīva |
| J280359 | ausliefern | B2 | izručiti | izdot |
| J158109 | bluffen | B2 | blefirati | blefot |
| J632946 | das Segel | B2 | jedro | bura |
| J580166 | der Premierminister | B2 | premijer | premjerministrs |
| J789702 | die Auszeit | B2 | stanka | pārtraukums |
| J448993 | aufbringen | B2 | skupiti | sagādāt |
| J911637 | vorerst | B2 | zasad | pagaidām |
| J601720 | der Ranger | B2 | čuvar parka | mežsargs |
| J118497 | der Chinese | B2 | Kinez | ķīnietis |
| J919595 | die Schenke | B2 | kafana | krogs |
| J762105 | der Status | B2 | status | statuss |
| J788049 | die Perle | B2 | biser | pērle |
| J932111 | taugen | B2 | valjati | derēt |
| J136598 | der Pirat | B2 | pirat | pirāts |
| J851373 | der Engel | B2 | anđeo | eņģelis |
| J562418 | der Hai | B2 | morski pas | haizivs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J133548 | der Bandit | B2 | razbojnik | bandīts |
| J880747 | hinweg | B2 | preko | pāri |
| J554903 | der Pool | B2 | bazen | baseins |
| J364381 | das Angesicht | B2 | lice | seja |
| J108407 | vormachen | B2 | pokazati | parādīt priekšā |
| J110584 | die Folter | B2 | mučenje | spīdzināšana |
| J499809 | logisch | B2 | logičan | loģisks |
| J443418 | stattdessen | B2 | umjesto toga | tā vietā |
| J114224 | der Jude | B2 | Jevrej | ebrejs |
| J612436 | der Generator | B2 | generator | ģenerators |
| J936763 | die Statue | B2 | kip | statuja |
| J366528 | der Sensor | B2 | senzor | sensors |
| J837936 | die Perspektive | B2 | perspektiva • perspektīva | perspektīva |
| J683830 | gigantisch | B2 | ogroman | gigantisks |
| J178325 | ausflippen | B2 | poludjeti | zaudēt savaldību |
| J256503 | quasi | B2 | takoreći | tā teikt |
| J696905 | verwunden | B2 | raniti | ievainot |
| J447833 | der Priester | B2 | svećenik | priesteris |
| J386477 | der Psychiater | B2 | psihijatar | psihiatrs |
| J902916 | der Prophet | B2 | prorok | pravietis |
| J997585 | die Perle | B2 | biser • pērle | pērle |
| J541006 | die Depression | B2 | depresija | depresija |
| J817375 | egoistisch | B2 | sebičan | egoistisks |
| J760651 | das Schwert | B2 | mač | zobens |
| J921943 | die Bande | B2 | banda | banda |
| J522068 | albern | B2 | blesav | muļķīgs |
| J425010 | wund | B2 | ranjav | ievainots |
| J165024 | die Dankbarkeit | B2 | zahvalnost | pateicība |
| J220828 | eiskalt | B2 | ledeno hladan | ledusauksts |
| J108491 | der Charme | B2 | šarm | šarms |
| J367049 | recherchieren | B2 | probuditi | pētīt |
| J332153 | zukommen | B2 | približiti se | tuvoties |
| J813939 | die Chemikalie | B2 | hemikalija | ķīmiska viela |
| J698966 | das Tagebuch | B2 | dnevnik | dienasgrāmata |
| J201797 | der Kardinal | B2 | kardinal | kardināls |
| J334288 | hierbleiben | B2 | ostati ovdje | palikt šeit |
| J710621 | futtern | B2 | klopati | ēst (sarunvalodā) |
| J733134 | recherchieren | B2 | istraživati | pētīt |
| J349935 | mittlerweile | B2 | u međuvremenu | pa to laiku |
| J219349 | mitfahren | B2 | voziti se s | braukt līdzi |
| J455650 | dreckig | B2 | prljav | netīrs |
| J433431 | infizieren | B2 | zaraziti | inficēt |
| J643166 | einzigartig | B2 | jedinstven | unikāls |
| J592204 | der Euro | B2 | euro | eiro |
| J493013 | bestens | B2 | izvrsno | vislabāk |
| J201713 | der Teddy | B2 | plišani meda | rotaļu lācītis |
| J280037 | das Meeting | B2 | sastanak | sanāksme |
| J699476 | elektronisch | B2 | elektronski | elektronisks |
| J761367 | dastehen | B2 | stajati tamo | stāvēt |
| J278807 | der Teufel | B2 | đavo | velns |
| J287346 | komplex | B2 | složen | komplekss |
| J579663 | der Kommandant | B2 | komandant | komandieris |
| J144476 | das Halloween | B2 | Noć vještica • Helovīns | Helovīns |
| J855748 | davonkommen | B2 | izvući se | izsprukt |
| J971970 | rausholen | B2 | izvući | izvilkt ārā |
| J781159 | die Witwe | B2 | udovica | atraitne |
| J712920 | vorwerfen | B2 | mač | pārmest |
| J982493 | das Monster | B2 | čudovište | briesmonis |
| J397690 | aufsetzen | B2 | staviti | uzlikt |
| J156490 | das Casino | B2 | kasino | kazino |
| J586461 | spanisch | B2 | nježan | spāņu |
| J432328 | betreten | B2 | ući u | ieiet |
| J443931 | die Drohne | B2 | dron | drons |
| J126667 | verschonen | B2 | poštedjeti | saudzēt |
| J645304 | runter | B2 | dolje | lejā |
| J347252 | der Knast | B2 | zatvor | cietums |
| J971228 | reinkommen | B2 | ući | ienākt |
| J767249 | wissenschaftlich | B2 | naučni | zinātnisks |
| J581183 | neidisch | B2 | zavidan | skaudīgs |
| J112324 | das Outfit | B2 | odjeća | tērps |
| J807076 | hinsetzen | B2 | sjesti | apsēsties |
| J688615 | verfluchen | B2 | prokleti | nolādēt |
| J443274 | der Raub | B2 | pljačka | laupīšana |
| J165370 | himmlisch | B2 | nebeski | debešķīgs |
| J473184 | der Anblick | B2 | prizor | skats |
| J111299 | der Knall | B2 | prasak | blīkšķis |
| J301374 | die Sicht | B2 | vidljivost | redzamība |
| J166378 | wiedergutmachen | B2 | ispraviti | izlabot |
| J104524 | der Sektor | B2 | sektor | sektors |
| J573699 | herumlaufen | B2 | hodati okolo | staigāt apkārt |
| J360072 | der Schurke | B2 | zlikovac | nelietis |
| J413052 | hilfreich | B2 | koristan | noderīgs |
| J376596 | wovon | B2 | od čega | no kā |
| J736071 | der Hit | B2 | hit | hits |
| J154232 | ernennen | B2 | imenovati | iecelt |
| J478197 | beeindruckt | B2 | impresioniran | iespaidots |
| J577920 | das Anwesen | B2 | imanje | muiža |
| J847971 | die Kompanie | B2 | četa | rota |
| J983901 | voreilig | B2 | ishitren | pārsteidzīgs |
| J302859 | die Unschuld | B2 | nevinost | nevainība |
| J490265 | der Jeep | B2 | džip | džips |
| J469068 | aufsuchen | B2 | posjetiti | apmeklēt |
| J215868 | woanders | B2 | negdje drugdje | kaut kur citur |
| J523677 | mitspielen | B2 | igrati s | spēlēt līdzi |
| J401794 | umbringen | B2 | ubiti | nogalināt |
| J937052 | nervig | B2 | dosadan | kaitinošs |
| J222201 | irgendjemand | B2 | netko | kāds |
| J877970 | der Tower | B2 | kontrolni toranj | vadības tornis |
| J161766 | der Thron | B2 | prijestolje | tronis |
| J391582 | der Gestank | B2 | smrad | smirdoņa |
| J998335 | wimmern | B2 | cviliti | vaidēt |
| J609658 | umlegen | B2 | premjestiti | nolikt (citādi) |
| J382125 | der Henker | B2 | dželat | bende |
| J453152 | anheuern | B2 | unajmiti | nolīgt |
| J346983 | der Komplize | B2 | saučesnik | līdzdalībnieks |
| J174587 | genetisch | B2 | genetski | ģenētisks |
| J616188 | andermal | B2 | drugi put | citreiz |
| J412979 | die Abreise | B2 | odlazak | aizbraukšana |
| J274540 | ducken | B2 | sagnuti se | pieliekties |
| J848245 | der Rebell | B2 | pobunjenik | dumpinieks |
| J549698 | ausstehen | B2 | podnositi | ciest |
| J359696 | der Transporter | B2 | kombi | furgons |
| J353523 | der Riese | B2 | div | milzis |
| J567932 | der/das Tattoo | B2 | tetovaža | tetovējums |
| J687491 | nachsehen | B2 | provjeriti | pārbaudīt |
| J102978 | die Suche | B2 | potraga | meklēšana |
| J845810 | christlich | B2 | kršćanski | kristīgs |
| J579974 | die Formel | B2 | formula | formula |
| J294165 | der Stopp | B2 | stop | stop |
| J664664 | dran | B2 | supstanca | klāt |
| J708030 | der/das Safe | B2 | sef | seifs |
| J411376 | wundervoll | B2 | predivan | brīnišķīgs |
| J145445 | West | B2 | zapad | rietumi |
| J182088 | der Schuft | B2 | nitkov | nelietis |
| J178632 | das Privileg | B2 | privilegija | privilēģija |
| J726147 | der Revolver | B2 | revolver | revolveris |
| J472139 | abwischen | B2 | obrisati | noslaucīt |
| J284675 | der Bock | B2 | jarac | āzis |
| J676735 | anschreien | B2 | vikati na | uzkliegt |
| J462409 | der Cent | B2 | cent | cents |
| J662480 | das Motiv | B2 | motiv | motīvs |
| J571628 | der Hintern | B2 | stražnjica | dibens |
| J307188 | logisch | B2 | logičan • loģisks | loģisks |
| J891623 | der Wurm | B2 | crv | tārps |
| J546690 | das Echo | B2 | jeka | atbalss |
| J960664 | zusammenbrechen | B2 | srušiti se | sabrukt |
| J635001 | die Einsamkeit | B2 | samoća | vientulība |
| J597973 | die Uhrzeit | B2 | vrijeme | pulksteņa laiks |
| J350271 | der Besitz | B2 | posjed | īpašums |
| J622036 | staatlich | B2 | državni | valsts |
| J483517 | der Kommunist | B2 | komunist | komunists |
| J497006 | reingehen | B2 | ući | ieiet iekšā |
| J697181 | das Turnier | B2 | turnir | turnīrs |
| J653384 | zueinander | B2 | jedan prema drugome | vienam pret otru |
| J951561 | italienisch | B2 | italijanski | itāļu |
| J560650 | der Gewinner | B2 | pobjednik | uzvarētājs |
| J153104 | zufolge | B2 | prema | saskaņā ar |
| J257707 | der Kaiser | B2 | car | ķeizars |
| J488591 | abschneiden | B2 | odrezati | nogriezt |
| J346660 | zur | B2 | k | uz (zu + der) |
| J157348 | entspannen | B2 | opustiti se | atslābināties |
| J861796 | der Klient | B2 | klijent | klients |
| J991516 | engagieren | B2 | angažovati | angažēt |
| J853128 | technisch | B2 | tehnički | tehnisks |
| J297819 | andermal | B2 | drugi put • citreiz | citreiz |
| J473569 | das Set | B2 | komplet | komplekts |
| J172587 | die Strategie | B2 | strategija | stratēģija |
| J578648 | das Monster | B2 | čudovište • briesmonis | briesmonis |
| J454769 | vielmals | B2 | puno | daudzkārt |
| J253308 | ausreden | B2 | završiti govor | izrunāties |
| J345912 | hiermit | B2 | ovime | ar šo |
| J799448 | basieren | B2 | temeljiti se | balstīties |
| J202253 | die Enge | B2 | tijesnost | šaurība |
| J743491 | wegnehmen | B2 | oduzeti | atņemt |
| J888830 | der/das Kilo | B2 | kilogram | kilograms |
| J383839 | der Therapeut | B2 | terapeut | terapeits |
| J586194 | hinbringen | B2 | odnijeti | aiznest |
| J876870 | besagen | B2 | značiti | nozīmēt |
| J932315 | benommen | B2 | ošamućen | apdullis |
| J919223 | der Junior | B2 | junior | juniors |
| J950345 | verfehlen | B2 | promašiti | netrāpīt |
| J511787 | das Wrack | B2 | olupina | vraks |
| J941723 | weitermachen | B2 | nastaviti | turpināt |
| J802402 | beichten | B2 | ispovjediti se | izsūdzēt grēkus |
| J488844 | der Trank | B2 | napitak | dzēriens |
| J107151 | der Italiener | B2 | Italijan | itālis |
| J698793 | vorgeben | B2 | pretvarati se | izlikties |
| J296952 | homosexuell | B2 | homoseksualan | homoseksuāls |
| J455218 | bewusstlos | B2 | bez svijesti | bezsamaņā |
| J965426 | die Halluzination | B2 | halucinacija | halucinācija |
| J884175 | verziehen | B2 | iskriviti | saviebt (seju) |
| J717267 | wiederkommen | B2 | vratiti se | atnākt atpakaļ |
| J503515 | hierherkommen | B2 | doći ovamo | atnākt šurp |
| J971960 | dramatisch | B2 | dramatičan | dramatisks |
| J717125 | durchsuchen | B2 | pretražiti | pārmeklēt |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J410349 | definitiv | B2 | definitivno | noteikti |
| J415060 | auftauchen | B2 | pojaviti se | parādīties |
| J523911 | der Farmer | B2 | farmer | fermeris |
| J723635 | die Pasta | B2 | tjestenina | pasta (makaroni) |
| J913445 | schnattern | B2 | brbljati | pļāpāt |
| J891155 | die Parade | B2 | parada | parāde |
| J994073 | vorsprechen | B2 | ići na audiciju | noklausīties (aktierim) |
| J106116 | zurecht | B2 | s pravom | pareizi |
| J579243 | der Sultan | B2 | sultan | sultāns |
| J673853 | der Drink | B2 | piće | dzēriens |
| J853696 | das Kokain | B2 | kokain | kokaīns |
| J935044 | arabisch | B2 | arapski | arābu |
| J451999 | aktivieren | B2 | aktivirati | aktivizēt |
| J334911 | hochgehen | B2 | eksplodirati | uzsprāgt |
| J863580 | zehn | B2 | deset | desmit |
| J449234 | winzig | B2 | sićušan | sīks |
| J154120 | reinlegen | B2 | prevariti | piemānīt |
| J343388 | unfassbar | B2 | nevjerovatan | neaptverams |
| J621906 | unterliegen | B2 | podleći | zaudēt |
| J765825 | krass | B2 | žestok | krass |
| J257701 | beim | B2 | kod | pie (bei + dem) |
| J400140 | wobei | B2 | pri čemu | pie kam |
| J691604 | die Zeremonie | B2 | ceremonija | ceremonija |
| J602903 | wegschicken | B2 | poslati | aizsūtīt prom |
| J498648 | die Website | B2 | web stranica | tīmekļa vietne |
| J594816 | spanisch | B2 | španski | spāņu |
| J871319 | keineswegs | B2 | nikako | nekādā ziņā |
| J708957 | lutschen | B2 | sisati | sūkāt |
| J809627 | wovor | B2 | od čega | no kā |
| J949967 | die Legende | B2 | legenda | leģenda |
| J360726 | ansetzen | B2 | odrediti | noteikt (laiku) |
| J841557 | der Master | B2 | magisterij | maģistra grāds |
| J558235 | primitiv | B2 | primitivan | primitīvs |
| J323473 | antun | B2 | učiniti | nodarīt |
| J599161 | absehen | B2 | predvidjeti | paredzēt |
| J689776 | die Wurzel | B2 | korijen | sakne |
| J541662 | der Cowboy | B2 | kauboj | kovbojs |
| J605188 | schubsen | B2 | gurnuti | pagrūst |
| J706591 | das Koma | B2 | koma | koma |
| J879183 | verleihen | B2 | posuditi | aizdot |
| J637664 | der Wolf | B2 | vuk | vilks |
| J457249 | durchstehen | B2 | izdržati | izturēt |
| J437762 | herausfinden | B2 | saznati | noskaidrot |
| J676661 | amerikanisch | B2 | američki | amerikāņu |
| J951408 | das Pony | B2 | poni | ponijs |
| J761788 | der Kram | B2 | krš | krāmi |
| J550936 | der Anhang | B2 | prilog | pielikums |
| J952320 | die Schublade | B2 | ladica | atvilktne |
| J533887 | weiterleben | B2 | nastaviti živjeti | dzīvot tālāk |
| J292235 | zuliebe | B2 | radi | kāda labad |
| J894432 | vorgehen | B2 | postupati | rīkoties |
| J630687 | mitbekommen | B2 | primijetiti | uztvert |
| J185897 | durchziehen | B2 | provesti | novest līdz galam |
| J534863 | der Zauberer | B2 | čarobnjak | burvis |
| J550656 | der Tumor | B2 | tumor | audzējs |
| J291110 | der Albtraum | B2 | noćna mora | murgs |
| J106912 | rummachen | B2 | maziti se | skūpstīties |
| J711632 | sexuell | B2 | seksualan | seksuāls |
| J903154 | pinkeln | B2 | piškiti | čurāt |
| J298332 | anstarren | B2 | buljiti | blenzt |
| J672458 | vertreiben | B2 | protjerati | padzīt |
| J727858 | involvieren | B2 | uključiti | iesaistīt |
| J155840 | ausrasten | B2 | pobjesnjeti | zaudēt savaldību |
| J475626 | verloren | B2 | izgubljen | pazudis |
| J483354 | verhungern | B2 | umrijeti od gladi | nomirt badā |
| J838494 | englisch | B2 | engleski | angļu |
| J244585 | klammern | B2 | grčevito se držati | pieķerties |
| J864587 | stellvertretend | B2 | zamjenski | vietnieka |
| J688642 | offensichtlich | B2 | očito | acīmredzami |
| J148129 | der Sumpf | B2 | močvara | purvs |
| J827792 | angucken | B2 | pogledati | apskatīt |
| J559707 | der Papa | B2 | tata | tētis |
| J751823 | die Munition | B2 | municija | munīcija |
| J515270 | psychologisch | B2 | psihološki | psiholoģisks |
| J477044 | exzellent | B2 | izvrstan | izcils |
| J265553 | erstaunlich | B2 | nevjerovatan | pārsteidzošs |
| J883298 | fies | B2 | zločest | nejauks |
| J407221 | wegtreten | B2 | raspustiti se | atkāpties |
| J494959 | die Heiligkeit | B2 | svetost | svētums |
| J445219 | zusammenarbeiten | B2 | surađivati | sadarboties |
| J569556 | weitergeben | B2 | proslijediti | nodot tālāk |
| J177087 | die Kombination | B2 | kombinacija | kombinācija |
| J856394 | der Jet | B2 | mlažnjak | reaktīvā lidmašīna |
| J810819 | der Impuls | B2 | poticaj | impulss |
| J910320 | der Reiz | B2 | draž | pievilcība |
| J175824 | der Leutnant | B2 | poručnik | leitnants |
| J720371 | der Zugriff | B2 | pristup | piekļuve |
| J463340 | kichern | B2 | hihotati se | ķiķināt |
| J758297 | die Allianz | B2 | savez | alianse |
| J649713 | die Zivilisation | B2 | smještaj | civilizācija |
| J833539 | die Predigt | B2 | propovijed | sprediķis |
| J882544 | rauslassen | B2 | pustiti van | izlaist ārā |
| J472152 | keinerlei | B2 | nikakav | nekāds |
| J126444 | aufwachsen | B2 | odrasti | uzaugt |
| J515109 | anfassen | B2 | dodirnuti | pieskarties |
| J149103 | der Mythos | B2 | mit | mīts |
| J289437 | hingehen | B2 | otići tamo | aiziet turp |
| J462787 | zusammenhalten | B2 | držati se zajedno | turēties kopā |
| J379092 | selbe | B2 | isti | tas pats |
| J666451 | aufbewahren | B2 | čuvati | glabāt |
| J496563 | der Flieger | B2 | avion | lidmašīna |
| J830392 | das Halloween | B2 | Noć vještica | Helovīns |
| J631033 | der Champion | B2 | prvak | čempions |
| J336418 | anspannen | B2 | napeti | sasprindzināt |
| J688843 | der Knabe | B2 | dječak | zēns |
| J146351 | der Ritter | B2 | vitez | bruņinieks |
| J299931 | simpel | B2 | jednostavan | vienkāršs |
| J103910 | loslegen | B2 | krenuti • ķerties klāt | ķerties klāt |
| J177663 | der Feigling | B2 | kukavica • gļēvulis | gļēvulis |
| J717188 | kooperieren | B2 | surađivati | sadarboties |
| J108976 | der Fluch | B2 | kletva | lāsts |
| J576613 | die Version | B2 | verzija | versija |
| J594091 | benennen | B2 | imenovati | nosaukt |
| J650750 | ausbrechen | B2 | provesti | izbēgt |
| J747542 | magisch | B2 | čaroban | maģisks |
| J955080 | der Abdruck | B2 | otisak | nospiedums |
| J772843 | einbauen | B2 | ugraditi • iebūvēt | iebūvēt |
| J811795 | widerstehen | B2 | odoljeti | pretoties |
| J461230 | erstellen | B2 | izraditi | izveidot |
| J293300 | nochmal | B2 | još jednom | vēlreiz |
| J658586 | die Emotion | B2 | emocija | emocija |
| J949862 | das Finale | B2 | finale | fināls |
| J363653 | das Experiment | B2 | eksperiment | eksperiments |
| J734263 | widerfahren | B2 | dogoditi se | notikt (ar kādu) |
| J917116 | die Ressource | B2 | resurs | resurss |
| J410068 | vereinen | B2 | ujediniti | apvienot |
| J775001 | dran | B2 | na redu | klāt |
| J410403 | das Kompliment | B2 | kompliment | kompliments |
| J434447 | bewirken | B2 | prouzročiti | panākt |
| J407610 | antik | B2 | antički | antīks |
| J406236 | hurra | B2 | hura | urā |
| J804162 | dahinter | B2 | iza toga | aiz tā |
| J737225 | die Funktion | B2 | funkcija | funkcija |
| J243927 | wegwerfen | B2 | baciti | izmest |
| J161519 | der Single | B2 | samac | neprecēts cilvēks |
| J647492 | weltweit | B2 | širom svijeta | pasaulē |
| J317069 | russisch | B2 | ruski | krievu |
| J225668 | der Deal | B2 | dogovor • darījums | darījums |
| J451964 | antreten | B2 | preuzeti | stāties (amatā) |
| J353126 | ahnen | B2 | slutiti | nojaust |
| J650785 | worauf | B2 | na što | uz ko |
| J423949 | piepen | B2 | pištati | pīkstēt |
| J938700 | die Invasion | B2 | invazija | iebrukums |
| J994075 | irisch | B2 | irski | īru |
| J165501 | das Komitee | B2 | odbor | komiteja |
| J287490 | schwindlig | B2 | ošamućen | reibonīgs |
| J419962 | verfehlen | B2 | biser | netrāpīt |
| J831464 | der Alkoholiker | B2 | alkoholičar | alkoholiķis |
| J634843 | der Herzinfarkt | B2 | srčani udar | infarkts |
| J115579 | sichergehen | B2 | uvjeriti se | pārliecināties |
| J930597 | registrieren | B2 | registrovati | reģistrēt |
| J444813 | anvertrauen | B2 | povjeriti | uzticēt |
| J851741 | die Staffel | B2 | sezona | sezona (seriāla) |
| J545790 | irgend | B2 | neki | kaut |
| J823574 | mexikanisch | B2 | meksički | meksikāņu |
| J684729 | die Wut | B2 | bijes | niknums |
| J377008 | krachen | B2 | tresnuti | brīkšķēt |
| J501374 | sicherlich | B2 | sigurno • noteikti | noteikti |
| J877815 | beinhalten | B2 | sadržavati | ietvert |
| J162218 | abhauen | B2 | pobjeći | aizlaisties |
| J983653 | vergeben | B2 | oprostiti | piedot |
| J913860 | der Produzent | B2 | producent | producents |
| J274477 | mies | B2 | loš • slikts | slikts |
| J839750 | der Aufstand | B2 | ustanak | sacelšanās |
| J205842 | kommunizieren | B2 | komunicirati | sazināties |
| J655341 | spirituell | B2 | duhovan | garīgs |
| J301923 | misstrauisch | B2 | nepovjerljiv | neuzticīgs |
| J562862 | der Roboter | B2 | robot | robots |
| J540936 | die Mission | B2 | misija | misija |
| J206074 | wehren | B2 | braniti se | aizstāvēties |
| J665050 | der Pudel | B2 | pudl | pūdelis |
| J398970 | segnen | B2 | blagosloviti | svētīt |
| J611628 | der Brite | B2 | Britanac | brits |
| J525576 | der/das Shuttle | B2 | šatl | maršruta transports |
| J773666 | die Suite | B2 | apartman | luksusnumurs |
| J510845 | die Sirene | B2 | sirena | sirēna |
| J258529 | die Dimension | B2 | dimenzija | dimensija |
| J973169 | erneut | B2 | ponovno • atkal | atkal |
| J519668 | der Check | B2 | provjera | pārbaude |
| J870981 | das Ego | B2 | ego | ego |
| J597335 | der Diener | B2 | sluga | kalps |
| J859276 | vorwerfen | B2 | predbacivati | pārmest |
| J462434 | die Mutti | B2 | mama | mammīte |
| J163744 | freigeben | B2 | osloboditi | atbrīvot |
| J950444 | die Crew | B2 | posada | apkalpe |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J888756 | der Look | B2 | izgled | izskats |
| J181991 | vorbeikommen | B2 | navratiti | iegriezties |
| J191265 | hiervon | B2 | od ovoga | no šī |
| J104554 | die Frequenz | B2 | frekvencija | frekvence |
| J600315 | woraus | B2 | od čega | no kā |
| J354272 | das Timing | B2 | tajming | laika izvēle |
| J965478 | japanisch | B2 | japanski | japāņu |
| J521544 | das Nickerchen | B2 | drijemež | snauda |
| J864658 | der Donut | B2 | krofna | virtulis |
| J350240 | einmalig | B2 | jedinstven | vienreizējs |
| J282741 | das Ross | B2 | konj | zirgs |
| J501662 | das Zeug | B2 | stvari | lietas |
| J295838 | obdachlos | B2 | bez krova nad glavom | bezpajumtnieks |
| J852538 | hinlegen | B2 | položiti | nolikt |
| J307624 | rausgehen | B2 | izaći | iziet ārā |
| J110099 | naiv | B2 | naivan | naivs |
| J407265 | anonym | B2 | anoniman | anonīms |
| J355599 | ausnutzen | B2 | iskoristiti | izmantot |
| J586246 | der Flecken | B2 | mrlja | traips |
| J800700 | das Universum | B2 | svemir | Visums |
| J453798 | das Profil | B2 | profil | profils |
| J337424 | adoptieren | B2 | usvojiti | adoptēt |
| J500639 | der Araber | B2 | Arapin | arābs |
| J268171 | evakuieren | B2 | evakuisati | evakuēt |
| J396335 | der/das Level | B2 | nivo | līmenis |
| J592662 | verbannen | B2 | prognati | izraidīt |
| J382721 | der Franzose | B2 | Francuz | francūzis |
| J408713 | hierbei | B2 | pritom | pie tam |
| J530165 | der Abschaum | B2 | ološ | padibenes |
| J172230 | der Anfall | B2 | napadaj | lēkme |
| J387934 | mies | B2 | loš | slikts |
| J795419 | der Chauffeur | B2 | vozač | šoferis |
| J960761 | einfangen | B2 | uhvatiti | noķert |
| J794468 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J249289 | verziehen | B2 | iskriviti • saviebt | saviebt (seju) |
| J201706 | der Kater | B2 | mačak | runcis |
| J108908 | der Wahnsinn | B2 | ludilo | neprāts |
| J408936 | ungern | B2 | nerado | negribīgi |
| J261421 | entschieden | B2 | odlučan • apņēmīgs | apņēmīgs |
| J343172 | das Schicksal | B2 | sudbina | liktenis |
| J959563 | loslegen | B2 | krenuti | ķerties klāt |
| J609621 | sacht | B2 | nježno | viegli |
| J803959 | ausfindig | B2 | pronaći | atrodams (ausfindig machen) |
| J988292 | britisch | B2 | britanski | britu |
| J850150 | die Info | B2 | informacija | informācija |
| J438079 | loswerden | B2 | riješiti se | tikt vaļā |
| J266880 | die Wanze | B2 | stjenica | blakts |
| J751024 | klappern | B2 | zveckati | klabēt |
| J147099 | der Samurai | B2 | samuraj | samurajs |
| J268080 | der Japaner | B2 | Japanac | japānis |
| J330383 | anderthalb | B2 | jedan i pol | pusotra |
| J714255 | der Feigling | B2 | kukavica | gļēvulis |
| J603586 | die Karre | B2 | krntija | vecs auto |
| J459106 | der Amerikaner | B2 | Amerikanac | amerikānis |
| J116647 | katholisch | B2 | katolički | katolisks |
| J825018 | losgehen | B2 | početi | sākties |
| J103204 | flippen | B2 | baciti novčić | uzsist (monētu) |
| J460844 | wiedererkennen | B2 | prepoznati | atpazīt |
