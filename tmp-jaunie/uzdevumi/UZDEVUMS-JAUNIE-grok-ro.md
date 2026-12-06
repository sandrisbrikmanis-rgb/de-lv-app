# UZDEVUMS: rumāņu (RO) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/ro.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — RUMĀŅU (RO).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds formā „a …” (a cumpăra); lietvārds nenoteiktajā formā bez artikla. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J319525 | kriegen | A1 | a primi | dabūt |
| J928907 | zahlen | A1 | proprietar | maksāt |
| J175596 | das Praktikum | A1 | stagiu | prakse |
| J387430 | die Auskunft | A1 | informație | uzziņa |
| J312209 | die Durchsage | A1 | anunț prin difuzor | paziņojums pa skaļruni |
| J370183 | das Hobby | A1 | hobby | hobijs |
| J327849 | mitkommen | A1 | a veni cu | nākt līdzi |
| J369426 | die Finnin | A1 | finlandeză | soma |
| J761946 | die Aussage | A1 | declarație | apgalvojums |
| J950786 | das Einzelzimmer | A1 | cameră single | vienvietīgs numurs |
| J995587 | das Ausland | A1 | estero | ārzemes |
| J991170 | der/die Erwachsene | A1 | adult | pieaugušais |
| J722191 | die Fahrkarte | A1 | bilet | braukšanas biļete |
| J556159 | mitbringen | A1 | a aduce | atnest līdzi |
| J151610 | der Arbeitsplatz | A1 | loc de muncă | darbavieta |
| J168185 | der Ausländer | A1 | străin | ārzemnieks |
| J608879 | der Vermieter | A1 | proprietar | izīrētājs |
| J260332 | die Zeitung | A1 | ziar | avīze |
| J880596 | minus | A1 | minus | mīnus |
| J604561 | woher | A1 | de unde | no kurienes |
| J925436 | wohin | A1 | dove | uz kurieni |
| J431021 | geöffnet | A1 | deschis | atvērts |
| J853499 | der Geburtsort | A1 | locul nașterii | dzimšanas vieta |
| J134469 | Finnland | A1 | Finlanda | Somija |
| J250025 | der Ausgang | A1 | ieșire | izeja |
| J652751 | hallo | A1 | salut | sveiki |
| J604553 | ausmachen | A1 | spegnere | izslēgt |
| J356995 | der Mexikaner | A1 | mexican | meksikānis |
| J806152 | das Doppelzimmer | A1 | cameră dublă | divvietīgs numurs |
| J893181 | ankreuzen | A1 | a bifa | atzīmēt ar krustiņu |
| J311823 | die Entschuldigung | A1 | scuză | atvainošanās |
| J889167 | später | A1 | mai târziu | vēlāk |
| J178376 | der Test | A1 | test | tests |
| J389105 | daneben | A1 | alături | blakus |
| J422653 | das Baby | A1 | bebeluș | zīdainis |
| J777781 | duschen | A1 | a face duș | iet dušā |
| J781618 | die Ansage | A1 | anunț | paziņojums |
| J827530 | wir | A1 | noi | mēs |
| J349494 | wohin | A1 | încotro | uz kurieni |
| J663484 | der Verkäufer | A1 | vânzător | pārdevējs |
| J332478 | geschlossen | A1 | închis | slēgts |
| J429014 | man | A1 | se | (vispārīgs teikuma priekšmets) |
| J946206 | die Oma | A1 | bunică | vecmāmiņa |
| J934326 | die Freizeit | A1 | timp liber | brīvais laiks |
| J822907 | der Ausflug | A1 | excursie | ekskursija |
| J536980 | die Praxis | A1 | cabinet medical | ārsta prakse |
| J830239 | abfliegen | A1 | a decola | izlidot |
| J559279 | der Familienname | A1 | nume de familie | uzvārds |
| J962104 | die Hausaufgabe | A1 | temă pentru acasă | mājasdarbs |
| J755446 | wohnen | A1 | a locui | dzīvot |
| J865184 | der Türke | A1 | turc | turks |
| J302350 | Mexiko | A1 | Mexic | Meksika |
| J531406 | der Ehemann | A1 | soț | vīrs |
| J712166 | die Wohnung | A1 | apartament | dzīvoklis |
| J848992 | zahlen | A1 | a plăti | maksāt |
| J986268 | das Studium | A1 | studii | studijas |
| J803569 | wunderbar | A1 | minunat | brīnišķīgs |
| J756129 | das Fahrrad | A1 | bicicletă | velosipēds |
| J791384 | der Hausmann | A1 | casnic | mājsaimnieks |
| J752452 | die Woche | A1 | săptămână | nedēļa |
| J107619 | das Geburtsjahr | A1 | anul nașterii | dzimšanas gads |
| J241695 | buchstabieren | A1 | a silabisi | nosaukt pa burtiem |
| J771976 | das Frühjahr | A1 | primăvară | pavasaris |
| J595171 | das Ausland | A1 | străinătate | ārzemes |
| J750233 | die Disco | A1 | discotecă | diskotēka |
| J132511 | überweisen | A1 | a transfera | pārskaitīt |
| J853025 | plus | A1 | plus | plus |
| J902786 | der Finne | A1 | finlandez | soms |
| J811582 | circa | A1 | circa | apmēram |
| J922009 | tschüss | A1 | pa | atā |
| J977956 | das Wort | A1 | cuvânt | vārds |
| J845424 | einkaufen | A1 | a face cumpărături | iepirkties |
| J350913 | danke | A1 | mulțumesc | paldies |
| J765229 | der/die Deutsche | A1 | german | vācietis |
| J242830 | die Ehefrau | A1 | soție | sieva |
| J760097 | aussehen | A1 | a arăta | izskatīties |
| J685275 | das Apartment | A1 | apartament | apartaments |
| J751201 | ausfüllen | A1 | a completa | aizpildīt |
| J551146 | ausmachen | A1 | a stinge | izslēgt |
| J875522 | der Opa | A1 | bunic | vectētiņš |
| J286188 | die Papiere | A1 | acte | dokumenti |
| J745518 | möchten | A1 | a dori | vēlēties |
| J941247 | Deutschland | A1 | Germania | Vācija |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J301693 | vorn | A2 | în față | priekšā |
| J953837 | der Ehepartner | A2 | soț | laulātais draugs |
| J951597 | die Wolke | A2 | nor | mākonis |
| J724914 | fotografieren | A2 | a fotografia | fotografēt |
| J244061 | das Wohnzimmer | A2 | sufragerie | dzīvojamā istaba |
| J146034 | kontrollieren | A2 | a controla | pārbaudīt |
| J936044 | das Konzert | A2 | concert | koncerts |
| J868124 | der Club | A2 | club | klubs |
| J206406 | die Zeitschrift | A2 | revistă | žurnāls |
| J741026 | basteln | A2 | a meșteri | meistarot |
| J488727 | chatten | A2 | a conversa online | čatot |
| J429441 | die Grippe | A2 | gripă | gripa |
| J684140 | der Schweizer | A2 | mecanic | šveicietis |
| J685178 | beantworten | A2 | a răspunde | atbildēt |
| J335089 | der Auszubildender | A2 | ucenic | māceklis |
| J119928 | der Stadtplan | A2 | harta orașului | pilsētas plāns |
| J645897 | das Stockwerk | A2 | etaj | stāvs |
| J261191 | die Geldbörse | A2 | portofel | maks |
| J949270 | der Mechaniker | A2 | mecanic | mehāniķis |
| J658880 | wenigstens | A2 | cel puțin | vismaz |
| J123578 | die Nudel | A2 | tăiței | nūdele |
| J942500 | das Quiz | A2 | concurs | viktorīna |
| J868931 | schweizerisch | A2 | elvețian | šveiciešu |
| J216304 | auspacken | A2 | a despacheta | izsaiņot |
| J663753 | der Angestellter | A2 | angajat | darbinieks |
| J447054 | typisch | A2 | tipic | tipisks |
| J557389 | Luxemburg | A2 | Luxemburg | Luksemburga |
| J431352 | surfen | A2 | a naviga | sērfot |
| J605918 | das Schlafzimmer | A2 | dormitor | guļamistaba |
| J614843 | fantastisch | A2 | fantastic | fantastisks |
| J867173 | buchen | A2 | a rezerva | rezervēt |
| J920429 | montags | A2 | lunea | pirmdienās |
| J756897 | die Gabel | A2 | furculiță | dakša |
| J729858 | der Österreicher | A2 | austriac | austrietis |
| J468027 | der Babysitter | A2 | bonă | aukle |
| J780678 | die Süßigkeiten | A2 | dulciuri | saldumi |
| J368096 | der Arbeitstag | A2 | zi de lucru | darbdiena |
| J200391 | luxemburgisch | A2 | luxemburghez | luksemburgiešu |
| J850991 | die Suppe | A2 | supă | zupa |
| J981934 | außer | A2 | în afară de | izņemot |
| J786732 | der Luxemburger | A2 | luxemburghez | luksemburgietis |
| J431505 | samstags | A2 | sâmbăta | sestdienās |
| J184823 | donnerstags | A2 | joia | ceturtdienās |
| J334560 | die Ausbildung | A2 | formare profesională | izglītība |
| J182165 | der Techniker | A2 | tehnician | tehniķis |
| J526390 | das Rezept | A2 | rețetă | recepte |
| J615735 | das Team | A2 | sfat | komanda |
| J958284 | planen | A2 | a planifica | plānot |
| J499918 | online | A2 | online | tiešsaistē |
| J411395 | der Zahn | A2 | dinte | zobs |
| J897759 | die Kenntnisse | A2 | cunoștințe | zināšanas |
| J618230 | das Festival | A2 | festival | festivāls |
| J529565 | das Team | A2 | echipă | komanda |
| J710732 | dienstags | A2 | marțea | otrdienās |
| J657358 | der Krankenpfleger | A2 | asistent medical | medbrālis |
| J569857 | ausgehen | A2 | a ieși | iziet (izklaidēties) |
| J979637 | blöd | A2 | prost | stulbs |
| J662021 | der Sportplatz | A2 | teren de sport | sporta laukums |
| J403373 | der/das Link | A2 | link | saite |
| J125089 | der Name | A2 | nume | vārds (personas) |
| J332937 | das Produkt | A2 | produs | produkts |
| J989344 | nächste | A2 | următor | nākamais |
| J516320 | diskutieren | A2 | a discuta | diskutēt |
| J846000 | wünschen | A2 | a dori | vēlēt |
| J771013 | der Workshop | A2 | atelier | darbnīca |
| J346654 | renovieren | A2 | a renova | remontēt |
| J659592 | super | A2 | super | lielisks |
| J745858 | österreichisch | A2 | austriac | austriešu |
| J702991 | das Radio | A2 | radio | radio |
| J486193 | witzig | A2 | amuzant | asprātīgs |
| J411442 | das Taschengeld | A2 | bani de buzunar | kabatas nauda |
| J683615 | der/das Blog | A2 | blog | blogs |
| J457576 | der Krimi | A2 | roman polițist | detektīvfilma |
| J693537 | der Witz | A2 | glumă | joks |
| J436984 | die Zahl | A2 | număr | skaitlis |
| J845528 | romantisch | A2 | romantic | romantisks |
| J735466 | stressig | A2 | stresant | saspringts |
| J630308 | der Supermarkt | A2 | supermarket | lielveikals |
| J194276 | der Fotoapparat | A2 | aparat foto | fotoaparāts |
| J736449 | hoffentlich | A2 | sper | cerams |
| J269907 | die Verspätung | A2 | întârziere | kavēšanās |
| J390956 | das Zelt | A2 | cort | telts |
| J496490 | zeigen | A2 | a arăta | rādīt |
| J617587 | der Handwerker | A2 | meseriaș | amatnieks |
| J437182 | raus | A2 | afară | ārā |
| J955617 | ausruhen | A2 | a se odihni | atpūsties |
| J452695 | das Poster | A2 | afiș | plakāts |
| J763418 | der Winter | A2 | iarnă | ziema |
| J381476 | das Zentrum | A2 | centru | centrs |
| J372064 | freitags | A2 | vinerea | piektdienās |
| J336478 | der/das Laptop | A2 | laptop | klēpjdators |
| J369273 | mittwochs | A2 | miercurea | trešdienās |
| J369795 | leidtun | A2 | a-i părea rău | būt žēl |
| J635351 | sympathisch | A2 | simpatic | simpātisks |
| J134630 | beenden | A2 | a termina | pabeigt |
| J372310 | der/das Blog | A2 | blog • blogs | blogs |
| J510034 | der Zettel | A2 | bilet | zīmīte |
| J392071 | das Tablet | A2 | tabletă | planšetdators |
| J524541 | der Rundgang | A2 | tur | apskates gājiens |
| J847794 | der Hamburger | A2 | hamburger | hamburgers |
| J950459 | die Ahnung | A2 | presimțire | nojauta |
| J541979 | der Motorroller | A2 | scuter | motorollers |
| J164801 | aufregend | A2 | palpitant | aizraujošs |
| J444361 | die Fundsachen | A2 | obiecte găsite | atrastās mantas |
| J203946 | preiswert | A2 | ieftin | izdevīgs |
| J605455 | der Tipp | A2 | sfat | padoms |
| J453155 | der Fahrplan | A2 | mers | kustības saraksts |
| J731178 | sonntags | A2 | duminica | svētdienās |
| J958226 | als | A2 | ca | kā |
| J945515 | der Schweizer | A2 | elvețian | šveicietis |
| J645954 | viermal | A2 | de patru ori | četras reizes |
| J893284 | typisch | A2 | iarnă | tipisks |
| J112615 | nebenan | A2 | alături | blakus |
| J221026 | das Projekt | A2 | proiect | projekts |
| J889329 | die Baustelle | A2 | șantier | būvlaukums |
| J111107 | komisch | A2 | ciudat | dīvains |
| J679106 | Europa | A2 | Europa | Eiropa |
| J100149 | der Polizist | A2 | polițist | policists |
| J524959 | die Ermäßigung | A2 | reducere | atlaide |
| J544216 | die Wurst | A2 | cârnat | desa |
| J823918 | ausgeben | A2 | a cheltui | tērēt |
| J548776 | der Zahn | A2 | de patru ori | zobs |
| J440920 | wirklich | A2 | într-adevăr | tiešām |
| J907478 | die Reinigung | A2 | curățătorie | ķīmiskā tīrītava |
| J471661 | das Produkt | A2 | în față | produkts |
| J482877 | die Ampel | A2 | semafor | luksofors |
| J708055 | sportlich | A2 | sportiv | sportisks |
| J705859 | der Wunsch | A2 | dorință | vēlēšanās |
| J683057 | der Star | A2 | vedetă | zvaigzne |
| J585649 | vorher | A2 | înainte | iepriekš |
| J533218 | der Umzug | A2 | mutare | pārcelšanās |
| J640833 | Österreich | A2 | Austria | Austrija |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J542626 | der Knödel | B1 | găluște | klimpa |
| J917279 | der Protest | B1 | protest | protests |
| J216147 | der Notruf | B1 | apel de urgență | ārkārtas izsaukums |
| J158932 | die Präsentation | B1 | prezentare | prezentācija |
| J330575 | taub | B1 | surd | kurls |
| J281255 | zuständig | B1 | competent | atbildīgs |
| J346032 | der Lerner | B1 | cursant | apguvējs |
| J720465 | der/die Tote | B1 | mort | mirušais |
| J211029 | der Anspruch | B1 | drept • prasība | prasība |
| J904704 | das Suchtmittel | B1 | substanță care creează dependență | atkarību izraisoša viela |
| J406155 | die Zahlung | B1 | plată | maksājums |
| J703023 | das Zertifikat | B1 | certificat | sertifikāts |
| J114118 | außen | B1 | afară | ārpusē |
| J107941 | die Reservierung | B1 | rezervare | rezervācija |
| J370551 | der Hersteller | B1 | producător | ražotājs |
| J682954 | ausschließen | B1 | a exclude | izslēgt |
| J221697 | das Trinkgeld | B1 | bacșiș | dzeramnauda |
| J886899 | das Netzwerk | B1 | rețea | tīkls |
| J153673 | feststehen | B1 | a fi sigur | būt noteiktam |
| J398137 | das Buffet | B1 | bufet | bufete |
| J773394 | der Betreuer | B1 | îngrijitor | aprūpētājs |
| J622555 | die Therapie | B1 | terapie | terapija |
| J681124 | korrigieren | B1 | nicăieri | labot |
| J129290 | die Überstunde | B1 | oră suplimentară | virsstunda |
| J246334 | die Halbpension | B1 | demipensiune | pusiepansija |
| J859416 | städtisch | B1 | municipal | pilsētas |
| J942214 | cool | B1 | mișto | forši |
| J619995 | sinnvoll | B1 | rațional | jēgpilns |
| J719644 | das Taschentuch | B1 | batistă | kabatlakats |
| J849413 | der Metzger | B1 | măcelar | miesnieks |
| J925093 | der Bikini | B1 | bikini | bikini |
| J862585 | die Zutaten | B1 | ingrediente | sastāvdaļas |
| J307253 | der Azubi | B1 | ucenic | māceklis |
| J312016 | der Wissenschaftler | B1 | om de știință | zinātnieks |
| J918009 | der Killer | B1 | ucigaș | slepkava |
| J350290 | das Dessert | B1 | desert | deserts |
| J418940 | die Umfrage | B1 | sondaggio | aptauja |
| J648385 | Tierpark | B1 | grădină zoologică | zooloģiskais dārzs |
| J603184 | das Mineralwasser | B1 | apă minerală | minerālūdens |
| J717669 | die Konkurrenz | B1 | concurență | konkurence |
| J334387 | vorhaben | B1 | a avea de gând | plānot |
| J388380 | regional | B1 | regional | reģionāls |
| J812526 | der Umweltschutz | B1 | protecția mediului | vides aizsardzība |
| J777703 | abwaschen | B1 | a spăla vasele | mazgāt traukus |
| J928623 | pauschal | B1 | global | kopumā |
| J492503 | das Hilfsmittel | B1 | mijloc auxiliar | palīglīdzeklis |
| J874535 | Ostsee | B1 | Marea Baltică | Baltijas jūra |
| J127876 | die Gitarre | B1 | chitară | ģitāra |
| J649276 | das Erlebnis | B1 | experiență | piedzīvojums |
| J435706 | der Intensivkurs | B1 | curs intensiv | intensīvais kurss |
| J460736 | reduzieren | B1 | a reduce | samazināt |
| J306624 | die Milliarde | B1 | miliard | miljards |
| J688652 | der Moderator | B1 | prezentator | vadītājs (raidījuma) |
| J119724 | unheimlich | B1 | sinistru | baismīgs |
| J544666 | installieren | B1 | a instala | instalēt |
| J919166 | anschaffen | B1 | a achiziționa | iegādāties |
| J720279 | anerkennen | B1 | a recunoaște | atzīt |
| J840298 | anzeigen | B1 | a denunța | ziņot (policijai) |
| J944590 | die Planung | B1 | planificare | plānošana |
| J266369 | die Infektion | B1 | infecție | infekcija |
| J382979 | schminken | B1 | a se machia | grimēties |
| J480550 | der Übersetzer | B1 | traducător | tulkotājs |
| J943713 | ausreichend | B1 | suficient | pietiekams |
| J682433 | Ukraine | B1 | Ucraina | Ukraina |
| J572747 | der Steward | B1 | steward | stjuarts |
| J411983 | der Migrant | B1 | migrant | migrants |
| J147156 | das Golfspiel | B1 | partidă de golf | golfa spēle |
| J245485 | hinweisen | B1 | a atrage atenția | norādīt |
| J926261 | der/die Studierende | B1 | student | students |
| J540748 | twittern | B1 | a posta pe Twitter | tvītot |
| J809921 | türkisch | B1 | turcesc | turku |
| J174758 | soviel | B1 | din câte | cik |
| J606187 | die Migration | B1 | migrație | migrācija |
| J282474 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J967392 | die Verabredung | B1 | întâlnire | tikšanās |
| J210202 | ausfallen | B1 | a se anula | nenotikt |
| J840105 | der Einfall | B1 | idee | ideja |
| J117376 | die Broschüre | B1 | broșură • brošūra | brošūra |
| J306991 | die Vermittlung | B1 | mediere | starpniecība |
| J760716 | der Akku | B1 | acumulator | akumulators |
| J599316 | die Betriebsrätin | B1 | membră a consiliului salariaților | uzņēmuma padomes locekle |
| J644724 | die Fantasie | B1 | imaginație | fantāzija |
| J136407 | worüber | B1 | despre ce | par ko |
| J724980 | die Software | B1 | software | programmatūra |
| J197727 | strafbar | B1 | pedepsibil | sodāms |
| J587945 | abonnieren | B1 | a se abona | abonēt |
| J166162 | die Ausnahme | B1 | excepție | izņēmums |
| J392639 | die Berufsschule | B1 | școală profesională | arodskola |
| J330484 | abwärts | B1 | în jos | lejup |
| J559299 | öfter | B1 | mai des | biežāk |
| J709282 | der Pfleger | B1 | îngrijitor | kopējs |
| J998879 | die Mathe | B1 | matematică | matemātika |
| J689369 | das Verständnis | B1 | înțelegere | sapratne |
| J777916 | mittags | B1 | la prânz | pusdienlaikā |
| J473377 | der Swimmingpool | B1 | piscină | peldbaseins |
| J794324 | die Besprechung | B1 | ședință | apspriede |
| J245967 | verpflegen | B1 | a hrăni | ēdināt |
| J712275 | der Ketschup | B1 | ketchup | kečups |
| J600309 | vermissen | B1 | a-i fi dor de | ilgoties |
| J490910 | vormittags | B1 | dimineața | priekšpusdienā |
| J202796 | betreuen | B1 | a îngriji | aprūpēt |
| J877442 | die Wolle | B1 | lână | vilna |
| J492033 | unterschiedlich | B1 | diferit | atšķirīgs |
| J680569 | der/das Terminal | B1 | terminal | terminālis |
| J171570 | der Trend | B1 | tendință | tendence |
| J554539 | das Sandwich | B1 | sandviș | sviestmaize |
| J972063 | ungewöhnlich | B1 | neobișnuit | neparasts |
| J554130 | alternativ | B1 | alternativ | alternatīvs |
| J924898 | der Kontinent | B1 | continent | kontinents |
| J625406 | die Terrasse | B1 | terasă | terase |
| J806143 | genauso | B1 | la fel | tieši tāpat |
| J193957 | die Vermietung | B1 | închiriere | izīrēšana |
| J700723 | nirgendwo | B1 | nicăieri | nekur |
| J880025 | ausrichten | B1 | a transmite | nodot (ziņu) |
| J741116 | die Übersetzung | B1 | traducere | tulkojums |
| J479223 | die Fachfrau | B1 | specialistă | speciāliste |
| J336401 | der Laster | B1 | calculator | kravas automašīna |
| J366163 | vergnügt | B1 | vesel | jautrs |
| J873334 | wohl | B1 | a opera | laikam |
| J441030 | der Kursleiter | B1 | profesor de curs | kursa vadītājs |
| J417079 | die Broschüre | B1 | broșură | brošūra |
| J648388 | maximal | B1 | maximum | maksimāli |
| J183515 | beantragen | B1 | a solicita | pieprasīt |
| J871024 | kaputtmachen | B1 | a strica | salauzt |
| J199601 | geschieden | B1 | divorțat | šķīries |
| J585060 | überprüfen | B1 | a verifica | pārbaudīt |
| J961447 | der Profi | B1 | profesionist | profesionālis |
| J481312 | befriedigend | B1 | satisfăcător | apmierinošs |
| J887733 | die Aushilfe | B1 | lucrător temporar | palīgstrādnieks |
| J841169 | nützen | B1 | a folosi | noderēt |
| J475202 | Schweiz | B1 | Elveția | Šveice |
| J233138 | konsumieren | B1 | a consuma | patērēt |
| J619107 | der Tourismus | B1 | turism | tūrisms |
| J827567 | selber | B1 | singur | pats |
| J312539 | verliebt | B1 | îndrăgostit | iemīlējies |
| J643540 | erkältet | B1 | răcit | saaukstējies |
| J647483 | die Struktur | B1 | a verifica | struktūra |
| J251524 | gucken | B1 | a se uita | skatīties |
| J973480 | der Strafzettel | B1 | amendă | soda kvīts |
| J189131 | die Trennung | B1 | despărțire | šķiršanās |
| J712553 | die Forschung | B1 | cercetare | pētniecība |
| J634175 | die Fitness | B1 | fitness | fitness |
| J136426 | realistisch | B1 | realist | reālistisks |
| J178569 | die Annonce | B1 | anunț | sludinājums |
| J125176 | die Show | B1 | spectacol | šovs |
| J893743 | die Wirtschaft | B1 | economie | saimniecība |
| J939440 | rauf | B1 | sus | augšā |
| J302749 | das Alphabet | B1 | alfabet | alfabēts |
| J229976 | wohl | B1 | probabil | laikam |
| J267692 | die Entscheidung | B1 | decizie | lēmums |
| J564119 | die Unterstützung | B1 | sprijin | atbalsts |
| J524372 | hinterher | B1 | după aceea | pēc tam |
| J514623 | ausreichen | B1 | a ajunge | pietikt |
| J424702 | die Zweitsprache | B1 | a doua limbă | otrā valoda |
| J160315 | die Kommunikation | B1 | comunicare | saziņa |
| J933607 | die Überweisung | B1 | transfer bancar | pārskaitījums |
| J979316 | die Fortbildung | B1 | perfecționare | kvalifikācijas celšana |
| J536613 | mailen | B1 | a trimite un e-mail | sūtīt e-pastu |
| J798220 | der Architekt | B1 | arhitect | arhitekts |
| J534177 | die Mittelschule | B1 | gimnaziu | vidusskola |
| J241012 | das Müsli | B1 | musli | musli |
| J907277 | national | B1 | național | nacionāls |
| J144148 | garantieren | B1 | a garanta | garantēt |
| J304079 | traditionell | B1 | tradițional | tradicionāls |
| J103212 | tanken | B1 | a alimenta | uzpildīt degvielu |
| J423708 | die Personalien | B1 | date personale | personas dati |
| J161626 | die Zeugin | B1 | martoră | lieciniece |
| J150565 | der Abfalleimer | B1 | coș de gunoi | atkritumu tvertne |
| J131284 | das Haustier | B1 | animal de companie | mājdzīvnieks |
| J210976 | zählen | B1 | a număra | skaitīt |
| J176031 | die Wirkung | B1 | efect | iedarbība |
| J771159 | die Überzeugung | B1 | convingere | pārliecība |
| J693543 | das Mountainbike | B1 | bicicletă de munte | kalnu velosipēds |
| J723686 | die Vollzeit | B1 | normă întreagă | pilna slodze |
| J201871 | die Badewanne | B1 | cadă | vanna |
| J630185 | der Beleg | B1 | chitanță | čeks |
| J842957 | der Verbrecher | B1 | infractor | noziedznieks |
| J995562 | voneinander | B1 | unul de altul | vienam no otra |
| J278044 | das Wörterbuch | B1 | dicționar | vārdnīca |
| J389216 | der Pinguin | B1 | pinguin | pingvīns |
| J545244 | der Praktikant | B1 | stagiar | praktikants |
| J391787 | die Mülltonne | B1 | pubelă | atkritumu konteiners |
| J767054 | zelten | B1 | a campa | dzīvot teltī |
| J766659 | zumindest | B1 | cel puțin | vismaz |
| J961508 | viertens | B1 | în al patrulea rând | ceturtkārt |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J685410 | okay | B1 | bine | labi |
| J140844 | das Modul | B1 | modul | modulis |
| J456339 | ausländisch | B1 | străin | ārzemju |
| J275360 | die Zustimmung | B1 | acord | piekrišana |
| J514570 | die Zeile | B1 | rând | rinda |
| J528024 | der Hausmeister | B1 | administrator | apsaimniekotājs |
| J782972 | das Lexikon | B1 | enciclopedie | enciklopēdija |
| J214624 | aufschreiben | B1 | a nota | pierakstīt |
| J312707 | die Rückmeldung | B1 | feedback | atgriezeniskā saite |
| J201710 | zentral | B1 | central | centrāls |
| J911606 | der Sozialarbeiter | B1 | asistent social | sociālais darbinieks |
| J974397 | neulich | B1 | recent | nesen |
| J230015 | schick | B1 | elegant | elegants |
| J698420 | bloggen | B1 | a scrie pe blog | rakstīt blogu |
| J429986 | normalerweise | B1 | în mod normal | parasti |
| J708921 | der Unternehmer | B1 | antreprenor | uzņēmējs |
| J214806 | fair | B1 | corect | godīgs |
| J301565 | auseinander | B1 | despărțiți | šķirti |
| J981169 | sämtliche | B1 | toți | visi |
| J620310 | die Zahncreme | B1 | pastă de dinți | zobu pasta |
| J207665 | zugänglich | B1 | accesibil | pieejams |
| J517580 | das Studio | B1 | studio | studija |
| J245551 | tippen | B1 | a tasta | rakstīt (uz tastatūras) |
| J730031 | spazieren | B1 | a se plimba | pastaigāties |
| J493759 | der Bauernhof | B1 | fermă | lauku sēta |
| J336621 | zusagen | B1 | a accepta | piekrist |
| J434996 | inklusive | B1 | inclusiv | ieskaitot |
| J233103 | digital | B1 | digital | digitāls |
| J354098 | die Akademie | B1 | academie | akadēmija |
| J885327 | ernsthaft | B1 | serios | nopietns |
| J932697 | virtuell | B1 | Bundestag | virtuāls |
| J257860 | jeweils | B1 | de fiecare dată | katrreiz |
| J788582 | die Mahnung | B1 | somație | atgādinājums (par parādu) |
| J990569 | der Spot | B1 | spot publicitar | reklāmas klips |
| J338149 | zukünftig | B1 | viitor | nākotnes |
| J301652 | sodass | B1 | astfel încât | tā ka |
| J859037 | die Recherche | B1 | documentare | izpēte |
| J249677 | die Forderung | B1 | cerere | prasība |
| J138097 | die Einzahlung | B1 | depunere | iemaksa |
| J761339 | abheben | B1 | a retrage | izņemt (naudu) |
| J672539 | die Betreuung | B1 | îngrijire | aprūpe |
| J610546 | die Ausgabe | B1 | ediție | izdevums |
| J325839 | tagsüber | B1 | în timpul zilei | dienā |
| J994627 | wütend | B1 | furios | nikns |
| J620949 | ausschließlich | B1 | exclusiv | tikai |
| J945908 | das Mobiltelefon | B1 | telefon mobil | mobilais tālrunis |
| J151989 | die Bestätigung | B1 | confirmare | apstiprinājums |
| J364413 | die Biologie | B1 | biologie | bioloģija |
| J128773 | der Nationalfeiertag | B1 | zi națională | valsts svētki |
| J538493 | gleichfalls | B1 | asemenea | tāpat arī jums |
| J619135 | präsentieren | B1 | a prezenta | prezentēt |
| J819466 | die Kneipe | B1 | cârciumă | krogs |
| J201189 | die Arbeitsstelle | B1 | loc de muncă | darbavieta |
| J861127 | die Realität | B1 | realitate | realitāte |
| J949352 | der Manager | B1 | manager | menedžeris |
| J134260 | die Technologie | B1 | tehnologie | tehnoloģija |
| J396724 | die Zange | B1 | clește | knaibles |
| J331236 | der Lift | B1 | lift | lifts |
| J448018 | worum | B1 | despre ce | par ko |
| J166275 | ukrainisch | B1 | ucrainean | ukraiņu |
| J730861 | runterwerfen | B1 | a arunca jos | nomest lejā |
| J284491 | farbig | B1 | colorat | krāsains |
| J804143 | das Cola | B1 | cola | kola |
| J128143 | die Zahnbürste | B1 | periuță de dinți | zobu birste |
| J100972 | die Teilzeit | B1 | jumătate de normă | nepilna slodze |
| J430010 | die Theorie | B1 | teorie | teorija |
| J435418 | interkulturell | B1 | intercultural | starpkultūru |
| J168882 | die Umfrage | B1 | sondaj | aptauja |
| J588134 | die Wiederholung | B1 | repetare | atkārtojums |
| J218255 | der Anrufbeantworter | B1 | robot telefonic | automātiskais atbildētājs |
| J304642 | hochladen | B1 | a încărca | augšupielādēt |
| J977454 | irgendwann | B1 | cândva | kādreiz |
| J750825 | die Anwältin | B1 | avocată | advokāte |
| J566078 | das Golf | B1 | golf | golfs |
| J992970 | das Jahrtausend | B1 | mileniu | gadu tūkstotis |
| J271556 | ängstlich | B1 | fricos | bailīgs |
| J599094 | das Smartphone | B1 | smartphone | viedtālrunis |
| J585457 | der Bürgermeister | B1 | primar | mērs |
| J261467 | anschließen | B1 | a conecta | pieslēgt |
| J331277 | die Wissenschaft | B1 | știință | zinātne |
| J835152 | die Struktur | B1 | structură | struktūra |
| J501068 | die Türkei | B1 | Turcia | Turcija |
| J273938 | die Übernachtung | B1 | cazare | nakšņošana |
| J898567 | der Wirt | B1 | hangiu | krodzinieks |
| J448107 | die Trennung | B1 | îngrijitor | šķiršanās |
| J438497 | die Fortsetzung | B1 | continuare | turpinājums |
| J442092 | wahnsinnig | B1 | nebun | traks |
| J890190 | der Kopierer | B1 | copiator | kopētājs |
| J683455 | der Fachmann | B1 | specialist | speciālists |
| J694894 | die Reklame | B1 | reclamă | reklāma |
| J521924 | anschnallen | B1 | a-și pune centura | piesprādzēties |
| J863160 | waagerecht | B1 | orizontal | horizontāls |
| J810462 | flexibel | B1 | flexibil | elastīgs |
| J178638 | der Zeitpunkt | B1 | moment | brīdis |
| J395139 | die Förderung | B1 | sprijin | atbalsts |
| J265293 | der Ingenieur | B1 | inginer | inženieris |
| J505821 | der Transport | B1 | transport | transports |
| J228470 | das Souvenir | B1 | suvenir | suvenīrs |
| J325254 | die Uniform | B1 | uniformă | uniforma |
| J814797 | strafbar | B1 | mobilitate | sodāms |
| J638468 | anschnallen | B1 | allacciare la cintura | piesprādzēties |
| J383566 | das Forum | B1 | forum | forums |
| J985219 | konservativ | B1 | conservator | konservatīvs |
| J110141 | voraussichtlich | B1 | probabil | paredzams |
| J310128 | das Waschmittel | B1 | detergent | mazgāšanas līdzeklis |
| J811805 | das Tram | B1 | tramvai | tramvajs |
| J903404 | die Couch | B1 | canapea | dīvāns |
| J941846 | der Kloß | B1 | gnocco | klimpa |
| J204692 | dauernd | B1 | mereu | nepārtraukti |
| J503925 | die Diskothek | B1 | discotecă | diskotēka |
| J673960 | selber | B1 | da solo | pats |
| J737592 | der Kloß | B1 | găluște | klimpa |
| J637376 | der/die Kranke | B1 | bolnav | slimnieks |
| J325389 | der Profisportler | B1 | sportiv profesionist | profesionāls sportists |
| J678751 | das Verkehrszeichen | B1 | indicator rutier | ceļa zīme |
| J687680 | die Wunde | B1 | rană | brūce |
| J933702 | passiv | B1 | pasiv | pasīvs |
| J250089 | die Tradition | B1 | tradiție | tradīcija |
| J853927 | lila | B1 | mov | violets |
| J852408 | die Enttäuschung | B1 | dezamăgire | vilšanās |
| J862553 | hupen | B1 | a claxona | taurēt |
| J888191 | die Reportage | B1 | reportaj | reportāža |
| J750205 | die Begründung | B1 | motivare | pamatojums |
| J577846 | wiederholt | B1 | în repetate rânduri | atkārtoti |
| J923724 | der Faktor | B1 | factor | faktors |
| J367048 | vorhaben | B1 | calificare | plānot |
| J375992 | der Zeitpunkt | B1 | moment • brīdis | brīdis |
| J452064 | spätestens | B1 | cel târziu | vēlākais |
| J382116 | die Sauce | B1 | sos | mērce |
| J311391 | der Wohnort | B1 | domiciliu | dzīvesvieta |
| J950887 | die Veranstaltung | B1 | eveniment | pasākums |
| J444008 | das Prost | B1 | noroc | prieka! |
| J772216 | zahlreich | B1 | numeros | daudzi |
| J879632 | zusätzlich | B1 | suplimentar | papildu |
| J505807 | zurechtkommen | B1 | a se descurca | tikt galā |
| J526552 | der Tagesablauf | B1 | programul zilei | dienas kārtība |
| J184745 | die Integration | B1 | integrare | integrācija |
| J161570 | begeistert | B1 | entuziasmat | sajūsmināts |
| J979248 | das Cola | B1 | cola • kola | kola |
| J983339 | der Song | B1 | cântec | dziesma |
| J575292 | die Distanz | B1 | distanță | attālums |
| J598723 | live | B1 | în direct | tiešraidē |
| J774368 | ansprechen | B1 | a aborda | uzrunāt |
| J567984 | zugehen | B1 | a se petrece | notikt |
| J305578 | die Wanderung | B1 | drumeție | pārgājiens |
| J899387 | das Girokonto | B1 | cont curent | norēķinu konts |
| J876308 | der Rabatt | B1 | reducere | atlaide |
| J842651 | theoretisch | B1 | teoretic | teorētisks |
| J742618 | virtuell | B1 | virtual | virtuāls |
| J853450 | zuschauen | B1 | a privi | skatīties |
| J845615 | ankündigen | B1 | a anunța | paziņot |
| J635577 | begrenzt | B1 | a spăla vasele | ierobežots |
| J439974 | der Bundeskanzler | B1 | cancelar federal | federālais kanclers |
| J535266 | vorne | B1 | în față | priekšā |
| J841322 | begrenzt | B1 | limitat | ierobežots |
| J723908 | der Ausdruck | B1 | expresie • izteiciens | izteiciens |
| J682829 | Wunder | B1 | minune | brīnums |
| J484841 | gewöhnt | B1 | obișnuit | pieradis |
| J317648 | der Anbieter | B1 | furnizor | pakalpojumu sniedzējs |
| J674059 | spüren | B1 | a simți | sajust |
| J461025 | die Metropole | B1 | metropolă | metropole |
| J828330 | die Erhöhung | B1 | creștere | paaugstinājums |
| J388508 | der Umtausch | B1 | schimb | apmaiņa |
| J961873 | die Lehrstelle | B1 | loc de ucenicie | mācekļa vieta |
| J511655 | abmachen | B1 | a conveni | vienoties |
| J101321 | kopieren | B1 | a copia | kopēt |
| J525946 | abbiegen | B1 | a coti | nogriezties |
| J844676 | stilistisch | B1 | stilistic | stilistisks |
| J374825 | der Zeuge | B1 | martor | liecinieks |
| J929663 | finanziell | B1 | financiar | finansiāls |
| J965046 | das Abo | B1 | abonament | abonements |
| J505072 | die Erholung | B1 | odihnă | atpūta |
| J910452 | beruflich | B1 | profesional | profesionāls |
| J737096 | voraussichtlich | B1 | presumibilmente | paredzams |
| J383365 | einschließlich | B1 | inclusiv | ieskaitot |
| J542484 | vorhin | B1 | adineauri | nupat |
| J861138 | der Friede | B1 | pace | miers |
| J753985 | statistisch | B1 | statistic | statistisks |
| J192143 | der Antwortbogen | B1 | foaie de răspunsuri | atbilžu lapa |
| J320622 | absolut | B1 | absolut | absolūti |
| J503975 | zuordnen | B1 | a atribui | piekārtot |
| J950408 | garantieren | B1 | garantire | garantēt |
| J952587 | ausreichen | B1 | rând | pietikt |
| J823202 | zerstören | B1 | a distruge | iznīcināt |
| J509680 | verschmutzen | B1 | a polua | piesārņot |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J870819 | der Alltag | B1 | viață de zi cu zi | ikdiena |
| J497166 | der Geldautomat | B1 | bancomat | bankomāts |
| J247032 | aufwachen | B1 | a se trezi | pamosties |
| J898244 | die Jugendherberge | B1 | han pentru tineret | jauniešu viesnīca |
| J246841 | das Steak | B1 | friptură | steiks |
| J347266 | rechtlich | B1 | juridic | juridisks |
| J576206 | staubsaugen | B1 | a da cu aspiratorul | sūkt putekļus |
| J516746 | der Snack | B1 | gustare | uzkoda |
| J385793 | der Kunststoff | B1 | plastic | plastmasa |
| J636989 | die Feuerwehr | B1 | pompieri | ugunsdzēsēji |
| J545448 | die Schulden | B1 | datorii | parādi |
| J880774 | der Klick | B1 | clic | klikšķis |
| J803158 | die Steckdose | B1 | priză | kontaktligzda |
| J921468 | die Fußgängerzone | B1 | zonă pietonală | gājēju zona |
| J609568 | chic | B1 | elegant | elegants |
| J975109 | die Müllabfuhr | B1 | colectarea gunoiului | atkritumu izvešana |
| J460345 | der Krankenwagen | B1 | ambulanță | ātrā palīdzība |
| J686739 | der Elefant | B1 | elefant | zilonis |
| J337099 | das Abonnement | B1 | abonament | abonements |
| J713950 | das Kennzeichen | B1 | număr de înmatriculare | numura zīme |
| J812496 | kritisch | B1 | critic | kritisks |
| J625305 | Reform | B1 | reformă | reforma |
| J314102 | die Tastatur | B1 | tastatură | tastatūra |
| J793676 | das Golfspiel | B1 | partidă de golf • golfa spēle | golfa spēle |
| J200442 | die Überraschung | B1 | surpriză | pārsteigums |
| J251304 | die Qualifikation | B1 | calificare | kvalifikācija |
| J763604 | die Ausfahrt | B1 | ieșire | izbrauktuve |
| J224207 | violett | B1 | violet | violets |
| J779128 | operieren | B1 | a opera | operēt |
| J183015 | die Klassenarbeit | B1 | lucrare de control | kontroldarbs |
| J621132 | Medien | B1 | mass-media | plašsaziņas līdzekļi |
| J199806 | anhaben | B1 | a purta | būt mugurā |
| J430793 | die DVD | B1 | DVD | DVD |
| J897739 | der Verlierer | B1 | învins | zaudētājs |
| J286065 | die Grafik | B1 | grafică | grafika |
| J154475 | der Ausdruck | B1 | expresie | izteiciens |
| J850838 | jederzeit | B1 | oricând | jebkurā laikā |
| J160806 | der Einbrecher | B1 | spărgător | kramplauzis |
| J925786 | feucht | B1 | umed | mitrs |
| J704125 | genehmigen | B1 | a aproba | atļaut |
| J254171 | der Schreck | B1 | spaimă | izbīlis |
| J686626 | der Bundespräsident | B1 | președinte federal | federālais prezidents |
| J715946 | siezen | B1 | a spune dumneavoastră | uzrunāt ar „Sie” |
| J734149 | der Wohnsitz | B1 | reședință | dzīvesvieta (deklarētā) |
| J137141 | die Entlassung | B1 | concediere | atlaišana |
| J786205 | die Methode | B1 | metodă | metode |
| J445960 | ausdrucken | B1 | a imprima | izdrukāt |
| J324349 | entsorgen | B1 | a elimina | utilizēt |
| J904950 | salzig | B1 | sărat | sāļš |
| J706940 | googeln | B1 | a căuta pe Google | meklēt Google |
| J382969 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J768955 | das Amt | B1 | oficiu | iestāde |
| J754403 | das Hühnchen | B1 | pui | cālis |
| J547305 | das Zeichen | B1 | semn | zīme |
| J606745 | die Unterlagen | B1 | documente | dokumenti |
| J503995 | einzahlen | B1 | a depune | iemaksāt |
| J528710 | der Anspruch | B1 | drept | prasība |
| J536102 | speziell | B1 | special | īpašs |
| J900654 | der Ukrainer | B1 | ucrainean | ukrainis |
| J426023 | minimal | B1 | minim | minimāls |
| J380891 | die Rufnummer | B1 | număr de telefon | tālruņa numurs |
| J638777 | der Laster | B1 | camion | kravas automašīna |
| J174006 | Daten | B1 | date | dati |
| J674101 | der Einbruch | B1 | spargere | ielaušanās |
| J155276 | die Nachhilfe | B1 | meditații | privātstundas |
| J314428 | die Statistik | B1 | statistică | statistika |
| J454303 | umso | B1 | cu atât mai | jo |
| J797481 | dekorieren | B1 | a decora | dekorēt |
| J422404 | der Radfahrer | B1 | biciclist | velosipēdists |
| J198488 | der Rechner | B1 | calculator | dators |
| J557334 | korrigieren | B1 | a corecta | labot |
| J840254 | der/das Plastik | B1 | plastic | plastmasa |
| J849929 | die Mobilität | B1 | mobilitate | mobilitāte |
| J200881 | der Gehsteig | B1 | trotuar | ietve |
| J727386 | die Kindertagesstätte | B1 | grădiniță | bērnudārzs |
| J495039 | betrunken | B1 | beat | piedzēries |
| J830310 | die Plattform | B1 | platformă | platforma |
| J480074 | die Bedienungsanleitung | B1 | instrucțiuni de utilizare | lietošanas instrukcija |
| J299027 | die Zeichnung | B1 | desen | zīmējums |
| J179412 | der Mieter | B1 | chiriaș | īrnieks |
| J469080 | fällig | B1 | scadent | maksājams |
| J589148 | wirken | B1 | a acționa | iedarboties |
| J503628 | das Tennis | B1 | tenis | teniss |
| J197042 | der Respekt | B1 | respect | cieņa |
| J645670 | der Minister | B1 | ministru | ministrs |
| J883163 | die City | B1 | centrul orașului | pilsētas centrs |
| J587096 | die Versichertenkarte | B1 | card de asigurat | apdrošināšanas karte |
| J196566 | die Unterhaltung | B1 | conversație | saruna |
| J680663 | das Kraftfahrzeug | B1 | autovehicul | mehāniskais transportlīdzeklis |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J718866 | schwedisch | B2 | suedez | zviedru |
| J188459 | der Feigling | B2 | laș | gļēvulis |
| J526440 | das Pfund | B2 | liră | mārciņa |
| J116104 | der Flieger | B2 | avion | lidmašīna |
| J612711 | der Kumpel | B2 | amic | draugs |
| J653074 | wollen | B2 | a vrea | gribēt |
| J274944 | weiterleben | B2 | a trăi mai departe | dzīvot tālāk |
| J492243 | zukommen | B2 | a se apropia | tuvoties |
| J269745 | futtern | B2 | a mânca | ēst (sarunvalodā) |
| J553619 | herumlaufen | B2 | a umbla | staigāt apkārt |
| J172543 | die Trompete | B2 | trompetă | trompete |
| J791217 | das Motto | B2 | motto | devīze |
| J477626 | die Wirklichkeit | B2 | realitate | īstenība |
| J324066 | das Set | B2 | set | komplekts |
| J599575 | der Informant | B2 | informator | informators |
| J246792 | die Uhrzeit | B2 | ora | pulksteņa laiks |
| J306031 | der Papa | B2 | tată | tētis |
| J482008 | jedermann | B2 | oricine | ikviens |
| J316052 | der/das Radar | B2 | radar | radars |
| J963769 | der Bandit | B2 | bandit | bandīts |
| J492905 | die Vision | B2 | viziune | vīzija |
| J139006 | der Produzent | B2 | producător | producents |
| J324575 | weiterhin | B2 | în continuare | arī turpmāk |
| J362953 | widerfahren | B2 | a i se întâmpla | notikt (ar kādu) |
| J511892 | die Folter | B2 | tortură | spīdzināšana |
| J251795 | das Turnier | B2 | turneu | turnīrs |
| J743602 | zusammenarbeiten | B2 | a colabora | sadarboties |
| J338949 | erstklassig | B2 | de primă clasă | pirmklasīgs |
| J389304 | lausig | B2 | jalnic | nožēlojams |
| J147019 | wiederhaben | B2 | a recupera | dabūt atpakaļ |
| J827898 | besorgt | B2 | îngrijorat | norūpējies |
| J193429 | der Albtraum | B2 | coșmar | murgs |
| J265091 | hierbleiben | B2 | a rămâne aici | palikt šeit |
| J815030 | der Dolch | B2 | pumnal | duncis |
| J983665 | ablaufen | B2 | a se desfășura | noritēt |
| J147976 | sehnen | B2 | a tânji | ilgoties |
| J566037 | die Galaxie | B2 | galaxie | galaktika |
| J214199 | vorwerfen | B2 | a reproșa | pārmest |
| J267219 | schnallen | B2 | a pricepe | saprast (sarunvalodā) |
| J571143 | der Leutnant | B2 | locotenent | leitnants |
| J179986 | medizinisch | B2 | medical | medicīnisks |
| J814609 | armselig | B2 | jalnic | nožēlojams |
| J614347 | der Kommandant | B2 | comandant | komandieris |
| J222916 | winzig | B2 | minuscul | sīks |
| J660499 | weswegen | B2 | de ce | kāpēc |
| J841496 | klassisch | B2 | clasic | klasisks |
| J275624 | klarmachen | B2 | a lămuri | izskaidrot |
| J222745 | wiederkommen | B2 | a reveni | atnākt atpakaļ |
| J212014 | das Ross | B2 | cal | zirgs |
| J602093 | anonym | B2 | anonim | anonīms |
| J971551 | abwischen | B2 | a șterge | noslaucīt |
| J380947 | rauskriegen | B2 | a afla | izdibināt |
| J973144 | der Gestank | B2 | duhoare | smirdoņa |
| J189533 | vorgeben | B2 | a pretinde | izlikties |
| J674686 | beim | B2 | la | pie (bei + dem) |
| J676830 | der Kommunist | B2 | comunist | komunists |
| J931451 | ausrauben | B2 | a jefui | aplaupīt |
| J187125 | kichern | B2 | a chicoti | ķiķināt |
| J220211 | der Kaiser | B2 | împărat | ķeizars |
| J301289 | zufolge | B2 | potrivit | saskaņā ar |
| J268380 | lutschen | B2 | a suge | sūkāt |
| J474619 | der Kommunist | B2 | comunist • komunists | komunists |
| J759929 | sacht | B2 | încet | viegli |
| J960987 | der Marsch | B2 | marcia | maršs |
| J682513 | technisch | B2 | tehnic | tehnisks |
| J558354 | erstellen | B2 | a întocmi | izveidot |
| J107834 | das Dynamit | B2 | dinamită | dinamīts |
| J535247 | japanisch | B2 | japonez | japāņu |
| J792454 | der Stopp | B2 | oprire | stop |
| J554425 | wiedererkennen | B2 | a recunoaște | atpazīt |
| J381168 | der Impuls | B2 | impuls | impulss |
| J248391 | der Krach | B2 | zgomot | troksnis |
| J126466 | die Wende | B2 | cotitură | pagrieziens |
| J337537 | biologisch | B2 | biologic | bioloģisks |
| J793715 | der Teufel | B2 | diavol • velns | velns |
| J931285 | erneut | B2 | din nou | atkal |
| J720846 | die Veranda | B2 | verandă | veranda |
| J934793 | ausnutzen | B2 | a profita de | izmantot |
| J576675 | der Ausbruch | B2 | evadare | izlaušanās |
| J602851 | der Senator | B2 | senator | senators |
| J434145 | das Quartier | B2 | cazare | mītne |
| J238045 | vorgehen | B2 | a proceda | rīkoties |
| J170957 | klauen | B2 | a fura | zagt |
| J971369 | die Meile | B2 | milă | jūdze |
| J548747 | reichlich | B2 | abundent | bagātīgs |
| J519936 | runter | B2 | jos | lejā |
| J203646 | piepen | B2 | a piui | pīkstēt |
| J538113 | rummachen | B2 | a se săruta | skūpstīties |
| J127901 | schubsen | B2 | a îmbrânci | pagrūst |
| J933664 | der Komplize | B2 | complice | līdzdalībnieks |
| J252471 | der Dollar | B2 | dolar | dolārs |
| J388084 | die Ausschau | B2 | pândă | raudzīšanās |
| J102969 | der Knabe | B2 | băiat | zēns |
| J255501 | der Wahnsinn | B2 | nebunie | neprāts |
| J805878 | hinlegen | B2 | a pune jos | nolikt |
| J297375 | der Zwerg | B2 | pitic | rūķis |
| J904809 | gigantisch | B2 | gigantic | gigantisks |
| J829437 | die Geisel | B2 | ostatic | ķīlnieks |
| J650558 | die Drohne | B2 | dronă | drons |
| J106760 | der Ranger | B2 | pădurar | mežsargs |
| J309666 | der Jude | B2 | evreu | ebrejs |
| J725119 | wegschicken | B2 | a trimite | aizsūtīt prom |
| J581603 | weltweit | B2 | în toată lumea | pasaulē |
| J607258 | der Zauber | B2 | magie | burvība |
| J464077 | charmant | B2 | fermecător | burvīgs |
| J326746 | der/das Tattoo | B2 | tatuaj | tetovējums |
| J289204 | hochgehen | B2 | a exploda | uzsprāgt |
| J828779 | ausstehen | B2 | a suporta | ciest |
| J261092 | anspannen | B2 | a încorda | sasprindzināt |
| J413720 | die Prinzessin | B2 | prințesă | princese |
| J364635 | flippen | B2 | a da cu banul | uzsist (monētu) |
| J186814 | losgehen | B2 | a începe | sākties |
| J167431 | der Flecken | B2 | pată | traips |
| J358325 | der Cent | B2 | cent | cents |
| J435014 | einbauen | B2 | a lua | iebūvēt |
| J274716 | die Wut | B2 | furie | niknums |
| J302964 | die Bestie | B2 | bestie | zvērs |
| J518131 | betteln | B2 | a cerși | ubagot |
| J330652 | das Profil | B2 | profil | profils |
| J888971 | eingreifen | B2 | a interveni | iejaukties |
| J354695 | aufsetzen | B2 | a pune | uzlikt |
| J117807 | die Story | B2 | poveste | stāsts |
| J853130 | untergehen | B2 | a se scufunda | nogrimt |
| J953733 | vergraben | B2 | a îngropa | aprakt |
| J524418 | wiedergutmachen | B2 | a repara | izlabot |
| J873919 | der Diener | B2 | servitor | kalps |
| J115419 | christlich | B2 | cristiano | kristīgs |
| J463663 | West | B2 | vest | rietumi |
| J533428 | der Japaner | B2 | japonez | japānis |
| J498834 | hierbei | B2 | aici | pie tam |
| J868314 | eiskalt | B2 | rece ca gheața | ledusauksts |
| J858352 | das Segel | B2 | velă | bura |
| J714349 | verdorben | B2 | stricat | sabojāts |
| J237283 | der Single | B2 | celibatar | neprecēts cilvēks |
| J574001 | wissenschaftlich | B2 | științific | zinātnisks |
| J107332 | komplex | B2 | complex | komplekss |
| J904922 | das Koma | B2 | comă | koma |
| J843319 | hierherkommen | B2 | a veni aici | atnākt šurp |
| J485450 | die Perle | B2 | perlă | pērle |
| J673046 | keineswegs | B2 | nicidecum | nekādā ziņā |
| J405591 | durchstehen | B2 | a trece prin | izturēt |
| J873626 | der Knecht | B2 | slugă | kalps |
| J160273 | die Logik | B2 | logică | loģika |
| J895987 | der Kardinal | B2 | cardinal | kardināls |
| J634805 | die Parade | B2 | paradă | parāde |
| J935731 | die Kreatur | B2 | creatură | radījums |
| J521607 | der Status | B2 | statut | statuss |
| J526053 | wegschicken | B2 | mandare via | aizsūtīt prom |
| J113849 | programmieren | B2 | a programa | programmēt |
| J739022 | der Araber | B2 | arab | arābs |
| J407697 | ausflippen | B2 | a-și ieși din fire | zaudēt savaldību |
| J321639 | griechisch | B2 | grecesc | grieķu |
| J332004 | der Bock | B2 | țap | āzis |
| J392990 | derzeit | B2 | în prezent | pašlaik |
| J986815 | das Privileg | B2 | privilegiu | privilēģija |
| J207181 | der Kommandant | B2 | a păcăli | komandieris |
| J157608 | schnappen | B2 | a înșfăca | sagrābt |
| J760095 | das Visier | B2 | cătare | tēmeklis |
| J376275 | die Emotion | B2 | emoție | emocija |
| J349160 | mitfahren | B2 | a merge cu | braukt līdzi |
| J769186 | fies | B2 | răutăcios | nejauks |
| J729430 | bunkern | B2 | a strânge | uzkrāt |
| J716441 | verloren | B2 | pierdut | pazudis |
| J891227 | der Kram | B2 | vechituri | krāmi |
| J680260 | reinkommen | B2 | a intra | ienākt |
| J522235 | doof | B2 | prost | stulbs |
| J214944 | unsichtbar | B2 | invizibil | neredzams |
| J791397 | entgehen | B2 | a scăpa | izvairīties |
| J631142 | verschaffen | B2 | a procura | sagādāt |
| J997973 | flirten | B2 | a flirta | flirtēt |
| J812813 | der Gouverneur | B2 | guvernator | gubernators |
| J823082 | misstrauisch | B2 | neîncrezător | neuzticīgs |
| J707557 | sicherlich | B2 | cu siguranță | noteikti |
| J263715 | sicherstellen | B2 | a asigura | nodrošināt |
| J178651 | aufbringen | B2 | a strânge | sagādāt |
| J101045 | klarmachen | B2 | chiarire | izskaidrot |
| J187288 | loslegen | B2 | a se apuca | ķerties klāt |
| J943834 | die Medaille | B2 | medalie | medaļa |
| J207550 | der Chinese | B2 | chinez | ķīnietis |
| J512456 | durchdrehen | B2 | a o lua razna | zaudēt savaldību |
| J158259 | nachkommen | B2 | a veni după | nākt pakaļ |
| J978556 | wovor | B2 | robot | no kā |
| J314081 | der Italiener | B2 | italian • itālis | itālis |
| J954461 | der Wurm | B2 | vierme | tārps |
| J615420 | die Substanz | B2 | substanță | viela |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J744894 | ansonsten | B2 | în rest | citādi |
| J197720 | vornehm | B2 | distins | cēls |
| J430901 | der Segen | B2 | binecuvântare | svētība |
| J177586 | das Tausend | B2 | mie | tūkstotis |
| J764919 | die Zivilisation | B2 | civilizație | civilizācija |
| J774909 | antreten | B2 | a prelua | stāties (amatā) |
| J258814 | die Mission | B2 | misiune | misija |
| J297480 | schwindlig | B2 | amețit | reibonīgs |
| J196829 | der/das Shuttle | B2 | navetă | maršruta transports |
| J489324 | das Meeting | B2 | ședință | sanāksme |
| J582023 | die Flagge | B2 | steag | karogs |
| J595693 | der Assistent | B2 | asistent | asistents |
| J607961 | deaktivieren | B2 | a dezactiva | deaktivizēt |
| J895159 | bewaffnen | B2 | a înarma | apbruņot |
| J505353 | die Phase | B2 | fază | fāze |
| J503498 | die Kommode | B2 | comodă | kumode |
| J216919 | das Medium | B2 | medium | medijs |
| J568138 | die Website | B2 | site web | tīmekļa vietne |
| J669322 | das Komitee | B2 | comitet | komiteja |
| J108884 | zurecht | B2 | pe bună dreptate | pareizi |
| J789421 | absehen | B2 | a prevedea | paredzēt |
| J624682 | der Sektor | B2 | sector | sektors |
| J117158 | der Besitz | B2 | posesie | īpašums |
| J837889 | britisch | B2 | prințesă | britu |
| J906455 | abgefahren | B2 | trăsnit | traks (sarunvalodā) |
| J711920 | das Anzeichen | B2 | semn | pazīme |
| J808136 | wovor | B2 | de ce | no kā |
| J937520 | massiv | B2 | masiv | masīvs |
| J683427 | liebevoll | B2 | afectuos | mīlošs |
| J423725 | die Wanze | B2 | ploșniță | blakts |
| J248405 | bemerkenswert | B2 | remarcabil | ievērojams |
| J507020 | der Psychopath | B2 | psihopat | psihopāts |
| J875035 | erstaunlich | B2 | uimitor | pārsteidzošs |
| J759048 | der Hit | B2 | hit | hits |
| J571381 | irgendwer | B2 | cineva | kāds |
| J664836 | elektronisch | B2 | electronic | elektronisks |
| J701469 | die Version | B2 | versiune | versija |
| J502674 | hinkommen | B2 | a ajunge | nokļūt |
| J425659 | provozieren | B2 | a provoca | provocēt |
| J940125 | das Archiv | B2 | arhivă | arhīvs |
| J818383 | der Admiral | B2 | amiral | admirālis |
| J506704 | vielmals | B2 | mult | daudzkārt |
| J796416 | die Reichweite | B2 | rază de acțiune | sniedzamība |
| J822500 | bestens | B2 | foarte bine | vislabāk |
| J865968 | der Tiger | B2 | tigru | tīģeris |
| J174712 | britisch | B2 | britanic | britu |
| J206062 | ohnehin | B2 | oricum | tā kā tā |
| J285371 | die Ewigkeit | B2 | eternitate | mūžība |
| J132360 | hinweg | B2 | peste | pāri |
| J170812 | hurra | B2 | ura | urā |
| J613648 | pennen | B2 | a dormi | gulēt (sarunvalodā) |
| J550166 | eigenartig | B2 | straniu | savāds |
| J673769 | besoffen | B2 | beat | piedzēries |
| J708284 | benennen | B2 | a numi | nosaukt |
| J752941 | der Clown | B2 | clovn | klauns |
| J815270 | der Spion | B2 | spion | spiegs |
| J500059 | registrieren | B2 | a înregistra | reģistrēt |
| J258853 | ticken | B2 | a angaja | tikšķēt |
| J649084 | der Jeep | B2 | jeep | džips |
| J962061 | obdachlos | B2 | fără adăpost | bezpajumtnieks |
| J957057 | ausprobieren | B2 | a încerca | izmēģināt |
| J865978 | woran | B2 | la ce | pie kā |
| J329636 | die Einsamkeit | B2 | singurătate | vientulība |
| J419820 | festnehmen | B2 | a aresta | aizturēt |
| J130153 | einbauen | B2 | a monta | iebūvēt |
| J184620 | die Mutti | B2 | mămică | mammīte |
| J765860 | das Casino | B2 | cazinou | kazino |
| J251777 | psychologisch | B2 | psihologic | psiholoģisks |
| J252199 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J535642 | zerbrechen | B2 | a se sparge | saplīst |
| J746995 | widerstehen | B2 | a rezista | pretoties |
| J740525 | weitergehen | B2 | a merge mai departe | iet tālāk |
| J124866 | voreilig | B2 | pripit | pārsteidzīgs |
| J765775 | die Wirklichkeit | B2 | realitate • īstenība | īstenība |
| J841233 | riskant | B2 | riscant | riskants |
| J321216 | recherchieren | B2 | a se documenta | pētīt |
| J274115 | durchsuchen | B2 | a percheziționa | pārmeklēt |
| J691935 | anvertrauen | B2 | a încredința | uzticēt |
| J862838 | die Ressource | B2 | resursă | resurss |
| J111029 | beichten | B2 | a se spovedi | izsūdzēt grēkus |
| J944815 | die Formel | B2 | formulă | formula |
| J427093 | wundervoll | B2 | minunat | brīnišķīgs |
| J534717 | aufgrund | B2 | din cauza | sakarā ar |
| J850446 | der Ritter | B2 | cavaler | bruņinieks |
| J756777 | soweit | B2 | în măsura în care • ciktāl | ciktāl |
| J871001 | arabisch | B2 | galaxie | arābu |
| J724259 | die Mafia | B2 | mafie | mafija |
| J674632 | weitergeben | B2 | a transmite | nodot tālāk |
| J214465 | aufdecken | B2 | a dezvălui | atklāt |
| J946254 | nochmal | B2 | încă o dată | vēlreiz |
| J229906 | igitt | B2 | bleah | fui |
| J185307 | aufsteigen | B2 | a urca | pacelties |
| J324723 | das Geschrei | B2 | țipete | kliegšana |
| J947593 | offenbaren | B2 | a dezvălui | atklāt |
| J587250 | zusammenbrechen | B2 | a se prăbuși | sabrukt |
| J399186 | bluffen | B2 | a blufa | blefot |
| J704193 | der Deal | B2 | înțelegere | darījums |
| J655170 | erstmal | B2 | mai întâi | vispirms |
| J933587 | immerhin | B2 | totuși | tomēr |
| J230493 | die Villa | B2 | vilă | villa |
| J451383 | das Kokain | B2 | cocaină | kokaīns |
| J220569 | krachen | B2 | a se izbi | brīkšķēt |
| J175635 | der Abdruck | B2 | amprentă | nospiedums |
| J355469 | durchgeknallt | B2 | țicnit | sajucis |
| J564114 | rausgehen | B2 | a ieși | iziet ārā |
| J538902 | der Anblick | B2 | priveliște | skats |
| J326780 | woanders | B2 | în altă parte | kaut kur citur |
| J504354 | magisch | B2 | magic | maģisks |
| J610942 | diesmal | B2 | de data aceasta | šoreiz |
| J191255 | rauslassen | B2 | a lăsa să iasă | izlaist ārā |
| J257742 | der Schuft | B2 | ticălos | nelietis |
| J209454 | mitbekommen | B2 | a afla | uztvert |
| J749098 | der Look | B2 | look | izskats |
| J557609 | nervig | B2 | enervant | kaitinošs |
| J561861 | mexikanisch | B2 | mexican | meksikāņu |
| J336332 | der Farmer | B2 | fermier | fermeris |
| J822869 | bestens | B2 | benissimo | vislabāk |
| J659922 | die Zigarre | B2 | trabuc | cigārs |
| J636570 | der Pfeil | B2 | săgeată | bulta |
| J245994 | die Suite | B2 | apartament | luksusnumurs |
| J908852 | die Allianz | B2 | alianță | alianse |
| J351812 | mies | B2 | nasol | slikts |
| J885310 | verhungern | B2 | a muri de foame | nomirt badā |
| J999022 | das Angesicht | B2 | chip | seja |
| J153111 | ruinieren | B2 | a ruina | sabojāt |
| J439864 | der Schwachkopf | B2 | idiot | muļķis |
| J636320 | die Pest | B2 | ciumă | mēris |
| J389259 | die Sicht | B2 | vizibilitate | redzamība |
| J359837 | wehren | B2 | a se apăra | aizstāvēties |
| J386202 | verziehen | B2 | a strâmba | saviebt (seju) |
| J575796 | sexuell | B2 | sexual | seksuāls |
| J497049 | der Herzog | B2 | duce | hercogs |
| J917194 | verfehlen | B2 | a rata | netrāpīt |
| J818214 | der Transporter | B2 | dubă • furgons | furgons |
| J771331 | herbringen | B2 | a aduce aici | atnest šurp |
| J482729 | die Melodie | B2 | melodie | melodija |
| J331044 | moralisch | B2 | moral | morāls |
| J308181 | das Gebiss | B2 | dantură | zobi |
| J537634 | der Revolver | B2 | revolver | revolveris |
| J147880 | staatlich | B2 | de stat | valsts |
| J645193 | der Applaus | B2 | aplauze | aplausi |
| J603807 | der Stopp | B2 | client | stop |
| J236357 | bewusstlos | B2 | inconștient | bezsamaņā |
| J775936 | das Schicksal | B2 | destin | liktenis |
| J217254 | das Budget | B2 | buget | budžets |
| J834947 | die Kutsche | B2 | trăsură | kariete |
| J859760 | hinkriegen | B2 | a reuși | padarīt |
| J929791 | ansetzen | B2 | a stabili | noteikt (laiku) |
| J182686 | der Herrgott | B2 | Doamne | Dievs Kungs |
| J622830 | hierhin | B2 | aici | šurp |
| J622494 | antun | B2 | a face | nodarīt |
| J606177 | der Anhang | B2 | anexă | pielikums |
| J856449 | das Finale | B2 | finală | fināls |
| J592740 | ahnen | B2 | a presimți | nojaust |
| J484120 | erstechen | B2 | a înjunghia mortal | nodurt |
| J640228 | herrje | B2 | vai | ak vai |
| J121174 | der Chauffeur | B2 | șofer | šoferis |
| J822655 | einbringen | B2 | a aduce | ienest |
| J798731 | wund | B2 | rănit | ievainots |
| J606908 | der Samurai | B2 | samurai | samurajs |
| J549411 | der/das Alien | B2 | extraterestru | citplanētietis |
| J422082 | beeindruckt | B2 | impresionat | iespaidots |
| J470003 | woraus | B2 | din ce | no kā |
| J864004 | andermal | B2 | altă dată | citreiz |
| J416297 | umlegen | B2 | a muta | nolikt (citādi) |
| J770611 | zuliebe | B2 | de dragul | kāda labad |
| J985811 | hinsetzen | B2 | a se așeza | apsēsties |
| J212795 | der Terrorist | B2 | terorist | terorists |
| J352477 | fesseln | B2 | a lega | sasiet |
| J584835 | der Mythos | B2 | mit | mīts |
| J194683 | der Amerikaner | B2 | american | amerikānis |
| J931286 | das Biest | B2 | bestie | zvērs |
| J791774 | unfassbar | B2 | de neconceput | neaptverams |
| J169970 | wiedergutmachen | B2 | a repara • izlabot | izlabot |
| J997695 | die Staffel | B2 | sezon | sezona (seriāla) |
| J458295 | wozu | B2 | pentru ce | kam |
| J176423 | weglaufen | B2 | a fugi | aizbēgt |
| J164389 | ungern | B2 | fără plăcere | negribīgi |
| J714879 | die Mama | B2 | mamă | mamma |
| J226130 | der/das Safe | B2 | seif | seifs |
| J414218 | der Raub | B2 | jaf | laupīšana |
| J517421 | der Champion | B2 | campion | čempions |
| J664785 | der Scherz | B2 | glumă | joks |
| J876960 | die Lektion | B2 | lecție | mācība |
| J904090 | vormachen | B2 | a arăta | parādīt priekšā |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J142323 | irgend | B2 | vreun | kaut |
| J875352 | der Transporter | B2 | dubă | furgons |
| J975318 | der Coach | B2 | antrenor | treneris |
| J762904 | vorsprechen | B2 | a da o audiție | noklausīties (aktierim) |
| J774247 | dastehen | B2 | a sta acolo | stāvēt |
| J588284 | der Karton | B2 | cutie de carton | kartona kaste |
| J883612 | involvieren | B2 | a implica | iesaistīt |
| J356081 | verschonen | B2 | a se așeza | saudzēt |
| J937180 | psychisch | B2 | psihic | psihisks |
| J387166 | die Strategie | B2 | strategie | stratēģija |
| J908295 | die Enge | B2 | strâmtoare | šaurība |
| J592950 | das Privileg | B2 | profet | privilēģija |
| J996953 | der Donut | B2 | gogoașă | virtulis |
| J997354 | der Knall | B2 | bubuitură | blīkšķis |
| J100030 | die Unschuld | B2 | nevinovăție | nevainība |
| J842010 | aushalten | B2 | a suporta | izturēt |
| J215775 | wovon | B2 | din ce | no kā |
| J405796 | der General | B2 | general | ģenerālis |
| J487148 | der Yankee | B2 | yankeu | jenkijs |
| J719812 | ducken | B2 | a se apleca | pieliekties |
| J186915 | hinfahren | B2 | a merge acolo | aizbraukt turp |
| J262687 | beschneiden | B2 | a tăia | apgriezt |
| J595821 | der Sensor | B2 | senzor | sensors |
| J223591 | die Abreise | B2 | plecare | aizbraukšana |
| J903074 | wegtreten | B2 | a rupe rândurile | atkāpties |
| J637499 | der Therapeut | B2 | terapeut | terapeits |
| J508910 | die Nachbarschaft | B2 | vecinătate | apkaime |
| J596369 | ausbrechen | B2 | a evada | izbēgt |
| J463538 | exzellent | B2 | excelent | izcils |
| J403206 | hiermit | B2 | prin prezenta | ar šo |
| J522965 | ticken | B2 | a ticăi | tikšķēt |
| J627193 | aufwachsen | B2 | a crește | uzaugt |
| J952724 | die Munition | B2 | muniție | munīcija |
| J182681 | ernennen | B2 | a numi | iecelt |
| J897537 | aufbauen | B2 | a construi | uzbūvēt |
| J511339 | der Priester | B2 | preot | priesteris |
| J592354 | auslassen | B2 | a omite | izlaist |
| J424257 | der Ermittler | B2 | anchetator | izmeklētājs |
| J387889 | die Autopsie | B2 | autopsie | autopsija |
| J491166 | kreischen | B2 | a țipa | spiegt |
| J953956 | das Pony | B2 | ponei | ponijs |
| J199197 | das Wrack | B2 | epavă | vraks |
| J559583 | der Abgeordneter | B2 | deputat | deputāts |
| J199675 | heimkommen | B2 | a veni acasă | pārnākt mājās |
| J599857 | der Baron | B2 | baron | barons |
| J986334 | runterkommen | B2 | a coborî | nokāpt lejā |
| J616094 | ausrechnen | B2 | a calcula | aprēķināt |
| J167662 | physisch | B2 | fizic | fizisks |
| J705377 | stundenlang | B2 | ore întregi | stundām ilgi |
| J428021 | das Dinner | B2 | cină | vakariņas |
| J239685 | der Thron | B2 | tron | tronis |
| J254449 | der Eindringling | B2 | intrus | iebrucējs |
| J237749 | die Heiligkeit | B2 | sfințenie | svētums |
| J307970 | verdecken | B2 | a acoperi | aizsegt |
| J627902 | pur | B2 | pur | tīrs |
| J514595 | der Trank | B2 | poțiune | dzēriens |
| J375573 | der Generator | B2 | generator | ģenerators |
| J950137 | ausdenken | B2 | a născoci | izdomāt |
| J735681 | anheuern | B2 | a angaja | nolīgt |
| J707369 | der Fluch | B2 | blestem | lāsts |
| J353177 | einfangen | B2 | a captura | noķert |
| J591998 | die Bande | B2 | bandă | banda |
| J805893 | der Fang | B2 | captură | loms |
| J223647 | dramatisch | B2 | dramatic | dramatisks |
| J796812 | nirgendwohin | B2 | nicăieri | nekur |
| J899646 | die Perspektive | B2 | perspectivă | perspektīva |
| J558744 | irgendjemand | B2 | cineva | kāds |
| J374134 | der Butler | B2 | majordom | sulainis |
| J294161 | die Crew | B2 | echipaj | apkalpe |
| J816467 | verleihen | B2 | a împrumuta | aizdot |
| J943137 | homosexuell | B2 | homosexual | homoseksuāls |
| J318731 | wonach | B2 | după ce | pēc kā |
| J350359 | der Prinz | B2 | prinț | princis |
| J910958 | die Fee | B2 | zână | feja |
| J719696 | der Teddy | B2 | ursuleț de pluș | rotaļu lācītis |
| J195911 | dreckig | B2 | murdar | netīrs |
| J993161 | einzigartig | B2 | unic | unikāls |
| J213080 | mitspielen | B2 | a participa • spēlēt līdzi | spēlēt līdzi |
| J724696 | freigeben | B2 | a elibera | atbrīvot |
| J399639 | die Predigt | B2 | predică | sprediķis |
| J582618 | der Angreifer | B2 | atacator | uzbrucējs |
| J854888 | der Zentimeter | B2 | centimetru | centimetrs |
| J991933 | chinesisch | B2 | chinezesc | ķīniešu |
| J681096 | schiefgehen | B2 | a merge prost | neizdoties |
| J845706 | auffangen | B2 | a prinde | noķert |
| J887937 | reingehen | B2 | a intra | ieiet iekšā |
| J715166 | die Rakete | B2 | rachetă | raķete |
| J854547 | pervers | B2 | pervers | perverss |
| J654903 | davonlaufen | B2 | a fugi | aizbēgt |
| J834685 | der Cowboy | B2 | cowboy | kovbojs |
| J833150 | tragisch | B2 | tragic | traģisks |
| J692391 | das Tagebuch | B2 | jurnal | dienasgrāmata |
| J631808 | der Herrscher | B2 | conducător | valdnieks |
| J904901 | das Timing | B2 | sincronizare | laika izvēle |
| J430503 | der Abzug | B2 | deducere | atvilkšana |
| J144229 | aufteilen | B2 | a activa | sadalīt |
| J929652 | dran | B2 | pe el | klāt |
| J138850 | anschreien | B2 | a țipa la | uzkliegt |
| J823406 | der Teufel | B2 | diavol | velns |
| J788172 | das Attentat | B2 | atentat | atentāts |
| J840305 | die Option | B2 | opțiune | iespēja |
| J195248 | verflucht | B2 | blestemat | nolādēts |
| J448615 | der Schurke | B2 | ticălos | nelietis |
| J430416 | die Ehrlichkeit | B2 | onestitate | godīgums |
| J656942 | die Legende | B2 | legendă | leģenda |
| J495899 | anfassen | B2 | a atinge | pieskarties |
| J847553 | der Aufstand | B2 | revoltă | sacelšanās |
| J886007 | pinkeln | B2 | a face pipi | čurāt |
| J284369 | himmlisch | B2 | ceresc | debešķīgs |
| J211797 | vereinen | B2 | a uni | apvienot |
| J388304 | reinlegen | B2 | a păcăli | piemānīt |
| J164794 | die Schenke | B2 | han | krogs |
| J186147 | geheimnisvoll | B2 | misterios | noslēpumains |
| J478882 | das Universum | B2 | univers | Visums |
| J493100 | stattdessen | B2 | în schimb | tā vietā |
| J593964 | die Statue | B2 | statuie | statuja |
| J694419 | das Klo | B2 | toaletă | tualete |
| J989529 | worauf | B2 | pe ce | uz ko |
| J557236 | der Verlass | B2 | încredere | paļaušanās |
| J218855 | das Mail | B2 | e-mail | e-pasts |
| J831320 | rumlaufen | B2 | a umbla | staigāt apkārt |
| J423983 | das Outfit | B2 | ținută | tērps |
| J245647 | drunter | B2 | dedesubt | apakšā |
| J790490 | der Marsch | B2 | marș | maršs |
| J978666 | egoistisch | B2 | egoist | egoistisks |
| J759070 | der Standort | B2 | amplasament | atrašanās vieta |
| J766766 | das Schwert | B2 | sabie | zobens |
| J248400 | abschneiden | B2 | a tăia | nogriezt |
| J939468 | aufwecken | B2 | a trezi | pamodināt |
| J998371 | die Zelle | B2 | celulă | kamera |
| J106963 | der Alkoholiker | B2 | alcoolic | alkoholiķis |
| J744177 | vorfahren | B2 | a opri în fața | piebraukt |
| J274434 | der Kurier | B2 | curier | kurjers |
| J845939 | der Inspektor | B2 | inspector | inspektors |
| J975177 | der Euro | B2 | euro | eiro |
| J811351 | erschaffen | B2 | a crea | radīt |
| J140097 | heutzutage | B2 | în ziua de azi | mūsdienās |
| J500584 | der Engel | B2 | înger | eņģelis |
| J379889 | keinerlei | B2 | niciun | nekāds |
| J256532 | lesbisch | B2 | lesbiană | lesbisks |
| J413661 | quitt | B2 | chit | kvit |
| J883814 | besagen | B2 | a însemna | nozīmēt |
| J279394 | die Dankbarkeit | B2 | recunoștință | pateicība |
| J521997 | der Baseball | B2 | baseball | beisbols |
| J287463 | erstechen | B2 | a înjunghia mortal • nodurt | nodurt |
| J659098 | der Mandant | B2 | client | klients (advokāta) |
| J445495 | der Reiz | B2 | farmec | pievilcība |
| J499101 | die Karre | B2 | rablă | vecs auto |
| J817613 | aktivieren | B2 | a activa | aktivizēt |
| J743372 | die Klippe | B2 | stâncă | klints |
| J501066 | verbannen | B2 | a exila | izraidīt |
| J124901 | hegen | B2 | a nutri | lolot |
| J813285 | selbe | B2 | același | tas pats |
| J263088 | kontaktieren | B2 | a contacta | sazināties |
| J103470 | neidisch | B2 | invidios | skaudīgs |
| J391790 | ausliefern | B2 | a extrăda | izdot |
| J485719 | der Hintern | B2 | fund | dibens |
| J967338 | professionell | B2 | profesionist | profesionāls |
| J928091 | beeindruckend | B2 | impresionant | iespaidīgs |
| J848009 | der Anfall | B2 | criză | lēkme |
| J740461 | loswerden | B2 | a scăpa de | tikt vaļā |
| J203815 | die Chemikalie | B2 | substanță chimică | ķīmiska viela |
| J801101 | der Freak | B2 | ciudat | dīvainis |
| J147229 | anfassen | B2 | compliment | pieskarties |
| J824807 | die Info | B2 | informație | informācija |
| J298597 | nee | B2 | nu | nē |
| J678033 | auffinden | B2 | a găsi | atrast |
| J532106 | hopp | B2 | hop | hop |
| J285689 | talentiert | B2 | talentat | talantīgs |
| J799721 | der Bursche | B2 | flăcău | puisis |
| J233578 | taugen | B2 | a fi bun | derēt |
| J360079 | wobei | B2 | prin care | pie kam |
| J126331 | offensichtlich | B2 | evident | acīmredzami |
| J586964 | die Liga | B2 | ligă | līga |
| J878037 | scannen | B2 | a scana | skenēt |
| J947198 | der Pirat | B2 | pirat | pirāts |
| J189344 | quietschen | B2 | a scârțâi | čīkstēt |
| J839950 | verwunden | B2 | a răni | ievainot |
| J770899 | der Kommissar | B2 | comisar | komisārs |
| J242024 | hinterlassen | B2 | a lăsa | atstāt |
| J619743 | der Boss | B2 | șef | boss |
| J375715 | die Wurzel | B2 | rădăcină | sakne |
| J440312 | vergeben | B2 | a ierta | piedot |
| J804835 | rauskommen | B2 | a ieși | iznākt ārā |
| J588733 | der Albtraum | B2 | incubo | murgs |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J804015 | die Zauberei | B2 | vrăjitorie | burvestība |
| J939428 | das Autogramm | B2 | autograf | autogrāfs |
| J542985 | hiervon | B2 | din aceasta | no šī |
| J469513 | inspirieren | B2 | a inspira | iedvesmot |
| J604008 | der Standort | B2 | posizione | atrašanās vieta |
| J937654 | hoffnungslos | B2 | disperat | bezcerīgs |
| J207865 | simpel | B2 | simplu | vienkāršs |
| J369908 | der Abschaum | B2 | drojdia societății | padibenes |
| J350436 | der Nachtisch | B2 | desert | deserts |
| J791320 | durchziehen | B2 | a duce la capăt | novest līdz galam |
| J499242 | der Krieger | B2 | războinic | karotājs |
| J396346 | der Prophet | B2 | profet | pravietis |
| J604345 | krass | B2 | tare | krass |
| J310672 | arabisch | B2 | arab | arābu |
| J623878 | stellvertretend | B2 | adjunct | vietnieka |
| J972144 | wimmern | B2 | a scânci | vaidēt |
| J840700 | beinhalten | B2 | a conține | ietvert |
| J363273 | abhauen | B2 | a o șterge | aizlaisties |
| J348990 | umbringen | B2 | a omorî | nogalināt |
| J359185 | die Division | B2 | divizie | divīzija |
| J664517 | hinbringen | B2 | a duce | aiznest |
| J198080 | der Wal | B2 | balenă | valis |
| J907597 | die Witwe | B2 | văduvă | atraitne |
| J143440 | ermorden | B2 | a asasina | noslepkavot |
| J391478 | irgendetwas | B2 | ceva | kaut kas |
| J157899 | heikel | B2 | delicat | delikāts |
| J237655 | der Graf | B2 | conte | grāfs |
| J351844 | basieren | B2 | a se baza | balstīties |
| J749420 | hinrichten | B2 | a executa | sodīt ar nāvi |
| J523816 | der Teenager | B2 | adolescent | pusaudzis |
| J970622 | die Suche | B2 | căutare | meklēšana |
| J154076 | die Konzentration | B2 | concentrare | koncentrēšanās |
| J979254 | betreten | B2 | a intra în | ieiet |
| J736678 | anderthalb | B2 | unu și jumătate | pusotra |
| J126159 | vermasseln | B2 | a strica | sabojāt |
| J326926 | ergehen | B2 | a-i merge | klāties |
| J283275 | vorbeischauen | B2 | a trece pe la | ienākt ciemos |
| J843892 | katholisch | B2 | catolic | katolisks |
| J549659 | der Liebhaber | B2 | amant | mīlētājs |
| J640103 | aufbewahren | B2 | a păstra | glabāt |
| J421906 | soweit | B2 | în măsura în care | ciktāl |
| J842170 | das Zeug | B2 | lucruri | lietas |
| J133086 | albern | B2 | prostesc | muļķīgs |
| J259132 | reinlassen | B2 | a lăsa să intre | ielaist |
| J954830 | umlegen | B2 | cent | nolikt (citādi) |
| J883344 | anstarren | B2 | a se holba la | blenzt |
| J892377 | naiv | B2 | naiv | naivs |
| J522542 | anfahren | B2 | a lovi cu mașina | uzbraukt |
| J585252 | verschonen | B2 | a cruța | saudzēt |
| J132016 | verstorben | B2 | decedat | miris |
| J451579 | hinsehen | B2 | a se uita | paskatīties |
| J162700 | der Sultan | B2 | sultan | sultāns |
| J981957 | mitspielen | B2 | a participa | spēlēt līdzi |
| J824781 | entspannen | B2 | a se relaxa | atslābināties |
| J119545 | vorerst | B2 | deocamdată | pagaidām |
| J699813 | das Motel | B2 | motel | motelis |
| J326350 | das Exemplar | B2 | exemplar | eksemplārs |
| J812275 | der Geier | B2 | vultur | grifs |
| J265574 | der Mandant | B2 | melodie | klients (advokāta) |
| J446720 | schmuggeln | B2 | a face contrabandă | kontrabandēt |
| J414415 | reinziehen | B2 | a trage înăuntru | ievilkt |
| J580289 | die Sirene | B2 | sirenă | sirēna |
| J490060 | der Klient | B2 | client | klients |
| J496673 | die Halluzination | B2 | halucinație | halucinācija |
| J641607 | die Dimension | B2 | dimensiune | dimensija |
| J892054 | ausfindig | B2 | a da de urma | atrodams (ausfindig machen) |
| J192381 | entschieden | B2 | hotărât | apņēmīgs |
| J754716 | der Jet | B2 | avion cu reacție | reaktīvā lidmašīna |
| J631243 | fertigmachen | B2 | a termina | pabeigt |
| J625975 | der Zaun | B2 | gard | žogs |
| J261072 | der Football | B2 | fotbal american | amerikāņu futbols |
| J936374 | antik | B2 | antic | antīks |
| J331164 | die Schublade | B2 | sertar | atvilktne |
| J943049 | bedrohlich | B2 | amenințător | draudīgs |
| J660181 | adoptieren | B2 | a adopta | adoptēt |
| J609501 | der Knast | B2 | pușcărie | cietums |
| J479438 | zur | B2 | la | uz (zu + der) |
| J709096 | die Episode | B2 | episod | sērija |
| J268330 | die Kompanie | B2 | companie | rota |
| J487465 | das Argument | B2 | argument | arguments |
| J354412 | auflegen | B2 | a închide | nolikt klausuli |
| J403338 | aua | B2 | au | ai |
| J614221 | die Korrektur | B2 | corectură | labojums |
| J795238 | zart | B2 | fraged | maigs |
| J666555 | zerrissen | B2 | rupt | saplēsts |
| J707718 | der Whisky | B2 | whisky | viskijs |
| J367712 | der Spinner | B2 | nebun | trakulis |
| J511019 | ihretwegen | B2 | din cauza ei | viņas dēļ |
| J865332 | erstatten | B2 | a rambursa | atlīdzināt |
| J888656 | apropos | B2 | apropo | starp citu |
| J789758 | der Junior | B2 | junior | juniors |
| J654139 | zuschlagen | B2 | a lovi | iesist |
| J362940 | womit | B2 | cu ce | ar ko |
| J378498 | spirituell | B2 | spiritual | garīgs |
| J629500 | der Tempel | B2 | templu | templis |
| J732753 | der Berliner | B2 | berlinez | berlīnietis |
| J906247 | infizieren | B2 | a infecta | inficēt |
| J991039 | spanisch | B2 | spaniol | spāņu |
| J815007 | der Check | B2 | verificare | pārbaude |
| J417637 | logisch | B2 | logic | loģisks |
| J855089 | dahinter | B2 | în spate | aiz tā |
| J163462 | der Helikopter | B2 | elicopter | helikopters |
| J517863 | ernennen | B2 | nominare | iecelt |
| J912414 | bereithalten | B2 | a ține pregătit | turēt gatavībā |
| J401827 | identisch | B2 | identic | identisks |
| J791832 | wegtreten | B2 | văduvă | atkāpties |
| J599733 | der Diamant | B2 | diamant | dimants |
| J285771 | unterliegen | B2 | a pierde | zaudēt |
| J881648 | italienisch | B2 | italian | itāļu |
| J578842 | vertreiben | B2 | a alunga | padzīt |
| J222759 | hingehen | B2 | a merge acolo | aiziet turp |
| J155929 | die Zeremonie | B2 | ceremonie | ceremonija |
| J469532 | spendieren | B2 | a face cinste | izmaksāt |
| J504239 | der/das Level | B2 | nivel | līmenis |
| J451973 | genetisch | B2 | genetic | ģenētisks |
| J848540 | klappern | B2 | a zăngăni | klabēt |
| J401151 | die Auszeit | B2 | pauză | pārtraukums |
| J269123 | die Magd | B2 | servitoare | kalpone |
| J301440 | der Trip | B2 | călătorie | brauciens |
| J631182 | der Tumor | B2 | tumoare | audzējs |
| J270067 | letztendlich | B2 | în cele din urmă | galu galā |
| J551672 | der Psychiater | B2 | psihiatru | psihiatrs |
| J443316 | irisch | B2 | irlandez | īru |
| J212239 | davonkommen | B2 | a scăpa | izsprukt |
| J457772 | hinbringen | B2 | portare | aiznest |
| J606824 | auftauchen | B2 | a apărea | parādīties |
| J937432 | der Tower | B2 | turn de control | vadības tornis |
| J627316 | die Kombination | B2 | combinație | kombinācija |
| J257787 | einjagen | B2 | a băga | iedvest (bailes) |
| J853308 | die Phase | B2 | fază • fāze | fāze |
| J841824 | weggehen | B2 | a pleca | aiziet |
| J907965 | einmalig | B2 | unic | vienreizējs |
| J943459 | enorm | B2 | enorm | milzīgs |
| J646951 | sichergehen | B2 | a se asigura | pārliecināties |
| J785701 | rammen | B2 | a lovi | ietriekties |
| J306411 | wegwerfen | B2 | a arunca | izmest |
| J945397 | amerikanisch | B2 | american | amerikāņu |
| J141942 | nachsehen | B2 | a verifica | pārbaudīt |
| J700892 | entfernt | B2 | îndepărtat | attāls |
| J629269 | kommunizieren | B2 | a comunica | sazināties |
| J551482 | die Depression | B2 | depresie | depresija |
| J239411 | ausreden | B2 | a termina de vorbit | izrunāties |
| J688659 | der/das Kilo | B2 | kilogram | kilograms |
| J542274 | aufsuchen | B2 | a vizita | apmeklēt |
| J200359 | mittlerweile | B2 | între timp | pa to laiku |
| J877076 | das Ego | B2 | ego | ego |
| J961473 | das Motiv | B2 | motiv | motīvs |
| J404866 | wegnehmen | B2 | a lua | atņemt |
| J254786 | aufteilen | B2 | a împărți | sadalīt |
| J620828 | anstatt | B2 | în loc de | tā vietā |
| J662554 | vergeben | B2 | a defini | piedot |
| J672090 | definitiv | B2 | definitiv | noteikti |
| J927325 | der Rebell | B2 | rebel | dumpinieks |
| J844283 | kooperieren | B2 | a coopera | sadarboties |
| J471093 | hilfreich | B2 | util | noderīgs |
| J809389 | bewirken | B2 | a provoca | panākt |
| J354233 | das Experiment | B2 | experiment | eksperiments |
| J385750 | das Halloween | B2 | Halloween | Helovīns |
| J320676 | der Herzinfarkt | B2 | infarct | infarkts |
| J979578 | der Master | B2 | master | maģistra grāds |
| J989242 | der Zauberer | B2 | vrăjitor | burvis |
| J868888 | der Premierminister | B2 | prim-ministru | premjerministrs |
| J803365 | wegkommen | B2 | a scăpa | tikt prom |
| J185338 | weitermachen | B2 | a continua | turpināt |
| J110502 | der Kater | B2 | motan | runcis |
| J844885 | der Roboter | B2 | robot | robots |
| J706424 | der Astronaut | B2 | astronaut | astronauts |
| J560512 | das Kompliment | B2 | compliment | kompliments |
| J853686 | die Pasta | B2 | paste | pasta (makaroni) |
| J852614 | auftreiben | B2 | a face rost de | sadabūt |
| J554363 | der Pudel | B2 | pudel | pūdelis |
| J583522 | infrage | B2 | în discuție | apšaubāms |
| J491398 | der Highway | B2 | autostradă | šoseja |
| J764711 | primitiv | B2 | primitiv | primitīvs |
| J617371 | der Wolf | B2 | lup | vilks |
| J127742 | beim | B2 | la • pie | pie (bei + dem) |
| J209459 | plagen | B2 | a chinui | mocīt |
| J391716 | der Franzose | B2 | francez | francūzis |
| J204771 | der Gewinner | B2 | câștigător | uzvarētājs |
| J440720 | zusammenhalten | B2 | a ține împreună | turēties kopā |
| J164945 | der Sumpf | B2 | mlaștină | purvs |
| J716510 | vorbeikommen | B2 | a trece pe la | iegriezties |
| J952848 | die Heirat | B2 | căsătorie | laulības |
| J509956 | pusten | B2 | a sufla | pūst |
| J607538 | der Brite | B2 | britanic | brits |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J471606 | russisch | B2 | rusesc | krievu |
| J715324 | der Riese | B2 | uriaș | milzis |
| J279869 | die Frequenz | B2 | frecvență | frekvence |
| J282764 | angucken | B2 | a se uita la | apskatīt |
| J139107 | benommen | B2 | amețit | apdullis |
| J981231 | heulen | B2 | a plânge | raudāt |
| J267402 | rausholen | B2 | a scoate | izvilkt ārā |
| J852625 | der/das Dschungel | B2 | junglă | džungļi |
| J368876 | herausfinden | B2 | a afla | noskaidrot |
| J693526 | der Charme | B2 | farmec | šarms |
| J431685 | die Funktion | B2 | funcție | funkcija |
| J548839 | der Schwachsinn | B2 | prostie | muļķības |
| J121136 | evakuieren | B2 | a evacua | evakuēt |
| J988263 | profitieren | B2 | a profita | gūt labumu |
| J329554 | kassieren | B2 | a încasa | iekasēt |
| J742454 | klammern | B2 | a se agăța | pieķerties |
| J604155 | kichern | B2 | a se relaxa | ķiķināt |
| J739739 | quasi | B2 | practic | tā teikt |
| J899349 | beeindrucken | B2 | a impresiona | atstāt iespaidu |
| J527346 | der Hai | B2 | rechin | haizivs |
| J462143 | der Drink | B2 | băutură | dzēriens |
| J868116 | der Henker | B2 | călău | bende |
| J577439 | die Invasion | B2 | invazie | iebrukums |
| J599794 | das Monster | B2 | monstru | briesmonis |
| J463628 | ausleihen | B2 | a împrumuta | aizņemties |
| J395127 | verfluchen | B2 | a blestema | nolādēt |
| J245646 | flehen | B2 | a implora | lūgties |
| J709527 | das Nickerchen | B2 | pui de somn | snauda |
| J255746 | der Bischof | B2 | episcop | bīskaps |
| J486209 | schnattern | B2 | a trăncăni | pļāpāt |
| J326495 | der Orden | B2 | decorație | ordenis |
| J837323 | auffliegen | B2 | a fi dat de gol | tikt atklātam |
| J816791 | das Echo | B2 | ecou | atbalss |
| J213044 | ausrasten | B2 | a-și pierde cumpătul | zaudēt savaldību |
| J535008 | zueinander | B2 | unul față de altul | vienam pret otru |
| J612463 | drauf | B2 | deasupra | virsū |
| J496865 | zehn | B2 | zece | desmit |
| J712479 | der Pool | B2 | piscină | baseins |
| J624349 | englisch | B2 | englez | angļu |
| J734005 | definieren | B2 | a defini | definēt |
| J762767 | eklig | B2 | dezgustător | pretīgs |
| J438832 | verleihen | B2 | prestare | aizdot |
| J834102 | bedauerlich | B2 | regretabil | nožēlojams |
| J468610 | fernhalten | B2 | a ține departe | turēt pa gabalu |
| J656794 | wiehern | B2 | a necheza | zviegt |
| J665644 | der Altar | B2 | altar | altāris |
| J409403 | der Zugriff | B2 | acces | piekļuve |
| J983330 | die Patrouille | B2 | patrulă | patruļa |
| J623386 | der Vetter | B2 | văr | brālēns |
| J164658 | christlich | B2 | creștin | kristīgs |
| J718948 | die Ranch | B2 | fermă | rančo |
| J190855 | engagieren | B2 | a angaja | angažēt |
| J456881 | leidenschaftlich | B2 | pasionat | kaislīgs |
| J194278 | der Zwang | B2 | constrângere | piespiešana |
| J759225 | segnen | B2 | a binecuvânta | svētīt |
| J974477 | der Italiener | B2 | italian | itālis |
| J209426 | obdachlos | B2 | senzatetto | bezpajumtnieks |
| J725438 | das Anwesen | B2 | proprietate | muiža |
