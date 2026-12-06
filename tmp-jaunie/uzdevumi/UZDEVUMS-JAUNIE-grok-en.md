# UZDEVUMS: angļu (EN) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/en.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — ANGĻU (EN).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Pirmais burts lielais (Car, Good). Darbības vārds formā „To …” (To buy). Britu angļu leksika pieļaujama (Lorry). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J146386 | Finnland | A1 | Finland | Somija |
| J326364 | der Ehemann | A1 | Husband | vīrs |
| J919665 | geschlossen | A1 | Closed | slēgts |
| J929278 | der Geburtsort | A1 | Place of birth | dzimšanas vieta |
| J246974 | Deutschland | A1 | Germany | Vācija |
| J721037 | der Opa | A1 | Grandpa | vectētiņš |
| J624551 | die Hausaufgabe | A1 | Homework | mājasdarbs |
| J781376 | das Baby | A1 | Baby | zīdainis |
| J797236 | das Baby | A1 | Hello | zīdainis |
| J453856 | die Ehefrau | A1 | Wife | sieva |
| J670051 | der Ausgang | A1 | Exit | izeja |
| J564918 | das Einzelzimmer | A1 | Single room | vienvietīgs numurs |
| J506773 | buchstabieren | A1 | To spell | nosaukt pa burtiem |
| J349894 | die Freizeit | A1 | Free time | brīvais laiks |
| J739664 | der Arbeitsplatz | A1 | Workplace | darbavieta |
| J532177 | überweisen | A1 | To transfer | pārskaitīt |
| J829422 | danke | A1 | Thank you | paldies |
| J267322 | das Apartment | A1 | Apartment | apartaments |
| J783126 | circa | A1 | Approximately | apmēram |
| J775964 | einkaufen | A1 | To go shopping | iepirkties |
| J701082 | duschen | A1 | To take a shower | iet dušā |
| J770136 | die Disco | A1 | Disco | diskotēka |
| J417368 | woher | A1 | Where from | no kurienes |
| J587515 | möchten | A1 | Would like | vēlēties |
| J114808 | plus | A1 | Plus | plus |
| J138962 | hallo | A1 | Hello | sveiki |
| J185127 | die Papiere | A1 | Documents | dokumenti |
| J203199 | das Studium | A1 | Studies • studijas | studijas |
| J460312 | der Mexikaner | A1 | Mexican | meksikānis |
| J732760 | der Finne | A1 | Finn | soms |
| J330165 | ankreuzen | A1 | To tick | atzīmēt ar krustiņu |
| J632260 | die Fahrkarte | A1 | Ticket | braukšanas biļete |
| J452306 | abfliegen | A1 | To take off | izlidot |
| J290686 | der Vermieter | A1 | Landlord | izīrētājs |
| J529683 | das Studium | A1 | Studies | studijas |
| J683106 | das Geburtsjahr | A1 | Year of birth | dzimšanas gads |
| J345404 | mitbringen | A1 | To bring along | atnest līdzi |
| J170875 | die Finnin | A1 | Finnish woman | soma |
| J204188 | die Entschuldigung | A1 | Apology | atvainošanās |
| J332094 | wir | A1 | We | mēs |
| J926161 | die Ansage | A1 | Announcement | paziņojums |
| J224123 | der/die Erwachsene | A1 | Adult | pieaugušais |
| J169099 | das Wort | A1 | Word | vārds |
| J474989 | tschüss | A1 | Bye | atā |
| J874153 | wohin | A1 | wohin | uz kurieni |
| J887375 | zahlen | A1 | To pay | maksāt |
| J679511 | die Aussage | A1 | Statement | apgalvojums |
| J613169 | die Wohnung | A1 | Flat | dzīvoklis |
| J513574 | mitkommen | A1 | To come along | nākt līdzi |
| J196666 | der Türke | A1 | Turk | turks |
| J928132 | ausfüllen | A1 | To fill in | aizpildīt |
| J658412 | die Zeitung | A1 | Newspaper | avīze |
| J902547 | Mexiko | A1 | Mexico | Meksika |
| J207413 | das Ausland | A1 | Abroad | ārzemes |
| J637865 | der Ausflug | A1 | Excursion | ekskursija |
| J561280 | der Ausländer | A1 | Foreigner | ārzemnieks |
| J878376 | aussehen | A1 | To look | izskatīties |
| J949506 | die Oma | A1 | Grandma | vecmāmiņa |
| J837522 | der Test | A1 | Test | tests |
| J919726 | minus | A1 | Minus | mīnus |
| J994979 | duschen | A1 | To take a shower • iet dušā | iet dušā |
| J792480 | das Fahrrad | A1 | Bicycle | velosipēds |
| J709132 | das Hobby | A1 | Hobby | hobijs |
| J563012 | das Doppelzimmer | A1 | Double room | divvietīgs numurs |
| J389822 | wohin | A1 | Where to | uz kurieni |
| J917675 | das Frühjahr | A1 | Spring | pavasaris |
| J989393 | der Verkäufer | A1 | Salesman | pārdevējs |
| J332048 | wunderbar | A1 | Wonderful | brīnišķīgs |
| J550931 | man | A1 | One | (vispārīgs teikuma priekšmets) |
| J886820 | geöffnet | A1 | Open | atvērts |
| J146525 | später | A1 | Later | vēlāk |
| J988393 | die Woche | A1 | Week | nedēļa |
| J694096 | kriegen | A1 | To get | dabūt |
| J829942 | daneben | A1 | Next to it | blakus |
| J592426 | der/die Deutsche | A1 | German | vācietis |
| J258087 | der Familienname | A1 | Surname | uzvārds |
| J426445 | das Praktikum | A1 | Internship | prakse |
| J642052 | die Durchsage | A1 | Announcement | paziņojums pa skaļruni |
| J280292 | der Hausmann | A1 | Househusband | mājsaimnieks |
| J393738 | wohnen | A1 | To live | dzīvot |
| J130834 | die Auskunft | A1 | Information | uzziņa |
| J442386 | ausmachen | A1 | To switch off | izslēgt |
| J866584 | die Praxis | A1 | Doctor's surgery | ārsta prakse |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J562796 | blöd | A2 | Stupid | stulbs |
| J164117 | diskutieren | A2 | To discuss | diskutēt |
| J256358 | das Schlafzimmer | A2 | Bedroom | guļamistaba |
| J524633 | der Name | A2 | Name | vārds (personas) |
| J404006 | der Techniker | A2 | Technician | tehniķis |
| J965376 | schweizerisch | A2 | Swiss | šveiciešu |
| J493306 | Europa | A2 | Europe | Eiropa |
| J372729 | der Angestellter | A2 | Employee | darbinieks |
| J379013 | kontrollieren | A2 | To check | pārbaudīt |
| J472707 | das Poster | A2 | Poster | plakāts |
| J277441 | vorn | A2 | In front | priekšā |
| J761964 | die Zahl | A2 | Number | skaitlis |
| J326514 | das Konzert | A2 | Konzert | koncerts |
| J572556 | witzig | A2 | Witty | asprātīgs |
| J540006 | die Süßigkeiten | A2 | Sweets | saldumi |
| J856481 | sportlich | A2 | Sporty | sportisks |
| J869724 | der/das Blog | A2 | Blog | blogs |
| J840963 | der Winter | A2 | Winter | ziema |
| J397591 | aufregend | A2 | Exciting | aizraujošs |
| J668224 | der Handwerker | A2 | Craftsman | amatnieks |
| J667881 | nächste | A2 | Next | nākamais |
| J395267 | wirklich | A2 | Really | tiešām |
| J832495 | das Festival | A2 | Festival | festivāls |
| J355122 | das Projekt | A2 | Project | projekts |
| J585995 | wenigstens | A2 | At least | vismaz |
| J838011 | Luxemburg | A2 | Luxembourg | Luksemburga |
| J695116 | das Stockwerk | A2 | Floor | stāvs |
| J610540 | der Workshop | A2 | Workshop | darbnīca |
| J463359 | wünschen | A2 | To wish | vēlēt |
| J807984 | zeigen | A2 | To show | rādīt |
| J168841 | das Tablet | A2 | Tablet | planšetdators |
| J666850 | die Verspätung | A2 | Delay | kavēšanās |
| J443981 | sympathisch | A2 | Likeable | simpātisks |
| J777448 | das Team | A2 | Team | komanda |
| J227970 | die Suppe | A2 | Soup | zupa |
| J819385 | außer | A2 | Except | izņemot |
| J477238 | der Arbeitstag | A2 | Working day | darbdiena |
| J262373 | der Krimi | A2 | Crime thriller | detektīvfilma |
| J112791 | der Zettel | A2 | Note | zīmīte |
| J390905 | die Reinigung | A2 | Dry cleaner's | ķīmiskā tīrītava |
| J504638 | das Taschengeld | A2 | Pocket money | kabatas nauda |
| J963824 | das Rezept | A2 | Recipe | recepte |
| J113065 | hoffentlich | A2 | Hopefully | cerams |
| J241903 | komisch | A2 | Strange | dīvains |
| J158961 | die Fundsachen | A2 | Lost property | atrastās mantas |
| J257533 | typisch | A2 | Typical | tipisks |
| J117226 | surfen | A2 | To surf | sērfot |
| J752726 | der/das Link | A2 | Link | saite |
| J214902 | freitags | A2 | On Fridays | piektdienās |
| J618921 | der Hamburger | A2 | Hamburger • hamburgers | hamburgers |
| J906811 | der Witz | A2 | Joke | joks |
| J846864 | der Polizist | A2 | Police officer | policists |
| J430983 | Österreich | A2 | Austria | Austrija |
| J119307 | die Kenntnisse | A2 | Knowledge | zināšanas |
| J995492 | planen | A2 | To plan | plānot |
| J959858 | stressig | A2 | Stressful | saspringts |
| J940253 | der Fahrplan | A2 | Timetable | kustības saraksts |
| J758614 | der Club | A2 | Club | klubs |
| J923361 | die Wolke | A2 | Cloud | mākonis |
| J337052 | die Baustelle | A2 | Construction site | būvlaukums |
| J165634 | montags | A2 | On Mondays | pirmdienās |
| J836834 | die Ahnung | A2 | Notion | nojauta |
| J260166 | das Zentrum | A2 | Centre | centrs |
| J381503 | das Produkt | A2 | Product | produkts |
| J804385 | das Zelt | A2 | Tent | telts |
| J835919 | ausgehen | A2 | To go out | iziet (izklaidēties) |
| J915751 | preiswert | A2 | Inexpensive | izdevīgs |
| J526728 | die Nudel | A2 | Noodle | nūdele |
| J767347 | die Gabel | A2 | Fork | dakša |
| J927631 | beenden | A2 | To finish | pabeigt |
| J692329 | dienstags | A2 | On Tuesdays | otrdienās |
| J333893 | die Ermäßigung | A2 | Discount | atlaide |
| J764309 | renovieren | A2 | To renovate | remontēt |
| J481962 | die Ampel | A2 | Traffic light | luksofors |
| J707512 | der Tipp | A2 | Tip | padoms |
| J919065 | ausgeben | A2 | To spend | tērēt |
| J164826 | der Supermarkt | A2 | Supermarket | lielveikals |
| J872757 | der Zahn | A2 | Tooth | zobs |
| J865282 | chatten | A2 | To chat | čatot |
| J387070 | vorher | A2 | Before | iepriekš |
| J482128 | der Babysitter | A2 | Babysitter | aukle |
| J277350 | der/das Laptop | A2 | Laptop | klēpjdators |
| J326948 | der Mechaniker | A2 | Mechanic | mehāniķis |
| J352872 | der Ehepartner | A2 | Spouse | laulātais draugs |
| J783352 | der Motorroller | A2 | Scooter | motorollers |
| J558456 | super | A2 | Great | lielisks |
| J729142 | das Quiz | A2 | Quiz | viktorīna |
| J467315 | luxemburgisch | A2 | Luxembourgish | luksemburgiešu |
| J771703 | die Wurst | A2 | Sausage | desa |
| J334020 | luxemburgisch | A2 | Sporty | luksemburgiešu |
| J594240 | beantworten | A2 | To answer | atbildēt |
| J256797 | die Geldbörse | A2 | Purse | maks |
| J605974 | der Arbeitstag | A2 | Radio | darbdiena |
| J878694 | der Star | A2 | Star | zvaigzne |
| J296805 | der Angestellter | A2 | Blog | darbinieks |
| J195063 | viermal | A2 | Four times | četras reizes |
| J998140 | die Zeitschrift | A2 | Magazine | žurnāls |
| J641610 | der Schweizer | A2 | Swiss | šveicietis |
| J822120 | raus | A2 | Out | ārā |
| J589652 | der Auszubildender | A2 | Apprentice | māceklis |
| J472451 | fotografieren | A2 | To photograph | fotografēt |
| J217086 | buchen | A2 | Book | rezervēt |
| J257704 | der Krankenpfleger | A2 | Male nurse | medbrālis |
| J207860 | die Ausbildung | A2 | Training | izglītība |
| J233351 | der Stadtplan | A2 | City map | pilsētas plāns |
| J829136 | der Hamburger | A2 | Hamburger | hamburgers |
| J235167 | das Quiz | A2 | Quiz • viktorīna | viktorīna |
| J463197 | der Sportplatz | A2 | Sports ground | sporta laukums |
| J693940 | das Wohnzimmer | A2 | Living room | dzīvojamā istaba |
| J176520 | österreichisch | A2 | Austrian | austriešu |
| J175900 | das Radio | A2 | Radio | radio |
| J719168 | auspacken | A2 | To unpack | izsaiņot |
| J559868 | der Österreicher | A2 | Austrian | austrietis |
| J233168 | als | A2 | As | kā |
| J364277 | mittwochs | A2 | On Wednesdays | trešdienās |
| J692020 | romantisch | A2 | Romantic | romantisks |
| J791630 | online | A2 | Online | tiešsaistē |
| J999024 | der Rundgang | A2 | Tour | apskates gājiens |
| J526252 | der Luxemburger | A2 | Luxembourger | luksemburgietis |
| J563039 | der Umzug | A2 | Move | pārcelšanās |
| J301155 | leidtun | A2 | To be sorry | būt žēl |
| J460455 | donnerstags | A2 | On Thursdays | ceturtdienās |
| J413827 | der Wunsch | A2 | Wish | vēlēšanās |
| J321213 | das Konzert | A2 | Concert | koncerts |
| J236657 | nebenan | A2 | Next door | blakus |
| J130378 | der Fotoapparat | A2 | Camera | fotoaparāts |
| J100399 | ausruhen | A2 | To rest | atpūsties |
| J595913 | fantastisch | A2 | Fantastic | fantastisks |
| J519889 | sonntags | A2 | On Sundays | svētdienās |
| J298304 | samstags | A2 | On Saturdays | sestdienās |
| J814886 | die Grippe | A2 | Flu | gripa |
| J327782 | basteln | A2 | To do crafts | meistarot |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J993757 | speziell | B1 | Special | īpašs |
| J822963 | reduzieren | B1 | To reduce | samazināt |
| J153404 | die Methode | B1 | Method | metode |
| J118065 | gewöhnt | B1 | Used to | pieradis |
| J443800 | der Protest | B1 | Protest | protests |
| J322215 | der Krankenwagen | B1 | Ambulance | ātrā palīdzība |
| J336982 | der Bikini | B1 | Bikini | bikini |
| J907718 | das Hühnchen | B1 | Chicken | cālis |
| J145377 | die Forschung | B1 | Forschung | pētniecība |
| J551533 | die Wissenschaft | B1 | Science | zinātne |
| J363151 | farbig | B1 | Colourful | krāsains |
| J259341 | die Begründung | B1 | Justification | pamatojums |
| J254956 | mittags | B1 | At midday | pusdienlaikā |
| J472717 | die Show | B1 | Show | šovs |
| J545819 | die Müllabfuhr | B1 | Refuse collection | atkritumu izvešana |
| J384955 | konservativ | B1 | Conservative | konservatīvs |
| J323157 | der/das Plastik | B1 | Plastic | plastmasa |
| J177028 | die Umfrage | B1 | Survey | aptauja |
| J857735 | dekorieren | B1 | To decorate | dekorēt |
| J746103 | die Reservierung | B1 | Reservation | rezervācija |
| J257699 | wiederholt | B1 | Repeatedly | atkārtoti |
| J436410 | die Zustimmung | B1 | Consent | piekrišana |
| J486963 | vorhin | B1 | Just now | nupat |
| J249818 | soviel | B1 | As far as | cik |
| J345160 | das Steak | B1 | Steak | steiks |
| J553896 | der Swimmingpool | B1 | Swimming pool | peldbaseins |
| J611290 | der Manager | B1 | Manager | menedžeris |
| J366495 | die Kommunikation | B1 | Communication | saziņa |
| J672376 | schminken | B1 | To put on make-up | grimēties |
| J687455 | das Tennis | B1 | Tennis | teniss |
| J141051 | anschließen | B1 | To connect | pieslēgt |
| J564434 | der Profisportler | B1 | Professional athlete | profesionāls sportists |
| J848670 | die Mittelschule | B1 | Ambulance | vidusskola |
| J424193 | regional | B1 | Regional | reģionāls |
| J144230 | auseinander | B1 | Apart | šķirti |
| J304430 | der Moderator | B1 | Dustbin | vadītājs (raidījuma) |
| J600177 | der Beleg | B1 | Receipt | čeks |
| J452441 | ukrainisch | B1 | Ukrainian | ukraiņu |
| J455699 | der Lerner | B1 | Learner | apguvējs |
| J554844 | das Zeichen | B1 | Sign | zīme |
| J436902 | die Mobilität | B1 | Mobility | mobilitāte |
| J785446 | die Veranstaltung | B1 | Veranstaltung | pasākums |
| J587781 | der Unternehmer | B1 | Entrepreneur | uzņēmējs |
| J121117 | die Entscheidung | B1 | Decision | lēmums |
| J505287 | die Plattform | B1 | Platform | platforma |
| J281800 | die Zweitsprache | B1 | Second language | otrā valoda |
| J819204 | wütend | B1 | Furious | nikns |
| J445168 | die Halbpension | B1 | Half board | pusiepansija |
| J730377 | die Akademie | B1 | Academy | akadēmija |
| J650499 | zelten | B1 | To camp | dzīvot teltī |
| J728165 | salzig | B1 | Salty | sāļš |
| J682554 | die Mahnung | B1 | Reminder | atgādinājums (par parādu) |
| J845186 | die Uniform | B1 | Uniform | uniforma |
| J392165 | präsentieren | B1 | To present | prezentēt |
| J938299 | Schweiz | B1 | Switzerland | Šveice |
| J559539 | die Tastatur | B1 | Keyboard | tastatūra |
| J667946 | zukünftig | B1 | Future | nākotnes |
| J316963 | die Technologie | B1 | Technology | tehnoloģija |
| J151377 | die Zutaten | B1 | Ingredients | sastāvdaļas |
| J707818 | statistisch | B1 | Statistical | statistisks |
| J538558 | das Souvenir | B1 | Souvenir | suvenīrs |
| J466094 | die Couch | B1 | Couch | dīvāns |
| J852500 | das Taschentuch | B1 | Handkerchief | kabatlakats |
| J674560 | das Sandwich | B1 | Sandwich | sviestmaize |
| J626804 | einschließlich | B1 | Including | ieskaitot |
| J980016 | zuordnen | B1 | To match | piekārtot |
| J618887 | sodass | B1 | Toothbrush | tā ka |
| J876226 | fällig | B1 | Due | maksājams |
| J639964 | die Distanz | B1 | Distance | attālums |
| J218926 | feucht | B1 | Damp | mitrs |
| J541798 | die Rufnummer | B1 | Phone number | tālruņa numurs |
| J881454 | der Rechner | B1 | Computer | dators |
| J800055 | die Forschung | B1 | Research | pētniecība |
| J116495 | lila | B1 | Purple | violets |
| J635783 | der Notruf | B1 | Emergency call | ārkārtas izsaukums |
| J275951 | das Trinkgeld | B1 | Tip | dzeramnauda |
| J392541 | die Therapie | B1 | Therapy | terapija |
| J578451 | die Biologie | B1 | Biology | bioloģija |
| J339765 | Wunder | B1 | Miracle | brīnums |
| J586760 | die Mahnung | B1 | Apart | atgādinājums (par parādu) |
| J905838 | die Wiederholung | B1 | Repetition | atkārtojums |
| J179228 | unheimlich | B1 | Creepy | baismīgs |
| J692543 | der Betreuer | B1 | Carer | aprūpētājs |
| J810430 | die Sauce | B1 | Sauce | mērce |
| J458379 | der Lerner | B1 | Lerner | apguvējs |
| J973049 | ernsthaft | B1 | Serious | nopietns |
| J302287 | der Hausmeister | B1 | Caretaker | apsaimniekotājs |
| J395831 | der Akku | B1 | Rechargeable battery | akumulators |
| J919795 | der Umtausch | B1 | Exchange | apmaiņa |
| J461454 | das Abonnement | B1 | Subscription | abonements |
| J646816 | mailen | B1 | To email | sūtīt e-pastu |
| J945724 | tippen | B1 | To type | rakstīt (uz tastatūras) |
| J516800 | die Teilzeit | B1 | Part-time | nepilna slodze |
| J838614 | die Unterhaltung | B1 | Conversation | saruna |
| J611618 | türkisch | B1 | Turkish | turku |
| J250263 | die Mathe | B1 | Maths | matemātika |
| J964779 | städtisch | B1 | Municipal | pilsētas |
| J777541 | nirgendwo | B1 | Nowhere | nekur |
| J913389 | wohl | B1 | Commercial | laikam |
| J377633 | vorhaben | B1 | To intend | plānot |
| J160298 | die Ausfahrt | B1 | Exit | izbrauktuve |
| J193032 | die Fachfrau | B1 | Specialist | speciāliste |
| J911250 | die Überraschung | B1 | Surprise | pārsteigums |
| J358132 | ängstlich | B1 | Fearful | bailīgs |
| J410482 | die Betriebsrätin | B1 | Works council member | uzņēmuma padomes locekle |
| J827529 | aufschreiben | B1 | To write down | pierakstīt |
| J125627 | der Ketschup | B1 | Ketchup | kečups |
| J281824 | siezen | B1 | To address formally | uzrunāt ar „Sie” |
| J390013 | ansprechen | B1 | Current account | uzrunāt |
| J244264 | das Alphabet | B1 | Alphabet | alfabēts |
| J579930 | der Pfleger | B1 | Carer | kopējs |
| J945801 | die Arbeitsstelle | B1 | Job | darbavieta |
| J757147 | die Planung | B1 | Planning | plānošana |
| J812379 | gucken | B1 | To look | skatīties |
| J590991 | die Türkei | B1 | Turkey | Turcija |
| J665389 | pauschal | B1 | Overall | kopumā |
| J662677 | der Radfahrer | B1 | Cyclist | velosipēdists |
| J642114 | Ostsee | B1 | Baltic Sea | Baltijas jūra |
| J720861 | der Alltag | B1 | Everyday life | ikdiena |
| J408636 | vorne | B1 | At the front | priekšā |
| J969690 | die Vermietung | B1 | Renting out | izīrēšana |
| J547937 | der Transport | B1 | Transport | transports |
| J885199 | die Unterlagen | B1 | Documents | dokumenti |
| J197602 | der Intensivkurs | B1 | Intensive course | intensīvais kurss |
| J275550 | der Respekt | B1 | Respect | cieņa |
| J314250 | das Tram | B1 | Tram | tramvajs |
| J564956 | der Minister | B1 | Minister | ministrs |
| J374273 | das Studio | B1 | Studio | studija |
| J710078 | maximal | B1 | At most | maksimāli |
| J835086 | ausrichten | B1 | To pass on | nodot (ziņu) |
| J831827 | traditionell | B1 | Traditional | tradicionāls |
| J780917 | der Faktor | B1 | Factor | faktors |
| J547652 | sinnvoll | B1 | Meaningful | jēgpilns |
| J468033 | der Einbrecher | B1 | Burglar | kramplauzis |
| J725920 | Daten | B1 | Data | dati |
| J504297 | der Anbieter | B1 | Provider | pakalpojumu sniedzējs |
| J906279 | normalerweise | B1 | Normally | parasti |
| J526483 | passiv | B1 | Passive | pasīvs |
| J967046 | öfter | B1 | More often | biežāk |
| J294356 | das Prost | B1 | Cheers | prieka! |
| J473254 | ausschließen | B1 | To rule out | izslēgt |
| J942150 | begeistert | B1 | Enthusiastic | sajūsmināts |
| J499812 | außen | B1 | Outside | ārpusē |
| J769388 | die Diskothek | B1 | Discotheque | diskotēka |
| J567768 | die Jugendherberge | B1 | Youth hostel | jauniešu viesnīca |
| J680334 | der Umweltschutz | B1 | Environmental protection | vides aizsardzība |
| J559074 | spätestens | B1 | At the latest | vēlākais |
| J144548 | der Strafzettel | B1 | Parking ticket | soda kvīts |
| J554900 | das Mobiltelefon | B1 | Mobile phone | mobilais tālrunis |
| J489301 | unterschiedlich | B1 | Different | atšķirīgs |
| J579475 | zuständig | B1 | Responsible | atbildīgs |
| J791897 | die Infektion | B1 | Infection | infekcija |
| J364226 | der Song | B1 | Song | dziesma |
| J737527 | ausdrucken | B1 | To print out | izdrukāt |
| J514343 | feststehen | B1 | To be certain | būt noteiktam |
| J896557 | Reform | B1 | Reform | reforma |
| J267978 | voraussichtlich | B1 | Expected | paredzams |
| J133731 | der Moderator | B1 | Presenter | vadītājs (raidījuma) |
| J173404 | zurechtkommen | B1 | To cope | tikt galā |
| J692437 | das Zertifikat | B1 | Certificate | sertifikāts |
| J159308 | die Übernachtung | B1 | Overnight stay | nakšņošana |
| J294896 | der Elefant | B1 | Future | zilonis |
| J777879 | worum | B1 | What about | par ko |
| J187445 | der Elefant | B1 | Elephant | zilonis |
| J558241 | das Lexikon | B1 | Encyclopedia | enciklopēdija |
| J745555 | die Technologie | B1 | Exception | tehnoloģija |
| J471010 | tagsüber | B1 | During the day | dienā |
| J331414 | hinweisen | B1 | To point out | norādīt |
| J704350 | der Anrufbeantworter | B1 | Answering machine | automātiskais atbildētājs |
| J816442 | die Steckdose | B1 | Socket | kontaktligzda |
| J908829 | das Müsli | B1 | Muesli | musli |
| J569568 | bloggen | B1 | To blog • rakstīt blogu | rakstīt blogu |
| J829575 | live | B1 | Live | tiešraidē |
| J929814 | die Reklame | B1 | Advertising | reklāma |
| J869904 | der Tourismus | B1 | Tourism | tūrisms |
| J731227 | der Kontinent | B1 | Continent | kontinents |
| J457894 | digital | B1 | Digital | digitāls |
| J494933 | das Girokonto | B1 | Girokonto | norēķinu konts |
| J736698 | der Einbruch | B1 | Burglary | ielaušanās |
| J337472 | die Mülltonne | B1 | Dustbin | atkritumu konteiners |
| J318147 | vermissen | B1 | To miss | ilgoties |
| J903904 | das Amt | B1 | Office | iestāde |
| J738949 | der Metzger | B1 | Butcher | miesnieks |
| J666279 | der Übersetzer | B1 | Translator | tulkotājs |
| J730603 | die Fortbildung | B1 | Further training | kvalifikācijas celšana |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J996991 | das Kraftfahrzeug | B1 | Motor vehicle | mehāniskais transportlīdzeklis |
| J864580 | die Betriebsrätin | B1 | Betriebsrätin | uzņēmuma padomes locekle |
| J593451 | taub | B1 | Deaf | kurls |
| J364448 | der Verbrecher | B1 | Criminal | noziedznieks |
| J588271 | die City | B1 | City centre | pilsētas centrs |
| J933194 | ausreichen | B1 | To be enough | pietikt |
| J271928 | waagerecht | B1 | Horizontal | horizontāls |
| J641963 | viertens | B1 | Fourthly | ceturtkārt |
| J836498 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J624591 | verschmutzen | B1 | To pollute | piesārņot |
| J471348 | die Vollzeit | B1 | Full-time | pilna slodze |
| J160749 | der Bürgermeister | B1 | Mayor | mērs |
| J206431 | die Integration | B1 | Integration | integrācija |
| J129121 | der Spot | B1 | Commercial | reklāmas klips |
| J565246 | zentral | B1 | Central | centrāls |
| J788009 | garantieren | B1 | To guarantee | garantēt |
| J671280 | umso | B1 | All the more | jo |
| J468790 | worüber | B1 | What about | par ko |
| J738091 | die Rückmeldung | B1 | Feedback | atgriezeniskā saite |
| J511099 | die Statistik | B1 | Statistics | statistika |
| J221707 | ausfallen | B1 | To be cancelled | nenotikt |
| J124720 | Medien | B1 | Media | plašsaziņas līdzekļi |
| J908700 | alternativ | B1 | Alternative | alternatīvs |
| J569083 | runterwerfen | B1 | To throw down | nomest lejā |
| J778986 | kopieren | B1 | Qualification | kopēt |
| J521767 | das Mountainbike | B1 | Mountain bike | kalnu velosipēds |
| J977374 | hinterher | B1 | Afterwards | pēc tam |
| J206888 | staubsaugen | B1 | To vacuum | sūkt putekļus |
| J345843 | der Friede | B1 | Peace | miers |
| J345832 | interkulturell | B1 | Intercultural | starpkultūru |
| J512228 | betreuen | B1 | To look after | aprūpēt |
| J716196 | der/die Tote | B1 | Dead person | mirušais |
| J820468 | abheben | B1 | To withdraw | izņemt (naudu) |
| J353578 | spüren | B1 | To feel | sajust |
| J972962 | das Erlebnis | B1 | Experience | piedzīvojums |
| J338352 | die Bedienungsanleitung | B1 | Operating instructions | lietošanas instrukcija |
| J144118 | das Netzwerk | B1 | Network | tīkls |
| J982390 | dauernd | B1 | Constantly | nepārtraukti |
| J774568 | der Antwortbogen | B1 | Answer sheet | atbilžu lapa |
| J474845 | das Dessert | B1 | Dessert | deserts |
| J423797 | die Anwältin | B1 | Lawyer | advokāte |
| J858425 | Tierpark | B1 | Zoo | zooloģiskais dārzs |
| J905981 | der/das Terminal | B1 | Terminal | terminālis |
| J297240 | die Zahnbürste | B1 | Toothbrush | zobu birste |
| J521349 | der Wohnsitz | B1 | Registered address | dzīvesvieta (deklarētā) |
| J281132 | die Zeichnung | B1 | Drawing | zīmējums |
| J768577 | konsumieren | B1 | To consume | patērēt |
| J220663 | erkältet | B1 | Have a cold | saaukstējies |
| J536476 | abwaschen | B1 | To wash up | mazgāt traukus |
| J826836 | tanken | B1 | To refuel | uzpildīt degvielu |
| J878030 | zahlreich | B1 | Numerous | daudzi |
| J375767 | die Mittelschule | B1 | Secondary school | vidusskola |
| J411743 | geschieden | B1 | Divorced | šķīries |
| J518300 | abbiegen | B1 | To turn | nogriezties |
| J433963 | die Förderung | B1 | Support | atbalsts |
| J721265 | die Veranstaltung | B1 | Event | pasākums |
| J149477 | der Nationalfeiertag | B1 | National holiday | valsts svētki |
| J800634 | die Präsentation | B1 | Presentation | prezentācija |
| J606358 | die Entlassung | B1 | Smartphone | atlaišana |
| J107929 | der Anspruch | B1 | Claim | prasība |
| J310107 | inklusive | B1 | Including | ieskaitot |
| J815951 | zusätzlich | B1 | Additional | papildu |
| J980342 | die Entlassung | B1 | Dismissal | atlaišana |
| J902364 | das Wörterbuch | B1 | Dictionary | vārdnīca |
| J766957 | das Abo | B1 | Subscription | abonements |
| J244433 | die Fitness | B1 | Fitness | fitness |
| J773931 | der Praktikant | B1 | Intern | praktikants |
| J434566 | verpflegen | B1 | To feed | ēdināt |
| J872171 | zerstören | B1 | To destroy | iznīcināt |
| J989752 | normalerweise | B1 | To decorate | parasti |
| J177804 | die Wolle | B1 | Wool | vilna |
| J267357 | vergnügt | B1 | Cheerful | jautrs |
| J789709 | die Erhöhung | B1 | Increase | paaugstinājums |
| J308696 | das Verkehrszeichen | B1 | Traffic sign | ceļa zīme |
| J639452 | der Schreck | B1 | Fright | izbīlis |
| J130781 | installieren | B1 | To install | instalēt |
| J921237 | absolut | B1 | Absolutely • absolūti | absolūti |
| J296395 | der Wissenschaftler | B1 | Scientist | zinātnieks |
| J452791 | zusagen | B1 | To agree | piekrist |
| J971559 | voneinander | B1 | From each other | vienam no otra |
| J859910 | die Bestätigung | B1 | Confirmation | apstiprinājums |
| J343476 | die Fantasie | B1 | Imagination | fantāzija |
| J255450 | der Steward | B1 | Steward | stjuarts |
| J730234 | virtuell | B1 | Virtual | virtuāls |
| J543629 | die Zeugin | B1 | Witness | lieciniece |
| J605293 | die Zange | B1 | Pliers | knaibles |
| J963519 | die Gitarre | B1 | Guitar | ģitāra |
| J353274 | ausländisch | B1 | Foreign | ārzemju |
| J234398 | der Rabatt | B1 | Discount | atlaide |
| J617321 | das Haustier | B1 | Pet | mājdzīvnieks |
| J623662 | die DVD | B1 | DVD | DVD |
| J749770 | jeweils | B1 | Each time | katrreiz |
| J280876 | die Konkurrenz | B1 | Competition | konkurence |
| J807675 | die Ausnahme | B1 | Exception | izņēmums |
| J543852 | wohl | B1 | Probably | laikam |
| J762683 | wahnsinnig | B1 | Crazy | traks |
| J933772 | die Überzeugung | B1 | Conviction | pārliecība |
| J541523 | die Ausgabe | B1 | Edition | izdevums |
| J522404 | die Zahlung | B1 | Payment | maksājums |
| J660704 | der Killer | B1 | Killer | slepkava |
| J390437 | der Knödel | B1 | Dumpling | klimpa |
| J396299 | das Kennzeichen | B1 | Number plate | numura zīme |
| J910942 | der Abfalleimer | B1 | Waste bin | atkritumu tvertne |
| J443558 | der Pinguin | B1 | Penguin | pingvīns |
| J319704 | gleichfalls | B1 | Likewise | tāpat arī jums |
| J868929 | das Smartphone | B1 | Smartphone | viedtālrunis |
| J227477 | das Waschmittel | B1 | Detergent | mazgāšanas līdzeklis |
| J478358 | die Überweisung | B1 | Bank transfer | pārskaitījums |
| J953946 | der Kopierer | B1 | Photocopier | kopētājs |
| J779703 | der Bauernhof | B1 | Farm | lauku sēta |
| J976006 | die Qualifikation | B1 | Qualification | kvalifikācija |
| J442062 | der Geldautomat | B1 | Cash machine | bankomāts |
| J662617 | der Azubi | B1 | Trainee | māceklis |
| J411722 | der Zeuge | B1 | Witness | liecinieks |
| J961173 | operieren | B1 | To operate | operēt |
| J283315 | der Ausdruck | B1 | Expression | izteiciens |
| J334443 | der Ingenieur | B1 | Engineer | inženieris |
| J165077 | entsorgen | B1 | To dispose of | utilizēt |
| J501928 | stilistisch | B1 | Stylistic | stilistisks |
| J637009 | der Architekt | B1 | Architect | arhitekts |
| J274838 | das Golf | B1 | Golf | golfs |
| J657288 | die Broschüre | B1 | Brochure | brošūra |
| J329678 | die Personalien | B1 | Personal details | personas dati |
| J939799 | ansprechen | B1 | To address | uzrunāt |
| J214718 | der Wohnort | B1 | Place of residence | dzīvesvieta |
| J448403 | der Snack | B1 | Snack | uzkoda |
| J318108 | ausreichend | B1 | Sufficient | pietiekams |
| J366808 | die Recherche | B1 | Research | izpēte |
| J830343 | okay | B1 | Okay | labi |
| J120407 | flexibel | B1 | Flexible | elastīgs |
| J466424 | der/die Kranke | B1 | Patient | slimnieks |
| J881876 | der Lift | B1 | Lift | lifts |
| J613461 | kaputtmachen | B1 | To break | salauzt |
| J579847 | das Girokonto | B1 | Current account | norēķinu konts |
| J950209 | die Klassenarbeit | B1 | Class test | kontroldarbs |
| J401033 | strafbar | B1 | Punishable | sodāms |
| J402211 | das Mineralwasser | B1 | Mineral water | minerālūdens |
| J830801 | befriedigend | B1 | Satisfactory | apmierinošs |
| J172138 | irgendwann | B1 | Sometime | kādreiz |
| J711958 | der Laster | B1 | Lorry | kravas automašīna |
| J650418 | violett | B1 | Violet | violets |
| J674877 | neulich | B1 | Recently | nesen |
| J952273 | chic | B1 | Chic | elegants |
| J981197 | die Metropole | B1 | Metropolis | metropole |
| J261625 | die Milliarde | B1 | Billion | miljards |
| J497483 | der Kloß | B1 | Dumpling | klimpa |
| J279339 | Ukraine | B1 | Ukraine | Ukraina |
| J568704 | abmachen | B1 | To agree | vienoties |
| J198964 | anerkennen | B1 | To recognise | atzīt |
| J343615 | die Zeile | B1 | Line | rinda |
| J884130 | nützen | B1 | To be of use | noderēt |
| J552741 | die Software | B1 | Software | programmatūra |
| J724551 | die Migration | B1 | Migration | migrācija |
| J415546 | verliebt | B1 | In love | iemīlējies |
| J109321 | der Bundespräsident | B1 | Federal President | federālais prezidents |
| J524677 | der Einfall | B1 | Idea | ideja |
| J323940 | die Vermittlung | B1 | Mediation | starpniecība |
| J706231 | cool | B1 | Cool | forši |
| J719489 | die Kindertagesstätte | B1 | Day nursery | bērnudārzs |
| J844386 | das Suchtmittel | B1 | Addictive substance | atkarību izraisoša viela |
| J739402 | der Trend | B1 | Trend | tendence |
| J170907 | ausschließlich | B1 | Exclusively | tikai |
| J404330 | die Besprechung | B1 | Meeting | apspriede |
| J448975 | selber | B1 | Oneself | pats |
| J953922 | hochladen | B1 | To upload | augšupielādēt |
| J274761 | die Einzahlung | B1 | Deposit | iemaksa |
| J835281 | das Modul | B1 | Module | modulis |
| J858193 | die Struktur | B1 | Structure | struktūra |
| J703410 | korrigieren | B1 | To correct | labot |
| J275812 | vormittags | B1 | In the morning | priekšpusdienā |
| J251834 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J224504 | die Theorie | B1 | Theory | teorija |
| J223062 | theoretisch | B1 | Theoretical | teorētisks |
| J481813 | zumindest | B1 | At least | vismaz |
| J153663 | rechtlich | B1 | Legal | juridisks |
| J408132 | anzeigen | B1 | To report | ziņot (policijai) |
| J246092 | die Betreuung | B1 | Care | aprūpe |
| J760020 | die Lehrstelle | B1 | Apprenticeship | mācekļa vieta |
| J300703 | einzahlen | B1 | To pay in | iemaksāt |
| J462046 | die DVD | B1 | Responsible | DVD |
| J142753 | anschaffen | B1 | To acquire | iegādāties |
| J451301 | beantragen | B1 | To apply for | pieprasīt |
| J654593 | die Kneipe | B1 | Pub | krogs |
| J467700 | die Wirkung | B1 | Effect | iedarbība |
| J530557 | spazieren | B1 | To stroll | pastaigāties |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J291824 | rauf | B1 | Up | augšā |
| J789847 | die Badewanne | B1 | Bathtub | vanna |
| J584884 | zählen | B1 | To count | skaitīt |
| J357456 | der Kontinent | B1 | Kontinent | kontinents |
| J463117 | jederzeit | B1 | At any time | jebkurā laikā |
| J181107 | der Mieter | B1 | Tenant | īrnieks |
| J161228 | die Reportage | B1 | Report | reportāža |
| J375414 | das Cola | B1 | Cola | kola |
| J608316 | die Realität | B1 | Reality | realitāte |
| J765437 | die Nachhilfe | B1 | Private tutoring | privātstundas |
| J191647 | die Berufsschule | B1 | Vocational school | arodskola |
| J897341 | die Versichertenkarte | B1 | Health insurance card | apdrošināšanas karte |
| J979167 | abwärts | B1 | Downwards | lejup |
| J463612 | der Profi | B1 | Professional | profesionālis |
| J536159 | Tierpark | B1 | Minimal | zooloģiskais dārzs |
| J667837 | die Enttäuschung | B1 | Disappointment | vilšanās |
| J109165 | fair | B1 | Fair | godīgs |
| J961969 | begrenzt | B1 | Limited | ierobežots |
| J879711 | der Kursleiter | B1 | Course leader | kursa vadītājs |
| J366034 | kopieren | B1 | To copy | kopēt |
| J302922 | die Begründung | B1 | Begründung | pamatojums |
| J958799 | die Feuerwehr | B1 | Fire brigade | ugunsdzēsēji |
| J512140 | die Schulden | B1 | Debts | parādi |
| J602348 | schick | B1 | Smart | elegants |
| J797109 | beruflich | B1 | Professional | profesionāls |
| J512782 | national | B1 | National | nacionāls |
| J372216 | der Tagesablauf | B1 | Daily routine | dienas kārtība |
| J723119 | die Grafik | B1 | Graphics | grafika |
| J127390 | genauso | B1 | Just the same | tieši tāpat |
| J967895 | absolut | B1 | Absolutely | absolūti |
| J211607 | die Übersetzung | B1 | Translation | tulkojums |
| J685441 | die Aushilfe | B1 | Temporary worker | palīgstrādnieks |
| J134506 | der Ukrainer | B1 | Ukrainian | ukrainis |
| J966860 | die Forderung | B1 | Demand | prasība |
| J434070 | die Erholung | B1 | Rest | atpūta |
| J312097 | googeln | B1 | To google | meklēt Google |
| J811998 | aufwachen | B1 | To wake up | pamosties |
| J660380 | die Zahncreme | B1 | Toothpaste | zobu pasta |
| J181820 | twittern | B1 | To tweet | tvītot |
| J912689 | das Verständnis | B1 | Understanding | sapratne |
| J914904 | das Jahrtausend | B1 | Millennium | gadu tūkstotis |
| J710933 | der Hersteller | B1 | Manufacturer | ražotājs |
| J878343 | der Migrant | B1 | Migrant | migrants |
| J482161 | wirken | B1 | To take effect | iedarboties |
| J356254 | der Fachmann | B1 | Specialist | speciālists |
| J455706 | sodass | B1 | So that | tā ka |
| J602011 | die Fortsetzung | B1 | Continuation | turpinājums |
| J441847 | das Hilfsmittel | B1 | Aid | palīglīdzeklis |
| J553861 | finanziell | B1 | Financial | finansiāls |
| J554979 | der Sozialarbeiter | B1 | Social worker | sociālais darbinieks |
| J299470 | sämtliche | B1 | All | visi |
| J776359 | die Annonce | B1 | Advertisement | sludinājums |
| J812737 | überprüfen | B1 | To check | pārbaudīt |
| J512107 | das Buffet | B1 | Buffet | bufete |
| J917228 | der Verlierer | B1 | Loser | zaudētājs |
| J811313 | ungewöhnlich | B1 | Unusual | neparasts |
| J443920 | anschnallen | B1 | To fasten one's seat belt | piesprādzēties |
| J646077 | abonnieren | B1 | To subscribe | abonēt |
| J551476 | zugehen | B1 | To happen | notikt |
| J543759 | der Wirt | B1 | Landlord | krodzinieks |
| J781170 | der Klick | B1 | Click | klikšķis |
| J950180 | die Trennung | B1 | Separation | šķiršanās |
| J799377 | der Gehsteig | B1 | Pavement | ietve |
| J928697 | anhaben | B1 | To wear | būt mugurā |
| J915178 | realistisch | B1 | Realistic | reālistisks |
| J658526 | der Kunststoff | B1 | Plastic | plastmasa |
| J358273 | der Zeitpunkt | B1 | Point in time | brīdis |
| J228739 | die Terrasse | B1 | Terrace | terase |
| J466516 | das Forum | B1 | Forum | forums |
| J450342 | kritisch | B1 | Critical | kritisks |
| J437875 | die Wunde | B1 | Wound | brūce |
| J454857 | ankündigen | B1 | To announce | paziņot |
| J880408 | die Verabredung | B1 | Appointment | tikšanās |
| J594054 | die Wanderung | B1 | Hike | pārgājiens |
| J403559 | zugänglich | B1 | Accessible | pieejams |
| J197852 | bloggen | B1 | To blog | rakstīt blogu |
| J367331 | die Unterstützung | B1 | Support | atbalsts |
| J439549 | die Tradition | B1 | Tradition | tradīcija |
| J137689 | betrunken | B1 | Drunk | piedzēries |
| J200628 | minimal | B1 | Minimal | minimāls |
| J504594 | zuschauen | B1 | To watch | skatīties |
| J367399 | die Überstunde | B1 | Overtime hour | virsstunda |
| J378817 | das Golfspiel | B1 | Game of golf | golfa spēle |
| J238918 | hupen | B1 | To honk | taurēt |
| J424455 | der Bundeskanzler | B1 | Federal Chancellor | federālais kanclers |
| J887869 | der/die Studierende | B1 | Student | students |
| J961216 | genehmigen | B1 | To approve | atļaut |
| J489423 | die Fußgängerzone | B1 | Pedestrian zone | gājēju zona |
| J678883 | die Wirtschaft | B1 | Economy | saimniecība |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J678608 | der Engel | B2 | Angel | eņģelis |
| J965272 | programmieren | B2 | To program | programmēt |
| J247171 | die Frequenz | B2 | Frequenz | frekvence |
| J383823 | pervers | B2 | Perverted | perverss |
| J268747 | vielmals | B2 | Very much | daudzkārt |
| J816430 | anspannen | B2 | To tense | sasprindzināt |
| J882515 | der Abzug | B2 | Deduction | atvilkšana |
| J299202 | der Junior | B2 | Junior | juniors |
| J110995 | simpel | B2 | Simple | vienkāršs |
| J885474 | die Kompanie | B2 | Company | rota |
| J844159 | naiv | B2 | Naive | naivs |
| J579093 | der Cent | B2 | Cent | cents |
| J739636 | die Auszeit | B2 | Time out | pārtraukums |
| J986281 | herrje | B2 | Oh dear | ak vai |
| J661131 | verdecken | B2 | To cover | aizsegt |
| J253497 | der Wal | B2 | Whale | valis |
| J149594 | das Gebiss | B2 | Teeth | zobi |
| J539643 | die Predigt | B2 | Sermon | sprediķis |
| J562080 | besoffen | B2 | Drunk | piedzēries |
| J344737 | die Schenke | B2 | Tavern | krogs |
| J374848 | weitermachen | B2 | To carry on | turpināt |
| J393567 | nochmal | B2 | Again | vēlreiz |
| J970501 | hinsetzen | B2 | To sit down | apsēsties |
| J961200 | wiedererkennen | B2 | To recognise | atpazīt |
| J353532 | spendieren | B2 | To treat | izmaksāt |
| J985093 | die Kutsche | B2 | Carriage | kariete |
| J238393 | das Dynamit | B2 | Dynamite | dinamīts |
| J777086 | der Henker | B2 | Executioner | bende |
| J715230 | runter | B2 | Down | lejā |
| J357956 | erstmal | B2 | First of all | vispirms |
| J583574 | der Eindringling | B2 | Intruder | iebrucējs |
| J931660 | ausnutzen | B2 | To take advantage of | izmantot |
| J862607 | einzigartig | B2 | Unique | unikāls |
| J791084 | hinbringen | B2 | To take there | aiznest |
| J135931 | die Statue | B2 | Statue | statuja |
| J711066 | nachkommen | B2 | To follow | nākt pakaļ |
| J523606 | der Abschaum | B2 | Scum | padibenes |
| J955845 | einfangen | B2 | To capture | noķert |
| J409450 | kreischen | B2 | To shriek | spiegt |
| J730903 | der Zauber | B2 | Magic • burvība | burvība |
| J557273 | der Riese | B2 | Giant | milzis |
| J383647 | ansetzen | B2 | To schedule | noteikt (laiku) |
| J415164 | hiermit | B2 | Hereby | ar šo |
| J400557 | das Exemplar | B2 | Copy | eksemplārs |
| J372736 | wovon | B2 | From what | no kā |
| J805306 | weglaufen | B2 | To run away | aizbēgt |
| J647578 | hinterlassen | B2 | To leave behind | atstāt |
| J981535 | der Anfall | B2 | Fit | lēkme |
| J414119 | einjagen | B2 | To instil | iedvest (bailes) |
| J755819 | die Version | B2 | Version | versija |
| J416830 | der Teenager | B2 | Teenager | pusaudzis |
| J581238 | flehen | B2 | To plead | lūgties |
| J392682 | das Anzeichen | B2 | Sign | pazīme |
| J997994 | herbringen | B2 | To bring here | atnest šurp |
| J175153 | der Coach | B2 | Coach | treneris |
| J805963 | technisch | B2 | Technical | tehnisks |
| J372832 | die Ausschau | B2 | Lookout • raudzīšanās | raudzīšanās |
| J168649 | sehnen | B2 | To long | ilgoties |
| J608806 | verhungern | B2 | To starve to death | nomirt badā |
| J623949 | drauf | B2 | On top | virsū |
| J315726 | obdachlos | B2 | Homeless | bezpajumtnieks |
| J294024 | ruinieren | B2 | To ruin | sabojāt |
| J554876 | der Papa | B2 | Dad | tētis |
| J174714 | aufsteigen | B2 | To rise | pacelties |
| J222744 | hierherkommen | B2 | To come here | atnākt šurp |
| J806138 | ohnehin | B2 | Anyway | tā kā tā |
| J752690 | der Trip | B2 | Trip | brauciens |
| J501318 | auftreiben | B2 | To get hold of | sadabūt |
| J239846 | der Rebell | B2 | Rebel | dumpinieks |
| J127575 | der Hintern | B2 | Bottom | dibens |
| J594786 | der Dolch | B2 | Dagger | duncis |
| J169004 | angucken | B2 | To reveal | apskatīt |
| J151411 | die Parade | B2 | Parade | parāde |
| J549247 | das Monster | B2 | Monster | briesmonis |
| J431550 | hinsehen | B2 | To look | paskatīties |
| J106456 | ausfindig | B2 | Track down | atrodams (ausfindig machen) |
| J550221 | voreilig | B2 | Hasty | pārsteidzīgs |
| J503372 | inspirieren | B2 | To inspire | iedvesmot |
| J299065 | die Frequenz | B2 | Frequency | frekvence |
| J430581 | verleihen | B2 | To lend | aizdot |
| J984879 | der Gewinner | B2 | Winner | uzvarētājs |
| J690259 | vormachen | B2 | To show how | parādīt priekšā |
| J401877 | die Galaxie | B2 | Galaxy | galaktika |
| J694465 | wehren | B2 | To defend oneself | aizstāvēties |
| J921502 | abwischen | B2 | To wipe off | noslaucīt |
| J953010 | der Hit | B2 | Hit | hits |
| J437872 | der Zivilist | B2 | Civilian | civiliedzīvotājs |
| J734227 | mitbekommen | B2 | To notice | uztvert |
| J712077 | der Whisky | B2 | Whisky | viskijs |
| J123127 | die Zivilisation | B2 | Civilisation | civilizācija |
| J577715 | erstatten | B2 | To refund | atlīdzināt |
| J597230 | der Kater | B2 | Tomcat | runcis |
| J514057 | aufsuchen | B2 | To visit | apmeklēt |
| J454594 | armselig | B2 | Pitiful | nožēlojams |
| J551094 | der Herzog | B2 | Duke | hercogs |
| J576422 | andermal | B2 | Another time | citreiz |
| J421321 | zehn | B2 | Ten | desmit |
| J367063 | infizieren | B2 | To infect | inficēt |
| J303196 | benommen | B2 | Dazed | apdullis |
| J213331 | der Verlass | B2 | Reliance | paļaušanās |
| J670866 | die Invasion | B2 | Invasion | iebrukums |
| J590383 | wund | B2 | Sore | ievainots |
| J181628 | der Look | B2 | Look | izskats |
| J731872 | der Schuft | B2 | Scoundrel | nelietis |
| J916950 | der Ritter | B2 | Knight | bruņinieks |
| J752830 | auftauchen | B2 | To turn up | parādīties |
| J838657 | doof | B2 | Dumb | stulbs |
| J840181 | die Suite | B2 | Suite | luksusnumurs |
| J795485 | jedermann | B2 | Everyone | ikviens |
| J566919 | der Teddy | B2 | Teddy bear | rotaļu lācītis |
| J148384 | die Zigarre | B2 | Cigar | cigārs |
| J658962 | der Pool | B2 | Pool | baseins |
| J514920 | die Ewigkeit | B2 | Eternity | mūžība |
| J287396 | definieren | B2 | To define | definēt |
| J272974 | definitiv | B2 | Definitely | noteikti |
| J838788 | der Klient | B2 | Client | klients |
| J184157 | wiederhaben | B2 | To have back • dabūt atpakaļ | dabūt atpakaļ |
| J555787 | das Echo | B2 | Echo | atbalss |
| J374720 | schubsen | B2 | To shove | pagrūst |
| J319002 | der/das Radar | B2 | Radar | radars |
| J861934 | wissenschaftlich | B2 | Scientific | zinātnisks |
| J454781 | verziehen | B2 | To contort | saviebt (seju) |
| J822343 | der Freak | B2 | Chauffeur | dīvainis |
| J747117 | aufwachsen | B2 | To grow up | uzaugt |
| J282307 | quietschen | B2 | To squeak | čīkstēt |
| J600425 | bewirken | B2 | To bring about | panākt |
| J374159 | fertigmachen | B2 | To finish | pabeigt |
| J175378 | amerikanisch | B2 | American | amerikāņu |
| J729382 | zusammenbrechen | B2 | To collapse | sabrukt |
| J971909 | die Bestie | B2 | Beast | zvērs |
| J682111 | fernhalten | B2 | To keep away | turēt pa gabalu |
| J472370 | losgehen | B2 | To start | sākties |
| J454062 | der Sensor | B2 | Sensor | sensors |
| J542909 | leidenschaftlich | B2 | Passionate | kaislīgs |
| J302155 | der/das Shuttle | B2 | Shuttle | maršruta transports |
| J940903 | der Baron | B2 | Baron | barons |
| J204986 | der Dollar | B2 | Dollar | dolārs |
| J943222 | flippen | B2 | To flip | uzsist (monētu) |
| J974077 | der Zauberer | B2 | Wizard | burvis |
| J363766 | abschneiden | B2 | To cut off | nogriezt |
| J546239 | der Zwang | B2 | Compulsion | piespiešana |
| J446254 | das Klo | B2 | Klo | tualete |
| J416245 | runterkommen | B2 | To come down | nokāpt lejā |
| J164703 | hinfahren | B2 | To drive there | aizbraukt turp |
| J305519 | verfehlen | B2 | To miss | netrāpīt |
| J572386 | bedauerlich | B2 | Regrettable | nožēlojams |
| J429478 | erneut | B2 | Again | atkal |
| J279193 | der Geier | B2 | Vulture | grifs |
| J830169 | rumlaufen | B2 | To walk around | staigāt apkārt |
| J140859 | das Halloween | B2 | Halloween | Helovīns |
| J959672 | die Schublade | B2 | Drawer | atvilktne |
| J308408 | besorgt | B2 | Worried | norūpējies |
| J736652 | vorwerfen | B2 | To accuse | pārmest |
| J661495 | mittlerweile | B2 | Meanwhile | pa to laiku |
| J234233 | zuliebe | B2 | To cooperate | kāda labad |
| J547992 | der Tower | B2 | Control tower | vadības tornis |
| J746148 | wiedergutmachen | B2 | To make up for | izlabot |
| J258520 | worauf | B2 | On what | uz ko |
| J327158 | talentiert | B2 | Talented | talantīgs |
| J428637 | die Mama | B2 | Mum | mamma |
| J373038 | das Zeug | B2 | Stuff | lietas |
| J296975 | abgefahren | B2 | Far-out | traks (sarunvalodā) |
| J321721 | hopp | B2 | Hop | hop |
| J470926 | die Chemikalie | B2 | Chemical | ķīmiska viela |
| J913772 | schnattern | B2 | To chatter | pļāpāt |
| J832586 | definieren | B2 | definieren | definēt |
| J127190 | antun | B2 | To do to | nodarīt |
| J107287 | der Assistent | B2 | Assistant | asistents |
| J968562 | der Berliner | B2 | Berliner | berlīnietis |
| J519300 | der Informant | B2 | Informant | informators |
| J453830 | fertigmachen | B2 | Nowhere | pabeigt |
| J182807 | der Graf | B2 | Count | grāfs |
| J972648 | der Single | B2 | Single | neprecēts cilvēks |
| J243231 | der Diener | B2 | Servant | kalps |
| J285198 | der Angreifer | B2 | Attacker | uzbrucējs |
| J768676 | das Visier | B2 | Sights | tēmeklis |
| J998564 | englisch | B2 | English | angļu |
| J180629 | der Amerikaner | B2 | American | amerikānis |
| J292841 | der Ranger | B2 | Ranger | mežsargs |
| J101312 | weiterleben | B2 | To live on | dzīvot tālāk |
| J444910 | mitfahren | B2 | To get a lift | braukt līdzi |
| J391929 | beschneiden | B2 | To prune | apgriezt |
| J238477 | das Set | B2 | Set | komplekts |
| J523173 | die Medaille | B2 | Medal | medaļa |
| J852485 | beinhalten | B2 | To contain | ietvert |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J167898 | rauskommen | B2 | To come out | iznākt ārā |
| J586172 | die Emotion | B2 | Emotion | emocija |
| J903338 | wiehern | B2 | To neigh | zviegt |
| J799130 | die Wurzel | B2 | Root | sakne |
| J568009 | loswerden | B2 | To get rid of | tikt vaļā |
| J871322 | die Staffel | B2 | Season | sezona (seriāla) |
| J610310 | die Kommode | B2 | Chest of drawers | kumode |
| J492413 | ergehen | B2 | To fare | klāties |
| J647513 | die Wende | B2 | Turning point | pagrieziens |
| J958695 | zuliebe | B2 | For the sake of | kāda labad |
| J329797 | das Autogramm | B2 | Autograph | autogrāfs |
| J247520 | das Segel | B2 | Sail | bura |
| J637838 | hierhin | B2 | Here | šurp |
| J663065 | hierbei | B2 | Here | pie tam |
| J189776 | apropos | B2 | By the way | starp citu |
| J885452 | der Hai | B2 | Shark | haizivs |
| J102807 | fesseln | B2 | To tie up | sasiet |
| J432098 | bunkern | B2 | To hoard | uzkrāt |
| J440006 | der Leutnant | B2 | Lieutenant | leitnants |
| J390761 | der Anblick | B2 | Sight | skats |
| J440049 | die Suche | B2 | Search | meklēšana |
| J566826 | keinerlei | B2 | No ... whatsoever | nekāds |
| J402496 | aufgrund | B2 | Due to | sakarā ar |
| J722287 | die Sirene | B2 | Siren | sirēna |
| J327953 | der Transporter | B2 | Van | furgons |
| J525280 | der Gestank | B2 | Stench | smirdoņa |
| J836677 | ausliefern | B2 | To hand over | izdot |
| J886758 | der Liebhaber | B2 | Lover | mīlētājs |
| J282249 | segnen | B2 | To bless | svētīt |
| J934593 | der Senator | B2 | Senator | senators |
| J214587 | die Wut | B2 | Rage | niknums |
| J517196 | der/das Safe | B2 | Safe | seifs |
| J137109 | zerrissen | B2 | Torn | saplēsts |
| J631136 | wundervoll | B2 | Wonderful | brīnišķīgs |
| J563159 | psychisch | B2 | Mental | psihisks |
| J514809 | sexuell | B2 | Sexual | seksuāls |
| J913180 | der Spinner | B2 | Nutcase | trakulis |
| J178418 | komplex | B2 | Complex | komplekss |
| J143572 | verloren | B2 | Lost | pazudis |
| J605930 | verwunden | B2 | To wound | ievainot |
| J627537 | benennen | B2 | To name | nosaukt |
| J907695 | das Attentat | B2 | Assassination attempt | atentāts |
| J313303 | rauslassen | B2 | To let out | izlaist ārā |
| J652587 | magisch | B2 | Magical | maģisks |
| J383803 | das Kompliment | B2 | Compliment | kompliments |
| J401240 | der Zugriff | B2 | March | piekļuve |
| J297277 | das Tausend | B2 | Thousand | tūkstotis |
| J761492 | futtern | B2 | To tuck in | ēst (sarunvalodā) |
| J917158 | der Kommandant | B2 | Commander | komandieris |
| J642818 | der Bandit | B2 | Bandit | bandīts |
| J545008 | ernennen | B2 | To appoint | iecelt |
| J167859 | fies | B2 | Nasty | nejauks |
| J901872 | die Wanze | B2 | Bedbug | blakts |
| J251022 | liebevoll | B2 | Loving | mīlošs |
| J321691 | der Boss | B2 | Boss | boss |
| J683559 | die Villa | B2 | Villa | villa |
| J411410 | mexikanisch | B2 | Mexican | meksikāņu |
| J916789 | der Highway | B2 | Highway | šoseja |
| J269356 | kichern | B2 | To giggle | ķiķināt |
| J417426 | der Vetter | B2 | Cousin | brālēns |
| J289325 | hinweg | B2 | Over | pāri |
| J373892 | irgendetwas | B2 | Anything | kaut kas |
| J983505 | die Wirklichkeit | B2 | Reality | īstenība |
| J218958 | der Champion | B2 | Champion | čempions |
| J153169 | reinlegen | B2 | To trick | piemānīt |
| J573644 | ducken | B2 | To duck | pieliekties |
| J263191 | der Psychopath | B2 | Psychopath | psihopāts |
| J954675 | engagieren | B2 | To hire | angažēt |
| J912913 | der Impuls | B2 | Impulse | impulss |
| J622778 | bewaffnen | B2 | Medical | apbruņot |
| J759411 | pennen | B2 | To kip | gulēt (sarunvalodā) |
| J711639 | misstrauisch | B2 | Suspicious | neuzticīgs |
| J311345 | unsichtbar | B2 | Invisible | neredzams |
| J308891 | woraus | B2 | woraus | no kā |
| J508941 | klassisch | B2 | Classical | klasisks |
| J174332 | die Depression | B2 | Depression | depresija |
| J946229 | das Archiv | B2 | Archive | arhīvs |
| J799388 | durchstehen | B2 | durchstehen | izturēt |
| J504333 | die Zelle | B2 | Cell | kamera |
| J656559 | das Medium | B2 | Medium | medijs |
| J828386 | die Perle | B2 | Pearl | pērle |
| J695344 | das Privileg | B2 | Privilege | privilēģija |
| J544530 | der Therapeut | B2 | Therapist | terapeits |
| J798466 | das Biest | B2 | Beast | zvērs |
| J580352 | durchdrehen | B2 | To freak out | zaudēt savaldību |
| J724092 | charmant | B2 | Loo | burvīgs |
| J781095 | einbringen | B2 | To bring in | ienest |
| J605514 | erschaffen | B2 | Create | radīt |
| J429339 | der Prinz | B2 | Prince | princis |
| J643600 | der Pudel | B2 | Poodle | pūdelis |
| J946481 | nervig | B2 | Annoying | kaitinošs |
| J616876 | der Mandant | B2 | Client | klients (advokāta) |
| J397777 | der Euro | B2 | Euro • eiro | eiro |
| J701309 | durchstehen | B2 | To get through | izturēt |
| J529495 | davonkommen | B2 | To get away | izsprukt |
| J321070 | verschonen | B2 | To spare | saudzēt |
| J105929 | freigeben | B2 | To release | atbrīvot |
| J491917 | der Anhang | B2 | Attachment • pielikums | pielikums |
| J545940 | ausprobieren | B2 | To try out | izmēģināt |
| J486378 | soweit | B2 | As far as | ciktāl |
| J456967 | irisch | B2 | Irish | īru |
| J394352 | exzellent | B2 | Excellent | izcils |
| J889607 | die Kreatur | B2 | Creature | radījums |
| J992327 | weggehen | B2 | To go away | aiziet |
| J790503 | festnehmen | B2 | To arrest | aizturēt |
| J163154 | irgend | B2 | Some | kaut |
| J971495 | soweit | B2 | As far as • ciktāl | ciktāl |
| J330589 | der Segen | B2 | Blessing | svētība |
| J874451 | der Abdruck | B2 | Imprint | nospiedums |
| J690523 | die Legende | B2 | Legend | leģenda |
| J314472 | beeindruckend | B2 | Impressive | iespaidīgs |
| J113996 | hinkriegen | B2 | To manage | padarīt |
| J575114 | schiefgehen | B2 | To go wrong | neizdoties |
| J433504 | der Krieger | B2 | Warrior | karotājs |
| J271649 | das Budget | B2 | Budget | budžets |
| J519786 | der Generator | B2 | Generator | ģenerators |
| J624664 | ausreden | B2 | To finish speaking | izrunāties |
| J461581 | die Folter | B2 | Torture | spīdzināšana |
| J903579 | der Kram | B2 | Stuff | krāmi |
| J483363 | der Fang | B2 | Catch | loms |
| J261180 | der Standort | B2 | Location | atrašanās vieta |
| J928486 | eigenartig | B2 | Peculiar | savāds |
| J491836 | egoistisch | B2 | Selfish | egoistisks |
| J149174 | zusammenarbeiten | B2 | To cooperate | sadarboties |
| J308673 | ausbrechen | B2 | To break out | izbēgt |
| J891955 | die Rakete | B2 | Rocket | raķete |
| J901599 | verschaffen | B2 | To procure | sagādāt |
| J749141 | klappern | B2 | To rattle | klabēt |
| J435463 | der Wahnsinn | B2 | Madness | neprāts |
| J768396 | die Strategie | B2 | Strategy | stratēģija |
| J198591 | abhauen | B2 | To clear off | aizlaisties |
| J774572 | der Zwerg | B2 | Dwarf | rūķis |
| J453343 | vorgeben | B2 | To pretend | izlikties |
| J186293 | der Kommunist | B2 | Communist | komunists |
| J223071 | die Funktion | B2 | Function | funkcija |
| J563120 | dreckig | B2 | Dirty | netīrs |
| J749971 | das Casino | B2 | Casino | kazino |
| J536913 | West | B2 | West | rietumi |
| J526945 | dran | B2 | On it | klāt |
| J678478 | der Sumpf | B2 | Swamp | purvs |
| J960383 | hinrichten | B2 | To execute | sodīt ar nāvi |
| J938730 | das Finale | B2 | Final | fināls |
| J784210 | woran | B2 | Of what | pie kā |
| J441400 | weltweit | B2 | Worldwide | pasaulē |
| J445332 | der Produzent | B2 | Producer | producents |
| J251855 | anstatt | B2 | Instead of | tā vietā |
| J474081 | anonym | B2 | Anonymous | anonīms |
| J968679 | vertreiben | B2 | To drive away • padzīt | padzīt |
| J258887 | dastehen | B2 | To stand there | stāvēt |
| J817004 | der Sultan | B2 | Sultan | sultāns |
| J136417 | adoptieren | B2 | To adopt | adoptēt |
| J731507 | kassieren | B2 | To collect | iekasēt |
| J520220 | die Dankbarkeit | B2 | Gratitude | pateicība |
| J218885 | die Geisel | B2 | Hostage | ķīlnieks |
| J888632 | tragisch | B2 | Tragic | traģisks |
| J588047 | krachen | B2 | To crash | brīkšķēt |
| J277860 | hinkommen | B2 | To get there | nokļūt |
| J600522 | immerhin | B2 | After all | tomēr |
| J243455 | der Premierminister | B2 | Prime minister | premjerministrs |
| J130837 | lutschen | B2 | To suck | sūkāt |
| J154900 | der Krach | B2 | Noise | troksnis |
| J782037 | himmlisch | B2 | Heavenly | debešķīgs |
| J195692 | nachsehen | B2 | To check | pārbaudīt |
| J687851 | der Franzose | B2 | Frenchman | francūzis |
| J386940 | die Unschuld | B2 | Innocence | nevainība |
| J781689 | untergehen | B2 | To sink | nogrimt |
| J706406 | ahnen | B2 | To suspect | nojaust |
| J447223 | betteln | B2 | To beg | ubagot |
| J462808 | kooperieren | B2 | To cooperate | sadarboties |
| J170570 | der Helikopter | B2 | Helicopter | helikopters |
| J300911 | der Feigling | B2 | Coward | gļēvulis |
| J870547 | wozu | B2 | What for | kam |
| J258012 | stundenlang | B2 | For hours | stundām ilgi |
| J396190 | die Perspektive | B2 | Perspective | perspektīva |
| J716305 | herausfinden | B2 | To find out | noskaidrot |
| J446158 | das Quartier | B2 | Quarters | mītne |
| J249027 | elektronisch | B2 | Electronic | elektronisks |
| J603707 | die Dimension | B2 | Dimension | dimensija |
| J168903 | griechisch | B2 | Greek | grieķu |
| J214899 | der Flieger | B2 | Plane | lidmašīna |
| J789549 | albern | B2 | Silly | muļķīgs |
| J308617 | widerfahren | B2 | To happen | notikt (ar kādu) |
| J905858 | wegschicken | B2 | To send away | aizsūtīt prom |
| J438959 | der Drink | B2 | Drink | dzēriens |
| J731937 | der Zentimeter | B2 | Centimetre | centimetrs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J461504 | die Mutti | B2 | Mummy | mammīte |
| J132191 | das Nickerchen | B2 | Nap | snauda |
| J782392 | der Chinese | B2 | Chinese | ķīnietis |
| J466746 | christlich | B2 | Christian | kristīgs |
| J741786 | die Autopsie | B2 | Autopsy | autopsija |
| J705594 | vorbeikommen | B2 | To drop by | iegriezties |
| J954162 | irgendwer | B2 | Somebody | kāds |
| J528743 | das Outfit | B2 | Outfit | tērps |
| J167674 | der Master | B2 | Master's degree | maģistra grāds |
| J614714 | der Italiener | B2 | Italian | itālis |
| J538435 | aufbringen | B2 | To raise | sagādāt |
| J535595 | der Wolf | B2 | Wolf | vilks |
| J196035 | die Episode | B2 | Episode | sērija |
| J713075 | mies | B2 | Lousy | slikts |
| J887986 | zerbrechen | B2 | To break | saplīst |
| J845343 | klarmachen | B2 | To make clear | izskaidrot |
| J275017 | zurecht | B2 | Rightly | pareizi |
| J615805 | davonlaufen | B2 | To run away | aizbēgt |
| J990849 | zufolge | B2 | According to | saskaņā ar |
| J314410 | der Pfeil | B2 | Arrow | bulta |
| J603993 | heutzutage | B2 | Nowadays | mūsdienās |
| J947150 | pusten | B2 | To blow | pūst |
| J596943 | die Allianz | B2 | Alliance | alianse |
| J743197 | anvertrauen | B2 | To entrust | uzticēt |
| J841206 | das Schwert | B2 | Sword | zobens |
| J839374 | die Logik | B2 | Logic | loģika |
| J580350 | umbringen | B2 | To kill | nogalināt |
| J361537 | der Applaus | B2 | Applause | aplausi |
| J758479 | der Altar | B2 | Altar | altāris |
| J927240 | klammern | B2 | To cling | pieķerties |
| J236714 | profitieren | B2 | To profit | gūt labumu |
| J624845 | verfluchen | B2 | To curse | nolādēt |
| J641086 | die Prinzessin | B2 | Princess | princese |
| J783083 | vertreiben | B2 | To drive away | padzīt |
| J518870 | die Heirat | B2 | Marriage | laulības |
| J730838 | die Abreise | B2 | Departure | aizbraukšana |
| J798652 | die Pasta | B2 | Pasta | pasta (makaroni) |
| J277239 | der Admiral | B2 | Admiral | admirālis |
| J115119 | anstarren | B2 | To stare at | blenzt |
| J140332 | eigenartig | B2 | eigenartig | savāds |
| J308878 | der/das Tattoo | B2 | Tattoo | tetovējums |
| J998483 | vergraben | B2 | To bury | aprakt |
| J168146 | unterliegen | B2 | To be defeated | zaudēt |
| J632207 | provozieren | B2 | To provoke | provocēt |
| J171130 | aua | B2 | Ouch | ai |
| J716361 | der Thron | B2 | Throne | tronis |
| J234578 | der Trank | B2 | Potion | dzēriens |
| J111601 | das Tagebuch | B2 | Diary | dienasgrāmata |
| J594413 | die Option | B2 | Option | iespēja |
| J492514 | auffangen | B2 | To catch | noķert |
| J445368 | vornehm | B2 | Distinguished | cēls |
| J225350 | wiederhaben | B2 | To have back | dabūt atpakaļ |
| J762285 | der Priester | B2 | Priest | priesteris |
| J883789 | ablaufen | B2 | To proceed | noritēt |
| J446829 | staatlich | B2 | State | valsts |
| J891167 | bedrohlich | B2 | Threatening | draudīgs |
| J713671 | der Kumpel | B2 | Mate | draugs |
| J232044 | wegkommen | B2 | To get away | tikt prom |
| J185599 | das Experiment | B2 | Experiment | eksperiments |
| J845838 | einmalig | B2 | One-off | vienreizējs |
| J381901 | wegwerfen | B2 | To throw away | izmest |
| J820132 | das Motto | B2 | Motto | devīze |
| J995433 | rammen | B2 | To ram | ietriekties |
| J116344 | derzeit | B2 | Currently | pašlaik |
| J713800 | wollen | B2 | To want | gribēt |
| J981085 | italienisch | B2 | Italian | itāļu |
| J404311 | der Knall | B2 | Bang | blīkšķis |
| J857704 | heimkommen | B2 | To come home | pārnākt mājās |
| J241507 | der Herrgott | B2 | Lord God | Dievs Kungs |
| J156614 | die Ausschau | B2 | Lookout | raudzīšanās |
| J900313 | die Flagge | B2 | Flag | karogs |
| J320802 | stattdessen | B2 | Instead | tā vietā |
| J737795 | katholisch | B2 | Catholic | katolisks |
| J913767 | der Kardinal | B2 | Cardinal | kardināls |
| J722244 | der Papa | B2 | From what | tētis |
| J755948 | aufdecken | B2 | To uncover | atklāt |
| J696974 | die Melodie | B2 | Melody | melodija |
| J200865 | medizinisch | B2 | Medical | medicīnisks |
| J915545 | der Dollar | B2 | To tuck in | dolārs |
| J723394 | der Stopp | B2 | Stop | stop |
| J199225 | identisch | B2 | Identical | identisks |
| J518754 | wegnehmen | B2 | To take away | atņemt |
| J116916 | der Fluch | B2 | Curse | lāsts |
| J650189 | der Wurm | B2 | Worm | tārps |
| J386380 | anschreien | B2 | To shout at | uzkliegt |
| J463844 | der General | B2 | General | ģenerālis |
| J793164 | das Geschrei | B2 | Screaming | kliegšana |
| J774004 | erstaunlich | B2 | Amazing | pārsteidzošs |
| J253237 | anderthalb | B2 | One and a half | pusotra |
| J510574 | der Kommissar | B2 | Inspector • komisārs | komisārs |
| J649444 | der Besitz | B2 | Possession | īpašums |
| J766401 | der Gouverneur | B2 | Governor | gubernators |
| J476206 | die Nachbarschaft | B2 | Neighbourhood | apkaime |
| J823256 | basieren | B2 | To be based | balstīties |
| J528744 | reingehen | B2 | To go in | ieiet iekšā |
| J415461 | riskant | B2 | Risky | riskants |
| J185490 | sacht | B2 | Gently | viegli |
| J134926 | taugen | B2 | To be good for | derēt |
| J161587 | durchdrehen | B2 | durchdrehen | zaudēt savaldību |
| J568934 | quasi | B2 | Virtually | tā teikt |
| J624224 | der Kaiser | B2 | Emperor | ķeizars |
| J339401 | weiterhin | B2 | Still | arī turpmāk |
| J963831 | gigantisch | B2 | Gigantic | gigantisks |
| J673247 | igitt | B2 | Yuck | fui |
| J989457 | der Samurai | B2 | Samurai | samurajs |
| J857388 | der Inspektor | B2 | Inspektor | inspektors |
| J184397 | entgehen | B2 | To escape | izvairīties |
| J107309 | drunter | B2 | Underneath | apakšā |
| J830559 | aktivieren | B2 | To activate | aktivizēt |
| J542920 | der Nachtisch | B2 | Dessert | deserts |
| J894637 | die Drohne | B2 | Drone | drons |
| J276475 | britisch | B2 | British | britu |
| J502510 | vorgehen | B2 | To proceed | rīkoties |
| J319978 | die Magd | B2 | Maid | kalpone |
| J570581 | rummachen | B2 | To make out | skūpstīties |
| J687026 | biologisch | B2 | Biological | bioloģisks |
| J647229 | durchsuchen | B2 | To search | pārmeklēt |
| J704470 | die Lektion | B2 | Lesson | mācība |
| J975394 | keineswegs | B2 | By no means | nekādā ziņā |
| J961104 | die Klippe | B2 | Cliff | klints |
| J756162 | wobei | B2 | Whereby | pie kam |
| J638430 | offenbaren | B2 | To reveal | atklāt |
| J242394 | auflegen | B2 | To hang up | nolikt klausuli |
| J413565 | reinziehen | B2 | To pull in | ievilkt |
| J449615 | ungern | B2 | Reluctantly | negribīgi |
| J249703 | primitiv | B2 | Primitive | primitīvs |
| J916965 | das Schicksal | B2 | Fate | liktenis |
| J329970 | das Timing | B2 | Timing | laika izvēle |
| J789899 | infrage | B2 | In question | apšaubāms |
| J510766 | das Gebiss | B2 | Gebiss | zobi |
| J779663 | rausholen | B2 | To get out | izvilkt ārā |
| J426032 | der Schwachkopf | B2 | Idiot | muļķis |
| J357942 | der Status | B2 | Status | statuss |
| J243404 | mitspielen | B2 | To play along | spēlēt līdzi |
| J468172 | logisch | B2 | Logical | loģisks |
| J527846 | unfassbar | B2 | Unbelievable | neaptverams |
| J370084 | die Crew | B2 | Crew | apkalpe |
| J751176 | ausleihen | B2 | To borrow | aizņemties |
| J561523 | anfassen | B2 | To touch | pieskarties |
| J830839 | der Karton | B2 | Cardboard box | kartona kaste |
| J597212 | der Abgeordneter | B2 | Member of parliament | deputāts |
| J832561 | die Enge | B2 | Narrowness | šaurība |
| J700527 | die Meile | B2 | Mile | jūdze |
| J418877 | ausrechnen | B2 | To calculate | aprēķināt |
| J240645 | russisch | B2 | Russian | krievu |
| J521292 | spirituell | B2 | Spiritual | garīgs |
| J483349 | die Halluzination | B2 | Hallucination | halucinācija |
| J812481 | der Revolver | B2 | Revolver | revolveris |
| J621210 | herumlaufen | B2 | To walk around | staigāt apkārt |
| J413795 | beinhalten | B2 | beinhalten | ietvert |
| J633863 | das Ross | B2 | Steed | zirgs |
| J629294 | reinkommen | B2 | To come in | ienākt |
| J210616 | kommunizieren | B2 | To communicate | sazināties |
| J595769 | der Zaun | B2 | Fence | žogs |
| J825510 | schwedisch | B2 | Swedish | zviedru |
| J868113 | der Knabe | B2 | To capture | zēns |
| J279185 | pur | B2 | Pure | tīrs |
| J177473 | quitt | B2 | Quits | kvit |
| J100272 | die Klippe | B2 | Cliff • klints | klints |
| J871317 | vorbeischauen | B2 | To drop in | ienākt ciemos |
| J102543 | der Teufel | B2 | Devil | velns |
| J552177 | weitergeben | B2 | To pass on | nodot tālāk |
| J439484 | die Phase | B2 | Phase | fāze |
| J562037 | ihretwegen | B2 | Because of her | viņas dēļ |
| J367305 | heikel | B2 | Tricky | delikāts |
| J772364 | die Zauberei | B2 | Magic | burvestība |
| J595772 | der Aufstand | B2 | Uprising | sacelšanās |
| J325056 | die Substanz | B2 | Substance | viela |
| J408130 | der/das Alien | B2 | Alien | citplanētietis |
| J507770 | chinesisch | B2 | Chinese | ķīniešu |
| J214354 | ausdenken | B2 | To think up | izdomāt |
| J954295 | das Anwesen | B2 | Estate | muiža |
| J197360 | vereinen | B2 | To unite | apvienot |
| J420019 | einbauen | B2 | To install | iebūvēt |
| J560587 | hierbleiben | B2 | To stay here | palikt šeit |
| J539251 | moralisch | B2 | Moral | morāls |
| J181897 | geheimnisvoll | B2 | Mysterious | noslēpumains |
| J725243 | das Pfund | B2 | Pound | mārciņa |
| J518583 | die Patrouille | B2 | Patrol | patruļa |
| J588757 | ausrasten | B2 | To lose it | zaudēt savaldību |
| J650607 | ausrauben | B2 | To rob | aplaupīt |
| J248057 | das Universum | B2 | Universe | Visums |
| J591316 | der Jeep | B2 | Jeep | džips |
| J553841 | der Jet | B2 | Jet | reaktīvā lidmašīna |
| J909972 | der Butler | B2 | Butler | sulainis |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J741438 | das Klo | B2 | Loo | tualete |
| J673595 | die Zeremonie | B2 | Ceremony | ceremonija |
| J136228 | wovor | B2 | Of what | no kā |
| J536320 | der Euro | B2 | Euro | eiro |
| J242085 | wimmern | B2 | To whimper | vaidēt |
| J159251 | antreten | B2 | To take up | stāties (amatā) |
| J422046 | die Pest | B2 | Plague | mēris |
| J172478 | der Spion | B2 | Spy | spiegs |
| J530147 | der Charme | B2 | Charm | šarms |
| J350885 | das Argument | B2 | Argument | arguments |
| J958841 | der Ermittler | B2 | Investigator | izmeklētājs |
| J808921 | letztendlich | B2 | Ultimately | galu galā |
| J984576 | anheuern | B2 | To hire | nolīgt |
| J365995 | der Raub | B2 | Robbery | laupīšana |
| J219419 | der Knabe | B2 | Boy | zēns |
| J371197 | das Motiv | B2 | Motive | motīvs |
| J840375 | der Zauber | B2 | Magic | burvība |
| J452173 | der Freak | B2 | Freak | dīvainis |
| J438542 | aufteilen | B2 | To divide up | sadalīt |
| J922209 | die Bande | B2 | Gang | banda |
| J739843 | der Astronaut | B2 | Astronaut | astronauts |
| J235369 | bluffen | B2 | To bluff | blefot |
| J376071 | bestens | B2 | Very well | vislabāk |
| J397855 | kassieren | B2 | To collect • iekasēt | iekasēt |
| J222382 | homosexuell | B2 | Homosexual | homoseksuāls |
| J295071 | krass | B2 | Extreme | krass |
| J150941 | wegtreten | B2 | To step back | atkāpties |
| J382417 | ausrauben | B2 | To flip | aplaupīt |
| J238977 | hoffnungslos | B2 | Hopeless | bezcerīgs |
| J446926 | entspannen | B2 | To relax | atslābināties |
| J633374 | die Munition | B2 | Ammunition | munīcija |
| J441404 | auffliegen | B2 | To be exposed | tikt atklātam |
| J765618 | durchziehen | B2 | To go through with | novest līdz galam |
| J689085 | hiervon | B2 | Of this | no šī |
| J879269 | der Mythos | B2 | Myth | mīts |
| J804711 | der Inspektor | B2 | Inspector | inspektors |
| J791398 | zukommen | B2 | To approach | tuvoties |
| J491111 | womit | B2 | With what | ar ko |
| J367275 | der/das Level | B2 | Level | līmenis |
| J538830 | rauskriegen | B2 | To find out | izdibināt |
| J756904 | anfahren | B2 | To run into | uzbraukt |
| J105239 | die Kombination | B2 | Combination | kombinācija |
| J975405 | lausig | B2 | Lousy | nožēlojams |
| J899544 | beim | B2 | At the | pie (bei + dem) |
| J739534 | nee | B2 | Nope | nē |
| J709773 | irgendjemand | B2 | Anybody | kāds |
| J763131 | die Veranda | B2 | Veranda | veranda |
| J592808 | der Japaner | B2 | Japanese | japānis |
| J663728 | kontaktieren | B2 | To contact | sazināties |
| J152881 | betreten | B2 | Enter | ieiet |
| J231390 | vorsprechen | B2 | To audition | noklausīties (aktierim) |
| J107077 | woraus | B2 | From what | no kā |
| J353021 | das Wrack | B2 | Wreck | vraks |
| J860358 | der Yankee | B2 | Yankee | jenkijs |
| J651494 | der Chauffeur | B2 | Chauffeur | šoferis |
| J915083 | eingreifen | B2 | To intervene | iejaukties |
| J136348 | schnappen | B2 | To grab | sagrābt |
| J197973 | der Reiz | B2 | Appeal | pievilcība |
| J482065 | zur | B2 | To the | uz (zu + der) |
| J594436 | bewaffnen | B2 | To arm | apbruņot |
| J302484 | der Kommissar | B2 | Inspector | komisārs |
| J590907 | weswegen | B2 | Why | kāpēc |
| J586883 | hochgehen | B2 | To blow up | uzsprāgt |
| J722633 | angucken | B2 | To look at | apskatīt |
| J602351 | der Orden | B2 | Decoration | ordenis |
| J566326 | die Mission | B2 | Mission | misija |
| J217609 | umlegen | B2 | To move | nolikt (citādi) |
| J771389 | der Cowboy | B2 | Cowboy | kovbojs |
| J504587 | bewusstlos | B2 | Unconscious | bezsamaņā |
| J150872 | der Kurier | B2 | Courier | kurjers |
| J320284 | eiskalt | B2 | Ice-cold | ledusauksts |
| J707427 | die Story | B2 | Story | stāsts |
| J900943 | bemerkenswert | B2 | Remarkable | ievērojams |
| J282751 | der Roboter | B2 | Robot | robots |
| J421545 | plagen | B2 | To torment | mocīt |
| J227984 | der Brite | B2 | Briton | brits |
| J894788 | offensichtlich | B2 | Obviously | acīmredzami |
| J112861 | das Motel | B2 | Motel | motelis |
| J877463 | piepen | B2 | To beep | pīkstēt |
| J446218 | hilfreich | B2 | Helpful | noderīgs |
| J398070 | schnallen | B2 | To get | saprast (sarunvalodā) |
| J163544 | wiederkommen | B2 | To come back | atnākt atpakaļ |
| J844072 | reichlich | B2 | Plentiful | bagātīgs |
| J814344 | vorerst | B2 | For the time being | pagaidām |
| J288009 | enorm | B2 | Enormous | milzīgs |
| J571891 | wiederkommen | B2 | Mile | atnākt atpakaļ |
| J606952 | vermasseln | B2 | To mess up | sabojāt |
| J884418 | erstklassig | B2 | First-class | pirmklasīgs |
| J578115 | zart | B2 | Tender | maigs |
| J936672 | der Zugriff | B2 | Access | piekļuve |
| J448696 | widerstehen | B2 | To resist | pretoties |
| J795434 | neidisch | B2 | Envious | skaudīgs |
| J617758 | das Mail | B2 | Email | e-pasts |
| J997493 | weitergehen | B2 | To go on | iet tālāk |
| J874858 | der Prophet | B2 | Prophet | pravietis |
| J481123 | das Turnier | B2 | Tournament | turnīrs |
| J849114 | der Scherz | B2 | Joke | joks |
| J753722 | massiv | B2 | Massive | masīvs |
| J298899 | der Bock | B2 | Billy goat | āzis |
| J127335 | ermorden | B2 | To murder | noslepkavot |
| J178969 | komplex | B2 | Complex • komplekss | komplekss |
| J915757 | dramatisch | B2 | Dramatic | dramatisks |
| J368346 | selbe | B2 | Same | tas pats |
| J204137 | der Football | B2 | American football | amerikāņu futbols |
| J666671 | evakuieren | B2 | To evacuate | evakuēt |
| J802922 | heulen | B2 | To cry | raudāt |
| J700992 | die Witwe | B2 | Widow | atraitne |
| J795655 | die Trompete | B2 | Trumpet | trompete |
| J845806 | verstorben | B2 | Deceased | miris |
| J984329 | der Deal | B2 | Deal | darījums |
| J845655 | vergeben | B2 | Forgive | piedot |
| J854809 | die Ressource | B2 | Resource | resurss |
| J740280 | beeindruckt | B2 | Impressed | iespaidots |
| J382024 | das Koma | B2 | Coma | koma |
| J725141 | die Fee | B2 | Fairy | feja |
| J517529 | ausflippen | B2 | To freak out | zaudēt savaldību |
| J480852 | klauen | B2 | To steal | zagt |
| J303844 | der Check | B2 | Check | pārbaude |
| J527888 | genetisch | B2 | Genetic | ģenētisks |
| J806348 | das Anwesen | B2 | Anwesen | muiža |
| J733271 | psychologisch | B2 | Psychological | psiholoģisks |
| J656144 | das Dinner | B2 | Dinner | vakariņas |
| J135700 | hochgehen | B2 | hochgehen | uzsprāgt |
| J663259 | der Ausbruch | B2 | Escape | izlaušanās |
| J596143 | der Marsch | B2 | March | maršs |
| J340297 | die Vision | B2 | Vision | vīzija |
| J644908 | die Website | B2 | Website | tīmekļa vietne |
| J194312 | beichten | B2 | To confess | izsūdzēt grēkus |
| J939776 | charmant | B2 | Charming | burvīgs |
| J967805 | hegen | B2 | To harbour | lolot |
| J584560 | der Pfeil | B2 | Emotion | bulta |
| J542678 | die Heiligkeit | B2 | Holiness | svētums |
| J268805 | die Division | B2 | Division | divīzija |
| J466812 | der Bursche | B2 | Lad | puisis |
| J241045 | schmuggeln | B2 | To smuggle | kontrabandēt |
| J311271 | physisch | B2 | Physical | fizisks |
| J446025 | aufbauen | B2 | To build up | uzbūvēt |
| J207430 | loslegen | B2 | To get going | ķerties klāt |
| J169800 | der Tempel | B2 | Temple | templis |
| J799024 | der Sektor | B2 | Sector | sektors |
| J904282 | entschieden | B2 | Determined | apņēmīgs |
| J574686 | aufbewahren | B2 | To keep | glabāt |
| J126300 | deaktivieren | B2 | To deactivate | deaktivizēt |
| J241257 | diesmal | B2 | This time | šoreiz |
| J848006 | verflucht | B2 | Damned | nolādēts |
| J765012 | involvieren | B2 | To involve | iesaistīt |
| J554593 | die Einsamkeit | B2 | Loneliness | vientulība |
| J472475 | der Alkoholiker | B2 | Alcoholic | alkoholiķis |
| J856428 | die Ehrlichkeit | B2 | Honesty | godīgums |
| J700440 | der Komplize | B2 | Accomplice | līdzdalībnieks |
| J360768 | auslassen | B2 | To leave out | izlaist |
| J802474 | zuschlagen | B2 | To strike | iesist |
| J244932 | das Pony | B2 | Pony | ponijs |
| J229794 | recherchieren | B2 | To research | pētīt |
| J191216 | sicherlich | B2 | Certainly | noteikti |
| J460671 | der Herzinfarkt | B2 | Heart attack | infarkts |
| J344404 | die Konzentration | B2 | Concentration | koncentrēšanās |
| J908674 | die Mafia | B2 | Mafia | mafija |
| J149172 | der Anhang | B2 | Attachment | pielikums |
| J696018 | aufsetzen | B2 | To put on | uzlikt |
| J468329 | der Baseball | B2 | Baseball | beisbols |
| J582655 | zueinander | B2 | To each other | vienam pret otru |
| J838286 | durchgeknallt | B2 | Crazy | sajucis |
| J746525 | flirten | B2 | To flirt | flirtēt |
| J110009 | japanisch | B2 | Japanese | japāņu |
| J550659 | scannen | B2 | To scan | skenēt |
| J626883 | der Schurke | B2 | Villain | nelietis |
| J909155 | das Komitee | B2 | Committee | komiteja |
| J712990 | dahinter | B2 | Behind it | aiz tā |
| J641776 | pinkeln | B2 | To pee | čurāt |
| J167856 | ticken | B2 | To tick | tikšķēt |
| J934040 | das Profil | B2 | Profile | profils |
| J584738 | registrieren | B2 | To register | reģistrēt |
| J862227 | auffinden | B2 | To find | atrast |
| J123288 | spanisch | B2 | Spanish | spāņu |
| J430214 | die Ranch | B2 | Ranch | rančo |
| J697814 | hinlegen | B2 | To put down | nolikt |
| J931465 | die Sicht | B2 | Visibility | redzamība |
| J786263 | ausstehen | B2 | To stand | ciest |
| J278909 | der Diamant | B2 | Diamond | dimants |
| J755160 | besagen | B2 | To mean | nozīmēt |
| J633285 | die Uhrzeit | B2 | Time | pulksteņa laiks |
| J511517 | die Karre | B2 | Old banger | vecs auto |
| J529071 | sicherstellen | B2 | To ensure | nodrošināt |
| J762988 | der Bischof | B2 | Bishop | bīskaps |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J204861 | der Tiger | B2 | Tiger | tīģeris |
| J981253 | bereithalten | B2 | To keep ready | turēt gatavībā |
| J189326 | entfernt | B2 | Distant | attāls |
| J841875 | woanders | B2 | Somewhere else | kaut kur citur |
| J559520 | der Donut | B2 | Doughnut | virtulis |
| J961927 | die Formel | B2 | Formula | formula |
| J162586 | der Clown | B2 | Clown | klauns |
| J653331 | winzig | B2 | Tiny | sīks |
| J210074 | professionell | B2 | Professional | profesionāls |
| J140793 | verdorben | B2 | Spoiled | sabojāts |
| J795487 | der Pirat | B2 | Pirate | pirāts |
| J390041 | hurra | B2 | Hooray | urā |
| J403148 | die Korrektur | B2 | Correction | labojums |
| J926647 | der Terrorist | B2 | Terrorist | terorists |
| J151410 | wonach | B2 | For what | pēc kā |
| J438332 | der Jude | B2 | Jew | ebrejs |
| J369500 | die Medaille | B2 | Medal • medaļa | medaļa |
| J306064 | aufwecken | B2 | To wake up | pamodināt |
| J698535 | der Tumor | B2 | Tumour | audzējs |
| J377869 | beeindrucken | B2 | To impress | atstāt iespaidu |
| J809118 | das Angesicht | B2 | Face | seja |
| J856066 | der/das Dschungel | B2 | Jungle | džungļi |
| J589632 | der Albtraum | B2 | Nightmare | murgs |
| J316005 | das Kokain | B2 | Cocaine | kokaīns |
| J518707 | sichergehen | B2 | To make sure | pārliecināties |
| J894813 | erstechen | B2 | To stab to death | nodurt |
| J925646 | der/das Kilo | B2 | Kilo | kilograms |
| J408477 | das Ego | B2 | Ego | ego |
| J960337 | vorfahren | B2 | To drive up | piebraukt |
| J258664 | der Schwachsinn | B2 | Nonsense | muļķības |
| J723070 | der Knecht | B2 | Farmhand | kalps |
| J579520 | die Liga | B2 | League | līga |
| J747686 | der Araber | B2 | Arab | arābs |
| J431634 | stellvertretend | B2 | Deputy | vietnieka |
| J332864 | lesbisch | B2 | Lesbian | lesbisks |
| J487352 | reinlassen | B2 | To let in | ielaist |
| J152833 | der Farmer | B2 | Farmer | fermeris |
| J476229 | der Psychiater | B2 | Psychiatrist | psihiatrs |
| J661213 | der Knast | B2 | Jail | cietums |
| J888388 | absehen | B2 | To foresee | paredzēt |
| J127251 | die Reichweite | B2 | Reach | sniedzamība |
| J167002 | aushalten | B2 | To endure | izturēt |
| J276356 | erstellen | B2 | To create | izveidot |
| J783223 | verbannen | B2 | To banish | izraidīt |
| J601383 | der Flecken | B2 | Stain | traips |
| J755275 | hingehen | B2 | To go there | aiziet turp |
| J605457 | rausgehen | B2 | To go out | iziet ārā |
| J312311 | nirgendwohin | B2 | Nowhere | nekur |
| J222752 | schwindlig | B2 | Dizzy | reibonīgs |
| J213805 | ansonsten | B2 | Otherwise | citādi |
| J175873 | das Meeting | B2 | Meeting | sanāksme |
| J251340 | spanisch | B2 | Spanish • spāņu | spāņu |
| J838807 | zusammenhalten | B2 | To stick together | turēties kopā |
| J343121 | antik | B2 | Antique | antīks |
| J462866 | der Herrscher | B2 | Ruler | valdnieks |
| J962784 | die Info | B2 | Info | informācija |
| J274387 | arabisch | B2 | Arabic | arābu |
| J781926 | eklig | B2 | Disgusting | pretīgs |
