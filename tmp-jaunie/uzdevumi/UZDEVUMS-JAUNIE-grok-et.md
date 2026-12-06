# UZDEVUMS: igauņu (ET) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/et.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — IGAUŅU (ET).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — ma-nenoteiksme (ostma). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J177855 | duschen | A1 | duši all käima | iet dušā |
| J339871 | der Ausgang | A1 | väljapääs | izeja |
| J574348 | der Hausmann | A1 | koduisa | mājsaimnieks |
| J483753 | der Ausflug | A1 | väljasõit | ekskursija |
| J436091 | danke | A1 | aitäh | paldies |
| J540442 | der Opa | A1 | vanaisa | vectētiņš |
| J448492 | das Geburtsjahr | A1 | sünniaasta | dzimšanas gads |
| J415653 | mitbringen | A1 | kaasa tooma | atnest līdzi |
| J350545 | der Mexikaner | A1 | mehhiklane | meksikānis |
| J285503 | hallo | A1 | tere | sveiki |
| J597753 | das Praktikum | A1 | praktika | prakse |
| J575134 | die Praxis | A1 | arstikabinet | ārsta prakse |
| J331004 | der Türke | A1 | türklane | turks |
| J206204 | die Ehefrau | A1 | abikaasa | sieva |
| J946146 | die Durchsage | A1 | valjuhääldi teade | paziņojums pa skaļruni |
| J899498 | der Vermieter | A1 | üürileandja | izīrētājs |
| J309843 | Mexiko | A1 | Mehhiko | Meksika |
| J253471 | das Ausland | A1 | välismaa | ārzemes |
| J796979 | das Doppelzimmer | A1 | kahene tuba | divvietīgs numurs |
| J644314 | der Familienname | A1 | perekonnanimi | uzvārds |
| J209308 | der Familienname | A1 | sukunimi | uzvārds |
| J937116 | die Oma | A1 | vanaema | vecmāmiņa |
| J913254 | das Wort | A1 | sõna | vārds |
| J389998 | mitkommen | A1 | kaasa tulema | nākt līdzi |
| J382881 | Deutschland | A1 | Saksamaa | Vācija |
| J710454 | die Papiere | A1 | dokumendid | dokumenti |
| J816466 | der/die Deutsche | A1 | sakslane | vācietis |
| J813382 | plus | A1 | pluss | plus |
| J905406 | zahlen | A1 | maksma | maksāt |
| J310281 | die Oma | A1 | nädal | vecmāmiņa |
| J580541 | die Auskunft | A1 | teave | uzziņa |
| J135676 | wohnen | A1 | elama | dzīvot |
| J606160 | woher | A1 | kust | no kurienes |
| J969703 | wunderbar | A1 | imeline | brīnišķīgs |
| J842784 | einkaufen | A1 | sisseoste tegema | iepirkties |
| J833921 | die Finnin | A1 | soomlanna | soma |
| J183763 | das Fahrrad | A1 | jalgratas | velosipēds |
| J411554 | minus | A1 | miinus | mīnus |
| J931623 | daneben | A1 | kõrval | blakus |
| J676760 | man | A1 | inimene | (vispārīgs teikuma priekšmets) |
| J162065 | später | A1 | hiljem | vēlāk |
| J131737 | die Disco | A1 | disko | diskotēka |
| J408192 | die Zeitung | A1 | ajaleht | avīze |
| J418967 | Finnland | A1 | Soome | Somija |
| J738021 | ankreuzen | A1 | ristiga märkima | atzīmēt ar krustiņu |
| J669538 | die Hausaufgabe | A1 | kodutöö | mājasdarbs |
| J977472 | das Einzelzimmer | A1 | ühene tuba | vienvietīgs numurs |
| J917179 | das Apartment | A1 | korter | apartaments |
| J424069 | ausmachen | A1 | välja lülitama | izslēgt |
| J550948 | der Test | A1 | test | tests |
| J879199 | möchten | A1 | tahtma | vēlēties |
| J284955 | mitbringen | A1 | dokumendid | atnest līdzi |
| J635312 | überweisen | A1 | üle kandma | pārskaitīt |
| J862442 | die Aussage | A1 | väide | apgalvojums |
| J141076 | das Studium | A1 | õpingud | studijas |
| J761780 | die Wohnung | A1 | korter | dzīvoklis |
| J306626 | wir | A1 | meie | mēs |
| J294354 | geschlossen | A1 | suletud | slēgts |
| J494362 | das Frühjahr | A1 | kevad | pavasaris |
| J796117 | der Geburtsort | A1 | sünnikoht | dzimšanas vieta |
| J745332 | buchstabieren | A1 | tähthaaval ütlema | nosaukt pa burtiem |
| J541679 | wohin | A1 | kuhu | uz kurieni |
| J247885 | aussehen | A1 | välja nägema | izskatīties |
| J664851 | die Ansage | A1 | teadaanne | paziņojums |
| J801783 | tschüss | A1 | nägemist | atā |
| J862874 | wohin | A1 | minne | uz kurieni |
| J510024 | der Arbeitsplatz | A1 | töökoht | darbavieta |
| J757296 | die Freizeit | A1 | vaba aeg | brīvais laiks |
| J732952 | ausfüllen | A1 | täitma | aizpildīt |
| J170622 | der/die Erwachsene | A1 | täiskasvanu | pieaugušais |
| J468834 | das Baby | A1 | beebi | zīdainis |
| J815833 | der Ehemann | A1 | abikaasa | vīrs |
| J761246 | die Fahrkarte | A1 | pilet | braukšanas biļete |
| J566605 | circa | A1 | umbes | apmēram |
| J548174 | abfliegen | A1 | ära lendama | izlidot |
| J929608 | der Verkäufer | A1 | müüja | pārdevējs |
| J950676 | geöffnet | A1 | avatud | atvērts |
| J479053 | die Entschuldigung | A1 | vabandus | atvainošanās |
| J684660 | der Finne | A1 | soomlane | soms |
| J498328 | das Hobby | A1 | hobi | hobijs |
| J892045 | der Ausländer | A1 | välismaalane | ārzemnieks |
| J483787 | die Woche | A1 | nädal | nedēļa |
| J640488 | kriegen | A1 | saama | dabūt |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J170043 | der Club | A2 | klubi | klubs |
| J473832 | das Konzert | A2 | kontsert | koncerts |
| J494314 | dienstags | A2 | teisipäeviti | otrdienās |
| J993611 | kontrollieren | A2 | kontrollima • pārbaudīt | pārbaudīt |
| J637050 | preiswert | A2 | soodne | izdevīgs |
| J916509 | der Techniker | A2 | tehnik | tehniķis |
| J760335 | das Taschengeld | A2 | taskuraha | kabatas nauda |
| J852923 | wünschen | A2 | soovima | vēlēt |
| J813941 | das Radio | A2 | raadio | radio |
| J711548 | die Grippe | A2 | gripp | gripa |
| J774715 | als | A2 | nagu | kā |
| J401575 | Europa | A2 | Euroopa | Eiropa |
| J366832 | komisch | A2 | veider | dīvains |
| J347401 | das Rezept | A2 | retsept | recepte |
| J164335 | nebenan | A2 | kõrvalmajas | blakus |
| J707513 | die Ausbildung | A2 | haridus | izglītība |
| J741495 | Österreich | A2 | Austria | Austrija |
| J809846 | aufregend | A2 | põnev | aizraujošs |
| J771772 | der/das Link | A2 | link | saite |
| J461040 | der Fahrplan | A2 | sõiduplaan | kustības saraksts |
| J722531 | online | A2 | veebis | tiešsaistē |
| J233609 | das Quiz | A2 | viktoriin | viktorīna |
| J914055 | der Hamburger | A2 | hamburger | hamburgers |
| J992687 | das Zelt | A2 | telk | telts |
| J498844 | stressig | A2 | stressirohke | saspringts |
| J785447 | der Rundgang | A2 | ringkäik | apskates gājiens |
| J367040 | der Witz | A2 | anekdoot | joks |
| J731707 | sonntags | A2 | pühapäeviti | svētdienās |
| J572427 | buchen | A2 | broneerima | rezervēt |
| J564850 | freitags | A2 | reedeti | piektdienās |
| J215670 | der Mechaniker | A2 | mehaanik | mehāniķis |
| J211256 | die Wolke | A2 | pilv | mākonis |
| J325444 | die Gabel | A2 | kahvel | dakša |
| J440692 | der Sportplatz | A2 | spordiväljak | sporta laukums |
| J891483 | luxemburgisch | A2 | luksemburgi | luksemburgiešu |
| J983356 | der Workshop | A2 | töötuba | darbnīca |
| J134376 | die Ampel | A2 | foor | luksofors |
| J600791 | die Fundsachen | A2 | leitud esemed | atrastās mantas |
| J643136 | super | A2 | super | lielisks |
| J518118 | der Ehepartner | A2 | abikaasa | laulātais draugs |
| J403700 | die Baustelle | A2 | ehitusplats | būvlaukums |
| J904080 | das Festival | A2 | festival | festivāls |
| J953057 | typisch | A2 | tüüpiline | tipisks |
| J218692 | der Wunsch | A2 | soov | vēlēšanās |
| J154048 | der Auszubildender | A2 | õpipoiss | māceklis |
| J443081 | raus | A2 | välja | ārā |
| J563924 | das Produkt | A2 | tuote | produkts |
| J418371 | montags | A2 | esmaspäeviti | pirmdienās |
| J767431 | wirklich | A2 | tõesti | tiešām |
| J342985 | der Star | A2 | täht | zvaigzne |
| J190934 | ausgehen | A2 | välja minema | iziet (izklaidēties) |
| J325184 | der Winter | A2 | talv | ziema |
| J687717 | der/das Blog | A2 | blogi | blogs |
| J855510 | der/das Laptop | A2 | sülearvuti | klēpjdators |
| J421950 | der Polizist | A2 | politseinik | policists |
| J537682 | das Stockwerk | A2 | korrus | stāvs |
| J552039 | planen | A2 | plaanima | plānot |
| J459073 | romantisch | A2 | romantiline | romantisks |
| J259406 | der Zettel | A2 | sedel | zīmīte |
| J731184 | der Krankenpfleger | A2 | meditsiinivend | medbrālis |
| J546609 | die Geldbörse | A2 | rahakott | maks |
| J477582 | fotografieren | A2 | pildistama | fotografēt |
| J206630 | die Nudel | A2 | nuudel | nūdele |
| J643929 | der Schweizer | A2 | šveitslane | šveicietis |
| J587916 | renovieren | A2 | renoveerima | remontēt |
| J982659 | der Zahn | A2 | hammas | zobs |
| J908912 | donnerstags | A2 | neljapäeviti | ceturtdienās |
| J902476 | viermal | A2 | neli korda | četras reizes |
| J504208 | blöd | A2 | rumal | stulbs |
| J125519 | diskutieren | A2 | arutama | diskutēt |
| J825324 | sportlich | A2 | sportlik | sportisks |
| J595937 | die Ermäßigung | A2 | soodustus | atlaide |
| J583268 | nächste | A2 | järgmine | nākamais |
| J556323 | schweizerisch | A2 | šveitsi | šveiciešu |
| J415009 | vorn | A2 | ees | priekšā |
| J442383 | der Stadtplan | A2 | linnaplaan | pilsētas plāns |
| J845016 | ausgeben | A2 | kulutama | tērēt |
| J570054 | das Schlafzimmer | A2 | magamistuba | guļamistaba |
| J543524 | zeigen | A2 | näitama | rādīt |
| J593838 | der Angestellter | A2 | töötaja | darbinieks |
| J369382 | samstags | A2 | laupäeviti | sestdienās |
| J682191 | leidtun | A2 | kahju olema | būt žēl |
| J479708 | das Poster | A2 | plakat | plakāts |
| J618323 | kontrollieren | A2 | kontrollima | pārbaudīt |
| J707080 | der Luxemburger | A2 | luksemburglane | luksemburgietis |
| J248322 | die Zahl | A2 | arv | skaitlis |
| J882683 | das Tablet | A2 | tahvelarvuti | planšetdators |
| J386187 | der Arbeitstag | A2 | tööpäev | darbdiena |
| J406156 | der Motorroller | A2 | motoroller | motorollers |
| J535870 | basteln | A2 | meisterdama | meistarot |
| J790928 | der Tipp | A2 | nõuanne | padoms |
| J182722 | der Umzug | A2 | kolimine | pārcelšanās |
| J892343 | aufregend | A2 | jännittävä | aizraujošs |
| J210053 | vorher | A2 | enne | iepriekš |
| J151900 | wenigstens | A2 | vähemalt | vismaz |
| J669176 | die Verspätung | A2 | hilinemine | kavēšanās |
| J900976 | österreichisch | A2 | austria | austriešu |
| J285195 | das Team | A2 | meeskond | komanda |
| J628037 | die Wurst | A2 | vorst | desa |
| J612872 | der Tipp | A2 | vinkki | padoms |
| J346323 | beenden | A2 | lõpetama | pabeigt |
| J296959 | witzig | A2 | vaimukas | asprātīgs |
| J430114 | chatten | A2 | vestlema | čatot |
| J380010 | der Name | A2 | nimi | vārds (personas) |
| J662490 | die Zeitschrift | A2 | ajakiri | žurnāls |
| J495257 | die Reinigung | A2 | keemiline puhastus | ķīmiskā tīrītava |
| J436425 | die Suppe | A2 | supp | zupa |
| J312708 | das Projekt | A2 | projekt | projekts |
| J467884 | der Handwerker | A2 | käsitööline | amatnieks |
| J229049 | der Krimi | A2 | kriminaalromaan | detektīvfilma |
| J792872 | surfen | A2 | internetis surfama | sērfot |
| J527464 | das Zentrum | A2 | keskus | centrs |
| J654246 | ausruhen | A2 | puhkama | atpūsties |
| J941075 | das Wohnzimmer | A2 | elutuba | dzīvojamā istaba |
| J651783 | hoffentlich | A2 | loodetavasti | cerams |
| J825762 | ausruhen | A2 | puhkama • atpūsties | atpūsties |
| J188744 | außer | A2 | välja arvatud | izņemot |
| J515011 | mittwochs | A2 | kolmapäeviti | trešdienās |
| J224872 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J407370 | die Ahnung | A2 | aimdus | nojauta |
| J311074 | der Österreicher | A2 | austerlane | austrietis |
| J136982 | auspacken | A2 | lahti pakkima | izsaiņot |
| J447335 | die Kenntnisse | A2 | teadmised | zināšanas |
| J231554 | das Produkt | A2 | toode | produkts |
| J919206 | die Süßigkeiten | A2 | maiustused | saldumi |
| J431974 | sympathisch | A2 | sümpaatne | simpātisks |
| J308967 | der Babysitter | A2 | lapsehoidja | aukle |
| J731776 | der Supermarkt | A2 | supermarket | lielveikals |
| J596239 | beantworten | A2 | vastama | atbildēt |
| J700655 | der Ehepartner | A2 | hamburger | laulātais draugs |
| J428707 | fantastisch | A2 | fantastiline | fantastisks |
| J468761 | der Fotoapparat | A2 | fotoaparaat | fotoaparāts |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J896501 | hinterher | B1 | pärast | pēc tam |
| J589791 | das Sandwich | B1 | võileib | sviestmaize |
| J197555 | das Taschentuch | B1 | taskurätik | kabatlakats |
| J735046 | präsentieren | B1 | esitlema | prezentēt |
| J965211 | das Dessert | B1 | magustoit | deserts |
| J884624 | die Biologie | B1 | bioloogia | bioloģija |
| J383497 | die Schulden | B1 | võlad | parādi |
| J964928 | die Feuerwehr | B1 | tuletõrje | ugunsdzēsēji |
| J393893 | verpflegen | B1 | toitlustama | ēdināt |
| J280279 | die Therapie | B1 | ravi | terapija |
| J304318 | der Snack | B1 | suupiste | uzkoda |
| J117914 | der Fachmann | B1 | spetsialist | speciālists |
| J926836 | der Bundesrat | B1 | Liidunõukogu | Bundesrāts |
| J342976 | vergnügt | B1 | rõõmus | jautrs |
| J313846 | die Erholung | B1 | puhkus | atpūta |
| J182188 | anschaffen | B1 | soetama | iegādāties |
| J940959 | die Tastatur | B1 | klaviatuur | tastatūra |
| J713361 | das Suchtmittel | B1 | sõltuvusaine • atkarību izraisoša viela | atkarību izraisoša viela |
| J492839 | das Trinkgeld | B1 | jootraha | dzeramnauda |
| J436739 | der/das Plastik | B1 | plastik | plastmasa |
| J418283 | betreuen | B1 | hoolitsema | aprūpēt |
| J852938 | der Strafzettel | B1 | trahvikviitung | soda kvīts |
| J415883 | genauso | B1 | täpselt samuti | tieši tāpat |
| J851310 | das Kennzeichen | B1 | rekisterikilpi | numura zīme |
| J893965 | der/die Studierende | B1 | üliõpilane | students |
| J687802 | lila | B1 | lilla | violets |
| J837381 | außen | B1 | väljas | ārpusē |
| J911809 | die Anwältin | B1 | advokaat | advokāte |
| J101458 | anschließen | B1 | ühendama | pieslēgt |
| J175216 | spazieren | B1 | jalutama | pastaigāties |
| J831151 | der Rabatt | B1 | allahindlus | atlaide |
| J327183 | der Pinguin | B1 | pingviin | pingvīns |
| J908078 | die Milliarde | B1 | miljard | miljards |
| J354835 | die Mathe | B1 | matemaatika | matemātika |
| J339227 | sodass | B1 | nii et | tā ka |
| J758082 | der Krankenwagen | B1 | kiirabiauto | ātrā palīdzība |
| J230136 | absolut | B1 | absoluutselt | absolūti |
| J753853 | die Forderung | B1 | nõudmine | prasība |
| J852912 | der Transport | B1 | transport | transports |
| J181655 | zukünftig | B1 | kontrolltöö | nākotnes |
| J139496 | kritisch | B1 | kriitiline | kritisks |
| J826772 | die Bedienungsanleitung | B1 | kasutusjuhend | lietošanas instrukcija |
| J205220 | die Besprechung | B1 | nõupidamine | apspriede |
| J720948 | okay | B1 | olgu | labi |
| J287446 | vorhaben | B1 | kavatsema | plānot |
| J176531 | die Wissenschaft | B1 | teadus | zinātne |
| J402150 | der Kursleiter | B1 | kursuse juhendaja | kursa vadītājs |
| J636945 | der Moderator | B1 | saatejuht | vadītājs (raidījuma) |
| J808950 | siezen | B1 | teietama | uzrunāt ar „Sie” |
| J454373 | die Wirkung | B1 | vaikutus | iedarbība |
| J939612 | Schweiz | B1 | Šveits | Šveice |
| J676937 | die Sauce | B1 | kaste | mērce |
| J149103 | die Versichertenkarte | B1 | ravikindlustuskaart | apdrošināšanas karte |
| J125139 | die Plattform | B1 | platvorm | platforma |
| J203369 | die Halbpension | B1 | poolpansion | pusiepansija |
| J883723 | das Smartphone | B1 | nutitelefon | viedtālrunis |
| J390002 | verliebt | B1 | armunud | iemīlējies |
| J330254 | der Umweltschutz | B1 | keskkonnakaitse | vides aizsardzība |
| J718434 | die Jugendherberge | B1 | noortehostel | jauniešu viesnīca |
| J558624 | der Anbieter | B1 | teenusepakkuja | pakalpojumu sniedzējs |
| J314039 | ungewöhnlich | B1 | ebatavaline | neparasts |
| J539520 | der Bikini | B1 | bikiinid | bikini |
| J785733 | die Wunde | B1 | haav | brūce |
| J992002 | ausfallen | B1 | ära jääma | nenotikt |
| J135535 | feststehen | B1 | kindel olema | būt noteiktam |
| J641046 | das Suchtmittel | B1 | sõltuvusaine | atkarību izraisoša viela |
| J201804 | die Qualifikation | B1 | kvalifikatsioon | kvalifikācija |
| J261139 | abwaschen | B1 | nõusid pesema | mazgāt traukus |
| J970483 | die Begründung | B1 | põhjendus | pamatojums |
| J294576 | die Integration | B1 | lõimumine | integrācija |
| J894454 | der Wohnsitz | B1 | registreeritud elukoht | dzīvesvieta (deklarētā) |
| J750549 | die Umfrage | B1 | küsitlus | aptauja |
| J639525 | die Förderung | B1 | toetus | atbalsts |
| J620200 | die Klassenarbeit | B1 | kontrolltöö | kontroldarbs |
| J821961 | die Couch | B1 | diivan | dīvāns |
| J474906 | das Verkehrszeichen | B1 | liiklusmärk | ceļa zīme |
| J167071 | das Prost | B1 | terviseks | prieka! |
| J908276 | normalerweise | B1 | tavaliselt | parasti |
| J160524 | alternativ | B1 | alternatiivne | alternatīvs |
| J162971 | der Laster | B1 | veoauto | kravas automašīna |
| J954249 | der Betreuer | B1 | hooldaja | aprūpētājs |
| J460753 | stilistisch | B1 | stilistiline | stilistisks |
| J637621 | minimal | B1 | minimaalne | minimāls |
| J947838 | die Zahlung | B1 | makse | maksājums |
| J458475 | beruflich | B1 | ametialane | profesionāls |
| J774410 | der Wissenschaftler | B1 | teadlane | zinātnieks |
| J899546 | der Umtausch | B1 | vahetus | apmaiņa |
| J913046 | die Wanderung | B1 | matk | pārgājiens |
| J347036 | einzahlen | B1 | sisse maksma | iemaksāt |
| J109444 | reduzieren | B1 | vähendama | samazināt |
| J809027 | runterwerfen | B1 | alla viskama | nomest lejā |
| J767242 | die Mahnung | B1 | meeldetuletus | atgādinājums (par parādu) |
| J704760 | die Tradition | B1 | traditsioon | tradīcija |
| J685286 | zumindest | B1 | vähemalt | vismaz |
| J122742 | das Cola | B1 | koola | kola |
| J674565 | kaputtmachen | B1 | katki tegema | salauzt |
| J230079 | das Souvenir | B1 | suveniir | suvenīrs |
| J209836 | der Protest | B1 | protest | protests |
| J313873 | der Profisportler | B1 | elukutseline sportlane | profesionāls sportists |
| J299059 | die Arbeitsstelle | B1 | työpaikka | darbavieta |
| J965956 | die Mülltonne | B1 | prügikonteiner | atkritumu konteiners |
| J867407 | die Nachhilfe | B1 | järeleaitamistunnid | privātstundas |
| J305171 | googeln | B1 | guugeldama | meklēt Google |
| J145554 | worüber | B1 | millest | par ko |
| J727162 | waagerecht | B1 | horisontaalne | horizontāls |
| J591091 | erkältet | B1 | külmetunud | saaukstējies |
| J991356 | gewöhnt | B1 | harjunud | pieradis |
| J969374 | bloggen | B1 | blogima | rakstīt blogu |
| J474556 | die Vermietung | B1 | väljaüürimine | izīrēšana |
| J265103 | das Tram | B1 | tramm | tramvajs |
| J343510 | die Reportage | B1 | reportaaž | reportāža |
| J846571 | die Fußgängerzone | B1 | jalakäijate tsoon | gājēju zona |
| J161713 | ausdrucken | B1 | välja printima | izdrukāt |
| J645205 | der Wirt | B1 | kõrtsmik | krodzinieks |
| J415397 | der Radfahrer | B1 | jalgrattur | velosipēdists |
| J145783 | das Golfspiel | B1 | golfimäng | golfa spēle |
| J589485 | der Bundespräsident | B1 | liidupresident | federālais prezidents |
| J180402 | der Akku | B1 | aku | akumulators |
| J700329 | die Forschung | B1 | uurimistöö | pētniecība |
| J962612 | entsorgen | B1 | jäätmeid käitlema | utilizēt |
| J995632 | ausschließlich | B1 | ainult | tikai |
| J480024 | der Anrufbeantworter | B1 | automaatvastaja | automātiskais atbildētājs |
| J787673 | rechtlich | B1 | õiguslik | juridisks |
| J935429 | die Infektion | B1 | nakkus | infekcija |
| J837564 | der Minister | B1 | minister | ministrs |
| J614619 | zusätzlich | B1 | täiendav | papildu |
| J580013 | vorhin | B1 | äsja | nupat |
| J962897 | ausschließen | B1 | välistama | izslēgt |
| J375054 | die Fantasie | B1 | fantaasia | fantāzija |
| J145488 | der Antwortbogen | B1 | vastusleht | atbilžu lapa |
| J170971 | begeistert | B1 | vaimustunud | sajūsmināts |
| J338636 | operieren | B1 | opereerima | operēt |
| J649621 | die Müllabfuhr | B1 | prügivedu | atkritumu izvešana |
| J174024 | der Einfall | B1 | idee | ideja |
| J839603 | zusagen | B1 | nõustuma | piekrist |
| J237382 | wahnsinnig | B1 | hull | traks |
| J912006 | zelten | B1 | telkima | dzīvot teltī |
| J285273 | türkisch | B1 | türgi | turku |
| J312534 | zurechtkommen | B1 | hakkama saama | tikt galā |
| J788590 | der Tourismus | B1 | turism | tūrisms |
| J845274 | der Verbrecher | B1 | kurjategija | noziedznieks |
| J797061 | der Azubi | B1 | õpipoiss | māceklis |
| J851968 | das Golf | B1 | golf | golfs |
| J572582 | strafbar | B1 | karistatav | sodāms |
| J131033 | die Entlassung | B1 | vallandamine | atlaišana |
| J742804 | die Überraschung | B1 | üllatus | pārsteigums |
| J638720 | der Swimmingpool | B1 | ujumisbassein | peldbaseins |
| J521253 | der Kopierer | B1 | koopiamasin | kopētājs |
| J751963 | die Rufnummer | B1 | telefoninumber | tālruņa numurs |
| J851372 | Reform | B1 | reform | reforma |
| J792164 | das Amt | B1 | amet | iestāde |
| J602038 | aufwachen | B1 | ärkama | pamosties |
| J780329 | die Steckdose | B1 | pistikupesa | kontaktligzda |
| J642743 | der Architekt | B1 | arhitekt | arhitekts |
| J582857 | worum | B1 | millest | par ko |
| J638175 | der Kunststoff | B1 | plastmass | plastmasa |
| J665548 | das Mobiltelefon | B1 | mobiiltelefon | mobilais tālrunis |
| J979596 | rauf | B1 | üles | augšā |
| J125052 | der Praktikant | B1 | praktikant | praktikants |
| J111049 | chic | B1 | elegantne | elegants |
| J164016 | die Berufsschule | B1 | kutsekool | arodskola |
| J230872 | die Zustimmung | B1 | nõusolek | piekrišana |
| J195554 | fair | B1 | aus | godīgs |
| J863206 | salzig | B1 | soolane | sāļš |
| J727949 | die Zeichnung | B1 | joonistus | zīmējums |
| J617189 | zuständig | B1 | vastutav | atbildīgs |
| J717338 | die Zahnbürste | B1 | hambahari | zobu birste |
| J343540 | der Transport | B1 | advokaat | transports |
| J470360 | der Bürgermeister | B1 | linnapea | mērs |
| J167892 | tanken | B1 | tankima | uzpildīt degvielu |
| J361157 | ankündigen | B1 | teatama | paziņot |
| J153376 | gleichfalls | B1 | samuti | tāpat arī jums |
| J958801 | das Müsli | B1 | müsli | musli |
| J243052 | die Kommunikation | B1 | suhtlus | saziņa |
| J776321 | das Abonnement | B1 | tellimus | abonements |
| J634346 | voneinander | B1 | üksteisest | vienam no otra |
| J232080 | statistisch | B1 | statistiline | statistisks |
| J307995 | ausreichen | B1 | piisama | pietikt |
| J938674 | das Jahrtausend | B1 | aastatuhat | gadu tūkstotis |
| J590113 | mailen | B1 | meilima | sūtīt e-pastu |
| J795908 | der Zeitpunkt | B1 | ajahetk | brīdis |
| J600940 | beantragen | B1 | taotlema | pieprasīt |
| J757143 | hochladen | B1 | üles laadima | augšupielādēt |
| J488120 | die Zweitsprache | B1 | teine keel | otrā valoda |
| J973618 | der Bundeskanzler | B1 | liidukantsler | federālais kanclers |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J711306 | das Lexikon | B1 | entsüklopeedia | enciklopēdija |
| J925299 | der Schreck | B1 | ehmatus | izbīlis |
| J960173 | der Elefant | B1 | elevant | zilonis |
| J953268 | zählen | B1 | loendama | skaitīt |
| J138186 | die Zange | B1 | tangid | knaibles |
| J817267 | cool | B1 | lahe | forši |
| J389176 | der Ausdruck | B1 | väljend | izteiciens |
| J242310 | die Betreuung | B1 | hooldus | aprūpe |
| J692492 | das Tennis | B1 | tennis | teniss |
| J629751 | abbiegen | B1 | keerama | nogriezties |
| J253032 | die Annonce | B1 | kuulutus | sludinājums |
| J989354 | die Struktur | B1 | struktuur | struktūra |
| J180711 | unterschiedlich | B1 | erinev | atšķirīgs |
| J707375 | der Migrant | B1 | sisserändaja | migrants |
| J166653 | zukünftig | B1 | tulevane | nākotnes |
| J793190 | das Forum | B1 | foorum | forums |
| J990114 | die Ausfahrt | B1 | mahasõit | izbrauktuve |
| J718979 | das Netzwerk | B1 | võrgustik | tīkls |
| J549015 | Ostsee | B1 | Läänemeri | Baltijas jūra |
| J183808 | Ukraine | B1 | Ukraina | Ukraina |
| J487760 | vormittags | B1 | ennelõunal | priekšpusdienā |
| J189750 | anhaben | B1 | seljas kandma | būt mugurā |
| J250043 | der Steward | B1 | stjuard | stjuarts |
| J241917 | dauernd | B1 | pidevalt | nepārtraukti |
| J150933 | soviel | B1 | niipalju kui | cik |
| J318100 | die Nachhilfe | B1 | turism | privātstundas |
| J449784 | die Fachfrau | B1 | spetsialist | speciāliste |
| J538800 | der Respekt | B1 | austus | cieņa |
| J264941 | überprüfen | B1 | kontrollima | pārbaudīt |
| J460551 | genehmigen | B1 | heaks kiitma | atļaut |
| J783264 | der Mieter | B1 | üürnik | īrnieks |
| J223513 | die Metropole | B1 | suurlinn | metropole |
| J135650 | öfter | B1 | sagedamini | biežāk |
| J949447 | wohl | B1 | vist | laikam |
| J720111 | die Theorie | B1 | teooria | teorija |
| J248861 | der Faktor | B1 | tegur | faktors |
| J855406 | spüren | B1 | tundma | sajust |
| J862376 | jeweils | B1 | iga kord | katrreiz |
| J663083 | der Geldautomat | B1 | sularahaautomaat | bankomāts |
| J302267 | der Beleg | B1 | kviitung | čeks |
| J623268 | zahlreich | B1 | arvukas | daudzi |
| J267954 | maximal | B1 | maksimaalselt | maksimāli |
| J894605 | die DVD | B1 | DVD | DVD |
| J148217 | die Aushilfe | B1 | ajutine töötaja | palīgstrādnieks |
| J281634 | die Türkei | B1 | Türgi | Turcija |
| J347442 | die Zeugin | B1 | tunnistaja | lieciniece |
| J972152 | begrenzt | B1 | piiratud | ierobežots |
| J846285 | das Hühnchen | B1 | kana | cālis |
| J968985 | die Ausgabe | B1 | väljaanne | izdevums |
| J527363 | das Mineralwasser | B1 | mineraalvesi | minerālūdens |
| J896115 | die Personalien | B1 | isikuandmed | personas dati |
| J253693 | der Gehsteig | B1 | kõnnitee | ietve |
| J359915 | der Kloß | B1 | klimp | klimpa |
| J640649 | der Pfleger | B1 | hooldaja | kopējs |
| J704108 | städtisch | B1 | linna | pilsētas |
| J308392 | die Vollzeit | B1 | täistööaeg | pilna slodze |
| J212779 | der Sozialarbeiter | B1 | sotsiaaltöötaja | sociālais darbinieks |
| J319993 | die Überweisung | B1 | ülekanne | pārskaitījums |
| J939832 | inklusive | B1 | kaasa arvatud | ieskaitot |
| J936984 | twittern | B1 | säutsuma | tvītot |
| J147675 | die Überstunde | B1 | ületunnitöö | virsstunda |
| J411920 | die Software | B1 | tarkvara | programmatūra |
| J315340 | Wunder | B1 | ime | brīnums |
| J720400 | die Technologie | B1 | tehnoloogia | tehnoloģija |
| J433246 | die Veranstaltung | B1 | üritus | pasākums |
| J326575 | Medien | B1 | meedia | plašsaziņas līdzekļi |
| J917472 | der Abfalleimer | B1 | prügikast | atkritumu tvertne |
| J235619 | die Diskothek | B1 | diskoteek | diskotēka |
| J554829 | dekorieren | B1 | kaunistama | dekorēt |
| J499739 | anerkennen | B1 | tunnustama | atzīt |
| J149451 | der Verbrecher | B1 | kurjategija • noziedznieks | noziedznieks |
| J818864 | die Show | B1 | show | šovs |
| J483204 | neulich | B1 | hiljuti | nesen |
| J692900 | sinnvoll | B1 | mõttekas | jēgpilns |
| J400972 | die Realität | B1 | tegelikkus | realitāte |
| J925007 | die Distanz | B1 | vahemaa | attālums |
| J175449 | das Wörterbuch | B1 | sõnaraamat | vārdnīca |
| J374358 | national | B1 | rahvuslik | nacionāls |
| J380576 | tippen | B1 | trükkima | rakstīt (uz tastatūras) |
| J776053 | die Statistik | B1 | statistika | statistika |
| J899015 | die Planung | B1 | planeerimine | plānošana |
| J770405 | abmachen | B1 | kokku leppima | vienoties |
| J255248 | die Mittelschule | B1 | keskkool | vidusskola |
| J721187 | finanziell | B1 | rahaline | finansiāls |
| J541291 | regional | B1 | piirkondlik | reģionāls |
| J107229 | der Notruf | B1 | hädaabikõne | ārkārtas izsaukums |
| J156190 | das Haustier | B1 | lemmikloom | mājdzīvnieks |
| J449334 | tagsüber | B1 | päeval | dienā |
| J865283 | virtuell | B1 | virtuaalne | virtuāls |
| J367907 | wütend | B1 | vihane | nikns |
| J117947 | flexibel | B1 | paindlik | elastīgs |
| J351219 | realistisch | B1 | realistlik | reālistisks |
| J201679 | der Ukrainer | B1 | ukrainlane | ukrainis |
| J890619 | die Fitness | B1 | fitness | fitness |
| J150695 | Tierpark | B1 | loomaaed | zooloģiskais dārzs |
| J910130 | der Alltag | B1 | argipäev | ikdiena |
| J191808 | der Einbruch | B1 | sissemurdmine | ielaušanās |
| J718547 | der Kontinent | B1 | manner | kontinents |
| J200157 | die Unterstützung | B1 | toetus | atbalsts |
| J793376 | ängstlich | B1 | kartlik | bailīgs |
| J256484 | der Ingenieur | B1 | insener | inženieris |
| J380284 | überprüfen | B1 | sõnaraamat | pārbaudīt |
| J130589 | schick | B1 | elegantne | elegants |
| J712612 | befriedigend | B1 | rahuldav | apmierinošs |
| J248968 | der Bundestag | B1 | Liidupäev | Bundestāgs |
| J741250 | das Erlebnis | B1 | elamus | piedzīvojums |
| J377618 | der Unternehmer | B1 | ettevõtja | uzņēmējs |
| J187372 | selber | B1 | ise | pats |
| J618135 | ansprechen | B1 | kõnetama | uzrunāt |
| J681557 | mittags | B1 | lõuna ajal | pusdienlaikā |
| J722537 | die Kneipe | B1 | kõrts | krogs |
| J387287 | zerstören | B1 | hävitama | iznīcināt |
| J420821 | gucken | B1 | vaatama | skatīties |
| J443838 | die Wirkung | B1 | mõju | iedarbība |
| J410802 | die Unterlagen | B1 | dokumendid | dokumenti |
| J163168 | farbig | B1 | värviline | krāsains |
| J977071 | passiv | B1 | passiivne | pasīvs |
| J350835 | die Broschüre | B1 | brošüür | brošūra |
| J118476 | die Zahncreme | B1 | hambapasta | zobu pasta |
| J617432 | der Anspruch | B1 | nõue | prasība |
| J968395 | das Hilfsmittel | B1 | abivahend | palīglīdzeklis |
| J423100 | wiederholt | B1 | korduvalt | atkārtoti |
| J153127 | die Grafik | B1 | graafika | grafika |
| J792849 | der Zeuge | B1 | tunnistaja | liecinieks |
| J478222 | die Fantasie | B1 | keskkonnakaitse | fantāzija |
| J358494 | installieren | B1 | installima | instalēt |
| J911060 | der Tagesablauf | B1 | päevakava | dienas kārtība |
| J299577 | ausrichten | B1 | edasi andma | nodot (ziņu) |
| J384067 | vermissen | B1 | igatsema | ilgoties |
| J392956 | kopieren | B1 | kopeerima | kopēt |
| J902031 | ausländisch | B1 | välismaine | ārzemju |
| J976859 | der Rechner | B1 | arvuti | dators |
| J552099 | zelten | B1 | tulevane | dzīvot teltī |
| J714062 | spätestens | B1 | hiljemalt | vēlākais |
| J453179 | jederzeit | B1 | igal ajal | jebkurā laikā |
| J272865 | die Rückmeldung | B1 | tagasiside | atgriezeniskā saite |
| J792690 | der/die Kranke | B1 | haige | slimnieks |
| J970581 | der Metzger | B1 | lihunik | miesnieks |
| J810977 | auseinander | B1 | lahku | šķirti |
| J364685 | das Verständnis | B1 | mõistmine | sapratne |
| J656763 | der Manager | B1 | juht | menedžeris |
| J202473 | digital | B1 | digitaalne | digitāls |
| J692178 | viertens | B1 | neljandaks | ceturtkārt |
| J500565 | umso | B1 | seda enam | jo |
| J322284 | die Einzahlung | B1 | sissemakse | iemaksa |
| J963094 | der Killer | B1 | tapja | slepkava |
| J711076 | die Recherche | B1 | uurimus | izpēte |
| J621119 | das Modul | B1 | moodul | modulis |
| J294168 | die Trennung | B1 | lahkuminek | šķiršanās |
| J586434 | die Badewanne | B1 | vann | vanna |
| J194592 | hupen | B1 | signaali andma | taurēt |
| J337215 | die Zutaten | B1 | koostisosad | sastāvdaļas |
| J558637 | das Steak | B1 | steik | steiks |
| J895905 | nirgendwo | B1 | mitte kuskil | nekur |
| J503815 | pauschal | B1 | kogusumma | kopumā |
| J353278 | der Trend | B1 | suundumus | tendence |
| J964473 | das Kraftfahrzeug | B1 | mootorsõiduk | mehāniskais transportlīdzeklis |
| J431795 | die Enttäuschung | B1 | pettumus | vilšanās |
| J195316 | korrigieren | B1 | parandama | labot |
| J570408 | die Teilzeit | B1 | osaline tööaeg | nepilna slodze |
| J967368 | die Betriebsrätin | B1 | töönõukogu liige | uzņēmuma padomes locekle |
| J228172 | live | B1 | otse | tiešraidē |
| J668732 | das Abo | B1 | tellimus | abonements |
| J848506 | die Migration | B1 | ränne | migrācija |
| J391423 | wirken | B1 | mõjuma | iedarboties |
| J997071 | die Wiederholung | B1 | kordamine | atkārtojums |
| J527435 | die Reservierung | B1 | broneering | rezervācija |
| J578313 | taub | B1 | kurt | kurls |
| J899851 | die Akademie | B1 | akadeemia | akadēmija |
| J707361 | der Hersteller | B1 | tootja | ražotājs |
| J287875 | die Methode | B1 | meetod | metode |
| J435446 | konservativ | B1 | konservatiivne | konservatīvs |
| J311391 | die Konkurrenz | B1 | konkurents | konkurence |
| J662363 | die Übersetzung | B1 | tõlge | tulkojums |
| J644480 | die Entscheidung | B1 | otsus | lēmums |
| J565654 | das Mountainbike | B1 | maastikuratas | kalnu velosipēds |
| J235496 | die Mobilität | B1 | liikuvus | mobilitāte |
| J294669 | die City | B1 | kesklinn | pilsētas centrs |
| J119366 | die Terrasse | B1 | terrass | terase |
| J260304 | unheimlich | B1 | õudne | baismīgs |
| J196980 | abonnieren | B1 | tellima | abonēt |
| J203868 | der Übersetzer | B1 | tõlkija | tulkotājs |
| J687705 | die Einzahlung | B1 | talletus | iemaksa |
| J646629 | die Fortbildung | B1 | täiendkoolitus | kvalifikācijas celšana |
| J721469 | ansprechen | B1 | suveniir | uzrunāt |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J931517 | das Buffet | B1 | rootsi laud | bufete |
| J179970 | feucht | B1 | niiske | mitrs |
| J784849 | die Zeile | B1 | rida | rinda |
| J739546 | zugehen | B1 | toimuma | notikt |
| J341445 | sämtliche | B1 | kõik | visi |
| J901599 | einschließlich | B1 | kaasa arvatud | ieskaitot |
| J838870 | die Fortsetzung | B1 | jätk | turpinājums |
| J450847 | der Song | B1 | laul | dziesma |
| J686133 | abwärts | B1 | allapoole | lejup |
| J718863 | anzeigen | B1 | politseisse teatama | ziņot (policijai) |
| J664658 | das Golf | B1 | hull | golfs |
| J935658 | speziell | B1 | eriline | īpašs |
| J318308 | fällig | B1 | tasumisele kuuluv | maksājams |
| J877054 | der Verlierer | B1 | kaotaja | zaudētājs |
| J969144 | der Profi | B1 | professionaal | profesionālis |
| J408117 | der Lerner | B1 | õppija | apguvējs |
| J725149 | die Kindertagesstätte | B1 | lasteaed | bērnudārzs |
| J358796 | die Überzeugung | B1 | veendumus | pārliecība |
| J701070 | das Zertifikat | B1 | sertifikaat | sertifikāts |
| J714131 | ausreichend | B1 | piisav | pietiekams |
| J956646 | die Reklame | B1 | reklaam | reklāma |
| J213465 | die Wolle | B1 | vill | vilna |
| J335447 | violett | B1 | violetne | violets |
| J583055 | der Intensivkurs | B1 | intensiivkursus | intensīvais kurss |
| J831090 | die Wirtschaft | B1 | majandus | saimniecība |
| J715002 | selber | B1 | itse | pats |
| J457173 | der Bauernhof | B1 | talu | lauku sēta |
| J520384 | das Girokonto | B1 | arvelduskonto | norēķinu konts |
| J952023 | der Spot | B1 | reklaamklipp | reklāmas klips |
| J166342 | ausdrucken | B1 | tulostaa | izdrukāt |
| J607009 | traditionell | B1 | traditsiooniline | tradicionāls |
| J954359 | die Gitarre | B1 | kitarr | ģitāra |
| J519653 | das Souvenir | B1 | suveniir • suvenīrs | suvenīrs |
| J951141 | der Hausmeister | B1 | majahoidja | apsaimniekotājs |
| J721099 | interkulturell | B1 | kultuuridevaheline | starpkultūru |
| J878559 | der Lift | B1 | lift | lifts |
| J247716 | der Einbrecher | B1 | sissemurdja | kramplauzis |
| J716272 | das Alphabet | B1 | tähestik | alfabēts |
| J666040 | theoretisch | B1 | teoreetiline | teorētisks |
| J413714 | die Zahncreme | B1 | vähendama | zobu pasta |
| J293970 | zugänglich | B1 | ligipääsetav | pieejams |
| J414894 | der Rechner | B1 | klõps | dators |
| J312322 | ernsthaft | B1 | tõsine | nopietns |
| J564583 | geschieden | B1 | lahutatud | šķīries |
| J739272 | der/die Tote | B1 | surnu | mirušais |
| J603132 | der Friede | B1 | rahu | miers |
| J607649 | zuordnen | B1 | vastavusse viima | piekārtot |
| J696739 | die Ausnahme | B1 | erand | izņēmums |
| J473959 | vorne | B1 | ees | priekšā |
| J176662 | die Uniform | B1 | vormiriietus | uniforma |
| J389492 | konsumieren | B1 | tarbima | patērēt |
| J287467 | aufschreiben | B1 | üles kirjutama | pierakstīt |
| J488684 | hinweisen | B1 | viitama | norādīt |
| J862268 | die Unterhaltung | B1 | vestlus | saruna |
| J453731 | garantieren | B1 | garanteerima | garantēt |
| J457527 | die Präsentation | B1 | esitlus | prezentācija |
| J751391 | der Wirt | B1 | tankima | krodzinieks |
| J460085 | zentral | B1 | keskne | centrāls |
| J633885 | der Wohnort | B1 | elukoht | dzīvesvieta |
| J443803 | voraussichtlich | B1 | eeldatavasti | paredzams |
| J952878 | der Klick | B1 | klõps | klikšķis |
| J489397 | das Waschmittel | B1 | pesupulber | mazgāšanas līdzeklis |
| J508944 | die Vermittlung | B1 | vahendamine | starpniecība |
| J609541 | das Kennzeichen | B1 | numbrimärk | numura zīme |
| J582357 | die Bestätigung | B1 | kinnitus | apstiprinājums |
| J214376 | das Studio | B1 | stuudio | studija |
| J278009 | die Übernachtung | B1 | ööbimine | nakšņošana |
| J602777 | nützen | B1 | kasulik olema | noderēt |
| J327168 | der/das Terminal | B1 | terminal | terminālis |
| J884527 | schminken | B1 | end meikima | grimēties |
| J391942 | der Nationalfeiertag | B1 | riigipüha | valsts svētki |
| J896642 | irgendwann | B1 | kunagi | kādreiz |
| J752050 | die Erhöhung | B1 | tõus | paaugstinājums |
| J815925 | das Sandwich | B1 | stjuard | sviestmaize |
| J758497 | die Lehrstelle | B1 | õpipoisikoht | mācekļa vieta |
| J395031 | anschnallen | B1 | turvavööd kinnitama | piesprādzēties |
| J375215 | zuschauen | B1 | pealt vaatama | skatīties |
| J661456 | das Zeichen | B1 | märk | zīme |
| J722645 | die Verabredung | B1 | kohtumine | tikšanās |
| J165201 | abheben | B1 | välja võtma | izņemt (naudu) |
| J950183 | Daten | B1 | andmed | dati |
| J265652 | betrunken | B1 | purjus | piedzēries |
| J720819 | der Ketschup | B1 | ketšup | kečups |
| J981660 | die Übersetzung | B1 | tõlge • tulkojums | tulkojums |
| J475372 | die Arbeitsstelle | B1 | töökoht | darbavieta |
| J565549 | staubsaugen | B1 | tolmu imema | sūkt putekļus |
| J517427 | der Knödel | B1 | klimp | klimpa |
| J194397 | verschmutzen | B1 | saastama | piesārņot |
| J877535 | ukrainisch | B1 | ukraina | ukraiņu |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J586652 | aufbewahren | B2 | hoidma | glabāt |
| J675856 | die Wurzel | B2 | juur | sakne |
| J419624 | woran | B2 | millele | pie kā |
| J530261 | der Anfall | B2 | hoog | lēkme |
| J938073 | das Tagebuch | B2 | päevik | dienasgrāmata |
| J462555 | ducken | B2 | küürutama | pieliekties |
| J710444 | der Flecken | B2 | plekk | traips |
| J954165 | der Raub | B2 | röövimine | laupīšana |
| J339552 | besagen | B2 | tähendama | nozīmēt |
| J193661 | die Strategie | B2 | strateegia | stratēģija |
| J885841 | der Japaner | B2 | jaapanlane | japānis |
| J458285 | die Wanze | B2 | lutikas | blakts |
| J244645 | vorgeben | B2 | teesklema | izlikties |
| J236799 | benommen | B2 | uimane | apdullis |
| J392691 | amerikanisch | B2 | ameerika | amerikāņu |
| J693386 | der Diamant | B2 | teemant | dimants |
| J143589 | die Heiligkeit | B2 | pühadus | svētums |
| J341326 | die Sicht | B2 | nähtavus | redzamība |
| J596212 | reinziehen | B2 | sisse tõmbama | ievilkt |
| J520736 | mittlerweile | B2 | sillä välin | pa to laiku |
| J777702 | griechisch | B2 | kreeka | grieķu |
| J851835 | der Hit | B2 | hitt | hits |
| J252502 | nachsehen | B2 | järele vaatama | pārbaudīt |
| J570795 | die Episode | B2 | episood | sērija |
| J816917 | involvieren | B2 | kaasama | iesaistīt |
| J256987 | auflegen | B2 | toru ära panema | nolikt klausuli |
| J867907 | der Abdruck | B2 | jäljend | nospiedums |
| J979671 | voreilig | B2 | kiirustav | pārsteidzīgs |
| J584811 | die Statue | B2 | kuju | statuja |
| J153763 | der Fang | B2 | saak | loms |
| J267744 | vorerst | B2 | esialgu | pagaidām |
| J574722 | die Version | B2 | versioon | versija |
| J943766 | die Fee | B2 | keiju | feja |
| J610523 | nachsehen | B2 | kaabakas | pārbaudīt |
| J429271 | die Perle | B2 | pärl | pērle |
| J988103 | die Invasion | B2 | invasioon | iebrukums |
| J611794 | ausrasten | B2 | endast välja minema | zaudēt savaldību |
| J953766 | stundenlang | B2 | tundide kaupa | stundām ilgi |
| J151939 | entgehen | B2 | pääsema | izvairīties |
| J133230 | spanisch | B2 | hispaania | spāņu |
| J484657 | klarmachen | B2 | itsitama | izskaidrot |
| J700676 | anspannen | B2 | pingutama | sasprindzināt |
| J543800 | loslegen | B2 | alustama | ķerties klāt |
| J630577 | englisch | B2 | inglise | angļu |
| J696956 | misstrauisch | B2 | umbusklik | neuzticīgs |
| J867559 | der Premierminister | B2 | peaminister | premjerministrs |
| J732167 | die Unschuld | B2 | süütus | nevainība |
| J901554 | zerbrechen | B2 | purunema | saplīst |
| J197892 | der Pool | B2 | bassein | baseins |
| J879059 | vorgehen | B2 | toimima | rīkoties |
| J504151 | der Charme | B2 | viehätysvoima | šarms |
| J530104 | tragisch | B2 | traagiline | traģisks |
| J740054 | deaktivieren | B2 | deaktiveerima | deaktivizēt |
| J274937 | herumlaufen | B2 | ringi jooksma | staigāt apkārt |
| J852048 | dahinter | B2 | selle taga | aiz tā |
| J394005 | mexikanisch | B2 | mehhiko | meksikāņu |
| J625043 | verleihen | B2 | laenama | aizdot |
| J204923 | die Villa | B2 | depressioon | villa |
| J380559 | pennen | B2 | põõnama | gulēt (sarunvalodā) |
| J202458 | der Tiger | B2 | tiiger | tīģeris |
| J843857 | der Verlass | B2 | usaldusväärsus | paļaušanās |
| J846599 | kassieren | B2 | sisse nõudma | iekasēt |
| J390384 | pur | B2 | puhas | tīrs |
| J260269 | nirgendwohin | B2 | mitte kuhugi | nekur |
| J939358 | der Hintern | B2 | tagumik | dibens |
| J873666 | der Zugriff | B2 | juurdepääs | piekļuve |
| J984878 | die Funktion | B2 | funktsioon | funkcija |
| J520007 | hinsetzen | B2 | istuma | apsēsties |
| J998917 | nee | B2 | ei | nē |
| J311009 | ausstehen | B2 | sallima | ciest |
| J935587 | das Zeug | B2 | kraam | lietas |
| J170142 | der Kommissar | B2 | komissar | komisārs |
| J444889 | einfangen | B2 | kinni püüdma | noķert |
| J159141 | umlegen | B2 | ümber paigutama | nolikt (citādi) |
| J668771 | abschneiden | B2 | ära lõikama | nogriezt |
| J846937 | reingehen | B2 | sisse minema | ieiet iekšā |
| J218624 | wovor | B2 | mille eest | no kā |
| J302004 | der Admiral | B2 | admiral | admirālis |
| J320038 | der Whisky | B2 | viski | viskijs |
| J483736 | der Single | B2 | vallaline | neprecēts cilvēks |
| J132237 | anfassen | B2 | puudutama | pieskarties |
| J328489 | der Marsch | B2 | marss | maršs |
| J935598 | der Flieger | B2 | lennuk | lidmašīna |
| J408350 | katholisch | B2 | katoliku | katolisks |
| J575717 | hinrichten | B2 | hukkama | sodīt ar nāvi |
| J934858 | durchstehen | B2 | vastu pidama | izturēt |
| J754603 | der Stopp | B2 | stopp | stop |
| J110152 | das Angesicht | B2 | pale | seja |
| J953165 | der Berliner | B2 | berliinlane | berlīnietis |
| J486347 | weggehen | B2 | ära minema | aiziet |
| J449077 | fies | B2 | alatu | nejauks |
| J867017 | vermasseln | B2 | ära käkkima | sabojāt |
| J861371 | absehen | B2 | ette nägema | paredzēt |
| J779876 | die Trompete | B2 | trompet | trompete |
| J726645 | wissenschaftlich | B2 | teaduslik | zinātnisks |
| J336572 | der Kardinal | B2 | kardinal • kardināls | kardināls |
| J463292 | enorm | B2 | tohutu | milzīgs |
| J332373 | schwedisch | B2 | rootsi | zviedru |
| J116887 | erneut | B2 | uuesti | atkal |
| J157677 | schubsen | B2 | tõukama | pagrūst |
| J222972 | betreten | B2 | sisenema | ieiet |
| J656885 | christlich | B2 | kristlik | kristīgs |
| J424859 | weitergeben | B2 | edasi andma | nodot tālāk |
| J401388 | registrieren | B2 | registreerima | reģistrēt |
| J253148 | der Zivilist | B2 | tsiviilisik | civiliedzīvotājs |
| J412026 | das Geschrei | B2 | karjumine | kliegšana |
| J408534 | die Bande | B2 | jõuk | banda |
| J221397 | der Mandant | B2 | klient | klients (advokāta) |
| J470605 | die Predigt | B2 | jutlus | sprediķis |
| J531605 | der Leutnant | B2 | leitnant | leitnants |
| J949220 | der Baron | B2 | parun | barons |
| J262439 | wiedergutmachen | B2 | heastama | izlabot |
| J854385 | der/das Safe | B2 | seif | seifs |
| J768163 | der Pudel | B2 | puudel | pūdelis |
| J530959 | der Assistent | B2 | assistent | asistents |
| J401740 | rausgehen | B2 | välja minema | iziet ārā |
| J796704 | woraus | B2 | millest | no kā |
| J928016 | der Champion | B2 | meister | čempions |
| J141025 | die Website | B2 | veebisait | tīmekļa vietne |
| J221240 | fesseln | B2 | kinni siduma | sasiet |
| J634318 | der Cent | B2 | sent | cents |
| J990511 | das Budget | B2 | eelarve | budžets |
| J958002 | worauf | B2 | millele | uz ko |
| J702122 | infizieren | B2 | nakatama | inficēt |
| J584527 | anonym | B2 | anonüümne | anonīms |
| J316685 | die Zeremonie | B2 | tseremoonia | ceremonija |
| J525306 | der Angreifer | B2 | ründaja | uzbrucējs |
| J726782 | der Pool | B2 | metsavaht | baseins |
| J555492 | heikel | B2 | arkaluonteinen | delikāts |
| J637264 | der Trank | B2 | jook | dzēriens |
| J597014 | charmant | B2 | võluv | burvīgs |
| J925280 | die Einsamkeit | B2 | üksindus | vientulība |
| J472396 | der Ranger | B2 | metsavaht | mežsargs |
| J611770 | der Bischof | B2 | piiskop | bīskaps |
| J827455 | schnallen | B2 | jagama | saprast (sarunvalodā) |
| J210316 | weswegen | B2 | miks | kāpēc |
| J328735 | fertigmachen | B2 | valmis tegema | pabeigt |
| J470150 | das Biest | B2 | elajas | zvērs |
| J947078 | zehn | B2 | kümme | desmit |
| J764798 | absehen | B2 | ennakoida | paredzēt |
| J944813 | hopp | B2 | hopp | hop |
| J786176 | durchsuchen | B2 | läbi otsima | pārmeklēt |
| J110880 | ruinieren | B2 | rikkuma | sabojāt |
| J620991 | beeindrucken | B2 | muljet avaldama | atstāt iespaidu |
| J601784 | russisch | B2 | vene | krievu |
| J595055 | die Chemikalie | B2 | kemikaal | ķīmiska viela |
| J370075 | wegnehmen | B2 | ära võtma | atņemt |
| J502452 | mies | B2 | kehv | slikts |
| J287244 | klammern | B2 | klammerduma | pieķerties |
| J536442 | bewusstlos | B2 | teadvuseta | bezsamaņā |
| J144391 | die Lektion | B2 | õppetund | mācība |
| J982817 | das Nickerchen | B2 | uinak | snauda |
| J614102 | naiv | B2 | naiivne | naivs |
| J568359 | der Abschaum | B2 | põhjasaast | padibenes |
| J202342 | der Herzinfarkt | B2 | südameinfarkt | infarkts |
| J153103 | stellvertretend | B2 | asendav | vietnieka |
| J402012 | der Sultan | B2 | sultan | sultāns |
| J618322 | apropos | B2 | muide | starp citu |
| J559385 | leidenschaftlich | B2 | kirglik | kaislīgs |
| J309615 | ermorden | B2 | mõrvama | noslepkavot |
| J254057 | der Terrorist | B2 | terrorist | terorists |
| J617961 | auslassen | B2 | välja jätma | izlaist |
| J940067 | anstarren | B2 | põrnitsema | blenzt |
| J608229 | die Patrouille | B2 | patrull | patruļa |
| J578000 | vormachen | B2 | ette näitama | parādīt priekšā |
| J435642 | heulen | B2 | nutma | raudāt |
| J727446 | das Privileg | B2 | privileeg | privilēģija |
| J744664 | kichern | B2 | itsitama | ķiķināt |
| J209690 | auffinden | B2 | leidma | atrast |
| J537079 | irgend | B2 | mingi | kaut |
| J892515 | betteln | B2 | kerjama | ubagot |
| J240136 | der Diener | B2 | teener | kalps |
| J510913 | ausrechnen | B2 | välja arvutama | aprēķināt |
| J699482 | die Enge | B2 | kitsikus | šaurība |
| J678431 | der Gouverneur | B2 | kuberner | gubernators |
| J177282 | der Brite | B2 | britt | brits |
| J948041 | bewirken | B2 | põhjustama | panākt |
| J756939 | rausholen | B2 | välja tooma | izvilkt ārā |
| J126591 | die Mama | B2 | ema | mamma |
| J151618 | die Klippe | B2 | kalju | klints |
| J520779 | der Nachtisch | B2 | magustoit | deserts |
| J623628 | elektronisch | B2 | elektrooniline | elektronisks |
| J232238 | andermal | B2 | teine kord | citreiz |
| J812829 | die Bestie | B2 | elajas | zvērs |
| J466268 | der Teddy | B2 | mängukaru | rotaļu lācītis |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J996767 | der Ritter | B2 | rüütel | bruņinieks |
| J495267 | immerhin | B2 | siiski | tomēr |
| J678672 | hoffnungslos | B2 | lootusetu | bezcerīgs |
| J987199 | aufdecken | B2 | paljastama | atklāt |
| J154005 | der Aufstand | B2 | ülestõus | sacelšanās |
| J499540 | stattdessen | B2 | selle asemel | tā vietā |
| J423998 | homosexuell | B2 | homoseksuaalne | homoseksuāls |
| J655241 | durchziehen | B2 | lõpuni viima | novest līdz galam |
| J897175 | aufsteigen | B2 | tõusma | pacelties |
| J772355 | der/das Alien | B2 | avaruusolio | citplanētietis |
| J656057 | die Logik | B2 | loogika | loģika |
| J126069 | pinkeln | B2 | pissima | čurāt |
| J498264 | der Prophet | B2 | prohvet | pravietis |
| J235635 | logisch | B2 | loogiline | loģisks |
| J384717 | der Riese | B2 | hiiglane | milzis |
| J300862 | wiederhaben | B2 | tagasi saama | dabūt atpakaļ |
| J997406 | die Pasta | B2 | pasta | pasta (makaroni) |
| J754718 | hingehen | B2 | sinna minema | aiziet turp |
| J568483 | der Ermittler | B2 | uurija | izmeklētājs |
| J336429 | der Schwachkopf | B2 | tobu | muļķis |
| J216962 | der Bock | B2 | sokk | āzis |
| J670205 | der Prinz | B2 | prints | princis |
| J776584 | der Scherz | B2 | nali | joks |
| J584231 | vorsprechen | B2 | proovesinemisel käima | noklausīties (aktierim) |
| J362072 | die Konzentration | B2 | keskendumine | koncentrēšanās |
| J117420 | soweit | B2 | niivõrd kui | ciktāl |
| J691192 | heikel | B2 | delikaatne | delikāts |
| J316602 | widerstehen | B2 | vastu panema | pretoties |
| J376287 | zusammenhalten | B2 | kokku hoidma | turēties kopā |
| J387481 | der Teddy | B2 | mängukaru • rotaļu lācītis | rotaļu lācītis |
| J982690 | quasi | B2 | justkui | tā teikt |
| J870757 | die Veranda | B2 | veranda | veranda |
| J764322 | schwindlig | B2 | uimane | reibonīgs |
| J165896 | aufwachsen | B2 | üles kasvama | uzaugt |
| J656506 | bunkern | B2 | varuma | uzkrāt |
| J329231 | der Dolch | B2 | pistoda | duncis |
| J684895 | der Wolf | B2 | hunt | vilks |
| J894858 | scannen | B2 | skannima | skenēt |
| J413754 | die Galaxie | B2 | galaksi | galaktika |
| J284761 | entspannen | B2 | lõõgastuma | atslābināties |
| J847640 | beschneiden | B2 | pügama | apgriezt |
| J833982 | der Tower | B2 | lennujuhtimistorn | vadības tornis |
| J689911 | der Standort | B2 | asukoht | atrašanās vieta |
| J774784 | herrje | B2 | oh sa poiss | ak vai |
| J520832 | wegschicken | B2 | ära saatma | aizsūtīt prom |
| J741195 | wobei | B2 | kusjuures | pie kam |
| J750569 | sichergehen | B2 | veenduma | pārliecināties |
| J244324 | rammen | B2 | rammima | ietriekties |
| J336561 | der Klient | B2 | klient | klients |
| J822367 | einbringen | B2 | sisse tooma | ienest |
| J787353 | das Schwert | B2 | mõõk | zobens |
| J724706 | die Dimension | B2 | mõõde | dimensija |
| J461497 | vorfahren | B2 | ette sõitma | piebraukt |
| J589851 | ergehen | B2 | käsi käima | klāties |
| J714620 | definitiv | B2 | kindlasti | noteikti |
| J603956 | ausbrechen | B2 | põgenema | izbēgt |
| J261954 | die Emotion | B2 | emotsioon | emocija |
| J211941 | der Applaus | B2 | aplaus | aplausi |
| J831001 | piepen | B2 | piiksuma | pīkstēt |
| J520349 | der Astronaut | B2 | astronaut | astronauts |
| J336803 | der Psychopath | B2 | psühhopaat | psihopāts |
| J789397 | die Sirene | B2 | sireen | sirēna |
| J798438 | wund | B2 | hõõrdunud | ievainots |
| J420536 | hierhin | B2 | siia | šurp |
| J783890 | mitfahren | B2 | kaasa sõitma | braukt līdzi |
| J931282 | die Sirene | B2 | sireen • sirēna | sirēna |
| J977146 | derzeit | B2 | praegu | pašlaik |
| J563770 | der Albtraum | B2 | esmaklassiline | murgs |
| J597568 | der Herrgott | B2 | Issand Jumal | Dievs Kungs |
| J111738 | die Kombination | B2 | kombinatsioon | kombinācija |
| J469646 | rauslassen | B2 | välja laskma | izlaist ārā |
| J343733 | die Frequenz | B2 | sagedus | frekvence |
| J428658 | reinlegen | B2 | alt vedama | piemānīt |
| J641752 | der Coach | B2 | treener | treneris |
| J792007 | ausdenken | B2 | välja mõtlema | izdomāt |
| J868442 | der Chinese | B2 | hiinlane | ķīnietis |
| J868998 | der Spinner | B2 | hull | trakulis |
| J616071 | albern | B2 | totter | muļķīgs |
| J510245 | wiedererkennen | B2 | ära tundma | atpazīt |
| J350955 | reinziehen | B2 | robot | ievilkt |
| J662721 | weltweit | B2 | kogu maailmas | pasaulē |
| J301429 | abhauen | B2 | jalga laskma | aizlaisties |
| J779874 | der Besitz | B2 | vara | īpašums |
| J532965 | der Hai | B2 | hai | haizivs |
| J676023 | herbringen | B2 | siia tooma | atnest šurp |
| J345701 | eiskalt | B2 | jääkülm | ledusauksts |
| J239677 | das Profil | B2 | profiil | profils |
| J367563 | geheimnisvoll | B2 | salapärane | noslēpumains |
| J615212 | recherchieren | B2 | uurima | pētīt |
| J923364 | die Flagge | B2 | lipp | karogs |
| J290715 | wundervoll | B2 | imeline | brīnišķīgs |
| J931653 | genetisch | B2 | geneetiline | ģenētisks |
| J234957 | bereithalten | B2 | valmis hoidma | turēt gatavībā |
| J755669 | beichten | B2 | pihtima | izsūdzēt grēkus |
| J338646 | der Impuls | B2 | impulss | impulss |
| J913207 | der Knecht | B2 | sulane | kalps |
| J431094 | weiterleben | B2 | edasi elama | dzīvot tālāk |
| J403840 | durchgeknallt | B2 | segane | sajucis |
| J299590 | zur | B2 | juurde | uz (zu + der) |
| J147944 | zart | B2 | õrn | maigs |
| J534685 | davonkommen | B2 | pääsema | izsprukt |
| J225055 | der Zauberer | B2 | võlur | burvis |
| J471500 | anspannen | B2 | Issand Jumal | sasprindzināt |
| J218546 | fernhalten | B2 | eemal hoidma | turēt pa gabalu |
| J893463 | das Archiv | B2 | arhiiv | arhīvs |
| J997772 | einbauen | B2 | sisse ehitama | iebūvēt |
| J140260 | die Suite | B2 | sviit | luksusnumurs |
| J504506 | das Ego | B2 | ego | ego |
| J954569 | der Sumpf | B2 | soo | purvs |
| J727993 | der General | B2 | kindral | ģenerālis |
| J817579 | der Donut | B2 | sõõrik | virtulis |
| J755868 | heimkommen | B2 | koju tulema | pārnākt mājās |
| J360391 | psychologisch | B2 | psühholoogiline | psiholoģisks |
| J559604 | aufgrund | B2 | tõttu | sakarā ar |
| J978762 | der Eindringling | B2 | sissetungija | iebrucējs |
| J802138 | das Halloween | B2 | halloween • Helovīns | Helovīns |
| J577622 | erstmal | B2 | kõigepealt | vispirms |
| J266098 | diesmal | B2 | seekord | šoreiz |
| J413669 | der Mythos | B2 | müüt | mīts |
| J670720 | lausig | B2 | kehv | nožēlojams |
| J140122 | die Legende | B2 | legend • leģenda | leģenda |
| J742084 | das Experiment | B2 | katse | eksperiments |
| J583943 | der Butler | B2 | ülemteener | sulainis |
| J118891 | der Kommandant | B2 | komandant | komandieris |
| J928540 | unfassbar | B2 | uskumatu | neaptverams |
| J715195 | unsichtbar | B2 | nähtamatu | neredzams |
| J501201 | das Anwesen | B2 | mõis | muiža |
| J322740 | die Medaille | B2 | medal | medaļa |
| J972009 | der Alkoholiker | B2 | alkohoolik | alkoholiķis |
| J655680 | die Pest | B2 | katk | mēris |
| J236109 | der Kurier | B2 | kuller | kurjers |
| J270700 | verfehlen | B2 | mööda laskma | netrāpīt |
| J326217 | beeindruckend | B2 | muljetavaldav | iespaidīgs |
| J801047 | das Meeting | B2 | koosolek | sanāksme |
| J874523 | hierbei | B2 | seejuures | pie tam |
| J319936 | der Rebell | B2 | mässaja | dumpinieks |
| J361139 | auftreiben | B2 | hankima | sadabūt |
| J289968 | beinhalten | B2 | sisaldama | ietvert |
| J686381 | hegen | B2 | hellitama | lolot |
| J719602 | hinfahren | B2 | sinna sõitma | aizbraukt turp |
| J497352 | zuschlagen | B2 | lööma | iesist |
| J971775 | die Auszeit | B2 | paus | pārtraukums |
| J459494 | auffliegen | B2 | vahele jääma | tikt atklātam |
| J583642 | rummachen | B2 | hyväillä | skūpstīties |
| J905971 | professionell | B2 | professionaalne | profesionāls |
| J536429 | hierherkommen | B2 | siia tulema | atnākt šurp |
| J818576 | der Kaiser | B2 | keiser | ķeizars |
| J630096 | anschreien | B2 | peale karjuma | uzkliegt |
| J606441 | hinkriegen | B2 | hakkama saama | padarīt |
| J971246 | bedrohlich | B2 | ähvardav | draudīgs |
| J132793 | die Crew | B2 | meeskond • apkalpe | apkalpe |
| J107010 | benennen | B2 | nimetama | nosaukt |
| J668381 | das Motiv | B2 | motiiv | motīvs |
| J518370 | der Trip | B2 | reis | brauciens |
| J171745 | zukommen | B2 | lähenema | tuvoties |
| J308516 | besorgt | B2 | mures | norūpējies |
| J409723 | das Timing | B2 | ajastus | laika izvēle |
| J219511 | das Komitee | B2 | komitee | komiteja |
| J396055 | zerrissen | B2 | rebenenud | saplēsts |
| J264729 | die Geisel | B2 | pantvang | ķīlnieks |
| J526508 | moralisch | B2 | moraalne | morāls |
| J273134 | provozieren | B2 | provotseerima | provocēt |
| J975527 | das Schicksal | B2 | saatus | liktenis |
| J892956 | klarmachen | B2 | selgeks tegema | izskaidrot |
| J436671 | verflucht | B2 | neetud | nolādēts |
| J423095 | entschieden | B2 | otsustav | apņēmīgs |
| J650033 | die Karre | B2 | logu | vecs auto |
| J820577 | futtern | B2 | õgima | ēst (sarunvalodā) |
| J252398 | unterliegen | B2 | alla jääma | zaudēt |
| J905119 | der Generator | B2 | generaator | ģenerators |
| J699643 | der Clown | B2 | kloun | klauns |
| J299770 | zurecht | B2 | õigusega | pareizi |
| J943176 | jedermann | B2 | igaüks | ikviens |
| J336947 | die Mafia | B2 | maffia | mafija |
| J367426 | der Priester | B2 | preester | priesteris |
| J591408 | der Knall | B2 | pauk | blīkšķis |
| J848514 | hochgehen | B2 | plahvatama | uzsprāgt |
| J375181 | der Roboter | B2 | robot | robots |
| J733042 | aua | B2 | ai | ai |
| J432843 | krachen | B2 | raksuma | brīkšķēt |
| J350569 | rummachen | B2 | musitama | skūpstīties |
| J289791 | verstorben | B2 | surnud | miris |
| J386968 | hinbringen | B2 | viima | aiznest |
| J828167 | vergeben | B2 | andestama | piedot |
| J158552 | die Drohne | B2 | droon | drons |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J823831 | neidisch | B2 | boss | skaudīgs |
| J297939 | einzigartig | B2 | ainulaadne | unikāls |
| J462793 | der Teufel | B2 | kurat | velns |
| J669558 | reinlassen | B2 | sisse laskma | ielaist |
| J867575 | die Parade | B2 | paraad | parāde |
| J360594 | evakuieren | B2 | evakueerima | evakuēt |
| J308634 | erstellen | B2 | koostama | izveidot |
| J543168 | die Melodie | B2 | meloodia | melodija |
| J122997 | nochmal | B2 | veel kord | vēlreiz |
| J103069 | das Pony | B2 | poni | ponijs |
| J773762 | reichlich | B2 | rikkalik | bagātīgs |
| J855819 | der Knast | B2 | vangla | cietums |
| J515528 | das Set | B2 | komplekt | komplekts |
| J131988 | der Feigling | B2 | argpüks | gļēvulis |
| J695579 | gigantisch | B2 | hiiglaslik | gigantisks |
| J731421 | ihretwegen | B2 | tema pärast | viņas dēļ |
| J330911 | der Check | B2 | kontroll | pārbaude |
| J359463 | talentiert | B2 | andekas | talantīgs |
| J128615 | magisch | B2 | maagiline | maģisks |
| J809023 | die Kompanie | B2 | komppania | rota |
| J849977 | irgendwer | B2 | keegi | kāds |
| J959281 | die Phase | B2 | faas | fāze |
| J846219 | das Visier | B2 | sihik | tēmeklis |
| J687193 | die Option | B2 | valik | iespēja |
| J246452 | der Wurm | B2 | uss | tārps |
| J212084 | klappern | B2 | kolisema | klabēt |
| J656741 | entfernt | B2 | kauge | attāls |
| J914678 | zusammenarbeiten | B2 | koostööd tegema | sadarboties |
| J981236 | der Sektor | B2 | sektor | sektors |
| J845640 | anfahren | B2 | otsa sõitma | uzbraukt |
| J700463 | zusammenbrechen | B2 | kokku varisema | sabrukt |
| J412451 | ausprobieren | B2 | proovima | izmēģināt |
| J234200 | der Thron | B2 | troon | tronis |
| J991345 | ausliefern | B2 | välja andma | izdot |
| J389185 | der Spion | B2 | spioon | spiegs |
| J348987 | vergraben | B2 | maha matma | aprakt |
| J619496 | definieren | B2 | defineerima | definēt |
| J475514 | davonlaufen | B2 | ära jooksma | aizbēgt |
| J625184 | widerfahren | B2 | juhtuma • notikt | notikt (ar kādu) |
| J585976 | verbannen | B2 | pagendama | izraidīt |
| J417325 | identisch | B2 | identne | identisks |
| J771017 | die Info | B2 | info | informācija |
| J203922 | das Gebiss | B2 | hambad | zobi |
| J202377 | verschonen | B2 | säästma | saudzēt |
| J554804 | bluffen | B2 | bluffima | blefot |
| J283159 | igitt | B2 | äkk | fui |
| J294565 | die Zigarre | B2 | sigar | cigārs |
| J153039 | die Ehrlichkeit | B2 | ausus | godīgums |
| J278558 | der Euro | B2 | euro | eiro |
| J655599 | ausfindig | B2 | üles leidma | atrodams (ausfindig machen) |
| J629815 | die Fee | B2 | haldjas | feja |
| J780919 | der Deal | B2 | tehing | darījums |
| J245880 | der Revolver | B2 | revolver | revolveris |
| J383458 | der Chauffeur | B2 | autojuht | šoferis |
| J142860 | der Farmer | B2 | farmer | fermeris |
| J247492 | loswerden | B2 | lahti saama | tikt vaļā |
| J801641 | drauf | B2 | peal | virsū |
| J259417 | sicherlich | B2 | põrnitsema | noteikti |
| J996230 | die Heirat | B2 | abiellumine | laulības |
| J298756 | aushalten | B2 | välja kannatama | izturēt |
| J938142 | der Jeep | B2 | džiip | džips |
| J188467 | der Zwang | B2 | sund | piespiešana |
| J918361 | der Tumor | B2 | kasvaja | audzējs |
| J573950 | das Pfund | B2 | nael | mārciņa |
| J913288 | ausreden | B2 | lõpuni rääkima | izrunāties |
| J540460 | pervers | B2 | perversne | perverss |
| J710649 | inspirieren | B2 | inspireerima | iedvesmot |
| J405792 | technisch | B2 | tehniline | tehnisks |
| J825086 | die Witwe | B2 | lesk | atraitne |
| J983463 | die Magd | B2 | teenija | kalpone |
| J853409 | aktivieren | B2 | aktiveerima | aktivizēt |
| J828164 | wovon | B2 | millest | no kā |
| J862647 | der Wahnsinn | B2 | hullus | neprāts |
| J275562 | weiterhin | B2 | jätkuvalt | arī turpmāk |
| J158197 | eklig | B2 | vastik | pretīgs |
| J976581 | einmalig | B2 | ainukordne • vienreizējs | vienreizējs |
| J724197 | die Formel | B2 | valem | formula |
| J800573 | der Bursche | B2 | noormees | puisis |
| J884232 | der Standort | B2 | katk | atrašanās vieta |
| J623971 | der Herrscher | B2 | valitseja | valdnieks |
| J985887 | der Reiz | B2 | võlu | pievilcība |
| J264594 | vertreiben | B2 | minema ajama | padzīt |
| J636379 | rumlaufen | B2 | ringi kõndima | staigāt apkārt |
| J400389 | selbe | B2 | sama | tas pats |
| J781089 | das Finale | B2 | finaal | fināls |
| J866821 | besoffen | B2 | purjus | piedzēries |
| J907042 | erstechen | B2 | surnuks pussitama | nodurt |
| J187178 | das Quartier | B2 | majutus | mītne |
| J382798 | plagen | B2 | piinama | mocīt |
| J244308 | der Knabe | B2 | poiss | zēns |
| J513225 | der Kardinal | B2 | kardinal | kardināls |
| J494436 | ungern | B2 | vastumeelselt | negribīgi |
| J511733 | verwunden | B2 | haavama | ievainot |
| J877389 | zuliebe | B2 | kellegi pärast | kāda labad |
| J436082 | medizinisch | B2 | meditsiiniline | medicīnisks |
| J134361 | der Komplize | B2 | kaasosaline | līdzdalībnieks |
| J303731 | hilfreich | B2 | kasulik | noderīgs |
| J779046 | die Depression | B2 | depressioon | depresija |
| J340309 | freigeben | B2 | vabastama | atbrīvot |
| J933117 | irgendetwas | B2 | midagi | kaut kas |
| J143699 | die Dankbarkeit | B2 | tänulikkus | pateicība |
| J339663 | der Schurke | B2 | kaabakas | nelietis |
| J741768 | auftauchen | B2 | ilmuma | parādīties |
| J826020 | wimmern | B2 | kiunuma | vaidēt |
| J903130 | das Tausend | B2 | tuhat | tūkstotis |
| J690402 | das Motto | B2 | moto | devīze |
| J500639 | hurra | B2 | hurraa | urā |
| J647641 | kontaktieren | B2 | ühendust võtma | sazināties |
| J460436 | sicherstellen | B2 | tagama | nodrošināt |
| J156671 | ablaufen | B2 | kulgema | noritēt |
| J929642 | das Kompliment | B2 | päkapikk | kompliments |
| J541810 | antik | B2 | antiikne | antīks |
| J358567 | physisch | B2 | füüsiline | fizisks |
| J244708 | egoistisch | B2 | isekas | egoistisks |
| J377943 | erschaffen | B2 | looma | radīt |
| J776579 | dramatisch | B2 | dramaatiline | dramatisks |
| J971652 | letztendlich | B2 | lõppkokkuvõttes | galu galā |
| J395409 | die Legende | B2 | legend | leģenda |
| J761591 | das Anzeichen | B2 | tunnus | pazīme |
| J926883 | bedauerlich | B2 | kahetsusväärne | nožēlojams |
| J976275 | armselig | B2 | armetu | nožēlojams |
| J926886 | schnattern | B2 | lobisema | pļāpāt |
| J241447 | der Franzose | B2 | prantslane | francūzis |
| J675744 | die Prinzessin | B2 | printsess | princese |
| J883567 | dastehen | B2 | seal seisma | stāvēt |
| J412379 | die Crew | B2 | meeskond | apkalpe |
| J433979 | das Monster | B2 | koletis | briesmonis |
| J303494 | der Produzent | B2 | produtsent | producents |
| J806408 | der Geier | B2 | raisakotkas | grifs |
| J362871 | weitermachen | B2 | jätkama | turpināt |
| J729663 | die Schublade | B2 | sahtel | atvilktne |
| J230518 | die Substanz | B2 | aine | viela |
| J105707 | der/das Radar | B2 | radar | radars |
| J678377 | die Munition | B2 | laskemoon | munīcija |
| J671494 | ahnen | B2 | aimama | nojaust |
| J476737 | quietschen | B2 | kriuksuma | čīkstēt |
| J820621 | anvertrauen | B2 | usaldama | uzticēt |
| J203837 | der Freak | B2 | veidrik | dīvainis |
| J779909 | der Helikopter | B2 | helikopter | helikopters |
| J448770 | italienisch | B2 | itaalia | itāļu |
| J403443 | der Samurai | B2 | samurai | samurajs |
| J685623 | vorbeikommen | B2 | läbi astuma | iegriezties |
| J465309 | die Abreise | B2 | lahkumine | aizbraukšana |
| J107809 | hinweg | B2 | üle | pāri |
| J149539 | der Zwerg | B2 | päkapikk | rūķis |
| J359144 | ausrauben | B2 | röövima | aplaupīt |
| J565487 | die Allianz | B2 | allianss | alianse |
| J598724 | doof | B2 | loll | stulbs |
| J388041 | der Schuft | B2 | kaabakas | nelietis |
| J570754 | verloren | B2 | kadunud | pazudis |
| J362214 | kooperieren | B2 | koostööd tegema | sadarboties |
| J979464 | moralisch | B2 | moraalinen | morāls |
| J395302 | mitspielen | B2 | tase | spēlēt līdzi |
| J475704 | neidisch | B2 | kade | skaudīgs |
| J933220 | das Medium | B2 | meedium | medijs |
| J937507 | der Ausbruch | B2 | põgenemine | izlaušanās |
| J152353 | der Gestank | B2 | hais | smirdoņa |
| J566139 | der Henker | B2 | pyöveli | bende |
| J318612 | die Liga | B2 | liiga | līga |
| J744033 | mitspielen | B2 | kaasa mängima | spēlēt līdzi |
| J468828 | die Galaxie | B2 | galaktika | galaktika |
| J848135 | aufbringen | B2 | kokku saama | sagādāt |
| J471565 | die Mutti | B2 | emme | mammīte |
| J628005 | arabisch | B2 | araabia | arābu |
| J150522 | der Pfeil | B2 | nool | bulta |
| J635819 | der Kommunist | B2 | kommunist | komunists |
| J751622 | zueinander | B2 | üksteise vastu | vienam pret otru |
| J327241 | losgehen | B2 | algama | sākties |
| J483225 | biologisch | B2 | bioloogiline | bioloģisks |
| J341282 | die Kommode | B2 | kummut | kumode |
| J416724 | wollen | B2 | tahtma | gribēt |
| J815415 | wegkommen | B2 | minema saama | tikt prom |
| J209598 | der Baseball | B2 | pesapall | beisbols |
| J317043 | der Master | B2 | magistrikraad | maģistra grāds |
| J179436 | spendieren | B2 | välja tegema | izmaksāt |
| J893385 | spirituell | B2 | vaimne | garīgs |
| J811437 | bewaffnen | B2 | relvastama | apbruņot |
| J135620 | eigenartig | B2 | omapärane | savāds |
| J765447 | die Wut | B2 | viha | niknums |
| J516187 | pusten | B2 | puhuma | pūst |
| J328141 | flirten | B2 | flirtima | flirtēt |
| J891849 | der Status | B2 | staatus | statuss |
| J454192 | das Argument | B2 | argument | arguments |
| J570184 | keinerlei | B2 | mitte mingisugune | nekāds |
| J752502 | die Folter | B2 | piinamine | spīdzināšana |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J905879 | lesbisch | B2 | lesbi | lesbisks |
| J365030 | sehnen | B2 | igatsema | ilgoties |
| J951220 | zufolge | B2 | järgi | saskaņā ar |
| J872384 | durchdrehen | B2 | hulluks minema | zaudēt savaldību |
| J677592 | die Halluzination | B2 | hallutsinatsioon | halucinācija |
| J914201 | dran | B2 | kord | klāt |
| J743844 | der Engel | B2 | ingel | eņģelis |
| J347814 | der Cowboy | B2 | kauboi | kovbojs |
| J374321 | weglaufen | B2 | ära jooksma | aizbēgt |
| J951355 | der Therapeut | B2 | terapeut | terapeits |
| J695126 | anderthalb | B2 | poolteist | pusotra |
| J632808 | die Zivilisation | B2 | tsivilisatsioon | civilizācija |
| J917647 | ansetzen | B2 | määrama | noteikt (laiku) |
| J211816 | der Dollar | B2 | dollar | dolārs |
| J132552 | die Wende | B2 | pööre | pagrieziens |
| J607378 | dreckig | B2 | räpane | netīrs |
| J514624 | der Segen | B2 | õnnistus | svētība |
| J786317 | klauen | B2 | varastama | zagt |
| J860094 | die Story | B2 | lugu | stāsts |
| J713688 | erstaunlich | B2 | hämmastav | pārsteidzošs |
| J538592 | der Highway | B2 | kiirtee | šoseja |
| J556865 | das Ross | B2 | ratsu | zirgs |
| J610673 | exzellent | B2 | suurepärane | izcils |
| J119386 | schnappen | B2 | haarama | sagrābt |
| J549161 | das Halloween | B2 | halloween | Helovīns |
| J834762 | der/das Alien | B2 | tulnukas | citplanētietis |
| J362825 | das Outfit | B2 | riietus | tērps |
| J290258 | die Kreatur | B2 | olend | radījums |
| J813315 | das Dinner | B2 | õhtusöök | vakariņas |
| J106543 | verdecken | B2 | katma | aizsegt |
| J396149 | der Tempel | B2 | tempel | templis |
| J611223 | das Echo | B2 | kaja | atbalss |
| J169985 | antun | B2 | tegema | nodarīt |
| J644495 | einmalig | B2 | ainukordne | vienreizējs |
| J324225 | antreten | B2 | asuma | stāties (amatā) |
| J548730 | das Autogramm | B2 | autogramm | autogrāfs |
| J450467 | das Turnier | B2 | turniir | turnīrs |
| J482400 | sexuell | B2 | seksuaalne | seksuāls |
| J636679 | segnen | B2 | õnnistama | svētīt |
| J348703 | verziehen | B2 | krimpsutama | saviebt (seju) |
| J409697 | die Ranch | B2 | rantšo | rančo |
| J339628 | vereinen | B2 | ühendama | apvienot |
| J621762 | das Attentat | B2 | atentaat | atentāts |
| J104748 | der Krach | B2 | müra | troksnis |
| J235346 | eingreifen | B2 | sekkuma | iejaukties |
| J662723 | der Altar | B2 | altar | altāris |
| J323719 | kreischen | B2 | kiljuma | spiegt |
| J745981 | umbringen | B2 | tapma | nogalināt |
| J916208 | obdachlos | B2 | kodutu | bezpajumtnieks |
| J818132 | das Motel | B2 | motell | motelis |
| J244820 | das Kompliment | B2 | kompliment | kompliments |
| J415592 | der Charme | B2 | võlu | šarms |
| J535960 | der/das Dschungel | B2 | džungel | džungļi |
| J109218 | adoptieren | B2 | lapsendama | adoptēt |
| J350599 | keineswegs | B2 | mitte mingil juhul | nekādā ziņā |
| J224653 | der Pirat | B2 | piraat | pirāts |
| J285223 | nervig | B2 | tüütu | kaitinošs |
| J270668 | das Wrack | B2 | vrakk | vraks |
| J421427 | der Schwachsinn | B2 | jama | muļķības |
| J749098 | hinterlassen | B2 | maha jätma | atstāt |
| J257186 | engagieren | B2 | palkama | angažēt |
| J486825 | der Anblick | B2 | vaatepilt | skats |
| J980697 | der Herzog | B2 | ära lõikama | hercogs |
| J888857 | die Kutsche | B2 | tõld | kariete |
| J531606 | der Vetter | B2 | nõbu | brālēns |
| J788948 | wiederkommen | B2 | tagasi tulema | atnākt atpakaļ |
| J398886 | ticken | B2 | tiksuma | tikšķēt |
| J595756 | krass | B2 | äge | krass |
| J291074 | kommunizieren | B2 | suhtlema | sazināties |
| J438206 | der Sensor | B2 | andur | sensors |
| J870573 | hinlegen | B2 | maha panema | nolikt |
| J354333 | der Jude | B2 | juut | ebrejs |
| J205770 | japanisch | B2 | jaapani • japāņu | japāņu |
| J362557 | der Papa | B2 | isa | tētis |
| J581982 | mitbekommen | B2 | märkama | uztvert |
| J821146 | ausflippen | B2 | marru minema | zaudēt savaldību |
| J671755 | der Inspektor | B2 | inspektor | inspektors |
| J225312 | das Universum | B2 | universum | Visums |
| J104405 | angucken | B2 | vaatama | apskatīt |
| J454979 | japanisch | B2 | jaapani | japāņu |
| J497371 | heutzutage | B2 | tänapäeval | mūsdienās |
| J960949 | der Psychiater | B2 | psühhiaater | psihiatrs |
| J395955 | die Kompanie | B2 | rood | rota |
| J693020 | der Jet | B2 | reaktiivlennuk | reaktīvā lidmašīna |
| J800587 | hiermit | B2 | käesolevaga | ar šo |
| J117823 | der/das Tattoo | B2 | tätoveering | tetovējums |
| J314700 | taugen | B2 | kõlbama | derēt |
| J244857 | auffangen | B2 | kinni püüdma | noķert |
| J112204 | staatlich | B2 | riiklik | valsts |
| J947300 | abwischen | B2 | pühkima | noslaucīt |
| J485370 | der/das Level | B2 | tase | līmenis |
| J769233 | die Uhrzeit | B2 | kellaaeg | pulksteņa laiks |
| J195147 | wehren | B2 | end kaitsma | aizstāvēties |
| J292172 | die Villa | B2 | villa | villa |
| J834015 | die Nachbarschaft | B2 | naabruskond | apkaime |
| J379689 | aufteilen | B2 | jagama | sadalīt |
| J793016 | hinsehen | B2 | vaatama | paskatīties |
| J957020 | der Fluch | B2 | needus | lāsts |
| J652696 | basieren | B2 | põhinema | balstīties |
| J626030 | riskant | B2 | riskantne | riskants |
| J717576 | mittlerweile | B2 | vahepeal | pa to laiku |
| J985591 | kontaktieren | B2 | ühendust võtma • sazināties | sazināties |
| J812432 | ohnehin | B2 | niikuinii | tā kā tā |
| J695687 | der Henker | B2 | timukas | bende |
| J589167 | klassisch | B2 | klassikaline | klasisks |
| J725987 | bestens | B2 | suurepäraselt | vislabāk |
| J618660 | untergehen | B2 | uppuma | nogrimt |
| J425903 | der Abgeordneter | B2 | saadik | deputāts |
| J714109 | einjagen | B2 | hirmu nahka ajama | iedvest (bailes) |
| J874785 | drunter | B2 | all | apakšā |
| J462839 | sacht | B2 | tasakesi | viegli |
| J524871 | sicherlich | B2 | kindlasti | noteikti |
| J964352 | erstklassig | B2 | esmaklassiline | pirmklasīgs |
| J965734 | der Zauber | B2 | võlu | burvība |
| J303948 | die Suche | B2 | otsing | meklēšana |
| J386842 | die Vision | B2 | visioon | vīzija |
| J554449 | reinkommen | B2 | sisse tulema | ienākt |
| J142701 | das Koma | B2 | kooma | koma |
| J385319 | der Gewinner | B2 | võitja | uzvarētājs |
| J556877 | der Boss | B2 | boss | boss |
| J878962 | die Zauberei | B2 | nõidus | burvestība |
| J833031 | der Karton | B2 | pappkast | kartona kaste |
| J627142 | aufwecken | B2 | äratama | pamodināt |
| J653419 | womit | B2 | millega | ar ko |
| J511352 | der Transporter | B2 | kaubik | furgons |
| J183960 | der Yankee | B2 | jänki | jenkijs |
| J320516 | quitt | B2 | tasa | kvit |
| J331069 | der Orden | B2 | orden | ordenis |
| J704652 | beeindruckt | B2 | muljet avaldanud | iespaidots |
| J447617 | rauskriegen | B2 | välja uurima | izdibināt |
| J790210 | die Division | B2 | diviis | divīzija |
| J105383 | himmlisch | B2 | taevalik | debešķīgs |
| J473000 | offenbaren | B2 | avaldama | atklāt |
| J809052 | wozu | B2 | milleks | kam |
| J965519 | rauskommen | B2 | välja tulema | iznākt ārā |
| J660838 | primitiv | B2 | primitiivne | primitīvs |
| J981826 | die Rakete | B2 | rakett | raķete |
| J735293 | abgefahren | B2 | pöörane | traks (sarunvalodā) |
| J344495 | die Mission | B2 | missioon | misija |
| J455998 | offensichtlich | B2 | ilmselt | acīmredzami |
| J768963 | irgendjemand | B2 | keegi | kāds |
| J650036 | aufsuchen | B2 | külastama | apmeklēt |
| J929882 | die Reichweite | B2 | ulatus | sniedzamība |
| J283006 | ausnutzen | B2 | ära kasutama | izmantot |
| J743085 | hinkommen | B2 | kohale jõudma | nokļūt |
| J950837 | das Dynamit | B2 | dünamiit | dinamīts |
| J390233 | nachkommen | B2 | järele tulema | nākt pakaļ |
| J162656 | nochmal | B2 | kriuksuma | vēlreiz |
| J602198 | die Perspektive | B2 | perspektiiv | perspektīva |
| J781936 | flippen | B2 | münti viskama | uzsist (monētu) |
| J627782 | aufbauen | B2 | üles ehitama | uzbūvēt |
| J525526 | West | B2 | lääs | rietumi |
| J358710 | der Zaun | B2 | aed | žogs |
| J187328 | verhungern | B2 | nälga surema | nomirt badā |
| J520532 | die Meile | B2 | miil | jūdze |
| J501882 | hiervon | B2 | sellest | no šī |
| J796410 | wehren | B2 | sama | aizstāvēties |
| J841048 | profitieren | B2 | kasu saama | gūt labumu |
| J206122 | die Ausschau | B2 | vahtimine | raudzīšanās |
| J366085 | festnehmen | B2 | kinni pidama | aizturēt |
| J278102 | irisch | B2 | iiri | īru |
| J527719 | der Kumpel | B2 | sõber | draugs |
| J567940 | der/das Kilo | B2 | kilo | kilograms |
| J162024 | das Kokain | B2 | kokaiin | kokaīns |
| J758827 | der Bandit | B2 | bandiit | bandīts |
| J973091 | vorbeischauen | B2 | läbi astuma | ienākt ciemos |
| J450833 | simpel | B2 | lihtne | vienkāršs |
| J392737 | bemerkenswert | B2 | tähelepanuväärne | ievērojams |
| J317449 | die Ewigkeit | B2 | igavik | mūžība |
| J833702 | infrage | B2 | kõne alla | apšaubāms |
| J673146 | ausrasten | B2 | raivostua | zaudēt savaldību |
| J692541 | das Mail | B2 | e-kiri | e-pasts |
| J714159 | runter | B2 | alla | lejā |
| J802856 | der Teenager | B2 | teismeline | pusaudzis |
| J151351 | anstatt | B2 | selle asemel et | tā vietā |
| J914490 | schmuggeln | B2 | smugeldama | kontrabandēt |
| J177424 | der Anhang | B2 | manus | pielikums |
| J719796 | der Zentimeter | B2 | sentimeeter | centimetrs |
| J673272 | der Graf | B2 | krahv | grāfs |
| J114546 | flehen | B2 | anuma | lūgties |
| J415025 | der Kater | B2 | kõuts | runcis |
| J284180 | programmieren | B2 | programmeerima | programmēt |
| J691071 | wonach | B2 | mille järele | pēc kā |
| J711969 | der Football | B2 | Ameerika jalgpall | amerikāņu futbols |
| J517956 | der Look | B2 | välimus | izskats |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J882190 | winzig | B2 | tilluke | sīks |
| J723144 | psychisch | B2 | psüühiline | psihisks |
| J846771 | die Schenke | B2 | kõrts | krogs |
| J363655 | die Ressource | B2 | ressurss | resurss |
| J758260 | liebevoll | B2 | armastav | mīlošs |
| J351766 | ausleihen | B2 | laenutama | aizņemties |
| J924405 | das Exemplar | B2 | eksemplar | eksemplārs |
| J408730 | erstatten | B2 | hüvitama | atlīdzināt |
| J976536 | schiefgehen | B2 | viltu minema | neizdoties |
| J193392 | britisch | B2 | briti | britu |
| J629129 | der Kram | B2 | kola | krāmi |
| J144515 | der/das Shuttle | B2 | süstikbuss | maršruta transports |
| J705523 | beim | B2 | juures | pie (bei + dem) |
| J124627 | komplex | B2 | keeruline | komplekss |
| J829281 | verfluchen | B2 | needma | nolādēt |
| J136577 | der Liebhaber | B2 | armuke | mīlētājs |
| J455460 | der Herzog | B2 | hertsog | hercogs |
| J256572 | der Albtraum | B2 | õudusunenägu | murgs |
| J690354 | die Zelle | B2 | kong | kamera |
| J898523 | hierbleiben | B2 | siia jääma | palikt šeit |
| J528935 | vornehm | B2 | ülik | cēls |
| J714885 | der Informant | B2 | informaator | informators |
| J579907 | wiehern | B2 | hirnuma | zviegt |
| J824663 | chinesisch | B2 | hiina | ķīniešu |
| J287315 | lutschen | B2 | imema | sūkāt |
| J626299 | vielmals | B2 | väga | daudzkārt |
| J499150 | der Wal | B2 | vaal | valis |
| J271747 | verdorben | B2 | riknenud | sabojāts |
| J771825 | massiv | B2 | massiivne | masīvs |
| J818415 | der Informant | B2 | ilmiantaja | informators |
| J703272 | wegtreten | B2 | laiali minema | atkāpties |
| J336494 | der Senator | B2 | senaator | senators |
| J158024 | der Drink | B2 | jook | dzēriens |
| J330817 | wegwerfen | B2 | ära viskama | izmest |
| J619003 | die Korrektur | B2 | parandus | labojums |
| J685041 | der Araber | B2 | araablane | arābs |
| J559740 | runterkommen | B2 | alla tulema | nokāpt lejā |
| J571892 | woanders | B2 | mujal | kaut kur citur |
| J631142 | weitergehen | B2 | edasi minema | iet tālāk |
| J430912 | die Wirklichkeit | B2 | tegelikkus | īstenība |
| J765012 | verschaffen | B2 | hankima | sagādāt |
| J300927 | der Krieger | B2 | sõdalane | karotājs |
| J605474 | das Klo | B2 | vets | tualete |
| J560927 | die Autopsie | B2 | lahkamine | autopsija |
| J962003 | widerfahren | B2 | juhtuma | notikt (ar kādu) |
| J142720 | der Abzug | B2 | mahaarvamine | atvilkšana |
| J313683 | die Staffel | B2 | hooaeg | sezona (seriāla) |
| J944172 | aufsetzen | B2 | pähe panema | uzlikt |
| J107910 | ansonsten | B2 | muidu | citādi |
| J255326 | herausfinden | B2 | välja selgitama | noskaidrot |
| J588799 | der Amerikaner | B2 | ameeriklane | amerikānis |
| J470669 | ernennen | B2 | nimetama | iecelt |
| J801955 | der Junior | B2 | noorem | juniors |
| J926343 | der Italiener | B2 | itaallane | itālis |
| J855706 | das Segel | B2 | puri | bura |
| J154416 | das Casino | B2 | kasiino | kazino |
| J781991 | vorwerfen | B2 | ette heitma | pārmest |
| J581507 | anheuern | B2 | palkama | nolīgt |
