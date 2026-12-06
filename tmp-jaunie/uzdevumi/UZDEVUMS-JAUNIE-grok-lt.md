# UZDEVUMS: lietuviešu (LT) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/lt.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — LIETUVIEŠU (LT).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme (pirkti). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J806045 | der Ausflug | A1 | ekskursija | ekskursija |
| J776286 | geöffnet | A1 | atidaryta | atvērts |
| J699090 | Mexiko | A1 | Meksika | Meksika |
| J329478 | überweisen | A1 | pervesti | pārskaitīt |
| J439583 | das Fahrrad | A1 | dviratis | velosipēds |
| J383110 | das Geburtsjahr | A1 | gimimo metai | dzimšanas gads |
| J459159 | die Praxis | A1 | gydytojo kabinetas | ārsta prakse |
| J561427 | der Test | A1 | testas | tests |
| J911631 | die Aussage | A1 | pareiškimas | apgalvojums |
| J751352 | mitkommen | A1 | eiti kartu | nākt līdzi |
| J910810 | der Arbeitsplatz | A1 | darbo vieta | darbavieta |
| J540978 | daneben | A1 | šalia | blakus |
| J658757 | das Hobby | A1 | pomėgis | hobijs |
| J104904 | danke | A1 | ačiū | paldies |
| J645991 | das Studium | A1 | studijos | studijas |
| J587121 | die Freizeit | A1 | brīvais laiks | brīvais laiks |
| J614811 | die Durchsage | A1 | pranešimas per garsiakalbį | paziņojums pa skaļruni |
| J126692 | kriegen | A1 | gauti • dabūt | dabūt |
| J868181 | der Geburtsort | A1 | gimimo vieta | dzimšanas vieta |
| J302879 | ausfüllen | A1 | užpildyti | aizpildīt |
| J101440 | die Oma | A1 | močiutė | vecmāmiņa |
| J156295 | wunderbar | A1 | nuostabus | brīnišķīgs |
| J650043 | der Verkäufer | A1 | pardavėjas | pārdevējs |
| J107103 | der Ehemann | A1 | vyras | vīrs |
| J754520 | circa | A1 | apie | apmēram |
| J390684 | die Disco | A1 | diskotēka | diskotēka |
| J449505 | wohnen | A1 | gyventi | dzīvot |
| J143114 | plus | A1 | plius | plus |
| J872892 | die Auskunft | A1 | informacija | uzziņa |
| J247428 | hallo | A1 | labas | sveiki |
| J742346 | wir | A1 | mes | mēs |
| J409461 | abfliegen | A1 | išskristi | izlidot |
| J282680 | wohin | A1 | kur | uz kurieni |
| J529272 | mitbringen | A1 | atsinešti | atnest līdzi |
| J985715 | ankreuzen | A1 | pažymėti kryželiu | atzīmēt ar krustiņu |
| J749243 | das Wort | A1 | žodis | vārds |
| J309514 | das Ausland | A1 | užsienis | ārzemes |
| J989528 | tschüss | A1 | iki | atā |
| J767296 | die Wohnung | A1 | ačiū | dzīvoklis |
| J527096 | ausmachen | A1 | išjungti | izslēgt |
| J859751 | die Wohnung | A1 | butas | dzīvoklis |
| J971259 | die Ehefrau | A1 | žmona | sieva |
| J557574 | das Frühjahr | A1 | pavasaris | pavasaris |
| J187070 | der Opa | A1 | senelis | vectētiņš |
| J769333 | die Hausaufgabe | A1 | namų darbas | mājasdarbs |
| J735920 | die Fahrkarte | A1 | bilietas | braukšanas biļete |
| J901157 | aussehen | A1 | atrodyti | izskatīties |
| J275311 | die Papiere | A1 | dokumentai | dokumenti |
| J825417 | die Woche | A1 | savaitė | nedēļa |
| J343259 | möchten | A1 | norėti | vēlēties |
| J593083 | Finnland | A1 | Suomija | Somija |
| J583045 | das Baby | A1 | kūdikis | zīdainis |
| J514688 | kriegen | A1 | gauti | dabūt |
| J729246 | Deutschland | A1 | Vokietija | Vācija |
| J733228 | die Finnin | A1 | suomė | soma |
| J100545 | der Mexikaner | A1 | meksikietis | meksikānis |
| J601403 | der/die Deutsche | A1 | vokietis | vācietis |
| J184855 | geschlossen | A1 | uždaryta | slēgts |
| J899754 | buchstabieren | A1 | sakyti paraidžiui | nosaukt pa burtiem |
| J474918 | die Disco | A1 | diskoteka | diskotēka |
| J217056 | minus | A1 | minus | mīnus |
| J589048 | zahlen | A1 | mokėti | maksāt |
| J496619 | die Entschuldigung | A1 | atsiprašymas | atvainošanās |
| J685121 | der Ausländer | A1 | užsienietis | ārzemnieks |
| J757010 | der Vermieter | A1 | nuomotojas | izīrētājs |
| J663301 | die Ansage | A1 | pranešimas | paziņojums |
| J374712 | das Einzelzimmer | A1 | vienvietis kambarys | vienvietīgs numurs |
| J146602 | der/die Erwachsene | A1 | suaugęs | pieaugušais |
| J367941 | das Apartment | A1 | apartamentai | apartaments |
| J244186 | später | A1 | vėliau | vēlāk |
| J334937 | der Türke | A1 | turkas | turks |
| J371854 | der Finne | A1 | suomis | soms |
| J632370 | duschen | A1 | praustis po dušu | iet dušā |
| J988921 | die Freizeit | A1 | laisvalaikis | brīvais laiks |
| J651207 | das Praktikum | A1 | praktika | prakse |
| J645390 | das Doppelzimmer | A1 | dvivietis kambarys | divvietīgs numurs |
| J712866 | der Familienname | A1 | pavardė | uzvārds |
| J343573 | der Ausgang | A1 | išėjimas | izeja |
| J835573 | einkaufen | A1 | apsipirkti | iepirkties |
| J761021 | man | A1 | žmogus | (vispārīgs teikuma priekšmets) |
| J328855 | die Zeitung | A1 | laikraštis | avīze |
| J871322 | woher | A1 | iš kur | no kurienes |
| J238531 | der Hausmann | A1 | namų šeimininkas | mājsaimnieks |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J361225 | der Wunsch | A2 | noras | vēlēšanās |
| J768915 | freitags | A2 | penktadieniais | piektdienās |
| J116254 | der Arbeitstag | A2 | darbo diena | darbdiena |
| J982264 | die Kenntnisse | A2 | žinios | zināšanas |
| J598275 | das Konzert | A2 | koncertas | koncerts |
| J628071 | das Team | A2 | komanda | komanda |
| J182332 | donnerstags | A2 | ketvirtadieniais | ceturtdienās |
| J228940 | der Wunsch | A2 | vēlēšanās | vēlēšanās |
| J319984 | der Fotoapparat | A2 | fotoaparatas | fotoaparāts |
| J728317 | die Ermäßigung | A2 | nuolaida | atlaide |
| J942189 | der Krankenpfleger | A2 | slaugytojas | medbrālis |
| J198100 | die Ampel | A2 | šviesoforas | luksofors |
| J131917 | die Ahnung | A2 | nujautimas | nojauta |
| J277561 | beantworten | A2 | atsakyti į | atbildēt |
| J344114 | romantisch | A2 | romantiškas | romantisks |
| J441263 | der Star | A2 | žvaigždė | zvaigzne |
| J980432 | der Krimi | A2 | detektyvas | detektīvfilma |
| J682484 | die Gabel | A2 | šakutė | dakša |
| J151334 | das Projekt | A2 | projektas | projekts |
| J156401 | auspacken | A2 | išpakuoti | izsaiņot |
| J232738 | dienstags | A2 | antradieniais | otrdienās |
| J568757 | der/das Laptop | A2 | nešiojamasis kompiuteris | klēpjdators |
| J158473 | blöd | A2 | kvailas | stulbs |
| J274176 | das Stockwerk | A2 | aukštas | stāvs |
| J718037 | die Kenntnisse | A2 | zināšanas | zināšanas |
| J709029 | die Wurst | A2 | desa | desa |
| J888764 | der Ehepartner | A2 | sutuoktinis | laulātais draugs |
| J438853 | der Motorroller | A2 | motoroleris | motorollers |
| J393491 | das Tablet | A2 | planšetė | planšetdators |
| J842204 | die Suppe | A2 | sriuba | zupa |
| J393877 | der Name | A2 | vardas | vārds (personas) |
| J871461 | die Zeitschrift | A2 | žurnalas | žurnāls |
| J745581 | aufregend | A2 | jaudinantis | aizraujošs |
| J653624 | diskutieren | A2 | diskutuoti | diskutēt |
| J291167 | das Rezept | A2 | receptas | recepte |
| J400305 | wenigstens | A2 | bent jau | vismaz |
| J610858 | basteln | A2 | meistrauti | meistarot |
| J847900 | nebenan | A2 | kaimynystėje | blakus |
| J208710 | der Tipp | A2 | patarimas | padoms |
| J326302 | buchen | A2 | rezervuoti | rezervēt |
| J690900 | ausruhen | A2 | pailsėti | atpūsties |
| J496723 | komisch | A2 | keistas | dīvains |
| J877728 | wünschen | A2 | linkėti | vēlēt |
| J646548 | die Fundsachen | A2 | rasti daiktai | atrastās mantas |
| J496702 | der Angestellter | A2 | tarnautojas | darbinieks |
| J744668 | raus | A2 | lauk | ārā |
| J962306 | samstags | A2 | šeštadieniais | sestdienās |
| J204578 | das Schlafzimmer | A2 | miegamasis | guļamistaba |
| J701969 | der Stadtplan | A2 | miesto planas | pilsētas plāns |
| J153502 | der Witz | A2 | anekdotas | joks |
| J533010 | österreichisch | A2 | austriškas | austriešu |
| J967342 | die Nudel | A2 | makaronas | nūdele |
| J670721 | die Süßigkeiten | A2 | saldumynai | saldumi |
| J303468 | vorn | A2 | priekyje | priekšā |
| J991205 | der Winter | A2 | žiema | ziema |
| J696721 | die Grippe | A2 | gripas | gripa |
| J340287 | der/das Link | A2 | nuoroda | saite |
| J592971 | die Verspätung | A2 | vėlavimas | kavēšanās |
| J361241 | das Zelt | A2 | palapinė | telts |
| J847045 | das Produkt | A2 | produktas | produkts |
| J686030 | online | A2 | internetu | tiešsaistē |
| J524939 | ausgeben | A2 | išleisti | tērēt |
| J180390 | super | A2 | puikus | lielisks |
| J387659 | schweizerisch | A2 | šveicariškas | šveiciešu |
| J670185 | das Festival | A2 | festivalis | festivāls |
| J783905 | mittwochs | A2 | trečiadieniais | trešdienās |
| J186903 | der Zettel | A2 | raštelis | zīmīte |
| J604610 | witzig | A2 | sąmojingas | asprātīgs |
| J470220 | leidtun | A2 | gailėtis | būt žēl |
| J419689 | beenden | A2 | baigti | pabeigt |
| J240805 | fotografieren | A2 | fotografuoti | fotografēt |
| J192564 | der Polizist | A2 | policininkas | policists |
| J426571 | nächste | A2 | kitas | nākamais |
| J625660 | sonntags | A2 | sekmadieniais | svētdienās |
| J398123 | das Zentrum | A2 | centras | centrs |
| J261046 | planen | A2 | planuoti | plānot |
| J722656 | chatten | A2 | slaugytojas | čatot |
| J846504 | außer | A2 | išskyrus | izņemot |
| J591790 | die Ausbildung | A2 | išsilavinimas | izglītība |
| J821813 | viermal | A2 | keturis kartus | četras reizes |
| J324139 | typisch | A2 | tipiškas | tipisks |
| J544434 | das Radio | A2 | radijas | radio |
| J301283 | der Hamburger | A2 | mėsainis | hamburgers |
| J590366 | das Quiz | A2 | viktorina | viktorīna |
| J584335 | die Reinigung | A2 | cheminė valykla | ķīmiskā tīrītava |
| J788852 | sportlich | A2 | sportiškas | sportisks |
| J884843 | zeigen | A2 | rodyti | rādīt |
| J794859 | montags | A2 | pirmadieniais | pirmdienās |
| J508770 | der Supermarkt | A2 | prekybos centras | lielveikals |
| J794485 | der Sportplatz | A2 | sporto aikštelė | sporta laukums |
| J881990 | der Club | A2 | klubas | klubs |
| J981507 | die Geldbörse | A2 | piniginė | maks |
| J216555 | der Zahn | A2 | dantis | zobs |
| J969826 | der Workshop | A2 | praktinis seminaras | darbnīca |
| J463158 | der Umzug | A2 | persikraustymas | pārcelšanās |
| J749004 | der/das Blog | A2 | tinklaraštis | blogs |
| J457807 | Luxemburg | A2 | Liuksemburgas | Luksemburga |
| J449194 | das Wohnzimmer | A2 | svetainė | dzīvojamā istaba |
| J814883 | der Babysitter | A2 | auklė | aukle |
| J100528 | surfen | A2 | naršyti | sērfot |
| J644481 | der Workshop | A2 | darbnīca | darbnīca |
| J500197 | Österreich | A2 | Austrija | Austrija |
| J765154 | die Zahl | A2 | skaičius | skaitlis |
| J976739 | hoffentlich | A2 | tikiuosi | cerams |
| J332513 | stressig | A2 | įtemptas | saspringts |
| J755382 | wirklich | A2 | tikrai | tiešām |
| J517435 | der Handwerker | A2 | amatininkas | amatnieks |
| J901591 | chatten | A2 | pokalbiauti | čatot |
| J370152 | kontrollieren | A2 | tikrinti | pārbaudīt |
| J988265 | der Auszubildender | A2 | mokinys | māceklis |
| J750548 | das Poster | A2 | plakatas | plakāts |
| J290407 | das Taschengeld | A2 | kišenpinigiai | kabatas nauda |
| J397542 | der Mechaniker | A2 | mechanikas | mehāniķis |
| J714893 | schweizerisch | A2 | šveicariškas • šveiciešu | šveiciešu |
| J773994 | vorher | A2 | prieš tai | iepriekš |
| J551671 | die Wolke | A2 | debesis | mākonis |
| J345315 | der Österreicher | A2 | austras | austrietis |
| J923245 | fantastisch | A2 | fantastiškas | fantastisks |
| J861996 | renovieren | A2 | remontuoti | remontēt |
| J289297 | die Baustelle | A2 | statybvietė | būvlaukums |
| J291638 | ausgehen | A2 | išeiti pasilinksminti | iziet (izklaidēties) |
| J790775 | der Fahrplan | A2 | tvarkaraštis | kustības saraksts |
| J726437 | die Wurst | A2 | dešra | desa |
| J471897 | der Luxemburger | A2 | liuksemburgietis | luksemburgietis |
| J898946 | der Techniker | A2 | technikas | tehniķis |
| J489474 | sympathisch | A2 | simpatiškas | simpātisks |
| J591987 | der Rundgang | A2 | apžiūra | apskates gājiens |
| J512289 | luxemburgisch | A2 | liuksemburgiškas | luksemburgiešu |
| J508887 | Europa | A2 | Europa | Eiropa |
| J660606 | der Schweizer | A2 | šveicaras | šveicietis |
| J323261 | als | A2 | kaip | kā |
| J933683 | preiswert | A2 | pigus | izdevīgs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J807105 | die Infektion | B1 | infekcija | infekcija |
| J640936 | die Erhöhung | B1 | padidinimas | paaugstinājums |
| J401730 | der Verbrecher | B1 | nusikaltėlis | noziedznieks |
| J200913 | der Wirt | B1 | smuklininkas | krodzinieks |
| J204503 | konsumieren | B1 | vartoti | patērēt |
| J406272 | die Überweisung | B1 | pavedimas | pārskaitījums |
| J986497 | der/das Plastik | B1 | plastikas | plastmasa |
| J567534 | jederzeit | B1 | bet kada | jebkurā laikā |
| J974761 | die Rufnummer | B1 | telefono numeris | tālruņa numurs |
| J534625 | der Respekt | B1 | pagarba | cieņa |
| J955189 | überprüfen | B1 | tęsinys | pārbaudīt |
| J926088 | vorne | B1 | priekyje | priekšā |
| J223203 | die Klassenarbeit | B1 | kontrolinis darbas | kontroldarbs |
| J939779 | der Unternehmer | B1 | verslininkas | uzņēmējs |
| J287363 | der Alltag | B1 | kasdienybė | ikdiena |
| J324389 | die Versichertenkarte | B1 | sveikatos draudimo kortelė | apdrošināšanas karte |
| J729005 | die Grafik | B1 | grafika | grafika |
| J477427 | das Jahrtausend | B1 | tūkstantmetis | gadu tūkstotis |
| J433934 | wiederholt | B1 | pakartotinai | atkārtoti |
| J901983 | die Halbpension | B1 | pusė pensiono | pusiepansija |
| J879006 | die Bestätigung | B1 | patvirtinimas | apstiprinājums |
| J332286 | das Buffet | B1 | švediškas stalas | bufete |
| J559066 | der Mieter | B1 | nuomininkas | īrnieks |
| J319636 | fair | B1 | sąžiningas | godīgs |
| J886570 | der Strafzettel | B1 | baudos kvitas | soda kvīts |
| J861401 | die Trennung | B1 | išsiskyrimas | šķiršanās |
| J913908 | die Infektion | B1 | smuklininkas | infekcija |
| J148440 | sinnvoll | B1 | prasmingas | jēgpilns |
| J901009 | die Qualifikation | B1 | kvalifikacija | kvalifikācija |
| J836470 | der Wohnort | B1 | gyvenamoji vieta | dzīvesvieta |
| J917699 | das Hilfsmittel | B1 | pagalbinė priemonė | palīglīdzeklis |
| J999907 | der Trend | B1 | tendencija | tendence |
| J284729 | gleichfalls | B1 | taip pat | tāpat arī jums |
| J368944 | schick | B1 | elegantiškas | elegants |
| J274823 | die Wolle | B1 | vilna | vilna |
| J891931 | auseinander | B1 | atskirai | šķirti |
| J766488 | der Pfleger | B1 | slaugytojas | kopējs |
| J551069 | die Therapie | B1 | terapija | terapija |
| J503220 | das Wörterbuch | B1 | žodynas | vārdnīca |
| J423211 | der Rechner | B1 | kompiuteris | dators |
| J824554 | die Zahnbürste | B1 | dantų šepetėlis | zobu birste |
| J346806 | die Lehrstelle | B1 | mokinio vieta | mācekļa vieta |
| J733405 | die Mobilität | B1 | judumas | mobilitāte |
| J110072 | hinterher | B1 | paskui | pēc tam |
| J765882 | die Wissenschaft | B1 | mokslas | zinātne |
| J483612 | die Fantasie | B1 | vaizduotė | fantāzija |
| J343906 | die Struktur | B1 | struktūra | struktūra |
| J631136 | die Enttäuschung | B1 | nusivylimas | vilšanās |
| J178940 | das Golfspiel | B1 | golfo žaidimas | golfa spēle |
| J597591 | der Steward | B1 | stiuardas | stjuarts |
| J408737 | das Mineralwasser | B1 | mineralinis vanduo | minerālūdens |
| J506408 | die Statistik | B1 | statistika | statistika |
| J755544 | genauso | B1 | lygiai taip pat | tieši tāpat |
| J250205 | ansprechen | B1 | užkalbinti | uzrunāt |
| J452227 | die Fortbildung | B1 | kvalifikacijos kėlimas | kvalifikācijas celšana |
| J686283 | zusagen | B1 | sutikti | piekrist |
| J519840 | städtisch | B1 | miesto | pilsētas |
| J607326 | die Planung | B1 | planavimas | plānošana |
| J414690 | das Mobiltelefon | B1 | mobilusis telefonas | mobilais tālrunis |
| J939983 | das Waschmittel | B1 | skalbimo priemonė | mazgāšanas līdzeklis |
| J445688 | der Rabatt | B1 | nuolaida | atlaide |
| J807673 | der Moderator | B1 | laidos vedėjas | vadītājs (raidījuma) |
| J863117 | ungewöhnlich | B1 | neįprastas | neparasts |
| J125321 | das Suchtmittel | B1 | atkarību izraisoša viela | atkarību izraisoša viela |
| J226142 | unterschiedlich | B1 | skirtingas | atšķirīgs |
| J570917 | der Ausdruck | B1 | posakis | izteiciens |
| J328556 | die Besprechung | B1 | pasitarimas | apspriede |
| J744882 | jeweils | B1 | kiekvieną kartą | katrreiz |
| J761704 | der Zeitpunkt | B1 | momentas | brīdis |
| J127398 | der/die Kranke | B1 | ligonis | slimnieks |
| J848815 | maximal | B1 | daugiausia | maksimāli |
| J812075 | der Ingenieur | B1 | inžinierius | inženieris |
| J967245 | der Snack | B1 | užkandis | uzkoda |
| J127119 | Schweiz | B1 | Šveicarija | Šveice |
| J705646 | der Migrant | B1 | migrantas | migrants |
| J361373 | sodass | B1 | todėl | tā ka |
| J188852 | die Konkurrenz | B1 | konkurencija | konkurence |
| J594487 | die Veranstaltung | B1 | renginys | pasākums |
| J968494 | rauf | B1 | aukštyn | augšā |
| J931983 | Daten | B1 | duomenys | dati |
| J873536 | öfter | B1 | dažniau | biežāk |
| J547341 | tanken | B1 | pilti degalų | uzpildīt degvielu |
| J737431 | das Verständnis | B1 | supratimas | sapratne |
| J711058 | betrunken | B1 | girtas | piedzēries |
| J548266 | gucken | B1 | žiūrėti | skatīties |
| J725891 | der Bundeskanzler | B1 | federalinis kancleris | federālais kanclers |
| J295255 | passiv | B1 | pasyvus | pasīvs |
| J312146 | Tierpark | B1 | zoologijos sodas | zooloģiskais dārzs |
| J357629 | farbig | B1 | spalvotas | krāsains |
| J458251 | kaputtmachen | B1 | sulaužyti | salauzt |
| J185859 | die Türkei | B1 | Turkija | Turcija |
| J389101 | das Mountainbike | B1 | kalnų dviratis | kalnu velosipēds |
| J716130 | ausdrucken | B1 | atspausdinti | izdrukāt |
| J291455 | das Verkehrszeichen | B1 | kelio ženklas | ceļa zīme |
| J712331 | salzig | B1 | sūrus | sāļš |
| J171804 | das Modul | B1 | modulis | modulis |
| J740191 | taub | B1 | kurčias | kurls |
| J661702 | der Kopierer | B1 | užsienio | kopētājs |
| J649123 | der Notruf | B1 | skubios pagalbos skambutis | ārkārtas izsaukums |
| J242918 | überprüfen | B1 | patikrinti | pārbaudīt |
| J801353 | die Übersetzung | B1 | vertimas | tulkojums |
| J516963 | abbiegen | B1 | pasukti | nogriezties |
| J412387 | Reform | B1 | reforma | reforma |
| J718491 | abonnieren | B1 | užsiprenumeruoti | abonēt |
| J362816 | der Friede | B1 | taika | miers |
| J497478 | tippen | B1 | spausdinti | rakstīt (uz tastatūras) |
| J956382 | feucht | B1 | drėgnas | mitrs |
| J856253 | die Berufsschule | B1 | profesinė mokykla | arodskola |
| J722761 | die Zeugin | B1 | liudytoja | lieciniece |
| J762757 | begeistert | B1 | sužavėtas | sajūsmināts |
| J602099 | das Abonnement | B1 | prenumerata | abonements |
| J960029 | die Badewanne | B1 | vonia | vanna |
| J871397 | vorhaben | B1 | ketinti | plānot |
| J651402 | das Lexikon | B1 | enciklopedija | enciklopēdija |
| J489419 | ängstlich | B1 | baikštus | bailīgs |
| J856449 | das Zertifikat | B1 | sertifikatas | sertifikāts |
| J891204 | ausreichend | B1 | pakankamas | pietiekams |
| J666998 | der Wissenschaftler | B1 | mokslininkas | zinātnieks |
| J717741 | der Minister | B1 | ministras | ministrs |
| J811452 | viertens | B1 | ketvirta | ceturtkārt |
| J807559 | siezen | B1 | kreiptis „jūs“ | uzrunāt ar „Sie” |
| J492350 | konservativ | B1 | konservatyvus | konservatīvs |
| J538264 | live | B1 | tiesiogiai | tiešraidē |
| J812660 | theoretisch | B1 | teorinis | teorētisks |
| J756429 | das Kraftfahrzeug | B1 | motorinė transporto priemonė | mehāniskais transportlīdzeklis |
| J164239 | der Azubi | B1 | mokinys | māceklis |
| J315411 | die Zutaten | B1 | sudedamosios dalys | sastāvdaļas |
| J310625 | die Wirtschaft | B1 | ūkis | saimniecība |
| J356287 | das Kennzeichen | B1 | valstybinis numeris | numura zīme |
| J268444 | okay | B1 | gerai | labi |
| J202963 | zuordnen | B1 | priskirti | piekārtot |
| J108647 | zuschauen | B1 | stebėti | skatīties |
| J932874 | die Kindertagesstätte | B1 | vaikų darželis | bērnudārzs |
| J728340 | kopieren | B1 | kopijuoti | kopēt |
| J452965 | violett | B1 | violetinis | violets |
| J815508 | das Zeichen | B1 | ženklas | zīme |
| J368805 | das Amt | B1 | įstaiga | iestāde |
| J630648 | googeln | B1 | googlinti | meklēt Google |
| J599784 | verpflegen | B1 | maitinti | ēdināt |
| J594573 | die Feuerwehr | B1 | ugniagesiai | ugunsdzēsēji |
| J117893 | dekorieren | B1 | puošti | dekorēt |
| J121172 | spätestens | B1 | vėliausiai | vēlākais |
| J180030 | der/die Studierende | B1 | studentas | students |
| J297173 | der Kopierer | B1 | kopijavimo aparatas | kopētājs |
| J844093 | das Netzwerk | B1 | tinklas | tīkls |
| J411593 | der Radfahrer | B1 | dviratininkas | velosipēdists |
| J279174 | die Zahncreme | B1 | dantų pasta | zobu pasta |
| J110949 | der Metzger | B1 | mėsininkas | miesnieks |
| J150248 | fällig | B1 | mokėtinas | maksājams |
| J278567 | der Ketschup | B1 | kečupas | kečups |
| J519691 | der Pinguin | B1 | transportas | pingvīns |
| J375366 | zelten | B1 | gyventi palapinėje | dzīvot teltī |
| J827555 | der Lift | B1 | liftas | lifts |
| J182147 | der Abfalleimer | B1 | atkritumu tvertne | atkritumu tvertne |
| J797783 | die Überstunde | B1 | viršvalandis | virsstunda |
| J661255 | das Souvenir | B1 | suvenyras | suvenīrs |
| J355559 | der Spot | B1 | reklaminis klipas | reklāmas klips |
| J321473 | strafbar | B1 | baudžiamas | sodāms |
| J708592 | abwaschen | B1 | plauti indus | mazgāt traukus |
| J828454 | die Zweitsprache | B1 | antroji kalba | otrā valoda |
| J101378 | hochladen | B1 | įkelti | augšupielādēt |
| J954447 | der Kontinent | B1 | žemynas | kontinents |
| J390775 | die Uniform | B1 | uniforma | uniforma |
| J761527 | der Hersteller | B1 | gamintojas | ražotājs |
| J759465 | das Haustier | B1 | naminis gyvūnas | mājdzīvnieks |
| J805066 | der/das Terminal | B1 | terminalas | terminālis |
| J351255 | zählen | B1 | skaičiuoti | skaitīt |
| J969760 | das Alphabet | B1 | abėcėlė | alfabēts |
| J861303 | begrenzt | B1 | ribotas | ierobežots |
| J362302 | betreuen | B1 | prižiūrėti | aprūpēt |
| J231263 | die Ausnahme | B1 | išimtis | izņēmums |
| J298965 | der Lerner | B1 | besimokantysis | apguvējs |
| J612619 | digital | B1 | skaitmeninis | digitāls |
| J853317 | irgendwann | B1 | kada nors | kādreiz |
| J317823 | feststehen | B1 | būt noteiktam | būt noteiktam |
| J245707 | traditionell | B1 | tradicinis | tradicionāls |
| J904805 | die Fachfrau | B1 | specialistė | speciāliste |
| J363477 | der Protest | B1 | protestas | protests |
| J130147 | das Prost | B1 | į sveikatą | prieka! |
| J794064 | die Ausfahrt | B1 | išvažiavimas | izbrauktuve |
| J459902 | die Reservierung | B1 | rezervacija | rezervācija |
| J843380 | umso | B1 | juo labiau | jo |
| J308071 | voneinander | B1 | vienas nuo kito | vienam no otra |
| J511376 | zentral | B1 | centrinis | centrāls |
| J997831 | genehmigen | B1 | leisti | atļaut |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J646479 | die Müllabfuhr | B1 | šiukšlių išvežimas | atkritumu izvešana |
| J809519 | die Terrasse | B1 | terase | terase |
| J361370 | die Wiederholung | B1 | pakartojimas | atkārtojums |
| J645567 | die Vermittlung | B1 | tarpininkavimas | starpniecība |
| J934027 | voraussichtlich | B1 | tikėtina | paredzams |
| J815635 | ernsthaft | B1 | rimtas | nopietns |
| J193513 | die Anwältin | B1 | advokatė | advokāte |
| J794932 | der Bürgermeister | B1 | meras | mērs |
| J838377 | die Akademie | B1 | akademija | akadēmija |
| J634902 | die Sauce | B1 | padažas | mērce |
| J580439 | der Einbrecher | B1 | įsilaužėlis | kramplauzis |
| J499603 | die Mahnung | B1 | priminimas | atgādinājums (par parādu) |
| J508989 | ausschließen | B1 | atmesti | izslēgt |
| J881211 | chic | B1 | elegantiškas | elegants |
| J512033 | die Zange | B1 | replės | knaibles |
| J563852 | gewöhnt | B1 | pripratęs | pieradis |
| J821652 | der Elefant | B1 | dramblys | zilonis |
| J431878 | zugänglich | B1 | prieinamas | pieejams |
| J808000 | der Architekt | B1 | architektas | arhitekts |
| J365461 | dauernd | B1 | nuolat | nepārtraukti |
| J192445 | der Nationalfeiertag | B1 | valsts svētki | valsts svētki |
| J120397 | der Übersetzer | B1 | vertėjas | tulkotājs |
| J202919 | die DVD | B1 | DVD | DVD |
| J928993 | der Bikini | B1 | bikinis | bikini |
| J196321 | feststehen | B1 | būti nuspręstam | būt noteiktam |
| J243625 | der Sozialarbeiter | B1 | sociālais darbinieks | sociālais darbinieks |
| J815197 | die Migration | B1 | migracija | migrācija |
| J421342 | der Hausmeister | B1 | namo prižiūrėtojas | apsaimniekotājs |
| J780287 | die Biologie | B1 | biologija | bioloģija |
| J563614 | lila | B1 | violetinis | violets |
| J767602 | außen | B1 | lauke | ārpusē |
| J661606 | vermissen | B1 | ilgėtis | ilgoties |
| J377291 | schminken | B1 | dažytis | grimēties |
| J747172 | das Suchtmittel | B1 | priklausomybę sukelianti medžiaga | atkarību izraisoša viela |
| J680126 | Ukraine | B1 | Ukraina | Ukraina |
| J312081 | abwärts | B1 | žemyn | lejup |
| J531463 | der Einfall | B1 | idėja | ideja |
| J802829 | der Kunststoff | B1 | plastikas | plastmasa |
| J695900 | die Tradition | B1 | tradicija | tradīcija |
| J239066 | die Fußgängerzone | B1 | pėsčiųjų zona | gājēju zona |
| J684211 | der Antwortbogen | B1 | atsakymų lapas | atbilžu lapa |
| J990945 | die Realität | B1 | tikrovė | realitāte |
| J919817 | der Praktikant | B1 | praktikantas | praktikants |
| J513449 | vergnügt | B1 | linksmas | jautrs |
| J771398 | national | B1 | nacionalinis | nacionāls |
| J274725 | der Krankenwagen | B1 | greitoji pagalba | ātrā palīdzība |
| J801388 | anzeigen | B1 | pranešti policijai | ziņot (policijai) |
| J934124 | der Kursleiter | B1 | kurso vadovas | kursa vadītājs |
| J980283 | der Profi | B1 | profesionalas | profesionālis |
| J727042 | die Zeile | B1 | eilutė | rinda |
| J247982 | die Integration | B1 | integracija | integrācija |
| J211612 | kritisch | B1 | kritiškas | kritisks |
| J467020 | der Abfalleimer | B1 | šiukšliadėžė | atkritumu tvertne |
| J941178 | der Geldautomat | B1 | bankomatas | bankomāts |
| J961151 | das Steak | B1 | kepsnys | steiks |
| J321851 | die Tastatur | B1 | klaviatūra | tastatūra |
| J853129 | erkältet | B1 | peršalęs | saaukstējies |
| J580745 | die Aushilfe | B1 | laikinas darbuotojas | palīgstrādnieks |
| J722984 | ängstlich | B1 | bailīgs | bailīgs |
| J721957 | der Pinguin | B1 | pingvinas | pingvīns |
| J647353 | der Notruf | B1 | skubios pagalbos skambutis • ārkārtas izsaukums | ārkārtas izsaukums |
| J373564 | das Hühnchen | B1 | vištiena | cālis |
| J352680 | rechtlich | B1 | teisinis | juridisks |
| J209371 | das Tram | B1 | tramvajus | tramvajs |
| J557765 | die Entscheidung | B1 | sprendimas | lēmums |
| J365834 | die Erholung | B1 | poilsis | atpūta |
| J832505 | der Tourismus | B1 | turizmas | tūrisms |
| J123509 | der Intensivkurs | B1 | intensyvus kursas | intensīvais kurss |
| J948121 | der Nationalfeiertag | B1 | valstybinė šventė | valsts svētki |
| J939914 | die Einzahlung | B1 | įmoka | iemaksa |
| J874043 | die Unterstützung | B1 | parama | atbalsts |
| J404347 | die Verabredung | B1 | susitikimas | tikšanās |
| J396108 | der Verlierer | B1 | pralaimėjusysis | zaudētājs |
| J335393 | finanziell | B1 | finansinis | finansiāls |
| J820987 | die Nachhilfe | B1 | korepetitoriaus pamokos | privātstundas |
| J915910 | die Reklame | B1 | reklama | reklāma |
| J271743 | die Personalien | B1 | asmens duomenys | personas dati |
| J155704 | spazieren | B1 | vaikščioti | pastaigāties |
| J590329 | aufschreiben | B1 | užsirašyti | pierakstīt |
| J244463 | die Terrasse | B1 | terasa | terase |
| J767152 | die Broschüre | B1 | brošiūra | brošūra |
| J559291 | minimal | B1 | minimalus • minimāls | minimāls |
| J491002 | der Umweltschutz | B1 | aplinkos apsauga | vides aizsardzība |
| J801892 | waagerecht | B1 | horizontalus | horizontāls |
| J743108 | die Arbeitsstelle | B1 | darbo vieta | darbavieta |
| J244290 | nirgendwo | B1 | niekur | nekur |
| J957082 | wahnsinnig | B1 | beprotiškas | traks |
| J956964 | realistisch | B1 | realistiškas | reālistisks |
| J808305 | worum | B1 | apie ką | par ko |
| J102735 | der Zeuge | B1 | liudytojas | liecinieks |
| J393660 | das Sandwich | B1 | sumuštinis | sviestmaize |
| J934464 | das Abo | B1 | prenumerata | abonements |
| J128568 | zurechtkommen | B1 | susitvarkyti | tikt galā |
| J518469 | korrigieren | B1 | taisyti | labot |
| J123534 | zuständig | B1 | atsakingas | atbildīgs |
| J358430 | die Ausgabe | B1 | leidimas | izdevums |
| J335202 | staubsaugen | B1 | siurbti dulkes | sūkt putekļus |
| J280640 | cool | B1 | šaunus | forši |
| J219071 | worüber | B1 | apie ką | par ko |
| J663747 | der Anspruch | B1 | reikalavimas | prasība |
| J109355 | runterwerfen | B1 | numesti žemyn | nomest lejā |
| J744631 | unheimlich | B1 | baugus | baismīgs |
| J237678 | die Annonce | B1 | skelbimas | sludinājums |
| J615601 | der Kloß | B1 | kukulis | klimpa |
| J627861 | selber | B1 | pats | pats |
| J140755 | zugehen | B1 | vykti | notikt |
| J673246 | der Klick | B1 | spustelėjimas | klikšķis |
| J953004 | die Teilzeit | B1 | ne visas darbo laikas | nepilna slodze |
| J702184 | anschnallen | B1 | prisisegti | piesprādzēties |
| J728262 | die Mülltonne | B1 | šiukšlių konteineris | atkritumu konteiners |
| J212504 | stilistisch | B1 | stilistinis | stilistisks |
| J600110 | die Fortsetzung | B1 | tęsinys | turpinājums |
| J168258 | mailen | B1 | siųsti el. laišką | sūtīt e-pastu |
| J721904 | die Entlassung | B1 | atleidimas | atlaišana |
| J239980 | die Betreuung | B1 | priežiūra | aprūpe |
| J356235 | absolut | B1 | visiškai | absolūti |
| J759032 | die Metropole | B1 | didmiestis | metropole |
| J711965 | das Kraftfahrzeug | B1 | mehāniskais transportlīdzeklis | mehāniskais transportlīdzeklis |
| J665566 | die Couch | B1 | sofa | dīvāns |
| J773277 | ukrainisch | B1 | ukrainietiškas | ukraiņu |
| J391303 | operieren | B1 | operuoti | operēt |
| J791660 | der Schreck | B1 | išgąstis | izbīlis |
| J442652 | der/das Terminal | B1 | terminalas • terminālis | terminālis |
| J331801 | die Präsentation | B1 | pristatymas | prezentācija |
| J393499 | zerstören | B1 | sunaikinti | iznīcināt |
| J157920 | der Transport | B1 | transportas | transports |
| J921986 | der Manager | B1 | vadybininkas | menedžeris |
| J381846 | die Überraschung | B1 | staigmena | pārsteigums |
| J499445 | ausländisch | B1 | užsienio | ārzemju |
| J397994 | die Vermietung | B1 | nuoma | izīrēšana |
| J736649 | sämtliche | B1 | visi | visi |
| J599211 | aufwachen | B1 | pabusti | pamosties |
| J733178 | wirken | B1 | veikti | iedarboties |
| J614238 | die Forschung | B1 | tyrimas | pētniecība |
| J577934 | zahlreich | B1 | gausus | daudzi |
| J654660 | der Knödel | B1 | kukulis | klimpa |
| J994603 | einschließlich | B1 | įskaitant | ieskaitot |
| J824647 | der Ukrainer | B1 | ukrainietis | ukrainis |
| J389312 | regional | B1 | regioninis | reģionāls |
| J574589 | zukünftig | B1 | būsimas | nākotnes |
| J502634 | wütend | B1 | įsiutęs | nikns |
| J568994 | der Beleg | B1 | kvitas | čeks |
| J390311 | der Bundestag | B1 | Bundestāgs | Bundestāgs |
| J118218 | die Show | B1 | šou | šovs |
| J793967 | der/die Tote | B1 | mirusysis | mirušais |
| J261503 | interkulturell | B1 | tarpkultūrinis | starpkultūru |
| J903883 | der Migrant | B1 | migrantas • migrants | migrants |
| J640489 | tagsüber | B1 | dieną | dienā |
| J659813 | die Fantasie | B1 | fantāzija | fantāzija |
| J895289 | abheben | B1 | išimti | izņemt (naudu) |
| J454658 | der Tagesablauf | B1 | dienotvarkė | dienas kārtība |
| J425942 | die Begründung | B1 | pagrindimas | pamatojums |
| J210372 | die Kommunikation | B1 | bendravimas | saziņa |
| J782806 | der Killer | B1 | žudikas | slepkava |
| J730833 | die Methode | B1 | metodas | metode |
| J885682 | pauschal | B1 | bendras | kopumā |
| J273108 | vormittags | B1 | prieš pietus | priekšpusdienā |
| J985874 | einzahlen | B1 | įmokėti | iemaksāt |
| J761604 | die City | B1 | miesto centras | pilsētas centrs |
| J258360 | das Cola | B1 | kola | kola |
| J321966 | die Recherche | B1 | paieška | izpēte |
| J541314 | anhaben | B1 | vilkėti | būt mugurā |
| J430025 | das Taschentuch | B1 | nosinė | kabatlakats |
| J311663 | die DVD | B1 | staigmena | DVD |
| J731998 | die Fitness | B1 | fitnesas | fitness |
| J773902 | die Milliarde | B1 | milijardas | miljards |
| J493970 | mittags | B1 | vidurdienį | pusdienlaikā |
| J511458 | abmachen | B1 | susitarti | vienoties |
| J475912 | der Sozialarbeiter | B1 | socialinis darbuotojas | sociālais darbinieks |
| J892562 | das Erlebnis | B1 | išgyvenimas | piedzīvojums |
| J546525 | ankündigen | B1 | pranešti | paziņot |
| J501452 | die Mittelschule | B1 | vidurinė mokykla | vidusskola |
| J813206 | der Bundespräsident | B1 | federalinis prezidentas | federālais prezidents |
| J128960 | der Betreuer | B1 | prižiūrėtojas | aprūpētājs |
| J434648 | der Gehsteig | B1 | šaligatvis | ietve |
| J975890 | nützen | B1 | praversti | noderēt |
| J408264 | der Bundestag | B1 | Bundestagas | Bundestāgs |
| J951113 | das Forum | B1 | forumas | forums |
| J675540 | statistisch | B1 | statistinis | statistisks |
| J183340 | der Umtausch | B1 | keitimas | apmaiņa |
| J377495 | das Dessert | B1 | desertas | deserts |
| J670221 | reduzieren | B1 | sumažinti | samazināt |
| J739350 | installieren | B1 | įdiegti | instalēt |
| J169463 | die Wanderung | B1 | žygis | pārgājiens |
| J175398 | präsentieren | B1 | pristatyti | prezentēt |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J305951 | anschaffen | B1 | įsigyti | iegādāties |
| J677308 | türkisch | B1 | turkiškas | turku |
| J644982 | entsorgen | B1 | utilizuoti | utilizēt |
| J486143 | der Einbruch | B1 | įsilaužimas | ielaušanās |
| J743743 | der Fachmann | B1 | specialistas | speciālists |
| J988370 | die Theorie | B1 | teorija | teorija |
| J639894 | die Gitarre | B1 | gitara | ģitāra |
| J354571 | geschieden | B1 | išsiskyręs | šķīries |
| J954163 | ausrichten | B1 | perduoti | nodot (ziņu) |
| J993353 | befriedigend | B1 | patenkinamas | apmierinošs |
| J612770 | das Studio | B1 | supratimas | studija |
| J591561 | der Akku | B1 | akumuliatorius | akumulators |
| J101592 | die Vollzeit | B1 | visas darbo laikas | pilna slodze |
| J115574 | speziell | B1 | ypatingas | īpašs |
| J360176 | zumindest | B1 | bent jau | vismaz |
| J492945 | der Anbieter | B1 | paslaugų teikėjas | pakalpojumu sniedzējs |
| J686430 | die Betriebsrätin | B1 | darbo tarybos narė | uzņēmuma padomes locekle |
| J128497 | die Reportage | B1 | reportažas | reportāža |
| J618999 | die Technologie | B1 | technologija | tehnoloģija |
| J770831 | garantieren | B1 | garantuoti | garantēt |
| J698983 | die Wunde | B1 | žaizda | brūce |
| J739341 | normalerweise | B1 | paprastai | parasti |
| J181936 | die Bedienungsanleitung | B1 | naudojimo instrukcija | lietošanas instrukcija |
| J973065 | der Wohnsitz | B1 | deklaruota gyvenamoji vieta | dzīvesvieta (deklarētā) |
| J444186 | die Unterlagen | B1 | dokumentai | dokumenti |
| J536271 | die Umfrage | B1 | apklausa | aptauja |
| J393239 | anerkennen | B1 | pripažinti | atzīt |
| J542372 | die Software | B1 | programinė įranga | programmatūra |
| J771028 | die Steckdose | B1 | elektros lizdas | kontaktligzda |
| J172955 | die Zahlung | B1 | mokėjimas | maksājums |
| J646363 | anschließen | B1 | prijungti | pieslēgt |
| J515556 | hupen | B1 | signalizuoti | taurēt |
| J991142 | hinweisen | B1 | nurodyti | norādīt |
| J478949 | der Profisportler | B1 | profesionalus sportininkas | profesionāls sportists |
| J549316 | das Golf | B1 | golfas | golfs |
| J812261 | wohl | B1 | tikriausiai | laikam |
| J664770 | ausreichen | B1 | pakakti | pietikt |
| J662744 | flexibel | B1 | lankstus | elastīgs |
| J542303 | beantragen | B1 | prašyti | pieprasīt |
| J761849 | die Mathe | B1 | matematika | matemātika |
| J109854 | Medien | B1 | žiniasklaida | plašsaziņas līdzekļi |
| J786775 | die Wirkung | B1 | poveikis | iedarbība |
| J838024 | ausfallen | B1 | neįvykti | nenotikt |
| J823925 | die Förderung | B1 | parama | atbalsts |
| J440245 | twittern | B1 | tviteriuoti | tvītot |
| J566527 | die Zeichnung | B1 | piešinys | zīmējums |
| J336691 | verliebt | B1 | įsimylėjęs | iemīlējies |
| J428058 | die Zustimmung | B1 | sutikimas | piekrišana |
| J526685 | der Bauernhof | B1 | ūkis | lauku sēta |
| J112582 | das Tennis | B1 | tenisas | teniss |
| J150331 | der Laster | B1 | sunkvežimis | kravas automašīna |
| J469345 | die Übernachtung | B1 | nakvynė | nakšņošana |
| J646019 | die Schulden | B1 | skolos | parādi |
| J672416 | der Swimmingpool | B1 | baseinas | peldbaseins |
| J428032 | spüren | B1 | jausti | sajust |
| J218824 | die Plattform | B1 | platforma | platforma |
| J405255 | das Studio | B1 | studija | studija |
| J603808 | das Girokonto | B1 | einamoji sąskaita | norēķinu konts |
| J806034 | die Überzeugung | B1 | įsitikinimas | pārliecība |
| J785850 | die Jugendherberge | B1 | jaunimo nakvynės namai | jauniešu viesnīca |
| J229823 | virtuell | B1 | virtualus | virtuāls |
| J313115 | beruflich | B1 | profesinis | profesionāls |
| J350615 | das Müsli | B1 | musli | musli |
| J812902 | neulich | B1 | neseniai | nesen |
| J519149 | der Faktor | B1 | veiksnys | faktors |
| J151592 | voraussichtlich | B1 | paredzams | paredzams |
| J450442 | alternativ | B1 | alternatyvus | alternatīvs |
| J210700 | das Smartphone | B1 | išmanusis telefonas | viedtālrunis |
| J650544 | vorhin | B1 | ką tik | nupat |
| J118279 | der Song | B1 | daina | dziesma |
| J712064 | das Trinkgeld | B1 | arbatpinigiai | dzeramnauda |
| J706946 | bloggen | B1 | rašyti tinklaraštį | rakstīt blogu |
| J417772 | minimal | B1 | minimalus | minimāls |
| J161945 | die Diskothek | B1 | diskoteka | diskotēka |
| J383875 | ausschließlich | B1 | tik | tikai |
| J508496 | Wunder | B1 | stebuklas | brīnums |
| J822815 | verschmutzen | B1 | teršti | piesārņot |
| J356937 | der Bundesrat | B1 | Bundesratas | Bundesrāts |
| J916762 | das Müsli | B1 | dribsnių mišinys | musli |
| J668414 | Ostsee | B1 | Baltijos jūra | Baltijas jūra |
| J622800 | die Forderung | B1 | reikalavimas | prasība |
| J209586 | die Rückmeldung | B1 | grįžtamasis ryšys | atgriezeniskā saite |
| J730246 | soviel | B1 | kiek | cik |
| J873523 | zusätzlich | B1 | papildomas | papildu |
| J995833 | inklusive | B1 | įskaitant | ieskaitot |
| J449190 | die Kneipe | B1 | aludė | krogs |
| J225496 | die Unterhaltung | B1 | pokalbis | saruna |
| J655975 | die Distanz | B1 | atstumas | attālums |
| J222219 | der Anrufbeantworter | B1 | autoatsakiklis | automātiskais atbildētājs |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J112181 | hochgehen | B2 | uzsprāgt | uzsprāgt |
| J853631 | mitspielen | B2 | dalyvauti | spēlēt līdzi |
| J959092 | scannen | B2 | nuskaityti | skenēt |
| J729924 | die Funktion | B2 | funkcija | funkcija |
| J517145 | weitermachen | B2 | turpināt | turpināt |
| J865925 | vereinen | B2 | suvienyti | apvienot |
| J949587 | hinterlassen | B2 | palikti | atstāt |
| J980307 | der/das Alien | B2 | ateivis | citplanētietis |
| J276698 | elektronisch | B2 | elektroninis | elektronisks |
| J630067 | die Munition | B2 | šaudmenys | munīcija |
| J633773 | derzeit | B2 | pašlaik | pašlaik |
| J142789 | die Website | B2 | interneto svetainė | tīmekļa vietne |
| J503930 | immerhin | B2 | vis dėlto | tomēr |
| J774579 | schubsen | B2 | pagrūst | pagrūst |
| J261877 | erstechen | B2 | subadyti | nodurt |
| J305613 | drauf | B2 | tikrai | virsū |
| J289368 | zueinander | B2 | išbandyti | vienam pret otru |
| J893089 | der Tiger | B2 | tigras | tīģeris |
| J209554 | der Whisky | B2 | viskis | viskijs |
| J894652 | der Bischof | B2 | vyskupas | bīskaps |
| J860223 | woran | B2 | apie ką | pie kā |
| J318856 | kichern | B2 | kikenti | ķiķināt |
| J251127 | der Graf | B2 | grafas | grāfs |
| J114980 | die Melodie | B2 | melodija | melodija |
| J450110 | wimmern | B2 | inkšti | vaidēt |
| J692799 | der Kurier | B2 | kurjeris | kurjers |
| J639887 | die Wende | B2 | posūkis | pagrieziens |
| J288951 | letztendlich | B2 | galiausiai | galu galā |
| J550112 | das Echo | B2 | aidas | atbalss |
| J943686 | der Wurm | B2 | kirminas | tārps |
| J847547 | ausrauben | B2 | apiplėšti | aplaupīt |
| J383140 | stundenlang | B2 | valandų valandas | stundām ilgi |
| J614309 | vornehm | B2 | kilmingas | cēls |
| J316528 | das Archiv | B2 | archyvas | arhīvs |
| J572376 | der Highway | B2 | greitkelis | šoseja |
| J749189 | besagen | B2 | reikšti | nozīmēt |
| J363260 | antreten | B2 | stāties (amatā) | stāties (amatā) |
| J624424 | die Ewigkeit | B2 | mūžība | mūžība |
| J890232 | vorerst | B2 | pagaidām | pagaidām |
| J215291 | eklig | B2 | šlykštus | pretīgs |
| J714526 | der Vetter | B2 | pusbrolis | brālēns |
| J296749 | der Besitz | B2 | nuosavybė | īpašums |
| J984797 | fertigmachen | B2 | užbaigti | pabeigt |
| J468417 | der Gestank | B2 | smarvė | smirdoņa |
| J542814 | anheuern | B2 | pasamdyti | nolīgt |
| J865493 | der Tower | B2 | skrydžių valdymo bokštas | vadības tornis |
| J447856 | japanisch | B2 | japoniškas | japāņu |
| J189023 | vorbeischauen | B2 | užsukti | ienākt ciemos |
| J514374 | hilfreich | B2 | naudingas | noderīgs |
| J241331 | deaktivieren | B2 | išjungti | deaktivizēt |
| J923313 | der Coach | B2 | treneris | treneris |
| J464522 | wiederkommen | B2 | sugrįžti | atnākt atpakaļ |
| J809872 | zurecht | B2 | pagrįstai | pareizi |
| J493392 | der Check | B2 | patikrinimas | pārbaude |
| J402740 | der Sultan | B2 | sultonas | sultāns |
| J650295 | der/das Kilo | B2 | kilogramas | kilograms |
| J172088 | das Angesicht | B2 | veidas | seja |
| J605266 | die Ressource | B2 | išteklius | resurss |
| J835548 | irgendjemand | B2 | kas nors | kāds |
| J814622 | der Terrorist | B2 | teroristas | terorists |
| J387081 | das Monster | B2 | pabaisa | briesmonis |
| J944629 | mexikanisch | B2 | meksikietiškas | meksikāņu |
| J813314 | das Motel | B2 | motelis | motelis |
| J942735 | der Schwachsinn | B2 | nesąmonė | muļķības |
| J585224 | anfahren | B2 | partrenkti | uzbraukt |
| J841984 | umbringen | B2 | nužudyti | nogalināt |
| J456445 | der Admiral | B2 | admirolas | admirālis |
| J500776 | rumlaufen | B2 | slankioti | staigāt apkārt |
| J349281 | reichlich | B2 | gausus | bagātīgs |
| J335464 | betreten | B2 | įžengti | ieiet |
| J272887 | der Abdruck | B2 | atspaudas | nospiedums |
| J742395 | vertreiben | B2 | išvaryti | padzīt |
| J443077 | der Cowboy | B2 | kaubojus | kovbojs |
| J991901 | rauslassen | B2 | išleisti | izlaist ārā |
| J959545 | die Zauberei | B2 | kvailys | burvestība |
| J473089 | weggehen | B2 | išeiti | aiziet |
| J942827 | besorgt | B2 | susirūpinęs | norūpējies |
| J752316 | der Besitz | B2 | išsisukti | īpašums |
| J890729 | hinsehen | B2 | paskatīties | paskatīties |
| J382422 | reinkommen | B2 | įeiti | ienākt |
| J263705 | die Liga | B2 | lyga | līga |
| J903740 | biologisch | B2 | biologinis | bioloģisks |
| J553440 | der Zauber | B2 | burtai | burvība |
| J110532 | ausliefern | B2 | išduoti | izdot |
| J210135 | verbannen | B2 | ištremti | izraidīt |
| J496417 | das Universum | B2 | visata | Visums |
| J262457 | besoffen | B2 | girtas | piedzēries |
| J288110 | reingehen | B2 | įeiti | ieiet iekšā |
| J126645 | weiterhin | B2 | toliau | arī turpmāk |
| J687793 | primitiv | B2 | primityvus | primitīvs |
| J728550 | naiv | B2 | naivus | naivs |
| J970126 | spirituell | B2 | dvasinis | garīgs |
| J182692 | aufwachsen | B2 | užaugti | uzaugt |
| J103580 | der Dolch | B2 | durklas | duncis |
| J154040 | die Einsamkeit | B2 | vienatvė | vientulība |
| J112097 | auffangen | B2 | sugauti | noķert |
| J527165 | die Uhrzeit | B2 | laikas | pulksteņa laiks |
| J499148 | mitbekommen | B2 | pastebėti | uztvert |
| J948406 | die Fee | B2 | fėja | feja |
| J415533 | nachkommen | B2 | ateiti vėliau | nākt pakaļ |
| J986374 | ausfindig | B2 | surasti | atrodams (ausfindig machen) |
| J480378 | weswegen | B2 | kodėl | kāpēc |
| J687047 | der Ermittler | B2 | tyrėjas | izmeklētājs |
| J758832 | aufdecken | B2 | atskleisti | atklāt |
| J685906 | aufsetzen | B2 | užsidėti • uzlikt | uzlikt |
| J928690 | aktivieren | B2 | aktyvuoti | aktivizēt |
| J515590 | hopp | B2 | op | hop |
| J496327 | das Casino | B2 | kazino | kazino |
| J631298 | rummachen | B2 | glamonėtis | skūpstīties |
| J181094 | der Alkoholiker | B2 | alkoholikas | alkoholiķis |
| J506863 | verschonen | B2 | pasigailėti | saudzēt |
| J922153 | einbauen | B2 | įmontuoti | iebūvēt |
| J366306 | identisch | B2 | identiškas | identisks |
| J266306 | igitt | B2 | fui | fui |
| J445891 | der Geier | B2 | grifas | grifs |
| J796385 | wollen | B2 | norėti | gribēt |
| J541325 | moralisch | B2 | moralinis | morāls |
| J634252 | schnappen | B2 | čiupti | sagrābt |
| J136361 | der Ritter | B2 | riteris | bruņinieks |
| J269674 | die Version | B2 | versija | versija |
| J761820 | der Jeep | B2 | džipas | džips |
| J804968 | der Abschaum | B2 | padugnės | padibenes |
| J850866 | bewusstlos | B2 | be sąmonės | bezsamaņā |
| J309629 | der Junior | B2 | jaunesnysis | juniors |
| J665395 | die Emotion | B2 | emocija | emocija |
| J234905 | der Knecht | B2 | bernas | kalps |
| J905185 | zuschlagen | B2 | smogti | iesist |
| J287266 | magisch | B2 | magiškas | maģisks |
| J598536 | das Gebiss | B2 | dantys | zobi |
| J740920 | der Freak | B2 | keistuolis | dīvainis |
| J952620 | die Nachbarschaft | B2 | kaimynystė | apkaime |
| J115533 | ermorden | B2 | nužudyti | noslepkavot |
| J180889 | der/das Dschungel | B2 | džiunglės | džungļi |
| J341708 | die Vision | B2 | vizija | vīzija |
| J750614 | der Sektor | B2 | sektorius | sektors |
| J830003 | anderthalb | B2 | pusantro | pusotra |
| J238168 | das Tagebuch | B2 | dienoraštis | dienasgrāmata |
| J318087 | der Teenager | B2 | paauglys | pusaudzis |
| J419397 | pennen | B2 | snausti | gulēt (sarunvalodā) |
| J478206 | komplex | B2 | sudėtingas | komplekss |
| J424817 | der Anfall | B2 | priepuolis | lēkme |
| J442716 | das Budget | B2 | biudžetas | budžets |
| J785817 | das Attentat | B2 | pasikėsinimas | atentāts |
| J657071 | die Heiligkeit | B2 | šventumas | svētums |
| J904820 | der Albtraum | B2 | košmaras | murgs |
| J288749 | der Chinese | B2 | kinas | ķīnietis |
| J319091 | hegen | B2 | puoselėti | lolot |
| J216433 | die Zigarre | B2 | cigaras | cigārs |
| J912891 | der Jet | B2 | reaktyvinis lėktuvas | reaktīvā lidmašīna |
| J971633 | einfangen | B2 | pagauti | noķert |
| J631826 | der Zwang | B2 | prievarta | piespiešana |
| J966690 | selbe | B2 | tas pats | tas pats |
| J829518 | der Zugriff | B2 | prieiga | piekļuve |
| J684039 | beschneiden | B2 | apkarpyti | apgriezt |
| J285987 | beichten | B2 | išpažinti | izsūdzēt grēkus |
| J613258 | verfehlen | B2 | nepataikyti | netrāpīt |
| J882490 | der Angreifer | B2 | užpuolikas | uzbrucējs |
| J879954 | zehn | B2 | dešimt | desmit |
| J992186 | schwedisch | B2 | švediškas | zviedru |
| J212154 | durchgeknallt | B2 | pakvaišęs | sajucis |
| J740843 | hinweg | B2 | per | pāri |
| J755621 | der Verlass | B2 | patikimumas | paļaušanās |
| J983242 | offenbaren | B2 | atskleisti | atklāt |
| J841081 | logisch | B2 | logiškas | loģisks |
| J762125 | der Thron | B2 | sostas | tronis |
| J382282 | quietschen | B2 | girgždėti | čīkstēt |
| J376167 | West | B2 | vakarai | rietumi |
| J174860 | die Predigt | B2 | pamokslas | sprediķis |
| J747036 | das Set | B2 | rinkinys | komplekts |
| J558798 | klassisch | B2 | klasikinis | klasisks |
| J972706 | vorgeben | B2 | apsimesti | izlikties |
| J323326 | zart | B2 | švelnus | maigs |
| J771201 | wegkommen | B2 | ištrūkti | tikt prom |
| J396143 | christlich | B2 | krikščioniškas | kristīgs |
| J346357 | die Zivilisation | B2 | civilizacija | civilizācija |
| J270395 | wiedererkennen | B2 | atpažinti | atpazīt |
| J569264 | die Ehrlichkeit | B2 | sąžiningumas | godīgums |
| J379793 | die Mama | B2 | mama | mamma |
| J114797 | der Kram | B2 | šlamštas | krāmi |
| J742498 | durchziehen | B2 | įvykdyti iki galo | novest līdz galam |
| J770942 | die Witwe | B2 | našlė • atraitne | atraitne |
| J549797 | die Trompete | B2 | trimitas | trompete |
| J265837 | die Statue | B2 | statula | statuja |
| J970470 | die Suche | B2 | meklēšana | meklēšana |
| J166139 | der Raub | B2 | plėšimas | laupīšana |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J649867 | das Privileg | B2 | privilegija | privilēģija |
| J877457 | der Kommandant | B2 | vadas | komandieris |
| J132346 | anonym | B2 | anoniminis | anonīms |
| J464700 | quitt | B2 | atsiskaitę | kvit |
| J852434 | kreischen | B2 | klykti | spiegt |
| J214877 | der Knall | B2 | trenksmas | blīkšķis |
| J559064 | dreckig | B2 | purvinas | netīrs |
| J571231 | der Sumpf | B2 | pelkė | purvs |
| J871671 | der Premierminister | B2 | ministras pirmininkas | premjerministrs |
| J334632 | der Status | B2 | statusas | statuss |
| J106568 | die Kombination | B2 | derinys | kombinācija |
| J291400 | die Legende | B2 | legenda | leģenda |
| J619635 | der Deal | B2 | sandoris | darījums |
| J872314 | die Dankbarkeit | B2 | dėkingumas | pateicība |
| J164082 | der Single | B2 | vienišius | neprecēts cilvēks |
| J326658 | der Zwerg | B2 | nykštukas | rūķis |
| J334959 | der Yankee | B2 | jankis | jenkijs |
| J445004 | der Wal | B2 | banginis | valis |
| J339731 | anfassen | B2 | paliesti | pieskarties |
| J738902 | definieren | B2 | apibrėžti | definēt |
| J987263 | die Division | B2 | divizija | divīzija |
| J893145 | psychologisch | B2 | psichologinis | psiholoģisks |
| J835582 | antreten | B2 | pradėti eiti pareigas | stāties (amatā) |
| J584081 | der Zentimeter | B2 | centimetras | centimetrs |
| J581119 | tragisch | B2 | tragiškas | traģisks |
| J361452 | die Phase | B2 | fazė | fāze |
| J703971 | rausholen | B2 | ištraukti | izvilkt ārā |
| J462259 | anvertrauen | B2 | patikėti | uzticēt |
| J120814 | evakuieren | B2 | evakuoti | evakuēt |
| J682866 | hochgehen | B2 | sprogti | uzsprāgt |
| J122195 | biologisch | B2 | susirūpinęs | bioloģisks |
| J366627 | das Experiment | B2 | eksperimentas | eksperiments |
| J608089 | unfassbar | B2 | neįtikėtinas | neaptverams |
| J128280 | reinziehen | B2 | įtraukti | ievilkt |
| J340943 | der Therapeut | B2 | terapeutas | terapeits |
| J298105 | der Berliner | B2 | berlynietis | berlīnietis |
| J162957 | verdecken | B2 | uždengti | aizsegt |
| J113237 | unsichtbar | B2 | nematomas | neredzams |
| J772092 | die Predigt | B2 | sprediķis | sprediķis |
| J830658 | der Anblick | B2 | vaizdas | skats |
| J121383 | der Teufel | B2 | velnias | velns |
| J903826 | der Leutnant | B2 | leitenantas | leitnants |
| J877396 | die Formel | B2 | formulė | formula |
| J374816 | entschieden | B2 | ryžtingas | apņēmīgs |
| J445481 | die Karre | B2 | kledaras | vecs auto |
| J530764 | ergehen | B2 | sektis | klāties |
| J305071 | hingehen | B2 | nueiti ten | aiziet turp |
| J791536 | schiefgehen | B2 | nepavykti | neizdoties |
| J362425 | der Eindringling | B2 | įsibrovėlis | iebrucējs |
| J645285 | segnen | B2 | laiminti | svētīt |
| J438455 | hinkommen | B2 | nusigauti | nokļūt |
| J429809 | der Aufstand | B2 | sukilimas | sacelšanās |
| J325246 | der Kater | B2 | katinas • runcis | runcis |
| J529545 | verflucht | B2 | prakeiktas | nolādēts |
| J868077 | die Ausschau | B2 | dairymasis | raudzīšanās |
| J568525 | der Charme | B2 | žavesys | šarms |
| J671127 | die Patrouille | B2 | patrulis | patruļa |
| J941616 | rauskriegen | B2 | išsiaiškinti | izdibināt |
| J244154 | lesbisch | B2 | lesbietiškas | lesbisks |
| J109656 | wovor | B2 | ko | no kā |
| J306025 | die Kommode | B2 | komoda | kumode |
| J376507 | der Clown | B2 | klounas | klauns |
| J601765 | das Motiv | B2 | motyvas | motīvs |
| J404434 | antun | B2 | padaryti | nodarīt |
| J858568 | das Timing | B2 | laiko parinkimas | laika izvēle |
| J405674 | aufsteigen | B2 | pakilti • pacelties | pacelties |
| J387620 | der Wahnsinn | B2 | beprotybė | neprāts |
| J527529 | wiehern | B2 | žvengti | zviegt |
| J308867 | worauf | B2 | ant ko | uz ko |
| J988302 | der Henker | B2 | budelis | bende |
| J565475 | freigeben | B2 | atlaisvinti | atbrīvot |
| J786670 | das Argument | B2 | argumentas | arguments |
| J546116 | der Flecken | B2 | dėmė | traips |
| J392403 | der Roboter | B2 | robotas | robots |
| J284936 | misstrauisch | B2 | nepatiklus | neuzticīgs |
| J678639 | bedauerlich | B2 | apgailėtinas | nožēlojams |
| J661387 | hinkriegen | B2 | sugebėti | padarīt |
| J767379 | das Turnier | B2 | turnyras | turnīrs |
| J983283 | der Champion | B2 | čempionas | čempions |
| J145326 | hinfahren | B2 | nuvažiuoti | aizbraukt turp |
| J656848 | die Enge | B2 | ankštumas | šaurība |
| J920182 | zufolge | B2 | pagal | saskaņā ar |
| J211165 | sacht | B2 | švelniai | viegli |
| J908116 | technisch | B2 | techninis | tehnisks |
| J960675 | schmuggeln | B2 | kontrabanda gabenti | kontrabandēt |
| J692128 | definitiv | B2 | tikrai | noteikti |
| J403437 | der Senator | B2 | senatorius | senators |
| J881816 | der Feigling | B2 | bailys | gļēvulis |
| J147835 | bewaffnen | B2 | apginkluoti | apbruņot |
| J436217 | der Amerikaner | B2 | amerikietis | amerikānis |
| J557629 | der Psychopath | B2 | psichopatas | psihopāts |
| J707262 | engagieren | B2 | pasamdyti | angažēt |
| J293177 | woanders | B2 | kitur | kaut kur citur |
| J425429 | die Zauberei | B2 | kerai | burvestība |
| J843554 | ausflippen | B2 | pasiusti | zaudēt savaldību |
| J260769 | das Motto | B2 | šūkis | devīze |
| J530305 | die Frequenz | B2 | dažnis | frekvence |
| J113157 | der Knabe | B2 | berniukas | zēns |
| J395141 | davonkommen | B2 | išsisukti | izsprukt |
| J767893 | die Flagge | B2 | vėliava | karogs |
| J216860 | die Sicht | B2 | matomumas | redzamība |
| J503849 | der Scherz | B2 | pokštas | joks |
| J164234 | weitermachen | B2 | tęsti | turpināt |
| J191458 | rauskommen | B2 | išeiti | iznākt ārā |
| J474347 | das Meeting | B2 | susitikimas | sanāksme |
| J765435 | der Fluch | B2 | prakeiksmas | lāsts |
| J748026 | physisch | B2 | fizinis | fizisks |
| J938278 | der Flieger | B2 | lėktuvas | lidmašīna |
| J113722 | dastehen | B2 | stovėti ten | stāvēt |
| J171503 | auftreiben | B2 | gauti | sadabūt |
| J743978 | der Gewinner | B2 | nugalėtojas | uzvarētājs |
| J922182 | der Ausbruch | B2 | tėtis | izlaušanās |
| J503138 | der Produzent | B2 | prodiuseris | producents |
| J976501 | das Outfit | B2 | apranga | tērps |
| J761106 | entfernt | B2 | tolimas | attāls |
| J686634 | der Rebell | B2 | sukilėlis | dumpinieks |
| J396023 | zueinander | B2 | vienas prie kito | vienam pret otru |
| J914462 | untergehen | B2 | nuskęsti | nogrimt |
| J390207 | der Prophet | B2 | pranašas | pravietis |
| J384677 | antik | B2 | antikinis | antīks |
| J773022 | der Abgeordneter | B2 | parlamentaras | deputāts |
| J155433 | der Knabe | B2 | zēns | zēns |
| J600808 | der General | B2 | generolas | ģenerālis |
| J438494 | ausbrechen | B2 | pabėgti | izbēgt |
| J240512 | der Tempel | B2 | šventykla | templis |
| J762572 | die Mafia | B2 | mafija | mafija |
| J517502 | die Crew | B2 | įgula | apkalpe |
| J860252 | zerrissen | B2 | suplėšytas | saplēsts |
| J154423 | die Abreise | B2 | išvykimas | aizbraukšana |
| J248658 | das Wrack | B2 | nuolaužos | vraks |
| J328911 | die Reichweite | B2 | siekiamumas | sniedzamība |
| J559844 | die Unschuld | B2 | nekaltumas | nevainība |
| J887572 | der Pudel | B2 | pudelis | pūdelis |
| J294249 | wiederhaben | B2 | atgauti | dabūt atpakaļ |
| J195320 | geheimnisvoll | B2 | paslaptingas | noslēpumains |
| J532842 | drunter | B2 | po apačia | apakšā |
| J423560 | die Magd | B2 | tarnaitė | kalpone |
| J437704 | jedermann | B2 | kiekvienas | ikviens |
| J708932 | das Komitee | B2 | komitetas | komiteja |
| J451381 | verloren | B2 | pamestas | pazudis |
| J849954 | der Schwachkopf | B2 | kvailys | muļķis |
| J365601 | einbringen | B2 | duoti | ienest |
| J237421 | der Football | B2 | amerikietiškasis futbolas | amerikāņu futbols |
| J384530 | die Veranda | B2 | veranda | veranda |
| J778029 | hierbei | B2 | čia | pie tam |
| J457302 | der Bock | B2 | ožys | āzis |
| J533034 | die Kreatur | B2 | padaras | radījums |
| J731374 | profitieren | B2 | gauti naudos | gūt labumu |
| J706526 | eingreifen | B2 | įsikišti | iejaukties |
| J617328 | nervig | B2 | erzinantis | kaitinošs |
| J142554 | recherchieren | B2 | tirti | pētīt |
| J794397 | der Standort | B2 | vieta | atrašanās vieta |
| J898926 | irgend | B2 | koks nors | kaut |
| J939152 | das Pfund | B2 | svaras | mārciņa |
| J857052 | nachsehen | B2 | patikrinti | pārbaudīt |
| J875283 | das Kompliment | B2 | komplimentas | kompliments |
| J461922 | die Allianz | B2 | aljansas | alianse |
| J550971 | wegschicken | B2 | išsiųsti | aizsūtīt prom |
| J580000 | die Invasion | B2 | invazija | iebrukums |
| J978072 | der Zivilist | B2 | civilis | civiliedzīvotājs |
| J497181 | himmlisch | B2 | dangiškas | debešķīgs |
| J561954 | widerfahren | B2 | nutikti | notikt (ar kādu) |
| J175877 | der Inspektor | B2 | inspektorius | inspektors |
| J204262 | italienisch | B2 | itališkas | itāļu |
| J494186 | derzeit | B2 | šiuo metu | pašlaik |
| J938569 | die Story | B2 | istorija | stāsts |
| J829758 | leidenschaftlich | B2 | aistringas | kaislīgs |
| J626569 | die Substanz | B2 | medžiaga | viela |
| J213928 | der Spion | B2 | šnipas | spiegs |
| J234456 | zerbrechen | B2 | sudužti | saplīst |
| J810609 | die Bande | B2 | gauja | banda |
| J972390 | beinhalten | B2 | apimti | ietvert |
| J849894 | der Dollar | B2 | doleris | dolārs |
| J919917 | ausdenken | B2 | sugalvoti | izdomāt |
| J616426 | ticken | B2 | tiksėti | tikšķēt |
| J832674 | ausrasten | B2 | nesusivaldyti | zaudēt savaldību |
| J963543 | russisch | B2 | rusiškas | krievu |
| J413615 | doof | B2 | kvailas | stulbs |
| J580633 | womit | B2 | kuo | ar ko |
| J277310 | festnehmen | B2 | sulaikyti | aizturēt |
| J802901 | pervers | B2 | iškrypęs | perverss |
| J932850 | anschreien | B2 | šaukti ant | uzkliegt |
| J635088 | keinerlei | B2 | jokio | nekāds |
| J754303 | adoptieren | B2 | įsivaikinti | adoptēt |
| J700146 | liebevoll | B2 | mylintis | mīlošs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J765062 | der Herrscher | B2 | valdovas | valdnieks |
| J159072 | der Franzose | B2 | prancūzas | francūzis |
| J779245 | abwischen | B2 | nušluostyti | noslaucīt |
| J442492 | einmalig | B2 | vienkartinis | vienreizējs |
| J486938 | bluffen | B2 | blefuoti | blefot |
| J872149 | ansetzen | B2 | paskirti | noteikt (laiku) |
| J985297 | die Konzentration | B2 | susikaupimas | koncentrēšanās |
| J144634 | spanisch | B2 | ispaniškas | spāņu |
| J205207 | zuliebe | B2 | dėl | kāda labad |
| J287294 | andermal | B2 | kitą kartą | citreiz |
| J996536 | sichergehen | B2 | įsitikinti | pārliecināties |
| J851339 | die Halluzination | B2 | haliucinacija | halucinācija |
| J301942 | lausig | B2 | prastas | nožēlojams |
| J627800 | der Astronaut | B2 | astronautas | astronauts |
| J367877 | kommunizieren | B2 | bendrauti | sazināties |
| J377347 | das Nickerchen | B2 | snūstelėjimas | snauda |
| J120164 | wegwerfen | B2 | išmesti | izmest |
| J927192 | die Prinzessin | B2 | princesė | princese |
| J570722 | schwindlig | B2 | apsvaigęs | reibonīgs |
| J888758 | das Visier | B2 | taikiklis | tēmeklis |
| J409390 | der/das Level | B2 | lygis | līmenis |
| J777475 | der Trank | B2 | gėrimas | dzēriens |
| J179842 | beeindruckt | B2 | sužavėtas | iespaidots |
| J590038 | krachen | B2 | trenkti | brīkšķēt |
| J903008 | davonlaufen | B2 | pabėgti | aizbēgt |
| J363397 | inspirieren | B2 | įkvėpti | iedvesmot |
| J558060 | die Rakete | B2 | raketa | raķete |
| J851787 | nee | B2 | ne | nē |
| J850728 | die Dimension | B2 | matmuo | dimensija |
| J297852 | quitt | B2 | atsiskaitę • kvit | kvit |
| J594045 | benommen | B2 | apsvaigęs | apdullis |
| J292722 | die Option | B2 | galimybė | iespēja |
| J117693 | rausgehen | B2 | išeiti | iziet ārā |
| J394276 | herrje | B2 | oi oi | ak vai |
| J386325 | der Diener | B2 | tarnas | kalps |
| J288716 | auftauchen | B2 | pasirodyti | parādīties |
| J990975 | verziehen | B2 | perkreipti | saviebt (seju) |
| J292094 | die Ewigkeit | B2 | amžinybė | mūžība |
| J994993 | hierherkommen | B2 | ateiti čia | atnākt šurp |
| J671520 | nochmal | B2 | dar kartą | vēlreiz |
| J574148 | charmant | B2 | žavus | burvīgs |
| J880308 | irisch | B2 | airiškas | īru |
| J280918 | hinrichten | B2 | įvykdyti mirties bausmę | sodīt ar nāvi |
| J970557 | weitergehen | B2 | eiti toliau | iet tālāk |
| J940298 | krass | B2 | žiaurus | krass |
| J255921 | das Finale | B2 | finalas | fināls |
| J115617 | das Anzeichen | B2 | požymis | pazīme |
| J976597 | die Sirene | B2 | sirena | sirēna |
| J890046 | der Knast | B2 | kalėjimas | cietums |
| J746987 | das Klo | B2 | tualetas | tualete |
| J353486 | fesseln | B2 | surišti | sasiet |
| J755484 | aufsteigen | B2 | pakilti | pacelties |
| J630611 | widerstehen | B2 | atsispirti | pretoties |
| J447391 | umlegen | B2 | perkelti | nolikt (citādi) |
| J546688 | der Euro | B2 | euras | eiro |
| J277053 | verstorben | B2 | miręs | miris |
| J849962 | bunkern | B2 | kaupti | uzkrāt |
| J735425 | voreilig | B2 | skubotas | pārsteidzīgs |
| J257600 | unterliegen | B2 | pralaimėti | zaudēt |
| J945981 | vorgehen | B2 | veikti | rīkoties |
| J735936 | dran | B2 | eilė | klāt |
| J218491 | der Kater | B2 | katinas | runcis |
| J881109 | der Papa | B2 | tėtis | tētis |
| J650865 | vorsprechen | B2 | dalyvauti perklausoje | noklausīties (aktierim) |
| J342208 | kooperieren | B2 | bendradarbiauti | sadarboties |
| J243196 | herumlaufen | B2 | vaikščioti aplink | staigāt apkārt |
| J881281 | der Transporter | B2 | mikroautobusas | furgons |
| J968073 | verfluchen | B2 | prakeikti | nolādēt |
| J897971 | der Farmer | B2 | ūkininkas | fermeris |
| J215252 | der Baseball | B2 | beisbolas | beisbols |
| J600884 | die Schublade | B2 | stalčius | atvilktne |
| J948689 | erstaunlich | B2 | stulbinantis | pārsteidzošs |
| J926053 | das Zeug | B2 | lietas | lietas |
| J838733 | die Perle | B2 | perlas | pērle |
| J232319 | griechisch | B2 | graikiškas | grieķu |
| J890570 | beim | B2 | prie | pie (bei + dem) |
| J797875 | der Anhang | B2 | priedas | pielikums |
| J297596 | herbringen | B2 | atnešti čia | atnest šurp |
| J515129 | der Gouverneur | B2 | gubernatorius | gubernators |
| J433399 | winzig | B2 | mažytis | sīks |
| J337637 | mies | B2 | prastas | slikts |
| J374154 | lutschen | B2 | čiulpti | sūkāt |
| J489826 | die Strategie | B2 | strategija | stratēģija |
| J306217 | zukommen | B2 | artėti | tuvoties |
| J300977 | verhungern | B2 | mirti badu | nomirt badā |
| J299444 | der Assistent | B2 | asistentas | asistents |
| J313948 | der Ranger | B2 | girininkas | mežsargs |
| J508300 | soweit | B2 | kiek | ciktāl |
| J118903 | flirten | B2 | flirtuoti | flirtēt |
| J850455 | das Halloween | B2 | Helovinas | Helovīns |
| J987092 | das Kokain | B2 | kokainas | kokaīns |
| J268531 | der Herzinfarkt | B2 | infarktas | infarkts |
| J829985 | heutzutage | B2 | šiais laikais | mūsdienās |
| J689535 | losgehen | B2 | prasidėti | sākties |
| J801796 | das Medium | B2 | mediumas | medijs |
| J860357 | wund | B2 | nutrintas | ievainots |
| J264750 | genetisch | B2 | genetinis | ģenētisks |
| J461988 | der Jude | B2 | žydas | ebrejs |
| J184625 | der Chinese | B2 | senatorius | ķīnietis |
| J209802 | verschaffen | B2 | parūpinti | sagādāt |
| J856151 | wovon | B2 | iš ko | no kā |
| J110829 | klarmachen | B2 | paaiškinti | izskaidrot |
| J744108 | pinkeln | B2 | šlapintis • čurāt | čurāt |
| J552483 | wegnehmen | B2 | atimti | atņemt |
| J150595 | heikel | B2 | keblus | delikāts |
| J768418 | vorwerfen | B2 | priekaištauti | pārmest |
| J468442 | der Hit | B2 | hitas | hits |
| J214855 | durchstehen | B2 | ištverti | izturēt |
| J625998 | der Nachtisch | B2 | desertas | deserts |
| J568782 | der Altar | B2 | altorius | altāris |
| J734440 | runter | B2 | žemyn | lejā |
| J923167 | scannen | B2 | nuskaityti • skenēt | skenēt |
| J644339 | beeindrucken | B2 | padaryti įspūdį | atstāt iespaidu |
| J713484 | weiterleben | B2 | gyventi toliau | dzīvot tālāk |
| J321456 | die Wirklichkeit | B2 | tikrovė | īstenība |
| J736395 | verwunden | B2 | sužeisti | ievainot |
| J922221 | absehen | B2 | numatyti | paredzēt |
| J612206 | die Logik | B2 | logika | loģika |
| J540681 | drauf | B2 | ant viršaus | virsū |
| J735899 | bedrohlich | B2 | grėsmingas | draudīgs |
| J740991 | auslassen | B2 | praleisti | izlaist |
| J448768 | arabisch | B2 | arabiškas | arābu |
| J662470 | ducken | B2 | pasilenkti | pieliekties |
| J681040 | der Kardinal | B2 | kardinolas | kardināls |
| J366262 | der Priester | B2 | kunigas | priesteris |
| J720255 | die Wanze | B2 | blakė | blakts |
| J972027 | bereithalten | B2 | laikyti parengtą | turēt gatavībā |
| J402376 | ahnen | B2 | nujausti | nojaust |
| J496109 | voreilig | B2 | skubotas • pārsteidzīgs | pārsteidzīgs |
| J919727 | ausrechnen | B2 | apskaičiuoti | aprēķināt |
| J406125 | programmieren | B2 | programuoti | programmēt |
| J372684 | die Wut | B2 | įniršis | niknums |
| J462696 | betteln | B2 | elgetauti | ubagot |
| J939173 | flippen | B2 | mesti monetą | uzsist (monētu) |
| J963468 | der Schurke | B2 | piktadarys | nelietis |
| J228551 | zusammenbrechen | B2 | sugriūti | sabrukt |
| J341550 | fernhalten | B2 | laikyti atokiau | turēt pa gabalu |
| J219870 | rammen | B2 | taranuoti | ietriekties |
| J494494 | das Pony | B2 | ponis | ponijs |
| J701511 | aua | B2 | ai | ai |
| J987967 | hierbleiben | B2 | likti čia | palikt šeit |
| J900852 | die Parade | B2 | paradas | parāde |
| J460950 | hoffnungslos | B2 | beviltiškas | bezcerīgs |
| J302146 | kontaktieren | B2 | susisiekti | sazināties |
| J319534 | piepen | B2 | pypsėti | pīkstēt |
| J566429 | sehnen | B2 | ilgėtis | ilgoties |
| J806510 | die Witwe | B2 | našlė | atraitne |
| J866035 | der Teufel | B2 | velns | velns |
| J388811 | durchsuchen | B2 | iškrėsti | pārmeklēt |
| J442175 | das Autogramm | B2 | autografas | autogrāfs |
| J440040 | apropos | B2 | beje | starp citu |
| J698069 | loswerden | B2 | atsikratyti | tikt vaļā |
| J381005 | aufsuchen | B2 | aplankyti | apmeklēt |
| J990830 | der Helikopter | B2 | sraigtasparnis | helikopters |
| J586464 | simpel | B2 | paprastas | vienkāršs |
| J680064 | abschneiden | B2 | nupjauti | nogriezt |
| J678536 | das Exemplar | B2 | egzempliorius | eksemplārs |
| J807413 | hiermit | B2 | šiuo | ar šo |
| J300131 | die Wurzel | B2 | šaknis | sakne |
| J320325 | der Brite | B2 | britas | brits |
| J940437 | britisch | B2 | britiškas | britu |
| J713354 | anstarren | B2 | spoksoti | blenzt |
| J634529 | der Orden | B2 | ordinas | ordenis |
| J256594 | der Kommunist | B2 | komunistas | komunists |
| J263435 | irgendetwas | B2 | kas nors | kaut kas |
| J886157 | der Mandant | B2 | klientas | klients (advokāta) |
| J661830 | hierhin | B2 | čia | šurp |
| J281981 | chinesisch | B2 | kiniškas | ķīniešu |
| J215246 | fies | B2 | bjaurus | nejauks |
| J658233 | ausreden | B2 | baigti kalbėti | izrunāties |
| J406809 | spendieren | B2 | pavaišinti | izmaksāt |
| J755094 | die Info | B2 | informacija | informācija |
| J202944 | katholisch | B2 | katalikiškas | katolisks |
| J438553 | enorm | B2 | milžiniškas | milzīgs |
| J830313 | schnallen | B2 | pagauti | saprast (sarunvalodā) |
| J222045 | erstatten | B2 | kompensuoti | atlīdzināt |
| J548945 | schnattern | B2 | plepėti | pļāpāt |
| J744732 | die Klippe | B2 | uola | klints |
| J992555 | der Italiener | B2 | italas | itālis |
| J434087 | der Look | B2 | įvaizdis | izskats |
| J998653 | vorfahren | B2 | privažiuoti | piebraukt |
| J771855 | die Chemikalie | B2 | cheminė medžiaga | ķīmiska viela |
| J744879 | der/das Safe | B2 | seifas | seifs |
| J805556 | ohnehin | B2 | vis tiek | tā kā tā |
| J502471 | abgefahren | B2 | pašėlęs | traks (sarunvalodā) |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J120926 | krachen | B2 | brīkšķēt | brīkšķēt |
| J981183 | auffliegen | B2 | būti atskleistam | tikt atklātam |
| J560323 | klappern | B2 | barškėti | klabēt |
| J161051 | pur | B2 | grynas | tīrs |
| J151699 | auffinden | B2 | surasti | atrast |
| J616852 | der Japaner | B2 | japonas | japānis |
| J987501 | basieren | B2 | remtis | balstīties |
| J753459 | die Bestie | B2 | žvėris | zvērs |
| J524830 | das Segel | B2 | burė | bura |
| J301392 | wundervoll | B2 | nuostabus | brīnišķīgs |
| J841424 | wegtreten | B2 | išsiskirstyti | atkāpties |
| J436743 | der Krieger | B2 | karys | karotājs |
| J444863 | der Mythos | B2 | mitas | mīts |
| J645696 | weglaufen | B2 | pabėgti | aizbēgt |
| J335058 | ansonsten | B2 | kitaip | citādi |
| J282907 | vorerst | B2 | kol kas | pagaidām |
| J415052 | futtern | B2 | kirsti | ēst (sarunvalodā) |
| J950452 | verleihen | B2 | paskolinti | aizdot |
| J910088 | diesmal | B2 | šįkart | šoreiz |
| J729695 | schubsen | B2 | stumtelėti | pagrūst |
| J636827 | der Klient | B2 | klientas | klients |
| J132537 | die Medaille | B2 | medalis | medaļa |
| J952712 | vielmals | B2 | labai | daudzkārt |
| J490458 | wiedergutmachen | B2 | atitaisyti | izlabot |
| J124858 | ausleihen | B2 | pasiskolinti | aizņemties |
| J910545 | mitfahren | B2 | važiuoti kartu | braukt līdzi |
| J446624 | der Boss | B2 | bosas | boss |
| J784875 | woraus | B2 | iš ko | no kā |
| J307881 | obdachlos | B2 | benamis | bezpajumtnieks |
| J362742 | reinlassen | B2 | įleisti | ielaist |
| J529316 | registrieren | B2 | registruoti | reģistrēt |
| J900812 | das Biest | B2 | žvėris | zvērs |
| J121868 | klauen | B2 | vogti | zagt |
| J795987 | die Kutsche | B2 | karieta | kariete |
| J292457 | der Segen | B2 | palaiminimas | svētība |
| J832207 | der Reiz | B2 | žavesys | pievilcība |
| J795388 | abhauen | B2 | sprukti | aizlaisties |
| J363091 | der Wolf | B2 | vilkas | vilks |
| J981156 | herausfinden | B2 | išsiaiškinti | noskaidrot |
| J954557 | egoistisch | B2 | savanaudiškas | egoistisks |
| J823436 | homosexuell | B2 | homoseksualus | homoseksuāls |
| J711277 | das Schicksal | B2 | likimas | liktenis |
| J182300 | die Perspektive | B2 | perspektyva | perspektīva |
| J956881 | erstklassig | B2 | pirmos klasės | pirmklasīgs |
| J769426 | der Donut | B2 | spurga | virtulis |
| J978013 | der Tumor | B2 | navikas | audzējs |
| J249047 | eiskalt | B2 | klounas | ledusauksts |
| J287009 | hurra | B2 | valio | urā |
| J746450 | irgendwer | B2 | kažkas | kāds |
| J417373 | der Bandit | B2 | banditas | bandīts |
| J461352 | hinlegen | B2 | padėti | nolikt |
| J122370 | die Ranch | B2 | rančo | rančo |
| J502603 | der Krach | B2 | triukšmas | troksnis |
| J200837 | zusammenarbeiten | B2 | bendradarbiauti | sadarboties |
| J862198 | psychisch | B2 | psichinis | psihisks |
| J993066 | anstatt | B2 | vietoj | tā vietā |
| J543608 | die Depression | B2 | depresija | depresija |
| J767605 | der Stopp | B2 | stop | stop |
| J236208 | der Kommissar | B2 | komisaras | komisārs |
| J899030 | der Ausbruch | B2 | pabėgimas | izlaušanās |
| J600024 | vergraben | B2 | užkasti | aprakt |
| J316890 | verdorben | B2 | sugedęs | sabojāts |
| J105521 | angucken | B2 | apžiūrėti | apskatīt |
| J545938 | provozieren | B2 | provokuoti | provocēt |
| J188717 | wehren | B2 | gintis | aizstāvēties |
| J312494 | aufsetzen | B2 | užsidėti | uzlikt |
| J351180 | der Riese | B2 | milžinas | milzis |
| J531436 | ihretwegen | B2 | dėl jos | viņas dēļ |
| J799288 | runterkommen | B2 | nusileisti | nokāpt lejā |
| J806557 | die Auszeit | B2 | pertrauka | pārtraukums |
| J942307 | der Hai | B2 | ryklys | haizivs |
| J200077 | der Master | B2 | magistrantūra | maģistra grāds |
| J818617 | keineswegs | B2 | jokiu būdu | nekādā ziņā |
| J695374 | involvieren | B2 | įtraukti | iesaistīt |
| J449538 | der Drink | B2 | gėrimas | dzēriens |
| J640022 | aufbewahren | B2 | saugoti | glabāt |
| J452600 | die Zeremonie | B2 | ceremonija | ceremonija |
| J825538 | die Pasta | B2 | makaronai | pasta (makaroni) |
| J551627 | der Trip | B2 | kelionė | brauciens |
| J971875 | sexuell | B2 | seksualinis | seksuāls |
| J722943 | zur | B2 | į | uz (zu + der) |
| J517456 | ausnutzen | B2 | išnaudoti | izmantot |
| J795536 | der Schuft | B2 | niekšas | nelietis |
| J569369 | weltweit | B2 | visame pasaulyje | pasaulē |
| J179315 | die Meile | B2 | mylia | jūdze |
| J487234 | auflegen | B2 | padėti ragelį | nolikt klausuli |
| J432489 | die Wut | B2 | fėja | niknums |
| J963401 | die Korrektur | B2 | pataisymas | labojums |
| J226795 | wonach | B2 | ko | pēc kā |
| J482752 | hiervon | B2 | iš to | no šī |
| J383470 | vorwerfen | B2 | priekaištauti • pārmest | pārmest |
| J665732 | amerikanisch | B2 | amerikietiškas | amerikāņu |
| J723705 | die Suche | B2 | paieška | meklēšana |
| J218807 | mittlerweile | B2 | tuo tarpu | pa to laiku |
| J949431 | der Pool | B2 | baseinas | baseins |
| J456175 | staatlich | B2 | valstybinis | valsts |
| J353896 | erstellen | B2 | sudaryti | izveidot |
| J477619 | eigenartig | B2 | savāds | savāds |
| J585408 | die Drohne | B2 | dronas | drons |
| J513577 | heimkommen | B2 | grįžti namo | pārnākt mājās |
| J698894 | aufbringen | B2 | surinkti | sagādāt |
| J227215 | der Hintern | B2 | užpakalis | dibens |
| J658031 | stellvertretend | B2 | pavaduojantis | vietnieka |
| J886288 | das Schwert | B2 | kardas | zobens |
| J988718 | aufwecken | B2 | pažadinti | pamodināt |
| J548146 | die Mission | B2 | misija | misija |
| J716826 | der Revolver | B2 | revolveris | revolveris |
| J460279 | pusten | B2 | pūsti | pūst |
| J628462 | das Koma | B2 | koma | koma |
| J114586 | anspannen | B2 | įtempti | sasprindzināt |
| J160225 | das Dynamit | B2 | dinamitas | dinamīts |
| J702054 | der Fang | B2 | laimikis | loms |
| J199573 | taugen | B2 | tikti | derēt |
| J124725 | die Schenke | B2 | smuklė | krogs |
| J624794 | eiskalt | B2 | ledinis | ledusauksts |
| J769672 | die Pest | B2 | maras | mēris |
| J795985 | erstmal | B2 | pirmiausia | vispirms |
| J701586 | vorbeikommen | B2 | užsukti | iegriezties |
| J428599 | entspannen | B2 | atsipalaiduoti | atslābināties |
| J953193 | aufgrund | B2 | dėl | sakarā ar |
| J341280 | der Applaus | B2 | plojimai | aplausi |
| J129042 | neidisch | B2 | pavydus | skaudīgs |
| J256718 | ruinieren | B2 | sužlugdyti | sabojāt |
| J830838 | das Ego | B2 | lėktuvas | ego |
| J146258 | der Bursche | B2 | vaikinas | puisis |
| J907152 | ernennen | B2 | paskirti | iecelt |
| J373603 | massiv | B2 | masyvus | masīvs |
| J844833 | der Baron | B2 | baronas | barons |
| J281315 | dramatisch | B2 | dramatiškas | dramatisks |
| J473300 | das Dinner | B2 | vakarienė | vakariņas |
| J222093 | stattdessen | B2 | vietoj to | tā vietā |
| J814270 | loslegen | B2 | pradėti | ķerties klāt |
| J604531 | der Impuls | B2 | impulsas | impulss |
| J289823 | der Marsch | B2 | žygiavimas | maršs |
| J167157 | der Engel | B2 | angelas | eņģelis |
| J753423 | der/das Shuttle | B2 | šatlas | maršruta transports |
| J245606 | weitergeben | B2 | perduoti | nodot tālāk |
| J634049 | benennen | B2 | pavadinti | nosaukt |
| J997242 | das Quartier | B2 | būstas | mītne |
| J287321 | plagen | B2 | kankinti | mocīt |
| J294181 | der Pfeil | B2 | strėlė | bulta |
| J606910 | das Anwesen | B2 | dvaras | muiža |
| J696402 | eklig | B2 | susikaupimas | pretīgs |
| J223464 | ausbrechen | B2 | džiunglės | izbēgt |
| J614502 | das Tausend | B2 | tūkstantis | tūkstotis |
| J528649 | nirgendwohin | B2 | niekur | nekur |
| J921509 | erschaffen | B2 | sukurti | radīt |
| J503621 | die Folter | B2 | kankinimas | spīdzināšana |
| J185858 | der Samurai | B2 | samurajus | samurajs |
| J248021 | ausstehen | B2 | pakęsti | ciest |
| J957182 | aushalten | B2 | ištverti | izturēt |
| J116013 | klammern | B2 | įsikibti | pieķerties |
| J994950 | das Ego | B2 | ego | ego |
| J707936 | das Profil | B2 | profilis | profils |
| J891062 | exzellent | B2 | puikus | izcils |
| J658808 | die Kompanie | B2 | kuopa | rota |
| J497228 | die Heirat | B2 | vedybos | laulības |
| J292413 | wissenschaftlich | B2 | mokslinis | zinātnisks |
| J310332 | vormachen | B2 | parodyti | parādīt priekšā |
| J721694 | der Butler | B2 | liokajus | sulainis |
| J572747 | der/das Tattoo | B2 | tatuiruotė | tetovējums |
| J615715 | der Sensor | B2 | jutiklis | sensors |
| J895409 | die Episode | B2 | epizodas | sērija |
| J969525 | die Autopsie | B2 | skrodimas | autopsija |
| J240142 | hinsetzen | B2 | atsisėsti | apsēsties |
| J270422 | die Mutti | B2 | mamytė | mammīte |
| J258920 | flehen | B2 | maldauti | lūgties |
| J571009 | die Suite | B2 | liukso numeris | luksusnumurs |
| J390502 | wobei | B2 | be to | pie kam |
| J553684 | der Kumpel | B2 | draugužis | draugs |
| J925487 | ablaufen | B2 | vykti | noritēt |
| J436455 | die Zelle | B2 | kamera | kamera |
| J363573 | der Abzug | B2 | išskaita | atvilkšana |
| J505751 | pinkeln | B2 | šlapintis | čurāt |
| J994954 | riskant | B2 | rizikingas | riskants |
| J477125 | der Baron | B2 | baronas • barons | barons |
| J295093 | das Zeug | B2 | daiktai | lietas |
| J762948 | professionell | B2 | profesionalus | profesionāls |
| J264753 | quasi | B2 | tarsi | tā teikt |
| J305580 | die Villa | B2 | vila | villa |
| J172137 | der Komplize | B2 | bendrininkas | līdzdalībnieks |
| J492099 | die Lektion | B2 | pamoka | mācība |
| J114636 | einjagen | B2 | įvaryti | iedvest (bailes) |
| J965207 | der Informant | B2 | informatorius | informators |
| J389051 | der Generator | B2 | generatorius | ģenerators |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J863657 | das Ross | B2 | žirgas | zirgs |
| J589293 | einzigartig | B2 | unikalus | unikāls |
| J122992 | das Geschrei | B2 | riksmas | kliegšana |
| J452697 | albern | B2 | kvailas | muļķīgs |
| J128554 | aufteilen | B2 | padalyti | sadalīt |
| J872418 | der Teddy | B2 | pliušinis meškiukas | rotaļu lācītis |
| J634190 | der/das Radar | B2 | radaras | radars |
| J850884 | medizinisch | B2 | medicininis | medicīnisks |
| J170126 | dahinter | B2 | už to | aiz tā |
| J839054 | die Staffel | B2 | sezonas | sezona (seriāla) |
| J112088 | der Chauffeur | B2 | vairuotojas | šoferis |
| J667554 | infrage | B2 | abejotinas | apšaubāms |
| J541660 | die Galaxie | B2 | galaktika | galaktika |
| J847949 | ungern | B2 | nenoriai | negribīgi |
| J932080 | der Diamant | B2 | deimantas | dimants |
| J904214 | katholisch | B2 | istorija | katolisks |
| J965847 | gigantisch | B2 | milžiniškas | gigantisks |
| J500676 | der Psychiater | B2 | psichiatras | psihiatrs |
| J987637 | eigenartig | B2 | savotiškas | savāds |
| J499218 | der Cent | B2 | centas | cents |
| J788642 | sicherlich | B2 | tikrai | noteikti |
| J596028 | bestens | B2 | puikiai | vislabāk |
| J960720 | der Zauberer | B2 | burtininkas | burvis |
| J245559 | zusammenhalten | B2 | laikytis kartu | turēties kopā |
| J126092 | aufbauen | B2 | pastatyti | uzbūvēt |
| J647268 | hinsehen | B2 | pažiūrėti | paskatīties |
| J380538 | der Spinner | B2 | beprotis | trakulis |
| J469780 | ausprobieren | B2 | išbandyti | izmēģināt |
| J821245 | der Liebhaber | B2 | meilužis | mīlētājs |
| J853203 | entgehen | B2 | išvengti | izvairīties |
| J422897 | der Herzog | B2 | hercogas | hercogs |
| J139935 | die Geisel | B2 | įkaitas | ķīlnieks |
| J393105 | talentiert | B2 | talentingas | talantīgs |
| J800490 | vermasseln | B2 | sugadinti | sabojāt |
| J249223 | der Herrgott | B2 | Viešpats Dievas | Dievs Kungs |
| J154415 | durchdrehen | B2 | išprotėti | zaudēt savaldību |
| J657665 | der Karton | B2 | kartoninė dėžė | kartona kaste |
| J357307 | bewirken | B2 | sukelti | panākt |
| J749755 | vergeben | B2 | atleisti | piedot |
| J526350 | wozu | B2 | kam | kam |
| J390902 | der Pirat | B2 | piratas | pirāts |
| J132123 | armselig | B2 | apgailėtinas | nožēlojams |
| J545622 | erneut | B2 | vėl | atkal |
| J897184 | sicherstellen | B2 | užtikrinti | nodrošināt |
| J128922 | infizieren | B2 | užkrėsti | inficēt |
| J223367 | kassieren | B2 | surinkti pinigus | iekasēt |
| J687870 | der Kaiser | B2 | imperatorius | ķeizars |
| J554358 | heulen | B2 | verkti | raudāt |
| J173480 | der Araber | B2 | arabas | arābs |
| J950651 | beeindruckend | B2 | įspūdingas | iespaidīgs |
| J515902 | der Zaun | B2 | tvora | žogs |
| J515539 | der Prinz | B2 | princas | princis |
| J445504 | offensichtlich | B2 | akivaizdžiai | acīmredzami |
| J838654 | bemerkenswert | B2 | pastebimas | ievērojams |
| J566169 | englisch | B2 | angliškas | angļu |
| J244919 | das Mail | B2 | el. laiškas | e-pasts |
| J348583 | hinbringen | B2 | nunešti | aiznest |
| J154274 | reinlegen | B2 | apgauti | piemānīt |
