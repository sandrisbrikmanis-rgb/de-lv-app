# UZDEVUMS: bulgāru (BG) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/bg.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — BULGĀRU (BG).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta bulgāru valoda. Darbības vārds — 1. personas vienskaitļa tagadne, aspektu pāris „несв. • св.” (купувам • купя); lietvārds bez artikla. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J676493 | geschlossen | A1 | затворено • slēgts | slēgts |
| J426172 | überweisen | A1 | превеждам • преведа | pārskaitīt |
| J419713 | der Ausflug | A1 | екскурзия | ekskursija |
| J491096 | die Auskunft | A1 | справка | uzziņa |
| J123436 | der Ehemann | A1 | съпруг | vīrs |
| J651284 | die Hausaufgabe | A1 | домашна работа | mājasdarbs |
| J272340 | mitkommen | A1 | идвам с • дойда с | nākt līdzi |
| J569303 | tschüss | A1 | чао | atā |
| J195097 | der/die Deutsche | A1 | германец | vācietis |
| J415854 | hallo | A1 | здравей | sveiki |
| J216535 | Finnland | A1 | Финландия | Somija |
| J482810 | das Praktikum | A1 | стаж | prakse |
| J241648 | woher | A1 | откъде | no kurienes |
| J930842 | das Studium | A1 | следване | studijas |
| J656595 | wohnen | A1 | живея | dzīvot |
| J521920 | kriegen | A1 | получавам • получа | dabūt |
| J592503 | das Baby | A1 | бебе | zīdainis |
| J534732 | der Vermieter | A1 | хазяин | izīrētājs |
| J621028 | der Verkäufer | A1 | продавач | pārdevējs |
| J438225 | der Türke | A1 | турчин | turks |
| J136294 | der Finne | A1 | финландец | soms |
| J189819 | plus | A1 | плюс | plus |
| J132738 | der Opa | A1 | дядо | vectētiņš |
| J519343 | das Geburtsjahr | A1 | година на раждане | dzimšanas gads |
| J810753 | zahlen | A1 | плащам • платя | maksāt |
| J495314 | die Disco | A1 | дискотека | diskotēka |
| J894553 | möchten | A1 | искам | vēlēties |
| J614065 | die Praxis | A1 | лекарски кабинет | ārsta prakse |
| J544686 | der/die Erwachsene | A1 | възрастен | pieaugušais |
| J540010 | ausmachen | A1 | изключвам • изключа | izslēgt |
| J343701 | die Papiere | A1 | документи | dokumenti |
| J127053 | aussehen | A1 | изглеждам | izskatīties |
| J769558 | das Einzelzimmer | A1 | единична стая | vienvietīgs numurs |
| J588312 | wir | A1 | ние | mēs |
| J483876 | das Hobby | A1 | хоби | hobijs |
| J863007 | das Fahrrad | A1 | велосипед | velosipēds |
| J490031 | der Hausmann | A1 | домакин | mājsaimnieks |
| J375449 | das Ausland | A1 | чужбина | ārzemes |
| J573265 | die Zeitung | A1 | вестник | avīze |
| J988477 | der/die Deutsche | A1 | германец • vācietis | vācietis |
| J948615 | der Familienname | A1 | фамилия | uzvārds |
| J542931 | später | A1 | по-късно | vēlāk |
| J392345 | der Mexikaner | A1 | мексиканец | meksikānis |
| J630991 | ausfüllen | A1 | попълвам • попълня | aizpildīt |
| J576257 | das Wort | A1 | дума | vārds |
| J385071 | die Wohnung | A1 | жилище | dzīvoklis |
| J450095 | der Arbeitsplatz | A1 | работно място | darbavieta |
| J996671 | der Ausländer | A1 | чужденец | ārzemnieks |
| J334740 | die Woche | A1 | седмица | nedēļa |
| J948584 | die Aussage | A1 | изказване | apgalvojums |
| J572627 | Deutschland | A1 | Германия | Vācija |
| J173552 | die Oma | A1 | баба | vecmāmiņa |
| J925192 | Mexiko | A1 | Мексико | Meksika |
| J603764 | circa | A1 | около | apmēram |
| J346874 | geöffnet | A1 | отворено | atvērts |
| J348556 | der Geburtsort | A1 | място на раждане | dzimšanas vieta |
| J908374 | man | A1 | човек | (vispārīgs teikuma priekšmets) |
| J743264 | mitbringen | A1 | нося със себе си • донеса със себе си | atnest līdzi |
| J706530 | daneben | A1 | до него | blakus |
| J539218 | die Durchsage | A1 | съобщение по високоговорителя | paziņojums pa skaļruni |
| J389473 | die Freizeit | A1 | свободно време | brīvais laiks |
| J970106 | wohin | A1 | накъде | uz kurieni |
| J540660 | die Entschuldigung | A1 | извинение | atvainošanās |
| J999261 | abfliegen | A1 | излитам • излетя | izlidot |
| J934096 | wunderbar | A1 | прекрасен | brīnišķīgs |
| J169100 | minus | A1 | минус | mīnus |
| J123236 | das Doppelzimmer | A1 | двойна стая | divvietīgs numurs |
| J654752 | das Apartment | A1 | апартамент | apartaments |
| J646244 | der Ausgang | A1 | изход | izeja |
| J517259 | die Ehefrau | A1 | съпруга | sieva |
| J464517 | der Test | A1 | тест | tests |
| J309593 | geschlossen | A1 | затворено | slēgts |
| J798458 | die Ansage | A1 | съобщение | paziņojums |
| J952970 | der Arbeitsplatz | A1 | работно място • darbavieta | darbavieta |
| J926985 | duschen | A1 | взимам душ • взема душ | iet dušā |
| J235726 | danke | A1 | благодаря | paldies |
| J484717 | die Fahrkarte | A1 | билет | braukšanas biļete |
| J828478 | buchstabieren | A1 | казвам буква по буква • кажа буква по буква | nosaukt pa burtiem |
| J987720 | einkaufen | A1 | пазарувам | iepirkties |
| J143469 | ankreuzen | A1 | отбелязвам с кръстче • отбележа с кръстче | atzīmēt ar krustiņu |
| J550221 | das Frühjahr | A1 | пролет | pavasaris |
| J192687 | die Finnin | A1 | финландка | soma |
| J847780 | hallo | A1 | двойна стая | sveiki |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J105425 | der Wunsch | A2 | желание | vēlēšanās |
| J998651 | sympathisch | A2 | симпатичен | simpātisks |
| J444640 | die Ermäßigung | A2 | намаление | atlaide |
| J775613 | der Motorroller | A2 | скутер | motorollers |
| J222135 | der Handwerker | A2 | занаятчия | amatnieks |
| J787355 | ausgeben | A2 | харча • похарча | tērēt |
| J908549 | komisch | A2 | странен | dīvains |
| J820785 | nächste | A2 | следващ | nākamais |
| J675255 | ausruhen | A2 | почивам си • почина си | atpūsties |
| J472465 | der Schweizer | A2 | швейцарец | šveicietis |
| J648774 | der Star | A2 | ѕвезда | zvaigzne |
| J265608 | die Ahnung | A2 | предчувствие | nojauta |
| J993474 | der Auszubildender | A2 | чирак | māceklis |
| J983899 | Österreich | A2 | Австрия | Austrija |
| J691113 | das Projekt | A2 | проект | projekts |
| J949511 | dienstags | A2 | във вторник | otrdienās |
| J690322 | das Festival | A2 | фестивал • festivāls | festivāls |
| J401346 | donnerstags | A2 | в четвъртък | ceturtdienās |
| J977489 | die Kenntnisse | A2 | познания | zināšanas |
| J418890 | der Rundgang | A2 | обиколка | apskates gājiens |
| J660818 | der Krimi | A2 | криминален роман | detektīvfilma |
| J826166 | die Ampel | A2 | светофар | luksofors |
| J715931 | der Star | A2 | звезда | zvaigzne |
| J849529 | der Österreicher | A2 | австриец | austrietis |
| J685410 | der Österreicher | A2 | юфка | austrietis |
| J748325 | luxemburgisch | A2 | люксембургски | luksemburgiešu |
| J812524 | planen | A2 | планирам | plānot |
| J592299 | aufregend | A2 | вълнуващ | aizraujošs |
| J371149 | der Name | A2 | име | vārds (personas) |
| J114669 | der Krankenpfleger | A2 | медицински брат | medbrālis |
| J700575 | der Techniker | A2 | техник | tehniķis |
| J987490 | witzig | A2 | остроумен | asprātīgs |
| J879164 | der Stadtplan | A2 | карта на града | pilsētas plāns |
| J486245 | der Arbeitstag | A2 | работен ден | darbdiena |
| J568087 | der Tipp | A2 | съвет | padoms |
| J161184 | das Quiz | A2 | викторина | viktorīna |
| J131376 | der Hamburger | A2 | хамбургер | hamburgers |
| J479388 | das Tablet | A2 | таблет | planšetdators |
| J315529 | leidtun | A2 | съжалявам • съжаля | būt žēl |
| J190063 | raus | A2 | навън | ārā |
| J352394 | der Fahrplan | A2 | разписание | kustības saraksts |
| J807247 | das Stockwerk | A2 | етаж | stāvs |
| J605097 | montags | A2 | в понеделник | pirmdienās |
| J628525 | die Reinigung | A2 | химическо чистене | ķīmiskā tīrītava |
| J576411 | hoffentlich | A2 | дано | cerams |
| J378361 | wirklich | A2 | фестивал | tiešām |
| J828956 | das Poster | A2 | плакат | plakāts |
| J624784 | schweizerisch | A2 | швейцарски | šveiciešu |
| J797828 | sportlich | A2 | спортен | sportisks |
| J381677 | blöd | A2 | глупав | stulbs |
| J590030 | surfen | A2 | сърфирам | sērfot |
| J198225 | das Rezept | A2 | рецепта | recepte |
| J272877 | auspacken | A2 | разопаковам | izsaiņot |
| J756814 | der Sportplatz | A2 | спортна площадка | sporta laukums |
| J372165 | der Club | A2 | клуб | klubs |
| J160048 | außer | A2 | освен | izņemot |
| J668978 | vorher | A2 | преди това | iepriekš |
| J270431 | diskutieren | A2 | обсъждам • обсъдя | diskutēt |
| J342783 | der Ehepartner | A2 | съпруг | laulātais draugs |
| J995045 | sonntags | A2 | в неделя | svētdienās |
| J157654 | chatten | A2 | чатя | čatot |
| J567202 | das Taschengeld | A2 | джобни пари | kabatas nauda |
| J386270 | Luxemburg | A2 | Люксембург | Luksemburga |
| J708750 | die Nudel | A2 | юфка | nūdele |
| J871784 | der/das Laptop | A2 | лаптоп | klēpjdators |
| J213448 | der Mechaniker | A2 | механик | mehāniķis |
| J969806 | das Produkt | A2 | продукт | produkts |
| J222598 | das Zelt | A2 | палатка | telts |
| J443476 | viermal | A2 | четири пъти | četras reizes |
| J198800 | Europa | A2 | Европа | Eiropa |
| J583902 | das Team | A2 | екип | komanda |
| J443249 | der Luxemburger | A2 | люксембургец | luksemburgietis |
| J570300 | die Geldbörse | A2 | портмоне | maks |
| J989041 | das Zentrum | A2 | център | centrs |
| J187819 | der Zettel | A2 | бележка | zīmīte |
| J465531 | der Umzug | A2 | преместване | pārcelšanās |
| J269389 | das Festival | A2 | фестивал | festivāls |
| J562480 | die Zahl | A2 | число | skaitlis |
| J254990 | beenden | A2 | приключвам • приключа | pabeigt |
| J907829 | online | A2 | онлайн | tiešsaistē |
| J498089 | stressig | A2 | стресиращ | saspringts |
| J579631 | der Angestellter | A2 | служител | darbinieks |
| J944108 | das Konzert | A2 | концерт | koncerts |
| J629194 | nebenan | A2 | в съседство | blakus |
| J976446 | basteln | A2 | майсторя • измайсторя | meistarot |
| J180247 | beantworten | A2 | отговарям на • отговоря на | atbildēt |
| J153335 | zeigen | A2 | показвам • покажа | rādīt |
| J344596 | wenigstens | A2 | поне | vismaz |
| J334996 | österreichisch | A2 | австрийски | austriešu |
| J428931 | der/das Blog | A2 | блог | blogs |
| J857804 | der/das Link | A2 | връзка | saite |
| J506599 | fotografieren | A2 | снимам | fotografēt |
| J514184 | die Baustelle | A2 | строителна площадка | būvlaukums |
| J565061 | fantastisch | A2 | фантастичен | fantastisks |
| J303543 | der Zahn | A2 | зъб | zobs |
| J354022 | buchen | A2 | резервирам | rezervēt |
| J767622 | die Zeitschrift | A2 | списание | žurnāls |
| J712837 | der Fotoapparat | A2 | фотоапарат | fotoaparāts |
| J956132 | der Polizist | A2 | полицай | policists |
| J446792 | romantisch | A2 | романтичен | romantisks |
| J446626 | die Wurst | A2 | наденица | desa |
| J808717 | der Babysitter | A2 | детегледачка | aukle |
| J711616 | die Fundsachen | A2 | намерени вещи | atrastās mantas |
| J600825 | die Süßigkeiten | A2 | сладкиши | saldumi |
| J330169 | der Workshop | A2 | работилница | darbnīca |
| J876601 | die Wolke | A2 | облак | mākonis |
| J194073 | das Wohnzimmer | A2 | всекидневна | dzīvojamā istaba |
| J804748 | wünschen | A2 | пожелавам • пожелая | vēlēt |
| J659049 | als | A2 | като | kā |
| J724203 | ausgehen | A2 | излизам • изляза | iziet (izklaidēties) |
| J324669 | freitags | A2 | в петък | piektdienās |
| J775269 | samstags | A2 | в събота • sestdienās | sestdienās |
| J529393 | preiswert | A2 | евтин | izdevīgs |
| J755647 | die Ausbildung | A2 | образование | izglītība |
| J470982 | der Supermarkt | A2 | супермаркет | lielveikals |
| J726631 | mittwochs | A2 | в сряда | trešdienās |
| J819060 | die Grippe | A2 | грип | gripa |
| J920012 | typisch | A2 | типичен | tipisks |
| J756149 | renovieren | A2 | ремонтирам | remontēt |
| J449348 | kontrollieren | A2 | проверявам • проверя | pārbaudīt |
| J417997 | wünschen | A2 | посакува • посака | vēlēt |
| J606528 | das Radio | A2 | радио | radio |
| J457082 | der Winter | A2 | зима | ziema |
| J208261 | vorn | A2 | отпред | priekšā |
| J416216 | wirklich | A2 | наистина | tiešām |
| J615304 | die Verspätung | A2 | закъснение | kavēšanās |
| J477196 | samstags | A2 | в събота | sestdienās |
| J134632 | das Schlafzimmer | A2 | спалня | guļamistaba |
| J903620 | der Witz | A2 | виц | joks |
| J940450 | super | A2 | супер | lielisks |
| J411534 | die Suppe | A2 | супа | zupa |
| J656305 | die Gabel | A2 | вилица | dakša |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J354350 | die Rückmeldung | B1 | обратна връзка | atgriezeniskā saite |
| J714877 | die Recherche | B1 | проучване | izpēte |
| J648958 | gewöhnt | B1 | свикнал | pieradis |
| J238941 | stilistisch | B1 | стилистичен | stilistisks |
| J843183 | interkulturell | B1 | признавам • призная | starpkultūru |
| J994297 | der Kontinent | B1 | континент | kontinents |
| J991893 | zugänglich | B1 | достъпен | pieejams |
| J954113 | realistisch | B1 | реалистичен | reālistisks |
| J561023 | die Kommunikation | B1 | общуване | saziņa |
| J634384 | der Verbrecher | B1 | престъпник | noziedznieks |
| J680974 | operieren | B1 | оперирам | operēt |
| J665709 | speziell | B1 | специален | īpašs |
| J669696 | der Ukrainer | B1 | украинец | ukrainis |
| J702661 | die Erhöhung | B1 | повишение | paaugstinājums |
| J492522 | der Praktikant | B1 | стажант | praktikants |
| J296724 | der Profisportler | B1 | професионален спортист | profesionāls sportists |
| J489051 | die Konkurrenz | B1 | конкуренция | konkurence |
| J188065 | violett | B1 | виолетов | violets |
| J244309 | der/die Kranke | B1 | болен | slimnieks |
| J633908 | das Tram | B1 | трамвай | tramvajs |
| J728515 | okay | B1 | добре | labi |
| J489607 | die Forschung | B1 | изследване | pētniecība |
| J843930 | die Fantasie | B1 | въображение | fantāzija |
| J777103 | die Überstunde | B1 | извънреден час | virsstunda |
| J977787 | alternativ | B1 | алтернативен | alternatīvs |
| J687100 | die Besprechung | B1 | съвещание | apspriede |
| J751630 | die Forderung | B1 | искане | prasība |
| J429103 | konservativ | B1 | консервативен | konservatīvs |
| J211280 | verliebt | B1 | влюбен | iemīlējies |
| J697525 | das Abonnement | B1 | абонамент | abonements |
| J336022 | die Besprechung | B1 | состанок | apspriede |
| J326417 | die Integration | B1 | интеграция | integrācija |
| J475443 | der Pfleger | B1 | болногледач | kopējs |
| J470847 | der/das Terminal | B1 | терминал | terminālis |
| J649926 | das Trinkgeld | B1 | бакшиш | dzeramnauda |
| J223834 | kaputtmachen | B1 | счупвам • счупя | salauzt |
| J410651 | die Diskothek | B1 | дискотека | diskotēka |
| J583533 | worum | B1 | за какво | par ko |
| J239580 | das Golf | B1 | голф | golfs |
| J587305 | das Tennis | B1 | тенис | teniss |
| J662183 | die Zeile | B1 | абонамент | rinda |
| J228607 | sinnvoll | B1 | смислен | jēgpilns |
| J161662 | der/das Plastik | B1 | пластмаса | plastmasa |
| J725488 | die Sauce | B1 | сос | mērce |
| J252214 | die Therapie | B1 | терапия | terapija |
| J136954 | die Zeugin | B1 | свидетелка | lieciniece |
| J826898 | einschließlich | B1 | включително | ieskaitot |
| J490929 | der Wirt | B1 | кръчмар | krodzinieks |
| J260980 | die Unterhaltung | B1 | разговор | saruna |
| J572517 | tippen | B1 | пиша на клавиатура • напиша на клавиатура | rakstīt (uz tastatūras) |
| J680093 | der Sozialarbeiter | B1 | социален работник | sociālais darbinieks |
| J540895 | feucht | B1 | влажен | mitrs |
| J950108 | voneinander | B1 | един от друг | vienam no otra |
| J139891 | hochladen | B1 | качвам • кача | augšupielādēt |
| J557812 | twittern | B1 | туитвам | tvītot |
| J663030 | abonnieren | B1 | абонирам се | abonēt |
| J734364 | tagsüber | B1 | преку ден | dienā |
| J401720 | feststehen | B1 | решено е | būt noteiktam |
| J245735 | die Reportage | B1 | репортаж | reportāža |
| J413023 | die Reservierung | B1 | резервация | rezervācija |
| J559696 | zumindest | B1 | поне | vismaz |
| J566399 | das Abo | B1 | абонамент | abonements |
| J381006 | hinterher | B1 | след това | pēc tam |
| J474675 | zukünftig | B1 | бъдещ | nākotnes |
| J113532 | der Nationalfeiertag | B1 | национален празник | valsts svētki |
| J133045 | die Qualifikation | B1 | квалификация | kvalifikācija |
| J452162 | das Haustier | B1 | домашен любимец | mājdzīvnieks |
| J476201 | der Unternehmer | B1 | предприемач | uzņēmējs |
| J505229 | die Reklame | B1 | реклама | reklāma |
| J829858 | die Wiederholung | B1 | повторение | atkārtojums |
| J610126 | anschnallen | B1 | закопчавам колана • закопчая колана | piesprādzēties |
| J724222 | der Anrufbeantworter | B1 | телефонен секретар | automātiskais atbildētājs |
| J117950 | die Kindertagesstätte | B1 | детска градина | bērnudārzs |
| J349547 | die Fortsetzung | B1 | продължение | turpinājums |
| J738384 | die Zange | B1 | клещи | knaibles |
| J999333 | die Zutaten | B1 | съставки | sastāvdaļas |
| J702732 | die Milliarde | B1 | милиард | miljards |
| J190895 | Medien | B1 | медии | plašsaziņas līdzekļi |
| J341124 | die Steckdose | B1 | контакт | kontaktligzda |
| J272469 | virtuell | B1 | виртуален | virtuāls |
| J240606 | die Lehrstelle | B1 | място за чирак | mācekļa vieta |
| J912480 | dauernd | B1 | постоянно | nepārtraukti |
| J805234 | die Unterlagen | B1 | документи | dokumenti |
| J725717 | wirken | B1 | действам | iedarboties |
| J879076 | das Steak | B1 | пържола | steiks |
| J115176 | zentral | B1 | централен | centrāls |
| J288173 | die Personalien | B1 | лични данни | personas dati |
| J501395 | die Grafik | B1 | графика | grafika |
| J795968 | der Protest | B1 | протест | protests |
| J594175 | zählen | B1 | броя • преброя | skaitīt |
| J678174 | der Radfahrer | B1 | колоездач | velosipēdists |
| J121994 | der Spot | B1 | рекламен клип | reklāmas klips |
| J385728 | der Steward | B1 | стюард | stjuarts |
| J169223 | anschließen | B1 | свързвам • свържа | pieslēgt |
| J136572 | die Reportage | B1 | репортаж • reportāža | reportāža |
| J222046 | soviel | B1 | доколкото | cik |
| J766618 | rauf | B1 | нагоре | augšā |
| J626849 | die Einzahlung | B1 | вноска | iemaksa |
| J474532 | zerstören | B1 | унищожавам • унищожа | iznīcināt |
| J625349 | der Lerner | B1 | обучаващ се | apguvējs |
| J509798 | die Theorie | B1 | теория | teorija |
| J645856 | die Rufnummer | B1 | телефонен номер | tālruņa numurs |
| J326841 | überprüfen | B1 | проверявам • проверя | pārbaudīt |
| J559821 | der Wohnort | B1 | местожителство | dzīvesvieta |
| J444064 | der Geldautomat | B1 | банкомат | bankomāts |
| J547201 | die Entscheidung | B1 | решение | lēmums |
| J303124 | Reform | B1 | реформа | reforma |
| J478545 | maximal | B1 | максимално | maksimāli |
| J121061 | gleichfalls | B1 | взаимно | tāpat arī jums |
| J563134 | anzeigen | B1 | подавам сигнал • подам сигнал | ziņot (policijai) |
| J768855 | die Jugendherberge | B1 | младежки хостел | jauniešu viesnīca |
| J414244 | das Mountainbike | B1 | планински велосипед | kalnu velosipēds |
| J607850 | vormittags | B1 | сутрин | priekšpusdienā |
| J995687 | national | B1 | национален | nacionāls |
| J151241 | das Erlebnis | B1 | преживяване | piedzīvojums |
| J363433 | der Verlierer | B1 | губещ | zaudētājs |
| J811063 | die Aushilfe | B1 | временен работник | palīgstrādnieks |
| J740142 | die Türkei | B1 | Турция | Turcija |
| J609578 | das Kraftfahrzeug | B1 | моторно превозно средство | mehāniskais transportlīdzeklis |
| J278360 | zuschauen | B1 | гледам | skatīties |
| J316018 | der Kloß | B1 | кнедла | klimpa |
| J794046 | der Swimmingpool | B1 | плувен басейн | peldbaseins |
| J430007 | verpflegen | B1 | храня • нахраня | ēdināt |
| J562865 | tagsüber | B1 | през деня | dienā |
| J669419 | das Studio | B1 | студио | studija |
| J824237 | voraussichtlich | B1 | вероятно | paredzams |
| J927109 | das Studio | B1 | студия | studija |
| J901681 | der Klick | B1 | клик | klikšķis |
| J322062 | Schweiz | B1 | Швейцария | Šveice |
| J894107 | die Biologie | B1 | биология | bioloģija |
| J947759 | das Netzwerk | B1 | мрежа | tīkls |
| J500430 | ausschließen | B1 | изключвам • изключа | izslēgt |
| J531067 | das Erlebnis | B1 | преживяване • piedzīvojums | piedzīvojums |
| J554622 | die Tradition | B1 | традиция | tradīcija |
| J905789 | verschmutzen | B1 | замърсявам • замърся | piesārņot |
| J489170 | der Lift | B1 | асансьор | lifts |
| J786546 | die Vermittlung | B1 | посредничество • starpniecība | starpniecība |
| J583097 | die Mülltonne | B1 | контейнер за боклук | atkritumu konteiners |
| J710915 | die Enttäuschung | B1 | разочарование | vilšanās |
| J478908 | der Minister | B1 | министър | ministrs |
| J340353 | die Badewanne | B1 | вана | vanna |
| J967778 | die Annonce | B1 | обява | sludinājums |
| J826755 | die Akademie | B1 | академия | akadēmija |
| J614905 | die Infektion | B1 | инфекция | infekcija |
| J482771 | die Kneipe | B1 | кръчма | krogs |
| J747416 | vorhin | B1 | преди малко | nupat |
| J192031 | das Mobiltelefon | B1 | мобилен телефон | mobilais tālrunis |
| J884309 | die City | B1 | центъра на града | pilsētas centrs |
| J242776 | anhaben | B1 | нося | būt mugurā |
| J616265 | traditionell | B1 | традиционен | tradicionāls |
| J802416 | die Vollzeit | B1 | пълно работно време | pilna slodze |
| J198508 | hinweisen | B1 | посочвам • посоча | norādīt |
| J342048 | zusagen | B1 | съгласявам се • съглася се | piekrist |
| J774286 | die Präsentation | B1 | презентация | prezentācija |
| J229771 | reduzieren | B1 | намалявам • намаля | samazināt |
| J211320 | pauschal | B1 | общ | kopumā |
| J535669 | der Bikini | B1 | бикини | bikini |
| J946895 | der Notruf | B1 | спешно повикване | ārkārtas izsaukums |
| J947207 | der Gehsteig | B1 | тротоар | ietve |
| J944213 | das Golfspiel | B1 | игра на голф | golfa spēle |
| J438505 | passiv | B1 | пасивен | pasīvs |
| J642401 | der Hausmeister | B1 | домоуправител | apsaimniekotājs |
| J140291 | der Rechner | B1 | компютър | dators |
| J162641 | live | B1 | на живо | tiešraidē |
| J310803 | die Zahlung | B1 | плащане | maksājums |
| J645645 | zahlreich | B1 | многоброен | daudzi |
| J965111 | der Krankenwagen | B1 | линейка | ātrā palīdzība |
| J874462 | die Fitness | B1 | фитнес | fitness |
| J208053 | die Überweisung | B1 | банков превод | pārskaitījums |
| J484917 | garantieren | B1 | гарантирам | garantēt |
| J166840 | der Fachmann | B1 | специалист | speciālists |
| J688060 | die Feuerwehr | B1 | пожарна | ugunsdzēsēji |
| J834661 | zuständig | B1 | отговорен | atbildīgs |
| J447841 | begrenzt | B1 | ограничен | ierobežots |
| J286758 | die Übersetzung | B1 | превод | tulkojums |
| J112759 | bloggen | B1 | пиша блог | rakstīt blogu |
| J188958 | das Hilfsmittel | B1 | помощно средство | palīglīdzeklis |
| J593312 | die Show | B1 | шоу | šovs |
| J590820 | die Überraschung | B1 | изненада | pārsteigums |
| J699693 | schminken | B1 | гримирам се | grimēties |
| J272183 | die Wolle | B1 | вълна | vilna |
| J216743 | die Wissenschaft | B1 | наука | zinātne |
| J605470 | wütend | B1 | ядосан | nikns |
| J505785 | rauf | B1 | наверх | augšā |
| J715477 | der Song | B1 | песен | dziesma |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J279150 | jederzeit | B1 | по всяко време • jebkurā laikā | jebkurā laikā |
| J509508 | das Mineralwasser | B1 | минерална вода | minerālūdens |
| J991962 | die Diskothek | B1 | дискотека • diskotēka | diskotēka |
| J284399 | der Antwortbogen | B1 | лист за отговори | atbilžu lapa |
| J318082 | der Hersteller | B1 | производител | ražotājs |
| J447027 | spazieren | B1 | разхождам се • разходя се | pastaigāties |
| J653120 | das Verkehrszeichen | B1 | пътен знак | ceļa zīme |
| J719132 | der Intensivkurs | B1 | интензивен курс | intensīvais kurss |
| J643721 | fair | B1 | батерия | godīgs |
| J420792 | öfter | B1 | по-често | biežāk |
| J509208 | der Tagesablauf | B1 | дневен режим | dienas kārtība |
| J128113 | der Bundestag | B1 | Бундестаг | Bundestāgs |
| J292862 | der Einbruch | B1 | взлом | ielaušanās |
| J287185 | der Bundeskanzler | B1 | федерален канцлер | federālais kanclers |
| J582806 | die Müllabfuhr | B1 | извозване на боклука | atkritumu izvešana |
| J832788 | die Umfrage | B1 | анкета | aptauja |
| J250290 | fair | B1 | честен | godīgs |
| J129517 | die Metropole | B1 | мегаполис | metropole |
| J971441 | städtisch | B1 | градски | pilsētas |
| J932481 | der Pinguin | B1 | пингвин | pingvīns |
| J423645 | die Wunde | B1 | рана | brūce |
| J859038 | die Distanz | B1 | разстояние | attālums |
| J862648 | theoretisch | B1 | теоретичен | teorētisks |
| J348245 | wahnsinnig | B1 | луд | traks |
| J655452 | die Zeile | B1 | ред | rinda |
| J577477 | der Migrant | B1 | мигрант | migrants |
| J265141 | das Girokonto | B1 | разплащателна сметка | norēķinu konts |
| J523359 | schick | B1 | елегантен | elegants |
| J342963 | der Mieter | B1 | наемател | īrnieks |
| J112423 | die Zweitsprache | B1 | втори език | otrā valoda |
| J847794 | das Buffet | B1 | бюфет | bufete |
| J527299 | tanken | B1 | зареждам гориво • заредя гориво | uzpildīt degvielu |
| J100329 | vergnügt | B1 | весел | jautrs |
| J487295 | neulich | B1 | наскоро | nesen |
| J440563 | installieren | B1 | инсталирам | instalēt |
| J867706 | fällig | B1 | дължим | maksājams |
| J745625 | das Hühnchen | B1 | пиле | cālis |
| J533724 | die Zeichnung | B1 | рисунка | zīmējums |
| J341925 | die Broschüre | B1 | брошура | brošūra |
| J776018 | digital | B1 | цифров | digitāls |
| J951564 | der Killer | B1 | убиец | slepkava |
| J741321 | Daten | B1 | данни | dati |
| J620762 | das Zertifikat | B1 | сертификат | sertifikāts |
| J128373 | der Beleg | B1 | касова бележка | čeks |
| J469103 | das Modul | B1 | модул | modulis |
| J444788 | mittags | B1 | на обяд | pusdienlaikā |
| J933939 | zurechtkommen | B1 | справям се • справя се | tikt galā |
| J697513 | der Einfall | B1 | идея | ideja |
| J143834 | beruflich | B1 | професионален | profesionāls |
| J720157 | das Suchtmittel | B1 | пристрастяващо вещество | atkarību izraisoša viela |
| J645123 | das Dessert | B1 | десерт | deserts |
| J394986 | der Umtausch | B1 | замяна | apmaiņa |
| J203852 | kopieren | B1 | копирам | kopēt |
| J590992 | der Ketschup | B1 | кетчуп | kečups |
| J921051 | die Betriebsrätin | B1 | членка на работническия съвет | uzņēmuma padomes locekle |
| J579716 | ängstlich | B1 | страхлив | bailīgs |
| J910338 | der Wissenschaftler | B1 | учен | zinātnieks |
| J716334 | neulich | B1 | обратна връзка | nesen |
| J251912 | die Bestätigung | B1 | потвърждение | apstiprinājums |
| J149468 | ausschließlich | B1 | изключително | tikai |
| J872417 | wiederholt | B1 | многократно | atkārtoti |
| J972884 | die Terrasse | B1 | мегаполис | terase |
| J262725 | flexibel | B1 | гъвкав | elastīgs |
| J560267 | die Zahnbürste | B1 | четка за зъби | zobu birste |
| J840267 | einzahlen | B1 | внасям • внеса | iemaksāt |
| J774054 | der Architekt | B1 | архитект | arhitekts |
| J534885 | der Elefant | B1 | слон | zilonis |
| J784906 | genauso | B1 | също така | tieši tāpat |
| J792851 | auseinander | B1 | разделени | šķirti |
| J631498 | die Mathe | B1 | математика | matemātika |
| J538696 | abwaschen | B1 | мия чиниите • измия чиниите | mazgāt traukus |
| J285294 | der Laster | B1 | камион | kravas automašīna |
| J164609 | das Sandwich | B1 | сандвич | sviestmaize |
| J739661 | die Migration | B1 | миграция | migrācija |
| J183596 | der Snack | B1 | закуска | uzkoda |
| J743117 | rechtlich | B1 | правен | juridisks |
| J800394 | die Zustimmung | B1 | съгласие | piekrišana |
| J312948 | googeln | B1 | гугълвам | meklēt Google |
| J959034 | die Tastatur | B1 | клавиатура | tastatūra |
| J178581 | die Couch | B1 | диван | dīvāns |
| J936045 | unterschiedlich | B1 | различен | atšķirīgs |
| J480787 | das Lexikon | B1 | енциклопедия | enciklopēdija |
| J876694 | umso | B1 | толкова повече | jo |
| J417025 | die Wanderung | B1 | поход | pārgājiens |
| J836355 | die Ausfahrt | B1 | изход | izbrauktuve |
| J454059 | nirgendwo | B1 | никъде | nekur |
| J697177 | die Trennung | B1 | раздяла | šķiršanās |
| J965820 | Tierpark | B1 | зоологическа градина | zooloģiskais dārzs |
| J859475 | staubsaugen | B1 | чистя с прахосмукачка • изчистя с прахосмукачка | sūkt putekļus |
| J279101 | zelten | B1 | къмпингувам | dzīvot teltī |
| J271979 | der Tourismus | B1 | туризъм | tūrisms |
| J633790 | anerkennen | B1 | признавам • призная | atzīt |
| J674918 | die Methode | B1 | метод | metode |
| J663549 | der Kopierer | B1 | копирна машина | kopētājs |
| J402759 | die Vermittlung | B1 | посредничество | starpniecība |
| J397988 | vorne | B1 | отпред | priekšā |
| J159902 | finanziell | B1 | финансов | finansiāls |
| J634109 | das Lexikon | B1 | престъпник | enciklopēdija |
| J189582 | normalerweise | B1 | обикновено | parasti |
| J618602 | sodass | B1 | така че | tā ka |
| J138117 | nützen | B1 | полезен съм | noderēt |
| J254192 | der Abfalleimer | B1 | кофа за боклук | atkritumu tvertne |
| J160237 | vermissen | B1 | липсва ми | ilgoties |
| J743059 | worüber | B1 | за какво | par ko |
| J314077 | befriedigend | B1 | задоволителен | apmierinošs |
| J409826 | außen | B1 | отвън | ārpusē |
| J707758 | die Teilzeit | B1 | непълно работно време | nepilna slodze |
| J399195 | das Jahrtausend | B1 | хилядолетие | gadu tūkstotis |
| J786631 | der Zeuge | B1 | свидетел | liecinieks |
| J558291 | betreuen | B1 | грижа се за • погрижа се за | aprūpēt |
| J177253 | die Terrasse | B1 | тераса | terase |
| J434541 | das Cola | B1 | кола | kola |
| J971646 | die Schulden | B1 | дългове | parādi |
| J990911 | ankündigen | B1 | обявявам • обявя | paziņot |
| J431495 | der Metzger | B1 | месар | miesnieks |
| J774529 | vorhaben | B1 | възнамерявам | plānot |
| J140195 | das Taschentuch | B1 | носна кърпа | kabatlakats |
| J810377 | der Bundesrat | B1 | Бундесрат | Bundesrāts |
| J750968 | inklusive | B1 | включително | ieskaitot |
| J951879 | wohl | B1 | вероятно | laikam |
| J388533 | beruflich | B1 | профессиональный | profesionāls |
| J542491 | die Anwältin | B1 | адвокатка | advokāte |
| J917717 | spüren | B1 | усещам • усетя | sajust |
| J527745 | der Anbieter | B1 | доставчик | pakalpojumu sniedzējs |
| J473983 | die Übernachtung | B1 | нощувка | nakšņošana |
| J165319 | statistisch | B1 | статистически | statistisks |
| J354556 | hupen | B1 | свиря с клаксона • изсвиря с клаксона | taurēt |
| J849974 | spätestens | B1 | най-късно | vēlākais |
| J688160 | die Überzeugung | B1 | убеждение | pārliecība |
| J478715 | der Bauernhof | B1 | ферма | lauku sēta |
| J108618 | die Software | B1 | софтуер | programmatūra |
| J867183 | die Ausgabe | B1 | издание | izdevums |
| J352483 | taub | B1 | глух | kurls |
| J989263 | farbig | B1 | цветен | krāsains |
| J334228 | aufschreiben | B1 | записвам • запиша | pierakstīt |
| J929038 | der Trend | B1 | тенденция | tendence |
| J704443 | die Plattform | B1 | платформа | platforma |
| J732355 | die Erholung | B1 | почивка | atpūta |
| J433681 | die Veranstaltung | B1 | събитие | pasākums |
| J102226 | das Müsli | B1 | мюсли | musli |
| J514658 | der Transport | B1 | транспорт | transports |
| J428180 | der Betreuer | B1 | настойник | aprūpētājs |
| J522331 | konsumieren | B1 | консумирам | patērēt |
| J293619 | ausreichend | B1 | достатъчен | pietiekams |
| J724444 | der/die Studierende | B1 | студент | students |
| J696614 | die Mahnung | B1 | напомнително писмо | atgādinājums (par parādu) |
| J898107 | der Kunststoff | B1 | пластмаса | plastmasa |
| J987964 | der Akku | B1 | батерия | akumulators |
| J678101 | ansprechen | B1 | заговарям • заговоря | uzrunāt |
| J466814 | strafbar | B1 | наказуем | sodāms |
| J598411 | die Begründung | B1 | обосновка | pamatojums |
| J779349 | der Rabatt | B1 | отстъпка | atlaide |
| J626013 | zugehen | B1 | случва се | notikt |
| J160555 | die Wirkung | B1 | въздействие | iedarbība |
| J232696 | präsentieren | B1 | представям • представя | prezentēt |
| J988591 | der Ingenieur | B1 | инженер | inženieris |
| J312871 | unheimlich | B1 | зловещ | baismīgs |
| J697267 | aufschreiben | B1 | продължение | pierakstīt |
| J819663 | jeweils | B1 | всеки път | katrreiz |
| J891740 | die Unterstützung | B1 | подкрепа | atbalsts |
| J780006 | die Berufsschule | B1 | професионално училище | arodskola |
| J845868 | Wunder | B1 | чудо | brīnums |
| J178777 | zusätzlich | B1 | допълнителен | papildu |
| J844146 | irgendwann | B1 | някой ден | kādreiz |
| J357149 | ausfallen | B1 | отпадам • отпадна | nenotikt |
| J455202 | abheben | B1 | тегля • изтегля | izņemt (naudu) |
| J626832 | konservativ | B1 | конзервативен | konservatīvs |
| J466380 | die Entlassung | B1 | уволнение | atlaišana |
| J439110 | die Betreuung | B1 | грижа | aprūpe |
| J681616 | das Amt | B1 | служба | iestāde |
| J634295 | der/die Tote | B1 | мъртвец | mirušais |
| J257506 | ausrichten | B1 | предавам • предам | nodot (ziņu) |
| J767155 | die Gitarre | B1 | китара | ģitāra |
| J482490 | die Fachfrau | B1 | специалистка | speciāliste |
| J988363 | die Uniform | B1 | униформа | uniforma |
| J917308 | der Friede | B1 | мир | miers |
| J939705 | aufwachen | B1 | събуждам се • събудя се | pamosties |
| J358743 | die Versichertenkarte | B1 | здравноосигурителна карта | apdrošināšanas karte |
| J340152 | cool | B1 | страхотен | forši |
| J494228 | ungewöhnlich | B1 | необичаен | neparasts |
| J378056 | salzig | B1 | солен | sāļš |
| J320565 | chic | B1 | шик | elegants |
| J686553 | die Struktur | B1 | структура | struktūra |
| J692030 | geschieden | B1 | разведен | šķīries |
| J460675 | sämtliche | B1 | всички | visi |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J901281 | lila | B1 | лилав | violets |
| J490183 | der Faktor | B1 | фактор | faktors |
| J157757 | viertens | B1 | четвърто | ceturtkārt |
| J445335 | der Manager | B1 | мениджър | menedžeris |
| J665313 | runterwerfen | B1 | хвърлям надолу • хвърля надолу | nomest lejā |
| J531624 | Reform | B1 | гледам | reforma |
| J742599 | die Wirtschaft | B1 | стопанство | saimniecība |
| J201041 | der Anspruch | B1 | право | prasība |
| J197630 | die Klassenarbeit | B1 | класна работа | kontroldarbs |
| J921124 | ernsthaft | B1 | сериозен | nopietns |
| J538604 | das Waschmittel | B1 | перилен препарат | mazgāšanas līdzeklis |
| J603378 | die Technologie | B1 | технология | tehnoloģija |
| J171347 | anschaffen | B1 | купувам • купя | iegādāties |
| J890834 | interkulturell | B1 | междукултурен | starpkultūru |
| J691352 | der Strafzettel | B1 | фиш | soda kvīts |
| J218351 | die Mittelschule | B1 | средно училище | vidusskola |
| J227139 | die Fußgängerzone | B1 | пешеходна зона | gājēju zona |
| J192387 | das Kennzeichen | B1 | регистрационен номер | numura zīme |
| J562736 | das Forum | B1 | форум | forums |
| J396909 | abbiegen | B1 | завивам • завия | nogriezties |
| J691574 | der Alltag | B1 | всекидневие | ikdiena |
| J677384 | die Bedienungsanleitung | B1 | ръководство за употреба | lietošanas instrukcija |
| J542351 | das Alphabet | B1 | азбука | alfabēts |
| J311727 | ausdrucken | B1 | разпечатвам • разпечатам | izdrukāt |
| J844070 | ukrainisch | B1 | украински | ukraiņu |
| J890514 | die Förderung | B1 | подкрепа | atbalsts |
| J432607 | genehmigen | B1 | одобрявам • одобря | atļaut |
| J142408 | ausreichen | B1 | стигам • стигна | pietikt |
| J914216 | die Halbpension | B1 | полупансион | pusiepansija |
| J202510 | betrunken | B1 | пиян | piedzēries |
| J980973 | der Ausdruck | B1 | израз | izteiciens |
| J596578 | minimal | B1 | минимален | minimāls |
| J959156 | zuordnen | B1 | съпоставям • съпоставя | piekārtot |
| J199054 | begeistert | B1 | въодушевен | sajūsmināts |
| J903573 | die Mobilität | B1 | мобилност | mobilitāte |
| J224740 | die Verabredung | B1 | среща | tikšanās |
| J417983 | waagerecht | B1 | хоризонтален | horizontāls |
| J953053 | korrigieren | B1 | поправям • поправя | labot |
| J379108 | die Zahncreme | B1 | паста за зъби | zobu pasta |
| J827531 | der Umweltschutz | B1 | опазване на околната среда | vides aizsardzība |
| J508978 | Ostsee | B1 | Балтийско море | Baltijas jūra |
| J755671 | der Azubi | B1 | чирак | māceklis |
| J693375 | absolut | B1 | абсолютно | absolūti |
| J738285 | entsorgen | B1 | изхвърлям • изхвърля | utilizēt |
| J406942 | der Knödel | B1 | кнедла | klimpa |
| J424768 | dekorieren | B1 | украсявам • украся | dekorēt |
| J781777 | siezen | B1 | говоря на „Вие“ | uzrunāt ar „Sie” |
| J679111 | beantragen | B1 | кандидатствам за | pieprasīt |
| J787018 | türkisch | B1 | турски | turku |
| J881005 | mailen | B1 | пиша имейл • напиша имейл | sūtīt e-pastu |
| J549552 | regional | B1 | регионален | reģionāls |
| J322156 | die Planung | B1 | планиране | plānošana |
| J637452 | das Smartphone | B1 | смартфон | viedtālrunis |
| J142346 | die DVD | B1 | DVD | DVD |
| J969300 | cool | B1 | кул | forši |
| J469820 | selber | B1 | сам | pats |
| J695158 | die Vermietung | B1 | отдаване под наем | izīrēšana |
| J617212 | ausländisch | B1 | чуждестранен | ārzemju |
| J510318 | Ukraine | B1 | Украйна | Ukraina |
| J786014 | abwärts | B1 | надолу | lejup |
| J769806 | die Realität | B1 | реалност | realitāte |
| J520807 | maximal | B1 | максимально | maksimāli |
| J536878 | die Ausnahme | B1 | изключение | izņēmums |
| J965706 | das Souvenir | B1 | сувенир | suvenīrs |
| J717526 | das Zeichen | B1 | знак | zīme |
| J790448 | der Moderator | B1 | водещ | vadītājs (raidījuma) |
| J843191 | das Wörterbuch | B1 | речник | vārdnīca |
| J987999 | die Statistik | B1 | статистика | statistika |
| J357295 | kritisch | B1 | критичен | kritisks |
| J709293 | gucken | B1 | гледам • погледна | skatīties |
| J662080 | die Arbeitsstelle | B1 | работно място | darbavieta |
| J462464 | der Bundespräsident | B1 | федерален президент | federālais prezidents |
| J338004 | abmachen | B1 | уговарям • уговоря | vienoties |
| J500633 | der Zeitpunkt | B1 | момент | brīdis |
| J804755 | jederzeit | B1 | по всяко време | jebkurā laikā |
| J781923 | der Übersetzer | B1 | преводач | tulkotājs |
| J553711 | der Bürgermeister | B1 | кмет | mērs |
| J608142 | die Fortbildung | B1 | квалификация | kvalifikācijas celšana |
| J911365 | der Wohnsitz | B1 | постоянен адрес | dzīvesvieta (deklarētā) |
| J880868 | das Prost | B1 | наздраве | prieka! |
| J989873 | die Uniform | B1 | униформа • uniforma | uniforma |
| J392532 | der Einbrecher | B1 | крадец | kramplauzis |
| J152019 | das Verständnis | B1 | разбиране | sapratne |
| J377788 | der Profi | B1 | професионалист | profesionālis |
| J738204 | die Nachhilfe | B1 | частни уроци | privātstundas |
| J457741 | der Schreck | B1 | уплаха | izbīlis |
| J720624 | der Respekt | B1 | уважение | cieņa |
| J684005 | erkältet | B1 | настинал | saaukstējies |
| J435443 | der Kursleiter | B1 | ръководител на курса | kursa vadītājs |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J864708 | klarmachen | B2 | изяснявам • изясня | izskaidrot |
| J158579 | identisch | B2 | идентичный | identisks |
| J996881 | die Zelle | B2 | килия | kamera |
| J506488 | rauskriegen | B2 | изкопчвам • изкопча | izdibināt |
| J219395 | der Trip | B2 | пътуване | brauciens |
| J647892 | russisch | B2 | стратегия | krievu |
| J153878 | reinlegen | B2 | измамвам • измамя | piemānīt |
| J511978 | der Knecht | B2 | ратай | kalps |
| J384402 | eiskalt | B2 | леденостуден | ledusauksts |
| J877809 | das Schwert | B2 | меч | zobens |
| J867703 | hinkriegen | B2 | успявам • успея | padarīt |
| J506448 | wiehern | B2 | цвиля | zviegt |
| J872779 | bunkern | B2 | ван | uzkrāt |
| J301569 | der Liebhaber | B2 | любовник | mīlētājs |
| J397520 | das Casino | B2 | казино | kazino |
| J793527 | die Zeremonie | B2 | церемония | ceremonija |
| J847644 | der Psychiater | B2 | психиатър | psihiatrs |
| J822298 | verschaffen | B2 | осигурявам • осигуря | sagādāt |
| J379145 | die Zauberei | B2 | магьосничество | burvestība |
| J212886 | anstarren | B2 | зяпам • зяпна | blenzt |
| J498403 | die Karre | B2 | таратайка | vecs auto |
| J196021 | hilfreich | B2 | полезен | noderīgs |
| J987963 | die Witwe | B2 | вдовица | atraitne |
| J571996 | der Flieger | B2 | самолет | lidmašīna |
| J755480 | physisch | B2 | физически | fizisks |
| J277383 | das Quartier | B2 | квартира | mītne |
| J778456 | der/das Tattoo | B2 | самолет | tetovējums |
| J987413 | der Japaner | B2 | японец | japānis |
| J391782 | ansetzen | B2 | насрочвам • насроча | noteikt (laiku) |
| J315999 | der/das Safe | B2 | сейф | seifs |
| J108331 | der/das Level | B2 | ниво | līmenis |
| J943801 | krass | B2 | яко | krass |
| J295212 | die Nachbarschaft | B2 | съседство | apkaime |
| J776799 | erstaunlich | B2 | неверојатен | pārsteidzošs |
| J581020 | nirgendwohin | B2 | наникъде | nekur |
| J508545 | schwindlig | B2 | замаян | reibonīgs |
| J274322 | elektronisch | B2 | електронен | elektronisks |
| J412574 | der Zaun | B2 | ограда | žogs |
| J549121 | das Gebiss | B2 | зъби | zobi |
| J379390 | reinlassen | B2 | пускам вътре • пусна вътре | ielaist |
| J546937 | der Araber | B2 | арабин | arābs |
| J513532 | ausliefern | B2 | предавам • предам | izdot |
| J327198 | umlegen | B2 | премествам • преместя | nolikt (citādi) |
| J391359 | futtern | B2 | плюскам | ēst (sarunvalodā) |
| J509197 | bedauerlich | B2 | прискърбен | nožēlojams |
| J414698 | erstmal | B2 | първо | vispirms |
| J178505 | der Bursche | B2 | момък | puisis |
| J115255 | der Impuls | B2 | импулс | impulss |
| J894497 | hurra | B2 | ура | urā |
| J978340 | die Crew | B2 | екипаж | apkalpe |
| J457438 | dastehen | B2 | стоя там | stāvēt |
| J182811 | einfangen | B2 | хващам • хвана | noķert |
| J155906 | der Nachtisch | B2 | намесвам се • намеся се | deserts |
| J657225 | griechisch | B2 | гръцки | grieķu |
| J783014 | mitbekommen | B2 | забелязвам • забележа | uztvert |
| J924813 | der Schuft | B2 | негодник | nelietis |
| J935786 | vorerst | B2 | засега | pagaidām |
| J437514 | der Whisky | B2 | уиски | viskijs |
| J897195 | die Strategie | B2 | стратегия | stratēģija |
| J513295 | schnappen | B2 | грабвам • грабна | sagrābt |
| J184979 | anstatt | B2 | вместо | tā vietā |
| J103830 | der Pudel | B2 | пудел | pūdelis |
| J894309 | stellvertretend | B2 | заместник | vietnieka |
| J430677 | vorfahren | B2 | спирам пред • спра пред | piebraukt |
| J449297 | lausig | B2 | жалък | nožēlojams |
| J606989 | der Zwerg | B2 | джудже | rūķis |
| J321948 | das Experiment | B2 | експеримент | eksperiments |
| J203580 | aktivieren | B2 | активирам | aktivizēt |
| J413803 | katholisch | B2 | католически | katolisks |
| J805096 | selbe | B2 | същият | tas pats |
| J126869 | egoistisch | B2 | егоистичен | egoistisks |
| J740563 | logisch | B2 | логичен | loģisks |
| J466060 | zusammenbrechen | B2 | рухвам • рухна | sabrukt |
| J417263 | dran | B2 | на ред | klāt |
| J671468 | der Roboter | B2 | робот | robots |
| J837708 | kichern | B2 | кикотя се • изкикотя се • ķiķināt | ķiķināt |
| J521519 | der Prophet | B2 | пророк | pravietis |
| J445976 | ermorden | B2 | убивам • убия | noslepkavot |
| J608865 | der Informant | B2 | информатор | informators |
| J887132 | reingehen | B2 | влизам • вляза | ieiet iekšā |
| J733555 | der Status | B2 | статус | statuss |
| J284409 | der Boss | B2 | шеф • boss | boss |
| J676430 | hoffnungslos | B2 | безнадежен | bezcerīgs |
| J773269 | der Therapeut | B2 | терапевт | terapeits |
| J275121 | vorgeben | B2 | преструвам се • престоря се | izlikties |
| J332974 | der Gouverneur | B2 | губернатор | gubernators |
| J557638 | widerstehen | B2 | устоявам • устоя | pretoties |
| J404336 | schmuggeln | B2 | внасям контрабандно • внеса контрабандно | kontrabandēt |
| J170925 | voreilig | B2 | прибързан | pārsteidzīgs |
| J797998 | das Ego | B2 | его | ego |
| J242280 | die Kreatur | B2 | създание | radījums |
| J498748 | angucken | B2 | разглеждам • разгледам | apskatīt |
| J502311 | der Altar | B2 | блъфирам | altāris |
| J138604 | der Herrscher | B2 | владетел | valdnieks |
| J295595 | der Abschaum | B2 | измет | padibenes |
| J321392 | beeindruckt | B2 | впечатлен | iespaidots |
| J179119 | der Anblick | B2 | гледка | skats |
| J727205 | der Prinz | B2 | принц | princis |
| J103156 | der Admiral | B2 | адмирал | admirālis |
| J175874 | rammen | B2 | блъскам • блъсна | ietriekties |
| J814187 | hierhin | B2 | тук | šurp |
| J976243 | schiefgehen | B2 | провалям се • проваля се | neizdoties |
| J373528 | bewusstlos | B2 | в безсъзнание | bezsamaņā |
| J890676 | lutschen | B2 | смуча | sūkāt |
| J202331 | die Sicht | B2 | видимост | redzamība |
| J564490 | die Perle | B2 | перла | pērle |
| J654531 | die Suite | B2 | апартамент | luksusnumurs |
| J350917 | involvieren | B2 | въвличам • въвлека | iesaistīt |
| J300475 | der Donut | B2 | поничка | virtulis |
| J686949 | italienisch | B2 | италиански | itāļu |
| J731689 | das Meeting | B2 | среща | sanāksme |
| J364218 | basieren | B2 | основавам се | balstīties |
| J808105 | der Thron | B2 | трон | tronis |
| J162551 | die Story | B2 | история | stāsts |
| J676859 | das Tagebuch | B2 | дневник • dienasgrāmata | dienasgrāmata |
| J898012 | das Autogramm | B2 | автограф | autogrāfs |
| J746907 | bluffen | B2 | блъфирам | blefot |
| J729016 | hiermit | B2 | с настоящото | ar šo |
| J840548 | weiterhin | B2 | все още | arī turpmāk |
| J315598 | zart | B2 | нежен | maigs |
| J231384 | ergehen | B2 | справям се | klāties |
| J169322 | pennen | B2 | спя | gulēt (sarunvalodā) |
| J474490 | vermasseln | B2 | провалям • проваля | sabojāt |
| J352735 | die Trompete | B2 | тромпет | trompete |
| J937594 | woanders | B2 | другаде | kaut kur citur |
| J151744 | die Patrouille | B2 | патрул | patruļa |
| J147396 | der Altar | B2 | олтар | altāris |
| J876757 | charmant | B2 | очарователен | burvīgs |
| J814840 | reinkommen | B2 | влизам • вляза | ienākt |
| J424480 | primitiv | B2 | примитивен | primitīvs |
| J680422 | weitergehen | B2 | продължавам • продължа | iet tālāk |
| J508397 | ausprobieren | B2 | изпробвам | izmēģināt |
| J156830 | das Finale | B2 | сътруднича | fināls |
| J806342 | der Herzinfarkt | B2 | инфаркт | infarkts |
| J154905 | kreischen | B2 | пищя • изпищя | spiegt |
| J375374 | heulen | B2 | рева • изрева | raudāt |
| J940468 | der Baron | B2 | барон | barons |
| J469198 | entgehen | B2 | убягвам • убегна | izvairīties |
| J905922 | beeindruckend | B2 | впечатляващ | iespaidīgs |
| J399681 | herausfinden | B2 | разбирам • разбера | noskaidrot |
| J347664 | dramatisch | B2 | драматичен | dramatisks |
| J507936 | der Jude | B2 | евреин | ebrejs |
| J766055 | das Dynamit | B2 | динамит | dinamīts |
| J899344 | aufbewahren | B2 | съхранявам • съхраня | glabāt |
| J433657 | ihretwegen | B2 | заради нея | viņas dēļ |
| J900853 | reinziehen | B2 | вкарвам • вкарам | ievilkt |
| J856265 | der Flecken | B2 | петно | traips |
| J882987 | programmieren | B2 | програмирам | programmēt |
| J224831 | die Rakete | B2 | ракета | raķete |
| J328797 | die Option | B2 | опция | iespēja |
| J893007 | hochgehen | B2 | експлодирам | uzsprāgt |
| J205609 | der Albtraum | B2 | кошмар | murgs |
| J721032 | evakuieren | B2 | евакуирам | evakuēt |
| J874112 | aufsuchen | B2 | посещавам • посетя | apmeklēt |
| J845696 | plagen | B2 | измъчвам • измъча | mocīt |
| J899027 | der Kommunist | B2 | комунист | komunists |
| J462446 | ducken | B2 | навеждам се • наведа се | pieliekties |
| J682539 | der Abgeordneter | B2 | депутат | deputāts |
| J615441 | das Angesicht | B2 | лице | seja |
| J125629 | die Bestie | B2 | звяр | zvērs |
| J220500 | die Sirene | B2 | сирена | sirēna |
| J355945 | das Set | B2 | комплект | komplekts |
| J496200 | die Konzentration | B2 | концентрация | koncentrēšanās |
| J756194 | schnattern | B2 | бърборя | pļāpāt |
| J275912 | das Halloween | B2 | Хелоуин | Helovīns |
| J766402 | anvertrauen | B2 | доверявам • доверя | uzticēt |
| J306840 | leidenschaftlich | B2 | страстен | kaislīgs |
| J167737 | die Unschuld | B2 | невинност | nevainība |
| J464345 | drunter | B2 | отдолу | apakšā |
| J846584 | aufdecken | B2 | разкривам • разкрия | atklāt |
| J317002 | die Mission | B2 | мисия | misija |
| J787899 | adoptieren | B2 | осиновявам • осиновя | adoptēt |
| J547073 | zerbrechen | B2 | счупвам се • счупя се | saplīst |
| J531685 | der Premierminister | B2 | министър-председател | premjerministrs |
| J410486 | die Uhrzeit | B2 | час | pulksteņa laiks |
| J380998 | die Heiligkeit | B2 | святост | svētums |
| J624445 | die Zivilisation | B2 | цивилизация | civilizācija |
| J812281 | das Motiv | B2 | мотив | motīvs |
| J716269 | der Diener | B2 | слуга | kalps |
| J857135 | der Highway | B2 | магистрала | šoseja |
| J988612 | der Raub | B2 | грабеж | laupīšana |
| J586087 | verbannen | B2 | прогонвам • прогоня | izraidīt |
| J442799 | wonach | B2 | за какво | pēc kā |
| J761068 | pusten | B2 | духам • духна | pūst |
| J660811 | die Formel | B2 | формула | formula |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J837138 | ausnutzen | B2 | използвам | izmantot |
| J144467 | der Astronaut | B2 | астронавт | astronauts |
| J333996 | der Eindringling | B2 | натрапник | iebrucējs |
| J537261 | der Look | B2 | визия | izskats |
| J978084 | besoffen | B2 | пиян | piedzēries |
| J296053 | wimmern | B2 | хленча | vaidēt |
| J199911 | der Zwang | B2 | принуда | piespiešana |
| J302182 | aufteilen | B2 | разделям • разделя | sadalīt |
| J947361 | herumlaufen | B2 | разхождам се | staigāt apkārt |
| J257907 | der Bandit | B2 | бандит | bandīts |
| J800444 | das Zeug | B2 | неща | lietas |
| J260522 | aufgrund | B2 | поради | sakarā ar |
| J245421 | jedermann | B2 | всеки | ikviens |
| J491088 | britisch | B2 | британски | britu |
| J799509 | die Zigarre | B2 | пура | cigārs |
| J176026 | die Prinzessin | B2 | принцеса | princese |
| J237042 | hinlegen | B2 | слагам • сложа | nolikt |
| J740799 | der Charme | B2 | чар | šarms |
| J874367 | der Tower | B2 | контролна кула | vadības tornis |
| J562757 | das Profil | B2 | профил | profils |
| J885909 | der Kardinal | B2 | кардинал | kardināls |
| J496977 | stattdessen | B2 | вместо това | tā vietā |
| J705385 | der Alkoholiker | B2 | алкохолик | alkoholiķis |
| J759843 | bestens | B2 | отлично | vislabāk |
| J638072 | hierbei | B2 | при това | pie tam |
| J873514 | rausgehen | B2 | излизам • изляза | iziet ārā |
| J347901 | erstechen | B2 | намушквам • намушкам | nodurt |
| J585280 | reichlich | B2 | обилен | bagātīgs |
| J386754 | rausholen | B2 | изваждам • извадя | izvilkt ārā |
| J970971 | enorm | B2 | огромен | milzīgs |
| J543267 | hinkriegen | B2 | успева • успее | padarīt |
| J318168 | verschonen | B2 | пощадявам • пощадя | saudzēt |
| J877649 | der Kram | B2 | вехтории | krāmi |
| J905966 | die Einsamkeit | B2 | самота | vientulība |
| J661987 | wund | B2 | разранен | ievainots |
| J657690 | scannen | B2 | сканирам | skenēt |
| J206461 | auftreiben | B2 | намирам • намеря | sadabūt |
| J561635 | der Pool | B2 | басейн | baseins |
| J932097 | das Kompliment | B2 | комплимент | kompliments |
| J337026 | das Ross | B2 | кон | zirgs |
| J838418 | ausleihen | B2 | заемам • заема | aizņemties |
| J663474 | mittlerweile | B2 | междувременно | pa to laiku |
| J377995 | der Schurke | B2 | злодей | nelietis |
| J600783 | rauslassen | B2 | пускам навън • пусна навън | izlaist ārā |
| J128541 | umbringen | B2 | убивам • убия | nogalināt |
| J868387 | rumlaufen | B2 | мотая се | staigāt apkārt |
| J512850 | verloren | B2 | изгубен | pazudis |
| J197914 | entfernt | B2 | отдалечен | attāls |
| J965885 | der/das Shuttle | B2 | совалка | maršruta transports |
| J631066 | runterkommen | B2 | слизам • сляза | nokāpt lejā |
| J674076 | mexikanisch | B2 | мексикански | meksikāņu |
| J333174 | der Knall | B2 | трясък | blīkšķis |
| J680268 | die Predigt | B2 | проповед | sprediķis |
| J387486 | der Verlass | B2 | надеждност | paļaušanās |
| J546272 | die Kutsche | B2 | карета | kariete |
| J648377 | die Drohne | B2 | дрон | drons |
| J210659 | zuliebe | B2 | заради | kāda labad |
| J593305 | ausrasten | B2 | побеснявам • побеснея | zaudēt savaldību |
| J354686 | einbringen | B2 | донасям • донеса | ienest |
| J292103 | ausdenken | B2 | измислям • измисля | izdomāt |
| J456547 | tragisch | B2 | трагичен | traģisks |
| J344007 | der Bock | B2 | козел | āzis |
| J664946 | wiederhaben | B2 | получавам обратно • получа обратно | dabūt atpakaļ |
| J334955 | das Outfit | B2 | тоалет | tērps |
| J161195 | weitergeben | B2 | предавам • предам | nodot tālāk |
| J791183 | loslegen | B2 | започвам • започна | ķerties klāt |
| J527387 | vereinen | B2 | обединявам • обединя | apvienot |
| J109221 | offensichtlich | B2 | очевидно | acīmredzami |
| J641777 | runter | B2 | надолу | lejā |
| J924819 | wovon | B2 | от какво | no kā |
| J957252 | beschneiden | B2 | подрязвам • подрежа | apgriezt |
| J769507 | weitermachen | B2 | продължавам • продължа | turpināt |
| J432397 | die Wurzel | B2 | корен | sakne |
| J990049 | der Yankee | B2 | янки | jenkijs |
| J277579 | das Finale | B2 | финал | fināls |
| J133564 | eingreifen | B2 | намесвам се • намеся се | iejaukties |
| J652632 | erstatten | B2 | възстановявам • възстановя | atlīdzināt |
| J904392 | der Brite | B2 | британец | brits |
| J364258 | der Terrorist | B2 | терорист | terorists |
| J953597 | auffliegen | B2 | разкривам се • разкрия се | tikt atklātam |
| J744828 | nervig | B2 | дразнещ | kaitinošs |
| J202937 | beichten | B2 | изповядвам се • изповядам се | izsūdzēt grēkus |
| J989954 | der Kurier | B2 | куриер | kurjers |
| J260904 | die Pest | B2 | чума | mēris |
| J863927 | biologisch | B2 | биологичен | bioloģisks |
| J393438 | der Kommandant | B2 | командир | komandieris |
| J984914 | fertigmachen | B2 | довършвам • довърша | pabeigt |
| J201464 | pinkeln | B2 | пикая | čurāt |
| J814076 | die Villa | B2 | вила | villa |
| J362615 | zuschlagen | B2 | удрям • ударя | iesist |
| J232826 | der Priester | B2 | свещеник | priesteris |
| J366892 | klauen | B2 | крада • открадна | zagt |
| J407071 | wovor | B2 | от какво | no kā |
| J976591 | apropos | B2 | впрочем | starp citu |
| J774794 | das Medium | B2 | медиум | medijs |
| J923047 | die Medaille | B2 | медал | medaļa |
| J209078 | der/das Tattoo | B2 | татуировка | tetovējums |
| J110245 | die Version | B2 | версия | versija |
| J517055 | registrieren | B2 | регистрирам | reģistrēt |
| J159961 | der Ausbruch | B2 | бягство | izlaušanās |
| J455993 | der Hintern | B2 | задник | dibens |
| J618653 | die Funktion | B2 | функция | funkcija |
| J833178 | der Anhang | B2 | приложение | pielikums |
| J572215 | das Attentat | B2 | атентат | atentāts |
| J225057 | himmlisch | B2 | небесен | debešķīgs |
| J253209 | piepen | B2 | пиукам | pīkstēt |
| J452407 | drauf | B2 | отгоре | virsū |
| J200491 | weswegen | B2 | защо | kāpēc |
| J255066 | der Master | B2 | магистратура | maģistra grāds |
| J165254 | das Argument | B2 | аргумент | arguments |
| J774665 | der Sultan | B2 | султан | sultāns |
| J687427 | riskant | B2 | рискован | riskants |
| J216758 | obdachlos | B2 | бездомен | bezpajumtnieks |
| J470144 | ausstehen | B2 | понасям • понеса | ciest |
| J404550 | der Mandant | B2 | клиент | klients (advokāta) |
| J156312 | irgendjemand | B2 | някой | kāds |
| J760205 | das Privileg | B2 | привилегия | privilēģija |
| J186767 | die Korrektur | B2 | корекция | labojums |
| J819288 | simpel | B2 | прост | vienkāršs |
| J837430 | verflucht | B2 | проклет | nolādēts |
| J261240 | der Scherz | B2 | шега | joks |
| J718717 | irgendetwas | B2 | нещо | kaut kas |
| J555340 | vorgehen | B2 | действам | rīkoties |
| J565458 | widerfahren | B2 | сполетявам | notikt (ar kādu) |
| J772113 | anheuern | B2 | наемам • наема | nolīgt |
| J976767 | hinfahren | B2 | отивам там • отида там | aizbraukt turp |
| J905782 | die Melodie | B2 | мелодия | melodija |
| J717105 | der Papa | B2 | татко | tētis |
| J390923 | der Chauffeur | B2 | шофьор | šoferis |
| J384606 | die Ausschau | B2 | оглеждане | raudzīšanās |
| J662405 | die Reichweite | B2 | обхват | sniedzamība |
| J515894 | der Junior | B2 | младши | juniors |
| J567481 | flirten | B2 | флиртувам | flirtēt |
| J848717 | der Fluch | B2 | проклятие | lāsts |
| J375923 | der Vetter | B2 | братовчед | brālēns |
| J475791 | vorsprechen | B2 | явявам се на прослушване | noklausīties (aktierim) |
| J833793 | durchsuchen | B2 | претърсвам • претърся | pārmeklēt |
| J317713 | quitt | B2 | квит | kvit |
| J203039 | der Boss | B2 | шеф | boss |
| J888789 | vorbeischauen | B2 | отбивам се • отбия се | ienākt ciemos |
| J507797 | klassisch | B2 | класически | klasisks |
| J444867 | klammern | B2 | вкопчвам се • вкопча се | pieķerties |
| J425051 | der Zauber | B2 | магия | burvība |
| J211343 | der Assistent | B2 | асистент | asistents |
| J385983 | der Krieger | B2 | воин | karotājs |
| J774182 | dreckig | B2 | мръсен | netīrs |
| J708769 | das Nickerchen | B2 | дрямка | snauda |
| J983548 | der Dollar | B2 | долар | dolārs |
| J709357 | der Gewinner | B2 | победител | uzvarētājs |
| J392214 | exzellent | B2 | отличен | izcils |
| J498214 | der Engel | B2 | ангел | eņģelis |
| J505353 | geheimnisvoll | B2 | барон | noslēpumains |
| J618405 | offenbaren | B2 | разкривам • разкрия | atklāt |
| J254693 | aufbringen | B2 | набавям • набавя | sagādāt |
| J350123 | der Amerikaner | B2 | американец | amerikānis |
| J407403 | das Exemplar | B2 | екземпляр | eksemplārs |
| J174237 | die Liga | B2 | лига | līga |
| J110342 | erschaffen | B2 | създавам | radīt |
| J720806 | vornehm | B2 | изискан | cēls |
| J272114 | fernhalten | B2 | държа далеч | turēt pa gabalu |
| J128948 | erstaunlich | B2 | удивителен | pārsteidzošs |
| J996917 | die Dimension | B2 | измерение | dimensija |
| J161249 | dahinter | B2 | зад това • aiz tā | aiz tā |
| J934422 | der Kumpel | B2 | приятел | draugs |
| J587207 | amerikanisch | B2 | американски | amerikāņu |
| J607450 | vertreiben | B2 | прогонвам • прогоня | padzīt |
| J517722 | der Teufel | B2 | дявол | velns |
| J490857 | flippen | B2 | хвърлям монета • хвърля монета | uzsist (monētu) |
| J270702 | die Enge | B2 | теснота | šaurība |
| J654493 | der Aufstand | B2 | въстание | sacelšanās |
| J954264 | der Jet | B2 | реактивен самолет | reaktīvā lidmašīna |
| J111786 | die Fee | B2 | фея | feja |
| J791425 | der Zauberer | B2 | магьосник | burvis |
| J575256 | der Spion | B2 | шпионин | spiegs |
| J105444 | kommunizieren | B2 | общувам | sazināties |
| J137965 | zukommen | B2 | приближавам се • приближа се | tuvoties |
| J300377 | sichergehen | B2 | уверявам се • уверя се | pārliecināties |
| J873113 | der Senator | B2 | сенатор | senators |
| J653311 | der Single | B2 | необвързан | neprecēts cilvēks |
| J248167 | West | B2 | запад | rietumi |
| J537204 | mitfahren | B2 | пътувам с | braukt līdzi |
| J143303 | das Anwesen | B2 | имение | muiža |
| J704291 | medizinisch | B2 | медицински | medicīnisks |
| J908139 | verdorben | B2 | развален | sabojāts |
| J218563 | wegtreten | B2 | разотивам се • разотида се | atkāpties |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J642864 | aushalten | B2 | издържам • издържа | izturēt |
| J655151 | der Clown | B2 | клоун | klauns |
| J106686 | vorbeikommen | B2 | отбивам се • отбия се | iegriezties |
| J274974 | hierbleiben | B2 | оставам тук • остана тук | palikt šeit |
| J817087 | chinesisch | B2 | китайски | ķīniešu |
| J100153 | die Lektion | B2 | урок | mācība |
| J542752 | das Timing | B2 | момент | laika izvēle |
| J888042 | das Universum | B2 | вселена | Visums |
| J846842 | die Statue | B2 | статуя | statuja |
| J207482 | der Aufstand | B2 | въстание • sacelšanās | sacelšanās |
| J641336 | ausrauben | B2 | ограбвам • ограбя | aplaupīt |
| J591719 | der Baseball | B2 | бейзбол | beisbols |
| J442418 | der Orden | B2 | орден | ordenis |
| J907187 | die Auszeit | B2 | почивка | pārtraukums |
| J482475 | deaktivieren | B2 | деактивирам | deaktivizēt |
| J624209 | dahinter | B2 | зад това | aiz tā |
| J552752 | herrje | B2 | божичко | ak vai |
| J244612 | bereithalten | B2 | държа в готовност | turēt gatavībā |
| J866440 | verleihen | B2 | давам назаем • дам назаем | aizdot |
| J977215 | klappern | B2 | тракам | klabēt |
| J478000 | der Hai | B2 | акула | haizivs |
| J621723 | weglaufen | B2 | бягам • избягам | aizbēgt |
| J970172 | die Magd | B2 | слугиня | kalpone |
| J820195 | scannen | B2 | сканирам • skenēt | skenēt |
| J722619 | weiterleben | B2 | продължавам да живея | dzīvot tālāk |
| J953094 | der Pirat | B2 | пират • pirāts | pirāts |
| J173160 | der Karton | B2 | кашон | kartona kaste |
| J415276 | ohnehin | B2 | и без това | tā kā tā |
| J401835 | talentiert | B2 | талантлив | talantīgs |
| J603007 | besagen | B2 | означавам | nozīmēt |
| J150747 | der Abdruck | B2 | отпечатък | nospiedums |
| J826543 | entschieden | B2 | решителен | apņēmīgs |
| J586623 | anfassen | B2 | докосвам • докосна | pieskarties |
| J163753 | aufsetzen | B2 | слагам • сложа | uzlikt |
| J796652 | krachen | B2 | трещя • изтрещя | brīkšķēt |
| J754369 | liebevoll | B2 | любящ | mīlošs |
| J708794 | eklig | B2 | отвратителен | pretīgs |
| J153082 | arabisch | B2 | арабски | arābu |
| J490786 | geheimnisvoll | B2 | тайнствен | noslēpumains |
| J867226 | ausbrechen | B2 | избягвам • избягам | izbēgt |
| J902141 | die Chemikalie | B2 | химикал | ķīmiska viela |
| J963136 | nachsehen | B2 | проверявам • проверя | pārbaudīt |
| J341097 | die Perspektive | B2 | перспектива | perspektīva |
| J882841 | davonkommen | B2 | отървавам се • отърва се | izsprukt |
| J656029 | der Deal | B2 | сделка | darījums |
| J923146 | der Franzose | B2 | французин | francūzis |
| J636070 | die Schublade | B2 | чекмедже | atvilktne |
| J154139 | das Budget | B2 | бюджет | budžets |
| J531690 | der Nachtisch | B2 | десерт | deserts |
| J413886 | hopp | B2 | хоп | hop |
| J661649 | der Chinese | B2 | китаец | ķīnietis |
| J808644 | quasi | B2 | един вид | tā teikt |
| J636011 | ahnen | B2 | предчувствам | nojaust |
| J498231 | abwischen | B2 | избърсвам • избърша | noslaucīt |
| J938942 | christlich | B2 | християнски | kristīgs |
| J838621 | die Allianz | B2 | съюз | alianse |
| J363927 | das Pfund | B2 | паунд | mārciņa |
| J203906 | bewirken | B2 | предизвиквам • предизвикам | panākt |
| J953113 | die Meile | B2 | миля | jūdze |
| J599762 | keinerlei | B2 | никакъв | nekāds |
| J246295 | nochmal | B2 | още веднъж | vēlreiz |
| J742677 | der Trank | B2 | отвара | dzēriens |
| J495780 | vielmals | B2 | много | daudzkārt |
| J267332 | wobei | B2 | при което | pie kam |
| J787329 | abhauen | B2 | изчезвам • изчезна | aizlaisties |
| J907327 | aufwecken | B2 | събуждам • събудя | pamodināt |
| J875710 | die Wanze | B2 | дървеница | blakts |
| J905652 | der/das Safe | B2 | сейф • seifs | seifs |
| J176658 | die Geisel | B2 | заложник | ķīlnieks |
| J193607 | der Sektor | B2 | сектор | sektors |
| J384600 | abgefahren | B2 | откачен | traks (sarunvalodā) |
| J299068 | hinterlassen | B2 | оставям • оставя | atstāt |
| J376458 | infizieren | B2 | заразявам • заразя | inficēt |
| J261654 | die Ewigkeit | B2 | вечност | mūžība |
| J106867 | taugen | B2 | ставам за | derēt |
| J523189 | auflegen | B2 | затварям телефона • затворя телефона | nolikt klausuli |
| J393014 | die Bande | B2 | банда | banda |
| J890066 | professionell | B2 | професионален | profesionāls |
| J202600 | angucken | B2 | разгледува • разгледа | apskatīt |
| J362291 | gigantisch | B2 | гигантски | gigantisks |
| J566544 | provozieren | B2 | провокирам | provocēt |
| J258446 | woraus | B2 | от какво | no kā |
| J836012 | misstrauisch | B2 | осигурявам • осигуря | neuzticīgs |
| J214222 | klappern | B2 | махам се • махна се | klabēt |
| J185996 | der Geier | B2 | лешояд | grifs |
| J827811 | neidisch | B2 | завистлив | skaudīgs |
| J542181 | zufolge | B2 | според | saskaņā ar |
| J266124 | der Ermittler | B2 | следовател | izmeklētājs |
| J967169 | wiedergutmachen | B2 | поправям • поправя | izlabot |
| J413124 | verziehen | B2 | изкривявам • изкривя | saviebt (seju) |
| J984832 | massiv | B2 | масивен | masīvs |
| J745687 | woran | B2 | за какво | pie kā |
| J905520 | der Klient | B2 | клиент | klients |
| J284167 | wegkommen | B2 | махам се • махна се | tikt prom |
| J379854 | der Berliner | B2 | берлинчанин | berlīnietis |
| J526975 | derzeit | B2 | в момента | pašlaik |
| J628980 | schmuggeln | B2 | его | kontrabandēt |
| J121601 | ernennen | B2 | избърсвам • избърша | iecelt |
| J598852 | die Flagge | B2 | знаме | karogs |
| J708070 | hinweg | B2 | над | pāri |
| J878693 | aufsteigen | B2 | издигам се • издигна се | pacelties |
| J324491 | die Division | B2 | дивизия | divīzija |
| J794845 | weggehen | B2 | отивам си • отида си | aiziet |
| J303545 | die Veranda | B2 | веранда | veranda |
| J621110 | flehen | B2 | умолявам | lūgties |
| J306512 | loswerden | B2 | отървавам се • отърва се | tikt vaļā |
| J132088 | hinrichten | B2 | екзекутирам | sodīt ar nāvi |
| J281038 | der Komplize | B2 | съучастник | līdzdalībnieks |
| J424720 | worauf | B2 | на какво | uz ko |
| J813119 | wissenschaftlich | B2 | научен | zinātnisks |
| J742919 | beeindrucken | B2 | впечатлявам • впечатля | atstāt iespaidu |
| J665692 | das Mail | B2 | имейл | e-pasts |
| J705032 | anschreien | B2 | крещя на • изкрещя на | uzkliegt |
| J902682 | der Segen | B2 | благословия | svētība |
| J263723 | profitieren | B2 | печеля • спечеля | gūt labumu |
| J849338 | irisch | B2 | ирландски | īru |
| J807404 | nee | B2 | не | nē |
| J496139 | schubsen | B2 | блъскам • блъсна | pagrūst |
| J149405 | genetisch | B2 | генетичен | ģenētisks |
| J473577 | untergehen | B2 | потъвам • потъна | nogrimt |
| J100833 | sacht | B2 | внимателно | viegli |
| J498035 | ausrechnen | B2 | изчислявам • изчисля | aprēķināt |
| J879011 | vormachen | B2 | показвам • покажа | parādīt priekšā |
| J951407 | der Applaus | B2 | аплодисменти | aplausi |
| J603472 | der Kaiser | B2 | император | ķeizars |
| J794747 | zehn | B2 | десет | desmit |
| J629567 | bedrohlich | B2 | заплашителен | draudīgs |
| J362659 | das Archiv | B2 | архив | arhīvs |
| J420599 | der Rebell | B2 | бунтовник | dumpinieks |
| J634375 | der Bischof | B2 | епископ | bīskaps |
| J817447 | womit | B2 | с какво | ar ko |
| J686287 | der Check | B2 | проверка | pārbaude |
| J528577 | der General | B2 | генерал | ģenerālis |
| J438248 | der Sensor | B2 | сензор | sensors |
| J613208 | soweit | B2 | доколкото | ciktāl |
| J623190 | das Koma | B2 | кома | koma |
| J959036 | hoffnungslos | B2 | безнадежден | bezcerīgs |
| J685601 | der Cowboy | B2 | каубой | kovbojs |
| J734715 | technisch | B2 | технически | tehnisks |
| J687925 | der Drink | B2 | питие | dzēriens |
| J526669 | heutzutage | B2 | в днешно време | mūsdienās |
| J523855 | der Marsch | B2 | марш | maršs |
| J621629 | herbringen | B2 | донасям тук • донеса тук | atnest šurp |
| J279185 | verdecken | B2 | закривам • закрия | aizsegt |
| J926416 | spirituell | B2 | духовен | garīgs |
| J419994 | englisch | B2 | английски | angļu |
| J451574 | der Kommissar | B2 | комисар | komisārs |
| J854288 | ticken | B2 | цъкам | tikšķēt |
| J610312 | verwunden | B2 | ранявам • раня | ievainot |
| J623856 | der Psychopath | B2 | психопат | psihopāts |
| J820115 | der Stopp | B2 | стоп | stop |
| J619224 | der Wal | B2 | кит | valis |
| J360659 | verhungern | B2 | умирам от глад • умра от глад | nomirt badā |
| J378620 | der Italiener | B2 | италианец | itālis |
| J212232 | die Episode | B2 | епизод | sērija |
| J244684 | der Wurm | B2 | червей | tārps |
| J262931 | pur | B2 | чист | tīrs |
| J753711 | unsichtbar | B2 | невидим | neredzams |
| J888744 | sehnen | B2 | копнея | ilgoties |
| J900810 | die Depression | B2 | депресия | depresija |
| J212026 | rauskommen | B2 | излизам • изляза | iznākt ārā |
| J663412 | zur | B2 | към | uz (zu + der) |
| J373686 | unfassbar | B2 | невероятен | neaptverams |
| J617504 | der Football | B2 | американски футбол | amerikāņu futbols |
| J541059 | beinhalten | B2 | съдържам | ietvert |
| J574733 | schnallen | B2 | схващам • схвана | saprast (sarunvalodā) |
| J599341 | der Champion | B2 | шампион | čempions |
| J195388 | irgendwer | B2 | някой | kāds |
| J960270 | entspannen | B2 | отпускам се • отпусна се | atslābināties |
| J727246 | der Ranger | B2 | горски пазач | mežsargs |
| J281940 | die Ressource | B2 | ресурс | resurss |
| J525531 | das Biest | B2 | звяр | zvērs |
| J237701 | losgehen | B2 | започвам • започна | sākties |
| J857521 | das Motel | B2 | мотел | motelis |
| J122762 | russisch | B2 | руски | krievu |
| J830976 | mies | B2 | гаден | slikts |
| J633073 | der Revolver | B2 | револвер | revolveris |
| J569502 | verfluchen | B2 | проклинам • прокълна | nolādēt |
| J173541 | hinsehen | B2 | поглеждам • погледна | paskatīties |
| J422064 | die Invasion | B2 | нашествие | iebrukums |
| J282079 | das Visier | B2 | мерник | tēmeklis |
| J640421 | verfehlen | B2 | пропускам • пропусна | netrāpīt |
| J814563 | antun | B2 | причинявам • причиня | nodarīt |
| J848994 | der Anfall | B2 | пристъп | lēkme |
| J223304 | das Monster | B2 | чудовище | briesmonis |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J573902 | igitt | B2 | пфу | fui |
| J837305 | freigeben | B2 | освобождавам • освободя | atbrīvot |
| J317429 | das Dinner | B2 | вечеря | vakariņas |
| J446516 | der Gestank | B2 | воня | smirdoņa |
| J771382 | der Butler | B2 | иконом | sulainis |
| J596827 | rauslassen | B2 | пускам навън • пусна навън • izlaist ārā | izlaist ārā |
| J154288 | unterliegen | B2 | загубвам • загубя | zaudēt |
| J285891 | der/das Kilo | B2 | килограм | kilograms |
| J356911 | nachkommen | B2 | идвам после • дойда после | nākt pakaļ |
| J965261 | infrage | B2 | под въпрос | apšaubāms |
| J543745 | das Tausend | B2 | хиляда | tūkstotis |
| J351419 | eigenartig | B2 | особен | savāds |
| J547032 | die Vision | B2 | видение | vīzija |
| J596526 | kontaktieren | B2 | свързвам се • свържа се | sazināties |
| J920856 | betteln | B2 | прося | ubagot |
| J284457 | der Teddy | B2 | плюшено мече | rotaļu lācītis |
| J958344 | stundenlang | B2 | с часове | stundām ilgi |
| J400597 | die Mafia | B2 | мафия | mafija |
| J678009 | aufdecken | B2 | тъпак | atklāt |
| J345593 | der Riese | B2 | великан | milzis |
| J244402 | der Besitz | B2 | владение | īpašums |
| J313520 | der Zentimeter | B2 | сантиметър | centimetrs |
| J176511 | kooperieren | B2 | сътруднича | sadarboties |
| J149659 | aufwachsen | B2 | израствам • израсна | uzaugt |
| J632469 | definieren | B2 | дефинирам | definēt |
| J923560 | benennen | B2 | наименувам | nosaukt |
| J994558 | staatlich | B2 | държавен | valsts |
| J707561 | mitspielen | B2 | участвам | spēlēt līdzi |
| J515255 | der Pirat | B2 | пират | pirāts |
| J953357 | der Euro | B2 | евро | eiro |
| J697348 | kichern | B2 | кикотя се • изкикотя се | ķiķināt |
| J518854 | der Mythos | B2 | мит | mīts |
| J334192 | besorgt | B2 | загрижен | norūpējies |
| J535010 | lesbisch | B2 | лесбийски | lesbisks |
| J238898 | der Ritter | B2 | рицар | bruņinieks |
| J107080 | verstorben | B2 | починал | miris |
| J718365 | betreten | B2 | влизам в | ieiet |
| J908056 | schnattern | B2 | под въпрос | pļāpāt |
| J979048 | das Schicksal | B2 | съдба | liktenis |
| J489447 | der Krach | B2 | шум | troksnis |
| J577656 | die Ehrlichkeit | B2 | отличен | godīgums |
| J195799 | der Zivilist | B2 | цивилен | civiliedzīvotājs |
| J848362 | die Mutti | B2 | мамичка | mammīte |
| J919860 | der/das Alien | B2 | извънземно | citplanētietis |
| J150652 | absehen | B2 | предвиждам • предвидя | paredzēt |
| J219670 | die Substanz | B2 | вещество | viela |
| J820440 | der Angreifer | B2 | нападател | uzbrucējs |
| J826188 | der Herzog | B2 | херцог | hercogs |
| J672227 | der Sumpf | B2 | блато | purvs |
| J159944 | die Emotion | B2 | емоция | emocija |
| J129572 | das Wrack | B2 | останки | vraks |
| J588104 | erneut | B2 | отново | atkal |
| J281121 | ausreden | B2 | доизказвам се • доизкажа се | izrunāties |
| J171498 | wiederkommen | B2 | връщам се • върна се | atnākt atpakaļ |
| J692098 | der Teenager | B2 | тийнейджър | pusaudzis |
| J317431 | auffangen | B2 | хващам • хвана | noķert |
| J922790 | andermal | B2 | друг път | citreiz |
| J229401 | das Komitee | B2 | комитет | komiteja |
| J807443 | hingehen | B2 | отивам там • отида там | aiziet turp |
| J671599 | der Cent | B2 | цент | cents |
| J232303 | engagieren | B2 | наемам • наема | angažēt |
| J426354 | sicherstellen | B2 | осигурявам • осигуря | nodrošināt |
| J585894 | die Munition | B2 | муниции | munīcija |
| J581966 | der Fang | B2 | улов | loms |
| J430046 | komplex | B2 | сложен | komplekss |
| J315707 | auffinden | B2 | намирам • намеря | atrast |
| J717497 | ausflippen | B2 | превъртам • превъртя | zaudēt savaldību |
| J745919 | erstklassig | B2 | първокласен | pirmklasīgs |
| J879507 | die Autopsie | B2 | аутопсия | autopsija |
| J788585 | der Abzug | B2 | удръжка | atvilkšana |
| J803175 | keineswegs | B2 | в никакъв случай | nekādā ziņā |
| J863138 | hinkommen | B2 | стигам • стигна | nokļūt |
| J926606 | die Parade | B2 | парад | parāde |
| J419911 | bewaffnen | B2 | въоръжавам • въоръжа | apbruņot |
| J432237 | recherchieren | B2 | проучвам • проуча | pētīt |
| J436415 | aua | B2 | импулс | ai |
| J629586 | der Generator | B2 | генератор | ģenerators |
| J225230 | psychologisch | B2 | психологически | psiholoģisks |
| J569563 | das Motto | B2 | мото | devīze |
| J225764 | definitiv | B2 | определено | noteikti |
| J643154 | anonym | B2 | анонимен | anonīms |
| J203406 | der Jeep | B2 | джип | džips |
| J666387 | ungern | B2 | неохотно | negribīgi |
| J325063 | der Dolch | B2 | кинжал | duncis |
| J255080 | bemerkenswert | B2 | забележителен | ievērojams |
| J770419 | der Produzent | B2 | продуцент | producents |
| J691606 | segnen | B2 | благославям • благословя | svētīt |
| J851650 | die Dankbarkeit | B2 | благодарност | pateicība |
| J914186 | der Schwachsinn | B2 | глупост | muļķības |
| J422413 | die Frequenz | B2 | честота | frekvence |
| J741175 | die Wende | B2 | обрат | pagrieziens |
| J341896 | der Samurai | B2 | самурай | samurajs |
| J909983 | der Reiz | B2 | привлекателност | pievilcība |
| J732658 | die Kommode | B2 | скрин | kumode |
| J931014 | der Henker | B2 | палач | bende |
| J828226 | der Wolf | B2 | вълк | vilks |
| J844323 | abschneiden | B2 | отрязвам • отрежа | nogriezt |
| J245083 | hinsetzen | B2 | сядам • седна | apsēsties |
| J765179 | einbauen | B2 | вграждам • вградя | iebūvēt |
| J723279 | die Suche | B2 | търсене | meklēšana |
| J369139 | genetisch | B2 | галактика | ģenētisks |
| J147345 | doof | B2 | тъп | stulbs |
| J513079 | sicherlich | B2 | сигурно | noteikti |
| J930742 | der Diamant | B2 | диамант | dimants |
| J298232 | identisch | B2 | идентичен | identisks |
| J208169 | das Klo | B2 | тоалетна | tualete |
| J386860 | davonlaufen | B2 | избягвам • избягам | aizbēgt |
| J950411 | zerrissen | B2 | скъсан | saplēsts |
| J332861 | das Pony | B2 | пони | ponijs |
| J775473 | zueinander | B2 | един към друг | vienam pret otru |
| J421965 | heikel | B2 | деликатен • delikāts | delikāts |
| J838299 | das Segel | B2 | платно | bura |
| J653135 | der Spinner | B2 | смахнат | trakulis |
| J609212 | winzig | B2 | мъничък | sīks |
| J597400 | vergraben | B2 | заравям • заровя | aprakt |
| J724029 | die Ehrlichkeit | B2 | честност | godīgums |
| J777547 | der Kater | B2 | котарак | runcis |
| J998190 | der Helikopter | B2 | хеликоптер | helikopters |
| J564645 | ablaufen | B2 | протичам | noritēt |
| J861764 | heikel | B2 | деликатен | delikāts |
| J961771 | naiv | B2 | наивен | naivs |
| J985051 | ausfindig | B2 | издирвам | atrodams (ausfindig machen) |
| J705971 | hegen | B2 | храня | lolot |
| J647408 | das Tagebuch | B2 | дневник | dienasgrāmata |
| J667296 | die Heirat | B2 | женитба | laulības |
| J665664 | psychisch | B2 | психически | psihisks |
| J969945 | rummachen | B2 | натискам се | skūpstīties |
| J752639 | erstellen | B2 | съставям • съставя | izveidot |
| J227738 | die Kombination | B2 | комбинация | kombinācija |
| J640012 | ernennen | B2 | назначавам • назнача | iecelt |
| J269231 | bunkern | B2 | трупам | uzkrāt |
| J915795 | wozu | B2 | защо | kam |
| J151467 | moralisch | B2 | морален | morāls |
| J124471 | antik | B2 | античен | antīks |
| J944854 | die Logik | B2 | логика | loģika |
| J612814 | wehren | B2 | защитавам се • защитя се | aizstāvēties |
| J246215 | wundervoll | B2 | прекрасен | brīnišķīgs |
| J689570 | spendieren | B2 | черпя • почерпя | izmaksāt |
| J404722 | ansonsten | B2 | иначе | citādi |
| J947106 | fies | B2 | подъл | nejauks |
| J910812 | wegschicken | B2 | отпращам • отпратя | aizsūtīt prom |
| J687561 | die Ranch | B2 | ранчо | rančo |
| J969640 | das Echo | B2 | ехо | atbalss |
| J638863 | der Herrgott | B2 | Господ | Dievs Kungs |
| J688394 | wiedererkennen | B2 | разпознавам • разпозная | atpazīt |
| J439393 | ahnen | B2 | бунтовник | nojaust |
| J184409 | die Abreise | B2 | заминаване | aizbraukšana |
| J522286 | ruinieren | B2 | разорявам • разоря | sabojāt |
| J837008 | der Tumor | B2 | тумор | audzējs |
| J674567 | durchgeknallt | B2 | откачен | sajucis |
| J425015 | der Zugriff | B2 | достъп | piekļuve |
| J361005 | hinbringen | B2 | занасям • занеса | aiznest |
| J835025 | einjagen | B2 | всявам • всея | iedvest (bailes) |
| J639618 | die Klippe | B2 | скала | klints |
| J936314 | die Mama | B2 | мама | mamma |
| J663435 | der Standort | B2 | местоположение | atrašanās vieta |
| J953745 | zusammenhalten | B2 | държим се заедно | turēties kopā |
| J775381 | wegnehmen | B2 | отнемам • отнема | atņemt |
| J644207 | der Schwachkopf | B2 | тъпак | muļķis |
| J334674 | weltweit | B2 | по целия свят | pasaulē |
| J153570 | japanisch | B2 | японски | japāņu |
| J837885 | hiervon | B2 | от това | no šī |
| J816791 | zusammenarbeiten | B2 | сътруднича | sadarboties |
| J230769 | quietschen | B2 | скърцам • изскърцам | čīkstēt |
| J150996 | antreten | B2 | встъпвам • встъпя | stāties (amatā) |
| J517035 | der Pfeil | B2 | стрела | bulta |
| J333248 | der Krieger | B2 | воин • karotājs | karotājs |
| J831985 | der Leutnant | B2 | лейтенант | leitnants |
| J646406 | die Galaxie | B2 | галактика | galaktika |
| J885837 | homosexuell | B2 | хомосексуален | homoseksuāls |
| J543566 | irgend | B2 | някакъв | kaut |
| J758600 | armselig | B2 | жалък | nožēlojams |
| J948500 | durchstehen | B2 | издържам • издържа | izturēt |
| J904855 | der Freak | B2 | чудак | dīvainis |
| J113743 | die Info | B2 | информация | informācija |
| J199919 | misstrauisch | B2 | недоверчив | neuzticīgs |
| J583591 | die Kompanie | B2 | рота | rota |
| J859281 | das Geschrei | B2 | викове | kliegšana |
| J726932 | immerhin | B2 | все пак | tomēr |
| J352151 | heimkommen | B2 | прибирам се • прибера се | pārnākt mājās |
| J728105 | das Turnier | B2 | турнир | turnīrs |
| J703400 | aufbauen | B2 | изграждам • изградя | uzbūvēt |
| J654846 | aua | B2 | ох | ai |
| J170503 | der Feigling | B2 | страхливец | gļēvulis |
| J917278 | schwedisch | B2 | шведски | zviedru |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J614311 | einmalig | B2 | еднократен | vienreizējs |
| J224078 | anspannen | B2 | напрягам • напрегна | sasprindzināt |
| J147515 | der Hit | B2 | хит | hits |
| J580819 | die Schenke | B2 | кръчма | krogs |
| J858901 | vergeben | B2 | прощавам | piedot |
| J195845 | der Bandit | B2 | връзвам • вържа | bandīts |
| J755855 | zurecht | B2 | с право | pareizi |
| J481904 | letztendlich | B2 | в крайна сметка | galu galā |
| J990486 | anfahren | B2 | блъскам с кола • блъсна с кола | uzbraukt |
| J763434 | auslassen | B2 | пропускам • пропусна | izlaist |
| J128017 | fesseln | B2 | връзвам • вържа | sasiet |
| J378624 | der Graf | B2 | граф | grāfs |
| J963518 | pervers | B2 | перверзен | perverss |
| J627514 | die Staffel | B2 | сезон | sezona (seriāla) |
| J214411 | albern | B2 | глупав | muļķīgs |
| J471733 | die Folter | B2 | изтезание | spīdzināšana |
| J305983 | der Coach | B2 | треньор | treneris |
| J319528 | die Heiligkeit | B2 | тигър | svētums |
| J168507 | der Transporter | B2 | ван | furgons |
| J789951 | festnehmen | B2 | арестувам | aizturēt |
| J816936 | auftauchen | B2 | появявам се • появя се | parādīties |
| J605674 | das Kokain | B2 | кокаин | kokaīns |
| J665085 | die Wut | B2 | гняв | niknums |
| J322603 | hierherkommen | B2 | идвам тук • дойда тук | atnākt šurp |
| J699512 | die Pasta | B2 | паста | pasta (makaroni) |
| J888445 | kassieren | B2 | прибирам пари • прибера пари | iekasēt |
| J963878 | die Legende | B2 | легенда | leģenda |
| J970989 | diesmal | B2 | този път | šoreiz |
| J894944 | der Tiger | B2 | тигър | tīģeris |
| J285045 | vorwerfen | B2 | упреквам • упрекна | pārmest |
| J683204 | der/das Radar | B2 | радар | radars |
| J737883 | anderthalb | B2 | един и половина | pusotra |
| J610794 | wegwerfen | B2 | изхвърлям • изхвърля | izmest |
| J796636 | sexuell | B2 | сексуален | seksuāls |
| J597837 | der Tempel | B2 | храм | templis |
| J859435 | der/das Dschungel | B2 | джунгла | džungļi |
| J873260 | der Knast | B2 | пандиз | cietums |
| J567351 | die Wirklichkeit | B2 | действителност | īstenība |
| J408756 | der Wahnsinn | B2 | лудост | neprāts |
| J101869 | fies | B2 | злобен | nejauks |
| J962083 | der Knabe | B2 | момче | zēns |
| J397998 | beim | B2 | при | pie (bei + dem) |
| J506417 | durchziehen | B2 | довеждам докрай • доведа докрай | novest līdz galam |
| J220440 | der Farmer | B2 | фермер | fermeris |
| J920369 | inspirieren | B2 | вдъхновявам • вдъхновя | iedvesmot |
| J263937 | einzigartig | B2 | уникален | unikāls |
| J493962 | die Halluzination | B2 | халюцинация | halucinācija |
| J438781 | wollen | B2 | искам | gribēt |
| J560796 | durchdrehen | B2 | побърквам се • побъркам се | zaudēt savaldību |
| J154354 | weggehen | B2 | заминува • замине | aiziet |
| J615947 | das Anzeichen | B2 | признак | pazīme |
| J854906 | die Website | B2 | уебсайт | tīmekļa vietne |
| J159500 | magisch | B2 | магически | maģisks |
| J410860 | der Inspektor | B2 | инспектор | inspektors |
| J482141 | spanisch | B2 | испански | spāņu |
| J471944 | die Phase | B2 | фаза | fāze |
| J833543 | herbringen | B2 | донесува тука • донесе тука | atnest šurp |
| J862539 | benommen | B2 | замаян | apdullis |
