# UZDEVUMS: slovēņu (SL) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/sl.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — SLOVĒŅU (SL).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme; reizēm divi veidi ar „•”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J895607 | die Papiere | A1 | dokumenti | dokumenti |
| J279779 | der Hausmann | A1 | gospodinjec | mājsaimnieks |
| J645092 | wir | A1 | mi | mēs |
| J507909 | circa | A1 | približno | apmēram |
| J882411 | man | A1 | človek | (vispārīgs teikuma priekšmets) |
| J830840 | der Finne | A1 | Finec | soms |
| J207428 | die Finnin | A1 | Finka | soma |
| J256702 | das Wort | A1 | beseda | vārds |
| J620616 | die Ehefrau | A1 | žena | sieva |
| J188716 | der Familienname | A1 | priimek | uzvārds |
| J433277 | der Geburtsort | A1 | kraj rojstva | dzimšanas vieta |
| J511204 | die Aussage | A1 | izjava | apgalvojums |
| J310160 | der Ausländer | A1 | tujec | ārzemnieks |
| J563683 | die Ansage | A1 | obvestilo | paziņojums |
| J842156 | duschen | A1 | prhati se | iet dušā |
| J626376 | der Ausgang | A1 | izhod | izeja |
| J410780 | kriegen | A1 | dobiti | dabūt |
| J652383 | der Vermieter | A1 | najemodajalec | izīrētājs |
| J922401 | das Baby | A1 | dojenček | zīdainis |
| J862317 | der Ausflug | A1 | izlet | ekskursija |
| J484197 | die Auskunft | A1 | informacija | uzziņa |
| J117656 | ausmachen | A1 | ugasniti | izslēgt |
| J997037 | später | A1 | pozneje | vēlāk |
| J281211 | zahlen | A1 | plačati | maksāt |
| J729409 | tschüss | A1 | adijo | atā |
| J136729 | Mexiko | A1 | Mehika | Meksika |
| J744955 | das Einzelzimmer | A1 | enoposteljna soba | vienvietīgs numurs |
| J419948 | ankreuzen | A1 | označiti s križcem | atzīmēt ar krustiņu |
| J248950 | die Oma | A1 | babica | vecmāmiņa |
| J316094 | die Zeitung | A1 | časopis | avīze |
| J636562 | der Mexikaner | A1 | Mehičan | meksikānis |
| J984536 | Deutschland | A1 | Nemčija | Vācija |
| J945494 | die Praxis | A1 | ordinacija | ārsta prakse |
| J688545 | wohnen | A1 | stanovati | dzīvot |
| J918618 | die Entschuldigung | A1 | opravičilo | atvainošanās |
| J790635 | der Opa | A1 | dedek | vectētiņš |
| J728498 | das Praktikum | A1 | praksa | prakse |
| J704628 | geschlossen | A1 | zaprto | slēgts |
| J724820 | der/die Erwachsene | A1 | odrasli | pieaugušais |
| J457520 | der/die Deutsche | A1 | Nemec | vācietis |
| J464749 | das Fahrrad | A1 | kolo | velosipēds |
| J814133 | mitbringen | A1 | prinesti | atnest līdzi |
| J476445 | der Türke | A1 | Turek | turks |
| J705974 | ausmachen | A1 | črkovati | izslēgt |
| J240813 | überweisen | A1 | nakazati | pārskaitīt |
| J397497 | das Ausland | A1 | stanovati | ārzemes |
| J546576 | die Woche | A1 | teden | nedēļa |
| J458705 | möchten | A1 | želeti | vēlēties |
| J895052 | die Wohnung | A1 | stanovanje | dzīvoklis |
| J937327 | wunderbar | A1 | čudovit | brīnišķīgs |
| J324513 | die Hausaufgabe | A1 | domača naloga | mājasdarbs |
| J526888 | danke | A1 | hvala | paldies |
| J273934 | minus | A1 | minus | mīnus |
| J791941 | der Ehemann | A1 | mož | vīrs |
| J851627 | geöffnet | A1 | odprto | atvērts |
| J978233 | hallo | A1 | živjo | sveiki |
| J981276 | einkaufen | A1 | nakupovati | iepirkties |
| J714324 | der Arbeitsplatz | A1 | delovno mesto | darbavieta |
| J388744 | daneben | A1 | poleg | blakus |
| J397580 | ausfüllen | A1 | izpolniti | aizpildīt |
| J583008 | buchstabieren | A1 | črkovati | nosaukt pa burtiem |
| J840100 | das Hobby | A1 | konjiček | hobijs |
| J896016 | der Test | A1 | test | tests |
| J556645 | die Fahrkarte | A1 | vozovnica | braukšanas biļete |
| J401964 | das Ausland | A1 | tujina | ārzemes |
| J560879 | wohin | A1 | kam | uz kurieni |
| J373520 | woher | A1 | od kod | no kurienes |
| J798868 | mitkommen | A1 | iti zraven | nākt līdzi |
| J509910 | plus | A1 | plus | plus |
| J841556 | das Frühjahr | A1 | pomlad | pavasaris |
| J554802 | die Disco | A1 | disko | diskotēka |
| J797526 | das Geburtsjahr | A1 | leto rojstva | dzimšanas gads |
| J745769 | Finnland | A1 | Finska | Somija |
| J821833 | abfliegen | A1 | odleteti | izlidot |
| J682443 | der Verkäufer | A1 | prodajalec | pārdevējs |
| J277066 | wohin | A1 | hvala | uz kurieni |
| J308729 | aussehen | A1 | videti | izskatīties |
| J712813 | das Doppelzimmer | A1 | dvoposteljna soba • divvietīgs numurs | divvietīgs numurs |
| J296451 | die Freizeit | A1 | prosti čas | brīvais laiks |
| J942346 | das Doppelzimmer | A1 | dvoposteljna soba | divvietīgs numurs |
| J404790 | das Studium | A1 | študij | studijas |
| J384881 | das Apartment | A1 | apartma | apartaments |
| J850413 | die Durchsage | A1 | obvestilo po zvočniku | paziņojums pa skaļruni |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J783849 | wirklich | A2 | res | tiešām |
| J228440 | zeigen | A2 | pokazati | rādīt |
| J282471 | der Hamburger | A2 | hamburger | hamburgers |
| J154886 | fantastisch | A2 | fantastičen | fantastisks |
| J809071 | das Wohnzimmer | A2 | dnevna soba | dzīvojamā istaba |
| J532685 | der Polizist | A2 | policist | policists |
| J194940 | der Ehepartner | A2 | zakonec | laulātais draugs |
| J517614 | das Produkt | A2 | izdelek | produkts |
| J224918 | das Tablet | A2 | tablica | planšetdators |
| J873143 | der Wunsch | A2 | želja | vēlēšanās |
| J120446 | sportlich | A2 | sladkarije | sportisks |
| J616053 | der Techniker | A2 | tehnik | tehniķis |
| J652673 | der Winter | A2 | zima • ziema | ziema |
| J608391 | vorher | A2 | prej | iepriekš |
| J966527 | wünschen | A2 | želeti | vēlēt |
| J426682 | das Poster | A2 | plakat | plakāts |
| J561533 | leidtun | A2 | biti žal | būt žēl |
| J668549 | der Sportplatz | A2 | igrišče | sporta laukums |
| J630174 | die Zahl | A2 | število | skaitlis |
| J875114 | der Auszubildender | A2 | vajenec | māceklis |
| J650701 | Europa | A2 | Evropa | Eiropa |
| J298908 | auspacken | A2 | razpakirati | izsaiņot |
| J214412 | das Taschengeld | A2 | žepnina | kabatas nauda |
| J250708 | nebenan | A2 | pri sosedu | blakus |
| J333243 | der Rundgang | A2 | ogled | apskates gājiens |
| J138097 | komisch | A2 | čuden | dīvains |
| J225173 | ausgehen | A2 | iti ven | iziet (izklaidēties) |
| J717278 | die Kenntnisse | A2 | znanje | zināšanas |
| J367007 | viermal | A2 | štirikrat | četras reizes |
| J712413 | freitags | A2 | ob petkih | piektdienās |
| J701149 | die Gabel | A2 | vilice | dakša |
| J141390 | der Mechaniker | A2 | mehanik | mehāniķis |
| J489816 | die Ermäßigung | A2 | popust | atlaide |
| J351636 | der Stadtplan | A2 | načrt mesta | pilsētas plāns |
| J879309 | surfen | A2 | brskati | sērfot |
| J382379 | der Workshop | A2 | delavnica | darbnīca |
| J108825 | ausruhen | A2 | počiti si | atpūsties |
| J339917 | der Club | A2 | klub | klubs |
| J395911 | das Radio | A2 | radio | radio |
| J431946 | der Tipp | A2 | nasvet | padoms |
| J155838 | die Ausbildung | A2 | izobrazba | izglītība |
| J251517 | der/das Blog | A2 | blog • blogs | blogs |
| J612035 | das Festival | A2 | festival | festivāls |
| J621015 | buchen | A2 | rezervirati | rezervēt |
| J522296 | raus | A2 | ven | ārā |
| J920862 | der Witz | A2 | šala | joks |
| J435062 | das Stockwerk | A2 | nadstropje | stāvs |
| J404421 | die Baustelle | A2 | gradbišče | būvlaukums |
| J295259 | der Krimi | A2 | kriminalka | detektīvfilma |
| J749292 | das Schlafzimmer | A2 | spalnica | guļamistaba |
| J398092 | die Fundsachen | A2 | najdene stvari | atrastās mantas |
| J558484 | der Rundgang | A2 | izobrazba | apskates gājiens |
| J217386 | die Wurst | A2 | klobasa | desa |
| J957332 | als | A2 | kot | kā |
| J295055 | die Grippe | A2 | gripa | gripa |
| J977573 | die Ampel | A2 | semafor | luksofors |
| J619079 | außer | A2 | razen | izņemot |
| J117444 | österreichisch | A2 | avstrijski | austriešu |
| J714524 | der/das Link | A2 | povezava | saite |
| J517531 | der Motorroller | A2 | skuter | motorollers |
| J310017 | diskutieren | A2 | razpravljati | diskutēt |
| J890584 | preiswert | A2 | poceni | izdevīgs |
| J260414 | der Zettel | A2 | listek | zīmīte |
| J818083 | die Süßigkeiten | A2 | sladkarije | saldumi |
| J378460 | Österreich | A2 | Avstrija | Austrija |
| J307530 | das Zelt | A2 | šotor | telts |
| J933471 | das Quiz | A2 | kviz | viktorīna |
| J217454 | basteln | A2 | ustvarjati | meistarot |
| J907106 | beantworten | A2 | odgovoriti na | atbildēt |
| J694393 | die Nudel | A2 | rezanec | nūdele |
| J941384 | der Babysitter | A2 | varuška | aukle |
| J877655 | der/das Blog | A2 | blog | blogs |
| J735398 | der Österreicher | A2 | Avstrijec | austrietis |
| J115220 | das Team | A2 | ekipa | komanda |
| J528518 | luxemburgisch | A2 | luksemburški | luksemburgiešu |
| J921345 | montags | A2 | ob ponedeljkih | pirmdienās |
| J223865 | typisch | A2 | tipičen | tipisks |
| J225725 | dienstags | A2 | ob torkih | otrdienās |
| J730260 | der Handwerker | A2 | obrtnik | amatnieks |
| J726748 | der Umzug | A2 | selitev | pārcelšanās |
| J745440 | die Wolke | A2 | oblak | mākonis |
| J962426 | super | A2 | super | lielisks |
| J329329 | der Zahn | A2 | zob | zobs |
| J501085 | kontrollieren | A2 | nadzorovati | pārbaudīt |
| J419924 | die Verspätung | A2 | zamuda | kavēšanās |
| J124289 | ausgeben | A2 | porabiti | tērēt |
| J894594 | renovieren | A2 | prenoviti | remontēt |
| J837465 | die Zeitschrift | A2 | revija | žurnāls |
| J785795 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J777839 | der Luxemburger | A2 | Luksemburžan | luksemburgietis |
| J477631 | vorn | A2 | spredaj | priekšā |
| J293641 | samstags | A2 | ob sobotah | sestdienās |
| J339767 | chatten | A2 | klepetati | čatot |
| J602464 | die Ahnung | A2 | slutnja | nojauta |
| J309985 | planen | A2 | načrtovati | plānot |
| J555306 | sportlich | A2 | športen | sportisks |
| J814580 | aufregend | A2 | razburljiv | aizraujošs |
| J232634 | luxemburgisch | A2 | luksemburški • luksemburgiešu | luksemburgiešu |
| J372396 | der Star | A2 | zvezdnik | zvaigzne |
| J819036 | mittwochs | A2 | ob sredah | trešdienās |
| J640528 | online | A2 | na spletu | tiešsaistē |
| J417337 | die Suppe | A2 | juha | zupa |
| J785555 | das Rezept | A2 | recept | recepte |
| J476265 | der Name | A2 | ime | vārds (personas) |
| J241408 | renovieren | A2 | Luksemburžan | remontēt |
| J886545 | stressig | A2 | stresen | saspringts |
| J991361 | der Schweizer | A2 | Švicar | šveicietis |
| J295496 | der Angestellter | A2 | uslužbenec | darbinieks |
| J498235 | sonntags | A2 | ob nedeljah | svētdienās |
| J715412 | die Reinigung | A2 | kemična čistilnica | ķīmiskā tīrītava |
| J152914 | der Krankenpfleger | A2 | medicinski brat | medbrālis |
| J293232 | sympathisch | A2 | simpatičen | simpātisks |
| J821341 | schweizerisch | A2 | švicarski | šveiciešu |
| J397313 | beenden | A2 | končati | pabeigt |
| J511478 | wenigstens | A2 | vsaj | vismaz |
| J145235 | fotografieren | A2 | fotografirati | fotografēt |
| J114582 | das Konzert | A2 | koncert | koncerts |
| J194121 | blöd | A2 | neumen | stulbs |
| J710578 | nächste | A2 | naslednji | nākamais |
| J631133 | hoffentlich | A2 | upajmo | cerams |
| J473284 | witzig | A2 | duhovit | asprātīgs |
| J404895 | das Projekt | A2 | projekt | projekts |
| J150375 | donnerstags | A2 | ob četrtkih | ceturtdienās |
| J145390 | der Fotoapparat | A2 | fotoaparat | fotoaparāts |
| J697251 | der Supermarkt | A2 | supermarket | lielveikals |
| J270917 | die Geldbörse | A2 | denarnica | maks |
| J877914 | der Arbeitstag | A2 | delovni dan | darbdiena |
| J773497 | romantisch | A2 | romantičen | romantisks |
| J295724 | der Fahrplan | A2 | vozni red | kustības saraksts |
| J834401 | der/das Laptop | A2 | prenosnik | klēpjdators |
| J649413 | das Zentrum | A2 | središče | centrs |
| J314880 | der Winter | A2 | zima | ziema |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J598888 | der Bundesrat | B1 | Zvezni svet | Bundesrāts |
| J874629 | Tierpark | B1 | živalski vrt | zooloģiskais dārzs |
| J858838 | spazieren | B1 | sprehajati se | pastaigāties |
| J188560 | cool | B1 | kul | forši |
| J166877 | die Statistik | B1 | statistika | statistika |
| J824456 | ängstlich | B1 | plašen | bailīgs |
| J543197 | jeweils | B1 | vsakokrat | katrreiz |
| J956330 | die Überstunde | B1 | nadura | virsstunda |
| J860166 | die Technologie | B1 | tehnologija | tehnoloģija |
| J417991 | das Kennzeichen | B1 | prevajalec | numura zīme |
| J320260 | der Tagesablauf | B1 | dnevni potek | dienas kārtība |
| J796436 | erkältet | B1 | prehlajen | saaukstējies |
| J531578 | die Aushilfe | B1 | pomožni delavec | palīgstrādnieks |
| J121639 | okay | B1 | v redu | labi |
| J994438 | das Hilfsmittel | B1 | pripomoček | palīglīdzeklis |
| J546473 | städtisch | B1 | mestni | pilsētas |
| J666404 | die Begründung | B1 | utemeljitev | pamatojums |
| J294284 | der Verbrecher | B1 | zločinec | noziedznieks |
| J437789 | die Sauce | B1 | omaka | mērce |
| J858332 | nirgendwo | B1 | nikjer | nekur |
| J869655 | der Wirt | B1 | gostilničar | krodzinieks |
| J763599 | schick | B1 | eleganten | elegants |
| J646411 | interkulturell | B1 | medkulturen | starpkultūru |
| J457039 | die Qualifikation | B1 | kvalifikacija | kvalifikācija |
| J848612 | die Show | B1 | šov | šovs |
| J769037 | der Kunststoff | B1 | umetna snov | plastmasa |
| J744589 | schminken | B1 | ličiti se | grimēties |
| J240184 | feucht | B1 | vlažen | mitrs |
| J628164 | das Mountainbike | B1 | gorsko kolo | kalnu velosipēds |
| J712078 | unheimlich | B1 | srhljiv | baismīgs |
| J525159 | der Lerner | B1 | učenec | apguvējs |
| J599342 | zelten | B1 | kampirati | dzīvot teltī |
| J765491 | genehmigen | B1 | odobriti | atļaut |
| J166408 | die Metropole | B1 | velemesto | metropole |
| J897906 | einschließlich | B1 | vključno | ieskaitot |
| J787069 | die Betriebsrätin | B1 | članica sveta delavcev | uzņēmuma padomes locekle |
| J182833 | zugehen | B1 | dogajati se | notikt |
| J733358 | die Zahncreme | B1 | zobna pasta | zobu pasta |
| J126683 | das Wörterbuch | B1 | slovar | vārdnīca |
| J265376 | realistisch | B1 | realističen | reālistisks |
| J705106 | die Software | B1 | programska oprema | programmatūra |
| J313797 | der Anbieter | B1 | ponudnik | pakalpojumu sniedzējs |
| J935496 | der Klick | B1 | klik | klikšķis |
| J270618 | das Kraftfahrzeug | B1 | motorno vozilo | mehāniskais transportlīdzeklis |
| J159796 | der Rabatt | B1 | popust • atlaide | atlaide |
| J816155 | die Besprechung | B1 | sestanek | apspriede |
| J781346 | die Zutaten | B1 | sestavine | sastāvdaļas |
| J292919 | die Einzahlung | B1 | vplačilo | iemaksa |
| J166634 | zuordnen | B1 | pripisati | piekārtot |
| J427051 | wiederholt | B1 | večkrat | atkārtoti |
| J838834 | anerkennen | B1 | priznati | atzīt |
| J297262 | der Unternehmer | B1 | podjetnik | uzņēmējs |
| J656927 | das Golfspiel | B1 | igra golfa | golfa spēle |
| J862814 | der Architekt | B1 | arhitekt | arhitekts |
| J840330 | die Veranstaltung | B1 | prireditev | pasākums |
| J372292 | die Bedienungsanleitung | B1 | navodila za uporabo | lietošanas instrukcija |
| J178652 | das Haustier | B1 | hišni ljubljenček | mājdzīvnieks |
| J445569 | das Cola | B1 | kola | kola |
| J485663 | der Wohnsitz | B1 | stalno prebivališče | dzīvesvieta (deklarētā) |
| J107952 | zusätzlich | B1 | dodaten | papildu |
| J889050 | verschmutzen | B1 | pravica | piesārņot |
| J259250 | der Laster | B1 | tovornjak | kravas automašīna |
| J760537 | stilistisch | B1 | stilističen | stilistisks |
| J322866 | die Mahnung | B1 | opomin | atgādinājums (par parādu) |
| J376928 | pauschal | B1 | pavšalen | kopumā |
| J909230 | ausschließen | B1 | izključiti | izslēgt |
| J529405 | die Terrasse | B1 | terasa | terase |
| J875709 | die Vollzeit | B1 | polni delovni čas | pilna slodze |
| J351752 | der Kursleiter | B1 | vodja tečaja | kursa vadītājs |
| J922127 | die Personalien | B1 | osebni podatki | personas dati |
| J483513 | die Erhöhung | B1 | povišanje | paaugstinājums |
| J221129 | das Müsli | B1 | musli | musli |
| J347386 | die Akademie | B1 | akademija | akadēmija |
| J660845 | auseinander | B1 | narazen | šķirti |
| J251906 | das Alphabet | B1 | abeceda | alfabēts |
| J965741 | Wunder | B1 | čudež | brīnums |
| J794145 | das Trinkgeld | B1 | napitnina | dzeramnauda |
| J338538 | die Rufnummer | B1 | telefonska številka | tālruņa numurs |
| J238126 | das Tram | B1 | tramvaj | tramvajs |
| J159992 | der Krankenwagen | B1 | reševalno vozilo | ātrā palīdzība |
| J692073 | vergnügt | B1 | vesel | jautrs |
| J742633 | sinnvoll | B1 | smiseln | jēgpilns |
| J931372 | die Reklame | B1 | živalski vrt | reklāma |
| J668358 | die Bestätigung | B1 | potrdilo | apstiprinājums |
| J896317 | betrunken | B1 | pijan | piedzēries |
| J304292 | die Therapie | B1 | terapija | terapija |
| J418143 | der/die Studierende | B1 | študent | students |
| J242757 | die Tastatur | B1 | tipkovnica | tastatūra |
| J525278 | der Beleg | B1 | račun | čeks |
| J882291 | ungewöhnlich | B1 | nenavaden | neparasts |
| J762344 | zusagen | B1 | privoliti | piekrist |
| J971893 | die Wanderung | B1 | pohod | pārgājiens |
| J655829 | speziell | B1 | poseben | īpašs |
| J128103 | der Schreck | B1 | strah | izbīlis |
| J746600 | der/das Terminal | B1 | terminal | terminālis |
| J745251 | hinterher | B1 | pozneje | pēc tam |
| J324832 | die Mobilität | B1 | mobilnost | mobilitāte |
| J679518 | die Diskothek | B1 | diskoteka | diskotēka |
| J804577 | der Nationalfeiertag | B1 | državni praznik | valsts svētki |
| J891884 | salzig | B1 | slan | sāļš |
| J498650 | Ukraine | B1 | Ukrajina | Ukraina |
| J796825 | konservativ | B1 | konservativen | konservatīvs |
| J212126 | anhaben | B1 | imeti na sebi | būt mugurā |
| J215732 | der Spot | B1 | oglas | reklāmas klips |
| J386640 | die Couch | B1 | kavč | dīvāns |
| J804851 | die Unterlagen | B1 | dokumentacija | dokumenti |
| J331647 | tippen | B1 | tipkati | rakstīt (uz tastatūras) |
| J594562 | die Gitarre | B1 | kitara | ģitāra |
| J941999 | die Erholung | B1 | oddih | atpūta |
| J378685 | twittern | B1 | tvitati | tvītot |
| J511596 | die Integration | B1 | vključevanje | integrācija |
| J211162 | die Grafik | B1 | grafika | grafika |
| J446449 | maximal | B1 | največ | maksimāli |
| J208965 | der Snack | B1 | prigrizek | uzkoda |
| J204878 | das Mobiltelefon | B1 | mobilni telefon | mobilais tālrunis |
| J141959 | das Kennzeichen | B1 | registrska tablica | numura zīme |
| J493708 | normalerweise | B1 | običajno | parasti |
| J796505 | die Nachhilfe | B1 | inštrukcije | privātstundas |
| J862355 | die Präsentation | B1 | predstavitev | prezentācija |
| J396071 | die Ausnahme | B1 | izjema | izņēmums |
| J421753 | die Vermittlung | B1 | posredovanje | starpniecība |
| J478330 | der Antwortbogen | B1 | list za odgovore | atbilžu lapa |
| J625264 | umso | B1 | toliko bolj | jo |
| J254863 | präsentieren | B1 | predstaviti | prezentēt |
| J484018 | der Swimmingpool | B1 | bazen | peldbaseins |
| J214072 | die Trennung | B1 | ločitev | šķiršanās |
| J678218 | der Rechner | B1 | računalnik | dators |
| J686775 | soviel | B1 | kolikor | cik |
| J974907 | die Entscheidung | B1 | odločitev | lēmums |
| J448908 | zentral | B1 | osrednji | centrāls |
| J596963 | gewöhnt | B1 | navajen | pieradis |
| J405237 | die Distanz | B1 | razdalja | attālums |
| J299403 | flexibel | B1 | prilagodljiv | elastīgs |
| J375036 | die Ausfahrt | B1 | izvoz | izbrauktuve |
| J968845 | wahnsinnig | B1 | nor | traks |
| J670573 | der Kloß | B1 | cmok | klimpa |
| J890787 | das Mineralwasser | B1 | mineralna voda | minerālūdens |
| J720285 | die Fußgängerzone | B1 | peš cona | gājēju zona |
| J324045 | jeweils | B1 | vsakokrat • katrreiz | katrreiz |
| J900204 | das Netzwerk | B1 | omrežje | tīkls |
| J175955 | die Fantasie | B1 | domišljija | fantāzija |
| J674397 | spüren | B1 | čutiti | sajust |
| J784947 | wohl | B1 | verjetno | laikam |
| J100262 | aufschreiben | B1 | zapisati | pierakstīt |
| J814438 | der Radfahrer | B1 | kolesar | velosipēdists |
| J716671 | das Erlebnis | B1 | doživetje | piedzīvojums |
| J381259 | befriedigend | B1 | zadovoljiv | apmierinošs |
| J542960 | das Hühnchen | B1 | piščanec | cālis |
| J305789 | überprüfen | B1 | preveriti | pārbaudīt |
| J570740 | das Souvenir | B1 | spominek | suvenīrs |
| J994693 | gleichfalls | B1 | enako | tāpat arī jums |
| J465143 | wirken | B1 | delovati | iedarboties |
| J241996 | theoretisch | B1 | teoretičen | teorētisks |
| J777280 | ausreichen | B1 | zadostovati | pietikt |
| J680205 | der Kontinent | B1 | celina | kontinents |
| J309609 | der Ketschup | B1 | kečap | kečups |
| J304825 | die Fortbildung | B1 | izpopolnjevanje | kvalifikācijas celšana |
| J414552 | der Fachmann | B1 | strokovnjak | speciālists |
| J910278 | ansprechen | B1 | nagovoriti | uzrunāt |
| J458901 | traditionell | B1 | tradicionalen | tradicionāls |
| J754315 | die Fitness | B1 | fitnes | fitness |
| J188661 | googeln | B1 | guglati | meklēt Google |
| J108686 | vermissen | B1 | pogrešati | ilgoties |
| J575878 | die Zange | B1 | klešče | knaibles |
| J732176 | reduzieren | B1 | zmanjšati | samazināt |
| J162430 | die Unterstützung | B1 | podpora | atbalsts |
| J146329 | anschließen | B1 | priključiti | pieslēgt |
| J248028 | die Fortsetzung | B1 | nadaljevanje | turpinājums |
| J957720 | minimal | B1 | minimalen | minimāls |
| J228543 | Medien | B1 | mediji | plašsaziņas līdzekļi |
| J171133 | der Bundespräsident | B1 | zvezni predsednik | federālais prezidents |
| J784891 | der Wohnort | B1 | kraj bivanja | dzīvesvieta |
| J593263 | das Prost | B1 | na zdravje | prieka! |
| J661296 | hupen | B1 | trobiti | taurēt |
| J511072 | die Unterhaltung | B1 | pogovor | saruna |
| J301023 | der Ukrainer | B1 | Ukrajinec | ukrainis |
| J416143 | das Taschentuch | B1 | robec | kabatlakats |
| J911288 | der Notruf | B1 | klic v sili | ārkārtas izsaukums |
| J110259 | die Struktur | B1 | struktura | struktūra |
| J492860 | die Forderung | B1 | zahteva | prasība |
| J295608 | ausreichend | B1 | zadosten | pietiekams |
| J213533 | taub | B1 | gluh | kurls |
| J309344 | das Verständnis | B1 | razumevanje | sapratne |
| J450382 | abwärts | B1 | navzdol | lejup |
| J572268 | digital | B1 | digitalen | digitāls |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J603045 | die Mülltonne | B1 | smetnjak | atkritumu konteiners |
| J273138 | sämtliche | B1 | vsi | visi |
| J526542 | der Elefant | B1 | slon | zilonis |
| J437201 | die Klassenarbeit | B1 | kontrolna naloga | kontroldarbs |
| J110376 | der Gehsteig | B1 | pločnik | ietve |
| J240277 | der/das Plastik | B1 | plastika | plastmasa |
| J612311 | das Girokonto | B1 | tekoči račun | norēķinu konts |
| J644636 | der Ingenieur | B1 | inženir | inženieris |
| J958931 | der Metzger | B1 | mesar | miesnieks |
| J667569 | die Rückmeldung | B1 | povratna informacija | atgriezeniskā saite |
| J851575 | wütend | B1 | jezen | nikns |
| J379556 | die Kneipe | B1 | gostilna | krogs |
| J633445 | spätestens | B1 | najpozneje | vēlākais |
| J181991 | ausfallen | B1 | odpasti | nenotikt |
| J601426 | ankündigen | B1 | napovedati | paziņot |
| J513227 | neulich | B1 | nedavno | nesen |
| J933943 | der Bundeskanzler | B1 | zvezni kancler | federālais kanclers |
| J175054 | abmachen | B1 | dogovoriti se | vienoties |
| J538015 | der Abfalleimer | B1 | koš za smeti | atkritumu tvertne |
| J118570 | bloggen | B1 | pisati blog | rakstīt blogu |
| J889173 | der Hersteller | B1 | proizvajalec | ražotājs |
| J392126 | der Einbrecher | B1 | vlomilec | kramplauzis |
| J433907 | die Steckdose | B1 | vtičnica | kontaktligzda |
| J461819 | live | B1 | v živo | tiešraidē |
| J919365 | zelten | B1 | kampirati • dzīvot teltī | dzīvot teltī |
| J863703 | entsorgen | B1 | odstraniti | utilizēt |
| J728857 | das Studio | B1 | studio | studija |
| J584026 | Wunder | B1 | čudo | brīnums |
| J100024 | die Halbpension | B1 | polpenzion | pusiepansija |
| J241140 | die Übersetzung | B1 | prevod | tulkojums |
| J540138 | die Türkei | B1 | Turčija | Turcija |
| J188160 | garantieren | B1 | jamčiti | garantēt |
| J474997 | die Badewanne | B1 | kad | vanna |
| J618442 | betreuen | B1 | skrbeti za | aprūpēt |
| J239440 | anzeigen | B1 | prijaviti | ziņot (policijai) |
| J388568 | irgendwann | B1 | nekoč | kādreiz |
| J415231 | zuschauen | B1 | gledati | skatīties |
| J336341 | zerstören | B1 | uničiti | iznīcināt |
| J160291 | das Smartphone | B1 | pametni telefon | viedtālrunis |
| J146492 | das Tennis | B1 | tenis | teniss |
| J134147 | der Hausmeister | B1 | hišnik | apsaimniekotājs |
| J643769 | voneinander | B1 | drug od drugega | vienam no otra |
| J332888 | der Pinguin | B1 | pingvin | pingvīns |
| J532373 | abonnieren | B1 | naročiti se | abonēt |
| J571566 | die Jugendherberge | B1 | mladinski hotel | jauniešu viesnīca |
| J209167 | die Milliarde | B1 | milijarda | miljards |
| J794717 | die Reservierung | B1 | rezervacija | rezervācija |
| J203967 | der Übersetzer | B1 | prevajalec | tulkotājs |
| J544399 | violett | B1 | vijoličen | violets |
| J288962 | rechtlich | B1 | praven | juridisks |
| J349359 | der/die Tote | B1 | mrtvec | mirušais |
| J514597 | der Einbruch | B1 | vlom | ielaušanās |
| J622380 | strafbar | B1 | kazniv | sodāms |
| J199871 | die Schulden | B1 | dolgovi | parādi |
| J244176 | die Infektion | B1 | okužba | infekcija |
| J866251 | der Profi | B1 | profesionalec | profesionālis |
| J921786 | die Vermietung | B1 | oddajanje • izīrēšana | izīrēšana |
| J310513 | der Betreuer | B1 | skrbnik | aprūpētājs |
| J277823 | der Faktor | B1 | dejavnik | faktors |
| J659274 | sodass | B1 | tako da | tā ka |
| J169496 | der Killer | B1 | morilec | slepkava |
| J762505 | begeistert | B1 | navdušen | sajūsmināts |
| J973486 | der Geldautomat | B1 | bankomat | bankomāts |
| J435314 | der Bundestag | B1 | Zvezni parlament | Bundestāgs |
| J682288 | der Friede | B1 | mir | miers |
| J574325 | tanken | B1 | natočiti gorivo • uzpildīt degvielu | uzpildīt degvielu |
| J524849 | das Modul | B1 | modul | modulis |
| J492429 | kritisch | B1 | kritičen | kritisks |
| J835796 | passiv | B1 | pasiven | pasīvs |
| J629888 | die Forschung | B1 | raziskovanje | pētniecība |
| J733954 | der Intensivkurs | B1 | intenzivni tečaj | intensīvais kurss |
| J537495 | die Kommunikation | B1 | sporazumevanje | saziņa |
| J822953 | ausschließlich | B1 | izključno | tikai |
| J999002 | abwärts | B1 | vreči dol | lejup |
| J231128 | verschmutzen | B1 | onesnažiti | piesārņot |
| J450876 | die Zahnbürste | B1 | zobna ščetka | zobu birste |
| J295796 | die Ausgabe | B1 | izdaja | izdevums |
| J106594 | ausländisch | B1 | tuj | ārzemju |
| J282158 | das Suchtmittel | B1 | sredstvo zasvojenosti | atkarību izraisoša viela |
| J736927 | der Akku | B1 | baterija | akumulators |
| J540804 | der Bürgermeister | B1 | župan | mērs |
| J947586 | feststehen | B1 | biti gotovo | būt noteiktam |
| J968248 | rauf | B1 | gor | augšā |
| J365451 | die Enttäuschung | B1 | razočaranje | vilšanās |
| J654667 | ukrainisch | B1 | ukrajinski | ukraiņu |
| J124616 | die Zeile | B1 | vrstica | rinda |
| J682485 | gucken | B1 | gledati | skatīties |
| J998841 | waagerecht | B1 | vodoraven | horizontāls |
| J260870 | die Zeugin | B1 | priča | lieciniece |
| J230593 | die Methode | B1 | metoda | metode |
| J432324 | ausdrucken | B1 | natisniti | izdrukāt |
| J148063 | die Recherche | B1 | raziskava | izpēte |
| J786571 | die Wirkung | B1 | učinek | iedarbība |
| J991262 | zumindest | B1 | vsaj | vismaz |
| J795173 | Ostsee | B1 | Baltsko morje | Baltijas jūra |
| J274497 | nützen | B1 | koristiti | noderēt |
| J405804 | ausrichten | B1 | sporočiti | nodot (ziņu) |
| J314912 | türkisch | B1 | turški | turku |
| J800197 | die Betreuung | B1 | oskrba | aprūpe |
| J579983 | die Uniform | B1 | uniforma | uniforma |
| J272001 | der Ukrainer | B1 | Ukrajinac | ukrainis |
| J634682 | worum | B1 | za kaj | par ko |
| J615412 | der Umtausch | B1 | zamenjava | apmaiņa |
| J281057 | das Verkehrszeichen | B1 | prometni znak | ceļa zīme |
| J825798 | absolut | B1 | absolutno | absolūti |
| J399097 | die Entlassung | B1 | odpustitev | atlaišana |
| J887102 | der Lift | B1 | dvigalo | lifts |
| J544435 | die Überweisung | B1 | nakazilo | pārskaitījums |
| J825135 | der Moderator | B1 | voditelj | vadītājs (raidījuma) |
| J848469 | der Anspruch | B1 | pravica | prasība |
| J365648 | aufwachen | B1 | zbuditi se | pamosties |
| J559220 | der Tourismus | B1 | turizem | tūrisms |
| J963488 | die Zweitsprache | B1 | drugi jezik | otrā valoda |
| J367126 | tanken | B1 | natočiti gorivo | uzpildīt degvielu |
| J226695 | ernsthaft | B1 | resen | nopietns |
| J292924 | das Zeichen | B1 | znak | zīme |
| J752297 | die Reportage | B1 | reportaža | reportāža |
| J354959 | finanziell | B1 | finančen | finansiāls |
| J548672 | der Hausmeister | B1 | migracija | apsaimniekotājs |
| J321842 | dauernd | B1 | nenehno | nepārtraukti |
| J127623 | der Verlierer | B1 | poraženec | zaudētājs |
| J345373 | die Konkurrenz | B1 | konkurenca | konkurence |
| J415731 | die Broschüre | B1 | brošura | brošūra |
| J223680 | die Vermietung | B1 | oddajanje | izīrēšana |
| J902296 | der Zeitpunkt | B1 | trenutek | brīdis |
| J886801 | der Alltag | B1 | vsakdan | ikdiena |
| J770878 | die Planung | B1 | načrtovanje | plānošana |
| J475599 | die Teilzeit | B1 | krajši delovni čas | nepilna slodze |
| J442073 | genauso | B1 | prav tako | tieši tāpat |
| J848410 | voraussichtlich | B1 | predvidoma | paredzams |
| J594485 | anschaffen | B1 | nabaviti | iegādāties |
| J945758 | operieren | B1 | operirati | operēt |
| J705310 | hinweisen | B1 | opozoriti | norādīt |
| J514750 | beruflich | B1 | poklicen | profesionāls |
| J929473 | bloggen | B1 | minimalen | rakstīt blogu |
| J958898 | das Zeichen | B1 | dokumentacija | zīme |
| J717035 | das Zertifikat | B1 | certifikat | sertifikāts |
| J391565 | ernsthaft | B1 | pralni prašek | nopietns |
| J392842 | die Lehrstelle | B1 | vajeniško mesto | mācekļa vieta |
| J462629 | der Bikini | B1 | bikini | bikini |
| J424094 | kopieren | B1 | kopirati | kopēt |
| J858747 | der Ausdruck | B1 | izraz | izteiciens |
| J549019 | das Dessert | B1 | sladica | deserts |
| J754293 | der Sozialarbeiter | B1 | socialni delavec | sociālais darbinieks |
| J127109 | die DVD | B1 | DVD | DVD |
| J185841 | vorhin | B1 | malo prej | nupat |
| J182654 | der/die Kranke | B1 | bolnik | slimnieks |
| J355704 | siezen | B1 | vikati | uzrunāt ar „Sie” |
| J419334 | der Trend | B1 | trend | tendence |
| J338402 | Reform | B1 | reforma | reforma |
| J844367 | die Wiederholung | B1 | ponovitev | atkārtojums |
| J613820 | der Manager | B1 | menedžer | menedžeris |
| J654724 | die Migration | B1 | migracija | migrācija |
| J847893 | tagsüber | B1 | podnevi | dienā |
| J791307 | farbig | B1 | barven | krāsains |
| J419649 | begrenzt | B1 | omejen | ierobežots |
| J778902 | zurechtkommen | B1 | znajti se | tikt galā |
| J743994 | mailen | B1 | poslati e-pošto | sūtīt e-pastu |
| J102685 | die Reklame | B1 | reklama | reklāma |
| J357045 | die Plattform | B1 | platforma | platforma |
| J599550 | hochladen | B1 | naložiti | augšupielādēt |
| J495701 | virtuell | B1 | virtualen | virtuāls |
| J806808 | die Versichertenkarte | B1 | kartica zdravstvenega zavarovanja | apdrošināšanas karte |
| J747973 | inklusive | B1 | vključno | ieskaitot |
| J763722 | der Strafzettel | B1 | kazen | soda kvīts |
| J563523 | vormittags | B1 | dopoldne | priekšpusdienā |
| J658600 | der Respekt | B1 | spoštovanje | cieņa |
| J437707 | die Feuerwehr | B1 | gasilci | ugunsdzēsēji |
| J791272 | regional | B1 | regionalen | reģionāls |
| J412416 | abwaschen | B1 | pomivati posodo | mazgāt traukus |
| J113025 | alternativ | B1 | alternativen | alternatīvs |
| J528574 | die City | B1 | mestno središče | pilsētas centrs |
| J291571 | zuständig | B1 | pristojen | atbildīgs |
| J283061 | die Verabredung | B1 | zmenek | tikšanās |
| J568776 | das Jahrtausend | B1 | tisočletje | gadu tūkstotis |
| J279954 | die Mittelschule | B1 | srednja šola | vidusskola |
| J354057 | live | B1 | pomožni delavec | tiešraidē |
| J981343 | abheben | B1 | dvigniti | izņemt (naudu) |
| J957964 | die Zeichnung | B1 | risba | zīmējums |
| J514514 | öfter | B1 | pogosteje | biežāk |
| J147134 | entsorgen | B1 | dvigniti | utilizēt |
| J276751 | einzahlen | B1 | vplačati | iemaksāt |
| J241464 | der Umweltschutz | B1 | varstvo okolja | vides aizsardzība |
| J467880 | staubsaugen | B1 | sesati | sūkt putekļus |
| J545704 | zahlreich | B1 | številen | daudzi |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J865467 | das Abonnement | B1 | naročnina | abonements |
| J481627 | die Arbeitsstelle | B1 | delovno mesto | darbavieta |
| J823031 | die Tradition | B1 | tradicija | tradīcija |
| J699744 | die Mathe | B1 | matematika | matemātika |
| J688415 | abbiegen | B1 | zaviti | nogriezties |
| J610458 | der Praktikant | B1 | pripravnik | praktikants |
| J701061 | die Zahlung | B1 | plačilo | maksājums |
| J188506 | die Anwältin | B1 | odvetnica | advokāte |
| J970224 | die Zahnbürste | B1 | programska oprema | zobu birste |
| J603891 | die Annonce | B1 | oglas | sludinājums |
| J389875 | die Wirtschaft | B1 | gospodarstvo | saimniecība |
| J517355 | der Anrufbeantworter | B1 | telefonski odzivnik | automātiskais atbildētājs |
| J524697 | dekorieren | B1 | okrasiti | dekorēt |
| J216606 | das Forum | B1 | forum | forums |
| J542089 | korrigieren | B1 | popraviti | labot |
| J456023 | Daten | B1 | podatki | dati |
| J495247 | fällig | B1 | zapadel | maksājams |
| J775904 | zugänglich | B1 | dostopen | pieejams |
| J238182 | der Transport | B1 | prevoz | transports |
| J328568 | der Einfall | B1 | zamisel | ideja |
| J112416 | das Waschmittel | B1 | pralni prašek | mazgāšanas līdzeklis |
| J469793 | die Realität | B1 | resničnost | realitāte |
| J417173 | das Sandwich | B1 | sendvič | sviestmaize |
| J821558 | der Azubi | B1 | vajenec | māceklis |
| J551111 | statistisch | B1 | statističen | statistisks |
| J854747 | lila | B1 | vijoličen | violets |
| J725007 | die Umfrage | B1 | anketa | aptauja |
| J432164 | das Golf | B1 | golf | golfs |
| J716578 | national | B1 | nacionalen | nacionāls |
| J540832 | der Bauernhof | B1 | kmetija | lauku sēta |
| J390025 | viertens | B1 | četrtič | ceturtkārt |
| J993549 | geschieden | B1 | ločen | šķīries |
| J163765 | runterwerfen | B1 | vreči dol | nomest lejā |
| J603565 | installieren | B1 | namestiti | instalēt |
| J347550 | chic | B1 | eleganten | elegants |
| J561324 | verpflegen | B1 | hraniti | ēdināt |
| J738477 | die Kindertagesstätte | B1 | vrtec | bērnudārzs |
| J735122 | das Amt | B1 | urad | iestāde |
| J863939 | das Golf | B1 | tako da | golfs |
| J456653 | die Präsentation | B1 | prezentacija | prezentācija |
| J593049 | der Zeuge | B1 | priča | liecinieks |
| J997305 | der Pfleger | B1 | negovalec | kopējs |
| J720911 | worüber | B1 | o čem | par ko |
| J252088 | die Fachfrau | B1 | strokovnjakinja | speciāliste |
| J639038 | das Steak | B1 | zrezek | steiks |
| J237932 | die Förderung | B1 | podpora | atbalsts |
| J344167 | die Theorie | B1 | teorija | teorija |
| J998239 | zukünftig | B1 | prihodnji | nākotnes |
| J841600 | mittags | B1 | opoldne | pusdienlaikā |
| J534420 | zählen | B1 | šteti | skaitīt |
| J793585 | der Migrant | B1 | migrant | migrants |
| J326055 | Schweiz | B1 | Švica | Šveice |
| J437080 | der Rabatt | B1 | popust | atlaide |
| J964270 | die Wunde | B1 | rana | brūce |
| J194576 | die Müllabfuhr | B1 | odvoz smeti | atkritumu izvešana |
| J303686 | die Überzeugung | B1 | prepričanje | pārliecība |
| J293777 | fair | B1 | pošten | godīgs |
| J374808 | vorhaben | B1 | nameravati | plānot |
| J851570 | der Protest | B1 | protest | protests |
| J130408 | die Übernachtung | B1 | prenočitev | nakšņošana |
| J188812 | die Zustimmung | B1 | soglasje | piekrišana |
| J795934 | der Song | B1 | pesem | dziesma |
| J327765 | der Knödel | B1 | cmok | klimpa |
| J131930 | das Buffet | B1 | samopostrežna miza | bufete |
| J330124 | der Übersetzer | B1 | prevoditelj | tulkotājs |
| J583798 | die Wissenschaft | B1 | znanost | zinātne |
| J865771 | beantragen | B1 | zaprositi za | pieprasīt |
| J896038 | der Bundeskanzler | B1 | struktura | federālais kanclers |
| J225728 | die Biologie | B1 | biologija | bioloģija |
| J242204 | das Lexikon | B1 | leksikon | enciklopēdija |
| J807832 | die Berufsschule | B1 | poklicna šola | arodskola |
| J795996 | außen | B1 | zunaj | ārpusē |
| J472042 | jederzeit | B1 | kadar koli | jebkurā laikā |
| J624738 | die Überraschung | B1 | presenečenje | pārsteigums |
| J698820 | unterschiedlich | B1 | različen | atšķirīgs |
| J505206 | der Profisportler | B1 | poklicni športnik | profesionāls sportists |
| J439002 | das Abo | B1 | naročnina | abonements |
| J176014 | anschnallen | B1 | pripeti se | piesprādzēties |
| J453672 | vorne | B1 | spredaj | priekšā |
| J230413 | der Steward | B1 | stevard | stjuarts |
| J428077 | der Minister | B1 | minister | ministrs |
| J890344 | der Wissenschaftler | B1 | znanstvenik | zinātnieks |
| J953225 | der Kopierer | B1 | fotokopirni stroj | kopētājs |
| J240418 | kaputtmachen | B1 | pokvariti | salauzt |
| J275373 | der Mieter | B1 | najemnik | īrnieks |
| J478387 | die Wolle | B1 | volna | vilna |
| J112739 | selber | B1 | sam | pats |
| J151697 | verliebt | B1 | zaljubljen | iemīlējies |
| J708086 | konsumieren | B1 | uživati | patērēt |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J525742 | das Motto | B2 | geslo | devīze |
| J955904 | vergeben | B2 | odpustiti | piedot |
| J413866 | der Stopp | B2 | stop | stop |
| J382384 | der Ermittler | B2 | preiskovalec | izmeklētājs |
| J490869 | der Astronaut | B2 | astronavt | astronauts |
| J229896 | wiedererkennen | B2 | prepoznati | atpazīt |
| J720568 | weitergehen | B2 | iti naprej | iet tālāk |
| J867281 | weswegen | B2 | zakaj | kāpēc |
| J114170 | die Trompete | B2 | trobenta | trompete |
| J651361 | der/das Level | B2 | raven | līmenis |
| J376525 | der Helikopter | B2 | helikopter | helikopters |
| J158084 | hopp | B2 | hop | hop |
| J102496 | das Segel | B2 | jadro | bura |
| J820304 | die Division | B2 | divizija | divīzija |
| J427178 | das Halloween | B2 | noč čarovnic | Helovīns |
| J601820 | der Sultan | B2 | sultan | sultāns |
| J341755 | jedermann | B2 | vsakdo | ikviens |
| J886448 | anstarren | B2 | strmeti v | blenzt |
| J652687 | der Standort | B2 | lokacija | atrašanās vieta |
| J669495 | die Mama | B2 | mama | mamma |
| J403113 | die Legende | B2 | legenda | leģenda |
| J750263 | der Bischof | B2 | škof | bīskaps |
| J346363 | der Sumpf | B2 | močvirje | purvs |
| J313127 | aufteilen | B2 | razdeliti | sadalīt |
| J470217 | die Patrouille | B2 | patrulja | patruļa |
| J872867 | die Auszeit | B2 | odmor | pārtraukums |
| J536569 | das Motiv | B2 | motiv | motīvs |
| J472614 | der Yankee | B2 | jenki | jenkijs |
| J644237 | wiederhaben | B2 | dobiti nazaj | dabūt atpakaļ |
| J706851 | wollen | B2 | hoteti | gribēt |
| J760011 | entspannen | B2 | sprostiti se | atslābināties |
| J314800 | widerstehen | B2 | upreti se | pretoties |
| J581347 | zusammenhalten | B2 | držati skupaj | turēties kopā |
| J245416 | losgehen | B2 | začeti se | sākties |
| J776503 | das Schicksal | B2 | poroka | liktenis |
| J519929 | verbannen | B2 | izgnati | izraidīt |
| J622880 | ticken | B2 | tiktakati | tikšķēt |
| J451556 | reinlegen | B2 | nalagati | piemānīt |
| J668932 | vornehm | B2 | ugleden | cēls |
| J897675 | nee | B2 | ne | nē |
| J744339 | das Nickerchen | B2 | dremež | snauda |
| J135413 | das Medium | B2 | medij | medijs |
| J486191 | heulen | B2 | jokati | raudāt |
| J546377 | der Abzug | B2 | odbitek | atvilkšana |
| J764269 | spendieren | B2 | plačati za | izmaksāt |
| J989149 | der Kommunist | B2 | komunist • komunists | komunists |
| J776076 | entschieden | B2 | odločen | apņēmīgs |
| J240946 | naiv | B2 | naiven | naivs |
| J104097 | weiterleben | B2 | živeti naprej | dzīvot tālāk |
| J239887 | wiederkommen | B2 | vrniti se | atnākt atpakaļ |
| J825132 | der Vetter | B2 | bratranec | brālēns |
| J241213 | der Albtraum | B2 | nočna mora | murgs |
| J923972 | zuliebe | B2 | na ljubo | kāda labad |
| J981916 | entfernt | B2 | oddaljen | attāls |
| J316165 | dastehen | B2 | stati tam | stāvēt |
| J665211 | die Zigarre | B2 | cigara | cigārs |
| J682043 | davonkommen | B2 | izmuzniti se | izsprukt |
| J596102 | der Mandant | B2 | stranka | klients (advokāta) |
| J370050 | der General | B2 | general | ģenerālis |
| J588761 | der Segen | B2 | blagoslov • svētība | svētība |
| J808544 | der Araber | B2 | Arabec | arābs |
| J281088 | antun | B2 | storiti | nodarīt |
| J945756 | klassisch | B2 | klasičen | klasisks |
| J289800 | der Abgeordneter | B2 | poslanec | deputāts |
| J295195 | der Herzog | B2 | vojvoda | hercogs |
| J413282 | segnen | B2 | blagosloviti | svētīt |
| J604332 | der Cowboy | B2 | kavboj | kovbojs |
| J622410 | der Gewinner | B2 | zmagovalec | uzvarētājs |
| J474596 | der Zauberer | B2 | čarovnik | burvis |
| J746421 | ausrasten | B2 | ponoreti | zaudēt savaldību |
| J879118 | untergehen | B2 | potoniti | nogrimt |
| J947841 | die Website | B2 | spletna stran | tīmekļa vietne |
| J361881 | hinkriegen | B2 | uspeti | padarīt |
| J751276 | die Wende | B2 | preobrat | pagrieziens |
| J261734 | die Auszeit | B2 | podleči | pārtraukums |
| J251868 | taugen | B2 | biti za kaj | derēt |
| J702652 | der Sensor | B2 | senzor | sensors |
| J602251 | widerfahren | B2 | pripetiti se | notikt (ar kādu) |
| J227513 | logisch | B2 | logičen | loģisks |
| J238229 | leidenschaftlich | B2 | strastven | kaislīgs |
| J657047 | der Teddy | B2 | plišasti medvedek | rotaļu lācītis |
| J216091 | der Check | B2 | pregled | pārbaude |
| J870599 | beeindruckt | B2 | navdušen | iespaidots |
| J920859 | stattdessen | B2 | namesto tega | tā vietā |
| J365112 | auslassen | B2 | izpustiti | izlaist |
| J178004 | letztendlich | B2 | navsezadnje | galu galā |
| J514262 | unsichtbar | B2 | neviden | neredzams |
| J669392 | lutschen | B2 | sesati | sūkāt |
| J234335 | zart | B2 | nežen | maigs |
| J899249 | die Vision | B2 | vizija | vīzija |
| J546898 | der Segen | B2 | blagoslov | svētība |
| J539509 | durchdrehen | B2 | znoreti | zaudēt savaldību |
| J416556 | die Allianz | B2 | zavezništvo | alianse |
| J847808 | der Orden | B2 | odlikovanje | ordenis |
| J535838 | ducken | B2 | skloniti se | pieliekties |
| J875345 | die Prinzessin | B2 | princesa | princese |
| J434878 | die Rakete | B2 | raketa | raķete |
| J286229 | die Pest | B2 | kuga | mēris |
| J166464 | hochgehen | B2 | eksplodirati | uzsprāgt |
| J320435 | ausfindig | B2 | izslediti | atrodams (ausfindig machen) |
| J608679 | beeindruckend | B2 | impresiven | iespaidīgs |
| J710136 | eingreifen | B2 | poseči | iejaukties |
| J951927 | zusammenbrechen | B2 | zrušiti se | sabrukt |
| J868546 | der Baseball | B2 | bejzbol | beisbols |
| J341830 | der Impuls | B2 | spodbuda | impulss |
| J192407 | moralisch | B2 | moralen | morāls |
| J179994 | die Option | B2 | možnost | iespēja |
| J729553 | bewirken | B2 | povzročiti | panākt |
| J493037 | weglaufen | B2 | zbežati | aizbēgt |
| J105100 | das Wrack | B2 | razbitina | vraks |
| J401123 | angucken | B2 | ogledati si | apskatīt |
| J211116 | beim | B2 | pri | pie (bei + dem) |
| J313534 | der Transporter | B2 | kombi | furgons |
| J597423 | der Farmer | B2 | kmetovalec | fermeris |
| J645542 | reinlassen | B2 | spustiti noter | ielaist |
| J351767 | neidisch | B2 | nevoščljiv | skaudīgs |
| J165005 | beeindrucken | B2 | navdušiti | atstāt iespaidu |
| J819894 | unterliegen | B2 | podleči | zaudēt |
| J716208 | der Raub | B2 | rop | laupīšana |
| J764050 | davonlaufen | B2 | zbežati | aizbēgt |
| J411113 | die Substanz | B2 | snov • viela | viela |
| J973466 | aufsuchen | B2 | možnost | apmeklēt |
| J579847 | ausreden | B2 | izgovoriti | izrunāties |
| J385430 | die Pasta | B2 | testenine | pasta (makaroni) |
| J571475 | der Herrgott | B2 | Gospod Bog | Dievs Kungs |
| J798974 | der Cent | B2 | cent | cents |
| J870407 | der Kram | B2 | krama | krāmi |
| J496859 | der Freak | B2 | čudak • dīvainis | dīvainis |
| J118645 | die Villa | B2 | vila | villa |
| J431070 | einmalig | B2 | enkraten | vienreizējs |
| J117159 | aufsteigen | B2 | dvigniti se | pacelties |
| J610251 | weggehen | B2 | oditi | aiziet |
| J281851 | der Anfall | B2 | napad | lēkme |
| J580498 | herumlaufen | B2 | hoditi naokoli | staigāt apkārt |
| J645044 | das Turnier | B2 | turnir | turnīrs |
| J921737 | der Freak | B2 | čudak | dīvainis |
| J568808 | quietschen | B2 | cviliti | čīkstēt |
| J879792 | der Zwerg | B2 | palček | rūķis |
| J739670 | abgefahren | B2 | odštekan | traks (sarunvalodā) |
| J542076 | genetisch | B2 | genetski | ģenētisks |
| J126230 | der Revolver | B2 | revolver | revolveris |
| J216777 | der Krieger | B2 | bojevnik | karotājs |
| J331611 | hierherkommen | B2 | priti sem | atnākt šurp |
| J772979 | aufbauen | B2 | zgraditi | uzbūvēt |
| J841304 | registrieren | B2 | registrirati | reģistrēt |
| J932778 | verhungern | B2 | umreti od lakote | nomirt badā |
| J497020 | der Single | B2 | samski | neprecēts cilvēks |
| J327484 | der Tempel | B2 | tempelj | templis |
| J893605 | entgehen | B2 | uiti | izvairīties |
| J459189 | festnehmen | B2 | aretirati | aizturēt |
| J293334 | die Kommode | B2 | predalnik | kumode |
| J450598 | loswerden | B2 | znebiti se | tikt vaļā |
| J150028 | die Episode | B2 | epizoda | sērija |
| J792130 | benennen | B2 | poimenovati | nosaukt |
| J289247 | hinkommen | B2 | priti tja | nokļūt |
| J715633 | bewusstlos | B2 | nezavesten | bezsamaņā |
| J278195 | auffliegen | B2 | biti razkrinkan | tikt atklātam |
| J314068 | wimmern | B2 | cviliti | vaidēt |
| J685217 | provozieren | B2 | izzivati | provocēt |
| J376001 | vorgehen | B2 | ravnati | rīkoties |
| J562873 | eiskalt | B2 | leden | ledusauksts |
| J641461 | egoistisch | B2 | sebičen | egoistisks |
| J537715 | herausfinden | B2 | ugotoviti | noskaidrot |
| J343883 | wiehern | B2 | hrzati | zviegt |
| J886626 | der Mythos | B2 | mit | mīts |
| J791656 | zur | B2 | k | uz (zu + der) |
| J363370 | der Berliner | B2 | Berlinčan | berlīnietis |
| J709056 | klarmachen | B2 | pojasniti | izskaidrot |
| J176270 | die Statue | B2 | kip | statuja |
| J542206 | das Budget | B2 | proračun | budžets |
| J841179 | piepen | B2 | piskati | pīkstēt |
| J236083 | ausflippen | B2 | spovedati se | zaudēt savaldību |
| J315421 | aufwecken | B2 | zbuditi | pamodināt |
| J579452 | das Schwert | B2 | meč | zobens |
| J658571 | der Butler | B2 | butler | sulainis |
| J527507 | himmlisch | B2 | nebeški | debešķīgs |
| J599197 | der Applaus | B2 | aplavz | aplausi |
| J351227 | der Leutnant | B2 | poročnik | leitnants |
| J401726 | das Angesicht | B2 | obličje | seja |
| J289089 | das Meeting | B2 | sestanek | sanāksme |
| J955919 | die Liga | B2 | liga | līga |
| J870382 | einbringen | B2 | prinesti | ienest |
| J615541 | der Altar | B2 | oltar | altāris |
| J424319 | der Pudel | B2 | pudelj | pūdelis |
| J829961 | drauf | B2 | na tem | virsū |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J103519 | das Experiment | B2 | poskus | eksperiments |
| J141989 | profitieren | B2 | imeti korist | gūt labumu |
| J463911 | der Schwachsinn | B2 | neumnost | muļķības |
| J940318 | aufgrund | B2 | zaradi | sakarā ar |
| J358703 | herrje | B2 | ojoj | ak vai |
| J933025 | adoptieren | B2 | posvojiti | adoptēt |
| J506526 | weitermachen | B2 | nadaljevati | turpināt |
| J613675 | das Komitee | B2 | odbor | komiteja |
| J348241 | soweit | B2 | kolikor | ciktāl |
| J106312 | erneut | B2 | ponovno | atkal |
| J885209 | die Lektion | B2 | lekcija | mācība |
| J952971 | die Kreatur | B2 | bitje | radījums |
| J299495 | der Angreifer | B2 | napadalec | uzbrucējs |
| J398367 | albern | B2 | neumen | muļķīgs |
| J365814 | wegnehmen | B2 | vzeti | atņemt |
| J426317 | der Fang | B2 | ulov | loms |
| J542563 | zerbrechen | B2 | razbiti se | saplīst |
| J322504 | vorgeben | B2 | pretvarjati se | izlikties |
| J512682 | der Chauffeur | B2 | šofer | šoferis |
| J226240 | irgendjemand | B2 | kdorkoli | kāds |
| J241590 | der Engel | B2 | angel | eņģelis |
| J776402 | der Pirat | B2 | pirat | pirāts |
| J592737 | runterkommen | B2 | priti dol | nokāpt lejā |
| J780527 | woraus | B2 | iz česa | no kā |
| J346504 | die Nachbarschaft | B2 | soseska | apkaime |
| J809927 | abschneiden | B2 | odrezati | nogriezt |
| J560825 | der Geier | B2 | jastreb | grifs |
| J416304 | futtern | B2 | basati se | ēst (sarunvalodā) |
| J396051 | wund | B2 | ranjen | ievainots |
| J788014 | die Reichweite | B2 | doseg | sniedzamība |
| J767068 | die Bande | B2 | tolpa | banda |
| J374366 | besoffen | B2 | pijan | piedzēries |
| J702326 | verfluchen | B2 | prekleti | nolādēt |
| J587181 | armselig | B2 | beden | nožēlojams |
| J366725 | freigeben | B2 | sprostiti | atbrīvot |
| J963379 | schiefgehen | B2 | spodleteti | neizdoties |
| J932353 | hiervon | B2 | od tega | no šī |
| J950507 | wegkommen | B2 | priti stran | tikt prom |
| J361992 | die Ressource | B2 | vir | resurss |
| J136637 | vielmals | B2 | mnogokrat | daudzkārt |
| J944831 | physisch | B2 | fizičen | fizisks |
| J706493 | basieren | B2 | temeljiti | balstīties |
| J785427 | der Verlass | B2 | zanesljivost | paļaušanās |
| J719242 | britisch | B2 | britanski | britu |
| J523183 | obdachlos | B2 | brezdomen | bezpajumtnieks |
| J899835 | fies | B2 | podel | nejauks |
| J661302 | betreten | B2 | vstopiti v | ieiet |
| J268569 | irgendetwas | B2 | karkoli | kaut kas |
| J740744 | aufdecken | B2 | razkriti | atklāt |
| J885197 | verleihen | B2 | posoditi | aizdot |
| J809456 | abwischen | B2 | obrisati | noslaucīt |
| J899340 | schnappen | B2 | zgrabiti | sagrābt |
| J741873 | igitt | B2 | fuj | fui |
| J710384 | reichlich | B2 | obilen | bagātīgs |
| J478327 | anschreien | B2 | kričati na | uzkliegt |
| J826564 | bedrohlich | B2 | grozeč | draudīgs |
| J216256 | dreckig | B2 | umazan | netīrs |
| J119759 | der Tumor | B2 | tumor | audzējs |
| J372648 | deaktivieren | B2 | deaktivirati | deaktivizēt |
| J492959 | eigenartig | B2 | nenavaden | savāds |
| J858606 | wovor | B2 | česa | no kā |
| J792845 | heimkommen | B2 | priti domov | pārnākt mājās |
| J597813 | der Reiz | B2 | čar | pievilcība |
| J371764 | hinsehen | B2 | pogledati | paskatīties |
| J572707 | der Kurier | B2 | kurir | kurjers |
| J604949 | die Heiligkeit | B2 | svetost | svētums |
| J610384 | das Profil | B2 | profil | profils |
| J519911 | das Archiv | B2 | arhiv | arhīvs |
| J487447 | die Info | B2 | informacija | informācija |
| J227030 | andermal | B2 | drugič | citreiz |
| J195961 | der Champion | B2 | prvak | čempions |
| J784204 | das Pony | B2 | poni | ponijs |
| J481745 | der Zugriff | B2 | dostop | piekļuve |
| J648181 | die Funktion | B2 | funkcija | funkcija |
| J553889 | sicherstellen | B2 | zagotoviti | nodrošināt |
| J760700 | das Outfit | B2 | oprava | tērps |
| J194919 | vermasseln | B2 | zafrkniti | sabojāt |
| J638358 | das Universum | B2 | vesolje | Visums |
| J393319 | die Wirklichkeit | B2 | resničnost | īstenība |
| J773199 | der Kumpel | B2 | prijatelj | draugs |
| J530563 | rauskommen | B2 | priti ven | iznākt ārā |
| J887086 | beinhalten | B2 | vsebovati | ietvert |
| J281789 | woanders | B2 | drugje | kaut kur citur |
| J998280 | verwunden | B2 | raniti | ievainot |
| J193398 | der Herrgott | B2 | Gospodin Bog | Dievs Kungs |
| J378452 | das Anzeichen | B2 | znak | pazīme |
| J322254 | kassieren | B2 | zaračunati | iekasēt |
| J884685 | heutzutage | B2 | dandanes | mūsdienās |
| J865575 | herbringen | B2 | prinesti sem | atnest šurp |
| J686620 | der Ritter | B2 | vitez | bruņinieks |
| J150322 | der Amerikaner | B2 | Američan | amerikānis |
| J420229 | arabisch | B2 | arabski | arābu |
| J309549 | liebevoll | B2 | ljubeč | mīlošs |
| J587906 | zusammenarbeiten | B2 | sodelovati | sadarboties |
| J547998 | das Anwesen | B2 | posestvo | muiža |
| J400210 | das Set | B2 | komplet | komplekts |
| J450365 | die Klippe | B2 | čer | klints |
| J839300 | der Bursche | B2 | fant | puisis |
| J881903 | der Boss | B2 | šef | boss |
| J459147 | plagen | B2 | mučiti | mocīt |
| J884302 | der Rebell | B2 | upornik | dumpinieks |
| J661803 | mitfahren | B2 | peljati se zraven | braukt līdzi |
| J553856 | spanisch | B2 | španski | spāņu |
| J157509 | japanisch | B2 | japonski | japāņu |
| J893727 | ausleihen | B2 | izposoditi si | aizņemties |
| J451790 | der Papa | B2 | oče | tētis |
| J660765 | verflucht | B2 | preklet | nolādēts |
| J868428 | aushalten | B2 | zdržati | izturēt |
| J284150 | auffangen | B2 | ujeti | noķert |
| J555046 | anfahren | B2 | povoziti | uzbraukt |
| J856693 | das Ross | B2 | konj | zirgs |
| J260703 | russisch | B2 | ruski | krievu |
| J342673 | der Inspektor | B2 | inšpektor | inspektors |
| J584638 | die Veranda | B2 | veranda | veranda |
| J668155 | der Liebhaber | B2 | ljubimec | mīlētājs |
| J419042 | das Ego | B2 | ego | ego |
| J398231 | die Bestie | B2 | komplet | zvērs |
| J327585 | klauen | B2 | ukrasti | zagt |
| J184262 | die Invasion | B2 | invazija | iebrukums |
| J475750 | der Krach | B2 | hrup | troksnis |
| J876138 | scannen | B2 | skenirati | skenēt |
| J138764 | der Look | B2 | videz | izskats |
| J862084 | verstorben | B2 | pokojni | miris |
| J988608 | West | B2 | zahod | rietumi |
| J779067 | weltweit | B2 | po vsem svetu | pasaulē |
| J985176 | pinkeln | B2 | lulati | čurāt |
| J610813 | anvertrauen | B2 | zaupati | uzticēt |
| J583640 | kichern | B2 | hihitati se | ķiķināt |
| J441823 | kooperieren | B2 | sodelovati | sadarboties |
| J227745 | kreischen | B2 | vreščati | spiegt |
| J501274 | die Magd | B2 | dekla | kalpone |
| J780670 | der Produzent | B2 | producent | producents |
| J888165 | der Roboter | B2 | robot | robots |
| J644935 | die Fee | B2 | vila | feja |
| J167344 | der Nachtisch | B2 | sladica | deserts |
| J323230 | die Halluzination | B2 | halucinacija | halucinācija |
| J197675 | hegen | B2 | gojiti | lolot |
| J696138 | simpel | B2 | preprost | vienkāršs |
| J988147 | rauskriegen | B2 | ugotoviti | izdibināt |
| J152463 | der Kommunist | B2 | komunist | komunists |
| J570578 | mittlerweile | B2 | medtem | pa to laiku |
| J942969 | der Hit | B2 | uspešnica | hits |
| J607908 | involvieren | B2 | vplesti | iesaistīt |
| J390638 | krachen | B2 | treskati | brīkšķēt |
| J777545 | medizinisch | B2 | medicinski | medicīnisks |
| J774276 | flehen | B2 | rotiti | lūgties |
| J557721 | vorbeikommen | B2 | oglasiti se | iegriezties |
| J932768 | dramatisch | B2 | dramatičen | dramatisks |
| J400658 | der Terrorist | B2 | terorist | terorists |
| J561213 | die Zivilisation | B2 | preiskati | civilizācija |
| J669638 | kommunizieren | B2 | komunicirati | sazināties |
| J265156 | rauskriegen | B2 | merek | izdibināt |
| J686085 | wissenschaftlich | B2 | znanstven | zinātnisks |
| J527462 | der Marsch | B2 | pohod | maršs |
| J759992 | flirten | B2 | spogledovati se | flirtēt |
| J983306 | doof | B2 | neumen | stulbs |
| J572408 | irisch | B2 | irski | īru |
| J674402 | die Zauberei | B2 | čarovništvo | burvestība |
| J846228 | quitt | B2 | kvit | kvit |
| J481706 | amerikanisch | B2 | ameriški | amerikāņu |
| J848270 | die Staffel | B2 | sezona | sezona (seriāla) |
| J551566 | die Perspektive | B2 | perspektiva | perspektīva |
| J137944 | die Sicht | B2 | vidljivost | redzamība |
| J945667 | erstmal | B2 | najprej | vispirms |
| J456617 | der Hintern | B2 | zadnjica | dibens |
| J501377 | diesmal | B2 | tokrat | šoreiz |
| J722309 | sehnen | B2 | hrepeneti | ilgoties |
| J772417 | ernennen | B2 | imenovati | iecelt |
| J131681 | wegschicken | B2 | poslati stran | aizsūtīt prom |
| J910761 | apropos | B2 | mimogrede • starp citu | starp citu |
| J166602 | apropos | B2 | mimogrede | starp citu |
| J199452 | rausgehen | B2 | iti ven | iziet ārā |
| J323215 | ruinieren | B2 | uničiti | sabojāt |
| J512080 | aua | B2 | av | ai |
| J345211 | ausbrechen | B2 | pobegniti | izbēgt |
| J753739 | quasi | B2 | tako rekoč | tā teikt |
| J678866 | das Casino | B2 | igralnica | kazino |
| J300028 | ermorden | B2 | umoriti | noslepkavot |
| J661910 | worauf | B2 | na kaj | uz ko |
| J229368 | umlegen | B2 | prestaviti | nolikt (citādi) |
| J551120 | das Mail | B2 | e-pošta | e-pasts |
| J705440 | das Schicksal | B2 | usoda | liktenis |
| J277484 | der Chinese | B2 | Kitajec | ķīnietis |
| J878753 | pennen | B2 | spati | gulēt (sarunvalodā) |
| J540203 | der Samurai | B2 | samuraj | samurajs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J537870 | die Mutti | B2 | mamica | mammīte |
| J752525 | die Unschuld | B2 | nedolžnost | nevainība |
| J253923 | der Ranger | B2 | gozdni čuvaj | mežsargs |
| J543730 | besorgt | B2 | zaskrbljen | norūpējies |
| J695103 | die Konzentration | B2 | zbranost | koncentrēšanās |
| J665129 | der Psychiater | B2 | psihiater | psihiatrs |
| J499624 | ausprobieren | B2 | preizkusiti | izmēģināt |
| J829041 | spirituell | B2 | duhoven | garīgs |
| J672961 | das Monster | B2 | pošast | briesmonis |
| J468441 | das Biest | B2 | zver | zvērs |
| J868139 | komplex | B2 | zapleten | komplekss |
| J637608 | rumlaufen | B2 | tavati naokoli | staigāt apkārt |
| J469270 | die Depression | B2 | depresija | depresija |
| J301556 | die Parade | B2 | parada | parāde |
| J552221 | rummachen | B2 | ljubkovati se | skūpstīties |
| J960552 | der Wal | B2 | kit | valis |
| J480742 | der Pool | B2 | bazen | baseins |
| J244626 | der Scherz | B2 | šala | joks |
| J531760 | der Herzinfarkt | B2 | srčni infarkt | infarkts |
| J209535 | der Diener | B2 | služabnik | kalps |
| J302302 | der Kaiser | B2 | car | ķeizars |
| J419073 | kontaktieren | B2 | stopiti v stik | sazināties |
| J994484 | der/das Radar | B2 | radar | radars |
| J702836 | ahnen | B2 | slutiti | nojaust |
| J173585 | die Logik | B2 | logika | loģika |
| J212389 | nirgendwohin | B2 | nikamor | nekur |
| J479137 | infrage | B2 | v poštev | apšaubāms |
| J342374 | der Generator | B2 | generator | ģenerators |
| J322444 | reinziehen | B2 | povleči noter | ievilkt |
| J986087 | abhauen | B2 | pobegniti | aizlaisties |
| J554285 | der Senator | B2 | senator | senators |
| J777228 | rausholen | B2 | izvleči | izvilkt ārā |
| J908660 | die Suche | B2 | iskanje | meklēšana |
| J939496 | tragisch | B2 | tragičen | traģisks |
| J432548 | ansonsten | B2 | sicer | citādi |
| J562784 | zuschlagen | B2 | udariti | iesist |
| J595412 | fesseln | B2 | zvezati | sasiet |
| J420373 | der Gestank | B2 | smrad | smirdoņa |
| J688337 | die Bestie | B2 | zver | zvērs |
| J187329 | die Folter | B2 | mučenje | spīdzināšana |
| J509416 | klappern | B2 | ropotati | klabēt |
| J661769 | der Master | B2 | magisterij | maģistra grāds |
| J711190 | drunter | B2 | spodaj | apakšā |
| J570071 | mitbekommen | B2 | opaziti | uztvert |
| J445300 | wobei | B2 | pri čemer | pie kam |
| J678369 | griechisch | B2 | grški | grieķu |
| J132437 | die Kutsche | B2 | kočija | kariete |
| J904863 | der Nachtisch | B2 | napadalec | deserts |
| J607993 | stellvertretend | B2 | namestniški | vietnieka |
| J560690 | nachsehen | B2 | pogledati | pārbaudīt |
| J669257 | italienisch | B2 | italijanski | itāļu |
| J902736 | zueinander | B2 | drug do drugega | vienam pret otru |
| J838130 | christlich | B2 | krščanski | kristīgs |
| J555384 | pur | B2 | čist | tīrs |
| J649189 | der/das Kilo | B2 | kilogram | kilograms |
| J441858 | heutzutage | B2 | obrezati | mūsdienās |
| J513884 | hierbleiben | B2 | ostati tukaj | palikt šeit |
| J380251 | auffinden | B2 | najti | atrast |
| J374870 | das Visier | B2 | merek | tēmeklis |
| J210780 | keineswegs | B2 | nikakor • nekādā ziņā | nekādā ziņā |
| J203399 | dran | B2 | na vrsti | klāt |
| J427476 | runter | B2 | dol | lejā |
| J192313 | psychisch | B2 | psihičen | psihisks |
| J387097 | einjagen | B2 | nagnati | iedvest (bailes) |
| J671622 | ablaufen | B2 | potekati | noritēt |
| J721513 | der Komplize | B2 | sokrivec | līdzdalībnieks |
| J537893 | das Dinner | B2 | večerja | vakariņas |
| J250578 | die Kombination | B2 | kombinacija | kombinācija |
| J402984 | professionell | B2 | profesionalen | profesionāls |
| J303073 | ihretwegen | B2 | zaradi nje | viņas dēļ |
| J587786 | die Zeremonie | B2 | obred | ceremonija |
| J586728 | infizieren | B2 | okužiti | inficēt |
| J482944 | misstrauisch | B2 | nepovjerljiv | neuzticīgs |
| J723929 | der Jet | B2 | reaktivno letalo | reaktīvā lidmašīna |
| J359361 | wegwerfen | B2 | zavreči | izmest |
| J111266 | vereinen | B2 | združiti | apvienot |
| J653009 | vorsprechen | B2 | iti na avdicijo | noklausīties (aktierim) |
| J125688 | der Dollar | B2 | dolar | dolārs |
| J920527 | der Priester | B2 | svećenik | priesteris |
| J898093 | fertigmachen | B2 | dokončati | pabeigt |
| J782705 | derzeit | B2 | trenutno | pašlaik |
| J992307 | der Bandit | B2 | razbojnik | bandīts |
| J338849 | vorbeischauen | B2 | skočiti mimo | ienākt ciemos |
| J824538 | schnallen | B2 | zastopiti | saprast (sarunvalodā) |
| J496869 | die Suite | B2 | apartma | luksusnumurs |
| J468397 | einzigartig | B2 | edinstven | unikāls |
| J654225 | ergehen | B2 | goditi se | klāties |
| J472220 | das Geschrei | B2 | vpitje | kliegšana |
| J837737 | bereithalten | B2 | imeti pripravljeno | turēt gatavībā |
| J310226 | das Tausend | B2 | tisoč | tūkstotis |
| J490835 | der Whisky | B2 | viski | viskijs |
| J161693 | das Argument | B2 | argument | arguments |
| J714206 | misstrauisch | B2 | nezaupljiv | neuzticīgs |
| J261966 | die Witwe | B2 | vdova | atraitne |
| J477043 | der Aufstand | B2 | upor | sacelšanās |
| J784944 | der Zauber | B2 | čarovnija | burvība |
| J196479 | nachkommen | B2 | priti za | nākt pakaļ |
| J881166 | der/das Safe | B2 | sef | seifs |
| J141028 | schwedisch | B2 | švedski | zviedru |
| J547662 | stundenlang | B2 | ure in ure | stundām ilgi |
| J368335 | der Psychopath | B2 | psihopat | psihopāts |
| J818925 | der Feigling | B2 | strahopetec | gļēvulis |
| J703513 | spendieren | B2 | častiti | izmaksāt |
| J208707 | der Komplize | B2 | sokrivec • līdzdalībnieks | līdzdalībnieks |
| J147114 | recherchieren | B2 | raziskovati | pētīt |
| J841455 | der Bock | B2 | kozel | āzis |
| J417238 | das Motel | B2 | motel | motelis |
| J738217 | hierbei | B2 | pri tem | pie tam |
| J369703 | der Brite | B2 | Britanec | brits |
| J837038 | wehren | B2 | braniti se | aizstāvēties |
| J659167 | verdecken | B2 | prekriti | aizsegt |
| J791595 | erstellen | B2 | izdelati | izveidot |
| J172304 | hinfahren | B2 | peljati se tja | aizbraukt turp |
| J124854 | zukommen | B2 | približevati se | tuvoties |
| J231187 | der Riese | B2 | velikan | milzis |
| J715347 | das Echo | B2 | odmev | atbalss |
| J897058 | einfangen | B2 | ujeti | noķert |
| J188028 | beschneiden | B2 | obrezati | apgriezt |
| J415271 | der Knabe | B2 | deček | zēns |
| J122798 | psychologisch | B2 | psihološki | psiholoģisks |
| J804225 | das Kompliment | B2 | poklon | kompliments |
| J498556 | die Dimension | B2 | razsežnost | dimensija |
| J211822 | ungern | B2 | nerad | negribīgi |
| J586084 | voreilig | B2 | prenagljen | pārsteidzīgs |
| J906228 | gigantisch | B2 | velikanski | gigantisks |
| J421040 | der Klient | B2 | stranka | klients |
| J873423 | der Zivilist | B2 | civilist | civiliedzīvotājs |
| J696939 | der Deal | B2 | dogovor | darījums |
| J960509 | die Mafia | B2 | mafija | mafija |
| J290724 | umbringen | B2 | ubiti | nogalināt |
| J422038 | der Schurke | B2 | lopov | nelietis |
| J444734 | absehen | B2 | predvideti | paredzēt |
| J645518 | enorm | B2 | ogromen | milzīgs |
| J522254 | der Priester | B2 | duhovnik | priesteris |
| J534127 | die Flagge | B2 | zastava | karogs |
| J885405 | antreten | B2 | nastopiti | stāties (amatā) |
| J514472 | aktivieren | B2 | aktivirati | aktivizēt |
| J342894 | der Knall | B2 | pok | blīkšķis |
| J573385 | die Medaille | B2 | medalja | medaļa |
| J954482 | der Therapeut | B2 | terapevt | terapeits |
| J114454 | der Karton | B2 | kartonska škatla | kartona kaste |
| J116813 | das Quartier | B2 | prenočišče | mītne |
| J558558 | wegtreten | B2 | razhod | atkāpties |
| J833855 | winzig | B2 | drobcen | sīks |
| J933286 | die Kompanie | B2 | četa | rota |
| J743073 | schwindlig | B2 | omotičen | reibonīgs |
| J273049 | woran | B2 | na kaj | pie kā |
| J944760 | bemerkenswert | B2 | izjemen | ievērojams |
| J303540 | sichergehen | B2 | prepričati se | pārliecināties |
| J216869 | der Franzose | B2 | Francoz | francūzis |
| J371975 | aufbewahren | B2 | hraniti | glabāt |
| J509346 | wozu | B2 | čemu | kam |
| J967823 | die Perle | B2 | nalagati | pērle |
| J803231 | der Anblick | B2 | pogled | skats |
| J715248 | die Sirene | B2 | sirena | sirēna |
| J814956 | der Trank | B2 | napoj | dzēriens |
| J671943 | vorerst | B2 | zaenkrat | pagaidām |
| J768093 | der Donut | B2 | krof | virtulis |
| J847967 | hoffnungslos | B2 | brezupen | bezcerīgs |
| J343499 | immerhin | B2 | vendarle | tomēr |
| J438295 | der Knecht | B2 | hlapec | kalps |
| J210818 | der Assistent | B2 | asistent | asistents |
| J989057 | weglaufen | B2 | Kitajec | aizbēgt |
| J827186 | weitergeben | B2 | posredovati | nodot tālāk |
| J892917 | offensichtlich | B2 | očitno | acīmredzami |
| J456731 | aufsuchen | B2 | obiskati | apmeklēt |
| J984275 | das Privileg | B2 | privilegij | privilēģija |
| J539123 | vormachen | B2 | pokazati | parādīt priekšā |
| J442589 | der Spion | B2 | vohun | spiegs |
| J326394 | der Japaner | B2 | Japonec | japānis |
| J825569 | das Gebiss | B2 | zobovje | zobi |
| J449984 | hingehen | B2 | iti tja | aiziet turp |
| J393181 | identisch | B2 | enak | identisks |
| J315248 | rammen | B2 | zabiti | ietriekties |
| J458497 | mies | B2 | zanič | slikts |
| J771865 | erstaunlich | B2 | osupljiv | pārsteidzošs |
| J882759 | der Kommandant | B2 | poveljnik | komandieris |
| J816086 | die Korrektur | B2 | popravek | labojums |
| J602288 | durchsuchen | B2 | preiskati | pārmeklēt |
| J732142 | das Motto | B2 | geslo • devīze | devīze |
| J700058 | riskant | B2 | tvegan | riskants |
| J719069 | die Schenke | B2 | krčma | krogs |
| J637306 | die Autopsie | B2 | obdukcija | autopsija |
| J839316 | die Ehrlichkeit | B2 | poštenost | godīgums |
| J849753 | verziehen | B2 | skremžiti | saviebt (seju) |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J429991 | die Zelle | B2 | celica | kamera |
| J741166 | ansetzen | B2 | določiti | noteikt (laiku) |
| J245340 | der Anhang | B2 | priloga | pielikums |
| J175986 | der/das Alien | B2 | vesoljec | citplanētietis |
| J704351 | erstatten | B2 | povrniti | atlīdzināt |
| J157612 | hinsetzen | B2 | usesti se | apsēsties |
| J845530 | engagieren | B2 | najeti | angažēt |
| J254125 | anfassen | B2 | dotakniti se | pieskarties |
| J814804 | die Story | B2 | zgodba | stāsts |
| J200164 | irgendwer | B2 | nekdo | kāds |
| J623766 | erschaffen | B2 | ustvariti | radīt |
| J681338 | bestens | B2 | odlično | vislabāk |
| J189641 | biologisch | B2 | biološki | bioloģisks |
| J651022 | die Substanz | B2 | snov | viela |
| J463531 | das Kokain | B2 | kokain | kokaīns |
| J778924 | englisch | B2 | angleški | angļu |
| J129512 | krass | B2 | hud | krass |
| J146788 | die Zivilisation | B2 | civilizacija | civilizācija |
| J477113 | durchgeknallt | B2 | trčen | sajucis |
| J231852 | der Hai | B2 | morski pes | haizivs |
| J219794 | hinterlassen | B2 | zapustiti | atstāt |
| J771900 | ausliefern | B2 | izročiti | izdot |
| J221735 | der Football | B2 | ameriški nogomet | amerikāņu futbols |
| J271143 | der Spinner | B2 | norec | trakulis |
| J597994 | der Abdruck | B2 | otisak | nospiedums |
| J812030 | der Kaiser | B2 | cesar | ķeizars |
| J166211 | zufolge | B2 | po | saskaņā ar |
| J329699 | der Status | B2 | status | statuss |
| J236492 | definieren | B2 | opredeliti | definēt |
| J528888 | der Knast | B2 | zapor | cietums |
| J819739 | hinweg | B2 | čez | pāri |
| J283346 | die Mission | B2 | misija | misija |
| J564018 | ausrauben | B2 | oropati | aplaupīt |
| J431726 | die Munition | B2 | strelivo | munīcija |
| J608959 | der Charme | B2 | šarm | šarms |
| J217189 | der Dolch | B2 | bodalo | duncis |
| J871347 | der Diamant | B2 | diamant | dimants |
| J591298 | geheimnisvoll | B2 | skrivnosten | noslēpumains |
| J422115 | der Abdruck | B2 | odtis | nospiedums |
| J663631 | ausdenken | B2 | izmisliti si | izdomāt |
| J710830 | auflegen | B2 | odložiti slušalko | nolikt klausuli |
| J881982 | womit | B2 | s čim | ar ko |
| J795530 | die Ranch | B2 | ranč | rančo |
| J709011 | mitspielen | B2 | sodelovati | spēlēt līdzi |
| J942515 | die Frequenz | B2 | frekvenca | frekvence |
| J756088 | vergraben | B2 | zakopati | aprakt |
| J601451 | der Euro | B2 | evro | eiro |
| J780800 | ausstehen | B2 | prenašati | ciest |
| J905404 | der Zentimeter | B2 | centimeter | centimetrs |
| J383212 | vertreiben | B2 | pregnati | padzīt |
| J380412 | staatlich | B2 | državen | valsts |
| J405821 | der/das Tattoo | B2 | tetovaža | tetovējums |
| J183662 | hurra | B2 | hura | urā |
| J403273 | pusten | B2 | pihati | pūst |
| J247659 | bluffen | B2 | blefirati | blefot |
| J252731 | zurecht | B2 | upravičeno | pareizi |
| J609032 | die Galaxie | B2 | galaksija | galaktika |
| J974638 | festnehmen | B2 | uhititi | aizturēt |
| J664755 | der Kommissar | B2 | komisar | komisārs |
| J313209 | keinerlei | B2 | nikakršen | nekāds |
| J983800 | der Trip | B2 | potovanje | brauciens |
| J981275 | der Wahnsinn | B2 | norost | neprāts |
| J699856 | der Teufel | B2 | hudič | velns |
| J229967 | der Henker | B2 | krvnik | bende |
| J601987 | aufwachsen | B2 | odraščati | uzaugt |
| J712981 | bunkern | B2 | kopičiti | uzkrāt |
| J954130 | betteln | B2 | beračiti | ubagot |
| J571879 | der Junior | B2 | mlajši | juniors |
| J189795 | der Clown | B2 | klovn | klauns |
| J850566 | der Kurier | B2 | pijan | kurjers |
| J925106 | homosexuell | B2 | homoseksualen | homoseksuāls |
| J164547 | hinlegen | B2 | položiti | nolikt |
| J852817 | der Prophet | B2 | prerok | pravietis |
| J703262 | exzellent | B2 | odličen | izcils |
| J627399 | anonym | B2 | anonimen | anonīms |
| J786385 | der Prinz | B2 | princ | princis |
| J159750 | beichten | B2 | spovedati se | izsūdzēt grēkus |
| J800361 | die Abreise | B2 | odhod | aizbraukšana |
| J701476 | der Fluch | B2 | prekletstvo | lāsts |
| J962321 | dahinter | B2 | za tem | aiz tā |
| J383107 | schmuggeln | B2 | tihotapiti | kontrabandēt |
| J682726 | nochmal | B2 | še enkrat | vēlreiz |
| J560322 | schubsen | B2 | suniti | pagrūst |
| J985277 | verloren | B2 | izgubljen | pazudis |
| J293789 | der Abschaum | B2 | izmeček | padibenes |
| J389522 | der Wolf | B2 | volk | vilks |
| J984622 | die Emotion | B2 | čustvo | emocija |
| J525099 | verdorben | B2 | pokvarjen | sabojāts |
| J794343 | das Finale | B2 | finale | fināls |
| J498625 | der Premierminister | B2 | predsednik vlade | premjerministrs |
| J510799 | der Tiger | B2 | tiger | tīģeris |
| J422891 | ohnehin | B2 | tako ali tako | tā kā tā |
| J493974 | der Tower | B2 | kontrolni stolp | vadības tornis |
| J853036 | programmieren | B2 | programirati | programmēt |
| J917047 | die Ausschau | B2 | vidljivost | raudzīšanās |
| J969775 | erstklassig | B2 | prvovrsten | pirmklasīgs |
| J714310 | das Exemplar | B2 | izvod | eksemplārs |
| J568449 | die Schublade | B2 | predal | atvilktne |
| J386887 | zehn | B2 | deset | desmit |
| J588369 | die Autopsie | B2 | obdukcija • autopsija | autopsija |
| J170137 | das Timing | B2 | časovna uskladitev | laika izvēle |
| J698353 | auftauchen | B2 | pojaviti se | parādīties |
| J706245 | auftreiben | B2 | stakniti | sadabūt |
| J341249 | das Autogramm | B2 | avtogram | autogrāfs |
| J189356 | der/das Shuttle | B2 | prevozni avtobus | maršruta transports |
| J211605 | die Wurzel | B2 | korenina | sakne |
| J984489 | der Schuft | B2 | baraba | nelietis |
| J110735 | heikel | B2 | kočljiv | delikāts |
| J838485 | antik | B2 | antičen | antīks |
| J471761 | ausrechnen | B2 | izračunati | aprēķināt |
| J328892 | die Meile | B2 | milja | jūdze |
| J842280 | anheuern | B2 | najeti | nolīgt |
| J516354 | die Chemikalie | B2 | kemikalija | ķīmiska viela |
| J883293 | einbauen | B2 | vgraditi | iebūvēt |
| J887967 | hiermit | B2 | s tem | ar šo |
| J540448 | die Strategie | B2 | strategija | stratēģija |
| J287881 | bewaffnen | B2 | oborožiti | apbruņot |
| J398068 | magisch | B2 | čaroben | maģisks |
| J566105 | der Baron | B2 | baron | barons |
| J355319 | die Uhrzeit | B2 | ura | pulksteņa laiks |
| J147975 | der Italiener | B2 | Italijan | itālis |
| J409018 | erstechen | B2 | zabosti | nodurt |
| J267120 | der Teenager | B2 | najstnik | pusaudzis |
| J199954 | die Perle | B2 | biser | pērle |
| J968525 | der Wurm | B2 | črv | tārps |
| J320732 | charmant | B2 | očarljiv | burvīgs |
| J111247 | ausflippen | B2 | ponoreti | zaudēt savaldību |
| J226646 | die Wanze | B2 | stenica | blakts |
| J223231 | das Pfund | B2 | funt | mārciņa |
| J819050 | der Alkoholiker | B2 | alkoholik | alkoholiķis |
| J179493 | die Dankbarkeit | B2 | hvaležnost • pateicība | pateicība |
| J805251 | bedauerlich | B2 | obžalovanja vreden | nožēlojams |
| J483456 | der/das Dschungel | B2 | džungla | džungļi |
| J816303 | durchstehen | B2 | prestati | izturēt |
| J728929 | lesbisch | B2 | lezbičen | lesbisks |
| J184128 | definitiv | B2 | dokončno | noteikti |
| J585457 | der Jude | B2 | Jud | ebrejs |
| J122122 | evakuieren | B2 | evakuirati | evakuēt |
| J610067 | das Koma | B2 | koma | koma |
| J932005 | katholisch | B2 | katoliški | katolisks |
| J387668 | der Jeep | B2 | džip | džips |
| J221739 | der Pfeil | B2 | puščica | bulta |
| J253483 | der Informant | B2 | obveščevalec | informators |
| J761150 | pervers | B2 | perverzen | perverss |
| J435035 | der Zwang | B2 | prisila | piespiešana |
| J324734 | wonach | B2 | po čem | pēc kā |
| J160799 | reinkommen | B2 | vstopiti | ienākt |
| J426966 | massiv | B2 | masiven | masīvs |
| J698390 | aufsetzen | B2 | natakniti | uzlikt |
| J682491 | der Kardinal | B2 | kardinal | kardināls |
| J327220 | sexuell | B2 | spolen | seksuāls |
| J157125 | der Vetter | B2 | bratić | brālēns |
| J922124 | verschonen | B2 | prizanesti | saudzēt |
| J378969 | leidenschaftlich | B2 | strasten | kaislīgs |
| J675888 | der Herrscher | B2 | vladar | valdnieks |
| J552506 | eklig | B2 | gnusen | pretīgs |
| J187739 | die Melodie | B2 | melodija | melodija |
| J354839 | die Predigt | B2 | pridiga | sprediķis |
| J244573 | der Admiral | B2 | admiral | admirālis |
| J645828 | der Schwachkopf | B2 | bebec | muļķis |
| J994461 | die Dankbarkeit | B2 | hvaležnost | pateicība |
| J334147 | hilfreich | B2 | koristen | noderīgs |
| J940547 | durchziehen | B2 | izpeljati | novest līdz galam |
| J158152 | ausnutzen | B2 | izkoristiti | izmantot |
| J400917 | vorfahren | B2 | pripeljati se | piebraukt |
| J504157 | weiterhin | B2 | še naprej | arī turpmāk |
| J616709 | fernhalten | B2 | držati stran | turēt pa gabalu |
| J103103 | der Sektor | B2 | sektor | sektors |
| J531020 | sicherlich | B2 | gotovo | noteikti |
| J384916 | hinrichten | B2 | usmrtiti | sodīt ar nāvi |
| J301710 | der Highway | B2 | avtocesta | šoseja |
| J468999 | rauslassen | B2 | spustiti ven | izlaist ārā |
| J763304 | keineswegs | B2 | nikakor | nekādā ziņā |
| J585168 | offenbaren | B2 | razkriti | atklāt |
| J690270 | verschaffen | B2 | priskrbeti | sagādāt |
| J804567 | fertigmachen | B2 | dovršiti | pabeigt |
| J129842 | reichlich | B2 | obilen • bagātīgs | bagātīgs |
| J674452 | wundervoll | B2 | čudovit | brīnišķīgs |
| J530106 | der Zugriff | B2 | pristup | piekļuve |
| J265770 | schnattern | B2 | klepetati | pļāpāt |
| J851713 | die Ausschau | B2 | ogledovanje | raudzīšanās |
| J121785 | der Coach | B2 | trener | treneris |
| J268811 | die Geisel | B2 | talec | ķīlnieks |
| J256427 | anderthalb | B2 | poldrugi | pusotra |
| J434066 | die Karre | B2 | kripa | vecs auto |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J599277 | anstatt | B2 | namesto | tā vietā |
| J116428 | der Gouverneur | B2 | guverner | gubernators |
| J959970 | verbannen | B2 | prognati | izraidīt |
| J663372 | loslegen | B2 | začeti | ķerties klāt |
| J307543 | die Wut | B2 | bes | niknums |
| J886838 | der Drink | B2 | pijača | dzēriens |
| J802735 | das Klo | B2 | stranišče | tualete |
| J216117 | unfassbar | B2 | neverjeten | neaptverams |
| J133739 | das Tagebuch | B2 | dnevnik | dienasgrāmata |
| J456287 | elektronisch | B2 | elektronski | elektronisks |
| J221239 | die Drohne | B2 | dron | drons |
| J945354 | das Zeug | B2 | stvari | lietas |
| J245495 | technisch | B2 | tehničen | tehnisks |
| J582611 | die Heirat | B2 | poroka | laulības |
| J932663 | die Crew | B2 | posadka | apkalpe |
| J486880 | wovon | B2 | od česa | no kā |
| J389895 | mexikanisch | B2 | mehiški | meksikāņu |
| J143263 | der Graf | B2 | grof • grāfs | grāfs |
| J234969 | zerrissen | B2 | raztrgan | saplēsts |
| J257634 | hierhin | B2 | sem | šurp |
| J123655 | flippen | B2 | vreči kovanec | uzsist (monētu) |
| J940859 | besagen | B2 | pomeniti | nozīmēt |
| J764379 | der Besitz | B2 | posest | īpašums |
| J540411 | irgend | B2 | kakšen | kaut |
| J494369 | lausig | B2 | zanič | nožēlojams |
| J580331 | der Eindringling | B2 | vsiljivec | iebrucējs |
| J242099 | der Flieger | B2 | letalo | lidmašīna |
| J953788 | klammern | B2 | oklepati se | pieķerties |
| J786037 | primitiv | B2 | primitiven | primitīvs |
| J751418 | der Graf | B2 | grof | grāfs |
| J300021 | der Kater | B2 | maček | runcis |
| J174671 | hinbringen | B2 | odnesti | aiznest |
| J184192 | die Einsamkeit | B2 | osamljenost | vientulība |
| J280949 | der Zaun | B2 | ograja | žogs |
| J418131 | heikel | B2 | škakljiv | delikāts |
| J985108 | vorwerfen | B2 | očitati | pārmest |
| J294735 | sacht | B2 | nežno | viegli |
| J696831 | anspannen | B2 | napeti | sasprindzināt |
| J516161 | benommen | B2 | omamljen | apdullis |
| J860603 | chinesisch | B2 | kitajski | ķīniešu |
| J637992 | inspirieren | B2 | navdihniti | iedvesmot |
| J660934 | reingehen | B2 | iti noter | ieiet iekšā |
| J241934 | der Flecken | B2 | madež | traips |
| J177974 | die Phase | B2 | faza | fāze |
| J588069 | die Ewigkeit | B2 | večnost | mūžība |
| J560042 | die Formel | B2 | formula | formula |
| J992367 | talentiert | B2 | nadarjen | talantīgs |
| J348933 | nervig | B2 | nadležen | kaitinošs |
| J873995 | die Version | B2 | različica | versija |
| J455787 | aufbringen | B2 | zbrati | sagādāt |
| J502819 | wiedergutmachen | B2 | popraviti | izlabot |
| J584310 | das Dynamit | B2 | dinamit | dinamīts |
| J950009 | verfehlen | B2 | zgrešiti | netrāpīt |
| J431300 | der Ausbruch | B2 | pobeg | izlaušanās |
| J248334 | selbe | B2 | isti | tas pats |
| J612523 | das Attentat | B2 | atentat | atentāts |
| J594185 | der Thron | B2 | prestol | tronis |
| J714096 | die Enge | B2 | utesnjenost | šaurība |
