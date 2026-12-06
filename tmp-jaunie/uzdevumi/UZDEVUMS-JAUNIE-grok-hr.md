# UZDEVUMS: horvātu (HR) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/hr.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — HORVĀTU (HR).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta horvātu valoda (ijekavica). Darbības vārds — nenoteiksme; reizēm divi veidi ar „•”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J914425 | zahlen | A1 | platiti | maksāt |
| J861001 | die Finnin | A1 | Finkinja | soma |
| J853576 | duschen | A1 | tuširati se | iet dušā |
| J350946 | das Praktikum | A1 | praksa | prakse |
| J820092 | geöffnet | A1 | otvoreno • atvērts | atvērts |
| J157850 | die Disco | A1 | disko | diskotēka |
| J915944 | ankreuzen | A1 | označiti križićem | atzīmēt ar krustiņu |
| J920400 | einkaufen | A1 | kupovati | iepirkties |
| J453563 | die Hausaufgabe | A1 | domaća zadaća | mājasdarbs |
| J561709 | das Fahrrad | A1 | bicikl | velosipēds |
| J282003 | das Doppelzimmer | A1 | dvokrevetna soba | divvietīgs numurs |
| J659066 | der Geburtsort | A1 | mjesto rođenja | dzimšanas vieta |
| J158265 | das Wort | A1 | riječ | vārds |
| J143088 | danke | A1 | hvala | paldies |
| J992550 | das Studium | A1 | studij | studijas |
| J534282 | möchten | A1 | željeti | vēlēties |
| J840428 | der Finne | A1 | Finac | soms |
| J569813 | die Oma | A1 | baka | vecmāmiņa |
| J822986 | die Aussage | A1 | izjava | apgalvojums |
| J524317 | das Ausland | A1 | inozemstvo | ārzemes |
| J681272 | wunderbar | A1 | divan | brīnišķīgs |
| J241884 | die Praxis | A1 | ordinacija | ārsta prakse |
| J769307 | der Mexikaner | A1 | Meksikanac | meksikānis |
| J780558 | geschlossen | A1 | zatvoreno | slēgts |
| J760126 | das Hobby | A1 | hobi | hobijs |
| J197846 | das Einzelzimmer | A1 | jednokrevetna soba | vienvietīgs numurs |
| J237423 | die Ehefrau | A1 | supruga | sieva |
| J900954 | der Vermieter | A1 | stanodavac | izīrētājs |
| J958798 | wohin | A1 | kamo | uz kurieni |
| J938803 | der/die Erwachsene | A1 | odrasla osoba | pieaugušais |
| J857241 | Mexiko | A1 | Meksiko | Meksika |
| J115604 | minus | A1 | minus | mīnus |
| J949127 | aussehen | A1 | izgledati | izskatīties |
| J887291 | mitbringen | A1 | donijeti | atnest līdzi |
| J571674 | der Ehemann | A1 | suprug | vīrs |
| J760230 | der Test | A1 | test | tests |
| J378813 | geöffnet | A1 | otvoreno | atvērts |
| J921754 | die Woche | A1 | tjedan | nedēļa |
| J236489 | circa | A1 | otprilike | apmēram |
| J750701 | daneben | A1 | pokraj toga | blakus |
| J634678 | das Frühjahr | A1 | proljeće | pavasaris |
| J810221 | wir | A1 | mi | mēs |
| J258912 | die Entschuldigung | A1 | isprika | atvainošanās |
| J669400 | Finnland | A1 | Finska | Somija |
| J487627 | das Geburtsjahr | A1 | godina rođenja | dzimšanas gads |
| J428115 | das Baby | A1 | beba | zīdainis |
| J713071 | der Ausgang | A1 | izlaz | izeja |
| J262631 | der Verkäufer | A1 | prodavač | pārdevējs |
| J226554 | der Türke | A1 | Turčin | turks |
| J632861 | mitkommen | A1 | poći s | nākt līdzi |
| J866840 | man | A1 | čovjek | (vispārīgs teikuma priekšmets) |
| J737964 | später | A1 | kasnije | vēlāk |
| J970251 | der Test | A1 | test • tests | tests |
| J726410 | ausfüllen | A1 | ispuniti | aizpildīt |
| J930815 | die Fahrkarte | A1 | vozna karta | braukšanas biļete |
| J751280 | abfliegen | A1 | odletjeti | izlidot |
| J786392 | der Opa | A1 | djed | vectētiņš |
| J253156 | wohnen | A1 | stanovati | dzīvot |
| J921979 | hallo | A1 | bok | sveiki |
| J205174 | die Zeitung | A1 | novine | avīze |
| J856552 | kriegen | A1 | dobiti | dabūt |
| J646715 | überweisen | A1 | uplatiti | pārskaitīt |
| J575734 | möchten | A1 | otvoreno | vēlēties |
| J594005 | plus | A1 | plus | plus |
| J886216 | der/die Deutsche | A1 | Nijemac | vācietis |
| J245634 | der Ausländer | A1 | stranac | ārzemnieks |
| J711656 | der Hausmann | A1 | kućanik | mājsaimnieks |
| J832708 | der/die Deutsche | A1 | Nemac | vācietis |
| J417074 | woher | A1 | odakle | no kurienes |
| J669233 | das Apartment | A1 | apartman | apartaments |
| J689410 | die Wohnung | A1 | stan | dzīvoklis |
| J743742 | die Freizeit | A1 | slobodno vrijeme | brīvais laiks |
| J620304 | die Auskunft | A1 | informacija | uzziņa |
| J677862 | der Ausflug | A1 | izlet | ekskursija |
| J175747 | ausmachen | A1 | ugasiti | izslēgt |
| J614207 | die Ansage | A1 | najava | paziņojums |
| J862799 | der Familienname | A1 | prezime | uzvārds |
| J707366 | der Arbeitsplatz | A1 | radno mjesto | darbavieta |
| J604018 | Deutschland | A1 | Njemačka | Vācija |
| J832774 | tschüss | A1 | bok | atā |
| J936109 | die Durchsage | A1 | obavijest preko razglasa | paziņojums pa skaļruni |
| J564638 | die Papiere | A1 | dokumenti | dokumenti |
| J703344 | buchstabieren | A1 | sricati | nosaukt pa burtiem |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J367115 | hoffentlich | A2 | nadam se | cerams |
| J852088 | der Polizist | A2 | policajac | policists |
| J967957 | der Supermarkt | A2 | supermarket • lielveikals | lielveikals |
| J581477 | das Rezept | A2 | recept | recepte |
| J968230 | sonntags | A2 | nedjeljom | svētdienās |
| J277671 | ausgehen | A2 | izaći | iziet (izklaidēties) |
| J183342 | auspacken | A2 | raspakirati | izsaiņot |
| J757590 | die Geldbörse | A2 | novčanik | maks |
| J138041 | der Krankenpfleger | A2 | medicinski tehničar | medbrālis |
| J465245 | der Sportplatz | A2 | igrišče | sporta laukums |
| J125702 | Österreich | A2 | Austrija | Austrija |
| J759159 | schweizerisch | A2 | švicarski | šveiciešu |
| J737276 | das Stockwerk | A2 | kat | stāvs |
| J144150 | das Zentrum | A2 | središte | centrs |
| J558540 | Europa | A2 | Europa | Eiropa |
| J154805 | außer | A2 | osim | izņemot |
| J841551 | samstags | A2 | subotom | sestdienās |
| J906493 | die Gabel | A2 | vilica | dakša |
| J289579 | romantisch | A2 | romantičan | romantisks |
| J852605 | der Techniker | A2 | tehničar | tehniķis |
| J581549 | der Auszubildender | A2 | pripravnik | māceklis |
| J368859 | die Ermäßigung | A2 | popust | atlaide |
| J105917 | der/das Laptop | A2 | prijenosno računalo | klēpjdators |
| J254258 | das Tablet | A2 | tablet | planšetdators |
| J829275 | vorn | A2 | sprijeda | priekšā |
| J844437 | die Suppe | A2 | juha | zupa |
| J618874 | der Workshop | A2 | radionica | darbnīca |
| J513541 | nebenan | A2 | u susjedstvu | blakus |
| J505409 | das Poster | A2 | plakat | plakāts |
| J900256 | ausgeben | A2 | potrošiti | tērēt |
| J455413 | der Fahrplan | A2 | vozni red | kustības saraksts |
| J486847 | das Zelt | A2 | šator | telts |
| J889988 | der Fotoapparat | A2 | fotoaparat | fotoaparāts |
| J310368 | montags | A2 | ponedjeljkom | pirmdienās |
| J723476 | chatten | A2 | čavrljati | čatot |
| J315767 | der Club | A2 | klub | klubs |
| J283164 | super | A2 | super | lielisks |
| J625163 | surfen | A2 | surfati | sērfot |
| J794537 | die Grippe | A2 | gripa | gripa |
| J446740 | die Süßigkeiten | A2 | slatkiši | saldumi |
| J977631 | renovieren | A2 | renovirati | remontēt |
| J340128 | der Tipp | A2 | savjet | padoms |
| J919209 | der Schweizer | A2 | Švicarac | šveicietis |
| J558742 | das Projekt | A2 | projekt | projekts |
| J476870 | typisch | A2 | tipičan | tipisks |
| J160029 | der Rundgang | A2 | obilazak | apskates gājiens |
| J182676 | der Supermarkt | A2 | supermarket | lielveikals |
| J137914 | die Fundsachen | A2 | izgubljene stvari | atrastās mantas |
| J147959 | der Arbeitstag | A2 | radni dan | darbdiena |
| J670685 | die Verspätung | A2 | kašnjenje | kavēšanās |
| J670502 | das Radio | A2 | radio | radio |
| J554781 | das Poster | A2 | plakat • plakāts | plakāts |
| J143397 | preiswert | A2 | jeftin | izdevīgs |
| J468962 | der Star | A2 | zvijezda | zvaigzne |
| J357632 | luxemburgisch | A2 | luksemburški | luksemburgiešu |
| J874335 | planen | A2 | planirati | plānot |
| J948724 | die Zahl | A2 | broj | skaitlis |
| J272490 | viermal | A2 | četiri puta | četras reizes |
| J987378 | die Kenntnisse | A2 | znanje | zināšanas |
| J500049 | als | A2 | kao | kā |
| J239512 | fantastisch | A2 | fantastičan | fantastisks |
| J787649 | stressig | A2 | stresan | saspringts |
| J795837 | online | A2 | na mreži | tiešsaistē |
| J889525 | das Produkt | A2 | proizvod | produkts |
| J390663 | aufregend | A2 | uzbudljiv | aizraujošs |
| J175832 | der Wunsch | A2 | želja | vēlēšanās |
| J333457 | witzig | A2 | duhovit • asprātīgs | asprātīgs |
| J392583 | beantworten | A2 | odgovoriti na | atbildēt |
| J339763 | die Reinigung | A2 | kemijska čistionica | ķīmiskā tīrītava |
| J133723 | wirklich | A2 | stvarno | tiešām |
| J646692 | vorher | A2 | prije | iepriekš |
| J744844 | der Luxemburger | A2 | Luksemburžanin | luksemburgietis |
| J688601 | das Quiz | A2 | kviz | viktorīna |
| J257408 | buchen | A2 | rezervirati | rezervēt |
| J888472 | der Zahn | A2 | zub | zobs |
| J941225 | nächste | A2 | sljedeći | nākamais |
| J324859 | die Ampel | A2 | semafor | luksofors |
| J699547 | der Sportplatz | A2 | sportsko igralište | sporta laukums |
| J552138 | der Winter | A2 | zima | ziema |
| J832142 | leidtun | A2 | žao biti | būt žēl |
| J585171 | die Zeitschrift | A2 | časopis | žurnāls |
| J158316 | basteln | A2 | praviti rukotvorine | meistarot |
| J262655 | ausruhen | A2 | odmoriti se | atpūsties |
| J906293 | der Mechaniker | A2 | mehaničar | mehāniķis |
| J141204 | das Team | A2 | tim | komanda |
| J315463 | der Hamburger | A2 | hamburger | hamburgers |
| J679051 | der Umzug | A2 | selidba | pārcelšanās |
| J305025 | witzig | A2 | duhovit | asprātīgs |
| J439174 | das Festival | A2 | festival | festivāls |
| J124561 | der Motorroller | A2 | skuter | motorollers |
| J266658 | freitags | A2 | petkom | piektdienās |
| J965638 | donnerstags | A2 | četvrtkom | ceturtdienās |
| J750069 | sympathisch | A2 | simpatičan | simpātisks |
| J596983 | das Wohnzimmer | A2 | dnevni boravak | dzīvojamā istaba |
| J866922 | mittwochs | A2 | srijedom | trešdienās |
| J256864 | die Ausbildung | A2 | obrazovanje | izglītība |
| J794316 | komisch | A2 | čudan | dīvains |
| J792032 | sportlich | A2 | sportski | sportisks |
| J554660 | die Nudel | A2 | rezanac | nūdele |
| J351017 | der/das Blog | A2 | blog | blogs |
| J854126 | der Mechaniker | A2 | mehaničar • mehāniķis | mehāniķis |
| J526257 | der Name | A2 | ime | vārds (personas) |
| J835807 | die Ahnung | A2 | slutnja | nojauta |
| J270221 | österreichisch | A2 | austrijski | austriešu |
| J932366 | wenigstens | A2 | barem | vismaz |
| J370802 | der Handwerker | A2 | obrtnik | amatnieks |
| J330842 | fotografieren | A2 | fotografirati | fotografēt |
| J806870 | der Zettel | A2 | ceduljica | zīmīte |
| J685497 | kontrollieren | A2 | kontrolirati | pārbaudīt |
| J214675 | das Schlafzimmer | A2 | spavaća soba | guļamistaba |
| J787284 | der Stadtplan | A2 | plan grada | pilsētas plāns |
| J332774 | dienstags | A2 | utorkom | otrdienās |
| J738244 | die Wurst | A2 | kobasica | desa |
| J612380 | das Konzert | A2 | koncert | koncerts |
| J958413 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J855540 | wünschen | A2 | željeti | vēlēt |
| J505191 | blöd | A2 | glup | stulbs |
| J670827 | der Ehepartner | A2 | bračni partner | laulātais draugs |
| J957722 | das Taschengeld | A2 | džeparac | kabatas nauda |
| J201298 | die Wolke | A2 | oblak | mākonis |
| J412336 | der/das Link | A2 | poveznica | saite |
| J219816 | der Witz | A2 | vic | joks |
| J455826 | ausgehen | A2 | izaći • iziet | iziet (izklaidēties) |
| J109830 | diskutieren | A2 | raspravljati | diskutēt |
| J196259 | der Krimi | A2 | kriminalistički roman | detektīvfilma |
| J856899 | beenden | A2 | završiti | pabeigt |
| J291554 | der Babysitter | A2 | dadilja | aukle |
| J161165 | raus | A2 | van | ārā |
| J740687 | die Baustelle | A2 | gradilište | būvlaukums |
| J419874 | der Österreicher | A2 | Austrijanac | austrietis |
| J464326 | der Angestellter | A2 | zaposlenik | darbinieks |
| J822052 | zeigen | A2 | pokazati | rādīt |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J988840 | inklusive | B1 | uključujući | ieskaitot |
| J101010 | interkulturell | B1 | međukulturalni | starpkultūru |
| J559095 | die Türkei | B1 | Turska | Turcija |
| J438458 | minimal | B1 | minimalan | minimāls |
| J687615 | das Abonnement | B1 | pretplata | abonements |
| J710688 | die Besprechung | B1 | sastanak | apspriede |
| J403071 | der Pinguin | B1 | pingvin | pingvīns |
| J840265 | die Statistik | B1 | statistika | statistika |
| J630049 | der Einbrecher | B1 | provalnik | kramplauzis |
| J460086 | das Jahrtausend | B1 | tisućljeće | gadu tūkstotis |
| J209484 | konsumieren | B1 | konzumirati | patērēt |
| J119544 | der Tourismus | B1 | turizam | tūrisms |
| J413610 | der Verbrecher | B1 | zločinac | noziedznieks |
| J226820 | der Strafzettel | B1 | kazna | soda kvīts |
| J293849 | die Couch | B1 | kauč | dīvāns |
| J331067 | garantieren | B1 | jamčiti | garantēt |
| J501841 | wiederholt | B1 | više puta | atkārtoti |
| J712039 | der Wissenschaftler | B1 | znanstvenik | zinātnieks |
| J817466 | die Wunde | B1 | rana | brūce |
| J338738 | regional | B1 | regionalni | reģionāls |
| J862257 | maximal | B1 | najviše | maksimāli |
| J386081 | die Uniform | B1 | uniforma | uniforma |
| J373343 | die Distanz | B1 | udaljenost | attālums |
| J643554 | die Zange | B1 | kliješta | knaibles |
| J421358 | wohl | B1 | vjerojatno | laikam |
| J453918 | hinterher | B1 | poslije | pēc tam |
| J704736 | die Wissenschaft | B1 | znanost | zinātne |
| J398028 | ängstlich | B1 | plašljiv | bailīgs |
| J260920 | der Bundesrat | B1 | Savezno vijeće | Bundesrāts |
| J816651 | fair | B1 | pošten | godīgs |
| J231044 | der Trend | B1 | trend | tendence |
| J102267 | kaputtmachen | B1 | pokvariti | salauzt |
| J938233 | das Lexikon | B1 | enciklopedija | enciklopēdija |
| J803861 | ausreichen | B1 | biti dovoljan | pietikt |
| J402145 | das Verkehrszeichen | B1 | prometni znak | ceļa zīme |
| J218021 | auseinander | B1 | razdvojeno | šķirti |
| J814312 | der Bundespräsident | B1 | savezni predsjednik | federālais prezidents |
| J625991 | das Zeichen | B1 | znak | zīme |
| J140405 | ukrainisch | B1 | ukrajinski | ukraiņu |
| J902790 | googeln | B1 | guglati | meklēt Google |
| J733407 | der Wohnort | B1 | mjesto stanovanja | dzīvesvieta |
| J247872 | theoretisch | B1 | teoretski | teorētisks |
| J663843 | das Tram | B1 | tramvaj | tramvajs |
| J337970 | der Minister | B1 | ministar | ministrs |
| J115945 | die Überweisung | B1 | bankovni prijenos | pārskaitījums |
| J967184 | live | B1 | uživo | tiešraidē |
| J474864 | die Einzahlung | B1 | uplata | iemaksa |
| J755722 | der Intensivkurs | B1 | intenzivni tečaj | intensīvais kurss |
| J500265 | siezen | B1 | persirati | uzrunāt ar „Sie” |
| J777459 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J553360 | der Snack | B1 | grickalica | uzkoda |
| J339035 | die Klassenarbeit | B1 | školska zadaća | kontroldarbs |
| J811599 | worüber | B1 | o čemu | par ko |
| J223218 | die Wirtschaft | B1 | gospodarstvo | saimniecība |
| J682352 | zukünftig | B1 | budući | nākotnes |
| J146735 | cool | B1 | fora | forši |
| J893996 | die City | B1 | središte grada | pilsētas centrs |
| J464258 | hinweisen | B1 | upozoriti | norādīt |
| J541333 | anerkennen | B1 | priznati | atzīt |
| J404376 | die Zutaten | B1 | sastojci | sastāvdaļas |
| J130122 | das Golf | B1 | golf | golfs |
| J521637 | die Mülltonne | B1 | kanta za smeće | atkritumu konteiners |
| J692214 | der Gehsteig | B1 | pločnik | ietve |
| J759620 | der Ingenieur | B1 | inženjer | inženieris |
| J690166 | der Protest | B1 | prosvjed | protests |
| J282313 | taub | B1 | gluh | kurls |
| J455285 | die Terrasse | B1 | vjerojatno | terase |
| J273524 | abheben | B1 | podići | izņemt (naudu) |
| J249458 | das Haustier | B1 | kućni ljubimac | mājdzīvnieks |
| J406195 | die Aushilfe | B1 | pomoćni radnik | palīgstrādnieks |
| J194979 | farbig | B1 | šaren | krāsains |
| J949560 | neulich | B1 | nedavno | nesen |
| J656341 | das Zertifikat | B1 | certifikat | sertifikāts |
| J526609 | der Pfleger | B1 | njegovatelj | kopējs |
| J219382 | unterschiedlich | B1 | različit | atšķirīgs |
| J482322 | der Bürgermeister | B1 | gradonačelnik | mērs |
| J356381 | präsentieren | B1 | predstaviti | prezentēt |
| J496165 | Ostsee | B1 | Baltičko more | Baltijas jūra |
| J482948 | die Forschung | B1 | istraživanje | pētniecība |
| J542193 | der Sozialarbeiter | B1 | socijalni radnik | sociālais darbinieks |
| J282717 | die Vermittlung | B1 | posredovanje | starpniecība |
| J469693 | Daten | B1 | podaci | dati |
| J180158 | das Mountainbike | B1 | brdski bicikl | kalnu velosipēds |
| J928872 | die Nachhilfe | B1 | instrukcije | privātstundas |
| J624612 | ausrichten | B1 | prenijeti | nodot (ziņu) |
| J914224 | die Trennung | B1 | rastanak | šķiršanās |
| J703512 | vergnügt | B1 | veseo | jautrs |
| J409842 | der/die Kranke | B1 | bolesnik | slimnieks |
| J393986 | das Prost | B1 | živjeli | prieka! |
| J339471 | die Therapie | B1 | terapija | terapija |
| J800669 | die Lehrstelle | B1 | mjesto naukovanja | mācekļa vieta |
| J466395 | der Verlierer | B1 | gubitnik | zaudētājs |
| J197318 | einschließlich | B1 | uključujući | ieskaitot |
| J850615 | nützen | B1 | koristiti | noderēt |
| J432656 | die Erholung | B1 | odmor | atpūta |
| J333031 | der Beleg | B1 | račun | čeks |
| J351778 | das Tennis | B1 | tenis • teniss | teniss |
| J332818 | das Studio | B1 | studio | studija |
| J625082 | anzeigen | B1 | prijaviti | ziņot (policijai) |
| J671527 | die Zeichnung | B1 | crtež | zīmējums |
| J780365 | die Vollzeit | B1 | puno radno vrijeme | pilna slodze |
| J836764 | traditionell | B1 | tradicionalan | tradicionāls |
| J340758 | die Reservierung | B1 | rezervacija | rezervācija |
| J696484 | die Zahncreme | B1 | pasta za zube | zobu pasta |
| J348077 | genehmigen | B1 | odobriti | atļaut |
| J172122 | salzig | B1 | slan | sāļš |
| J782288 | zuordnen | B1 | pridružiti | piekārtot |
| J471291 | die Fachfrau | B1 | stručnjakinja | speciāliste |
| J248245 | die Reklame | B1 | reklama | reklāma |
| J582715 | der Bauernhof | B1 | seosko gospodarstvo | lauku sēta |
| J788026 | der Kopierer | B1 | fotokopirni uređaj | kopētājs |
| J548465 | tippen | B1 | tipkati | rakstīt (uz tastatūras) |
| J240502 | beruflich | B1 | poklicen | profesionāls |
| J915025 | worum | B1 | o čemu | par ko |
| J137386 | erkältet | B1 | prehlađen | saaukstējies |
| J119119 | anhaben | B1 | imati na sebi | būt mugurā |
| J225636 | abwärts | B1 | nadolje | lejup |
| J978291 | spüren | B1 | osjetiti | sajust |
| J104102 | wütend | B1 | bijesan | nikns |
| J337244 | fair | B1 | pošten • godīgs | godīgs |
| J388070 | die Begründung | B1 | obrazloženje | pamatojums |
| J695391 | überprüfen | B1 | provjeriti | pārbaudīt |
| J955177 | waagerecht | B1 | vodoravan | horizontāls |
| J703544 | twittern | B1 | tvitati • tvītot | tvītot |
| J154782 | das Taschentuch | B1 | maramica | kabatlakats |
| J837287 | die Methode | B1 | metoda | metode |
| J905770 | der Hausmeister | B1 | domar | apsaimniekotājs |
| J176832 | der Steward | B1 | stjuard | stjuarts |
| J496091 | wirken | B1 | djelovati | iedarboties |
| J921740 | das Waschmittel | B1 | deterdžent | mazgāšanas līdzeklis |
| J393973 | passiv | B1 | pasivan | pasīvs |
| J278542 | jederzeit | B1 | u bilo koje vrijeme | jebkurā laikā |
| J312592 | der Respekt | B1 | poštovanje | cieņa |
| J425557 | das Trinkgeld | B1 | napojnica | dzeramnauda |
| J366559 | die DVD | B1 | DVD | DVD |
| J780644 | die Wanderung | B1 | planinarenje | pārgājiens |
| J920278 | der Zeitpunkt | B1 | trenutak | brīdis |
| J394784 | der Profisportler | B1 | profesionalni sportaš | profesionāls sportists |
| J536314 | fällig | B1 | učenik | maksājams |
| J826354 | verschmutzen | B1 | zagaditi | piesārņot |
| J548819 | das Steak | B1 | odrezak | steiks |
| J181031 | türkisch | B1 | turski | turku |
| J343001 | verliebt | B1 | zaljubljen | iemīlējies |
| J993338 | das Amt | B1 | ured | iestāde |
| J221467 | zuschauen | B1 | gledati | skatīties |
| J159997 | statistisch | B1 | statistički | statistisks |
| J489925 | das Forum | B1 | forum | forums |
| J770233 | runterwerfen | B1 | baciti dolje | nomest lejā |
| J617869 | der Einfall | B1 | ideja | ideja |
| J633623 | entsorgen | B1 | zbrinuti | utilizēt |
| J205757 | die Migration | B1 | migracija | migrācija |
| J503377 | die Ausgabe | B1 | izdanje | izdevums |
| J294214 | realistisch | B1 | realističan | reālistisks |
| J473702 | nirgendwo | B1 | nigdje | nekur |
| J680156 | ernsthaft | B1 | ozbiljan | nopietns |
| J192547 | finanziell | B1 | financijski | finansiāls |
| J729042 | die Rufnummer | B1 | telefonski broj | tālruņa numurs |
| J545098 | die Entlassung | B1 | otkaz | atlaišana |
| J598519 | der Betreuer | B1 | skrbnik | aprūpētājs |
| J951348 | der Anbieter | B1 | pružatelj usluga | pakalpojumu sniedzējs |
| J233503 | einzahlen | B1 | uplatiti | iemaksāt |
| J480544 | ausschließen | B1 | isključiti | izslēgt |
| J823531 | betreuen | B1 | skrbiti | aprūpēt |
| J602284 | die Plattform | B1 | platforma | platforma |
| J195177 | die Präsentation | B1 | prezentacija | prezentācija |
| J506068 | das Müsli | B1 | musli | musli |
| J168264 | das Modul | B1 | modul | modulis |
| J174379 | zugehen | B1 | odvijati se | notikt |
| J782828 | der Transport | B1 | prijevoz | transports |
| J252950 | die Versichertenkarte | B1 | iskaznica zdravstvenog osiguranja | apdrošināšanas karte |
| J349032 | dauernd | B1 | stalno | nepārtraukti |
| J935565 | ungewöhnlich | B1 | neobičan | neparasts |
| J211044 | der Übersetzer | B1 | prevoditelj | tulkotājs |
| J947918 | die Müllabfuhr | B1 | odvoz smeća | atkritumu izvešana |
| J717412 | die Badewanne | B1 | kada | vanna |
| J525903 | der Alltag | B1 | svakodnevica | ikdiena |
| J332580 | der Azubi | B1 | pripravnik | māceklis |
| J879159 | ausländisch | B1 | strani | ārzemju |
| J686408 | das Kraftfahrzeug | B1 | motorno vozilo | mehāniskais transportlīdzeklis |
| J491005 | mailen | B1 | poslati e-poštu • sūtīt e-pastu | sūtīt e-pastu |
| J646025 | cool | B1 | upute za uporabu | forši |
| J274087 | gleichfalls | B1 | također | tāpat arī jums |
| J466922 | aufschreiben | B1 | zapisati | pierakstīt |
| J108040 | der Kloß | B1 | knedla | klimpa |
| J749976 | der Song | B1 | pjesma | dziesma |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J928801 | abwaschen | B1 | prati suđe | mazgāt traukus |
| J920714 | der Spot | B1 | reklamni spot | reklāmas klips |
| J202264 | beruflich | B1 | profesionalan | profesionāls |
| J864409 | voraussichtlich | B1 | vjerojatno | paredzams |
| J297932 | konservativ | B1 | konzervativan | konservatīvs |
| J106783 | die Kindertagesstätte | B1 | dječji vrtić | bērnudārzs |
| J257402 | ausfallen | B1 | otpasti | nenotikt |
| J585120 | der Umtausch | B1 | zamjena | apmaiņa |
| J569090 | der Knödel | B1 | knedla | klimpa |
| J531320 | der/die Tote | B1 | mrtvac | mirušais |
| J445373 | die Mittelschule | B1 | srednja škola | vidusskola |
| J576534 | die Rückmeldung | B1 | povratna informacija | atgriezeniskā saite |
| J551328 | die Zeile | B1 | redak | rinda |
| J675303 | tanken | B1 | natočiti gorivo | uzpildīt degvielu |
| J109683 | pauschal | B1 | paušalan | kopumā |
| J660798 | selber | B1 | sam | pats |
| J308423 | runterwerfen | B1 | šminkati se | nomest lejā |
| J608922 | der Kursleiter | B1 | voditelj tečaja | kursa vadītājs |
| J961463 | Reform | B1 | reforma | reforma |
| J996428 | umso | B1 | utoliko | jo |
| J969466 | der Umweltschutz | B1 | zaštita okoliša | vides aizsardzība |
| J625385 | der Nationalfeiertag | B1 | državni praznik | valsts svētki |
| J624099 | die Entscheidung | B1 | odluka | lēmums |
| J618910 | die Tradition | B1 | tradicija | tradīcija |
| J534738 | sämtliche | B1 | svi | visi |
| J727038 | die Integration | B1 | integracija | integrācija |
| J613969 | feucht | B1 | vlažan | mitrs |
| J739580 | kopieren | B1 | kopirati | kopēt |
| J343748 | das Buffet | B1 | švedski stol | bufete |
| J319845 | das Cola | B1 | kola | kola |
| J868919 | das Erlebnis | B1 | doživljaj | piedzīvojums |
| J989873 | rechtlich | B1 | pravni | juridisks |
| J394819 | anschließen | B1 | priključiti | pieslēgt |
| J903239 | das Hilfsmittel | B1 | pomagalo | palīglīdzeklis |
| J750757 | der Krankenwagen | B1 | hitna pomoć | ātrā palīdzība |
| J536798 | die Broschüre | B1 | brošura | brošūra |
| J453285 | die Struktur | B1 | struktura | struktūra |
| J320980 | der Rechner | B1 | računalo | dators |
| J790361 | ankündigen | B1 | najaviti | paziņot |
| J406460 | flexibel | B1 | fleksibilan | elastīgs |
| J880776 | die Steckdose | B1 | utičnica | kontaktligzda |
| J225548 | der Unternehmer | B1 | poduzetnik | uzņēmējs |
| J163908 | das Souvenir | B1 | suvenir | suvenīrs |
| J378266 | der Geldautomat | B1 | bankomat | bankomāts |
| J916890 | die Mobilität | B1 | mobilnost | mobilitāte |
| J618536 | die Wirkung | B1 | učinak | iedarbība |
| J701107 | die Erhöhung | B1 | povećanje | paaugstinājums |
| J797256 | die Mahnung | B1 | opomena | atgādinājums (par parādu) |
| J883506 | die Wirtschaft | B1 | gospodarstvo • saimniecība | saimniecība |
| J728218 | zählen | B1 | brojati | skaitīt |
| J808842 | die Wiederholung | B1 | ponavljanje | atkārtojums |
| J227487 | die Feuerwehr | B1 | vatrogasci | ugunsdzēsēji |
| J214794 | soviel | B1 | koliko | cik |
| J842240 | reduzieren | B1 | smanjiti | samazināt |
| J242309 | gewöhnt | B1 | naviknut | pieradis |
| J417388 | die Personalien | B1 | osobni podaci | personas dati |
| J469501 | die Diskothek | B1 | diskoteka • diskotēka | diskotēka |
| J885026 | die Recherche | B1 | istraživanje | izpēte |
| J708703 | feststehen | B1 | biti utvrđen | būt noteiktam |
| J229877 | dekorieren | B1 | ukrasiti | dekorēt |
| J447001 | die Fußgängerzone | B1 | pješačka zona | gājēju zona |
| J352360 | unheimlich | B1 | jeziv | baismīgs |
| J740469 | zurechtkommen | B1 | snaći se | tikt galā |
| J517486 | die Infektion | B1 | infekcija | infekcija |
| J627357 | operieren | B1 | operirati | operēt |
| J687764 | vorhin | B1 | maloprije | nupat |
| J870614 | anschaffen | B1 | nabaviti | iegādāties |
| J269459 | die Realität | B1 | stvarnost | realitāte |
| J408143 | staubsaugen | B1 | usisavati | sūkt putekļus |
| J749183 | das Verständnis | B1 | razumijevanje | sapratne |
| J369028 | die Schulden | B1 | dugovi | parādi |
| J837745 | jeweils | B1 | svaki put | katrreiz |
| J322749 | die Zeugin | B1 | svjedokinja | lieciniece |
| J736794 | der Ketschup | B1 | kečap | kečups |
| J275049 | das Mobiltelefon | B1 | mobitel | mobilais tālrunis |
| J861858 | vormittags | B1 | prijepodne | priekšpusdienā |
| J644381 | die Übernachtung | B1 | noćenje | nakšņošana |
| J125267 | ausschließlich | B1 | isključivo | tikai |
| J396265 | violett | B1 | ljubičast | violets |
| J882978 | abbiegen | B1 | skrenuti | nogriezties |
| J853054 | der Bundeskanzler | B1 | savezni kancelar | federālais kanclers |
| J437849 | voneinander | B1 | jedan od drugoga | vienam no otra |
| J532472 | schick | B1 | elegantan | elegants |
| J389043 | ausdrucken | B1 | ispisati | izdrukāt |
| J125148 | die Unterstützung | B1 | podrška | atbalsts |
| J351476 | das Alphabet | B1 | abeceda | alfabēts |
| J957982 | die Konkurrenz | B1 | konkurencija | konkurence |
| J428317 | die Zustimmung | B1 | suglasnost | piekrišana |
| J524787 | Medien | B1 | mediji | plašsaziņas līdzekļi |
| J205243 | die Wolle | B1 | vuna | vilna |
| J353689 | die Technologie | B1 | tehnologija | tehnoloģija |
| J391840 | Tierpark | B1 | zoološki vrt | zooloģiskais dārzs |
| J881729 | installieren | B1 | instalirati | instalēt |
| J527773 | die Akademie | B1 | akademija | akadēmija |
| J109492 | die Vermietung | B1 | iznajmljivanje | izīrēšana |
| J241927 | viertens | B1 | četvrto | ceturtkārt |
| J770840 | wahnsinnig | B1 | lud | traks |
| J921340 | zugänglich | B1 | pristupačan | pieejams |
| J344200 | abmachen | B1 | dogovoriti | vienoties |
| J727010 | kritisch | B1 | kritičan | kritisks |
| J638075 | anschnallen | B1 | vezati se | piesprādzēties |
| J385352 | das Hühnchen | B1 | piletina | cālis |
| J749125 | sodass | B1 | tako da | tā ka |
| J934945 | der Lift | B1 | dizalo | lifts |
| J964298 | der Fachmann | B1 | stručnjak | speciālists |
| J716099 | strafbar | B1 | kažnjiv | sodāms |
| J983560 | korrigieren | B1 | ispraviti | labot |
| J711438 | die Reportage | B1 | reportaža | reportāža |
| J116541 | der Friede | B1 | mir | miers |
| J776197 | der/das Plastik | B1 | plastika | plastmasa |
| J797789 | ausschließlich | B1 | prebivalište | tikai |
| J347063 | twittern | B1 | tvitati | tvītot |
| J409860 | die Übersetzung | B1 | prijevod | tulkojums |
| J144514 | national | B1 | nacionalni | nacionāls |
| J618570 | der Laster | B1 | kamion | kravas automašīna |
| J794622 | lila | B1 | ljubičast | violets |
| J273732 | die Zweitsprache | B1 | drugi jezik | otrā valoda |
| J776849 | Ukraine | B1 | Ukrajina | Ukraina |
| J702499 | die Milliarde | B1 | milijarda | miljards |
| J736185 | der Profi | B1 | profesionalac | profesionālis |
| J765921 | digital | B1 | digitalan | digitāls |
| J945628 | die Planung | B1 | planiranje | plānošana |
| J874457 | die Kneipe | B1 | birtija | krogs |
| J982236 | hupen | B1 | trubiti | taurēt |
| J854368 | der Architekt | B1 | arhitekt | arhitekts |
| J808178 | betrunken | B1 | pijan | piedzēries |
| J650704 | die Annonce | B1 | oglas | sludinājums |
| J708445 | voraussichtlich | B1 | povratna informacija | paredzams |
| J396471 | chic | B1 | elegantan | elegants |
| J288892 | die Tastatur | B1 | tipkovnica | tastatūra |
| J741961 | die Veranstaltung | B1 | priredba | pasākums |
| J504039 | der Notruf | B1 | hitni poziv | ārkārtas izsaukums |
| J633878 | die Teilzeit | B1 | nepuno radno vrijeme | nepilna slodze |
| J424688 | das Sandwich | B1 | sendvič | sviestmaize |
| J954049 | der Hersteller | B1 | proizvođač | ražotājs |
| J548722 | der Wirt | B1 | krčmar | krodzinieks |
| J255144 | der Abfalleimer | B1 | kanta za smeće | atkritumu tvertne |
| J581688 | der Rabatt | B1 | popust | atlaide |
| J774203 | die Einzahlung | B1 | vplačilo | iemaksa |
| J123047 | mittags | B1 | u podne | pusdienlaikā |
| J339218 | die Förderung | B1 | potpora | atbalsts |
| J216347 | der Swimmingpool | B1 | bazen | peldbaseins |
| J537000 | die Sauce | B1 | umak | mērce |
| J268731 | ausreichend | B1 | dovoljan | pietiekams |
| J328968 | die Software | B1 | softver | programmatūra |
| J786892 | der Mieter | B1 | podstanar | īrnieks |
| J814150 | die Show | B1 | šou | šovs |
| J625421 | der Praktikant | B1 | pripravnik | praktikants |
| J151628 | begrenzt | B1 | ograničen | ierobežots |
| J627397 | der Klick | B1 | klik | klikšķis |
| J905588 | der/das Terminal | B1 | terminal | terminālis |
| J295170 | der Faktor | B1 | čimbenik | faktors |
| J354687 | die Verabredung | B1 | dogovor | tikšanās |
| J474100 | zerstören | B1 | uništiti | iznīcināt |
| J693739 | zahlreich | B1 | brojan | daudzi |
| J537184 | die Bedienungsanleitung | B1 | upute za uporabu | lietošanas instrukcija |
| J678988 | das Mineralwasser | B1 | mineralna voda | minerālūdens |
| J526129 | der Migrant | B1 | migrant | migrants |
| J308915 | vorne | B1 | sprijeda | priekšā |
| J750029 | ansprechen | B1 | osloviti | uzrunāt |
| J118029 | der Tagesablauf | B1 | dnevni raspored | dienas kārtība |
| J885379 | das Wörterbuch | B1 | rječnik | vārdnīca |
| J741728 | das Golfspiel | B1 | igra golfa | golfa spēle |
| J947242 | die Mathe | B1 | matematika | matemātika |
| J591117 | die Gitarre | B1 | gitara | ģitāra |
| J437100 | der Zeuge | B1 | svjedok | liecinieks |
| J975807 | die Ausfahrt | B1 | izlaz | izbrauktuve |
| J708200 | der Ukrainer | B1 | Ukrajinac | ukrainis |
| J731199 | die Terrasse | B1 | terasa | terase |
| J943905 | die Ausnahme | B1 | iznimka | izņēmums |
| J688144 | bloggen | B1 | pisati blog | rakstīt blogu |
| J729113 | die Metropole | B1 | metropola | metropole |
| J464736 | das Netzwerk | B1 | mreža | tīkls |
| J304807 | Schweiz | B1 | Švicarska | Šveice |
| J194639 | der Wohnsitz | B1 | prebivalište | dzīvesvieta (deklarētā) |
| J977582 | virtuell | B1 | virtualan | virtuāls |
| J571507 | die Betriebsrätin | B1 | hitna pomoć | uzņēmuma padomes locekle |
| J127205 | sinnvoll | B1 | smislen | jēgpilns |
| J557180 | der/die Studierende | B1 | student | students |
| J956582 | die Theorie | B1 | teorija | teorija |
| J910080 | die Kommunikation | B1 | komunikacija | saziņa |
| J147468 | Wunder | B1 | čudo | brīnums |
| J751212 | die Fitness | B1 | fitnes | fitness |
| J944823 | die Unterlagen | B1 | dokumentacija | dokumenti |
| J960759 | zusagen | B1 | pristati | piekrist |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J694018 | der Fachmann | B1 | strokovnjak | speciālists |
| J658191 | der Schreck | B1 | strah | izbīlis |
| J277489 | das Kennzeichen | B1 | registarska pločica | numura zīme |
| J221275 | die Berufsschule | B1 | strukovna škola | arodskola |
| J616127 | die Unterhaltung | B1 | razgovor | saruna |
| J786500 | zuständig | B1 | nadležan | atbildīgs |
| J167901 | die Theorie | B1 | tipkovnica | teorija |
| J368892 | der Anrufbeantworter | B1 | telefonska sekretarica | automātiskais atbildētājs |
| J775917 | die Enttäuschung | B1 | razočaranje | vilšanās |
| J818216 | spätestens | B1 | najkasnije | vēlākais |
| J442756 | der Manager | B1 | menadžer | menedžeris |
| J592520 | die Jugendherberge | B1 | omladinski hostel | jauniešu viesnīca |
| J292856 | der Antwortbogen | B1 | list za odgovore | atbilžu lapa |
| J175563 | die Überstunde | B1 | prekovremeni sat | virsstunda |
| J672446 | die Grafik | B1 | grafika | grafika |
| J335886 | öfter | B1 | češće | biežāk |
| J680398 | die Zahnbürste | B1 | četkica za zube | zobu birste |
| J192880 | beantragen | B1 | podnijeti zahtjev | pieprasīt |
| J914528 | die Diskothek | B1 | diskoteka | diskotēka |
| J723319 | die Zahlung | B1 | plaćanje | maksājums |
| J746093 | abonnieren | B1 | pretplatiti se | abonēt |
| J214317 | absolut | B1 | apsolutno | absolūti |
| J565356 | die Halbpension | B1 | polupansion | pusiepansija |
| J726269 | vermissen | B1 | nedostajati | ilgoties |
| J985245 | der Killer | B1 | ubojica | slepkava |
| J803937 | die Qualifikation | B1 | kvalifikacija | kvalifikācija |
| J831141 | der Bikini | B1 | bikini | bikini |
| J726661 | der Kunststoff | B1 | plastika | plastmasa |
| J462193 | verpflegen | B1 | hraniti | ēdināt |
| J711154 | die Überzeugung | B1 | uvjerenje | pārliecība |
| J129890 | aufwachen | B1 | probuditi se | pamosties |
| J873653 | vorhaben | B1 | namjeravati | plānot |
| J670759 | die Biologie | B1 | biologija | bioloģija |
| J716995 | der Metzger | B1 | mesar | miesnieks |
| J379809 | zumindest | B1 | barem | vismaz |
| J459168 | das Girokonto | B1 | tekući račun | norēķinu konts |
| J610989 | schminken | B1 | šminkati se | grimēties |
| J308341 | befriedigend | B1 | zadovoljavajući | apmierinošs |
| J678022 | die Fantasie | B1 | mašta | fantāzija |
| J884742 | alternativ | B1 | alternativan | alternatīvs |
| J904355 | der Kontinent | B1 | kontinent | kontinents |
| J821711 | der Ausdruck | B1 | izraz | izteiciens |
| J434881 | außen | B1 | vani | ārpusē |
| J118696 | zentral | B1 | središnji | centrāls |
| J339527 | normalerweise | B1 | običajno | parasti |
| J899239 | die Arbeitsstelle | B1 | radno mjesto | darbavieta |
| J979459 | der Anspruch | B1 | pravo | prasība |
| J984647 | die Fortbildung | B1 | usavršavanje | kvalifikācijas celšana |
| J333627 | der Strafzettel | B1 | uključujući | soda kvīts |
| J233176 | geschieden | B1 | razveden | šķīries |
| J322078 | fällig | B1 | dospio | maksājams |
| J738114 | städtisch | B1 | gradski | pilsētas |
| J289436 | der Moderator | B1 | voditelj | vadītājs (raidījuma) |
| J158106 | begeistert | B1 | oduševljen | sajūsmināts |
| J495915 | rauf | B1 | gore | augšā |
| J791227 | die Fortsetzung | B1 | nastavak | turpinājums |
| J347932 | hochladen | B1 | učitati | augšupielādēt |
| J405639 | speziell | B1 | poseban | īpašs |
| J265417 | das Suchtmittel | B1 | sredstvo ovisnosti | atkarību izraisoša viela |
| J883275 | der Einbruch | B1 | provala | ielaušanās |
| J938386 | der Elefant | B1 | slon | zilonis |
| J396288 | worum | B1 | za kaj | par ko |
| J954720 | das Smartphone | B1 | pametni telefon • viedtālrunis | viedtālrunis |
| J910367 | der Akku | B1 | baterija | akumulators |
| J500275 | genauso | B1 | jednako tako | tieši tāpat |
| J350861 | tagsüber | B1 | danju | dienā |
| J980226 | das Smartphone | B1 | pametni telefon | viedtālrunis |
| J633349 | das Abo | B1 | pretplata | abonements |
| J314666 | die Forderung | B1 | zahtjev | prasība |
| J208407 | okay | B1 | u redu | labi |
| J441022 | gucken | B1 | gledati | skatīties |
| J419272 | der Lerner | B1 | učenik | apguvējs |
| J454917 | feucht | B1 | vlažen | mitrs |
| J441552 | der Radfahrer | B1 | biciklist | velosipēdists |
| J422021 | zusätzlich | B1 | dodatni | papildu |
| J562866 | das Tennis | B1 | tenis | teniss |
| J213600 | die Umfrage | B1 | anketa | aptauja |
| J715533 | normalerweise | B1 | obično | parasti |
| J464177 | spazieren | B1 | šetati | pastaigāties |
| J960650 | stilistisch | B1 | stilistički | stilistisks |
| J674237 | die Bestätigung | B1 | potvrda | apstiprinājums |
| J368445 | irgendwann | B1 | jednom | kādreiz |
| J538478 | die Betreuung | B1 | skrb | aprūpe |
| J501461 | zelten | B1 | kampirati | dzīvot teltī |
| J431747 | die Anwältin | B1 | odvjetnica | advokāte |
| J543517 | mailen | B1 | poslati e-poštu | sūtīt e-pastu |
| J338283 | die Betriebsrätin | B1 | članica radničkog vijeća | uzņēmuma padomes locekle |
| J253053 | das Dessert | B1 | desert | deserts |
| J112249 | die Überraschung | B1 | iznenađenje | pārsteigums |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J918113 | der Gestank | B2 | smrad | smirdoņa |
| J971545 | irisch | B2 | irski | īru |
| J425313 | ihretwegen | B2 | zbog nje | viņas dēļ |
| J839255 | die Auszeit | B2 | stanka | pārtraukums |
| J562521 | der Jude | B2 | Židov | ebrejs |
| J148320 | hinbringen | B2 | odnijeti | aiznest |
| J389858 | der Pool | B2 | bazen | baseins |
| J849474 | engagieren | B2 | angažirati | angažēt |
| J234943 | sexuell | B2 | seksualan | seksuāls |
| J326899 | ticken | B2 | kucati | tikšķēt |
| J670395 | wozu | B2 | čemu | kam |
| J248418 | durchziehen | B2 | provesti | novest līdz galam |
| J247691 | einzigartig | B2 | jedinstven | unikāls |
| J918466 | eklig | B2 | korijen | pretīgs |
| J370901 | einbauen | B2 | ugraditi | iebūvēt |
| J933498 | besoffen | B2 | pijan | piedzēries |
| J822673 | das Angesicht | B2 | lice | seja |
| J747232 | die Ressource | B2 | resurs | resurss |
| J662703 | der Psychopath | B2 | psihopat | psihopāts |
| J770332 | der Pirat | B2 | pirat | pirāts |
| J559599 | die Ausschau | B2 | vrebanje | raudzīšanās |
| J441472 | primitiv | B2 | primitivan | primitīvs |
| J365935 | der Bock | B2 | jarac | āzis |
| J746984 | programmieren | B2 | programirati | programmēt |
| J496564 | schnattern | B2 | brbljati | pļāpāt |
| J822843 | vielmals | B2 | puno | daudzkārt |
| J777977 | der Wahnsinn | B2 | ludilo | neprāts |
| J415066 | aufbauen | B2 | izgraditi | uzbūvēt |
| J399583 | betteln | B2 | prosjačiti | ubagot |
| J684348 | ausnutzen | B2 | iskoristiti | izmantot |
| J785555 | der Herzinfarkt | B2 | srčani udar | infarkts |
| J260590 | der Karton | B2 | kartonska kutija | kartona kaste |
| J660444 | reichlich | B2 | obilan | bagātīgs |
| J529069 | weggehen | B2 | otići | aiziet |
| J890740 | schmuggeln | B2 | krijumčariti | kontrabandēt |
| J104258 | der Cowboy | B2 | kauboj | kovbojs |
| J314919 | die Substanz | B2 | tvar | viela |
| J990316 | bluffen | B2 | blefirati | blefot |
| J820462 | die Kompanie | B2 | satnija | rota |
| J379715 | zufolge | B2 | prema | saskaņā ar |
| J268277 | der Helikopter | B2 | helikopter | helikopters |
| J764931 | der/das Alien | B2 | izvanzemaljac | citplanētietis |
| J977898 | apropos | B2 | usput | starp citu |
| J671592 | die Pest | B2 | kuga | mēris |
| J639887 | die Crew | B2 | posada | apkalpe |
| J350623 | die Ehrlichkeit | B2 | poštenje | godīgums |
| J555959 | pinkeln | B2 | piškiti | čurāt |
| J360842 | krass | B2 | žestok • krass | krass |
| J958587 | womit | B2 | čime | ar ko |
| J274475 | der Whisky | B2 | viski | viskijs |
| J322077 | abschneiden | B2 | odrezati | nogriezt |
| J455842 | der Diamant | B2 | dijamant | dimants |
| J153399 | der Generator | B2 | generator | ģenerators |
| J259324 | benommen | B2 | ošamućen | apdullis |
| J984245 | vormachen | B2 | pokazati | parādīt priekšā |
| J494286 | weiterhin | B2 | i dalje | arī turpmāk |
| J823139 | wund | B2 | ranjav | ievainots |
| J350210 | umbringen | B2 | ubiti | nogalināt |
| J210729 | die Wurzel | B2 | korijen | sakne |
| J966443 | anstatt | B2 | umjesto | tā vietā |
| J818667 | reinlegen | B2 | prevariti | piemānīt |
| J905624 | rummachen | B2 | maziti se | skūpstīties |
| J725199 | adoptieren | B2 | usvojiti | adoptēt |
| J241634 | beeindruckend | B2 | impresivan | iespaidīgs |
| J189077 | das Autogramm | B2 | autogram | autogrāfs |
| J607296 | hochgehen | B2 | eksplodirati | uzsprāgt |
| J588299 | die Legende | B2 | legenda | leģenda |
| J366217 | der Donut | B2 | krafna | virtulis |
| J900347 | zuliebe | B2 | radi | kāda labad |
| J737373 | rummachen | B2 | ljubkovati se | skūpstīties |
| J522000 | identisch | B2 | istovjetan | identisks |
| J975742 | davonlaufen | B2 | pobjeći | aizbēgt |
| J231850 | der Zwerg | B2 | patuljak | rūķis |
| J435722 | betreten | B2 | ući u | ieiet |
| J699613 | futtern | B2 | klopati | ēst (sarunvalodā) |
| J315111 | scannen | B2 | skenirati | skenēt |
| J969098 | ausfindig | B2 | pronaći | atrodams (ausfindig machen) |
| J456204 | hingehen | B2 | otići tamo | aiziet turp |
| J972383 | der Coach | B2 | trener | treneris |
| J371622 | der Nachtisch | B2 | desert • deserts | deserts |
| J433292 | hinterlassen | B2 | ostaviti | atstāt |
| J507717 | professionell | B2 | profesionalan | profesionāls |
| J173458 | der Krieger | B2 | ratnik | karotājs |
| J383667 | ausbrechen | B2 | pobjeći | izbēgt |
| J750933 | ausleihen | B2 | posuditi | aizņemties |
| J939923 | das Segel | B2 | jedro | bura |
| J385659 | der Teenager | B2 | tinejdžer | pusaudzis |
| J172393 | weltweit | B2 | diljem svijeta | pasaulē |
| J354523 | nirgendwohin | B2 | nikamo | nekur |
| J305015 | die Konzentration | B2 | koncentracija | koncentrēšanās |
| J880235 | ansetzen | B2 | odrediti | noteikt (laiku) |
| J407743 | durchgeknallt | B2 | anoniman | sajucis |
| J206395 | keinerlei | B2 | nikakav | nekāds |
| J787814 | das Set | B2 | komplet | komplekts |
| J443370 | das Ego | B2 | ego | ego |
| J372452 | das Universum | B2 | svemir | Visums |
| J627947 | ausrauben | B2 | opljačkati | aplaupīt |
| J722308 | der Zugriff | B2 | pristup | piekļuve |
| J165445 | der Sektor | B2 | sektor | sektors |
| J477422 | krass | B2 | žestok | krass |
| J481524 | hoffnungslos | B2 | beznadan | bezcerīgs |
| J608434 | die Ranch | B2 | ranč | rančo |
| J755909 | der Status | B2 | status | statuss |
| J344099 | der/das Tattoo | B2 | tetovaža | tetovējums |
| J181910 | magisch | B2 | čaroban | maģisks |
| J476680 | leidenschaftlich | B2 | strastven | kaislīgs |
| J266154 | die Sicht | B2 | vidljivost | redzamība |
| J994475 | verdecken | B2 | prekriti | aizsegt |
| J847901 | obdachlos | B2 | bez krova nad glavom | bezpajumtnieks |
| J418651 | exzellent | B2 | izvrstan | izcils |
| J344767 | der Baseball | B2 | bejzbol | beisbols |
| J752138 | die Depression | B2 | depresija | depresija |
| J154245 | der Graf | B2 | grof | grāfs |
| J548426 | pusten | B2 | puhati | pūst |
| J550834 | aktivieren | B2 | aktivirati | aktivizēt |
| J260351 | der Wolf | B2 | vuk | vilks |
| J685369 | der Thron | B2 | prijestolje | tronis |
| J451368 | der Anfall | B2 | napadaj | lēkme |
| J785914 | kreischen | B2 | vrištati | spiegt |
| J452182 | der Wurm | B2 | crv | tārps |
| J989238 | pusten | B2 | pihati | pūst |
| J768550 | die Parade | B2 | parada | parāde |
| J158959 | die Dankbarkeit | B2 | zahvalnost | pateicība |
| J400995 | diesmal | B2 | ovaj put | šoreiz |
| J259060 | die Galaxie | B2 | galaksija | galaktika |
| J397760 | der Inspektor | B2 | inspektor | inspektors |
| J796692 | bewusstlos | B2 | bez svijesti | bezsamaņā |
| J283973 | das Exemplar | B2 | primjerak | eksemplārs |
| J896015 | besagen | B2 | značiti | nozīmēt |
| J300364 | die Flagge | B2 | zastava | karogs |
| J734384 | die Trompete | B2 | truba | trompete |
| J443639 | die Wirklichkeit | B2 | stvarnost | īstenība |
| J299617 | auffangen | B2 | uhvatiti | noķert |
| J536839 | der Jet | B2 | mlažnjak | reaktīvā lidmašīna |
| J554796 | das Visier | B2 | nišan | tēmeklis |
| J933850 | der Bandit | B2 | razbojnik | bandīts |
| J197333 | der Abzug | B2 | odbitak | atvilkšana |
| J384752 | dreckig | B2 | prljav | netīrs |
| J951038 | wegnehmen | B2 | oduzeti | atņemt |
| J446984 | anvertrauen | B2 | povjeriti | uzticēt |
| J610933 | die Info | B2 | informacija | informācija |
| J228301 | antreten | B2 | preuzeti | stāties (amatā) |
| J882321 | der Gewinner | B2 | pobjednik | uzvarētājs |
| J744534 | der Leutnant | B2 | poručnik | leitnants |
| J814357 | rumlaufen | B2 | motati se | staigāt apkārt |
| J834053 | verdorben | B2 | pokvarjen | sabojāts |
| J197224 | die Story | B2 | priča | stāsts |
| J772943 | hinsetzen | B2 | sjesti | apsēsties |
| J766857 | hilfreich | B2 | Amerikanac | noderīgs |
| J816220 | vorgehen | B2 | postupati | rīkoties |
| J230399 | der/das Kilo | B2 | kilogram | kilograms |
| J468606 | aufsuchen | B2 | posjetiti | apmeklēt |
| J830168 | moralisch | B2 | moralan | morāls |
| J215066 | herumlaufen | B2 | hodati okolo | staigāt apkārt |
| J272074 | die Magd | B2 | sluškinja | kalpone |
| J872837 | der Applaus | B2 | pljesak | aplausi |
| J547494 | die Suche | B2 | potraga | meklēšana |
| J862290 | pennen | B2 | spavati | gulēt (sarunvalodā) |
| J857878 | der Ritter | B2 | vitez | bruņinieks |
| J502774 | der Senator | B2 | senator | senators |
| J597892 | der Fang | B2 | ulov | loms |
| J903509 | das Meeting | B2 | sestanek | sanāksme |
| J580181 | aufbewahren | B2 | čuvati | glabāt |
| J679644 | massiv | B2 | masivan | masīvs |
| J283448 | elektronisch | B2 | elektronički | elektronisks |
| J173568 | zurecht | B2 | s pravom | pareizi |
| J836071 | das Schicksal | B2 | sudbina | liktenis |
| J148802 | loswerden | B2 | riješiti se | tikt vaļā |
| J798793 | herrje | B2 | jao | ak vai |
| J212372 | sichergehen | B2 | uvjeriti se | pārliecināties |
| J404807 | zusammenhalten | B2 | držati se zajedno | turēties kopā |
| J117440 | der Japaner | B2 | Japanac | japānis |
| J230056 | der Psychiater | B2 | psihijatar | psihiatrs |
| J314869 | ausrechnen | B2 | izračunati | aprēķināt |
| J618224 | nachsehen | B2 | provjeriti | pārbaudīt |
| J269550 | der Araber | B2 | Arapin | arābs |
| J223626 | schwindlig | B2 | vrtoglav | reibonīgs |
| J534078 | aufsetzen | B2 | staviti | uzlikt |
| J618650 | die Suite | B2 | apartman | luksusnumurs |
| J934909 | enorm | B2 | golem | milzīgs |
| J623125 | liebevoll | B2 | nježan | mīlošs |
| J731090 | der Rebell | B2 | pobunjenik | dumpinieks |
| J942273 | zerrissen | B2 | poderan • saplēsts | saplēsts |
| J420296 | der Euro | B2 | euro | eiro |
| J895759 | der Yankee | B2 | Jenki | jenkijs |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J357389 | anheuern | B2 | unajmiti | nolīgt |
| J354437 | der Abschaum | B2 | ološ | padibenes |
| J129914 | erstatten | B2 | nadoknaditi | atlīdzināt |
| J132623 | piepen | B2 | pištati | pīkstēt |
| J451596 | schnallen | B2 | shvatiti | saprast (sarunvalodā) |
| J905824 | flippen | B2 | baciti novčić | uzsist (monētu) |
| J468623 | bunkern | B2 | gomilati | uzkrāt |
| J362357 | physisch | B2 | fizički | fizisks |
| J780969 | das Meeting | B2 | sastanak | sanāksme |
| J384461 | umbringen | B2 | tjestenina | nogalināt |
| J894735 | das Kokain | B2 | kokain | kokaīns |
| J991317 | anschreien | B2 | vikati na | uzkliegt |
| J907956 | vorbeischauen | B2 | navratiti | ienākt ciemos |
| J662472 | quitt | B2 | kvit | kvit |
| J955221 | die Nachbarschaft | B2 | susjedstvo | apkaime |
| J688359 | die Korrektur | B2 | ispravak | labojums |
| J874261 | der Komplize | B2 | suučesnik | līdzdalībnieks |
| J957396 | die Zeremonie | B2 | ceremonija | ceremonija |
| J395951 | riskant | B2 | riskantan | riskants |
| J978012 | durchstehen | B2 | izdržati | izturēt |
| J895630 | rauslassen | B2 | pustiti van | izlaist ārā |
| J402863 | der Herrscher | B2 | vladar | valdnieks |
| J594604 | der Flecken | B2 | mrlja | traips |
| J968632 | egoistisch | B2 | sebičan | egoistisks |
| J895765 | lutschen | B2 | sisati | sūkāt |
| J782501 | eigenartig | B2 | osebujan | savāds |
| J691925 | letztendlich | B2 | naposljetku | galu galā |
| J199488 | der Impuls | B2 | poticaj | impulss |
| J335984 | segnen | B2 | blagosloviti | svētīt |
| J301630 | zueinander | B2 | jedan prema drugome | vienam pret otru |
| J547035 | recherchieren | B2 | istraživati | pētīt |
| J592534 | himmlisch | B2 | nebeski | debešķīgs |
| J560382 | der Butler | B2 | prorok | sulainis |
| J810083 | die Strategie | B2 | strategija | stratēģija |
| J142751 | abhauen | B2 | pobjeći | aizlaisties |
| J149910 | abwischen | B2 | obrisati | noslaucīt |
| J766503 | dramatisch | B2 | dramatičan | dramatisks |
| J464968 | der Deal | B2 | dogovor | darījums |
| J161281 | vorwerfen | B2 | predbacivati | pārmest |
| J742250 | der Kommandant | B2 | zapovjednik | komandieris |
| J924096 | schubsen | B2 | gurnuti | pagrūst |
| J149450 | mittlerweile | B2 | u međuvremenu | pa to laiku |
| J667633 | irgendetwas | B2 | nešto | kaut kas |
| J621422 | absehen | B2 | predvidjeti | paredzēt |
| J724018 | anfassen | B2 | dodirnuti | pieskarties |
| J152416 | der Aufstand | B2 | ustanak | sacelšanās |
| J689386 | auslassen | B2 | izostaviti | izlaist |
| J159595 | verschonen | B2 | poštedjeti | saudzēt |
| J404181 | dahinter | B2 | iza toga | aiz tā |
| J351921 | hiermit | B2 | ovime | ar šo |
| J600032 | soweit | B2 | koliko | ciktāl |
| J193646 | verbannen | B2 | prognati | izraidīt |
| J704437 | kichern | B2 | hihotati se | ķiķināt |
| J207399 | die Website | B2 | mrežna stranica | tīmekļa vietne |
| J991151 | die Kutsche | B2 | kočija | kariete |
| J612056 | die Episode | B2 | epizoda | sērija |
| J719671 | hinsehen | B2 | pogledati | paskatīties |
| J191640 | der Anhang | B2 | privitak | pielikums |
| J184407 | evakuieren | B2 | evakuirati | evakuēt |
| J428347 | der Raub | B2 | pljačka | laupīšana |
| J580958 | keineswegs | B2 | nikako | nekādā ziņā |
| J624274 | wiehern | B2 | rzati | zviegt |
| J896657 | klappern | B2 | zveckati | klabēt |
| J634062 | lausig | B2 | jadan | nožēlojams |
| J105790 | runter | B2 | dolje | lejā |
| J515733 | die Abreise | B2 | odlazak | aizbraukšana |
| J664768 | das Motto | B2 | geslo | devīze |
| J577522 | der Clown | B2 | klaun | klauns |
| J510879 | der Jeep | B2 | džip | džips |
| J389145 | aufgrund | B2 | zbog | sakarā ar |
| J949204 | verflucht | B2 | proklet | nolādēts |
| J457738 | reinkommen | B2 | ući | ienākt |
| J496003 | die Mutti | B2 | mama | mammīte |
| J520512 | der Zauberer | B2 | iskoristiti | burvis |
| J297101 | verdorben | B2 | pokvaren | sabojāts |
| J188504 | rausgehen | B2 | izaći | iziet ārā |
| J498644 | bereithalten | B2 | držati spremnim | turēt gatavībā |
| J335105 | vermasseln | B2 | zabrljati | sabojāt |
| J635045 | verstorben | B2 | preminuo | miris |
| J160690 | pervers | B2 | perverzan | perverss |
| J935130 | plagen | B2 | mučiti | mocīt |
| J480938 | der Berliner | B2 | Berlinčanin | berlīnietis |
| J541297 | einbringen | B2 | donijeti | ienest |
| J266549 | verleihen | B2 | posuditi | aizdot |
| J147848 | durchsuchen | B2 | pretražiti | pārmeklēt |
| J560699 | das Mail | B2 | e-pošta | e-pasts |
| J594220 | vornehm | B2 | otmjen | cēls |
| J994579 | heulen | B2 | probuditi | raudāt |
| J971577 | adoptieren | B2 | posvojiti | adoptēt |
| J190074 | mexikanisch | B2 | meksički | meksikāņu |
| J174211 | offensichtlich | B2 | očito | acīmredzami |
| J392756 | beinhalten | B2 | sadržavati | ietvert |
| J722619 | das Dynamit | B2 | dinamit | dinamīts |
| J467484 | der Transporter | B2 | kombi | furgons |
| J794062 | der Mandant | B2 | klijent | klients (advokāta) |
| J223180 | zusammenbrechen | B2 | srušiti se | sabrukt |
| J578005 | der Tower | B2 | kontrolni toranj | vadības tornis |
| J343464 | die Klippe | B2 | litica | klints |
| J955678 | naiv | B2 | naivan | naivs |
| J258025 | worauf | B2 | na što | uz ko |
| J664569 | vorgeben | B2 | pretvarati se | izlikties |
| J280232 | die Kommode | B2 | komoda | kumode |
| J932810 | verziehen | B2 | iskriviti | saviebt (seju) |
| J915584 | die Chemikalie | B2 | kemikalija | ķīmiska viela |
| J611827 | die Medaille | B2 | medalja | medaļa |
| J391403 | angucken | B2 | pogledati | apskatīt |
| J423283 | vergraben | B2 | zakopati | aprakt |
| J854403 | festnehmen | B2 | uhititi | aizturēt |
| J135697 | die Fee | B2 | vila | feja |
| J609329 | der Brite | B2 | Britanac | brits |
| J550408 | das Argument | B2 | argument | arguments |
| J567126 | verschaffen | B2 | pribaviti | sagādāt |
| J799094 | die Folter | B2 | mučenje | spīdzināšana |
| J161588 | der Champion | B2 | prvak | čempions |
| J533037 | wiederhaben | B2 | dobiti natrag | dabūt atpakaļ |
| J438806 | hierherkommen | B2 | doći ovamo | atnākt šurp |
| J387083 | das Tausend | B2 | tisuća | tūkstotis |
| J582748 | quietschen | B2 | škripati | čīkstēt |
| J368079 | die Kombination | B2 | kombinacija | kombinācija |
| J843673 | der Kumpel | B2 | prijatelj | draugs |
| J773592 | der Football | B2 | američki nogomet | amerikāņu futbols |
| J263816 | der Wolf | B2 | riješiti se | vilks |
| J198448 | der Segen | B2 | blagoslov | svētība |
| J364786 | die Lektion | B2 | lekcija | mācība |
| J186503 | die Halluzination | B2 | halucinacija | halucinācija |
| J995897 | der Italiener | B2 | Talijan | itālis |
| J533807 | das Pfund | B2 | funta | mārciņa |
| J342107 | flirten | B2 | flertovati | flirtēt |
| J735626 | vorfahren | B2 | dovesti se | piebraukt |
| J673036 | talentiert | B2 | talentiran | talantīgs |
| J208757 | der Anblick | B2 | prizor | skats |
| J145222 | simpel | B2 | jednostavan | vienkāršs |
| J455185 | rauskriegen | B2 | otkriti | izdibināt |
| J545017 | die Logik | B2 | logika | loģika |
| J749077 | wegtreten | B2 | raspustiti se | atkāpties |
| J630145 | der Teddy | B2 | plišani meda | rotaļu lācītis |
| J950637 | neidisch | B2 | zavidan | skaudīgs |
| J249684 | der Tiger | B2 | tigar | tīģeris |
| J345340 | die Karre | B2 | krntija | vecs auto |
| J410499 | das Geschrei | B2 | vika | kliegšana |
| J146673 | verfehlen | B2 | promašiti | netrāpīt |
| J188753 | sicherlich | B2 | sigurno | noteikti |
| J256841 | wundervoll | B2 | predivan | brīnišķīgs |
| J500887 | definieren | B2 | definirati | definēt |
| J730310 | die Pest | B2 | ugraditi | mēris |
| J677261 | der Alkoholiker | B2 | alkoholičar | alkoholiķis |
| J904012 | der Ausbruch | B2 | bijeg | izlaušanās |
| J139487 | die Staffel | B2 | klijent | sezona (seriāla) |
| J137054 | der Drink | B2 | piće | dzēriens |
| J281784 | der Franzose | B2 | Francuz | francūzis |
| J878451 | die Liga | B2 | liga | līga |
| J105503 | kommunizieren | B2 | komunicirati | sazināties |
| J652504 | der Astronaut | B2 | astronaut | astronauts |
| J691148 | der Herzog | B2 | vojvoda | hercogs |
| J989793 | wobei | B2 | pri čemu | pie kam |
| J257959 | aufwecken | B2 | probuditi | pamodināt |
| J624702 | die Drohne | B2 | dron | drons |
| J348612 | entschieden | B2 | odlučan | apņēmīgs |
| J202608 | mitbekommen | B2 | primijetiti | uztvert |
| J817583 | weiterleben | B2 | nastaviti živjeti | dzīvot tālāk |
| J420193 | das Nickerchen | B2 | drijemež | snauda |
| J464674 | aufdecken | B2 | razotkriti | atklāt |
| J661838 | der Spinner | B2 | luđak | trakulis |
| J904465 | drunter | B2 | ispod | apakšā |
| J330944 | britisch | B2 | britanski | britu |
| J458779 | der Amerikaner | B2 | Amerikanac | amerikānis |
| J870211 | die Patrouille | B2 | ophodnja | patruļa |
| J468724 | aufwachsen | B2 | odrasti | uzaugt |
| J423787 | lesbisch | B2 | lezbijski | lesbisks |
| J862191 | mitspielen | B2 | igrati s | spēlēt līdzi |
| J995458 | der Pfeil | B2 | strijela | bulta |
| J741089 | eklig | B2 | odvratan | pretīgs |
| J997098 | die Staffel | B2 | sezona | sezona (seriāla) |
| J676804 | deaktivieren | B2 | deaktivirati | deaktivizēt |
| J552032 | unterliegen | B2 | podleći | zaudēt |
| J116527 | erneut | B2 | ponovno | atkal |
| J981529 | der Zauberer | B2 | čarobnjak | burvis |
| J178891 | anonym | B2 | anoniman | anonīms |
| J484603 | der Priester | B2 | svećenik | priesteris |
| J765677 | der Junior | B2 | junior | juniors |
| J378889 | verfluchen | B2 | prekleti | nolādēt |
| J986711 | die Formel | B2 | formula | formula |
| J789620 | homosexuell | B2 | homoseksualan | homoseksuāls |
| J405149 | doof | B2 | glup | stulbs |
| J120147 | der Check | B2 | provjera | pārbaude |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J117274 | der Single | B2 | samac | neprecēts cilvēks |
| J702902 | die Uhrzeit | B2 | vrijeme | pulksteņa laiks |
| J669199 | der Premierminister | B2 | premijer | premjerministrs |
| J820158 | die Reichweite | B2 | doseg | sniedzamība |
| J866281 | beichten | B2 | ispovjediti se | izsūdzēt grēkus |
| J678347 | die Bestie | B2 | zvijer | zvērs |
| J944449 | der Dolch | B2 | bodež | duncis |
| J542917 | beim | B2 | kod | pie (bei + dem) |
| J695664 | der Nachtisch | B2 | desert | deserts |
| J932557 | woanders | B2 | negdje drugdje | kaut kur citur |
| J592094 | biologisch | B2 | biološki | bioloģisks |
| J653527 | involvieren | B2 | uključiti | iesaistīt |
| J380003 | der Teufel | B2 | vrag | velns |
| J974311 | klauen | B2 | ukrasti | zagt |
| J192909 | die Ewigkeit | B2 | vječnost | mūžība |
| J911154 | der Besitz | B2 | posjed | īpašums |
| J269247 | hinkriegen | B2 | uspeti | padarīt |
| J134378 | der Sensor | B2 | senzor | sensors |
| J871336 | der Informant | B2 | doušnik | informators |
| J613675 | ausprobieren | B2 | isprobati | izmēģināt |
| J790138 | auffinden | B2 | pronaći | atrast |
| J734852 | der Hai | B2 | morski pas | haizivs |
| J942827 | losgehen | B2 | početi | sākties |
| J380560 | wollen | B2 | htjeti | gribēt |
| J358791 | geheimnisvoll | B2 | tajanstven | noslēpumains |
| J754286 | antun | B2 | učiniti | nodarīt |
| J365913 | irgend | B2 | neki | kaut |
| J792114 | die Bande | B2 | banda | banda |
| J368175 | spirituell | B2 | duhovan | garīgs |
| J169077 | japanisch | B2 | japanski | japāņu |
| J404827 | medizinisch | B2 | medicinski | medicīnisks |
| J928445 | der Eindringling | B2 | uljez | iebrucējs |
| J932270 | der Vetter | B2 | bratić | brālēns |
| J556349 | vertreiben | B2 | protjerati | padzīt |
| J838947 | nachkommen | B2 | doći poslije | nākt pakaļ |
| J848643 | sehnen | B2 | čeznuti | ilgoties |
| J214723 | bemerkenswert | B2 | izvanredan | ievērojams |
| J706303 | der Papa | B2 | tata | tētis |
| J205873 | zur | B2 | k | uz (zu + der) |
| J480531 | das Budget | B2 | proračun | budžets |
| J473858 | die Version | B2 | inačica | versija |
| J897401 | hurra | B2 | hura | urā |
| J720315 | chinesisch | B2 | kineski | ķīniešu |
| J136533 | der Schuft | B2 | nitkov | nelietis |
| J350516 | hierbleiben | B2 | ostati ovdje | palikt šeit |
| J859370 | weglaufen | B2 | pobjeći | aizbēgt |
| J856155 | vorsprechen | B2 | sići | noklausīties (aktierim) |
| J851349 | die Statue | B2 | kip | statuja |
| J449614 | der Farmer | B2 | farmer | fermeris |
| J942620 | tragisch | B2 | tragičan | traģisks |
| J155310 | herausfinden | B2 | saznati | noskaidrot |
| J569576 | loslegen | B2 | krenuti | ķerties klāt |
| J566552 | der Kardinal | B2 | kardinal | kardināls |
| J437132 | der Kommissar | B2 | komesar | komisārs |
| J137261 | komplex | B2 | složen | komplekss |
| J700286 | infrage | B2 | u pitanje | apšaubāms |
| J461804 | ungern | B2 | nerado | negribīgi |
| J165896 | der Baron | B2 | barun | barons |
| J242711 | verfluchen | B2 | prokleti | nolādēt |
| J750403 | der Knabe | B2 | dječak | zēns |
| J301835 | der Abdruck | B2 | otisak | nospiedums |
| J443035 | ausreden | B2 | završiti govor | izrunāties |
| J720751 | auftreiben | B2 | nabaviti | sadabūt |
| J655199 | das Quartier | B2 | smještaj | mītne |
| J602885 | bewaffnen | B2 | naoružati | apbruņot |
| J261752 | anfahren | B2 | udariti autom | uzbraukt |
| J391463 | der Marsch | B2 | marš | maršs |
| J878143 | die Heirat | B2 | vjenčanje | laulības |
| J302535 | der Trank | B2 | napitak | dzēriens |
| J322685 | davonkommen | B2 | izvući se | izsprukt |
| J651773 | das Schwert | B2 | mač | zobens |
| J727520 | die Zelle | B2 | ćelija | kamera |
| J127183 | hinlegen | B2 | položiti | nolikt |
| J987404 | der Samurai | B2 | samuraj | samurajs |
| J523330 | stundenlang | B2 | satima | stundām ilgi |
| J312475 | das Archiv | B2 | arhiv | arhīvs |
| J769845 | wegschicken | B2 | poslati | aizsūtīt prom |
| J909549 | reinziehen | B2 | uvući | ievilkt |
| J760404 | vorsprechen | B2 | ići na audiciju | noklausīties (aktierim) |
| J305472 | der Produzent | B2 | producent | producents |
| J919107 | die Rakete | B2 | raketa | raķete |
| J380745 | benennen | B2 | imenovati | nosaukt |
| J981363 | der Knabe | B2 | sluškinja | zēns |
| J522060 | die Sirene | B2 | sirena | sirēna |
| J931595 | die Perle | B2 | biser | pērle |
| J915583 | anspannen | B2 | napeti | sasprindzināt |
| J745431 | weitermachen | B2 | nastaviti | turpināt |
| J377084 | wimmern | B2 | cviliti | vaidēt |
| J832772 | technisch | B2 | tehnički | tehnisks |
| J211389 | der Ermittler | B2 | istražitelj | izmeklētājs |
| J927386 | bestens | B2 | izvrsno | vislabāk |
| J754033 | albern | B2 | blesav | muļķīgs |
| J367239 | winzig | B2 | sićušan | sīks |
| J285430 | das Wrack | B2 | olupina | vraks |
| J510229 | unfassbar | B2 | nevjerojatan | neaptverams |
| J185670 | besorgt | B2 | zabrinut | norūpējies |
| J227291 | die Option | B2 | opcija | iespēja |
| J691677 | das Timing | B2 | tajming • laika izvēle | laika izvēle |
| J409821 | griechisch | B2 | grčki | grieķu |
| J130520 | der Chinese | B2 | Kinez | ķīnietis |
| J926627 | bedauerlich | B2 | žalostan | nožēlojams |
| J578516 | der Standort | B2 | lokacija | atrašanās vieta |
| J422309 | reingehen | B2 | ući | ieiet iekšā |
| J993408 | das Attentat | B2 | atentat | atentāts |
| J849810 | die Veranda | B2 | veranda | veranda |
| J797064 | der Krach | B2 | buka | troksnis |
| J732418 | das Tagebuch | B2 | dnevnik | dienasgrāmata |
| J941094 | der Mythos | B2 | mit | mīts |
| J806127 | aushalten | B2 | izdržati | izturēt |
| J523797 | erstellen | B2 | izraditi | izveidot |
| J441510 | hierbei | B2 | pritom | pie tam |
| J132079 | ausdenken | B2 | izmisliti | izdomāt |
| J565905 | ruinieren | B2 | upropastiti | sabojāt |
| J936780 | der Knast | B2 | zatvor | cietums |
| J894812 | der Butler | B2 | batler | sulainis |
| J291055 | die Autopsie | B2 | obdukcija | autopsija |
| J120165 | antik | B2 | antički | antīks |
| J531150 | widerstehen | B2 | odoljeti | pretoties |
| J203141 | stellvertretend | B2 | zamjenski | vietnieka |
| J871831 | die Villa | B2 | vila | villa |
| J726779 | die Schenke | B2 | krčma | krogs |
| J424022 | der Sumpf | B2 | močvara | purvs |
| J726502 | hierhin | B2 | ovamo | šurp |
| J807846 | hiervon | B2 | od ovoga | no šī |
| J912740 | der Bischof | B2 | biskup | bīskaps |
| J510946 | widerstehen | B2 | biskup | pretoties |
| J693892 | der/das Level | B2 | razina | līmenis |
| J558857 | der Knecht | B2 | sluga | kalps |
| J483893 | beschneiden | B2 | obrezati | apgriezt |
| J834732 | der Herrgott | B2 | Gospodin Bog | Dievs Kungs |
| J827668 | hegen | B2 | gajiti | lolot |
| J973799 | durchgeknallt | B2 | šašav | sajucis |
| J779726 | die Wende | B2 | preokret | pagrieziens |
| J527282 | hinrichten | B2 | pogubiti | sodīt ar nāvi |
| J995569 | der Terrorist | B2 | terorist | terorists |
| J457975 | das Pony | B2 | poni | ponijs |
| J633307 | sacht | B2 | nježno | viegli |
| J636076 | fernhalten | B2 | držati podalje | turēt pa gabalu |
| J505432 | herbringen | B2 | donijeti ovamo • atnest šurp | atnest šurp |
| J141905 | erstaunlich | B2 | ludilo | pārsteidzošs |
| J830214 | dastehen | B2 | stajati tamo | stāvēt |
| J632192 | vergeben | B2 | oprostiti | piedot |
| J515828 | infizieren | B2 | zaraziti | inficēt |
| J550460 | heikel | B2 | škakljiv | delikāts |
| J555219 | einmalig | B2 | jedinstven | vienreizējs |
| J761942 | verhungern | B2 | umrijeti od gladi | nomirt badā |
| J593615 | aktivieren | B2 | aktivirati • aktivizēt | aktivizēt |
| J272448 | der Farmer | B2 | farmer • fermeris | fermeris |
| J305475 | der/das Shuttle | B2 | šatl | maršruta transports |
| J227511 | die Heiligkeit | B2 | svetost | svētums |
| J780798 | beeindruckt | B2 | impresioniran | iespaidots |
| J898000 | der Trip | B2 | putovanje | brauciens |
| J586094 | gigantisch | B2 | golem | gigantisks |
| J448021 | derzeit | B2 | trenutačno | pašlaik |
| J524987 | weitergeben | B2 | proslijediti | nodot tālāk |
| J343318 | klarmachen | B2 | razjasniti | izskaidrot |
| J499052 | das Koma | B2 | koma | koma |
| J940082 | das Anwesen | B2 | imanje | muiža |
| J258144 | die Zigarre | B2 | cigara | cigārs |
| J670983 | der Kaiser | B2 | car | ķeizars |
| J149287 | entspannen | B2 | opustiti se | atslābināties |
| J692720 | die Vision | B2 | vizija | vīzija |
| J843400 | herbringen | B2 | donijeti ovamo | atnest šurp |
| J343667 | kontaktieren | B2 | kontaktirati | sazināties |
| J640626 | der Knall | B2 | prasak | blīkšķis |
| J977840 | fesseln | B2 | svezati | sasiet |
| J903858 | die Mission | B2 | misija | misija |
| J499618 | der Tumor | B2 | tumor | audzējs |
| J152503 | der Reiz | B2 | draž | pievilcība |
| J491655 | der Zaun | B2 | ograda | žogs |
| J292197 | zart | B2 | nježan | maigs |
| J127380 | armselig | B2 | jadan • nožēlojams | nožēlojams |
| J540569 | definitiv | B2 | definitivno | noteikti |
| J792142 | die Frequenz | B2 | frekvencija | frekvence |
| J903985 | hinkommen | B2 | stići | nokļūt |
| J264887 | krachen | B2 | tresnuti | brīkšķēt |
| J255965 | registrieren | B2 | registrirati | reģistrēt |
| J965286 | der Altar | B2 | oltar | altāris |
| J722793 | kooperieren | B2 | surađivati | sadarboties |
| J931589 | weitergehen | B2 | ići dalje | iet tālāk |
| J514798 | der Revolver | B2 | revolver | revolveris |
| J697813 | die Kreatur | B2 | stvorenje | radījums |
| J185453 | der General | B2 | general | ģenerālis |
| J105199 | vorerst | B2 | zasad | pagaidām |
| J434032 | reinlassen | B2 | pustiti unutra | ielaist |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J908427 | der Kram | B2 | starudija | krāmi |
| J823029 | der Stopp | B2 | stop | stop |
| J254256 | nochmal | B2 | još jednom | vēlreiz |
| J767239 | die Invasion | B2 | invazija | iebrukums |
| J984814 | die Wut | B2 | bijes | niknums |
| J485939 | genetisch | B2 | genetski | ģenētisks |
| J527659 | wiederkommen | B2 | vratiti se | atnākt atpakaļ |
| J309853 | das Turnier | B2 | turnir | turnīrs |
| J347074 | eiskalt | B2 | ledeno hladan | ledusauksts |
| J594692 | aufbringen | B2 | skupiti | sagādāt |
| J837025 | italienisch | B2 | talijanski | itāļu |
| J115627 | vorbeikommen | B2 | navratiti | iegriezties |
| J461330 | die Enge | B2 | tijesnost | šaurība |
| J431498 | die Mafia | B2 | mafija | mafija |
| J656814 | auftauchen | B2 | pojaviti se | parādīties |
| J650574 | hopp | B2 | hop | hop |
| J359334 | kassieren | B2 | naplatiti | iekasēt |
| J471213 | spendieren | B2 | častiti | izmaksāt |
| J150435 | selbe | B2 | isti | tas pats |
| J899154 | ergehen | B2 | proći | klāties |
| J275950 | der Kurier | B2 | kurir | kurjers |
| J769213 | zukommen | B2 | približiti se | tuvoties |
| J640432 | der Hintern | B2 | stražnjica | dibens |
| J995074 | der Hit | B2 | hit | hits |
| J511786 | das Kompliment | B2 | kompliment | kompliments |
| J184139 | erstklassig | B2 | prvoklasan | pirmklasīgs |
| J625838 | einjagen | B2 | utjerati | iedvest (bailes) |
| J656663 | durchdrehen | B2 | poludjeti | zaudēt savaldību |
| J785673 | ohnehin | B2 | ionako | tā kā tā |
| J577019 | hinweg | B2 | preko | pāri |
| J554915 | der Riese | B2 | div | milzis |
| J608095 | die Witwe | B2 | udovica | atraitne |
| J629785 | die Einsamkeit | B2 | samoća | vientulība |
| J567355 | der Spion | B2 | špijun | spiegs |
| J910853 | der Angreifer | B2 | napadač | uzbrucējs |
| J198904 | der Fluch | B2 | kletva | lāsts |
| J930369 | der Teddy | B2 | plišani medvjedić | rotaļu lācītis |
| J972447 | spanisch | B2 | španjolski | spāņu |
| J712033 | hinfahren | B2 | odvesti se tamo | aizbraukt turp |
| J167435 | das Echo | B2 | jeka | atbalss |
| J887925 | die Zauberei | B2 | čarobnjaštvo | burvestība |
| J786167 | ausflippen | B2 | poludjeti | zaudēt savaldību |
| J773795 | wegkommen | B2 | pobjeći | tikt prom |
| J399459 | runterkommen | B2 | sići | nokāpt lejā |
| J205649 | das Medium | B2 | medij | medijs |
| J593279 | zerrissen | B2 | poderan | saplēsts |
| J458797 | die Pasta | B2 | tjestenina | pasta (makaroni) |
| J196061 | das Profil | B2 | profil | profils |
| J105842 | der Charme | B2 | šarm | šarms |
| J842355 | erstaunlich | B2 | nevjerojatan | pārsteidzošs |
| J543406 | heulen | B2 | plakati | raudāt |
| J620183 | der Diener | B2 | sluga | kalps |
| J181520 | anstarren | B2 | buljiti | blenzt |
| J365086 | immerhin | B2 | vendarle | tomēr |
| J761385 | russisch | B2 | ruski | krievu |
| J126264 | das Gebiss | B2 | zubi | zobi |
| J976527 | die Perspektive | B2 | perspektiva | perspektīva |
| J326479 | der Engel | B2 | anđeo | eņģelis |
| J357058 | psychologisch | B2 | psihološki | psiholoģisks |
| J920402 | immerhin | B2 | ipak | tomēr |
| J438665 | das Klo | B2 | zahod | tualete |
| J643070 | aufsteigen | B2 | uzdići se | pacelties |
| J428877 | wiedererkennen | B2 | prepoznati | atpazīt |
| J494655 | widerfahren | B2 | dogoditi se | notikt (ar kādu) |
| J446626 | auffliegen | B2 | biti razotkriven | tikt atklātam |
| J218269 | logisch | B2 | logičan | loģisks |
| J540769 | das Ross | B2 | konj | zirgs |
| J612157 | wehren | B2 | braniti se | aizstāvēties |
| J795287 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J818119 | englisch | B2 | engleski | angļu |
| J351625 | das Biest | B2 | zvijer | zvērs |
| J727169 | eingreifen | B2 | intervenirati | iejaukties |
| J255839 | weswegen | B2 | zašto | kāpēc |
| J874528 | untergehen | B2 | potonuti | nogrimt |
| J149010 | der Boss | B2 | šef | boss |
| J591512 | christlich | B2 | kršćanski | kristīgs |
| J697861 | nee | B2 | ne | nē |
| J932110 | flehen | B2 | preklinjati | lūgties |
| J258844 | die Geisel | B2 | talac | ķīlnieks |
| J357109 | ernennen | B2 | imenovati | iecelt |
| J224786 | irgendwer | B2 | netko | kāds |
| J722049 | das Halloween | B2 | Noć vještica | Helovīns |
| J373189 | wonach | B2 | za čim | pēc kā |
| J532589 | fertigmachen | B2 | dovršiti | pabeigt |
| J292609 | ansonsten | B2 | inače | citādi |
| J965339 | die Emotion | B2 | emocija | emocija |
| J206769 | verwunden | B2 | raniti | ievainot |
| J847153 | das Motiv | B2 | motiv | motīvs |
| J937123 | das Experiment | B2 | pokus | eksperiments |
| J179627 | der Henker | B2 | krvnik | bende |
| J867861 | die Melodie | B2 | melodija | melodija |
| J508061 | das Dinner | B2 | večera | vakariņas |
| J916111 | taugen | B2 | valjati | derēt |
| J367005 | der Zwang | B2 | prisila | piespiešana |
| J279761 | der Kommunist | B2 | komunist | komunists |
| J748604 | bestens | B2 | izvrsno • vislabāk | vislabāk |
| J324304 | das Casino | B2 | kasino | kazino |
| J709305 | der Inspektor | B2 | nevinost | inspektors |
| J179250 | armselig | B2 | jadan | nožēlojams |
| J693032 | der Schwachkopf | B2 | glupan | muļķis |
| J178049 | die Mama | B2 | mama | mamma |
| J150820 | erstechen | B2 | izbosti nasmrt | nodurt |
| J639609 | vereinen | B2 | ujediniti | apvienot |
| J998150 | der Admiral | B2 | admiral | admirālis |
| J764030 | sicherstellen | B2 | osigurati | nodrošināt |
| J455211 | schwedisch | B2 | švedski | zviedru |
| J982549 | der Gouverneur | B2 | guverner | gubernators |
| J535621 | West | B2 | zapad | rietumi |
| J107499 | der Therapeut | B2 | terapeut | terapeits |
| J708605 | entfernt | B2 | udaljen | attāls |
| J853461 | schnappen | B2 | zgrabiti | sagrābt |
| J484493 | der Highway | B2 | autocesta | šoseja |
| J122622 | der Prophet | B2 | prorok | pravietis |
| J579710 | wovor | B2 | od čega | no kā |
| J974291 | ausliefern | B2 | izručiti | izdot |
| J387404 | nervig | B2 | dosadan | kaitinošs |
| J374993 | wissenschaftlich | B2 | znanstveni | zinātnisks |
| J494779 | das Outfit | B2 | odjeća | tērps |
| J323105 | der Zentimeter | B2 | centimetar | centimetrs |
| J215237 | der/das Dschungel | B2 | džungla | džungļi |
| J223961 | die Wanze | B2 | stjenica | blakts |
| J252793 | unsichtbar | B2 | nevidljiv | neredzams |
| J927301 | bewirken | B2 | prouzročiti | panākt |
| J995685 | wegwerfen | B2 | baciti | izmest |
| J404692 | der Klient | B2 | klijent | klients |
| J309671 | ermorden | B2 | ubiti | noslepkavot |
| J479399 | der Prinz | B2 | princ | princis |
| J845804 | der Liebhaber | B2 | ljubavnik | mīlētājs |
| J641393 | hinsehen | B2 | susjedstvo | paskatīties |
| J773739 | klassisch | B2 | klasičan | klasisks |
| J214341 | jedermann | B2 | svatko | ikviens |
| J149490 | freigeben | B2 | osloboditi | atbrīvot |
| J650761 | ablaufen | B2 | odvijati se | noritēt |
| J454850 | wovon | B2 | od čega | no kā |
| J387902 | das Finale | B2 | finale | fināls |
| J979327 | der/das Safe | B2 | sef | seifs |
| J565314 | woran | B2 | na što | pie kā |
| J217120 | die Allianz | B2 | savez | alianse |
| J239510 | der Schurke | B2 | zlikovac | nelietis |
| J875165 | der Abgeordneter | B2 | zastupnik | deputāts |
| J754225 | charmant | B2 | šarmantan | burvīgs |
| J274071 | der Schwachsinn | B2 | glupost | muļķības |
| J291415 | beeindrucken | B2 | impresionirati | atstāt iespaidu |
| J966418 | der Roboter | B2 | robot | robots |
| J331671 | drauf | B2 | na tome | virsū |
| J864178 | das Anzeichen | B2 | znak | pazīme |
| J198782 | andermal | B2 | drugi put | citreiz |
| J893502 | der Tempel | B2 | hram | templis |
| J826846 | der Freak | B2 | čudak | dīvainis |
| J122931 | das Monster | B2 | čudovište | briesmonis |
| J623209 | mitfahren | B2 | voziti se s | braukt līdzi |
| J183004 | offenbaren | B2 | otkriti | atklāt |
| J171429 | stattdessen | B2 | umjesto toga | tā vietā |
| J775285 | die Predigt | B2 | propovijed | sprediķis |
| J311583 | die Unschuld | B2 | nevinost | nevainība |
| J365139 | zuschlagen | B2 | udariti | iesist |
| J320300 | zehn | B2 | deset | desmit |
| J175786 | die Division | B2 | divizija | divīzija |
| J748349 | verloren | B2 | izgubljen | pazudis |
| J925379 | zusammenarbeiten | B2 | surađivati | sadarboties |
| J248989 | der Geier | B2 | sup | grifs |
| J985552 | entgehen | B2 | izmaknuti | izvairīties |
| J842234 | quasi | B2 | takoreći | tā teikt |
| J270797 | rausholen | B2 | izvući | izvilkt ārā |
| J735670 | voreilig | B2 | ishitren | pārsteidzīgs |
| J874214 | die Phase | B2 | faza | fāze |
| J748361 | mies | B2 | loš | slikts |
| J893147 | basieren | B2 | temeljiti se • balstīties | balstīties |
| J966004 | der Master | B2 | magisterij | maģistra grāds |
| J201868 | die Meile | B2 | milja | jūdze |
| J154349 | ausrasten | B2 | pobjesnjeti | zaudēt savaldību |
| J696582 | amerikanisch | B2 | američki | amerikāņu |
| J440577 | die Munition | B2 | streljivo | munīcija |
| J371112 | aua | B2 | au | ai |
| J612687 | der Flieger | B2 | zrakoplov | lidmašīna |
| J610094 | der Chauffeur | B2 | vozač | šoferis |
| J162072 | auflegen | B2 | spustiti slušalicu | nolikt klausuli |
| J171561 | staatlich | B2 | državni | valsts |
| J264453 | der Orden | B2 | odlikovanje | ordenis |
| J843266 | der/das Radar | B2 | radar | radars |
| J651879 | rammen | B2 | udariti | ietriekties |
| J523382 | das Motel | B2 | motel | motelis |
| J670967 | hilfreich | B2 | koristan | noderīgs |
| J846436 | pur | B2 | čist | tīrs |
| J589750 | der Ranger | B2 | čuvar parka | mežsargs |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J993215 | der Look | B2 | izgled | izskats |
| J304880 | psychisch | B2 | psihički | psihisks |
| J400996 | aufteilen | B2 | podijeliti | sadalīt |
| J937080 | der Zauber | B2 | čarolija | burvība |
| J306844 | abgefahren | B2 | otkačen | traks (sarunvalodā) |
| J452056 | igitt | B2 | fuj | fui |
| J363864 | der Feigling | B2 | kukavica | gļēvulis |
| J805697 | der Kater | B2 | mačak | runcis |
| J934285 | arabisch | B2 | arapski | arābu |
| J663682 | provozieren | B2 | provocirati | provocēt |
| J335983 | das Timing | B2 | tajming | laika izvēle |
| J470673 | hierbei | B2 | stvarnost | pie tam |
| J192804 | der Verlass | B2 | pouzdanost | paļaušanās |
| J564191 | ducken | B2 | sagnuti se | pieliekties |
| J266415 | anderthalb | B2 | jedan i pol | pusotra |
| J886408 | woraus | B2 | od čega • no kā | no kā |
| J377993 | das Zeug | B2 | stvari | lietas |
| J859738 | der Bursche | B2 | momak | puisis |
| J288431 | klammern | B2 | grčevito se držati | pieķerties |
| J287054 | der Dollar | B2 | dolar | dolārs |
| J401871 | einfangen | B2 | uhvatiti | noķert |
| J693398 | rauskommen | B2 | izaći | iznākt ārā |
| J414267 | fies | B2 | zločest | nejauks |
| J852488 | ahnen | B2 | slutiti | nojaust |
| J587318 | basieren | B2 | temeljiti se | balstīties |
| J936454 | die Funktion | B2 | funkcija | funkcija |
| J697988 | ausstehen | B2 | podnositi | ciest |
| J655019 | die Zivilisation | B2 | civilizacija | civilizācija |
| J370361 | hinkriegen | B2 | uspjeti | padarīt |
| J857649 | die Prinzessin | B2 | princeza | princese |
| J819087 | die Dimension | B2 | dimenzija | dimensija |
| J951092 | der Assistent | B2 | asistent | asistents |
| J378641 | heimkommen | B2 | doći kući | pārnākt mājās |
| J354585 | der Scherz | B2 | šala | joks |
| J633715 | woraus | B2 | od čega | no kā |
| J979922 | zerbrechen | B2 | razbiti se | saplīst |
| J736346 | umlegen | B2 | premjestiti | nolikt (citādi) |
| J430088 | erschaffen | B2 | stvoriti | radīt |
| J123281 | katholisch | B2 | katolički | katolisks |
| J439036 | die Schublade | B2 | ladica | atvilktne |
| J854589 | der Cent | B2 | cent | cents |
| J619547 | anstatt | B2 | umesto | tā vietā |
| J241336 | profitieren | B2 | profitirati | gūt labumu |
| J787905 | bedrohlich | B2 | prijeteći | draudīgs |
| J591330 | dran | B2 | na redu | klāt |
| J962934 | das Komitee | B2 | odbor | komiteja |
| J985942 | heutzutage | B2 | danas | mūsdienās |
| J340975 | der Wal | B2 | kit | valis |
| J302066 | der Albtraum | B2 | noćna mora | murgs |
| J379167 | der Pudel | B2 | pudl | pūdelis |
| J706139 | misstrauisch | B2 | nepovjerljiv | neuzticīgs |
| J998164 | der Sultan | B2 | sultan | sultāns |
| J595029 | erstmal | B2 | najprije | vispirms |
| J801964 | schiefgehen | B2 | poći po zlu | neizdoties |
| J774746 | wiedergutmachen | B2 | ispraviti | izlabot |
| J842827 | das Privileg | B2 | povlastica | privilēģija |
| J884919 | inspirieren | B2 | nadahnuti | iedvesmot |
| J299813 | irgendjemand | B2 | netko | kāds |
