# UZDEVUMS: poļu (PL) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/pl.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — POĻU (PL).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme (parasti nepabeigtā veida, ja nozīme to pieļauj). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J520323 | der Opa | A1 | dziadek | vectētiņš |
| J999094 | die Woche | A1 | tydzień | nedēļa |
| J253606 | der/die Deutsche | A1 | Niemiec | vācietis |
| J711174 | die Oma | A1 | babcia | vecmāmiņa |
| J118985 | die Disco | A1 | dyskoteka | diskotēka |
| J186416 | Mexiko | A1 | Meksyk | Meksika |
| J644617 | die Durchsage | A1 | komunikat przez głośnik | paziņojums pa skaļruni |
| J171711 | der Ausflug | A1 | wycieczka | ekskursija |
| J230628 | daneben | A1 | obok | blakus |
| J247798 | mitbringen | A1 | przynosić | atnest līdzi |
| J957461 | wir | A1 | my | mēs |
| J171898 | der Ausgang | A1 | wyjście | izeja |
| J369328 | geschlossen | A1 | zamknięty | slēgts |
| J159967 | tschüss | A1 | cześć | atā |
| J132907 | der Verkäufer | A1 | sprzedawca | pārdevējs |
| J783599 | das Studium | A1 | studia | studijas |
| J349322 | der Test | A1 | test | tests |
| J725972 | die Ansage | A1 | komunikat | paziņojums |
| J997719 | das Hobby | A1 | hobby | hobijs |
| J999194 | die Fahrkarte | A1 | bilet | braukšanas biļete |
| J657802 | später | A1 | później | vēlāk |
| J129370 | Finnland | A1 | minus | Somija |
| J704504 | einkaufen | A1 | robić zakupy | iepirkties |
| J151318 | die Papiere | A1 | dokumenty | dokumenti |
| J393481 | der Finne | A1 | dziadek | soms |
| J247796 | duschen | A1 | brać prysznic | iet dušā |
| J221619 | der Mexikaner | A1 | Meksykanin | meksikānis |
| J658886 | ausfüllen | A1 | wypełniać | aizpildīt |
| J221250 | der Arbeitsplatz | A1 | miejsce pracy | darbavieta |
| J179678 | der Geburtsort | A1 | miejsce urodzenia | dzimšanas vieta |
| J198651 | das Geburtsjahr | A1 | rok urodzenia | dzimšanas gads |
| J654165 | das Praktikum | A1 | praktyka | prakse |
| J135632 | das Doppelzimmer | A1 | pokój dwuosobowy | divvietīgs numurs |
| J890214 | der Hausmann | A1 | gospodarz domowy | mājsaimnieks |
| J798098 | buchstabieren | A1 | przeliterować | nosaukt pa burtiem |
| J395008 | die Disco | A1 | dorosły | diskotēka |
| J799789 | ankreuzen | A1 | zakreślać krzyżykiem | atzīmēt ar krustiņu |
| J434488 | der Vermieter | A1 | wynajmujący | izīrētājs |
| J280543 | zahlen | A1 | płacić | maksāt |
| J683839 | die Praxis | A1 | gabinet lekarski | ārsta prakse |
| J205012 | die Finnin | A1 | Finka | soma |
| J579406 | danke | A1 | dziękuję | paldies |
| J952379 | das Baby | A1 | niemowlę | zīdainis |
| J292580 | wohin | A1 | dokąd | uz kurieni |
| J488232 | die Freizeit | A1 | czas wolny | brīvais laiks |
| J683468 | Deutschland | A1 | Niemcy | Vācija |
| J904118 | die Fahrkarte | A1 | Jízdenka | braukšanas biļete |
| J570695 | möchten | A1 | chcieć | vēlēties |
| J361819 | wunderbar | A1 | cudowny | brīnišķīgs |
| J944669 | hallo | A1 | cześć | sveiki |
| J565562 | die Ehefrau | A1 | żona | sieva |
| J490281 | wohnen | A1 | mieszkać | dzīvot |
| J243764 | Finnland | A1 | Finlandia | Somija |
| J882350 | das Apartment | A1 | apartament | apartaments |
| J495597 | der Familienname | A1 | nazwisko | uzvārds |
| J737321 | der Ausländer | A1 | cudzoziemiec | ārzemnieks |
| J692778 | woher | A1 | skąd | no kurienes |
| J192643 | der/die Erwachsene | A1 | dorosły | pieaugušais |
| J100260 | abfliegen | A1 | odlatywać | izlidot |
| J450740 | das Wort | A1 | słowo | vārds |
| J119487 | plus | A1 | plus | plus |
| J766153 | überweisen | A1 | przelewać | pārskaitīt |
| J621351 | geöffnet | A1 | otwarty | atvērts |
| J112741 | die Auskunft | A1 | informacja | uzziņa |
| J263547 | aussehen | A1 | wyglądać | izskatīties |
| J691995 | das Fahrrad | A1 | rower | velosipēds |
| J434885 | kriegen | A1 | dostawać | dabūt |
| J737042 | die Wohnung | A1 | mieszkanie | dzīvoklis |
| J211844 | circa | A1 | około | apmēram |
| J458772 | der Finne | A1 | Fin | soms |
| J237057 | das Einzelzimmer | A1 | pokój jednoosobowy | vienvietīgs numurs |
| J701628 | ausmachen | A1 | wyłączać | izslēgt |
| J769825 | mitkommen | A1 | iść razem | nākt līdzi |
| J596917 | die Entschuldigung | A1 | przeprosiny | atvainošanās |
| J684642 | das Frühjahr | A1 | wiosna | pavasaris |
| J985105 | das Ausland | A1 | zagranica | ārzemes |
| J175122 | die Zeitung | A1 | gazeta | avīze |
| J680425 | der Türke | A1 | Turek | turks |
| J474876 | minus | A1 | minus | mīnus |
| J458189 | man | A1 | się | (vispārīgs teikuma priekšmets) |
| J868437 | die Aussage | A1 | wypowiedź | apgalvojums |
| J305701 | die Hausaufgabe | A1 | zadanie domowe | mājasdarbs |
| J161119 | der Ehemann | A1 | mąż | vīrs |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J944545 | die Wolke | A2 | chmura | mākonis |
| J495313 | der Ehepartner | A2 | małżonek | laulātais draugs |
| J103767 | viermal | A2 | cztery razy | četras reizes |
| J300393 | das Projekt | A2 | projekt | projekts |
| J515108 | der Angestellter | A2 | pracownik | darbinieks |
| J245760 | die Baustelle | A2 | plac budowy | būvlaukums |
| J728261 | der Zettel | A2 | karteczka | zīmīte |
| J118663 | Österreich | A2 | Austria | Austrija |
| J377802 | das Quiz | A2 | quiz | viktorīna |
| J149049 | das Produkt | A2 | produkt | produkts |
| J169840 | wirklich | A2 | naprawdę | tiešām |
| J478431 | der Sportplatz | A2 | boisko | sporta laukums |
| J714867 | chatten | A2 | czatować | čatot |
| J150447 | ausruhen | A2 | odpoczywać | atpūsties |
| J937968 | der Wunsch | A2 | życzenie | vēlēšanās |
| J790816 | das Wohnzimmer | A2 | salon | dzīvojamā istaba |
| J121969 | der Workshop | A2 | warsztaty | darbnīca |
| J899504 | die Ermäßigung | A2 | zniżka | atlaide |
| J766283 | der Club | A2 | klub | klubs |
| J930867 | die Süßigkeiten | A2 | słodycze | saldumi |
| J607541 | die Verspätung | A2 | opóźnienie | kavēšanās |
| J421785 | das Zelt | A2 | namiot | telts |
| J395811 | ausgehen | A2 | wychodzić | iziet (izklaidēties) |
| J494363 | als | A2 | jako | kā |
| J547217 | das Rezept | A2 | przepis | recepte |
| J560792 | der Fahrplan | A2 | rozkład jazdy | kustības saraksts |
| J807015 | der Stadtplan | A2 | plan miasta | pilsētas plāns |
| J804173 | das Team | A2 | zespół | komanda |
| J300066 | der Star | A2 | gwiazda | zvaigzne |
| J895152 | montags | A2 | w poniedziałki | pirmdienās |
| J113791 | mittwochs | A2 | w środy | trešdienās |
| J900000 | das Konzert | A2 | koncert | koncerts |
| J994131 | der Handwerker | A2 | grypa | amatnieks |
| J494470 | typisch | A2 | typowy | tipisks |
| J952483 | der Österreicher | A2 | Austriak | austrietis |
| J582074 | online | A2 | online | tiešsaistē |
| J562011 | die Ampel | A2 | sygnalizacja świetlna | luksofors |
| J620717 | der Witz | A2 | dowcip | joks |
| J724350 | wünschen | A2 | życzyć | vēlēt |
| J911697 | dienstags | A2 | we wtorki | otrdienās |
| J569926 | vorher | A2 | wcześniej | iepriekš |
| J533368 | super | A2 | super | lielisks |
| J996909 | samstags | A2 | w soboty | sestdienās |
| J348522 | der Hamburger | A2 | hamburger | hamburgers |
| J296888 | der Supermarkt | A2 | supermarket | lielveikals |
| J167735 | beenden | A2 | kończyć | pabeigt |
| J360787 | das Festival | A2 | festiwal | festivāls |
| J757857 | der Mechaniker | A2 | mechanik | mehāniķis |
| J742065 | der/das Laptop | A2 | laptop | klēpjdators |
| J378790 | luxemburgisch | A2 | luksemburski | luksemburgiešu |
| J504724 | das Poster | A2 | plakat | plakāts |
| J197726 | nebenan | A2 | obok | blakus |
| J292040 | der Babysitter | A2 | opiekunka do dziecka | aukle |
| J201754 | das Stockwerk | A2 | piętro | stāvs |
| J945257 | aufregend | A2 | ekscytujący | aizraujošs |
| J524651 | der Techniker | A2 | technik | tehniķis |
| J829690 | der Rundgang | A2 | obchód | apskates gājiens |
| J314478 | der Zahn | A2 | ząb | zobs |
| J934567 | fotografieren | A2 | fotografować | fotografēt |
| J282430 | österreichisch | A2 | austriacki | austriešu |
| J261538 | freitags | A2 | w piątki | piektdienās |
| J122881 | witzig | A2 | dowcipny | asprātīgs |
| J441039 | die Gabel | A2 | widelec | dakša |
| J860328 | fantastisch | A2 | fantastyczny | fantastisks |
| J881954 | die Fundsachen | A2 | rzeczy znalezione | atrastās mantas |
| J267077 | der/das Blog | A2 | blog | blogs |
| J563143 | renovieren | A2 | remontować | remontēt |
| J728372 | leidtun | A2 | żałować | būt žēl |
| J269370 | der Polizist | A2 | policjant | policists |
| J482264 | der Winter | A2 | zima | ziema |
| J201604 | stressig | A2 | stresujący | saspringts |
| J130252 | raus | A2 | na zewnątrz | ārā |
| J218950 | der Auszubildender | A2 | praktykant | māceklis |
| J644286 | der Schweizer | A2 | Szwajcar | šveicietis |
| J291005 | die Grippe | A2 | grypa | gripa |
| J973876 | buchen | A2 | rezerwować | rezervēt |
| J156453 | sonntags | A2 | w niedziele | svētdienās |
| J660943 | der Krimi | A2 | kryminał | detektīvfilma |
| J172001 | der Fotoapparat | A2 | aparat fotograficzny | fotoaparāts |
| J583471 | auspacken | A2 | rozpakowywać | izsaiņot |
| J223612 | surfen | A2 | surfować | sērfot |
| J909067 | außer | A2 | oprócz | izņemot |
| J796847 | die Ahnung | A2 | przeczucie | nojauta |
| J156842 | donnerstags | A2 | w czwartki | ceturtdienās |
| J491100 | nächste | A2 | następny | nākamais |
| J567944 | sportlich | A2 | wysportowany | sportisks |
| J131963 | der/das Link | A2 | link | saite |
| J654065 | schweizerisch | A2 | szwajcarski | šveiciešu |
| J206650 | diskutieren | A2 | dyskutować | diskutēt |
| J380140 | kontrollieren | A2 | kontrolować | pārbaudīt |
| J653069 | planen | A2 | planować | plānot |
| J972405 | das Radio | A2 | radio | radio |
| J146273 | die Reinigung | A2 | pralnia chemiczna | ķīmiskā tīrītava |
| J113571 | ausgeben | A2 | wydawać | tērēt |
| J799288 | die Suppe | A2 | zupa | zupa |
| J597138 | der Handwerker | A2 | rzemieślnik | amatnieks |
| J677827 | viermal | A2 | Čtyřikrát | četras reizes |
| J520849 | blöd | A2 | głupi | stulbs |
| J580578 | zeigen | A2 | pokazywać | rādīt |
| J602538 | die Nudel | A2 | makaron | nūdele |
| J853203 | die Wurst | A2 | kiełbasa | desa |
| J593925 | vorn | A2 | z przodu | priekšā |
| J602245 | Europa | A2 | Europa | Eiropa |
| J879207 | wenigstens | A2 | przynajmniej | vismaz |
| J122895 | die Kenntnisse | A2 | wiedza | zināšanas |
| J104398 | die Zeitschrift | A2 | czasopismo | žurnāls |
| J933626 | der Umzug | A2 | przeprowadzka | pārcelšanās |
| J593118 | die Ausbildung | A2 | wykształcenie | izglītība |
| J742936 | hoffentlich | A2 | mam nadzieję | cerams |
| J829004 | die Zahl | A2 | liczba | skaitlis |
| J611006 | der Polizist | A2 | policjant • policists | policists |
| J518089 | das Taschengeld | A2 | kieszonkowe | kabatas nauda |
| J255194 | preiswert | A2 | tani | izdevīgs |
| J529248 | das Schlafzimmer | A2 | sypialnia | guļamistaba |
| J578139 | beenden | A2 | Ukončit | pabeigt |
| J658411 | der Motorroller | A2 | skuter | motorollers |
| J198589 | basteln | A2 | majsterkować | meistarot |
| J500793 | komisch | A2 | dziwny | dīvains |
| J865915 | beantworten | A2 | odpowiadać | atbildēt |
| J965418 | sympathisch | A2 | sympatyczny | simpātisks |
| J191626 | der Tipp | A2 | wskazówka | padoms |
| J248446 | die Ausbildung | A2 | klub | izglītība |
| J601748 | der Luxemburger | A2 | Luksemburczyk | luksemburgietis |
| J697070 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J983781 | die Geldbörse | A2 | portmonetka | maks |
| J261807 | der Krankenpfleger | A2 | pielęgniarz | medbrālis |
| J532157 | das Zentrum | A2 | centrum | centrs |
| J454050 | der Name | A2 | imię | vārds (personas) |
| J214064 | der/das Laptop | A2 | tablet | klēpjdators |
| J683844 | romantisch | A2 | romantyczny | romantisks |
| J433133 | das Tablet | A2 | tablet | planšetdators |
| J521602 | der Arbeitstag | A2 | dzień roboczy | darbdiena |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J794995 | worüber | B1 | o czym | par ko |
| J192729 | ausschließlich | B1 | wyłącznie | tikai |
| J372101 | unterschiedlich | B1 | różny | atšķirīgs |
| J718100 | das Hühnchen | B1 | kurczak | cālis |
| J986463 | die Couch | B1 | kanapa | dīvāns |
| J158121 | wirken | B1 | działać | iedarboties |
| J406378 | die Reklame | B1 | reklama | reklāma |
| J134273 | das Mineralwasser | B1 | woda mineralna | minerālūdens |
| J179047 | die Fitness | B1 | fitness | fitness |
| J999570 | die Anwältin | B1 | adwokatka | advokāte |
| J286105 | die Begründung | B1 | uzasadnienie | pamatojums |
| J568856 | das Golfspiel | B1 | gra w golfa | golfa spēle |
| J529847 | der Lerner | B1 | uczący się | apguvējs |
| J828756 | der Ketschup | B1 | keczup | kečups |
| J697545 | die Trennung | B1 | rozstanie | šķiršanās |
| J395612 | die Zeile | B1 | wiersz | rinda |
| J110512 | einzahlen | B1 | wpłacać | iemaksāt |
| J680735 | der Intensivkurs | B1 | kurs intensywny | intensīvais kurss |
| J210565 | violett | B1 | rzeczywistość | violets |
| J855213 | garantieren | B1 | gwarantować | garantēt |
| J591593 | der Rechner | B1 | komputer | dators |
| J141580 | türkisch | B1 | turecki | turku |
| J868014 | die Mathe | B1 | matma | matemātika |
| J832034 | der Pinguin | B1 | pingwin | pingvīns |
| J844822 | die Forschung | B1 | badania | pētniecība |
| J807185 | Reform | B1 | reforma | reforma |
| J288454 | spüren | B1 | czuć • sajust | sajust |
| J827091 | kritisch | B1 | krytyczny | kritisks |
| J764859 | der Abfalleimer | B1 | kosz na śmieci | atkritumu tvertne |
| J772868 | die Lehrstelle | B1 | miejsce praktyki zawodowej | mācekļa vieta |
| J878049 | die Tradition | B1 | tradycja | tradīcija |
| J133035 | das Abonnement | B1 | abonament | abonements |
| J190456 | die Rufnummer | B1 | numer telefonu | tālruņa numurs |
| J956261 | die Kommunikation | B1 | komunikacja | saziņa |
| J620494 | Ukraine | B1 | Ukraina | Ukraina |
| J401535 | minimal | B1 | minimalny | minimāls |
| J777709 | die Forderung | B1 | żądanie | prasība |
| J431707 | die Entscheidung | B1 | decyzja | lēmums |
| J986944 | fällig | B1 | płatny | maksājams |
| J803694 | korrigieren | B1 | poprawiać | labot |
| J612283 | die Arbeitsstelle | B1 | posada | darbavieta |
| J841987 | die Enttäuschung | B1 | rozczarowanie | vilšanās |
| J504162 | das Jahrtausend | B1 | tysiąclecie | gadu tūkstotis |
| J255326 | passiv | B1 | bierny | pasīvs |
| J592586 | die Umfrage | B1 | ankieta | aptauja |
| J637085 | lila | B1 | fioletowy | violets |
| J820563 | vorne | B1 | z przodu | priekšā |
| J185554 | der Anspruch | B1 | roszczenie | prasība |
| J904824 | auseinander | B1 | osobno | šķirti |
| J932509 | Ostsee | B1 | Morze Bałtyckie | Baltijas jūra |
| J673263 | der Tagesablauf | B1 | rozkład dnia | dienas kārtība |
| J505775 | der Ukrainer | B1 | Ukrainiec | ukrainis |
| J695837 | das Suchtmittel | B1 | środek uzależniający | atkarību izraisoša viela |
| J468192 | die Unterstützung | B1 | wsparcie | atbalsts |
| J646857 | dekorieren | B1 | dekorować | dekorēt |
| J596180 | tagsüber | B1 | w ciągu dnia | dienā |
| J989861 | überprüfen | B1 | sprawdzać | pārbaudīt |
| J146811 | die Übernachtung | B1 | nocleg | nakšņošana |
| J977270 | der Moderator | B1 | prezenter | vadītājs (raidījuma) |
| J508818 | zuständig | B1 | właściwy | atbildīgs |
| J366512 | interkulturell | B1 | międzykulturowy | starpkultūru |
| J681073 | waagerecht | B1 | poziomy | horizontāls |
| J509266 | die Wirtschaft | B1 | gospodarka | saimniecība |
| J336508 | der Bundespräsident | B1 | prezydent federalny | federālais prezidents |
| J601275 | zumindest | B1 | niesamowity | vismaz |
| J230550 | das Mountainbike | B1 | rower górski | kalnu velosipēds |
| J874093 | sinnvoll | B1 | sensowny | jēgpilns |
| J326391 | fair | B1 | uczciwy | godīgs |
| J767161 | das Zeichen | B1 | znak | zīme |
| J319826 | chic | B1 | szykowny | elegants |
| J780099 | feucht | B1 | wilgotny | mitrs |
| J393925 | die Mülltonne | B1 | pojemnik na śmieci | atkritumu konteiners |
| J804855 | googeln | B1 | googlować | meklēt Google |
| J906123 | die Unterhaltung | B1 | rozmowa | saruna |
| J950512 | das Netzwerk | B1 | sieć | tīkls |
| J569591 | die Überraschung | B1 | niespodzianka | pārsteigums |
| J355084 | das Girokonto | B1 | rachunek bieżący | norēķinu konts |
| J865461 | die Fachfrau | B1 | specjalistka | speciāliste |
| J785184 | erkältet | B1 | przeziębiony | saaukstējies |
| J286077 | spätestens | B1 | najpóźniej | vēlākais |
| J141988 | die Fantasie | B1 | wyobraźnia | fantāzija |
| J191925 | verliebt | B1 | zakochany | iemīlējies |
| J431938 | befriedigend | B1 | zadowalający | apmierinošs |
| J274185 | der Kontinent | B1 | kontynent | kontinents |
| J950734 | die Müllabfuhr | B1 | wywóz śmieci | atkritumu izvešana |
| J303388 | regional | B1 | regionalny | reģionāls |
| J808984 | der Migrant | B1 | migrant | migrants |
| J514268 | rauf | B1 | w górę | augšā |
| J928788 | der Steward | B1 | steward | stjuarts |
| J878622 | anschaffen | B1 | nabywać | iegādāties |
| J865522 | vormittags | B1 | przed południem | priekšpusdienā |
| J243542 | die Einzahlung | B1 | wpłata | iemaksa |
| J764418 | kopieren | B1 | kopiować | kopēt |
| J135973 | die Wolle | B1 | wełna | vilna |
| J425124 | der Einbruch | B1 | Vloupání | ielaušanās |
| J918314 | die Personalien | B1 | dane osobowe | personas dati |
| J315633 | live | B1 | na żywo | tiešraidē |
| J822778 | viertens | B1 | po czwarte | ceturtkārt |
| J640604 | konservativ | B1 | konserwatywny | konservatīvs |
| J689728 | die Jugendherberge | B1 | schronisko młodzieżowe | jauniešu viesnīca |
| J704951 | die Akademie | B1 | akademia | akadēmija |
| J810779 | die Integration | B1 | integracja | integrācija |
| J628397 | der Profisportler | B1 | zawodowy sportowiec | profesionāls sportists |
| J441780 | die Zeugin | B1 | świadek | lieciniece |
| J784352 | der Gehsteig | B1 | chodnik | ietve |
| J388835 | die Entlassung | B1 | zwolnienie | atlaišana |
| J194961 | jeweils | B1 | każdorazowo | katrreiz |
| J561467 | gewöhnt | B1 | przyzwyczajony | pieradis |
| J560369 | das Kraftfahrzeug | B1 | pojazd mechaniczny | mehāniskais transportlīdzeklis |
| J465904 | zukünftig | B1 | przyszły | nākotnes |
| J793377 | das Müsli | B1 | musli | musli |
| J488939 | Wunder | B1 | cud | brīnums |
| J342280 | die Realität | B1 | rzeczywistość | realitāte |
| J560050 | operieren | B1 | operować | operēt |
| J537375 | die Ausfahrt | B1 | zjazd | izbrauktuve |
| J369492 | der/die Tote | B1 | zmarły | mirušais |
| J285096 | rechtlich | B1 | prawny | juridisks |
| J516162 | maximal | B1 | maksymalnie | maksimāli |
| J680328 | ausländisch | B1 | zagraniczny | ārzemju |
| J952387 | ernsthaft | B1 | poważny | nopietns |
| J341923 | das Buffet | B1 | bufet | bufete |
| J201192 | der Klick | B1 | kliknięcie | klikšķis |
| J319251 | die Übersetzung | B1 | tłumaczenie | tulkojums |
| J694916 | geschieden | B1 | rozwiedziony | šķīries |
| J460194 | der Verlierer | B1 | przegrany | zaudētājs |
| J179711 | das Smartphone | B1 | smartfon | viedtālrunis |
| J813255 | der Geldautomat | B1 | bankomat | bankomāts |
| J515501 | irgendwann | B1 | kiedyś | kādreiz |
| J758635 | ausfallen | B1 | nie odbyć się | nenotikt |
| J339593 | die Versichertenkarte | B1 | karta ubezpieczenia zdrowotnego | apdrošināšanas karte |
| J621657 | die Fußgängerzone | B1 | strefa dla pieszych | gājēju zona |
| J638936 | worum | B1 | o co | par ko |
| J831510 | umso | B1 | tym bardziej | jo |
| J463635 | speziell | B1 | specjalny | īpašs |
| J110881 | installieren | B1 | instalować | instalēt |
| J804789 | runterwerfen | B1 | zrzucać | nomest lejā |
| J601862 | das Studio | B1 | studio | studija |
| J973718 | die Fortsetzung | B1 | ciąg dalszy | turpinājums |
| J742601 | das Verkehrszeichen | B1 | znak drogowy | ceļa zīme |
| J206256 | gucken | B1 | patrzeć | skatīties |
| J365184 | der Laster | B1 | ciężarówka | kravas automašīna |
| J242125 | zelten | B1 | biwakować | dzīvot teltī |
| J536703 | der Killer | B1 | zabójca | slepkava |
| J226607 | der Notruf | B1 | telefon alarmowy | ārkārtas izsaukums |
| J480866 | der Wohnsitz | B1 | miejsce zameldowania | dzīvesvieta (deklarētā) |
| J374184 | die Zutaten | B1 | składniki | sastāvdaļas |
| J939737 | wiederholt | B1 | wielokrotnie | atkārtoti |
| J393657 | hupen | B1 | trąbić | taurēt |
| J368849 | mittags | B1 | w południe | pusdienlaikā |
| J272456 | die Schulden | B1 | długi | parādi |
| J540919 | anerkennen | B1 | uznawać | atzīt |
| J517775 | das Alphabet | B1 | alfabet | alfabēts |
| J180596 | konsumieren | B1 | konsumować | patērēt |
| J676382 | die Methode | B1 | metoda | metode |
| J397524 | digital | B1 | cyfrowy | digitāls |
| J155809 | die Betreuung | B1 | opieka | aprūpe |
| J782284 | die Metropole | B1 | metropolia | metropole |
| J292837 | die Kindertagesstätte | B1 | żłobek | bērnudārzs |
| J310024 | reduzieren | B1 | redukować | samazināt |
| J353618 | städtisch | B1 | miejski | pilsētas |
| J440615 | traditionell | B1 | tradycyjny | tradicionāls |
| J970912 | vorhin | B1 | przed chwilą | nupat |
| J437914 | die Steckdose | B1 | gniazdko | kontaktligzda |
| J792519 | dauernd | B1 | ciągle | nepārtraukti |
| J843969 | abbiegen | B1 | skręcać | nogriezties |
| J736147 | siezen | B1 | mówić per pan | uzrunāt ar „Sie” |
| J692911 | der Umweltschutz | B1 | ochrona środowiska | vides aizsardzība |
| J482737 | der Krankenwagen | B1 | karetka | ātrā palīdzība |
| J876479 | der Minister | B1 | minister | ministrs |
| J166719 | der Bürgermeister | B1 | burmistrz | mērs |
| J823651 | Schweiz | B1 | Szwajcaria | Šveice |
| J878883 | zusagen | B1 | zgadzać się | piekrist |
| J586748 | der Bikini | B1 | bikini | bikini |
| J958894 | gleichfalls | B1 | nawzajem | tāpat arī jums |
| J189432 | der Wissenschaftler | B1 | naukowiec | zinātnieks |
| J446717 | das Erlebnis | B1 | przeżycie | piedzīvojums |
| J335346 | das Steak | B1 | stek | steiks |
| J271372 | das Dessert | B1 | deser | deserts |
| J885144 | das Golf | B1 | golf | golfs |
| J519957 | die Wunde | B1 | rana | brūce |
| J253374 | die Unterlagen | B1 | dokumenty | dokumenti |
| J696068 | das Zertifikat | B1 | certyfikat | sertifikāts |
| J889581 | die Annonce | B1 | ogłoszenie | sludinājums |
| J257966 | wahnsinnig | B1 | szalony | traks |
| J504408 | der Mieter | B1 | najemca | īrnieks |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J596278 | jederzeit | B1 | w każdej chwili | jebkurā laikā |
| J595651 | die Mobilität | B1 | Mobilita | mobilitāte |
| J151589 | die Ausgabe | B1 | wydanie | izdevums |
| J690976 | zukünftig | B1 | żłobek | nākotnes |
| J212896 | die Wirkung | B1 | działanie | iedarbība |
| J659511 | pauschal | B1 | ryczałtowy | kopumā |
| J267496 | der Swimmingpool | B1 | basen | peldbaseins |
| J890616 | der Bundeskanzler | B1 | kanclerz federalny | federālais kanclers |
| J588607 | die City | B1 | centrum miasta | pilsētas centrs |
| J944108 | farbig | B1 | kolorowy | krāsains |
| J316331 | minimal | B1 | Minimální | minimāls |
| J917876 | anschließen | B1 | podłączać | pieslēgt |
| J559633 | das Tram | B1 | tramwaj | tramvajs |
| J907325 | abmachen | B1 | umawiać się | vienoties |
| J661832 | zugehen | B1 | dziać się | notikt |
| J259415 | der Akku | B1 | sprawdzać | akumulators |
| J819490 | nützen | B1 | przydawać się | noderēt |
| J200182 | die Konkurrenz | B1 | konkurencja | konkurence |
| J551597 | das Forum | B1 | forum | forums |
| J565453 | spazieren | B1 | spacerować | pastaigāties |
| J925615 | der Praktikant | B1 | praktykant | praktikants |
| J818894 | zentral | B1 | centralny | centrāls |
| J730929 | wütend | B1 | wściekły | nikns |
| J990814 | finanziell | B1 | finansowy | finansiāls |
| J670289 | hinterher | B1 | potem | pēc tam |
| J652693 | der Bauernhof | B1 | gospodarstwo | lauku sēta |
| J666008 | der Snack | B1 | przekąska | uzkoda |
| J330314 | begrenzt | B1 | ograniczony | ierobežots |
| J137831 | stilistisch | B1 | stylistyczny | stilistisks |
| J973483 | öfter | B1 | częściej | biežāk |
| J288016 | Tierpark | B1 | ogród zoologiczny | zooloģiskais dārzs |
| J472073 | der Strafzettel | B1 | mandat | soda kvīts |
| J990526 | der Wirt | B1 | karczmarz | krodzinieks |
| J836820 | voraussichtlich | B1 | przypuszczalnie | paredzams |
| J498806 | strafbar | B1 | karalny | sodāms |
| J245180 | der Umtausch | B1 | wymiana | apmaiņa |
| J378542 | zumindest | B1 | przynajmniej | vismaz |
| J518663 | der Tourismus | B1 | turystyka | tūrisms |
| J759012 | die Präsentation | B1 | prezentacja | prezentācija |
| J365384 | der Rabatt | B1 | rabat | atlaide |
| J564912 | die Fortbildung | B1 | doskonalenie zawodowe | kvalifikācijas celšana |
| J578489 | die Recherche | B1 | poszukiwania | izpēte |
| J605028 | hochladen | B1 | przesyłać | augšupielādēt |
| J698671 | die Biologie | B1 | biologia | bioloģija |
| J678841 | das Golfspiel | B1 | niezwykły | golfa spēle |
| J618309 | die Migration | B1 | migracja | migrācija |
| J578812 | ukrainisch | B1 | ukraiński | ukraiņu |
| J296835 | der Friede | B1 | pokój | miers |
| J529698 | das Wörterbuch | B1 | słownik | vārdnīca |
| J665161 | die Qualifikation | B1 | kwalifikacja | kvalifikācija |
| J878698 | wohl | B1 | chyba | laikam |
| J915424 | ausreichen | B1 | wystarczać | pietikt |
| J685091 | der Trend | B1 | trend | tendence |
| J764697 | die Überstunde | B1 | nadgodzina | virsstunda |
| J277154 | die Zahnbürste | B1 | szczoteczka do zębów | zobu birste |
| J536002 | der Architekt | B1 | architekt | arhitekts |
| J443761 | der Alltag | B1 | codzienność | ikdiena |
| J846989 | die Technologie | B1 | technologia | tehnoloģija |
| J259008 | die Mahnung | B1 | upomnienie | atgādinājums (par parādu) |
| J755207 | der/das Terminal | B1 | terminal | terminālis |
| J163099 | die Show | B1 | show | šovs |
| J895791 | die Zahncreme | B1 | pasta do zębów | zobu pasta |
| J433956 | der Elefant | B1 | słoń | zilonis |
| J576048 | die Wiederholung | B1 | powtórzenie | atkārtojums |
| J719277 | der/die Studierende | B1 | student | students |
| J761457 | der Bundespräsident | B1 | Spolkový prezident | federālais prezidents |
| J776397 | theoretisch | B1 | teoretyczny | teorētisks |
| J753103 | genehmigen | B1 | zatwierdzać | atļaut |
| J826394 | das Kennzeichen | B1 | tablica rejestracyjna | numura zīme |
| J720462 | das Prost | B1 | na zdrowie | prieka! |
| J220669 | der Anbieter | B1 | usługodawca | pakalpojumu sniedzējs |
| J947357 | die Reportage | B1 | reportaż | reportāža |
| J198950 | aufschreiben | B1 | zapisywać | pierakstīt |
| J325785 | präsentieren | B1 | prezentować | prezentēt |
| J252378 | virtuell | B1 | wirtualny | virtuāls |
| J457354 | ängstlich | B1 | bojaźliwy | bailīgs |
| J555092 | das Golf | B1 | nauka | golfs |
| J479046 | abheben | B1 | wypłacać | izņemt (naudu) |
| J416847 | selber | B1 | sam | pats |
| J282604 | abonnieren | B1 | prenumerować | abonēt |
| J119267 | der Antwortbogen | B1 | arkusz odpowiedzi | atbilžu lapa |
| J860701 | ausreichend | B1 | wystarczający | pietiekams |
| J979295 | die Struktur | B1 | struktura | struktūra |
| J439087 | die Überzeugung | B1 | przekonanie | pārliecība |
| J574531 | feststehen | B1 | być ustalonym | būt noteiktam |
| J622286 | der Nationalfeiertag | B1 | święto narodowe | valsts svētki |
| J798846 | alternativ | B1 | alternatywny | alternatīvs |
| J979816 | verpflegen | B1 | żywić | ēdināt |
| J580974 | die Aushilfe | B1 | pracownik tymczasowy | palīgstrādnieks |
| J868164 | abwärts | B1 | w dół | lejup |
| J703131 | der Lift | B1 | winda | lifts |
| J756569 | der Krankenwagen | B1 | Sanitka | ātrā palīdzība |
| J925915 | die Planung | B1 | planowanie | plānošana |
| J685868 | der Ingenieur | B1 | inżynier | inženieris |
| J742836 | die Sauce | B1 | sos | mērce |
| J647075 | flexibel | B1 | elastyczny | elastīgs |
| J285080 | die Ausnahme | B1 | wyjątek | izņēmums |
| J578264 | vermissen | B1 | tęsknić | ilgoties |
| J292734 | die Erhöhung | B1 | podwyżka | paaugstinājums |
| J812945 | die Software | B1 | oprogramowanie | programmatūra |
| J896029 | zurechtkommen | B1 | radzić sobie | tikt galā |
| J195222 | der Protest | B1 | protest | protests |
| J529825 | normalerweise | B1 | zwykle | parasti |
| J732343 | der Verbrecher | B1 | przestępca | noziedznieks |
| J178317 | kaputtmachen | B1 | psuć | salauzt |
| J781091 | beruflich | B1 | zawodowy | profesionāls |
| J634798 | das Sandwich | B1 | kanapka | sviestmaize |
| J508014 | der Kopierer | B1 | kserokopiarka | kopētājs |
| J608251 | die Uniform | B1 | mundur | uniforma |
| J485921 | die Zeichnung | B1 | rysunek | zīmējums |
| J282808 | der Zeuge | B1 | świadek | liecinieks |
| J761594 | zahlreich | B1 | liczny | daudzi |
| J771270 | der Radfahrer | B1 | rowerzysta | velosipēdists |
| J704337 | neulich | B1 | niedawno | nesen |
| J836626 | die Überweisung | B1 | przelew | pārskaitījums |
| J699282 | abwaschen | B1 | zmywać naczynia | mazgāt traukus |
| J115968 | die Bestätigung | B1 | potwierdzenie | apstiprinājums |
| J619650 | einschließlich | B1 | włącznie | ieskaitot |
| J188949 | der Song | B1 | piosenka | dziesma |
| J222845 | die Veranstaltung | B1 | impreza | pasākums |
| J988690 | der Zeitpunkt | B1 | moment | brīdis |
| J319572 | die Bedienungsanleitung | B1 | instrukcja obsługi | lietošanas instrukcija |
| J954144 | unheimlich | B1 | niesamowity | baismīgs |
| J708186 | die Broschüre | B1 | broszura | brošūra |
| J648117 | die Feuerwehr | B1 | straż pożarna | ugunsdzēsēji |
| J412315 | taub | B1 | głuchy | kurls |
| J181285 | die Therapie | B1 | terapia | terapija |
| J386318 | sodass | B1 | wpłata | tā ka |
| J446048 | absolut | B1 | absolutnie | absolūti |
| J807239 | betreuen | B1 | opiekować się | aprūpēt |
| J782608 | zuschauen | B1 | przyglądać się | skatīties |
| J674390 | der Pfleger | B1 | opiekun | kopējs |
| J419499 | die Statistik | B1 | statystyka | statistika |
| J437726 | die Vermittlung | B1 | pośrednictwo | starpniecība |
| J714852 | sämtliche | B1 | wszystkie | visi |
| J528221 | entsorgen | B1 | utylizować | utilizēt |
| J503240 | der Einfall | B1 | pomysł | ideja |
| J135283 | siezen | B1 | Vykat | uzrunāt ar „Sie” |
| J169710 | der/das Plastik | B1 | plastik | plastmasa |
| J769153 | die Mittelschule | B1 | szkoła średnia | vidusskola |
| J477425 | die Betriebsrätin | B1 | członkini rady zakładowej | uzņēmuma padomes locekle |
| J577198 | realistisch | B1 | realistyczny | reālistisks |
| J715810 | mailen | B1 | wysyłać e-mail | sūtīt e-pastu |
| J615541 | aufwachen | B1 | budzić się | pamosties |
| J473245 | die Tastatur | B1 | klawiatura | tastatūra |
| J115883 | die Besprechung | B1 | narada | apspriede |
| J420264 | ausdrucken | B1 | drukować | izdrukāt |
| J118354 | Schweiz | B1 | rachunek bieżący | Šveice |
| J775819 | tippen | B1 | pisać na klawiaturze | rakstīt (uz tastatūras) |
| J649544 | der Manager | B1 | menedżer | menedžeris |
| J745068 | die Klassenarbeit | B1 | klasówka | kontroldarbs |
| J448870 | Daten | B1 | dane | dati |
| J810133 | die Infektion | B1 | infekcja | infekcija |
| J266615 | das Verständnis | B1 | zrozumienie | sapratne |
| J251527 | das Cola | B1 | cola | kola |
| J329215 | der Akku | B1 | akumulator | akumulators |
| J613283 | Ostsee | B1 | Morze Bałtyckie • Baltijas jūra | Baltijas jūra |
| J105961 | salzig | B1 | poprawiać | sāļš |
| J160280 | die Milliarde | B1 | miliard | miljards |
| J781426 | die Plattform | B1 | platforma | platforma |
| J103508 | zugänglich | B1 | dostępny | pieejams |
| J537599 | der Knödel | B1 | knedel | klimpa |
| J932918 | der Metzger | B1 | rzeźnik | miesnieks |
| J531340 | die Reservierung | B1 | rezerwacja | rezervācija |
| J996571 | die Wissenschaft | B1 | nauka | zinātne |
| J213762 | außen | B1 | na zewnątrz | ārpusē |
| J746205 | der Hausmeister | B1 | dozorca | apsaimniekotājs |
| J923237 | das Trinkgeld | B1 | napiwek | dzeramnauda |
| J482273 | ausschließen | B1 | wykluczać | izslēgt |
| J793512 | der Schreck | B1 | przestrach | izbīlis |
| J684012 | violett | B1 | fioletowy | violets |
| J704372 | betrunken | B1 | pijany | piedzēries |
| J949648 | der Einbruch | B1 | włamanie | ielaušanās |
| J122129 | der Spot | B1 | spot reklamowy | reklāmas klips |
| J636097 | ungewöhnlich | B1 | niezwykły | neparasts |
| J274868 | die Türkei | B1 | Turcja | Turcija |
| J610834 | bloggen | B1 | blogować | rakstīt blogu |
| J824008 | der Kunststoff | B1 | tworzywo sztuczne | plastmasa |
| J301407 | begeistert | B1 | zachwycony | sajūsmināts |
| J822132 | das Mobiltelefon | B1 | telefon komórkowy | mobilais tālrunis |
| J586439 | tanken | B1 | tankować | uzpildīt degvielu |
| J124666 | der/die Kranke | B1 | chory | slimnieks |
| J214260 | die Distanz | B1 | odległość | attālums |
| J644221 | schick | B1 | szykowny | elegants |
| J141547 | der Wohnort | B1 | miejsce zamieszkania | dzīvesvieta |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J539956 | twittern | B1 | tweetować | tvītot |
| J885519 | das Tennis | B1 | tenis | teniss |
| J202401 | die Couch | B1 | Gauč | dīvāns |
| J690135 | beantragen | B1 | składać wniosek | pieprasīt |
| J717717 | das Lexikon | B1 | encyklopedia | enciklopēdija |
| J726744 | anzeigen | B1 | zgłaszać na policję | ziņot (policijai) |
| J211671 | das Waschmittel | B1 | proszek do prania | mazgāšanas līdzeklis |
| J449403 | der Faktor | B1 | czynnik | faktors |
| J627534 | der Betreuer | B1 | opiekun | aprūpētājs |
| J151640 | die Theorie | B1 | teoria | teorija |
| J654656 | soviel | B1 | o ile | cik |
| J800202 | das Hilfsmittel | B1 | środek pomocniczy | palīglīdzeklis |
| J817472 | anhaben | B1 | mieć na sobie | būt mugurā |
| J176133 | nirgendwo | B1 | nigdzie | nekur |
| J139088 | inklusive | B1 | włącznie z | ieskaitot |
| J102314 | die Vollzeit | B1 | pełny etat | pilna slodze |
| J270014 | der Respekt | B1 | szacunek | cieņa |
| J421363 | der Umweltschutz | B1 | Ochrana životního prostředí | vides aizsardzība |
| J609307 | wirken | B1 | działać • iedarboties | iedarboties |
| J308898 | die Grafik | B1 | grafika | grafika |
| J270774 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J167660 | ansprechen | B1 | zagadywać | uzrunāt |
| J190142 | der Ausdruck | B1 | wyrażenie | izteiciens |
| J710421 | die Zustimmung | B1 | zgoda | piekrišana |
| J646995 | sodass | B1 | tak że | tā ka |
| J317851 | vergnügt | B1 | wesoły | jautrs |
| J454275 | die Gitarre | B1 | gitara | ģitāra |
| J220885 | ausrichten | B1 | przekazywać | nodot (ziņu) |
| J926795 | das Taschentuch | B1 | chusteczka | kabatlakats |
| J919136 | die Mobilität | B1 | mobilność | mobilitāte |
| J602322 | die Kneipe | B1 | knajpa | krogs |
| J645730 | die Vermietung | B1 | wynajem | izīrēšana |
| J642740 | der Profi | B1 | zawodowiec | profesionālis |
| J941367 | zusätzlich | B1 | dodatkowy | papildu |
| J376920 | die Zahlung | B1 | płatność | maksājums |
| J175140 | die Nachhilfe | B1 | korepetycje | privātstundas |
| J229878 | okay | B1 | okej | labi |
| J967236 | vorhaben | B1 | zamierzać | plānot |
| J189217 | die Halbpension | B1 | niepełne wyżywienie | pusiepansija |
| J174360 | alternativ | B1 | Alternativní | alternatīvs |
| J855211 | der Anrufbeantworter | B1 | automatyczna sekretarka | automātiskais atbildētājs |
| J429276 | das Abo | B1 | abonament | abonements |
| J675037 | das Modul | B1 | moduł | modulis |
| J821311 | die Rückmeldung | B1 | informacja zwrotna | atgriezeniskā saite |
| J280463 | die Verabredung | B1 | umówione spotkanie | tikšanās |
| J850424 | das Amt | B1 | urząd | iestāde |
| J934618 | die Berufsschule | B1 | szkoła zawodowa | arodskola |
| J209523 | der Sozialarbeiter | B1 | pracownik socjalny | sociālais darbinieks |
| J258865 | zerstören | B1 | niszczyć | iznīcināt |
| J857570 | der Kursleiter | B1 | prowadzący kurs | kursa vadītājs |
| J523436 | der Unternehmer | B1 | przedsiębiorca | uzņēmējs |
| J431193 | die DVD | B1 | DVD | DVD |
| J314189 | die Zweitsprache | B1 | drugi język | otrā valoda |
| J255784 | verschmutzen | B1 | zanieczyszczać | piesārņot |
| J592514 | die Teilzeit | B1 | niepełny etat | nepilna slodze |
| J393569 | schminken | B1 | malować się | grimēties |
| J172356 | national | B1 | narodowy | nacionāls |
| J532712 | voneinander | B1 | od siebie | vienam no otra |
| J961559 | der Fachmann | B1 | specjalista | speciālists |
| J299173 | der Transport | B1 | transport | transports |
| J522920 | die Erholung | B1 | wypoczynek | atpūta |
| J571762 | die Wanderung | B1 | wędrówka | pārgājiens |
| J343523 | cool | B1 | fajny | forši |
| J360103 | die Terrasse | B1 | taras | terase |
| J737235 | spüren | B1 | czuć | sajust |
| J765910 | die Zange | B1 | obcęgi | knaibles |
| J589232 | hinweisen | B1 | wskazywać | norādīt |
| J645510 | die Förderung | B1 | wsparcie | atbalsts |
| J138508 | der Übersetzer | B1 | tłumacz | tulkotājs |
| J311069 | staubsaugen | B1 | odkurzać | sūkt putekļus |
| J633880 | statistisch | B1 | statystyczny | statistisks |
| J264609 | ankündigen | B1 | zapowiadać | paziņot |
| J383706 | der Einbrecher | B1 | włamywacz | kramplauzis |
| J289839 | zuordnen | B1 | przyporządkowywać | piekārtot |
| J864896 | der Azubi | B1 | praktykant | māceklis |
| J912385 | die Badewanne | B1 | wanna | vanna |
| J108280 | der Hersteller | B1 | producent | ražotājs |
| J199973 | genauso | B1 | tak samo | tieši tāpat |
| J576309 | Medien | B1 | media | plašsaziņas līdzekļi |
| J646876 | das Haustier | B1 | zwierzę domowe | mājdzīvnieks |
| J414459 | bloggen | B1 | knajpa | rakstīt blogu |
| J372962 | der Beleg | B1 | paragon | čeks |
| J787878 | salzig | B1 | słony | sāļš |
| J812698 | der Kloß | B1 | knedel | klimpa |
| J279466 | das Souvenir | B1 | pamiątka | suvenīrs |
| J703130 | die Diskothek | B1 | dyskoteka | diskotēka |
| J474772 | anschnallen | B1 | zapinać pasy | piesprādzēties |
| J495991 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J472359 | zählen | B1 | liczyć | skaitīt |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J268965 | die Zauberei | B2 | czary | burvestība |
| J696666 | die Episode | B2 | odcinek | sērija |
| J534673 | primitiv | B2 | prymitywny | primitīvs |
| J896846 | das Monster | B2 | potwór | briesmonis |
| J694056 | bewirken | B2 | powodować | panākt |
| J560247 | bereithalten | B2 | mieć w pogotowiu | turēt gatavībā |
| J528373 | der Nachtisch | B2 | deser | deserts |
| J715079 | heikel | B2 | drażliwy | delikāts |
| J695659 | zueinander | B2 | do siebie | vienam pret otru |
| J516888 | der Anblick | B2 | widok | skats |
| J844906 | der Jeep | B2 | dżip | džips |
| J801051 | West | B2 | zachód | rietumi |
| J828757 | erstmal | B2 | najpierw | vispirms |
| J976072 | irgend | B2 | jakiś | kaut |
| J878617 | der/das Shuttle | B2 | autobus wahadłowy | maršruta transports |
| J323166 | ausfindig | B2 | odszukać | atrodams (ausfindig machen) |
| J652985 | italienisch | B2 | włoski | itāļu |
| J126013 | der Samurai | B2 | samuraj | samurajs |
| J368380 | himmlisch | B2 | niebiański | debešķīgs |
| J512525 | das Ego | B2 | ego | ego |
| J566124 | zusammenhalten | B2 | trzymać się razem | turēties kopā |
| J571456 | der Teenager | B2 | nastolatek | pusaudzis |
| J621579 | taugen | B2 | nadawać się | derēt |
| J438550 | reinziehen | B2 | wciągać | ievilkt |
| J743497 | der Zauberer | B2 | czarodziej | burvis |
| J413873 | der Krach | B2 | hałas | troksnis |
| J106221 | herrje | B2 | o rety | ak vai |
| J714577 | das Pfund | B2 | funt | mārciņa |
| J171311 | der/das Radar | B2 | radar | radars |
| J634567 | die Wende | B2 | zwrot | pagrieziens |
| J847874 | der Altar | B2 | ołtarz | altāris |
| J317567 | die Klippe | B2 | klif • klints | klints |
| J701591 | flehen | B2 | błagać | lūgties |
| J613920 | davonlaufen | B2 | uciekać | aizbēgt |
| J433164 | weggehen | B2 | odchodzić | aiziet |
| J993202 | offenbaren | B2 | ujawniać | atklāt |
| J767583 | der General | B2 | generał | ģenerālis |
| J633524 | wozu | B2 | po co | kam |
| J167474 | wiederkommen | B2 | wracać | atnākt atpakaļ |
| J365173 | hinsehen | B2 | patrzeć | paskatīties |
| J244892 | durchstehen | B2 | przetrwać | izturēt |
| J211746 | vielmals | B2 | bardzo | daudzkārt |
| J913265 | das Halloween | B2 | Halloween | Helovīns |
| J639932 | naiv | B2 | naiwny | naivs |
| J648115 | die Staffel | B2 | sezon | sezona (seriāla) |
| J157332 | anheuern | B2 | najmować • nolīgt | nolīgt |
| J936528 | das Dynamit | B2 | dynamit | dinamīts |
| J894529 | das Attentat | B2 | zamach | atentāts |
| J552402 | der Papa | B2 | tata | tētis |
| J243491 | schiefgehen | B2 | nie udać się | neizdoties |
| J872688 | der Kram | B2 | graty | krāmi |
| J929656 | der Dolch | B2 | sztylet | duncis |
| J479345 | reinkommen | B2 | wchodzić | ienākt |
| J693977 | charmant | B2 | czarujący | burvīgs |
| J990416 | der Franzose | B2 | Francuz | francūzis |
| J673268 | der Produzent | B2 | producent | producents |
| J270982 | der Albtraum | B2 | koszmar | murgs |
| J565659 | ausdenken | B2 | wymyślać | izdomāt |
| J822911 | der Leutnant | B2 | porucznik | leitnants |
| J797671 | zuschlagen | B2 | uderzać | iesist |
| J416762 | lutschen | B2 | ssać | sūkāt |
| J655594 | anderthalb | B2 | półtora | pusotra |
| J180064 | die Ehrlichkeit | B2 | uczciwość | godīgums |
| J848466 | wehren | B2 | bronić się | aizstāvēties |
| J435232 | der Single | B2 | singiel | neprecēts cilvēks |
| J295949 | moralisch | B2 | moralny | morāls |
| J346837 | beinhalten | B2 | zawierać | ietvert |
| J757137 | der Fang | B2 | połów | loms |
| J225002 | zerbrechen | B2 | rozbijać się | saplīst |
| J493792 | der Highway | B2 | autostrada | šoseja |
| J533995 | rausholen | B2 | wyciągać | izvilkt ārā |
| J665109 | fertigmachen | B2 | kończyć | pabeigt |
| J722321 | kassieren | B2 | inkasować | iekasēt |
| J250222 | egoistisch | B2 | egoistyczny | egoistisks |
| J941169 | der Check | B2 | kontrola | pārbaude |
| J993744 | die Dankbarkeit | B2 | wdzięczność | pateicība |
| J663462 | der Flieger | B2 | samolot | lidmašīna |
| J233553 | hinlegen | B2 | kłaść | nolikt |
| J508814 | der Farmer | B2 | farmer | fermeris |
| J827559 | schnappen | B2 | łapać | sagrābt |
| J294350 | ausrauben | B2 | obrabować | aplaupīt |
| J598796 | der Verlass | B2 | poleganie | paļaušanās |
| J588878 | die Patrouille | B2 | patrol | patruļa |
| J597816 | einmalig | B2 | jednorazowy | vienreizējs |
| J426773 | die Unschuld | B2 | niewinność | nevainība |
| J813029 | rummachen | B2 | obściskiwać się | skūpstīties |
| J500245 | kontaktieren | B2 | kontaktować się | sazināties |
| J834908 | krass | B2 | ostry | krass |
| J345546 | hegen | B2 | żywić | lolot |
| J179423 | aufsetzen | B2 | rozpoznawać | uzlikt |
| J839604 | der Orden | B2 | order | ordenis |
| J290646 | zusammenbrechen | B2 | załamywać się | sabrukt |
| J986028 | hiervon | B2 | z tego | no šī |
| J842665 | untergehen | B2 | tonąć | nogrimt |
| J194849 | eigenartig | B2 | osobliwy | savāds |
| J900267 | klarmachen | B2 | wyjaśniać | izskaidrot |
| J892512 | einzigartig | B2 | ponownie | unikāls |
| J160282 | griechisch | B2 | grecki | grieķu |
| J805164 | aufsuchen | B2 | odwiedzać | apmeklēt |
| J459987 | plagen | B2 | dręczyć | mocīt |
| J903348 | die Formel | B2 | wzór | formula |
| J295190 | der Boss | B2 | szef | boss |
| J118488 | auftauchen | B2 | pojawiać się | parādīties |
| J358879 | englisch | B2 | angielski | angļu |
| J601512 | der Herrscher | B2 | władca | valdnieks |
| J424597 | schwindlig | B2 | oszołomiony | reibonīgs |
| J184035 | der Psychopath | B2 | psychopata | psihopāts |
| J310017 | die Uhrzeit | B2 | godzina | pulksteņa laiks |
| J654469 | der Astronaut | B2 | astronauta | astronauts |
| J152033 | die Website | B2 | strona internetowa | tīmekļa vietne |
| J834637 | wobei | B2 | przy czym | pie kam |
| J544740 | immerhin | B2 | przynajmniej | tomēr |
| J623190 | mexikanisch | B2 | meksykański | meksikāņu |
| J350049 | die Melodie | B2 | Melodie | melodija |
| J687826 | die Perspektive | B2 | perspektywa | perspektīva |
| J342038 | aktivieren | B2 | aktywować | aktivizēt |
| J592887 | riskant | B2 | ryzykowny | riskants |
| J727565 | hegen | B2 | Chovat | lolot |
| J131369 | wund | B2 | obolały | ievainots |
| J341271 | amerikanisch | B2 | amerykański | amerikāņu |
| J141677 | spirituell | B2 | duchowy | garīgs |
| J919563 | rammen | B2 | taranować | ietriekties |
| J462302 | die Trompete | B2 | trąbka | trompete |
| J930633 | hierhin | B2 | tutaj | šurp |
| J454755 | wundervoll | B2 | cudowny | brīnišķīgs |
| J702897 | abhauen | B2 | zwiewać | aizlaisties |
| J802817 | logisch | B2 | logiczny | loģisks |
| J153869 | infizieren | B2 | zarażać | inficēt |
| J717787 | die Kreatur | B2 | stworzenie | radījums |
| J601988 | der Tumor | B2 | guz | audzējs |
| J105920 | die Schenke | B2 | karczma | krogs |
| J349696 | der Scherz | B2 | żart | joks |
| J348128 | ernennen | B2 | mianować | iecelt |
| J161780 | antun | B2 | robić | nodarīt |
| J923148 | verwunden | B2 | ranić | ievainot |
| J257586 | hierbei | B2 | przy tym | pie tam |
| J898506 | griechisch | B2 | Řecký | grieķu |
| J413764 | die Medaille | B2 | medal | medaļa |
| J882286 | weglaufen | B2 | uciekać | aizbēgt |
| J610951 | wiederhaben | B2 | odzyskać | dabūt atpakaļ |
| J455827 | abschneiden | B2 | odcinać | nogriezt |
| J733625 | rauskommen | B2 | wychodzić | iznākt ārā |
| J203928 | aufwachsen | B2 | Vyrůstat | uzaugt |
| J311523 | der Flecken | B2 | plama | traips |
| J805945 | ohnehin | B2 | i tak | tā kā tā |
| J662255 | widerstehen | B2 | opierać się | pretoties |
| J420519 | ducken | B2 | schylać się | pieliekties |
| J899374 | fernhalten | B2 | trzymać z dala | turēt pa gabalu |
| J629768 | zerrissen | B2 | podarty | saplēsts |
| J103814 | hinbringen | B2 | zanosić | aiznest |
| J639129 | die Invasion | B2 | inwazja | iebrukums |
| J361237 | der Schurke | B2 | łotr | nelietis |
| J806882 | anspannen | B2 | napinać | sasprindzināt |
| J390067 | der Euro | B2 | euro | eiro |
| J586797 | misstrauisch | B2 | nieufny | neuzticīgs |
| J916141 | die Predigt | B2 | kazanie | sprediķis |
| J143286 | jedermann | B2 | każdy | ikviens |
| J996407 | der Pirat | B2 | pirat | pirāts |
| J563353 | vorgeben | B2 | udawać | izlikties |
| J250466 | der Prophet | B2 | prorok | pravietis |
| J886351 | stundenlang | B2 | godzinami | stundām ilgi |
| J373404 | leidenschaftlich | B2 | namiętny | kaislīgs |
| J152296 | die Phase | B2 | faza | fāze |
| J749656 | die Vision | B2 | wizja | vīzija |
| J182518 | das Motiv | B2 | motyw | motīvs |
| J799387 | ticken | B2 | tykać | tikšķēt |
| J634465 | unsichtbar | B2 | niewidzialny | neredzams |
| J870669 | der Cent | B2 | cent | cents |
| J813284 | die Mama | B2 | mama | mamma |
| J342754 | kichern | B2 | chichotać | ķiķināt |
| J241384 | der Knall | B2 | huk | blīkšķis |
| J803450 | magisch | B2 | magiczny | maģisks |
| J490743 | die Korrektur | B2 | korekta | labojums |
| J129601 | der Sektor | B2 | sektor | sektors |
| J862415 | sicherlich | B2 | z pewnością | noteikti |
| J331893 | selbe | B2 | ten sam | tas pats |
| J369716 | der Hintern | B2 | tyłek | dibens |
| J179796 | der Gewinner | B2 | zwycięzca | uzvarētājs |
| J121528 | das Casino | B2 | kasyno | kazino |
| J202026 | der Prinz | B2 | książę | princis |
| J311545 | der Zwerg | B2 | krasnolud | rūķis |
| J683586 | simpel | B2 | prosty | vienkāršs |
| J942795 | der Pool | B2 | basen | baseins |
| J127324 | der Butler | B2 | kamerdyner | sulainis |
| J843187 | die Info | B2 | informacja • informācija | informācija |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J919820 | das Geschrei | B2 | krzyk | kliegšana |
| J579680 | der Standort | B2 | lokalizacja | atrašanās vieta |
| J545272 | albern | B2 | głupkowaty | muļķīgs |
| J525920 | die Auszeit | B2 | przerwa | pārtraukums |
| J355436 | der Herzinfarkt | B2 | zawał serca | infarkts |
| J613520 | der Stopp | B2 | stop | stop |
| J947251 | durchdrehen | B2 | wariować | zaudēt savaldību |
| J279957 | wovon | B2 | z czego | no kā |
| J552668 | die Karre | B2 | gruchot | vecs auto |
| J605718 | zukommen | B2 | zbliżać się | tuvoties |
| J195640 | anonym | B2 | anonimowy | anonīms |
| J414836 | der Clown | B2 | klaun • klauns | klauns |
| J536445 | bewaffnen | B2 | uzbrajać | apbruņot |
| J945955 | keineswegs | B2 | bynajmniej | nekādā ziņā |
| J990653 | das Argument | B2 | argument | arguments |
| J626574 | das Anzeichen | B2 | oznaka | pazīme |
| J380246 | erstatten | B2 | zwracać | atlīdzināt |
| J882664 | das Komitee | B2 | komitet | komiteja |
| J447955 | anschreien | B2 | krzyczeć na | uzkliegt |
| J642065 | auftreiben | B2 | zdobywać | sadabūt |
| J189832 | der Ausbruch | B2 | ucieczka | izlaušanās |
| J494362 | das Exemplar | B2 | egzemplarz | eksemplārs |
| J887494 | recherchieren | B2 | badać | pētīt |
| J140179 | der Champion | B2 | mistrz | čempions |
| J334745 | wegtreten | B2 | rozejść się | atkāpties |
| J241646 | deaktivieren | B2 | dezaktywować | deaktivizēt |
| J242295 | schnattern | B2 | paplać | pļāpāt |
| J932785 | hingehen | B2 | iść tam | aiziet turp |
| J965195 | der Knabe | B2 | chłopiec | zēns |
| J651444 | benommen | B2 | oszołomiony | apdullis |
| J110514 | hinsetzen | B2 | siadać | apsēsties |
| J526340 | involvieren | B2 | angażować | iesaistīt |
| J244722 | liebevoll | B2 | czuły | mīlošs |
| J183030 | nochmal | B2 | jeszcze raz | vēlreiz |
| J777418 | der Sensor | B2 | czujnik | sensors |
| J232361 | die Flagge | B2 | flaga | karogs |
| J962029 | die Statue | B2 | posąg | statuja |
| J429291 | christlich | B2 | chrześcijański | kristīgs |
| J998207 | antreten | B2 | obejmować | stāties (amatā) |
| J585465 | zurecht | B2 | słusznie | pareizi |
| J286783 | fesseln | B2 | trzymać z dala | sasiet |
| J419271 | der Schwachsinn | B2 | bzdura | muļķības |
| J165616 | der Japaner | B2 | Japończyk | japānis |
| J297851 | die Kombination | B2 | kombinacja | kombinācija |
| J371409 | hinkommen | B2 | dotrzeć | nokļūt |
| J538094 | das Quartier | B2 | kwatera | mītne |
| J823498 | hinbringen | B2 | Donést | aiznest |
| J355536 | beichten | B2 | spowiadać się | izsūdzēt grēkus |
| J228824 | der Araber | B2 | Arab | arābs |
| J634849 | der Zivilist | B2 | cywil | civiliedzīvotājs |
| J220364 | der Zugriff | B2 | dostęp | piekļuve |
| J686931 | die Ewigkeit | B2 | urok | mūžība |
| J682965 | das Outfit | B2 | strój | tērps |
| J755914 | pusten | B2 | dmuchać | pūst |
| J843651 | talentiert | B2 | utalentowany | talantīgs |
| J922360 | der Kumpel | B2 | Kamarád | draugs |
| J174936 | mitspielen | B2 | grać razem | spēlēt līdzi |
| J392611 | adoptieren | B2 | adoptować | adoptēt |
| J815277 | mies | B2 | kiepski | slikts |
| J772994 | der Kaiser | B2 | cesarz | ķeizars |
| J563417 | evakuieren | B2 | ewakuować | evakuēt |
| J411027 | piepen | B2 | piszczeć | pīkstēt |
| J339270 | verleihen | B2 | pożyczać | aizdot |
| J793114 | besoffen | B2 | pijany | piedzēries |
| J535111 | das Ross | B2 | rumak | zirgs |
| J565952 | beschneiden | B2 | przycinać | apgriezt |
| J717026 | der Kurier | B2 | kurier | kurjers |
| J898419 | die Nachbarschaft | B2 | sąsiedztwo | apkaime |
| J248736 | die Mutti | B2 | mamusia | mammīte |
| J446616 | der Reiz | B2 | urok | pievilcība |
| J989164 | das Dinner | B2 | kolacja | vakariņas |
| J744269 | unfassbar | B2 | niepojęty | neaptverams |
| J322556 | wegschicken | B2 | odsyłać | aizsūtīt prom |
| J207955 | der Hai | B2 | rekin | haizivs |
| J931123 | der/das Level | B2 | poziom | līmenis |
| J797572 | hinterlassen | B2 | zostawiać | atstāt |
| J702936 | der Henker | B2 | kat | bende |
| J984794 | verfluchen | B2 | przeklinać | nolādēt |
| J605488 | der Komplize | B2 | wspólnik | līdzdalībnieks |
| J583847 | die Heiligkeit | B2 | świętość | svētums |
| J865935 | loslegen | B2 | zabierać się | ķerties klāt |
| J271018 | die Suche | B2 | poszukiwanie | meklēšana |
| J618149 | wissenschaftlich | B2 | naukowy | zinātnisks |
| J747850 | die Chemikalie | B2 | chemikalia | ķīmiska viela |
| J360223 | die Villa | B2 | willa | villa |
| J832308 | der Kater | B2 | kocur | runcis |
| J440081 | erstellen | B2 | sporządzać | izveidot |
| J925006 | schubsen | B2 | popychać | pagrūst |
| J652850 | das Medium | B2 | medium | medijs |
| J506363 | der Amerikaner | B2 | Amerykanin | amerikānis |
| J982600 | entgehen | B2 | umykać | izvairīties |
| J176038 | elektronisch | B2 | elektroniczny | elektronisks |
| J712509 | aufsteigen | B2 | wznosić się | pacelties |
| J401445 | irgendwer | B2 | ktoś | kāds |
| J316353 | der Roboter | B2 | robot | robots |
| J683216 | der Abdruck | B2 | odcisk | nospiedums |
| J950097 | der Wal | B2 | rozpoznawać | valis |
| J246943 | ergehen | B2 | wieść się | klāties |
| J250878 | hinrichten | B2 | stracić | sodīt ar nāvi |
| J325701 | hiermit | B2 | niniejszym | ar šo |
| J466704 | der Eindringling | B2 | intruz | iebrucējs |
| J884704 | der Charme | B2 | urok | šarms |
| J356024 | betreten | B2 | wchodzić do | ieiet |
| J455822 | widerfahren | B2 | przytrafiać się | notikt (ar kādu) |
| J839528 | flippen | B2 | informacja | uzsist (monētu) |
| J578736 | anfahren | B2 | potrącać | uzbraukt |
| J232781 | der Wahnsinn | B2 | szaleństwo | neprāts |
| J847962 | verloren | B2 | zgubiony | pazudis |
| J566996 | geheimnisvoll | B2 | tajemniczy | noslēpumains |
| J625898 | das Profil | B2 | profil | profils |
| J503948 | der Italiener | B2 | Włoch | itālis |
| J523523 | obdachlos | B2 | bezdomny | bezpajumtnieks |
| J310843 | schwedisch | B2 | szwedzki | zviedru |
| J358447 | das Meeting | B2 | spotkanie | sanāksme |
| J102829 | keinerlei | B2 | żaden | nekāds |
| J665298 | auflegen | B2 | odkładać słuchawkę | nolikt klausuli |
| J626439 | unterliegen | B2 | przegrywać | zaudēt |
| J746848 | derzeit | B2 | obecnie | pašlaik |
| J569272 | das Angesicht | B2 | oblicze | seja |
| J921948 | einbringen | B2 | przynosić | ienest |
| J921100 | die Schublade | B2 | szuflada | atvilktne |
| J944069 | hochgehen | B2 | wybuchać | uzsprāgt |
| J674436 | dran | B2 | przy tym | klāt |
| J717749 | wiedererkennen | B2 | rozpoznawać | atpazīt |
| J934707 | das Schicksal | B2 | los | liktenis |
| J309156 | neidisch | B2 | zazdrosny | skaudīgs |
| J650824 | der Terrorist | B2 | terrorysta | terorists |
| J334563 | futtern | B2 | wcinać | ēst (sarunvalodā) |
| J657902 | die Legende | B2 | legenda | leģenda |
| J584053 | der Zwang | B2 | przymus | piespiešana |
| J816683 | das Gebiss | B2 | uzębienie | zobi |
| J688700 | quietschen | B2 | skrzypieć | čīkstēt |
| J946296 | die Story | B2 | historia | stāsts |
| J800795 | das Tagebuch | B2 | pamiętnik | dienasgrāmata |
| J723472 | der Dollar | B2 | dolar | dolārs |
| J186708 | die Lektion | B2 | lekcja | mācība |
| J307043 | der Applaus | B2 | oklaski | aplausi |
| J348788 | klassisch | B2 | klasyczny | klasisks |
| J186391 | der Gestank | B2 | smród | smirdoņa |
| J790362 | das Kokain | B2 | kokaina | kokaīns |
| J542089 | losgehen | B2 | zaczynać się | sākties |
| J279562 | katholisch | B2 | katolicki | katolisks |
| J230623 | russisch | B2 | rosyjski | krievu |
| J174425 | der Bischof | B2 | biskup | bīskaps |
| J518827 | ausnutzen | B2 | wykorzystywać | izmantot |
| J171361 | das Mail | B2 | e-mail | e-pasts |
| J730121 | zart | B2 | delikatny | maigs |
| J133780 | der Wurm | B2 | robak | tārps |
| J692026 | das Universum | B2 | wszechświat | Visums |
| J809368 | das Schwert | B2 | miecz | zobens |
| J164904 | heutzutage | B2 | obecnie | mūsdienās |
| J224200 | der Ermittler | B2 | śledczy | izmeklētājs |
| J406122 | die Kommode | B2 | komoda | kumode |
| J598172 | die Drohne | B2 | dron | drons |
| J331430 | der Schwachkopf | B2 | głupek | muļķis |
| J509906 | die Emotion | B2 | emocja | emocija |
| J320036 | das Archiv | B2 | archiwum | arhīvs |
| J296216 | das Anwesen | B2 | posiadłość | muiža |
| J946224 | beeindruckend | B2 | imponujący | iespaidīgs |
| J953088 | besagen | B2 | oznaczać | nozīmēt |
| J938484 | das Klo | B2 | kibel | tualete |
| J639578 | der Yankee | B2 | jankes | jenkijs |
| J295814 | der Herzog | B2 | książę | hercogs |
| J264119 | dahinter | B2 | za tym | aiz tā |
| J524704 | nirgendwohin | B2 | donikąd | nekur |
| J632796 | die Division | B2 | dywizja | divīzija |
| J214306 | die Perle | B2 | perła | pērle |
| J935088 | vielmals | B2 | prymitywny | daudzkārt |
| J410443 | kreischen | B2 | wrzeszczeć | spiegt |
| J403985 | die Parade | B2 | parada | parāde |
| J713334 | die Logik | B2 | logika | loģika |
| J892175 | der Coach | B2 | trener | treneris |
| J707179 | der Berliner | B2 | berlińczyk | berlīnietis |
| J671595 | die Melodie | B2 | melodia | melodija |
| J831197 | diesmal | B2 | tym razem | šoreiz |
| J828867 | nervig | B2 | denerwujący | kaitinošs |
| J615159 | lesbisch | B2 | lesbijski | lesbisks |
| J811508 | der Geier | B2 | sęp | grifs |
| J914548 | der Ranger | B2 | strażnik leśny | mežsargs |
| J993851 | die Ausschau | B2 | wypatrywanie | raudzīšanās |
| J928693 | weitergehen | B2 | iść dalej | iet tālāk |
| J424637 | gigantisch | B2 | gigantyczny | gigantisks |
| J542892 | sehnen | B2 | tęsknić | ilgoties |
| J217061 | flirten | B2 | flirtować | flirtēt |
| J811514 | einbauen | B2 | wbudowywać | iebūvēt |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J860522 | der Impuls | B2 | impuls | impulss |
| J517899 | homosexuell | B2 | homoseksualny | homoseksuāls |
| J178560 | der Abschaum | B2 | męty | padibenes |
| J807313 | die Folter | B2 | tortury | spīdzināšana |
| J335221 | ausrasten | B2 | wściekać się | zaudēt savaldību |
| J959268 | vorfahren | B2 | podjeżdżać | piebraukt |
| J856335 | herumlaufen | B2 | chodzić wkoło | staigāt apkārt |
| J666010 | die Bande | B2 | banda | banda |
| J931302 | einzigartig | B2 | wyjątkowy | unikāls |
| J521277 | vorwerfen | B2 | zarzucać | pārmest |
| J375639 | die Version | B2 | wersja | versija |
| J896468 | der Rebell | B2 | buntownik | dumpinieks |
| J825810 | die Depression | B2 | depresja | depresija |
| J236247 | vergraben | B2 | zakopywać | aprakt |
| J847791 | verdecken | B2 | zasłaniać | aizsegt |
| J802037 | auffinden | B2 | odnajdywać | atrast |
| J825965 | der Mythos | B2 | mit | mīts |
| J327787 | wiedergutmachen | B2 | naprawiać | izlabot |
| J441614 | das Pony | B2 | kucyk | ponijs |
| J270829 | die Konzentration | B2 | koncentracja | koncentrēšanās |
| J106132 | ausrechnen | B2 | obliczać | aprēķināt |
| J255449 | verflucht | B2 | przeklęty | nolādēts |
| J758729 | der/das Alien | B2 | kosmita | citplanētietis |
| J233687 | die Heirat | B2 | ślub | laulības |
| J520112 | der Kardinal | B2 | kardynał | kardināls |
| J311590 | die Suite | B2 | apartament | luksusnumurs |
| J365644 | erstechen | B2 | zadźgać | nodurt |
| J975519 | der Master | B2 | magisterium | maģistra grāds |
| J711833 | die Ewigkeit | B2 | wieczność | mūžība |
| J918391 | dreckig | B2 | brudny | netīrs |
| J771346 | der Ritter | B2 | rycerz | bruņinieks |
| J976289 | japanisch | B2 | japoński | japāņu |
| J290752 | der Mandant | B2 | klient | klients (advokāta) |
| J742937 | vormachen | B2 | pokazywać | parādīt priekšā |
| J856637 | die Pest | B2 | dżuma | mēris |
| J853683 | hoffnungslos | B2 | beznadziejny | bezcerīgs |
| J679846 | das Wrack | B2 | wrak | vraks |
| J349755 | nee | B2 | nie | nē |
| J245073 | komplex | B2 | złożony | komplekss |
| J750599 | auffangen | B2 | łapać | noķert |
| J257990 | hinfahren | B2 | jechać tam | aizbraukt turp |
| J246740 | aufsetzen | B2 | zakładać | uzlikt |
| J226422 | profitieren | B2 | korzystać | gūt labumu |
| J514329 | besorgt | B2 | zaniepokojony | norūpējies |
| J923783 | umlegen | B2 | przekładać | nolikt (citādi) |
| J308889 | hilfreich | B2 | pomocny | noderīgs |
| J533269 | hierherkommen | B2 | przychodzić tutaj | atnākt šurp |
| J614729 | das Autogramm | B2 | autograf | autogrāfs |
| J220271 | angucken | B2 | oglądać | apskatīt |
| J982021 | die Wirklichkeit | B2 | rzeczywistość | īstenība |
| J406189 | der Helikopter | B2 | helikopter | helikopters |
| J956952 | womit | B2 | czym | ar ko |
| J905001 | aufteilen | B2 | dzielić | sadalīt |
| J704086 | drauf | B2 | na tym | virsū |
| J308551 | reinlassen | B2 | wpuszczać | ielaist |
| J761640 | erschaffen | B2 | stwarzać | radīt |
| J559755 | die Substanz | B2 | substancja | viela |
| J654902 | der/das Dschungel | B2 | dżungla | džungļi |
| J263551 | die Zivilisation | B2 | cywilizacja | civilizācija |
| J440880 | der Pfeil | B2 | strzała | bulta |
| J345774 | programmieren | B2 | programować | programmēt |
| J820456 | der Tiger | B2 | tygrys | tīģeris |
| J864395 | das Motto | B2 | motto | devīze |
| J114818 | quitt | B2 | kwita | kvit |
| J726009 | spendieren | B2 | Zaplatit | izmaksāt |
| J337672 | einfangen | B2 | łapać | noķert |
| J813033 | der Zentimeter | B2 | centymetr | centimetrs |
| J759751 | die Halluzination | B2 | halucynacja | halucinācija |
| J268538 | eklig | B2 | obrzydliwy | pretīgs |
| J200373 | erneut | B2 | ponownie | atkal |
| J886980 | der Bursche | B2 | chłopak | puisis |
| J140413 | verstorben | B2 | zmarły | miris |
| J193519 | die Veranda | B2 | weranda | veranda |
| J731924 | der Abgeordneter | B2 | poseł | deputāts |
| J802334 | vermasseln | B2 | spartaczyć | sabojāt |
| J781198 | ausleihen | B2 | pożyczać | aizņemties |
| J471350 | das Experiment | B2 | eksperyment | eksperiments |
| J660039 | der Schuft | B2 | łajdak | nelietis |
| J862262 | wonach | B2 | czego | pēc kā |
| J309394 | bunkern | B2 | gromadzić | uzkrāt |
| J197526 | reinlegen | B2 | nabierać | piemānīt |
| J814698 | nachkommen | B2 | przyjść później | nākt pakaļ |
| J977869 | drunter | B2 | pod spodem | apakšā |
| J734034 | rausgehen | B2 | wychodzić | iziet ārā |
| J473058 | arabisch | B2 | arabski | arābu |
| J875567 | das Turnier | B2 | turniej | turnīrs |
| J712629 | die Kutsche | B2 | powóz | kariete |
| J152576 | eingreifen | B2 | interweniować | iejaukties |
| J795463 | bluffen | B2 | blefować | blefot |
| J454476 | die Wut | B2 | złość | niknums |
| J414913 | der Teufel | B2 | diabeł | velns |
| J234641 | medizinisch | B2 | medyczny | medicīnisks |
| J273030 | der Segen | B2 | błogosławieństwo | svētība |
| J396507 | der Clown | B2 | klaun | klauns |
| J330543 | das Finale | B2 | finał | fināls |
| J638291 | ansetzen | B2 | wyznaczać | noteikt (laiku) |
| J350784 | der Knecht | B2 | parobek | kalps |
| J287609 | das Budget | B2 | budżet | budžets |
| J857728 | die Pasta | B2 | makaron | pasta (makaroni) |
| J161479 | zusammenarbeiten | B2 | współpracować | sadarboties |
| J464877 | wiedererkennen | B2 | rozpoznawać • atpazīt | atpazīt |
| J585180 | die Prinzessin | B2 | księżniczka | princese |
| J259941 | offensichtlich | B2 | oczywiście | acīmredzami |
| J984330 | voreilig | B2 | pochopny | pārsteidzīgs |
| J808945 | letztendlich | B2 | ostatecznie | galu galā |
| J840710 | verdorben | B2 | zepsuty | sabojāts |
| J345557 | weltweit | B2 | na całym świecie | pasaulē |
| J969982 | das Set | B2 | zestaw | komplekts |
| J205590 | wiehern | B2 | rżeć | zviegt |
| J527707 | vornehm | B2 | dystyngowany | cēls |
| J461456 | der Zauber | B2 | czar | burvība |
| J368671 | ablaufen | B2 | przebiegać | noritēt |
| J860125 | pennen | B2 | spać | gulēt (sarunvalodā) |
| J461746 | der Jude | B2 | Żyd | ebrejs |
| J705838 | die Info | B2 | informacja | informācija |
| J275343 | der Wal | B2 | wieloryb | valis |
| J474565 | der Generator | B2 | generator | ģenerators |
| J439139 | fies | B2 | podły | nejauks |
| J417465 | der Wolf | B2 | wilk | vilks |
| J387202 | der Knast | B2 | pudło | cietums |
| J901233 | der Baron | B2 | baron | barons |
| J868793 | sicherstellen | B2 | zapewniać | nodrošināt |
| J757131 | runter | B2 | na dół | lejā |
| J508929 | aufwachsen | B2 | dorastać | uzaugt |
| J612909 | aushalten | B2 | wytrzymywać | izturēt |
| J817474 | benennen | B2 | nazywać | nosaukt |
| J199732 | der Informant | B2 | informator | informators |
| J646283 | reichlich | B2 | obfity | bagātīgs |
| J987201 | der Look | B2 | wygląd | izskats |
| J116820 | stattdessen | B2 | zamiast tego | tā vietā |
| J997127 | anstatt | B2 | zamiast | tā vietā |
| J519857 | der Freak | B2 | dziwak | dīvainis |
| J504380 | die Meile | B2 | mila | jūdze |
| J790640 | heutzutage | B2 | obecnie • mūsdienās | mūsdienās |
| J203558 | der Revolver | B2 | rewolwer | revolveris |
| J294791 | der Chinese | B2 | Chińczyk | ķīnietis |
| J643725 | der Cowboy | B2 | kowboj | kovbojs |
| J689396 | schnappen | B2 | Chňapnout | sagrābt |
| J294899 | vertreiben | B2 | wypędzać | padzīt |
| J641876 | der Diener | B2 | sługa | kalps |
| J870757 | heulen | B2 | płakać | raudāt |
| J209124 | der Psychiater | B2 | psychiatra | psihiatrs |
| J463148 | der Zaun | B2 | płot | žogs |
| J951508 | antik | B2 | antyczny | antīks |
| J171516 | psychisch | B2 | psychiczny | psihisks |
| J174858 | der Chauffeur | B2 | szofer | šoferis |
| J143985 | zufolge | B2 | według | saskaņā ar |
| J860935 | verschonen | B2 | oszczędzać | saudzēt |
| J799745 | die Ranch | B2 | ranczo | rančo |
| J729470 | wimmern | B2 | kwilić | vaidēt |
| J991573 | die Sirene | B2 | syrena | sirēna |
| J890531 | die Allianz | B2 | sojusz | alianse |
| J819652 | soweit | B2 | o ile | ciktāl |
| J265855 | das Privileg | B2 | przywilej | privilēģija |
| J506559 | exzellent | B2 | znakomity | izcils |
| J425620 | beeindruckt | B2 | pod wrażeniem | iespaidots |
| J714454 | die Reichweite | B2 | zasięg | sniedzamība |
| J472116 | die Halluzination | B2 | kat | halucinācija |
| J561537 | klammern | B2 | kurczowo trzymać się | pieķerties |
| J180263 | schmuggeln | B2 | przemycać | kontrabandēt |
| J963763 | die Zeremonie | B2 | ceremonia | ceremonija |
| J378126 | der/das Kilo | B2 | kilogram | kilograms |
| J202617 | loswerden | B2 | pozbywać się | tikt vaļā |
| J340166 | woran | B2 | o czym | pie kā |
| J234972 | eiskalt | B2 | lodowaty | ledusauksts |
| J736750 | der Assistent | B2 | asystent | asistents |
| J715213 | ihretwegen | B2 | z jej powodu | viņas dēļ |
| J837741 | der Abzug | B2 | potrącenie | atvilkšana |
| J951807 | die Magd | B2 | służąca | kalpone |
| J748101 | die Zigarre | B2 | cygaro | cigārs |
| J470264 | herbringen | B2 | przynosić tutaj | atnest šurp |
| J299709 | mitfahren | B2 | jechać razem | braukt līdzi |
| J451220 | entfernt | B2 | odległy | attāls |
| J108571 | der Spinner | B2 | świr | trakulis |
| J551353 | sichergehen | B2 | upewniać się | pārliecināties |
| J597500 | schnallen | B2 | kapować | saprast (sarunvalodā) |
| J456789 | bemerkenswert | B2 | godny uwagi | ievērojams |
| J897866 | doof | B2 | głupi | stulbs |
| J661640 | die Rakete | B2 | rakieta | raķete |
| J683819 | vorsprechen | B2 | brać udział w przesłuchaniu | noklausīties (aktierim) |
| J523967 | der Drink | B2 | drink | dzēriens |
| J592991 | die Bestie | B2 | bestia | zvērs |
| J560479 | der Inspektor | B2 | inspektor | inspektors |
| J993524 | identisch | B2 | identyczny | identisks |
| J863873 | anvertrauen | B2 | powierzać | uzticēt |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J827630 | erstklassig | B2 | pierwszorzędny | pirmklasīgs |
| J531644 | mitbekommen | B2 | zauważać | uztvert |
| J675195 | winzig | B2 | malutki | sīks |
| J856318 | aufgrund | B2 | z powodu | sakarā ar |
| J331327 | irisch | B2 | irlandzki | īru |
| J996270 | armselig | B2 | nędzny | nožēlojams |
| J455431 | andermal | B2 | innym razem | citreiz |
| J566851 | sexuell | B2 | seksualny | seksuāls |
| J537659 | anstarren | B2 | gapić się | blenzt |
| J471405 | die Wanze | B2 | pluskwa | blakts |
| J888395 | kommunizieren | B2 | komunikować się | sazināties |
| J996440 | der Brite | B2 | Brytyjczyk | brits |
| J571166 | scannen | B2 | skanować | skenēt |
| J162762 | pinkeln | B2 | sikać | čurāt |
| J361772 | der Krieger | B2 | wojownik | karotājs |
| J537586 | aufdecken | B2 | odkrywać | atklāt |
| J230228 | der Tower | B2 | wieża kontrolna | vadības tornis |
| J689958 | das Biest | B2 | bestia | zvērs |
| J920645 | der Kommunist | B2 | komunista | komunists |
| J565023 | ruinieren | B2 | rujnować | sabojāt |
| J926756 | das Echo | B2 | echo | atbalss |
| J874964 | das Visier | B2 | celownik | tēmeklis |
| J695101 | zur | B2 | do | uz (zu + der) |
| J719185 | spanisch | B2 | hiszpański | spāņu |
| J982568 | die Fee | B2 | wróżka | feja |
| J125675 | definitiv | B2 | zdecydowanie | noteikti |
| J210563 | ausflippen | B2 | świrować | zaudēt savaldību |
| J516279 | psychologisch | B2 | psychologiczny | psiholoģisks |
| J258581 | ausprobieren | B2 | wypróbowywać | izmēģināt |
| J259613 | technisch | B2 | techniczny | tehnisks |
| J916860 | ungern | B2 | niechętnie | negribīgi |
| J875338 | umbringen | B2 | zabijać | nogalināt |
| J735663 | weitergeben | B2 | przekazywać | nodot tālāk |
| J925649 | krachen | B2 | trzaskać | brīkšķēt |
| J757530 | weiterhin | B2 | nadal | arī turpmāk |
| J966555 | die Crew | B2 | załoga | apkalpe |
| J850680 | erstaunlich | B2 | zdumiewający | pārsteidzošs |
| J162327 | hinkriegen | B2 | dawać radę | padarīt |
| J882963 | weswegen | B2 | dlaczego | kāpēc |
| J754411 | die Wurzel | B2 | korzeń | sakne |
| J346743 | dastehen | B2 | stać tam | stāvēt |
| J865852 | ausstehen | B2 | znosić | ciest |
| J537714 | entspannen | B2 | relaksować się | atslābināties |
| J748425 | worauf | B2 | na co | uz ko |
| J560579 | die Autopsie | B2 | sekcja zwłok | autopsija |
| J134256 | die Frequenz | B2 | częstotliwość | frekvence |
| J396030 | das Nickerchen | B2 | drzemka | snauda |
| J345835 | durchsuchen | B2 | przeszukiwać | pārmeklēt |
| J554443 | offensichtlich | B2 | namiętny | acīmredzami |
| J237522 | die Liga | B2 | liga | līga |
| J912498 | der Aufstand | B2 | powstanie | sacelšanās |
| J745733 | tragisch | B2 | tragiczny | traģisks |
| J779658 | vorbeischauen | B2 | wpadać | ienākt ciemos |
| J875359 | die Ranch | B2 | kwita | rančo |
| J312141 | klauen | B2 | kraść | zagt |
| J472265 | hopp | B2 | hop | hop |
| J443261 | die Galaxie | B2 | galaktyka | galaktika |
| J323006 | runterkommen | B2 | schodzić | nokāpt lejā |
| J354460 | aufbewahren | B2 | przechowywać | glabāt |
| J504230 | verziehen | B2 | wykrzywiać | saviebt (seju) |
| J242173 | verschaffen | B2 | zapewniać | sagādāt |
| J381917 | bestens | B2 | świetnie | vislabāk |
| J870839 | der Marsch | B2 | marsz | maršs |
| J834359 | der Kumpel | B2 | kumpel | draugs |
| J937833 | der Raub | B2 | rabunek | laupīšana |
| J392438 | das Koma | B2 | śpiączka | koma |
| J784239 | das Tausend | B2 | tysiąc | tūkstotis |
| J952166 | die Kompanie | B2 | kompania | rota |
| J230096 | der Pudel | B2 | pudel | pūdelis |
| J949080 | der Besitz | B2 | posiadanie | īpašums |
| J979940 | vorgehen | B2 | postępować | rīkoties |
| J608722 | beeindrucken | B2 | imponować | atstāt iespaidu |
| J482842 | der Football | B2 | futbol amerykański | amerikāņu futbols |
| J602028 | die Abreise | B2 | wyjazd | aizbraukšana |
| J133340 | die Geisel | B2 | zakładnik | ķīlnieks |
| J590780 | der Alkoholiker | B2 | alkoholik | alkoholiķis |
| J495955 | wegnehmen | B2 | zabierać | atņemt |
| J899897 | der Donut | B2 | pączek | virtulis |
| J214658 | registrieren | B2 | rejestrować | reģistrēt |
| J628626 | biologisch | B2 | biologiczny | bioloģisks |
| J463394 | der Gouverneur | B2 | gubernator | gubernators |
| J684079 | zuliebe | B2 | dla | kāda labad |
| J173535 | der Herrgott | B2 | Pan Bóg | Dievs Kungs |
| J498669 | der Senator | B2 | senator | senators |
| J279892 | der Diamant | B2 | diament | dimants |
| J260686 | provozieren | B2 | prowokować | provocēt |
| J606750 | woanders | B2 | gdzie indziej | kaut kur citur |
| J872305 | aua | B2 | au | ai |
| J344184 | ermorden | B2 | mordować | noslepkavot |
| J281986 | abgefahren | B2 | odjechany | traks (sarunvalodā) |
| J214262 | bewusstlos | B2 | nieprzytomny | bezsamaņā |
| J600176 | der Graf | B2 | hrabia | grāfs |
| J837894 | durchziehen | B2 | przeprowadzać | novest līdz galam |
| J170307 | aufbringen | B2 | zdobywać | sagādāt |
| J380717 | rumlaufen | B2 | łazić | staigāt apkārt |
| J515727 | verbannen | B2 | wygnać | izraidīt |
| J932098 | mittlerweile | B2 | tymczasem | pa to laiku |
| J447116 | die Funktion | B2 | funkcja | funkcija |
| J229923 | quasi | B2 | niejako | tā teikt |
| J555236 | hierbleiben | B2 | zostawać tutaj | palikt šeit |
| J806748 | reingehen | B2 | wchodzić | ieiet iekšā |
| J501174 | der Spion | B2 | szpieg | spiegs |
| J362176 | der Premierminister | B2 | premier | premjerministrs |
| J134543 | lausig | B2 | marny | nožēlojams |
| J358443 | der/das Safe | B2 | sejf | seifs |
| J320713 | verfehlen | B2 | chybić | netrāpīt |
| J236934 | vergeben | B2 | przebaczać | piedot |
| J882576 | der Fluch | B2 | klątwa | lāsts |
| J993272 | chinesisch | B2 | chiński | ķīniešu |
| J553008 | die Enge | B2 | ciasnota | šaurība |
| J916128 | die Mission | B2 | misja | misija |
| J245447 | widerstehen | B2 | opierać się • pretoties | pretoties |
| J731126 | das Kompliment | B2 | komplement | kompliments |
| J934158 | wegwerfen | B2 | wyrzucać | izmest |
| J909369 | ausreden | B2 | dokończyć | izrunāties |
| J277579 | der Jet | B2 | odrzutowiec | reaktīvā lidmašīna |
| J897433 | fesseln | B2 | wiązać | sasiet |
| J647982 | der Kommissar | B2 | komisarz | komisārs |
| J428991 | der Baseball | B2 | baseball | beisbols |
| J670971 | festnehmen | B2 | zatrzymywać | aizturēt |
| J124873 | die Ressource | B2 | zasób | resurss |
| J525586 | das Segel | B2 | żagiel | bura |
| J903439 | aufbauen | B2 | budować | uzbūvēt |
| J574620 | wollen | B2 | chcieć | gribēt |
| J159295 | professionell | B2 | profesjonalny | profesionāls |
| J499486 | der Transporter | B2 | furgonetka | furgons |
| J948501 | der Feigling | B2 | tchórz | gļēvulis |
| J996976 | weiterleben | B2 | żyć dalej | dzīvot tālāk |
| J502747 | entschieden | B2 | zdecydowany | apņēmīgs |
| J519537 | der Teddy | B2 | miś pluszowy | rotaļu lācītis |
| J191933 | der Deal | B2 | układ | darījums |
| J744449 | nachsehen | B2 | sprawdzać | pārbaudīt |
| J407720 | betteln | B2 | żebrać | ubagot |
| J917161 | vorbeikommen | B2 | wpadać | iegriezties |
| J547101 | auffliegen | B2 | wydać się | tikt atklātam |
| J483402 | freigeben | B2 | zwalniać | atbrīvot |
| J438882 | der Anfall | B2 | atak | lēkme |
| J363343 | der Trank | B2 | napój | dzēriens |
| J149469 | der Sumpf | B2 | bagno | purvs |
| J799145 | spendieren | B2 | fundować | izmaksāt |
| J263552 | die Sicht | B2 | widoczność | redzamība |
| J539539 | der Sultan | B2 | sułtan | sultāns |
| J527472 | segnen | B2 | błogosławić | svētīt |
| J327304 | anfassen | B2 | dotykać | pieskarties |
| J385770 | die Strategie | B2 | strategia | stratēģija |
| J737427 | die Zelle | B2 | cela | kamera |
| J156768 | die Perle | B2 | Perla | pērle |
| J256021 | definieren | B2 | definiować | definēt |
| J244820 | auslassen | B2 | pomijać | izlaist |
| J569499 | der Tempel | B2 | świątynia | templis |
| J579221 | das Zeug | B2 | rzeczy | lietas |
| J218221 | pur | B2 | czysty | tīrs |
| J376760 | vorerst | B2 | na razie | pagaidām |
| J110742 | inspirieren | B2 | inspirować | iedvesmot |
| J864910 | rauslassen | B2 | wypuszczać | izlaist ārā |
| J665383 | sichergehen | B2 | upewniać się • pārliecināties | pārliecināties |
| J859127 | absehen | B2 | przewidywać | paredzēt |
| J825541 | woraus | B2 | z czego | no kā |
| J109433 | die Witwe | B2 | wdowa | atraitne |
| J387932 | igitt | B2 | fuj | fui |
| J553964 | der Angreifer | B2 | napastnik | uzbrucējs |
| J203122 | anfassen | B2 | dotykać • pieskarties | pieskarties |
| J600966 | der Junior | B2 | junior | juniors |
| J829606 | hinweg | B2 | ponad | pāri |
| J655506 | ausbrechen | B2 | uciekać | izbēgt |
| J907054 | britisch | B2 | brytyjski | britu |
| J478685 | der Therapeut | B2 | terapeuta | terapeits |
| J121257 | der Bandit | B2 | bandyta | bandīts |
| J611576 | das Dynamit | B2 | dynamit • dinamīts | dinamīts |
| J661679 | vereinen | B2 | jednoczyć | apvienot |
| J119343 | zehn | B2 | dziesięć | desmit |
| J720697 | stellvertretend | B2 | zastępczy | vietnieka |
| J720659 | das Motel | B2 | motel | motelis |
| J742360 | die Einsamkeit | B2 | samotność | vientulība |
| J197378 | apropos | B2 | à propos | starp citu |
| J988597 | herausfinden | B2 | dowiadywać się | noskaidrot |
| J660708 | der Engel | B2 | anioł | eņģelis |
| J390308 | der Berliner | B2 | Berlíňan | berlīnietis |
| J801266 | bedauerlich | B2 | godny ubolewania | nožēlojams |
| J537317 | erschaffen | B2 | stwarzać • radīt | radīt |
| J181156 | wegkommen | B2 | wydostawać się | tikt prom |
| J805118 | hurra | B2 | hurra | urā |
| J602007 | physisch | B2 | fizyczny | fizisks |
| J984408 | durchgeknallt | B2 | stuknięty | sajucis |
| J808320 | irgendetwas | B2 | cokolwiek | kaut kas |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J160745 | anheuern | B2 | najmować | nolīgt |
| J882015 | die Munition | B2 | amunicja | munīcija |
| J506804 | hinsehen | B2 | Podívat se | paskatīties |
| J895960 | der Bock | B2 | kozioł | āzis |
| J942225 | irgendjemand | B2 | ktokolwiek | kāds |
| J436601 | der Trip | B2 | wyjazd | brauciens |
| J694769 | massiv | B2 | masywny | masīvs |
| J361917 | aufteilen | B2 | dzielić • sadalīt | sadalīt |
| J626807 | beim | B2 | przy | pie (bei + dem) |
| J282535 | ansonsten | B2 | poza tym | citādi |
| J261890 | der Thron | B2 | tron | tronis |
| J796425 | bedrohlich | B2 | groźny | draudīgs |
| J712923 | die Option | B2 | opcja | iespēja |
| J572655 | aufwecken | B2 | budzić | pamodināt |
| J480308 | vergraben | B2 | siadać | aprakt |
| J632195 | klappern | B2 | stukać | klabēt |
| J640499 | rauskriegen | B2 | wyciągać | izdibināt |
| J923649 | flippen | B2 | rzucać monetą | uzsist (monētu) |
| J289069 | der Admiral | B2 | admirał | admirālis |
| J289646 | staatlich | B2 | państwowy | valsts |
| J843994 | engagieren | B2 | angażować | angažēt |
| J436713 | der Karton | B2 | karton | kartona kaste |
| J345939 | professionell | B2 | profesjonalny • profesionāls | profesionāls |
| J422390 | kooperieren | B2 | współpracować | sadarboties |
| J685948 | davonkommen | B2 | wywinąć się | izsprukt |
| J296014 | der/das Tattoo | B2 | tatuaż | tetovējums |
| J335412 | ahnen | B2 | przeczuwać | nojaust |
| J635144 | enorm | B2 | ogromny | milzīgs |
| J634500 | der Klient | B2 | klient | klients |
| J920984 | pervers | B2 | perwersyjny | perverss |
| J768219 | der Hit | B2 | przebój | hits |
| J699741 | genetisch | B2 | genetyczny | ģenētisks |
| J170827 | der Status | B2 | status | statuss |
| J271028 | die Flagge | B2 | perwersyjny | karogs |
| J206455 | sacht | B2 | delikatnie | viegli |
| J116873 | der Vetter | B2 | kuzyn | brālēns |
| J683285 | infrage | B2 | pod znakiem zapytania | apšaubāms |
| J682327 | einjagen | B2 | napędzać | iedvest (bailes) |
| J453013 | ausliefern | B2 | wydawać | izdot |
| J104762 | der Riese | B2 | olbrzym | milzis |
| J894940 | der Liebhaber | B2 | kochanek | mīlētājs |
| J252486 | das Timing | B2 | wyczucie czasu | laika izvēle |
| J670316 | verhungern | B2 | umierać z głodu | nomirt badā |
| J427685 | basieren | B2 | opierać się | balstīties |
| J134538 | entgehen | B2 | Uniknout | izvairīties |
| J253038 | hochgehen | B2 | Vybuchnout | uzsprāgt |
| J593133 | wovor | B2 | czego | no kā |
| J163540 | die Klippe | B2 | klif | klints |
| J480701 | die Mafia | B2 | mafia | mafija |
| J190144 | der Priester | B2 | ksiądz | priesteris |
| J547724 | der Whisky | B2 | whisky | viskijs |
| J262731 | der Kommandant | B2 | komendant | komandieris |
| J363437 | der Anhang | B2 | załącznik | pielikums |
| J965348 | heimkommen | B2 | wracać do domu | pārnākt mājās |
| J430767 | abwischen | B2 | wycierać | noslaucīt |
| J549754 | dramatisch | B2 | dramatyczny | dramatisks |
| J298855 | weitermachen | B2 | kontynuować | turpināt |
| J704408 | die Dimension | B2 | wymiar | dimensija |
