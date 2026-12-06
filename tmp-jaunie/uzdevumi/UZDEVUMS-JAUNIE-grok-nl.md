# UZDEVUMS: nīderlandiešu (NL) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/nl.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — NĪDERLANDIEŠU (NL).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Mazais burts; lietvārds bez artikla; darbības vārds — nenoteiksme. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J297572 | Deutschland | A1 | Duitsland | Vācija |
| J737418 | der Arbeitsplatz | A1 | werkplek | darbavieta |
| J570404 | das Baby | A1 | baby | zīdainis |
| J556636 | der Ausländer | A1 | buitenlander | ārzemnieks |
| J311691 | der Hausmann | A1 | huisman | mājsaimnieks |
| J544161 | circa | A1 | ongeveer | apmēram |
| J876669 | das Hobby | A1 | hobby | hobijs |
| J908492 | der Opa | A1 | opa | vectētiņš |
| J894745 | der Ehemann | A1 | echtgenoot | vīrs |
| J545321 | duschen | A1 | douchen | iet dušā |
| J208659 | das Studium | A1 | studie | studijas |
| J444897 | der Türke | A1 | Turk | turks |
| J269024 | der Vermieter | A1 | verhuurder | izīrētājs |
| J675945 | geöffnet | A1 | geopend | atvērts |
| J349597 | das Praktikum | A1 | stage | prakse |
| J429078 | daneben | A1 | ernaast | blakus |
| J648755 | danke | A1 | dank je | paldies |
| J240729 | der Familienname | A1 | achternaam | uzvārds |
| J597324 | die Praxis | A1 | praktijk | ārsta prakse |
| J359689 | der/die Deutsche | A1 | Duitser | vācietis |
| J881973 | ausmachen | A1 | uitzetten | izslēgt |
| J487314 | Finnland | A1 | Finland | Somija |
| J893097 | möchten | A1 | willen | vēlēties |
| J827137 | tschüss | A1 | doei | atā |
| J201828 | einkaufen | A1 | boodschappen doen | iepirkties |
| J423580 | der/die Erwachsene | A1 | volwassene | pieaugušais |
| J490072 | ausfüllen | A1 | invullen | aizpildīt |
| J237891 | die Freizeit | A1 | vrije tijd | brīvais laiks |
| J566521 | wunderbar | A1 | prachtig | brīnišķīgs |
| J773749 | der Finne | A1 | Fin | soms |
| J433880 | die Papiere | A1 | papieren | dokumenti |
| J409775 | die Oma | A1 | oma | vecmāmiņa |
| J721309 | die Auskunft | A1 | inlichting | uzziņa |
| J721397 | die Durchsage | A1 | omroepbericht | paziņojums pa skaļruni |
| J202485 | aussehen | A1 | eruitzien | izskatīties |
| J322224 | das Frühjahr | A1 | voorjaar | pavasaris |
| J407606 | zahlen | A1 | betalen | maksāt |
| J494733 | die Aussage | A1 | verklaring | apgalvojums |
| J765061 | kriegen | A1 | krijgen | dabūt |
| J917530 | die Finnin | A1 | Finse | soma |
| J509635 | Mexiko | A1 | Mexico | Meksika |
| J128877 | später | A1 | later | vēlāk |
| J657063 | wir | A1 | wij | mēs |
| J607321 | plus | A1 | plus | plus |
| J484206 | wohin | A1 | waarheen | uz kurieni |
| J968935 | hallo | A1 | hallo | sveiki |
| J339156 | das Praktikum | A1 | Praktikum | prakse |
| J821012 | die Fahrkarte | A1 | kaartje | braukšanas biļete |
| J136384 | buchstabieren | A1 | spellen | nosaukt pa burtiem |
| J380271 | der Ausflug | A1 | uitstapje | ekskursija |
| J201762 | die Hausaufgabe | A1 | huiswerk | mājasdarbs |
| J584207 | abfliegen | A1 | vertrekken | izlidot |
| J490029 | das Fahrrad | A1 | fiets | velosipēds |
| J316345 | das Doppelzimmer | A1 | tweepersoonskamer | divvietīgs numurs |
| J842383 | das Ausland | A1 | buitenland | ārzemes |
| J497369 | man | A1 | men | (vispārīgs teikuma priekšmets) |
| J940849 | die Wohnung | A1 | woning | dzīvoklis |
| J225296 | das Einzelzimmer | A1 | eenpersoonskamer | vienvietīgs numurs |
| J476396 | mitkommen | A1 | meekomen | nākt līdzi |
| J812742 | mitbringen | A1 | meebrengen | atnest līdzi |
| J323397 | das Geburtsjahr | A1 | geboortejaar | dzimšanas gads |
| J503492 | der Ausgang | A1 | uitgang | izeja |
| J864334 | die Woche | A1 | week | nedēļa |
| J416842 | wohnen | A1 | wonen | dzīvot |
| J480107 | minus | A1 | min | mīnus |
| J794403 | der Mexikaner | A1 | Mexicaan | meksikānis |
| J973121 | der Test | A1 | toets | tests |
| J667273 | das Doppelzimmer | A1 | tweepersoonskamer • divvietīgs numurs | divvietīgs numurs |
| J356880 | woher | A1 | waarvandaan | no kurienes |
| J947818 | das Wort | A1 | woord | vārds |
| J543076 | das Fahrrad | A1 | buitenlander | velosipēds |
| J953269 | ankreuzen | A1 | aankruisen | atzīmēt ar krustiņu |
| J711535 | die Disco | A1 | disco | diskotēka |
| J990361 | wir | A1 | toets | mēs |
| J313875 | die Entschuldigung | A1 | excuus | atvainošanās |
| J613904 | die Zeitung | A1 | krant | avīze |
| J366799 | überweisen | A1 | overmaken | pārskaitīt |
| J645429 | geschlossen | A1 | gesloten | slēgts |
| J246509 | der Verkäufer | A1 | verkoper | pārdevējs |
| J314906 | die Ansage | A1 | aankondiging | paziņojums |
| J242701 | der Geburtsort | A1 | geboorteplaats | dzimšanas vieta |
| J793199 | die Ehefrau | A1 | echtgenote | sieva |
| J834832 | das Apartment | A1 | appartement | apartaments |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J969003 | kontrollieren | A2 | controleren | pārbaudīt |
| J243187 | montags | A2 | op maandag | pirmdienās |
| J131215 | sportlich | A2 | sportief | sportisks |
| J106687 | zeigen | A2 | zeigen | rādīt |
| J135786 | sonntags | A2 | op zondag | svētdienās |
| J880921 | die Ausbildung | A2 | opleiding | izglītība |
| J530320 | Österreich | A2 | Oostenrijk | Austrija |
| J170890 | der Babysitter | A2 | oppas • aukle | aukle |
| J290333 | der/das Link | A2 | link | saite |
| J351479 | der Mechaniker | A2 | monteur | mehāniķis |
| J959254 | das Produkt | A2 | product | produkts |
| J527425 | das Schlafzimmer | A2 | slaapkamer | guļamistaba |
| J303030 | fantastisch | A2 | fantastisch | fantastisks |
| J690002 | der Polizist | A2 | politieagent | policists |
| J190974 | der Arbeitstag | A2 | werkdag | darbdiena |
| J606720 | beantworten | A2 | beantwoorden | atbildēt |
| J211015 | diskutieren | A2 | discussiëren | diskutēt |
| J364272 | wünschen | A2 | wensen | vēlēt |
| J790526 | das Quiz | A2 | quiz | viktorīna |
| J269139 | der Rundgang | A2 | rondleiding | apskates gājiens |
| J673508 | das Zelt | A2 | tent | telts |
| J388356 | der Fahrplan | A2 | dienstregeling | kustības saraksts |
| J568977 | die Zahl | A2 | getal | skaitlis |
| J589230 | die Gabel | A2 | vork | dakša |
| J217575 | das Rezept | A2 | recept | recepte |
| J140707 | hoffentlich | A2 | hopelijk | cerams |
| J431115 | buchen | A2 | boeken | rezervēt |
| J653810 | der Ehepartner | A2 | echtgenoot | laulātais draugs |
| J443685 | komisch | A2 | vreemd | dīvains |
| J994421 | der Handwerker | A2 | vakman | amatnieks |
| J407566 | typisch | A2 | typisch | tipisks |
| J724654 | online | A2 | online | tiešsaistē |
| J452060 | österreichisch | A2 | Oostenrijks | austriešu |
| J854709 | renovieren | A2 | renoveren | remontēt |
| J405167 | planen | A2 | plannen | plānot |
| J953146 | die Reinigung | A2 | stomerij | ķīmiskā tīrītava |
| J502410 | Europa | A2 | Europa | Eiropa |
| J977378 | zeigen | A2 | tonen | rādīt |
| J454665 | wirklich | A2 | echt | tiešām |
| J841261 | der Umzug | A2 | wolk | pārcelšanās |
| J839021 | der Babysitter | A2 | oppas | aukle |
| J883619 | das Festival | A2 | festival | festivāls |
| J239052 | die Verspätung | A2 | vertraging | kavēšanās |
| J831449 | der Wunsch | A2 | wens | vēlēšanās |
| J599185 | das Konzert | A2 | concert | koncerts |
| J920546 | die Baustelle | A2 | bouwplaats | būvlaukums |
| J927883 | der Zettel | A2 | briefje | zīmīte |
| J762493 | das Zentrum | A2 | fotograferen | centrs |
| J843059 | die Kenntnisse | A2 | kennis | zināšanas |
| J907172 | das Team | A2 | team | komanda |
| J629456 | raus | A2 | eruit | ārā |
| J928719 | witzig | A2 | grappig | asprātīgs |
| J312706 | nebenan | A2 | hiernaast | blakus |
| J706741 | ausruhen | A2 | uitrusten | atpūsties |
| J252908 | beenden | A2 | beëindigen | pabeigt |
| J326844 | die Süßigkeiten | A2 | snoep | saldumi |
| J143761 | der Motorroller | A2 | scooter | motorollers |
| J208317 | der Schweizer | A2 | Zwitser | šveicietis |
| J175711 | dienstags | A2 | op dinsdag | otrdienās |
| J453056 | die Zeitschrift | A2 | tijdschrift | žurnāls |
| J570751 | der Zahn | A2 | tand | zobs |
| J875793 | das Zentrum | A2 | centrum | centrs |
| J588497 | freitags | A2 | op vrijdag | piektdienās |
| J398630 | vorn | A2 | vooraan | priekšā |
| J877302 | der Krankenpfleger | A2 | verpleger | medbrālis |
| J476571 | leidtun | A2 | spijten | būt žēl |
| J168942 | die Ahnung | A2 | vermoeden | nojauta |
| J268506 | blöd | A2 | dom | stulbs |
| J449661 | die Wolke | A2 | wolk | mākonis |
| J622553 | der/das Blog | A2 | blog | blogs |
| J723665 | die Ampel | A2 | verkeerslicht | luksofors |
| J982421 | das Poster | A2 | poster | plakāts |
| J683673 | ausgeben | A2 | uitgeven | tērēt |
| J307493 | der Stadtplan | A2 | plattegrond | pilsētas plāns |
| J301432 | der Workshop | A2 | workshop | darbnīca |
| J700377 | die Fundsachen | A2 | gevonden voorwerpen | atrastās mantas |
| J474880 | romantisch | A2 | romantisch | romantisks |
| J143281 | der Angestellter | A2 | werknemer | darbinieks |
| J185332 | der Witz | A2 | grap | joks |
| J154137 | mittwochs | A2 | op woensdag | trešdienās |
| J622487 | der Tipp | A2 | tip | padoms |
| J506517 | das Team | A2 | team • komanda | komanda |
| J948974 | wenigstens | A2 | tenminste | vismaz |
| J406559 | surfen | A2 | surfen | sērfot |
| J986648 | der Club | A2 | club | klubs |
| J798091 | der Hamburger | A2 | hamburger | hamburgers |
| J336599 | super | A2 | super | lielisks |
| J302563 | vorher | A2 | vooraf | iepriekš |
| J362308 | der Krimi | A2 | detective | detektīvfilma |
| J427355 | die Wurst | A2 | worst | desa |
| J297969 | das Radio | A2 | radio | radio |
| J320904 | aufregend | A2 | spannend | aizraujošs |
| J553574 | chatten | A2 | chatten | čatot |
| J106124 | fotografieren | A2 | fotograferen | fotografēt |
| J443363 | der Supermarkt | A2 | supermarkt | lielveikals |
| J588329 | schweizerisch | A2 | Zwitsers | šveiciešu |
| J548008 | die Ermäßigung | A2 | korting | atlaide |
| J266232 | samstags | A2 | op zaterdag | sestdienās |
| J388639 | außer | A2 | behalve | izņemot |
| J405371 | das Tablet | A2 | tablet | planšetdators |
| J964003 | das Projekt | A2 | project | projekts |
| J453374 | die Grippe | A2 | griep | gripa |
| J366638 | als | A2 | als | kā |
| J945190 | ausgehen | A2 | uitgaan | iziet (izklaidēties) |
| J774358 | donnerstags | A2 | op donderdag | ceturtdienās |
| J216759 | das Taschengeld | A2 | zakgeld | kabatas nauda |
| J785893 | der Österreicher | A2 | Oostenrijker | austrietis |
| J534404 | basteln | A2 | knutselen | meistarot |
| J400016 | der/das Laptop | A2 | laptop | klēpjdators |
| J247688 | luxemburgisch | A2 | Luxemburgs | luksemburgiešu |
| J953566 | der Luxemburger | A2 | Luxemburger | luksemburgietis |
| J889022 | der Name | A2 | naam | vārds (personas) |
| J577183 | Luxemburg | A2 | Luxemburg | Luksemburga |
| J754777 | die Suppe | A2 | soep | zupa |
| J852039 | auspacken | A2 | uitpakken | izsaiņot |
| J892326 | der Star | A2 | ster | zvaigzne |
| J794796 | die Nudel | A2 | noedel | nūdele |
| J660709 | der Umzug | A2 | verhuizing | pārcelšanās |
| J412714 | nächste | A2 | volgende | nākamais |
| J924261 | die Geldbörse | A2 | portemonnee | maks |
| J455659 | der Winter | A2 | winter | ziema |
| J839940 | der Techniker | A2 | technicus | tehniķis |
| J668344 | stressig | A2 | stressvol | saspringts |
| J763188 | preiswert | A2 | voordelig | izdevīgs |
| J554352 | der Auszubildender | A2 | leerling | māceklis |
| J125332 | der Sportplatz | A2 | sportveld | sporta laukums |
| J615102 | das Stockwerk | A2 | verdieping | stāvs |
| J252418 | viermal | A2 | vier keer | četras reizes |
| J737644 | der Fotoapparat | A2 | fototoestel | fotoaparāts |
| J278879 | sympathisch | A2 | sympathiek | simpātisks |
| J782922 | das Festival | A2 | festival • festivāls | festivāls |
| J752980 | das Wohnzimmer | A2 | woonkamer | dzīvojamā istaba |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J392434 | die Reportage | B1 | reportage | reportāža |
| J652425 | Wunder | B1 | wonder | brīnums |
| J361678 | die Show | B1 | show | šovs |
| J692717 | der Kontinent | B1 | continent | kontinents |
| J532080 | zuordnen | B1 | toewijzen | piekārtot |
| J767911 | aufwachen | B1 | wakker worden | pamosties |
| J759288 | der/die Kranke | B1 | zieke | slimnieks |
| J363123 | die Qualifikation | B1 | kwalificatie | kvalifikācija |
| J315646 | salzig | B1 | zout | sāļš |
| J467953 | die Wirkung | B1 | werking | iedarbība |
| J208691 | der Praktikant | B1 | stagiair | praktikants |
| J608946 | der Wohnort | B1 | woonplaats | dzīvesvieta |
| J899909 | das Sandwich | B1 | sandwich | sviestmaize |
| J476093 | der Metzger | B1 | slager | miesnieks |
| J510983 | zusätzlich | B1 | extra | papildu |
| J274023 | Tierpark | B1 | dierentuin | zooloģiskais dārzs |
| J423251 | bloggen | B1 | bloggen | rakstīt blogu |
| J912961 | die Ausnahme | B1 | uitzondering | izņēmums |
| J932882 | normalerweise | B1 | normaal gesproken | parasti |
| J745746 | die Teilzeit | B1 | deeltijd | nepilna slodze |
| J637971 | genauso | B1 | net zo | tieši tāpat |
| J663270 | die Realität | B1 | werkelijkheid | realitāte |
| J886083 | minimal | B1 | minimaal | minimāls |
| J255505 | siezen | B1 | met u aanspreken | uzrunāt ar „Sie” |
| J448943 | die Zweitsprache | B1 | tweede taal | otrā valoda |
| J309710 | finanziell | B1 | financieel | finansiāls |
| J278456 | die Kneipe | B1 | kroeg | krogs |
| J202369 | zuständig | B1 | verantwoordelijk | atbildīgs |
| J394415 | der Gehsteig | B1 | stoep | ietve |
| J626809 | ausschließen | B1 | uitsluiten | izslēgt |
| J311597 | worüber | B1 | waarover | par ko |
| J868864 | die Mathe | B1 | wiskunde | matemātika |
| J691356 | die Konkurrenz | B1 | concurrentie | konkurence |
| J443004 | kaputtmachen | B1 | kapotmaken | salauzt |
| J803584 | unterschiedlich | B1 | verschillend | atšķirīgs |
| J709154 | die Milliarde | B1 | miljard | miljards |
| J737143 | die Vermittlung | B1 | bemiddeling | starpniecība |
| J540511 | ukrainisch | B1 | Oekraïens | ukraiņu |
| J297993 | twittern | B1 | twitteren | tvītot |
| J824988 | der Bundespräsident | B1 | bondspresident | federālais prezidents |
| J397520 | die Verabredung | B1 | afspraak | tikšanās |
| J943489 | genehmigen | B1 | goedkeuren | atļaut |
| J971860 | verschmutzen | B1 | typen | piesārņot |
| J821552 | rauf | B1 | naar boven | augšā |
| J226597 | abmachen | B1 | afspreken | vienoties |
| J245370 | abwärts | B1 | voor zover | lejup |
| J165030 | der Lift | B1 | lift | lifts |
| J983686 | worum | B1 | waarover | par ko |
| J398341 | die DVD | B1 | dvd | DVD |
| J781411 | das Buffet | B1 | buffet | bufete |
| J827782 | das Golfspiel | B1 | golfspel | golfa spēle |
| J101153 | die Wirtschaft | B1 | economie | saimniecība |
| J812209 | der Trend | B1 | trend | tendence |
| J707546 | die Infektion | B1 | instemming | infekcija |
| J349103 | der Anspruch | B1 | aanspraak | prasība |
| J840727 | die Diskothek | B1 | discotheek | diskotēka |
| J383721 | der Tagesablauf | B1 | dagindeling | dienas kārtība |
| J697525 | einschließlich | B1 | inclusief | ieskaitot |
| J207138 | virtuell | B1 | virtueel | virtuāls |
| J540026 | die Ausgabe | B1 | uitgave | izdevums |
| J598346 | die Integration | B1 | integratie | integrācija |
| J176904 | viertens | B1 | ten vierde | ceturtkārt |
| J749449 | die Feuerwehr | B1 | brandweer | ugunsdzēsēji |
| J116373 | spazieren | B1 | wandelen | pastaigāties |
| J882967 | die Methode | B1 | methode | metode |
| J341121 | die Recherche | B1 | onderzoek | izpēte |
| J710076 | die Fortbildung | B1 | bijscholing | kvalifikācijas celšana |
| J580368 | das Amt | B1 | instantie | iestāde |
| J381329 | türkisch | B1 | Turks | turku |
| J723569 | der Pfleger | B1 | verzorger | kopējs |
| J822441 | kopieren | B1 | kopieren | kopēt |
| J892546 | das Müsli | B1 | muesli | musli |
| J972334 | strafbar | B1 | strafbaar | sodāms |
| J217239 | zählen | B1 | tellen | skaitīt |
| J953555 | verschmutzen | B1 | vervuilen | piesārņot |
| J495611 | die Förderung | B1 | steun | atbalsts |
| J649354 | schick | B1 | chic | elegants |
| J553461 | die Tastatur | B1 | toetsenbord | tastatūra |
| J670816 | passiv | B1 | passief | pasīvs |
| J107136 | die Akademie | B1 | academie | akadēmija |
| J131216 | abwaschen | B1 | afwassen | mazgāt traukus |
| J118447 | die Zahncreme | B1 | tandpasta | zobu pasta |
| J272446 | das Dessert | B1 | dessert | deserts |
| J494485 | maximal | B1 | maximaal | maksimāli |
| J194264 | der Hersteller | B1 | fabrikant | ražotājs |
| J183187 | hochladen | B1 | uploaden | augšupielādēt |
| J564290 | die Fußgängerzone | B1 | voetgangersgebied | gājēju zona |
| J100223 | gleichfalls | B1 | insgelijks | tāpat arī jums |
| J753322 | interkulturell | B1 | intercultureel | starpkultūru |
| J302128 | die Besprechung | B1 | bespreking | apspriede |
| J535824 | der Radfahrer | B1 | fietser | velosipēdists |
| J600300 | entsorgen | B1 | afvoeren | utilizēt |
| J637364 | die Mahnung | B1 | aanmaning | atgādinājums (par parādu) |
| J323747 | ausschließlich | B1 | uitsluitend | tikai |
| J402172 | das Haustier | B1 | huisdier | mājdzīvnieks |
| J182478 | der Bürgermeister | B1 | burgemeester | mērs |
| J780527 | vorhaben | B1 | van plan zijn | plānot |
| J893343 | anzeigen | B1 | aangifte doen van | ziņot (policijai) |
| J855352 | der Profi | B1 | prof | profesionālis |
| J319764 | runterwerfen | B1 | naar beneden gooien | nomest lejā |
| J185311 | der Anbieter | B1 | aanbieder | pakalpojumu sniedzējs |
| J166542 | neulich | B1 | onlangs | nesen |
| J939135 | der Transport | B1 | vervoer | transports |
| J737299 | verpflegen | B1 | verzorgen | ēdināt |
| J681676 | die Vollzeit | B1 | voltijd | pilna slodze |
| J160513 | das Steak | B1 | biefstuk • steiks | steiks |
| J199093 | hupen | B1 | toeteren | taurēt |
| J558770 | das Sandwich | B1 | sandwich • sviestmaize | sviestmaize |
| J796580 | die Grafik | B1 | grafiek | grafika |
| J857923 | Ukraine | B1 | Oekraïne | Ukraina |
| J566557 | der Beleg | B1 | bon | čeks |
| J770992 | die Distanz | B1 | afstand | attālums |
| J652230 | der Rechner | B1 | computer | dators |
| J493247 | der Übersetzer | B1 | Übersetzer | tulkotājs |
| J946357 | die Übernachtung | B1 | overnachting | nakšņošana |
| J943605 | Ostsee | B1 | Oostzee | Baltijas jūra |
| J378148 | erkältet | B1 | verkouden | saaukstējies |
| J680842 | einzahlen | B1 | storten | iemaksāt |
| J180177 | feucht | B1 | vochtig | mitrs |
| J978452 | feststehen | B1 | vaststaan | būt noteiktam |
| J155235 | anschaffen | B1 | aanschaffen | iegādāties |
| J158693 | die Sauce | B1 | saus | mērce |
| J817964 | der/das Plastik | B1 | plastic | plastmasa |
| J840034 | beantragen | B1 | aanvragen | pieprasīt |
| J393884 | der Bikini | B1 | bikini | bikini |
| J983866 | violett | B1 | violet | violets |
| J859248 | okay | B1 | oké | labi |
| J373160 | der Klick | B1 | klik | klikšķis |
| J871169 | der Rabatt | B1 | korting | atlaide |
| J732018 | garantieren | B1 | garanderen | garantēt |
| J642878 | Reform | B1 | hervorming | reforma |
| J618752 | präsentieren | B1 | presenteren | prezentēt |
| J546630 | sinnvoll | B1 | zinvol | jēgpilns |
| J948046 | spüren | B1 | voelen | sajust |
| J250824 | die Unterstützung | B1 | ondersteuning | atbalsts |
| J976901 | die Müllabfuhr | B1 | vuilnisophaaldienst | atkritumu izvešana |
| J426498 | unterschiedlich | B1 | verschillend • atšķirīgs | atšķirīgs |
| J122304 | die Vermietung | B1 | verhuur | izīrēšana |
| J304702 | das Abonnement | B1 | abonnement | abonements |
| J675994 | ausfallen | B1 | uitvallen | nenotikt |
| J442178 | der Krankenwagen | B1 | ambulance | ātrā palīdzība |
| J578363 | das Smartphone | B1 | smartphone | viedtālrunis |
| J543571 | der Bauernhof | B1 | boerderij | lauku sēta |
| J913822 | die Planung | B1 | planning | plānošana |
| J424582 | der Wirt | B1 | waard | krodzinieks |
| J701571 | inklusive | B1 | inclusief | ieskaitot |
| J609939 | der Antwortbogen | B1 | antwoordblad | atbilžu lapa |
| J766346 | fällig | B1 | verschuldigd | maksājams |
| J562653 | die Begründung | B1 | motivering | pamatojums |
| J719880 | waagerecht | B1 | horizontaal | horizontāls |
| J918761 | ernsthaft | B1 | serieus | nopietns |
| J632805 | die Biologie | B1 | biologie | bioloģija |
| J921829 | national | B1 | nationaal | nacionāls |
| J154310 | die Badewanne | B1 | badkuip | vanna |
| J429053 | die Software | B1 | software | programmatūra |
| J476733 | der Ausdruck | B1 | uitdrukking | izteiciens |
| J603482 | das Hühnchen | B1 | kip | cālis |
| J637191 | der Tourismus | B1 | toerisme | tūrisms |
| J163436 | das Cola | B1 | cola | kola |
| J481015 | der Architekt | B1 | architect | arhitekts |
| J678319 | die Personalien | B1 | personalia | personas dati |
| J876710 | beruflich | B1 | beroepsmatig | profesionāls |
| J947861 | die Wunde | B1 | wond | brūce |
| J586043 | der Anrufbeantworter | B1 | antwoordapparaat | automātiskais atbildētājs |
| J607691 | dauernd | B1 | voortdurend | nepārtraukti |
| J469194 | das Verständnis | B1 | begrip | sapratne |
| J469650 | das Suchtmittel | B1 | Suchtmittel | atkarību izraisoša viela |
| J204270 | das Suchtmittel | B1 | verslavend middel | atkarību izraisoša viela |
| J123653 | die Nachhilfe | B1 | bijles | privātstundas |
| J431187 | die Erholung | B1 | ontspanning | atpūta |
| J476358 | die Tradition | B1 | traditie | tradīcija |
| J734171 | die Bestätigung | B1 | bevestiging | apstiprinājums |
| J437670 | pauschal | B1 | forfaitair | kopumā |
| J523748 | die Umfrage | B1 | enquête | aptauja |
| J139999 | der Elefant | B1 | olifant | zilonis |
| J807077 | die Forschung | B1 | onderzoek | pētniecība |
| J886475 | der Profisportler | B1 | beroepssporter | profesionāls sportists |
| J807150 | stilistisch | B1 | stilistisch | stilistisks |
| J956248 | der Laster | B1 | vrachtwagen | kravas automašīna |
| J247936 | nützen | B1 | nut hebben | noderēt |
| J667547 | die Wolle | B1 | wol | vilna |
| J390495 | abheben | B1 | opnemen | izņemt (naudu) |
| J610801 | der Respekt | B1 | continent | cieņa |
| J810972 | die Versichertenkarte | B1 | zorgpas | apdrošināšanas karte |
| J364937 | live | B1 | live | tiešraidē |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J514136 | das Taschentuch | B1 | zakdoek | kabatlakats |
| J655963 | ausreichend | B1 | voldoende | pietiekams |
| J164181 | der/die Studierende | B1 | student | students |
| J156500 | der Lift | B1 | lift • lifts | lifts |
| J293776 | die Zahnbürste | B1 | tandenborstel | zobu birste |
| J786069 | der Kopierer | B1 | kopieerapparaat | kopētājs |
| J807786 | das Waschmittel | B1 | wasmiddel | mazgāšanas līdzeklis |
| J662032 | das Mobiltelefon | B1 | mobiele telefoon | mobilais tālrunis |
| J979584 | vergnügt | B1 | vrolijk | jautrs |
| J952765 | die Zustimmung | B1 | instemming | piekrišana |
| J146902 | das Kennzeichen | B1 | kenteken | numura zīme |
| J896942 | betreuen | B1 | begeleiden | aprūpēt |
| J242120 | absolut | B1 | absoluut | absolūti |
| J192277 | der Einbrecher | B1 | inbreker | kramplauzis |
| J147615 | der Zeitpunkt | B1 | tijdstip | brīdis |
| J301068 | schminken | B1 | zich opmaken | grimēties |
| J717727 | Medien | B1 | media | plašsaziņas līdzekļi |
| J327049 | sodass | B1 | zodat | tā ka |
| J578167 | der Strafzettel | B1 | bekeuring | soda kvīts |
| J733130 | dekorieren | B1 | versieren | dekorēt |
| J808569 | die Statistik | B1 | statistiek | statistika |
| J681852 | die Ausfahrt | B1 | afrit | izbrauktuve |
| J915524 | lila | B1 | paars | violets |
| J771705 | das Studio | B1 | studio | studija |
| J832938 | der/das Terminal | B1 | terminal | terminālis |
| J632036 | voneinander | B1 | van elkaar | vienam no otra |
| J635258 | der Verbrecher | B1 | misdadiger | noziedznieks |
| J491176 | zuschauen | B1 | toekijken | skatīties |
| J461495 | die Halbpension | B1 | halfpension | pusiepansija |
| J724889 | die Struktur | B1 | structuur | struktūra |
| J265827 | irgendwann | B1 | ooit | kādreiz |
| J629055 | die Forderung | B1 | eis | prasība |
| J402680 | googeln | B1 | googelen | meklēt Google |
| J543555 | der Mieter | B1 | huurder | īrnieks |
| J321197 | das Kraftfahrzeug | B1 | motorvoertuig | mehāniskais transportlīdzeklis |
| J247269 | das Steak | B1 | biefstuk | steiks |
| J116349 | auseinander | B1 | uit elkaar | šķirti |
| J634448 | die Betriebsrätin | B1 | ondernemingsraadslid | uzņēmuma padomes locekle |
| J866799 | digital | B1 | digitaal | digitāls |
| J982162 | wahnsinnig | B1 | waanzinnig | traks |
| J352939 | die Arbeitsstelle | B1 | tekening | darbavieta |
| J624542 | ausländisch | B1 | buitenlands | ārzemju |
| J419466 | die Fortsetzung | B1 | vervolg | turpinājums |
| J917162 | die Entlassung | B1 | ontslag | atlaišana |
| J369225 | traditionell | B1 | traditioneel | tradicionāls |
| J581718 | ungewöhnlich | B1 | ongewoon | neparasts |
| J210867 | das Netzwerk | B1 | netwerk | tīkls |
| J673813 | der Wohnsitz | B1 | woonadres | dzīvesvieta (deklarētā) |
| J650929 | tippen | B1 | typen | rakstīt (uz tastatūras) |
| J631870 | die Enttäuschung | B1 | teleurstelling | vilšanās |
| J253782 | operieren | B1 | opereren | operēt |
| J565170 | hinterher | B1 | achteraf | pēc tam |
| J777525 | korrigieren | B1 | corrigeren | labot |
| J918753 | regional | B1 | regionaal | reģionāls |
| J957398 | die Unterlagen | B1 | documenten | dokumenti |
| J235146 | der Ingenieur | B1 | ingenieur | inženieris |
| J273289 | das Lexikon | B1 | encyclopedie | enciklopēdija |
| J424406 | die Reservierung | B1 | reservering | rezervācija |
| J751106 | der Einfall | B1 | inval | ideja |
| J194515 | der Unternehmer | B1 | ondernemer | uzņēmējs |
| J306635 | befriedigend | B1 | bevredigend | apmierinošs |
| J444194 | die Klassenarbeit | B1 | proefwerk | kontroldarbs |
| J505334 | der/die Tote | B1 | dode | mirušais |
| J259818 | die Mittelschule | B1 | middelbare school | vidusskola |
| J469386 | mittags | B1 | tussen de middag | pusdienlaikā |
| J896006 | die Metropole | B1 | metropool | metropole |
| J669476 | das Verkehrszeichen | B1 | verkeersbord | ceļa zīme |
| J965646 | das Prost | B1 | proost | prieka! |
| J634104 | vorne | B1 | voorin | priekšā |
| J183209 | jederzeit | B1 | altijd | jebkurā laikā |
| J702154 | chic | B1 | chic | elegants |
| J789862 | ansprechen | B1 | aanspreken | uzrunāt |
| J293700 | die Mobilität | B1 | mobiliteit | mobilitāte |
| J525224 | die Trennung | B1 | scheiding | šķiršanās |
| J926971 | die Überraschung | B1 | verrassing | pārsteigums |
| J753597 | geschieden | B1 | gescheiden | šķīries |
| J760424 | theoretisch | B1 | theoretisch | teorētisks |
| J204111 | konsumieren | B1 | consumeren | patērēt |
| J901936 | der Song | B1 | nummer | dziesma |
| J163257 | das Abo | B1 | abonnement | abonements |
| J500483 | rechtlich | B1 | juridisch | juridisks |
| J239229 | die City | B1 | binnenstad | pilsētas centrs |
| J201971 | ausdrucken | B1 | uitprinten | izdrukāt |
| J306667 | spätestens | B1 | uiterlijk | vēlākais |
| J873069 | ausreichen | B1 | volstaan | pietikt |
| J180252 | der Kloß | B1 | knoedel | klimpa |
| J988398 | staubsaugen | B1 | stofzuigen | sūkt putekļus |
| J873988 | das Tennis | B1 | tennis | teniss |
| J144715 | die Infektion | B1 | infectie | infekcija |
| J295703 | kritisch | B1 | kritisch | kritisks |
| J299862 | die Unterhaltung | B1 | gesprek | saruna |
| J396393 | das Zeichen | B1 | teken | zīme |
| J114812 | der Sozialarbeiter | B1 | maatschappelijk werker | sociālais darbinieks |
| J206178 | der Bundestag | B1 | Bondsdag | Bundestāgs |
| J661211 | der Steward | B1 | geldautomaat | stjuarts |
| J235593 | der Schreck | B1 | schrik | izbīlis |
| J264492 | die Veranstaltung | B1 | evenement | pasākums |
| J202810 | der Fachmann | B1 | vakman | speciālists |
| J119602 | der Verlierer | B1 | verliezer | zaudētājs |
| J159140 | die Badewanne | B1 | Badewanne | vanna |
| J409355 | der Unternehmer | B1 | Unternehmer | uzņēmējs |
| J448242 | taub | B1 | doof | kurls |
| J618717 | zerstören | B1 | vernietigen | iznīcināt |
| J177811 | verliebt | B1 | verliebt | iemīlējies |
| J618436 | anhaben | B1 | aanhebben | būt mugurā |
| J352553 | die Theorie | B1 | theorie | teorija |
| J861841 | außen | B1 | buiten | ārpusē |
| J325730 | der Lerner | B1 | leerder | apguvējs |
| J903571 | die Wanderung | B1 | wandeltocht | pārgājiens |
| J614835 | der Killer | B1 | moordenaar | slepkava |
| J926256 | der Migrant | B1 | migrant | migrants |
| J532452 | der Azubi | B1 | leerling | māceklis |
| J470928 | die Arbeitsstelle | B1 | baan | darbavieta |
| J314384 | zahlreich | B1 | talrijk | daudzi |
| J996787 | die Couch | B1 | bank | dīvāns |
| J165772 | wütend | B1 | woedend | nikns |
| J704930 | unheimlich | B1 | griezelig | baismīgs |
| J986534 | die Mülltonne | B1 | vuilnisbak | atkritumu konteiners |
| J435113 | der Betreuer | B1 | begeleider | aprūpētājs |
| J477483 | gucken | B1 | kijken | skatīties |
| J793697 | der Friede | B1 | vrede | miers |
| J655523 | verliebt | B1 | verliefd | iemīlējies |
| J861067 | abbiegen | B1 | afslaan | nogriezties |
| J826941 | die Erhöhung | B1 | verhoging | paaugstinājums |
| J350378 | vermissen | B1 | missen | ilgoties |
| J691474 | ängstlich | B1 | angstig | bailīgs |
| J262215 | selber | B1 | zelf | pats |
| J849124 | vormittags | B1 | 's ochtends | priekšpusdienā |
| J885440 | konservativ | B1 | conservatief | konservatīvs |
| J476057 | der Steward | B1 | steward | stjuarts |
| J135571 | der Übersetzer | B1 | vertaler | tulkotājs |
| J714920 | soviel | B1 | voor zover | cik |
| J753726 | die Schulden | B1 | schulden | parādi |
| J677884 | überprüfen | B1 | controleren | pārbaudīt |
| J213432 | die Betreuung | B1 | begeleiding | aprūpe |
| J786183 | das Hilfsmittel | B1 | hulpmiddel | palīglīdzeklis |
| J654005 | anerkennen | B1 | erkennen | atzīt |
| J198937 | die Rückmeldung | B1 | terugkoppeling | atgriezeniskā saite |
| J636871 | der Faktor | B1 | factor | faktors |
| J442215 | realistisch | B1 | realistisch | reālistisks |
| J424444 | der Pinguin | B1 | pinguïn | pingvīns |
| J883867 | die Annonce | B1 | advertentie | sludinājums |
| J337255 | die Terrasse | B1 | terras | terase |
| J915860 | die Fitness | B1 | fitness | fitness |
| J857409 | das Mineralwasser | B1 | mineraalwater | minerālūdens |
| J337664 | die Zeile | B1 | regel | rinda |
| J282403 | fair | B1 | eerlijk | godīgs |
| J937376 | der Kunststoff | B1 | kunststof | plastmasa |
| J771493 | die Berufsschule | B1 | beroepsschool | arodskola |
| J985221 | der Bundeskanzler | B1 | bondskanselier | federālais kanclers |
| J554122 | der Intensivkurs | B1 | intensieve cursus | intensīvais kurss |
| J588100 | wirken | B1 | werken | iedarboties |
| J315609 | der Knödel | B1 | knoedel | klimpa |
| J592696 | die Therapie | B1 | therapie | terapija |
| J155255 | anschnallen | B1 | de gordel omdoen | piesprādzēties |
| J372988 | die Wiederholung | B1 | herhaling | atkārtojums |
| J213523 | zukünftig | B1 | toekomstig | nākotnes |
| J797084 | begeistert | B1 | enthousiast | sajūsmināts |
| J586427 | die Zange | B1 | tang | knaibles |
| J476373 | das Erlebnis | B1 | belevenis | piedzīvojums |
| J590702 | das Souvenir | B1 | souvenir | suvenīrs |
| J979529 | der Alltag | B1 | dagelijks leven | ikdiena |
| J712172 | wohl | B1 | wel | laikam |
| J747773 | zugehen | B1 | toegaan | notikt |
| J664534 | die Entlassung | B1 | verzorgen | atlaišana |
| J509009 | die Einzahlung | B1 | storting | iemaksa |
| J969307 | ausrichten | B1 | doorgeven | nodot (ziņu) |
| J278074 | die Gitarre | B1 | gitaar | ģitāra |
| J692179 | der Einbruch | B1 | inbraak | ielaušanās |
| J277200 | der Akku | B1 | accu | akumulators |
| J416028 | anschließen | B1 | aansluiten | pieslēgt |
| J482160 | die Zeichnung | B1 | tekening | zīmējums |
| J937986 | die Fantasie | B1 | fantasie | fantāzija |
| J677497 | hinweisen | B1 | wijzen op | norādīt |
| J285436 | das Trinkgeld | B1 | fooi | dzeramnauda |
| J694273 | farbig | B1 | kleurig | krāsains |
| J114864 | der Metzger | B1 | kroeg | miesnieks |
| J160026 | das Alphabet | B1 | alfabet | alfabēts |
| J348115 | der Abfalleimer | B1 | afvalbak | atkritumu tvertne |
| J383485 | die Präsentation | B1 | presentatie | prezentācija |
| J118568 | das Tram | B1 | tram | tramvajs |
| J160787 | aufschreiben | B1 | opschrijven | pierakstīt |
| J991681 | jeweils | B1 | telkens | katrreiz |
| J487408 | das Wörterbuch | B1 | woordenboek | vārdnīca |
| J858108 | der Umtausch | B1 | ruil | apmaiņa |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J734940 | ankündigen | B1 | aankondigen | paziņot |
| J143301 | das Modul | B1 | module | modulis |
| J935393 | die Migration | B1 | migratie | migrācija |
| J515084 | umso | B1 | des te | jo |
| J525657 | der Protest | B1 | protest | protests |
| J567125 | flexibel | B1 | flexibel | elastīgs |
| J205070 | wiederholt | B1 | herhaaldelijk | atkārtoti |
| J898064 | der Bundesrat | B1 | Bondsraad | Bundesrāts |
| J583459 | die Lehrstelle | B1 | leerplaats | mācekļa vieta |
| J587339 | die Aushilfe | B1 | hulpkracht | palīgstrādnieks |
| J981896 | der Swimmingpool | B1 | zwembad | peldbaseins |
| J149059 | die Wissenschaft | B1 | wetenschap | zinātne |
| J864618 | die Überstunde | B1 | overuur | virsstunda |
| J247008 | sämtliche | B1 | alle | visi |
| J671256 | das Mountainbike | B1 | mountainbike | kalnu velosipēds |
| J826295 | die Broschüre | B1 | brochure | brošūra |
| J598024 | der Hausmeister | B1 | conciërge | apsaimniekotājs |
| J312457 | kopieren | B1 | kopiëren | kopēt |
| J421002 | der Wissenschaftler | B1 | wetenschapper | zinātnieks |
| J627260 | die Steckdose | B1 | stopcontact | kontaktligzda |
| J335050 | gewöhnt | B1 | gewend | pieradis |
| J799638 | die Erhöhung | B1 | verhoging • paaugstinājums | paaugstinājums |
| J323626 | statistisch | B1 | statistisch | statistisks |
| J376162 | die Zahlung | B1 | betaling | maksājums |
| J778263 | der Snack | B1 | snack | uzkoda |
| J474866 | reduzieren | B1 | verminderen | samazināt |
| J759200 | der Spot | B1 | spotje | reklāmas klips |
| J187193 | die Fachfrau | B1 | vakvrouw | speciāliste |
| J976304 | alternativ | B1 | alternatief | alternatīvs |
| J366678 | tagsüber | B1 | overdag | dienā |
| J290115 | Schweiz | B1 | Zwitserland | Šveice |
| J671239 | die Rufnummer | B1 | telefoonnummer | tālruņa numurs |
| J154911 | die Anwältin | B1 | advocate | advokāte |
| J905492 | voraussichtlich | B1 | vermoedelijk | paredzams |
| J155301 | der Manager | B1 | manager | menedžeris |
| J135497 | die Zutaten | B1 | ingrediënten | sastāvdaļas |
| J145100 | die Kommunikation | B1 | communicatie | saziņa |
| J617894 | vorhin | B1 | zojuist | nupat |
| J644516 | der Notruf | B1 | noodoproep | ārkārtas izsaukums |
| J613284 | Ukraine | B1 | Ukraine | Ukraina |
| J769344 | die Plattform | B1 | platform | platforma |
| J830885 | das Jahrtausend | B1 | millennium | gadu tūkstotis |
| J893390 | das Golf | B1 | golf | golfs |
| J722006 | ausschließen | B1 | tang | izslēgt |
| J340430 | die Gitarre | B1 | dronken | ģitāra |
| J180284 | installieren | B1 | installeren | instalēt |
| J540224 | zugänglich | B1 | toegankelijk | pieejams |
| J168187 | die Jugendherberge | B1 | jeugdherberg | jauniešu viesnīca |
| J495755 | zumindest | B1 | in ieder geval | vismaz |
| J794616 | betrunken | B1 | dronken | piedzēries |
| J983159 | zusagen | B1 | toezeggen | piekrist |
| J561391 | begrenzt | B1 | beperkt | ierobežots |
| J508361 | die Kindertagesstätte | B1 | kinderdagverblijf | bērnudārzs |
| J185688 | die Übersetzung | B1 | vertaling | tulkojums |
| J497324 | die Zeugin | B1 | getuige | lieciniece |
| J237559 | das Girokonto | B1 | betaalrekening | norēķinu konts |
| J823285 | zurechtkommen | B1 | zich redden | tikt galā |
| J536574 | die Bedienungsanleitung | B1 | gebruiksaanwijzing | lietošanas instrukcija |
| J418279 | cool | B1 | cool | forši |
| J160919 | der Moderator | B1 | presentator | vadītājs (raidījuma) |
| J228749 | die Überzeugung | B1 | overtuiging | pārliecība |
| J543006 | speziell | B1 | speciaal | īpašs |
| J332445 | der Ketschup | B1 | ketchup | kečups |
| J494585 | mailen | B1 | mailen | sūtīt e-pastu |
| J386326 | der Umweltschutz | B1 | milieubescherming | vides aizsardzība |
| J761709 | die Technologie | B1 | technologie | tehnoloģija |
| J992079 | zentral | B1 | centraal | centrāls |
| J993585 | der Ukrainer | B1 | Oekraïner | ukrainis |
| J370827 | Daten | B1 | gegevens | dati |
| J238109 | der Respekt | B1 | respect | cieņa |
| J327064 | städtisch | B1 | stedelijk | pilsētas |
| J696060 | der Minister | B1 | minister | ministrs |
| J237828 | die Uniform | B1 | uniform | uniforma |
| J810569 | das Zertifikat | B1 | certificaat | sertifikāts |
| J543267 | öfter | B1 | vaker | biežāk |
| J851262 | die Reklame | B1 | reclame | reklāma |
| J708671 | zelten | B1 | kamperen | dzīvot teltī |
| J849513 | der Geldautomat | B1 | geldautomaat | bankomāts |
| J754373 | die Türkei | B1 | Turkije | Turcija |
| J296875 | die Entscheidung | B1 | beslissing | lēmums |
| J435366 | der Kursleiter | B1 | cursusleider | kursa vadītājs |
| J567722 | abonnieren | B1 | abonneren | abonēt |
| J842238 | das Forum | B1 | forum | forums |
| J491315 | die Überweisung | B1 | overschrijving | pārskaitījums |
| J347882 | der Nationalfeiertag | B1 | nationale feestdag | valsts svētki |
| J781516 | nirgendwo | B1 | nergens | nekur |
| J695901 | tanken | B1 | tanken | uzpildīt degvielu |
| J417885 | der Zeuge | B1 | getuige | liecinieks |
| J660484 | abwärts | B1 | omlaag | lejup |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J103751 | hingehen | B2 | erheen gaan | aiziet turp |
| J398915 | die Meile | B2 | mijl | jūdze |
| J577970 | herrje | B2 | jeetje | ak vai |
| J604574 | rammen | B2 | rammen | ietriekties |
| J165350 | der Segen | B2 | zegen | svētība |
| J374218 | der Araber | B2 | Arabier | arābs |
| J684800 | der Impuls | B2 | impuls | impulss |
| J777864 | der Flecken | B2 | vlek | traips |
| J317598 | rauskriegen | B2 | uitvissen | izdibināt |
| J584596 | verhungern | B2 | verhongeren | nomirt badā |
| J241035 | reichlich | B2 | ruim | bagātīgs |
| J330218 | hurra | B2 | hoera | urā |
| J896690 | der Jude | B2 | jood | ebrejs |
| J255255 | exzellent | B2 | uitstekend | izcils |
| J802535 | die Funktion | B2 | functie | funkcija |
| J425884 | der Kurier | B2 | koerier • kurjers | kurjers |
| J281185 | der Anfall | B2 | aanval | lēkme |
| J360064 | vorsprechen | B2 | premier | noklausīties (aktierim) |
| J724245 | nochmal | B2 | nog een keer | vēlreiz |
| J830530 | der Komplize | B2 | medeplichtige | līdzdalībnieks |
| J482080 | eingreifen | B2 | ingrijpen | iejaukties |
| J325203 | quasi | B2 | zo goed als | tā teikt |
| J437443 | pervers | B2 | pervers | perverss |
| J780850 | der Berliner | B2 | Berlijner | berlīnietis |
| J259977 | absehen | B2 | voorzien | paredzēt |
| J366213 | pusten | B2 | blazen | pūst |
| J550385 | aua | B2 | au | ai |
| J432688 | kooperieren | B2 | samenwerken | sadarboties |
| J629083 | anfahren | B2 | aanrijden | uzbraukt |
| J221609 | dramatisch | B2 | dramatisch | dramatisks |
| J713996 | der Diamant | B2 | diamant | dimants |
| J734676 | vornehm | B2 | voornaam | cēls |
| J637978 | die Pasta | B2 | pasta | pasta (makaroni) |
| J169395 | elektronisch | B2 | elektronisch | elektronisks |
| J339724 | die Magd | B2 | meid | kalpone |
| J800539 | die Reichweite | B2 | bereik | sniedzamība |
| J279966 | die Unschuld | B2 | onschuld | nevainība |
| J512864 | definieren | B2 | definiëren | definēt |
| J324830 | primitiv | B2 | primitief | primitīvs |
| J164430 | der Roboter | B2 | robot | robots |
| J266408 | misstrauisch | B2 | wantrouwig | neuzticīgs |
| J913975 | stellvertretend | B2 | Italiaans | vietnieka |
| J892615 | bereithalten | B2 | klaarhouden | turēt gatavībā |
| J444323 | offenbaren | B2 | onthullen | atklāt |
| J762335 | der Drink | B2 | drankje | dzēriens |
| J869486 | das Budget | B2 | budget | budžets |
| J601072 | weswegen | B2 | waarom | kāpēc |
| J601298 | der Helikopter | B2 | helikopter | helikopters |
| J495999 | hinrichten | B2 | executeren | sodīt ar nāvi |
| J173936 | der Single | B2 | vrijgezel | neprecēts cilvēks |
| J226424 | winzig | B2 | piepklein | sīks |
| J713639 | dran | B2 | eraan | klāt |
| J909998 | der Trank | B2 | drankje | dzēriens |
| J523517 | wozu | B2 | waarvoor | kam |
| J978050 | heutzutage | B2 | tegenwoordig | mūsdienās |
| J747508 | vergeben | B2 | vergeven | piedot |
| J453060 | der Brite | B2 | Brit | brits |
| J324920 | die Schublade | B2 | la | atvilktne |
| J360256 | das Exemplar | B2 | exemplaar | eksemplārs |
| J154020 | rausholen | B2 | eruit halen | izvilkt ārā |
| J542875 | rausgehen | B2 | naar buiten gaan | iziet ārā |
| J647092 | homosexuell | B2 | homoseksueel | homoseksuāls |
| J735858 | hinfahren | B2 | erheen rijden | aizbraukt turp |
| J865387 | ausprobieren | B2 | uitproberen | izmēģināt |
| J467346 | die Korrektur | B2 | correctie | labojums |
| J847382 | herumlaufen | B2 | kater | staigāt apkārt |
| J833319 | die Wirklichkeit | B2 | werkelijkheid | īstenība |
| J456506 | spirituell | B2 | spiritueel | garīgs |
| J660545 | der Reiz | B2 | aantrekkingskracht | pievilcība |
| J665475 | erstmal | B2 | eerst | vispirms |
| J570341 | der Pool | B2 | zwembad | baseins |
| J426006 | der Scherz | B2 | grap | joks |
| J360260 | der Psychopath | B2 | psychopaat | psihopāts |
| J253954 | durchgeknallt | B2 | geschift | sajucis |
| J333945 | die Witwe | B2 | weduwe | atraitne |
| J843217 | der Priester | B2 | priester | priesteris |
| J552212 | der Anblick | B2 | aanblik | skats |
| J288598 | der/das Radar | B2 | radar | radars |
| J705126 | der Mandant | B2 | cliënt | klients (advokāta) |
| J290023 | zerrissen | B2 | verscheurd | saplēsts |
| J898485 | die Nachbarschaft | B2 | buurt | apkaime |
| J686216 | rummachen | B2 | zoenen | skūpstīties |
| J249417 | physisch | B2 | fysiek | fizisks |
| J519439 | der Hintern | B2 | achterwerk | dibens |
| J684754 | der Zwang | B2 | dwang | piespiešana |
| J971180 | sicherlich | B2 | zeker | noteikti |
| J966153 | geheimnisvoll | B2 | geheimzinnig | noslēpumains |
| J223594 | flehen | B2 | smeken | lūgties |
| J718877 | irgendjemand | B2 | iemand | kāds |
| J350935 | erschaffen | B2 | scheppen | radīt |
| J547346 | der Verlass | B2 | betrouwbaarheid | paļaušanās |
| J675265 | das Halloween | B2 | Halloween | Helovīns |
| J970165 | der Informant | B2 | informant | informators |
| J468643 | hochgehen | B2 | ontploffen | uzsprāgt |
| J449441 | zusammenbrechen | B2 | instorten | sabrukt |
| J473266 | verdorben | B2 | bedorven | sabojāts |
| J643512 | der Knabe | B2 | knaap | zēns |
| J283848 | der Schurke | B2 | schurk | nelietis |
| J298674 | anstarren | B2 | aanstaren | blenzt |
| J901388 | aufsetzen | B2 | opzetten | uzlikt |
| J762527 | der Teufel | B2 | duivel | velns |
| J221810 | stundenlang | B2 | urenlang | stundām ilgi |
| J471333 | ausrauben | B2 | beroven | aplaupīt |
| J184220 | der Prophet | B2 | profeet | pravietis |
| J459694 | der Gewinner | B2 | winnaar | uzvarētājs |
| J220227 | wovor | B2 | waarvoor | no kā |
| J823449 | angucken | B2 | bekijken | apskatīt |
| J963319 | engagieren | B2 | inhuren | angažēt |
| J632493 | der Charme | B2 | charme | šarms |
| J108814 | wundervoll | B2 | wonderbaarlijk | brīnišķīgs |
| J383954 | bemerkenswert | B2 | opmerkelijk | ievērojams |
| J471579 | anspannen | B2 | aanspannen | sasprindzināt |
| J572997 | irisch | B2 | Iers | īru |
| J259737 | die Fee | B2 | fee | feja |
| J482154 | wobei | B2 | waarbij | pie kam |
| J730887 | gigantisch | B2 | gigantisch | gigantisks |
| J292501 | einbringen | B2 | inbrengen | ienest |
| J758414 | wiedererkennen | B2 | herkennen | atpazīt |
| J706716 | bestens | B2 | uitstekend | vislabāk |
| J307142 | aktivieren | B2 | bikken | aktivizēt |
| J728083 | hegen | B2 | koesteren | lolot |
| J925580 | klauen | B2 | jatten | zagt |
| J540106 | der Engel | B2 | engel | eņģelis |
| J675442 | spendieren | B2 | trakteren | izmaksāt |
| J806247 | weitergehen | B2 | doorgaan | iet tālāk |
| J314477 | aufsteigen | B2 | opstijgen | pacelties |
| J397897 | der Bischof | B2 | bisschop | bīskaps |
| J598093 | kontaktieren | B2 | contact opnemen met | sazināties |
| J852847 | die Halluzination | B2 | hallucinatie | halucinācija |
| J420561 | durchstehen | B2 | doorstaan | izturēt |
| J964180 | jedermann | B2 | iedereen | ikviens |
| J845093 | die Zelle | B2 | cel | kamera |
| J714748 | irgend | B2 | een of ander | kaut |
| J978913 | anfassen | B2 | aanraken | pieskarties |
| J602189 | die Wut | B2 | woede | niknums |
| J878520 | der Tower | B2 | verkeerstoren | vadības tornis |
| J533181 | der Rebell | B2 | rebel | dumpinieks |
| J893859 | italienisch | B2 | Italiaans | itāļu |
| J749221 | vormachen | B2 | voordoen | parādīt priekšā |
| J777182 | die Kutsche | B2 | koets | kariete |
| J188110 | der Herrgott | B2 | Lieve Heer | Dievs Kungs |
| J874733 | das Ego | B2 | ego | ego |
| J301121 | der Jet | B2 | straaljager | reaktīvā lidmašīna |
| J419458 | woraus | B2 | waaruit | no kā |
| J661876 | naiv | B2 | naïef | naivs |
| J200890 | betteln | B2 | bedelen | ubagot |
| J954127 | futtern | B2 | bikken | ēst (sarunvalodā) |
| J589883 | der Zentimeter | B2 | centimeter | centimetrs |
| J130871 | der Japaner | B2 | Japanner | japānis |
| J456664 | die Prinzessin | B2 | prinses | princese |
| J290964 | abhauen | B2 | ervandoor gaan | aizlaisties |
| J941495 | eklig | B2 | walgelijk | pretīgs |
| J417875 | die Legende | B2 | legende | leģenda |
| J599485 | die Kompanie | B2 | compagnie | rota |
| J266510 | der Mythos | B2 | mythe | mīts |
| J736825 | das Angesicht | B2 | aangezicht | seja |
| J349589 | piepen | B2 | piepen | pīkstēt |
| J942878 | beeindrucken | B2 | imponeren | atstāt iespaidu |
| J855651 | unsichtbar | B2 | onzichtbaar | neredzams |
| J498415 | der Eindringling | B2 | indringer | iebrucējs |
| J566455 | piepen | B2 | piepen • pīkstēt | pīkstēt |
| J903266 | der Knast | B2 | bajes | cietums |
| J372160 | der Gestank | B2 | stank | smirdoņa |
| J655853 | ticken | B2 | tikken | tikšķēt |
| J474300 | die Klippe | B2 | klip | klints |
| J924824 | die Invasion | B2 | invasie | iebrukums |
| J458937 | recherchieren | B2 | onderzoeken | pētīt |
| J692491 | betreten | B2 | betreden | ieiet |
| J219735 | schnallen | B2 | snappen | saprast (sarunvalodā) |
| J765409 | das Dinner | B2 | diner | vakariņas |
| J762349 | schwedisch | B2 | Zweeds | zviedru |
| J804423 | das Profil | B2 | profiel | profils |
| J401959 | der Wal | B2 | walvis | valis |
| J434895 | die Formel | B2 | formule | formula |
| J614014 | vereinen | B2 | verenigen | apvienot |
| J642805 | der Karton | B2 | doos | kartona kaste |
| J363419 | russisch | B2 | Russisch | krievu |
| J807782 | die Ehrlichkeit | B2 | eerlijkheid | godīgums |
| J115716 | besorgt | B2 | bezorgd | norūpējies |
| J899921 | das Komitee | B2 | comité | komiteja |
| J952446 | zurecht | B2 | terecht | pareizi |
| J494593 | der Kumpel | B2 | maat | draugs |
| J325430 | der Teddy | B2 | teddybeer | rotaļu lācītis |
| J820243 | einzigartig | B2 | uniek | unikāls |
| J594203 | ausbrechen | B2 | ontsnappen | izbēgt |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J676863 | ausnutzen | B2 | misbruik maken van | izmantot |
| J500980 | ausreden | B2 | uitpraten | izrunāties |
| J300605 | anheuern | B2 | inhuren | nolīgt |
| J697033 | die Drohne | B2 | drone | drons |
| J991036 | entgehen | B2 | ontgaan | izvairīties |
| J994829 | auffangen | B2 | opvangen | noķert |
| J762206 | aufsteigen | B2 | aufsteigen | pacelties |
| J899700 | die Dankbarkeit | B2 | dankbaarheid | pateicība |
| J549803 | die Perspektive | B2 | perspectief | perspektīva |
| J346831 | der Sektor | B2 | sector | sektors |
| J398251 | der Chauffeur | B2 | chauffeur | šoferis |
| J950781 | das Motto | B2 | motto | devīze |
| J887016 | verloren | B2 | verloren | pazudis |
| J748336 | ihretwegen | B2 | om haar | viņas dēļ |
| J945018 | weggehen | B2 | weggaan | aiziet |
| J994088 | durchziehen | B2 | doorzetten | novest līdz galam |
| J261622 | das Turnier | B2 | toernooi | turnīrs |
| J388401 | abwischen | B2 | afvegen | noslaucīt |
| J599701 | vertreiben | B2 | verdrijven | padzīt |
| J475776 | der Hit | B2 | hit | hits |
| J344885 | nachsehen | B2 | nakijken | pārbaudīt |
| J231025 | zufolge | B2 | volgens | saskaņā ar |
| J575687 | taugen | B2 | deugen | derēt |
| J213003 | untergehen | B2 | zinken | nogrimt |
| J799048 | zur | B2 | naar de | uz (zu + der) |
| J926488 | komplex | B2 | complex | komplekss |
| J160899 | auslassen | B2 | weglaten | izlaist |
| J786250 | die Zivilisation | B2 | beschaving | civilizācija |
| J805545 | der Transporter | B2 | bestelbus | furgons |
| J276303 | der Nachtisch | B2 | toetje | deserts |
| J919248 | die Heirat | B2 | huwelijk | laulības |
| J794177 | hinweg | B2 | overheen | pāri |
| J333307 | klammern | B2 | zich vastklampen | pieķerties |
| J566899 | der Liebhaber | B2 | minnaar | mīlētājs |
| J382879 | der Vetter | B2 | neef | brālēns |
| J175556 | der Produzent | B2 | producent | producents |
| J714087 | flirten | B2 | flirten | flirtēt |
| J440542 | der Tiger | B2 | tijger | tīģeris |
| J313267 | ausstehen | B2 | uitstaan | ciest |
| J546714 | die Substanz | B2 | substantie | viela |
| J255604 | West | B2 | west | rietumi |
| J101506 | himmlisch | B2 | hemels • debešķīgs | debešķīgs |
| J411875 | der Schwachkopf | B2 | sukkel | muļķis |
| J708384 | das Privileg | B2 | privilege | privilēģija |
| J854627 | die Chemikalie | B2 | chemische stof | ķīmiska viela |
| J670560 | inspirieren | B2 | inspireren | iedvesmot |
| J432811 | der Kommissar | B2 | inspecteur | komisārs |
| J221520 | drunter | B2 | eronder | apakšā |
| J853665 | der Pudel | B2 | poedel | pūdelis |
| J602955 | das Biest | B2 | beest | zvērs |
| J374622 | beim | B2 | bij de | pie (bei + dem) |
| J787690 | segnen | B2 | zegenen | svētīt |
| J817284 | schnattern | B2 | kwebbelen | pļāpāt |
| J282471 | albern | B2 | flauw | muļķīgs |
| J438009 | irisch | B2 | Iers • īru | īru |
| J455277 | der Admiral | B2 | admiraal | admirālis |
| J164883 | der Wurm | B2 | worm | tārps |
| J991308 | widerstehen | B2 | weerstaan | pretoties |
| J692527 | dahinter | B2 | erachter | aiz tā |
| J437202 | das Dynamit | B2 | dynamiet | dinamīts |
| J279446 | wegnehmen | B2 | afpakken | atņemt |
| J998691 | das Visier | B2 | vizier | tēmeklis |
| J916172 | aufgrund | B2 | vanwege | sakarā ar |
| J357251 | das Attentat | B2 | aanslag | atentāts |
| J220722 | der Rebell | B2 | rebel • dumpinieks | dumpinieks |
| J105845 | die Story | B2 | verhaal | stāsts |
| J857665 | die Zauberei | B2 | tovenarij | burvestība |
| J369030 | aufwachsen | B2 | opgroeien | uzaugt |
| J390842 | zuliebe | B2 | omwille van | kāda labad |
| J169035 | kichern | B2 | giechelen | ķiķināt |
| J823245 | die Ausschau | B2 | uitkijk | raudzīšanās |
| J586960 | antreten | B2 | aanvaarden | stāties (amatā) |
| J342719 | enorm | B2 | enorm | milzīgs |
| J604440 | drauf | B2 | erop | virsū |
| J499380 | vorwerfen | B2 | verwijten | pārmest |
| J451099 | die Mafia | B2 | maffia | mafija |
| J449860 | sehnen | B2 | verlangen | ilgoties |
| J538603 | der Astronaut | B2 | astronaut | astronauts |
| J108999 | verschonen | B2 | sparen | saudzēt |
| J948524 | der Freak | B2 | freak | dīvainis |
| J448189 | die Enge | B2 | krapte | šaurība |
| J117739 | genetisch | B2 | genetisch | ģenētisks |
| J499216 | bunkern | B2 | hamsteren | uzkrāt |
| J413115 | ablaufen | B2 | verlopen | noritēt |
| J117098 | heikel | B2 | netelig | delikāts |
| J386689 | umlegen | B2 | verplaatsen | nolikt (citādi) |
| J894934 | aufbauen | B2 | opbouwen | uzbūvēt |
| J999951 | mies | B2 | beroerd | slikts |
| J673829 | schiefgehen | B2 | misgaan | neizdoties |
| J265726 | erstklassig | B2 | eersteklas | pirmklasīgs |
| J989895 | wehren | B2 | zich verweren | aizstāvēties |
| J923439 | einbauen | B2 | inbouwen | iebūvēt |
| J635163 | profitieren | B2 | profiteren | gūt labumu |
| J574913 | der Klient | B2 | cliënt | klients |
| J249665 | spanisch | B2 | Spaans | spāņu |
| J269987 | christlich | B2 | christelijk | kristīgs |
| J571738 | der Spinner | B2 | gek | trakulis |
| J399455 | erstmal | B2 | definitief | vispirms |
| J205763 | stattdessen | B2 | in plaats daarvan | tā vietā |
| J124785 | davonkommen | B2 | ervan afkomen | izsprukt |
| J482679 | die Abreise | B2 | vertrek | aizbraukšana |
| J879428 | das Schicksal | B2 | lot | liktenis |
| J258950 | rumlaufen | B2 | rondlopen | staigāt apkārt |
| J603009 | die Melodie | B2 | melodie | melodija |
| J267809 | die Staffel | B2 | seizoen | sezona (seriāla) |
| J848600 | basieren | B2 | gebaseerd zijn | balstīties |
| J207315 | adoptieren | B2 | adopteren | adoptēt |
| J878315 | ausfindig | B2 | opsporen | atrodams (ausfindig machen) |
| J839827 | das Schwert | B2 | zwaard | zobens |
| J753155 | die Schenke | B2 | herberg | krogs |
| J802352 | das Pony | B2 | pony | ponijs |
| J646677 | der Papa | B2 | papa | tētis |
| J582984 | die Bestie | B2 | beest | zvērs |
| J198297 | reingehen | B2 | naar binnen gaan | ieiet iekšā |
| J969507 | das Argument | B2 | argument | arguments |
| J367135 | freigeben | B2 | vrijgeven | atbrīvot |
| J301664 | die Auszeit | B2 | time-out | pārtraukums |
| J554010 | der Kaiser | B2 | keizer | ķeizars |
| J438987 | die Konzentration | B2 | concentratie | koncentrēšanās |
| J463560 | die Info | B2 | info | informācija |
| J379992 | verbannen | B2 | verbannen | izraidīt |
| J903356 | wiederkommen | B2 | terugkomen | atnākt atpakaļ |
| J530048 | der Cent | B2 | cent | cents |
| J359263 | nervig | B2 | irritant | kaitinošs |
| J163713 | der Marsch | B2 | mars | maršs |
| J859263 | der Yankee | B2 | yankee | jenkijs |
| J758453 | der Generator | B2 | generator | ģenerators |
| J589550 | der Prinz | B2 | prins | princis |
| J707862 | der Status | B2 | status | statuss |
| J128876 | der Therapeut | B2 | therapeut | terapeits |
| J292144 | woran | B2 | waaraan | pie kā |
| J612740 | die Reichweite | B2 | bereik • sniedzamība | sniedzamība |
| J150143 | der Samurai | B2 | samoerai | samurajs |
| J792716 | reinkommen | B2 | binnenkomen | ienākt |
| J141790 | logisch | B2 | logisch | loģisks |
| J285407 | zusammenhalten | B2 | samenhouden | turēties kopā |
| J828961 | der Revolver | B2 | revolver | revolveris |
| J749199 | griechisch | B2 | Grieks | grieķu |
| J353016 | keineswegs | B2 | geenszins | nekādā ziņā |
| J772099 | registrieren | B2 | registreren | reģistrēt |
| J973239 | die Zeremonie | B2 | ceremonie | ceremonija |
| J646992 | der Sultan | B2 | sultan | sultāns |
| J191796 | der Bursche | B2 | knul | puisis |
| J748430 | der Psychiater | B2 | psychiater | psihiatrs |
| J385500 | die Lektion | B2 | les | mācība |
| J914913 | nachkommen | B2 | nakomen | nākt pakaļ |
| J385800 | die Vision | B2 | visioen | vīzija |
| J670114 | das Koma | B2 | coma | koma |
| J867912 | fesseln | B2 | vastbinden | sasiet |
| J737232 | klassisch | B2 | klassiek | klasisks |
| J592631 | talentiert | B2 | getalenteerd | talantīgs |
| J331051 | vielmals | B2 | hartelijk | daudzkārt |
| J606086 | der Kommunist | B2 | communist | komunists |
| J319735 | die Statue | B2 | standbeeld | statuja |
| J931072 | der Flieger | B2 | vliegtuig | lidmašīna |
| J674674 | die Folter | B2 | marteling | spīdzināšana |
| J353694 | das Autogramm | B2 | handtekening | autogrāfs |
| J914657 | irgendetwas | B2 | iets | kaut kas |
| J669621 | evakuieren | B2 | evacueren | evakuēt |
| J403465 | der Premierminister | B2 | premier | premjerministrs |
| J439277 | klarmachen | B2 | duidelijk maken | izskaidrot |
| J538771 | der Raub | B2 | roof | laupīšana |
| J693163 | antik | B2 | antiek | antīks |
| J469654 | pennen | B2 | pitten | gulēt (sarunvalodā) |
| J726912 | technisch | B2 | technisch | tehnisks |
| J200424 | die Wanze | B2 | wandluis | blakts |
| J782947 | eigenartig | B2 | eigenaardig | savāds |
| J885864 | anvertrauen | B2 | toevertrouwen | uzticēt |
| J412581 | das Anwesen | B2 | landgoed | muiža |
| J273551 | der Amerikaner | B2 | Amerikaan | amerikānis |
| J542457 | der General | B2 | generaal | ģenerālis |
| J922086 | der Check | B2 | controle | pārbaude |
| J386729 | das Segel | B2 | zeil | bura |
| J435502 | das Tagebuch | B2 | dagboek | dienasgrāmata |
| J409961 | der Teenager | B2 | tiener | pusaudzis |
| J979847 | schwindlig | B2 | duizelig | reibonīgs |
| J550885 | mittlerweile | B2 | inmiddels | pa to laiku |
| J648351 | fertigmachen | B2 | afmaken | pabeigt |
| J483851 | das Kokain | B2 | cocaïne | kokaīns |
| J580226 | doof | B2 | stom | stulbs |
| J473840 | die Liga | B2 | competitie | līga |
| J941816 | die Episode | B2 | aflevering | sērija |
| J259817 | die Einsamkeit | B2 | eenzaamheid | vientulība |
| J569770 | verflucht | B2 | vervloekt | nolādēts |
| J250800 | hiermit | B2 | hiermee | ar šo |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J694187 | der Pfeil | B2 | pijl | bulta |
| J430859 | wegtreten | B2 | inrukken | atkāpties |
| J288820 | weitermachen | B2 | doorgaan | turpināt |
| J940484 | der/das Shuttle | B2 | pendeldienst | maršruta transports |
| J722797 | der Kommandant | B2 | commandant | komandieris |
| J491595 | widerfahren | B2 | overkomen | notikt (ar kādu) |
| J948084 | die Phase | B2 | fase | fāze |
| J226601 | beinhalten | B2 | verlopen | ietvert |
| J179624 | weiterleben | B2 | verder leven | dzīvot tālāk |
| J107349 | erstellen | B2 | opstellen | izveidot |
| J569135 | die Rakete | B2 | raket | raķete |
| J226009 | plagen | B2 | kwellen | mocīt |
| J871027 | wiehern | B2 | hinniken | zviegt |
| J529781 | der Stopp | B2 | stop | stop |
| J349270 | aufwecken | B2 | wekken | pamodināt |
| J532007 | hinsetzen | B2 | gaan zitten | apsēsties |
| J512413 | infizieren | B2 | besmetten | inficēt |
| J302671 | japanisch | B2 | Japans | japāņu |
| J465398 | erstaunlich | B2 | verbazingwekkend | pārsteidzošs |
| J549518 | derzeit | B2 | momenteel | pašlaik |
| J935929 | charmant | B2 | charmant | burvīgs |
| J401826 | amerikanisch | B2 | Amerikaans | amerikāņu |
| J416367 | die Kombination | B2 | combinatie | kombinācija |
| J649397 | auftauchen | B2 | opduiken | parādīties |
| J556336 | zukommen | B2 | afkomen op | tuvoties |
| J991333 | die Logik | B2 | logica | loģika |
| J294912 | der Alkoholiker | B2 | alcoholist | alkoholiķis |
| J298070 | die Parade | B2 | parade | parāde |
| J533914 | unfassbar | B2 | onvoorstelbaar | neaptverams |
| J368511 | riskant | B2 | riskant | riskants |
| J677199 | reinlassen | B2 | binnenlaten | ielaist |
| J606262 | der Jeep | B2 | jeep | džips |
| J833862 | der Geier | B2 | Geier | grifs |
| J883578 | anschreien | B2 | toeschreeuwen | uzkliegt |
| J581204 | der Whisky | B2 | whisky | viskijs |
| J193787 | der Albtraum | B2 | nachtmerrie | murgs |
| J558196 | provozieren | B2 | provoceren | provocēt |
| J196197 | vorfahren | B2 | voorrijden | piebraukt |
| J538633 | die Option | B2 | optie | iespēja |
| J290202 | der Angreifer | B2 | aanvaller | uzbrucējs |
| J908855 | leidenschaftlich | B2 | hartstochtelijk | kaislīgs |
| J334333 | mitspielen | B2 | meespelen | spēlēt līdzi |
| J322269 | ausleihen | B2 | lenen | aizņemties |
| J448241 | auflegen | B2 | ophangen | nolikt klausuli |
| J686685 | die Veranda | B2 | veranda | veranda |
| J588517 | aufbewahren | B2 | bewaren | glabāt |
| J600875 | das Universum | B2 | heelal | Visums |
| J533030 | das Set | B2 | set | komplekts |
| J677664 | profitieren | B2 | profiteren • gūt labumu | gūt labumu |
| J772402 | lutschen | B2 | zuigen | sūkāt |
| J944580 | der Sumpf | B2 | moeras | purvs |
| J985567 | zuschlagen | B2 | toeslaan | iesist |
| J540630 | kassieren | B2 | innen | iekasēt |
| J601378 | das Timing | B2 | timing | laika izvēle |
| J801269 | das Quartier | B2 | onderkomen | mītne |
| J866247 | unterliegen | B2 | verliezen | zaudēt |
| J339929 | worauf | B2 | waarop | uz ko |
| J970462 | anderthalb | B2 | anderhalf | pusotra |
| J718544 | der Kurier | B2 | koerier | kurjers |
| J990293 | der Inspektor | B2 | inspecteur | inspektors |
| J120372 | komplex | B2 | aandoen | komplekss |
| J759669 | die Zigarre | B2 | sigaar | cigārs |
| J184969 | verleihen | B2 | uitlenen | aizdot |
| J720052 | ansetzen | B2 | vaststellen | noteikt (laiku) |
| J541269 | das Zeug | B2 | spul | lietas |
| J747451 | abgefahren | B2 | te gek | traks (sarunvalodā) |
| J419578 | das Tausend | B2 | duizend | tūkstotis |
| J706150 | der Schwachsinn | B2 | onzin | muļķības |
| J610647 | quitt | B2 | quitte | kvit |
| J804508 | die Autopsie | B2 | autopsie | autopsija |
| J557547 | schmuggeln | B2 | smokkelen | kontrabandēt |
| J993528 | die Version | B2 | versie | versija |
| J836022 | wegkommen | B2 | wegkomen | tikt prom |
| J466668 | die Predigt | B2 | preek | sprediķis |
| J729440 | die Website | B2 | website | tīmekļa vietne |
| J247673 | kommunizieren | B2 | communiceren | sazināties |
| J246180 | die Frequenz | B2 | frequentie | frekvence |
| J877409 | schnappen | B2 | grijpen | sagrābt |
| J232406 | programmieren | B2 | programmeren | programmēt |
| J893317 | keinerlei | B2 | geen enkele | nekāds |
| J738271 | der Altar | B2 | altaar | altāris |
| J378233 | ausrechnen | B2 | uitrekenen | aprēķināt |
| J621329 | der Abschaum | B2 | uitschot | padibenes |
| J191535 | hinkommen | B2 | er komen | nokļūt |
| J499222 | der Abgeordneter | B2 | volksvertegenwoordiger | deputāts |
| J413811 | der Thron | B2 | troon | tronis |
| J302047 | der Kardinal | B2 | kardinaal | kardināls |
| J937201 | ergehen | B2 | vergaan | klāties |
| J894805 | der Trip | B2 | reis | brauciens |
| J426690 | das Motel | B2 | motel | motelis |
| J116189 | identisch | B2 | identiek | identisks |
| J869315 | krass | B2 | heftig | krass |
| J750245 | verstorben | B2 | overleden | miris |
| J802627 | zerbrechen | B2 | breken | saplīst |
| J251049 | entschieden | B2 | vastberaden | apņēmīgs |
| J964471 | zart | B2 | teder | maigs |
| J193045 | die Division | B2 | divisie | divīzija |
| J890575 | bedrohlich | B2 | dreigend | draudīgs |
| J208542 | fies | B2 | gemeen | nejauks |
| J379585 | ohnehin | B2 | toch al | tā kā tā |
| J493950 | der Tempel | B2 | tempel | templis |
| J829493 | der/das Kilo | B2 | kilo | kilograms |
| J638874 | die Karre | B2 | bak | vecs auto |
| J177367 | heimkommen | B2 | thuiskomen | pārnākt mājās |
| J457904 | abschneiden | B2 | afsnijden | nogriezt |
| J752043 | die Flagge | B2 | vlag | karogs |
| J875473 | der Highway | B2 | snelweg | šoseja |
| J979214 | anstatt | B2 | in plaats van | tā vietā |
| J683789 | ruinieren | B2 | ruïneren | sabojāt |
| J701073 | der Zugriff | B2 | toegang | piekļuve |
| J651686 | die Funktion | B2 | Funktion | funkcija |
| J283229 | nirgendwohin | B2 | nergens heen | nekur |
| J181811 | wiedergutmachen | B2 | goedmaken | izlabot |
| J411879 | der Geier | B2 | gier | grifs |
| J684933 | vormachen | B2 | eersteklas | parādīt priekšā |
| J745486 | sicherstellen | B2 | waarborgen | nodrošināt |
| J546016 | hiervon | B2 | hiervan | no šī |
| J454736 | bewusstlos | B2 | bewusteloos | bezsamaņā |
| J635454 | staatlich | B2 | staats- | valsts |
| J819723 | quietschen | B2 | piepen | čīkstēt |
| J955785 | losgehen | B2 | beginnen | sākties |
| J881898 | nervig | B2 | la | kaitinošs |
| J408708 | hinlegen | B2 | neerleggen | nolikt |
| J459701 | wissenschaftlich | B2 | wetenschappelijk | zinātnisks |
| J607757 | die Perle | B2 | parel | pērle |
| J717211 | der Zivilist | B2 | burger | civiliedzīvotājs |
| J367233 | apropos | B2 | trouwens | starp citu |
| J256533 | deaktivieren | B2 | deactiveren | deaktivizēt |
| J811787 | benennen | B2 | benoemen | nosaukt |
| J806448 | moralisch | B2 | moreel | morāls |
| J815469 | aktivieren | B2 | activeren | aktivizēt |
| J478607 | loswerden | B2 | kwijtraken | tikt vaļā |
| J125134 | der Knall | B2 | knal | blīkšķis |
| J146874 | ausliefern | B2 | uitleveren | izdot |
| J329468 | wollen | B2 | willen | gribēt |
| J182235 | der/das Alien | B2 | Alien | citplanētietis |
| J138474 | besagen | B2 | betekenen | nozīmēt |
| J494154 | sicherlich | B2 | wc | noteikti |
| J734801 | hinsehen | B2 | kijken | paskatīties |
| J821637 | der Sensor | B2 | sensor | sensors |
| J250793 | der Wahnsinn | B2 | waanzin | neprāts |
| J163481 | reinziehen | B2 | naar binnen trekken | ievilkt |
| J601189 | britisch | B2 | Brits | britu |
| J220443 | beinhalten | B2 | bevatten | ietvert |
| J116765 | der Herzog | B2 | hertog | hercogs |
| J232734 | das Kompliment | B2 | compliment | kompliments |
| J537007 | verfluchen | B2 | vervloeken | nolādēt |
| J155221 | der Zaun | B2 | hek | žogs |
| J146877 | liebevoll | B2 | liefdevol | mīlošs |
| J606999 | infrage | B2 | ter discussie | apšaubāms |
| J869445 | ausdenken | B2 | bedenken | izdomāt |
| J511525 | bewaffnen | B2 | bewapenen | apbruņot |
| J731721 | der Spion | B2 | spion | spiegs |
| J426560 | bereithalten | B2 | piepen | turēt gatavībā |
| J533752 | das Echo | B2 | echo | atbalss |
| J879161 | der Dolch | B2 | dolk | duncis |
| J682304 | die Mutti | B2 | mama | mammīte |
| J216935 | ernennen | B2 | benoemen | iecelt |
| J889520 | der Master | B2 | master | maģistra grāds |
| J780835 | verbannen | B2 | verbannen • izraidīt | izraidīt |
| J498468 | zehn | B2 | tien | desmit |
| J236054 | der Ranger | B2 | boswachter | mežsargs |
| J372417 | der General | B2 | General | ģenerālis |
| J983597 | einfangen | B2 | vangen | noķert |
| J596010 | die Geisel | B2 | gijzelaar | ķīlnieks |
| J791857 | auftreiben | B2 | opscharrelen | sadabūt |
| J312452 | hierherkommen | B2 | hierheen komen | atnākt šurp |
| J979148 | involvieren | B2 | betrekken | iesaistīt |
| J944298 | der Krach | B2 | herrie | troksnis |
| J548832 | weitergeben | B2 | doorgeven | nodot tālāk |
| J121826 | der Dollar | B2 | dollar | dolārs |
| J416811 | englisch | B2 | Engels | angļu |
| J478087 | hoffnungslos | B2 | hopeloos | bezcerīgs |
| J999197 | wegwerfen | B2 | weggooien | izmest |
| J417995 | der Besitz | B2 | bezit | īpašums |
| J679939 | entspannen | B2 | ontspannen | atslābināties |
| J312425 | das Pfund | B2 | pond | mārciņa |
| J818450 | der Bandit | B2 | bandiet | bandīts |
| J439862 | der Tumor | B2 | tumor | audzējs |
| J943452 | wegschicken | B2 | wegsturen | aizsūtīt prom |
| J295517 | durchsuchen | B2 | doorzoeken | pārmeklēt |
| J605230 | flippen | B2 | opgooien | uzsist (monētu) |
| J635754 | reinlegen | B2 | erin luizen | piemānīt |
| J792180 | die Division | B2 | divisie • divīzija | divīzija |
| J372723 | sichergehen | B2 | zich ervan verzekeren | pārliecināties |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J824173 | hinkriegen | B2 | voor elkaar krijgen | padarīt |
| J122430 | medizinisch | B2 | medisch | medicīnisks |
| J914732 | der/das Tattoo | B2 | tatoeage | tetovējums |
| J295377 | der Altar | B2 | chemische stof | altāris |
| J723486 | katholisch | B2 | katholiek | katolisks |
| J795282 | die Suche | B2 | zoektocht | meklēšana |
| J246252 | wonach | B2 | waarnaar | pēc kā |
| J933173 | der Baseball | B2 | honkbal | beisbols |
| J571933 | krachen | B2 | knallen | brīkšķēt |
| J619473 | der Assistent | B2 | assistent | asistents |
| J212704 | aufbringen | B2 | opbrengen | sagādāt |
| J551544 | weltweit | B2 | wereldwijd | pasaulē |
| J122763 | der Herzinfarkt | B2 | hartaanval | infarkts |
| J482787 | das Klo | B2 | wc | tualete |
| J312338 | der Schwachkopf | B2 | Schwachkopf | muļķis |
| J708958 | herausfinden | B2 | uitvinden | noskaidrot |
| J140963 | verfehlen | B2 | missen | netrāpīt |
| J116194 | hierhin | B2 | hierheen | šurp |
| J263703 | sacht | B2 | standbeeld | viegli |
| J822915 | die Pest | B2 | pest | mēris |
| J155926 | egoistisch | B2 | egoïstisch | egoistisks |
| J622845 | simpel | B2 | simpel | vienkāršs |
| J754923 | die Wurzel | B2 | wortel | sakne |
| J244048 | definitiv | B2 | definitief | noteikti |
| J450348 | voreilig | B2 | voorbarig | pārsteidzīgs |
| J354034 | die Kreatur | B2 | schepsel | radījums |
| J181708 | die Mission | B2 | missie | misija |
| J196238 | ausrasten | B2 | door het lint gaan | zaudēt savaldību |
| J114601 | die Wende | B2 | ommekeer | pagrieziens |
| J506616 | vielmals | B2 | diner | daudzkārt |
| J704361 | bluffen | B2 | bluffen | blefot |
| J193771 | beschneiden | B2 | snoeien | apgriezt |
| J620683 | die Crew | B2 | bemanning | apkalpe |
| J285582 | der Henker | B2 | beul | bende |
| J979888 | verschaffen | B2 | verschaffen | sagādāt |
| J971260 | die Kommode | B2 | ladekast | kumode |
| J606164 | armselig | B2 | armzalig | nožēlojams |
| J228622 | ahnen | B2 | vermoeden | nojaust |
| J562188 | der Ermittler | B2 | rechercheur | izmeklētājs |
| J856863 | irgendwer | B2 | iemand | kāds |
| J918549 | hierbleiben | B2 | hier blijven | palikt šeit |
| J166978 | benommen | B2 | versuft | apdullis |
| J722498 | magisch | B2 | magisch | maģisks |
| J112981 | die Emotion | B2 | emotie | emocija |
| J789312 | einmalig | B2 | eenmalig | vienreizējs |
| J982099 | der Deal | B2 | deal | darījums |
| J592467 | der Krieger | B2 | krijger | karotājs |
| J620511 | rauskommen | B2 | naar buiten komen | iznākt ārā |
| J542206 | der Zauber | B2 | betovering | burvība |
| J911530 | entfernt | B2 | ver | attāls |
| J369016 | anonym | B2 | anoniem | anonīms |
| J520520 | der Anhang | B2 | bijlage | pielikums |
| J331579 | selbe | B2 | zelfde | tas pats |
| J895662 | aufsuchen | B2 | opzoeken | apmeklēt |
| J693469 | vorbeischauen | B2 | langskomen | ienākt ciemos |
| J970036 | der Chinese | B2 | Chinees | ķīnietis |
| J172509 | der Coach | B2 | coach | treneris |
| J139276 | kreischen | B2 | krijsen | spiegt |
| J130882 | der Junior | B2 | junior | juniors |
| J625929 | erstklassig | B2 | erstklassig | pirmklasīgs |
| J996287 | das Anzeichen | B2 | teken | pazīme |
| J276601 | der Knecht | B2 | knecht | kalps |
| J656174 | arabisch | B2 | Arabisch | arābu |
| J415603 | verziehen | B2 | vertrekken | saviebt (seju) |
| J763123 | die Sicht | B2 | overkomen | redzamība |
| J223300 | die Depression | B2 | depressie | depresija |
| J381221 | der/das Level | B2 | niveau | līmenis |
| J421232 | vorgehen | B2 | te werk gaan | rīkoties |
| J564857 | der Donut | B2 | donut | virtulis |
| J166210 | der Kram | B2 | rommel | krāmi |
| J806342 | das Monster | B2 | monster | briesmonis |
| J307939 | ermorden | B2 | vermoorden | noslepkavot |
| J637088 | nee | B2 | nee | nē |
| J535082 | runterkommen | B2 | naar beneden komen | nokāpt lejā |
| J306323 | der Highway | B2 | Highway | šoseja |
| J135797 | klappern | B2 | klepperen | klabēt |
| J769336 | hilfreich | B2 | nuttig | noderīgs |
| J238304 | dastehen | B2 | daar staan | stāvēt |
| J363961 | der Diener | B2 | bediende | kalps |
| J235417 | mexikanisch | B2 | Mexicaans | meksikāņu |
| J371923 | der Fluch | B2 | vloek | lāsts |
| J459683 | der Bock | B2 | bok | āzis |
| J996614 | diesmal | B2 | deze keer | šoreiz |
| J164115 | lausig | B2 | waardeloos | nožēlojams |
| J403901 | ungern | B2 | met tegenzin | negribīgi |
| J577188 | verwunden | B2 | verlangen | ievainot |
| J281049 | die Heiligkeit | B2 | heiligheid | svētums |
| J784312 | die Dimension | B2 | dimensie | dimensija |
| J845781 | professionell | B2 | professioneel | profesionāls |
| J232956 | womit | B2 | waarmee | ar ko |
| J587326 | vorsprechen | B2 | auditie doen | noklausīties (aktierim) |
| J209580 | fernhalten | B2 | weghouden | turēt pa gabalu |
| J870970 | der Italiener | B2 | Italiaan | itālis |
| J520120 | das Outfit | B2 | outfit | tērps |
| J188055 | aushalten | B2 | uithouden | izturēt |
| J270185 | letztendlich | B2 | uiteindelijk | galu galā |
| J719320 | die Suite | B2 | suite | luksusnumurs |
| J453829 | der Standort | B2 | locatie | atrašanās vieta |
| J927550 | der Herrscher | B2 | heerser | valdnieks |
| J115223 | runter | B2 | naar beneden | lejā |
| J861387 | der Terrorist | B2 | terrorist | terorists |
| J491065 | eiskalt | B2 | ijskoud | ledusauksts |
| J561103 | scannen | B2 | scannen | skenēt |
| J987241 | der Farmer | B2 | boer • fermeris | fermeris |
| J125887 | der Zwerg | B2 | dwerg | rūķis |
| J794590 | das Geschrei | B2 | geschreeuw | kliegšana |
| J588322 | bedauerlich | B2 | betreurenswaardig | nožēlojams |
| J747234 | die Strategie | B2 | strategie | stratēģija |
| J654845 | der Wolf | B2 | wolf | vilks |
| J273135 | der Kater | B2 | kater | runcis |
| J530178 | der Senator | B2 | senator | senators |
| J385606 | der Farmer | B2 | boer | fermeris |
| J769282 | hilfreich | B2 | nuttig • noderīgs | noderīgs |
| J545362 | durchdrehen | B2 | doordraaien | zaudēt savaldību |
| J739554 | sexuell | B2 | seksueel | seksuāls |
| J311355 | ausflippen | B2 | flippen | zaudēt savaldību |
| J551051 | auffinden | B2 | vinden | atrast |
| J733133 | die Ranch | B2 | ranch | rančo |
| J968617 | das Meeting | B2 | vergadering | sanāksme |
| J518847 | der Orden | B2 | onderscheiding | ordenis |
| J825782 | die Munition | B2 | munitie | munīcija |
| J556990 | hopp | B2 | hup | hop |
| J992564 | schubsen | B2 | duwen | pagrūst |
| J361145 | wiederhaben | B2 | terughebben | dabūt atpakaļ |
| J209028 | der Anblick | B2 | teken | skats |
| J746091 | verdecken | B2 | bedekken | aizsegt |
| J480154 | lesbisch | B2 | lesbisch | lesbisks |
| J781368 | der Zauberer | B2 | tovenaar | burvis |
| J777700 | der Leutnant | B2 | luitenant | leitnants |
| J617351 | der Feigling | B2 | lafaard | gļēvulis |
| J658795 | erneut | B2 | opnieuw | atkal |
| J985196 | zueinander | B2 | naar elkaar | vienam pret otru |
| J986769 | der Riese | B2 | reus | milzis |
| J535813 | vergraben | B2 | begraven | aprakt |
| J279165 | chinesisch | B2 | Chinees | ķīniešu |
| J420679 | die Uhrzeit | B2 | tijd | pulksteņa laiks |
| J125156 | die Patrouille | B2 | patrouille | patruļa |
| J623346 | bewirken | B2 | bewerkstelligen | panākt |
| J878621 | das Wrack | B2 | wrak | vraks |
| J282343 | das Experiment | B2 | experiment | eksperiments |
| J570003 | stellvertretend | B2 | plaatsvervangend | vietnieka |
| J871556 | der Football | B2 | American football | amerikāņu futbols |
| J131981 | weglaufen | B2 | weglopen | aizbēgt |
| J239244 | der Yankee | B2 | yankee • jenkijs | jenkijs |
| J222319 | der Fang | B2 | vangst | loms |
| J634311 | zusammenarbeiten | B2 | samenwerken | sadarboties |
| J787732 | wovon | B2 | waarvan | no kā |
| J816885 | der/das Alien | B2 | buitenaards wezen | citplanētietis |
| J134500 | himmlisch | B2 | hemels | debešķīgs |
| J486882 | herbringen | B2 | hierheen brengen | atnest šurp |
| J470883 | festnehmen | B2 | arresteren | aizturēt |
| J688763 | die Galaxie | B2 | sterrenstelsel | galaktika |
| J977207 | einjagen | B2 | aanjagen | iedvest (bailes) |
| J629153 | die Sicht | B2 | zicht | redzamība |
| J392492 | der Franzose | B2 | Fransman | francūzis |
| J774147 | psychisch | B2 | psychisch | psihisks |
| J355007 | der Aufstand | B2 | opstand | sacelšanās |
| J464617 | andermal | B2 | een andere keer | citreiz |
| J919478 | mitfahren | B2 | meerijden | braukt līdzi |
| J414758 | die Allianz | B2 | alliantie | alianse |
| J820338 | vorerst | B2 | voorlopig | pagaidām |
| J444589 | das Archiv | B2 | archief | arhīvs |
| J855680 | der Pirat | B2 | piraat | pirāts |
| J176781 | die Ressource | B2 | hulpbron | resurss |
| J794227 | der Boss | B2 | baas | boss |
| J640423 | vorbeikommen | B2 | langskomen | iegriezties |
| J503293 | erstatten | B2 | vergoeden | atlīdzināt |
| J290619 | davonlaufen | B2 | weglopen | aizbēgt |
| J331912 | umbringen | B2 | vermoorden | nogalināt |
| J156216 | der Ritter | B2 | ridder | bruņinieks |
| J268042 | erstechen | B2 | doodsteken | nodurt |
| J772093 | hinbringen | B2 | brengen | aiznest |
| J671401 | weiterhin | B2 | nog steeds | arī turpmāk |
| J240911 | der Applaus | B2 | applaus | aplausi |
| J294421 | die Ewigkeit | B2 | eeuwigheid | mūžība |
| J989757 | der Gouverneur | B2 | gouverneur | gubernators |
| J493558 | mitbekommen | B2 | meekrijgen | uztvert |
| J739164 | hinterlassen | B2 | achterlaten | atstāt |
| J200345 | wimmern | B2 | jammeren | vaidēt |
| J663078 | das Ross | B2 | ros | zirgs |
| J783462 | das Mail | B2 | e-mail | e-pasts |
| J781932 | hierbei | B2 | hierbij | pie tam |
| J911345 | der Graf | B2 | graaf | grāfs |
| J781264 | beeindruckt | B2 | onder de indruk | iespaidots |
| J501469 | aufdecken | B2 | blootleggen | atklāt |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J303517 | loslegen | B2 | van start gaan | ķerties klāt |
| J733148 | neidisch | B2 | jaloers | skaudīgs |
| J832558 | biologisch | B2 | biologisch | bioloģisks |
| J602676 | ansonsten | B2 | verder | citādi |
| J938395 | woanders | B2 | ergens anders | kaut kur citur |
| J560355 | der Butler | B2 | butler | sulainis |
| J848916 | die Trompete | B2 | trompet | trompete |
| J368324 | soweit | B2 | voor zover | ciktāl |
| J597558 | sacht | B2 | zachtjes | viegli |
| J708188 | der Champion | B2 | kampioen | čempions |
| J754112 | ducken | B2 | bukken | pieliekties |
| J403560 | besoffen | B2 | bezopen | piedzēries |
| J252903 | obdachlos | B2 | dakloos | bezpajumtnieks |
| J988424 | das Medium | B2 | medium | medijs |
| J664383 | die Mama | B2 | mama | mamma |
| J339609 | die Medaille | B2 | medaille | medaļa |
| J499023 | der Abzug | B2 | aftrek | atvilkšana |
| J884256 | verwunden | B2 | verwonden | ievainot |
| J586924 | das Gebiss | B2 | gebit | zobi |
| J945606 | das Finale | B2 | finale | fināls |
| J559843 | wund | B2 | wond | ievainots |
| J835440 | rauslassen | B2 | eruit laten | izlaist ārā |
| J773322 | der Cowboy | B2 | cowboy | kovbojs |
| J474788 | vorgeben | B2 | voorwenden | izlikties |
| J377247 | pinkeln | B2 | plassen | čurāt |
| J478531 | der Ausbruch | B2 | ontsnapping | izlaušanās |
| J544431 | der Abdruck | B2 | afdruk | nospiedums |
| J155580 | heulen | B2 | janken | raudāt |
| J625835 | auffliegen | B2 | ontmaskerd worden | tikt atklātam |
| J346388 | die Villa | B2 | villa | villa |
| J300254 | der Hai | B2 | haai | haizivs |
| J610522 | der Verlass | B2 | betrouwbaarheid • paļaušanās | paļaušanās |
| J611182 | der Look | B2 | look | izskats |
| J520910 | igitt | B2 | bah | fui |
| J995818 | beichten | B2 | biechten | izsūdzēt grēkus |
| J829130 | der/das Safe | B2 | kluis | seifs |
| J605526 | die Sirene | B2 | sirene | sirēna |
| J236804 | das Nickerchen | B2 | dutje | snauda |
| J249292 | psychologisch | B2 | psychologisch | psiholoģisks |
| J411846 | antun | B2 | aandoen | nodarīt |
| J446535 | beeindruckend | B2 | indrukwekkend | iespaidīgs |
| J896008 | dreckig | B2 | vies | netīrs |
| J809308 | der Euro | B2 | euro | eiro |
| J367903 | tragisch | B2 | tragisch | traģisks |
| J788524 | der Clown | B2 | clown | klauns |
| J405033 | der/das Dschungel | B2 | jungle | džungļi |
| J228696 | die Bande | B2 | bende | banda |
| J307526 | pur | B2 | puur | tīrs |
| J421467 | das Motiv | B2 | motief | motīvs |
| J451587 | aufteilen | B2 | verdelen | sadalīt |
| J939844 | offensichtlich | B2 | duidelijk | acīmredzami |
| J285668 | der Baron | B2 | baron | barons |
| J661596 | vermasseln | B2 | verknoeien | sabojāt |
| J597694 | das Casino | B2 | casino | kazino |
| J428736 | herumlaufen | B2 | rondlopen | staigāt apkārt |
| J362872 | der Schuft | B2 | schurk | nelietis |
| J217818 | immerhin | B2 | tenminste | tomēr |
| J251282 | massiv | B2 | massief | masīvs |
