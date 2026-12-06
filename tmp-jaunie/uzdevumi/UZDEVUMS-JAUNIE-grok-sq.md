# UZDEVUMS: albāņu (SQ) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/sq.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — ALBĀŅU (SQ).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta albāņu valoda (Drejtshkrimi 1973, FGJSSH): ë un ç obligāti. Darbības vārds — 1. personas vienskaitļa tagadne (shkoj, blej); īpašības vārds ar priekšēlementu (i bukur, e …). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J282830 | Finnland | A1 | Finlandë | Somija |
| J292176 | überweisen | A1 | transferoj | pārskaitīt |
| J147353 | der/die Erwachsene | A1 | i rritur | pieaugušais |
| J732335 | plus | A1 | ku | plus |
| J454498 | zahlen | A1 | paguaj | maksāt |
| J460245 | die Auskunft | A1 | informacion | uzziņa |
| J452316 | der Test | A1 | test | tests |
| J316465 | die Aussage | A1 | deklaratë • apgalvojums | apgalvojums |
| J474047 | hallo | A1 | përshëndetje | sveiki |
| J669720 | tschüss | A1 | mirupafshim | atā |
| J121060 | ankreuzen | A1 | shënoj me kryq | atzīmēt ar krustiņu |
| J916148 | der Finne | A1 | finlandez | soms |
| J746909 | abfliegen | A1 | nisem me avion | izlidot |
| J761459 | der Hausmann | A1 | burrë shtëpiak | mājsaimnieks |
| J773645 | mitkommen | A1 | vij bashkë | nākt līdzi |
| J189024 | das Doppelzimmer | A1 | dhomë dyshe | divvietīgs numurs |
| J834855 | wir | A1 | ne | mēs |
| J371644 | das Hobby | A1 | hobby | hobijs |
| J996273 | das Ausland | A1 | jashtë shtetit | ārzemes |
| J653320 | der Arbeitsplatz | A1 | vend pune | darbavieta |
| J200203 | aussehen | A1 | dukem | izskatīties |
| J208888 | der Verkäufer | A1 | shitës | pārdevējs |
| J282106 | ausmachen | A1 | fik | izslēgt |
| J856615 | die Zeitung | A1 | gazetë | avīze |
| J420062 | der Vermieter | A1 | qiradhënës | izīrētājs |
| J562914 | die Wohnung | A1 | banesë | dzīvoklis |
| J457158 | daneben | A1 | pranë | blakus |
| J511295 | einkaufen | A1 | bëj pazar | iepirkties |
| J361402 | das Wort | A1 | fjalë | vārds |
| J391940 | danke | A1 | faleminderit | paldies |
| J860420 | später | A1 | më vonë | vēlāk |
| J118797 | die Hausaufgabe | A1 | detyrë shtëpie | mājasdarbs |
| J999270 | die Woche | A1 | javë | nedēļa |
| J701997 | das Hobby | A1 | hobi | hobijs |
| J976427 | geschlossen | A1 | i mbyllur | slēgts |
| J335686 | mitbringen | A1 | sjell me vete | atnest līdzi |
| J223842 | das Apartment | A1 | apartament | apartaments |
| J689610 | das Praktikum | A1 | praktikë | prakse |
| J340488 | die Ansage | A1 | njoftim | paziņojums |
| J752325 | man | A1 | njeriu | (vispārīgs teikuma priekšmets) |
| J927098 | die Ehefrau | A1 | bashkëshorte | sieva |
| J370300 | die Oma | A1 | gjyshe | vecmāmiņa |
| J144003 | das Studium | A1 | studime | studijas |
| J505888 | die Praxis | A1 | klinikë | ārsta prakse |
| J575508 | der Familienname | A1 | mbiemër | uzvārds |
| J207432 | der Ausländer | A1 | i huaj | ārzemnieks |
| J984122 | plus | A1 | plus | plus |
| J335993 | das Geburtsjahr | A1 | viti i lindjes | dzimšanas gads |
| J630472 | der Ausflug | A1 | ekskursion | ekskursija |
| J208516 | die Aussage | A1 | deklaratë | apgalvojums |
| J465542 | wohin | A1 | ku | uz kurieni |
| J115354 | die Freizeit | A1 | kohë e lirë | brīvais laiks |
| J708152 | der Opa | A1 | gjysh | vectētiņš |
| J458310 | wohnen | A1 | banoj | dzīvot |
| J175632 | die Papiere | A1 | dokumente | dokumenti |
| J281809 | der/die Deutsche | A1 | gjerman | vācietis |
| J976082 | der Ehemann | A1 | bashkëshort | vīrs |
| J577255 | das Einzelzimmer | A1 | dhomë teke | vienvietīgs numurs |
| J546995 | die Finnin | A1 | finlandeze | soma |
| J377210 | die Durchsage | A1 | njoftim me altoparlant | paziņojums pa skaļruni |
| J508998 | kriegen | A1 | marr | dabūt |
| J929902 | Mexiko | A1 | Meksikë | Meksika |
| J134043 | woher | A1 | nga | no kurienes |
| J357120 | der Ausgang | A1 | dalje | izeja |
| J342309 | geöffnet | A1 | i hapur | atvērts |
| J394196 | der Türke | A1 | turk | turks |
| J545818 | das Frühjahr | A1 | pranverë | pavasaris |
| J896792 | der Geburtsort | A1 | vendlindje | dzimšanas vieta |
| J229139 | der Mexikaner | A1 | meksikan | meksikānis |
| J630828 | das Baby | A1 | foshnjë | zīdainis |
| J404003 | circa | A1 | rreth | apmēram |
| J682171 | tschüss | A1 | përshëndetje | atā |
| J559615 | die Disco | A1 | disko | diskotēka |
| J870483 | minus | A1 | minus | mīnus |
| J340322 | duschen | A1 | bëj dush | iet dušā |
| J708062 | die Fahrkarte | A1 | biletë | braukšanas biļete |
| J777167 | das Fahrrad | A1 | biçikletë | velosipēds |
| J389214 | möchten | A1 | dëshiroj | vēlēties |
| J436678 | die Entschuldigung | A1 | ndjesë | atvainošanās |
| J899438 | buchstabieren | A1 | germëzoj | nosaukt pa burtiem |
| J961381 | ausfüllen | A1 | plotësoj | aizpildīt |
| J280956 | Deutschland | A1 | Gjermani | Vācija |
| J679784 | wunderbar | A1 | i mrekullueshëm | brīnišķīgs |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J985376 | leidtun | A2 | më vjen keq | būt žēl |
| J160235 | ausgeben | A2 | shpenzoj | tērēt |
| J117597 | das Wohnzimmer | A2 | dhomë ndenjjeje | dzīvojamā istaba |
| J946731 | die Wurst | A2 | suxhuk | desa |
| J647460 | preiswert | A2 | i lirë | izdevīgs |
| J649946 | der Österreicher | A2 | austriak | austrietis |
| J300252 | der Workshop | A2 | punëtori | darbnīca |
| J942013 | die Nudel | A2 | makarona | nūdele |
| J505578 | der Zettel | A2 | copë letre | zīmīte |
| J966304 | der Name | A2 | emër | vārds (personas) |
| J386299 | dienstags | A2 | çdo të martë | otrdienās |
| J633490 | die Grippe | A2 | grip | gripa |
| J421128 | die Suppe | A2 | supë | zupa |
| J167131 | das Konzert | A2 | koncert | koncerts |
| J146978 | wünschen | A2 | uroj | vēlēt |
| J992694 | fotografieren | A2 | fotografoj | fotografēt |
| J242682 | das Konzert | A2 | concerto | koncerts |
| J680786 | vorn | A2 | përpara | priekšā |
| J789457 | die Verspätung | A2 | vonesë | kavēšanās |
| J822742 | sonntags | A2 | çdo të diel | svētdienās |
| J289441 | die Ermäßigung | A2 | zbritje | atlaide |
| J733589 | die Geldbörse | A2 | portofol | maks |
| J172396 | komisch | A2 | i çuditshëm | dīvains |
| J479623 | der Babysitter | A2 | dado | aukle |
| J327539 | das Team | A2 | ekip | komanda |
| J800579 | die Fundsachen | A2 | sende të gjetura | atrastās mantas |
| J964460 | der Wunsch | A2 | dëshirë | vēlēšanās |
| J175963 | österreichisch | A2 | austriak | austriešu |
| J665425 | der Luxemburger | A2 | luksemburgas | luksemburgietis |
| J937987 | online | A2 | në internet | tiešsaistē |
| J618539 | das Taschengeld | A2 | para xhepi | kabatas nauda |
| J762574 | Luxemburg | A2 | Luksemburg | Luksemburga |
| J102128 | witzig | A2 | qesharak | asprātīgs |
| J620680 | die Süßigkeiten | A2 | ëmbëlsira | saldumi |
| J664692 | der Hamburger | A2 | hamburger | hamburgers |
| J307884 | blöd | A2 | budalla | stulbs |
| J679114 | der/das Link | A2 | lidhje | saite |
| J121305 | romantisch | A2 | romantik | romantisks |
| J452578 | die Ausbildung | A2 | formim profesional | izglītība |
| J364801 | der Star | A2 | yll | zvaigzne |
| J870598 | raus | A2 | jashtë | ārā |
| J277098 | das Produkt | A2 | produkt | produkts |
| J845239 | das Quiz | A2 | kuiz | viktorīna |
| J362721 | stressig | A2 | stresues | saspringts |
| J370238 | das Zentrum | A2 | qendër | centrs |
| J640733 | der Fahrplan | A2 | orar | kustības saraksts |
| J707289 | das Radio | A2 | radio | radio |
| J369896 | beantworten | A2 | u përgjigjem | atbildēt |
| J205085 | typisch | A2 | tipik | tipisks |
| J492842 | Europa | A2 | Evropë | Eiropa |
| J421914 | der Mechaniker | A2 | mekanik | mehāniķis |
| J884604 | das Zentrum | A2 | qendër • centrs | centrs |
| J915294 | das Stockwerk | A2 | kat | stāvs |
| J227010 | der Arbeitstag | A2 | ditë pune | darbdiena |
| J858961 | die Ahnung | A2 | ide | nojauta |
| J677026 | das Rezept | A2 | recetë | recepte |
| J121577 | der Auszubildender | A2 | nxënës praktikant | māceklis |
| J163636 | ausgehen | A2 | dal | iziet (izklaidēties) |
| J472398 | das Tablet | A2 | tablet | planšetdators |
| J440741 | ausruhen | A2 | pushoj | atpūsties |
| J183174 | renovieren | A2 | rinovoj | remontēt |
| J960567 | die Reinigung | A2 | pastrim kimik | ķīmiskā tīrītava |
| J512663 | das Zelt | A2 | tendë | telts |
| J560109 | das Festival | A2 | festival | festivāls |
| J163813 | der Witz | A2 | shaka | joks |
| J386425 | sympathisch | A2 | simpatik | simpātisks |
| J735395 | buchen | A2 | rezervoj | rezervēt |
| J624236 | der Krimi | A2 | roman policor | detektīvfilma |
| J400839 | nächste | A2 | i ardhshëm | nākamais |
| J255300 | beenden | A2 | çdo të enjte | pabeigt |
| J488950 | viermal | A2 | katër herë | četras reizes |
| J761280 | mittwochs | A2 | çdo të mërkurë | trešdienās |
| J866147 | beenden | A2 | përfundoj | pabeigt |
| J382588 | der Sportplatz | A2 | fushë sportive | sporta laukums |
| J321808 | der Angestellter | A2 | punonjës | darbinieks |
| J692742 | der Ehepartner | A2 | bashkëshort | laulātais draugs |
| J977763 | der Rundgang | A2 | shëtitje | apskates gājiens |
| J574810 | vorher | A2 | më parë | iepriekš |
| J321329 | der Motorroller | A2 | motoçikletë e vogël | motorollers |
| J147977 | die Ampel | A2 | semafor | luksofors |
| J242200 | diskutieren | A2 | diskutoj | diskutēt |
| J557512 | der Krankenpfleger | A2 | infermier | medbrālis |
| J493487 | der Tipp | A2 | këshillë | padoms |
| J591975 | donnerstags | A2 | il giovedì | ceturtdienās |
| J531516 | der Club | A2 | klub | klubs |
| J887581 | der Umzug | A2 | shpërngulje | pārcelšanās |
| J266290 | fantastisch | A2 | fantastik | fantastisks |
| J945880 | die Baustelle | A2 | kantier | būvlaukums |
| J871045 | nebenan | A2 | ngjitur | blakus |
| J876723 | die Kenntnisse | A2 | njohuri | zināšanas |
| J753387 | kontrollieren | A2 | kontrolloj | pārbaudīt |
| J602541 | schweizerisch | A2 | zviceran | šveiciešu |
| J160985 | donnerstags | A2 | çdo të enjte | ceturtdienās |
| J314750 | super | A2 | super | lielisks |
| J376127 | das Schlafzimmer | A2 | dhomë gjumi | guļamistaba |
| J767387 | der Stadtplan | A2 | hartë e qytetit | pilsētas plāns |
| J320053 | basteln | A2 | bëj punë dore | meistarot |
| J991140 | der Zahn | A2 | dhëmb | zobs |
| J871212 | hoffentlich | A2 | shpresoj | cerams |
| J911223 | der Supermarkt | A2 | supermarket | lielveikals |
| J666924 | surfen | A2 | shfletoj | sērfot |
| J404220 | hoffentlich | A2 | speriamo | cerams |
| J642336 | luxemburgisch | A2 | luksemburgas | luksemburgiešu |
| J228610 | Österreich | A2 | Austri | Austrija |
| J686600 | der/das Laptop | A2 | laptop | klēpjdators |
| J405816 | das Produkt | A2 | produkt • produkts | produkts |
| J526398 | samstags | A2 | çdo të shtunë | sestdienās |
| J539503 | sportlich | A2 | sportiv | sportisks |
| J269338 | zeigen | A2 | tregoj | rādīt |
| J528056 | planen | A2 | planifikoj | plānot |
| J247079 | wenigstens | A2 | të paktën | vismaz |
| J710078 | auspacken | A2 | shpaketoj | izsaiņot |
| J420598 | die Zeitschrift | A2 | revistë | žurnāls |
| J714666 | chatten | A2 | bisedoj online | čatot |
| J291598 | freitags | A2 | çdo të premte | piektdienās |
| J639420 | der Handwerker | A2 | zejtar | amatnieks |
| J644291 | die Zahl | A2 | numër | skaitlis |
| J586544 | der Winter | A2 | dimër | ziema |
| J940911 | außer | A2 | përveç | izņemot |
| J453950 | die Wolke | A2 | re | mākonis |
| J474040 | aufregend | A2 | emocionues | aizraujošs |
| J848558 | der Fotoapparat | A2 | aparat fotografik | fotoaparāts |
| J599462 | der Schweizer | A2 | zviceran | šveicietis |
| J936664 | wirklich | A2 | vërtet | tiešām |
| J135609 | die Gabel | A2 | pirun | dakša |
| J375457 | als | A2 | si | kā |
| J593098 | montags | A2 | çdo të hënë | pirmdienās |
| J890547 | der/das Blog | A2 | blog | blogs |
| J945862 | der Techniker | A2 | teknik | tehniķis |
| J629175 | der Polizist | A2 | polic | policists |
| J784791 | das Projekt | A2 | projekt | projekts |
| J954506 | das Poster | A2 | poster | plakāts |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J102067 | twittern | B1 | postoj në Twitter | tvītot |
| J114132 | soviel | B1 | me sa | cik |
| J634169 | neulich | B1 | së fundmi | nesen |
| J313591 | verschmutzen | B1 | ndot | piesārņot |
| J241188 | der Ausdruck | B1 | shprehje | izteiciens |
| J282873 | spüren | B1 | ndiej | sajust |
| J120380 | der/die Studierende | B1 | student | students |
| J161912 | worum | B1 | për çfarë | par ko |
| J335029 | realistisch | B1 | realist | reālistisks |
| J894338 | die Mülltonne | B1 | kontejner plehrash | atkritumu konteiners |
| J485932 | die Arbeitsstelle | B1 | vend pune | darbavieta |
| J809688 | hinterher | B1 | pastaj | pēc tam |
| J762810 | gucken | B1 | shikoj | skatīties |
| J112070 | jederzeit | B1 | në çdo kohë | jebkurā laikā |
| J665326 | die Besprechung | B1 | mbledhje | apspriede |
| J360616 | der Faktor | B1 | faktor | faktors |
| J363875 | die Ausfahrt | B1 | dalje | izbrauktuve |
| J592552 | das Erlebnis | B1 | përjetim | piedzīvojums |
| J394405 | das Modul | B1 | modul | modulis |
| J128642 | die Zweitsprache | B1 | gjuhë e dytë | otrā valoda |
| J481899 | der Killer | B1 | vrasës | slepkava |
| J291123 | zerstören | B1 | shkatërroj | iznīcināt |
| J111166 | die Tastatur | B1 | tastierë | tastatūra |
| J797579 | hinweisen | B1 | vë në dukje | norādīt |
| J288163 | gleichfalls | B1 | gjithashtu | tāpat arī jums |
| J778611 | das Taschentuch | B1 | shami | kabatlakats |
| J165177 | der Unternehmer | B1 | sipërmarrës | uzņēmējs |
| J563763 | der Bundesrat | B1 | Këshilli Federal | Bundesrāts |
| J421108 | der Bundespräsident | B1 | president federal | federālais prezidents |
| J612154 | der Kontinent | B1 | kontinent | kontinents |
| J649276 | verliebt | B1 | i dashuruar | iemīlējies |
| J293906 | die Fantasie | B1 | vizatim | fantāzija |
| J567720 | die Zeugin | B1 | dëshmitare | lieciniece |
| J575351 | der Wirt | B1 | hanxhi | krodzinieks |
| J914561 | nützen | B1 | vlen | noderēt |
| J930405 | beruflich | B1 | profesional | profesionāls |
| J140226 | die Uniform | B1 | uniformë | uniforma |
| J385306 | der Kursleiter | B1 | drejtues kursi | kursa vadītājs |
| J378933 | ungewöhnlich | B1 | i pazakontë | neparasts |
| J402708 | regional | B1 | rajonal | reģionāls |
| J691051 | der/das Terminal | B1 | terminal | terminālis |
| J602784 | zuschauen | B1 | president federal | skatīties |
| J716204 | statistisch | B1 | statistikor | statistisks |
| J200550 | vorne | B1 | përpara | priekšā |
| J886892 | traditionell | B1 | tradicional | tradicionāls |
| J533771 | der Lerner | B1 | nxënës | apguvējs |
| J697819 | die Entlassung | B1 | pushim nga puna | atlaišana |
| J182931 | die Förderung | B1 | mbështetje | atbalsts |
| J696269 | vormittags | B1 | paradite | priekšpusdienā |
| J485263 | rechtlich | B1 | lidh | juridisks |
| J956715 | das Alphabet | B1 | alfabet | alfabēts |
| J725373 | die Zange | B1 | pinca | knaibles |
| J144155 | fällig | B1 | i pagueshëm | maksājams |
| J396746 | die Entscheidung | B1 | vendim | lēmums |
| J187983 | das Wörterbuch | B1 | fjalor | vārdnīca |
| J557320 | Medien | B1 | media | plašsaziņas līdzekļi |
| J579908 | lila | B1 | vjollcë | violets |
| J967323 | die Anwältin | B1 | avokate | advokāte |
| J705706 | okay | B1 | në rregull | labi |
| J312056 | ankündigen | B1 | njoftoj | paziņot |
| J970914 | aufschreiben | B1 | shënoj | pierakstīt |
| J706977 | der Einbrecher | B1 | hajdut | kramplauzis |
| J104688 | die Betriebsrätin | B1 | anëtare e këshillit të punonjësve | uzņēmuma padomes locekle |
| J959099 | okay | B1 | ofrues | labi |
| J409584 | der Bauernhof | B1 | fermë | lauku sēta |
| J358369 | strafbar | B1 | i dënueshëm | sodāms |
| J530413 | das Tennis | B1 | tenis | teniss |
| J639271 | einschließlich | B1 | përfshirë | ieskaitot |
| J619545 | der Architekt | B1 | arkitekt | arhitekts |
| J479488 | gewöhnt | B1 | i mësuar | pieradis |
| J167607 | digital | B1 | digjital | digitāls |
| J613756 | der Ukrainer | B1 | ukrainas | ukrainis |
| J955268 | der Mieter | B1 | qiramarrës | īrnieks |
| J966532 | die Couch | B1 | kosh plehrash | dīvāns |
| J911101 | die Mathe | B1 | matematikë | matemātika |
| J706599 | die Betreuung | B1 | kujdes | aprūpe |
| J955432 | die Kommunikation | B1 | komunikim | saziņa |
| J280479 | das Souvenir | B1 | suvenir | suvenīrs |
| J577368 | die Therapie | B1 | terapi | terapija |
| J215803 | feucht | B1 | i lagësht | mitrs |
| J700232 | die Recherche | B1 | hulumtim | izpēte |
| J473289 | der Hausmeister | B1 | portier | apsaimniekotājs |
| J849544 | der Sozialarbeiter | B1 | punonjës social | sociālais darbinieks |
| J362599 | befriedigend | B1 | i kënaqshëm | apmierinošs |
| J520879 | der Betreuer | B1 | kujdestar | aprūpētājs |
| J938272 | die Betriebsrätin | B1 | kohë e pjesshme | uzņēmuma padomes locekle |
| J423237 | der Steward | B1 | stjuard | stjuarts |
| J447111 | der Ingenieur | B1 | inxhinier | inženieris |
| J883881 | der Ukrainer | B1 | ucraino | ukrainis |
| J615687 | die Grafik | B1 | grafikë | grafika |
| J975469 | zukünftig | B1 | i ardhshëm | nākotnes |
| J689445 | das Buffet | B1 | bufe | bufete |
| J518720 | auseinander | B1 | veç e veç | šķirti |
| J695355 | die Vollzeit | B1 | kohë e plotë | pilna slodze |
| J261640 | zusagen | B1 | pranoj | piekrist |
| J602227 | der Akku | B1 | bateri | akumulators |
| J120522 | vorhaben | B1 | kam ndër mend | plānot |
| J866624 | zumindest | B1 | të paktën | vismaz |
| J780043 | die Personalien | B1 | të dhëna personale | personas dati |
| J203914 | genauso | B1 | njësoj | tieši tāpat |
| J158852 | das Steak | B1 | biftek | steiks |
| J582820 | sämtliche | B1 | të gjithë • visi | visi |
| J574015 | das Kraftfahrzeug | B1 | automjet | mehāniskais transportlīdzeklis |
| J382882 | theoretisch | B1 | teorik | teorētisks |
| J329458 | die Biologie | B1 | biologji | bioloģija |
| J563848 | rauf | B1 | lart | augšā |
| J499191 | das Forum | B1 | forum | forums |
| J159598 | betrunken | B1 | i dehur | piedzēries |
| J780421 | die Fantasie | B1 | fantazi | fantāzija |
| J297075 | vermissen | B1 | më mungon | ilgoties |
| J226544 | überprüfen | B1 | kontrolloj | pārbaudīt |
| J378637 | der Antwortbogen | B1 | fletë përgjigjesh | atbilžu lapa |
| J242213 | der Bikini | B1 | bikini | bikini |
| J478310 | maximal | B1 | maksimalisht | maksimāli |
| J469262 | mailen | B1 | dërgoj email | sūtīt e-pastu |
| J113807 | unterschiedlich | B1 | i ndryshëm | atšķirīgs |
| J581135 | die Vermietung | B1 | dhënie me qira | izīrēšana |
| J420531 | worüber | B1 | për çfarë | par ko |
| J822924 | national | B1 | kombëtar | nacionāls |
| J987695 | das Abonnement | B1 | abonim | abonements |
| J650927 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J453092 | das Dessert | B1 | ëmbëlsirë | deserts |
| J575789 | die Akademie | B1 | akademi | akadēmija |
| J148147 | die Überstunde | B1 | orë shtesë | virsstunda |
| J238062 | die Bestätigung | B1 | shtesë | apstiprinājums |
| J312235 | der Moderator | B1 | prezantues | vadītājs (raidījuma) |
| J753928 | zusätzlich | B1 | shtesë | papildu |
| J269606 | die Trennung | B1 | ndarje | šķiršanās |
| J839590 | zelten | B1 | bëj kamping | dzīvot teltī |
| J566437 | die Zustimmung | B1 | pëlqim | piekrišana |
| J265537 | der Bundeskanzler | B1 | kancelar federal | federālais kanclers |
| J285979 | Tierpark | B1 | kopsht zoologjik | zooloģiskais dārzs |
| J227810 | die Infektion | B1 | infeksion | infekcija |
| J328214 | die Unterhaltung | B1 | bisedë | saruna |
| J675281 | der Lift | B1 | ashensor | lifts |
| J251779 | die Fitness | B1 | fitnes | fitness |
| J320853 | ausländisch | B1 | i huaj | ārzemju |
| J533633 | die Software | B1 | softuer | programmatūra |
| J961356 | die Reservierung | B1 | rezervim | rezervācija |
| J182075 | das Müsli | B1 | musli | musli |
| J293085 | aufwachen | B1 | zgjohem | pamosties |
| J624505 | abwärts | B1 | poshtë | lejup |
| J591366 | die Unterstützung | B1 | mbështetje | atbalsts |
| J505778 | Ukraine | B1 | Ukrainë | Ukraina |
| J283150 | kopieren | B1 | kopjoj | kopēt |
| J506118 | der Elefant | B1 | elefant | zilonis |
| J654036 | die Zutaten | B1 | përbërës | sastāvdaļas |
| J794227 | die Unterlagen | B1 | dokumente | dokumenti |
| J135284 | kritisch | B1 | kritik | kritisks |
| J252888 | cool | B1 | i lezetshëm | forši |
| J284043 | das Studio | B1 | studio | studija |
| J486290 | die Sauce | B1 | salcë | mērce |
| J266156 | das Haustier | B1 | kafshë shtëpiake | mājdzīvnieks |
| J102224 | live | B1 | drejtpërdrejt | tiešraidē |
| J863015 | der Geldautomat | B1 | bankomat | bankomāts |
| J526808 | das Zeichen | B1 | shenjë | zīme |
| J448079 | der Schreck | B1 | tmerr | izbīlis |
| J770462 | die Aushilfe | B1 | punonjës i përkohshëm | palīgstrādnieks |
| J989241 | die Vermittlung | B1 | ndërmjetësim | starpniecība |
| J401781 | die Gitarre | B1 | kitarë | ģitāra |
| J805808 | das Girokonto | B1 | llogari rrjedhëse | norēķinu konts |
| J152771 | anschließen | B1 | lidh | pieslēgt |
| J218061 | der Tagesablauf | B1 | rutina ditore | dienas kārtība |
| J414187 | der Rabatt | B1 | zbritje | atlaide |
| J554992 | voneinander | B1 | nga njëri-tjetri | vienam no otra |
| J521010 | die Tradition | B1 | traditë | tradīcija |
| J330364 | die Wissenschaft | B1 | shkencë | zinātne |
| J946707 | die Ausnahme | B1 | përjashtim | izņēmums |
| J944951 | wirken | B1 | vepron | iedarboties |
| J532491 | die Begründung | B1 | arsyetim | pamatojums |
| J963427 | anzeigen | B1 | denoncoj | ziņot (policijai) |
| J803641 | zuschauen | B1 | shikoj | skatīties |
| J931362 | das Abonnement | B1 | vazhdimisht | abonements |
| J307234 | nirgendwo | B1 | askund | nekur |
| J464943 | die Wunde | B1 | plagë | brūce |
| J288736 | die Zahnbürste | B1 | furçë dhëmbësh | zobu birste |
| J832643 | die Übernachtung | B1 | fjetje | nakšņošana |
| J447361 | zugänglich | B1 | i arritshëm | pieejams |
| J714566 | der Profi | B1 | profesionist | profesionālis |
| J515174 | mittags | B1 | në mesditë | pusdienlaikā |
| J296551 | der/die Tote | B1 | i vdekur | mirušais |
| J753416 | pauschal | B1 | paushall • kopumā | kopumā |
| J506211 | das Lexikon | B1 | enciklopedi | enciklopēdija |
| J791672 | die Erhöhung | B1 | rritje | paaugstinājums |
| J856191 | viertens | B1 | së katërti | ceturtkārt |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J576286 | der Anspruch | B1 | e drejtë | prasība |
| J959865 | ukrainisch | B1 | ukrainas | ukraiņu |
| J842527 | Ostsee | B1 | pastë dhëmbësh | Baltijas jūra |
| J591974 | das Tram | B1 | tramvaj | tramvajs |
| J282046 | pauschal | B1 | paushall | kopumā |
| J439642 | Daten | B1 | të dhëna | dati |
| J562846 | zahlreich | B1 | i shumtë | daudzi |
| J203454 | zuordnen | B1 | përshtat | piekārtot |
| J531186 | der Minister | B1 | ministër | ministrs |
| J504075 | zählen | B1 | numëroj | skaitīt |
| J661317 | die Verabredung | B1 | takim | tikšanās |
| J910845 | jeweils | B1 | çdo herë | katrreiz |
| J545849 | die Methode | B1 | metodë | metode |
| J927707 | die Kneipe | B1 | pijetore | krogs |
| J944970 | der Friede | B1 | paqe | miers |
| J893724 | sodass | B1 | kështu që | tā ka |
| J240183 | die Bedienungsanleitung | B1 | udhëzime përdorimi | lietošanas instrukcija |
| J447593 | die Migration | B1 | migrim | migrācija |
| J849878 | der Kopierer | B1 | fotokopjues | kopētājs |
| J156885 | das Hühnchen | B1 | pulë | cālis |
| J443167 | anerkennen | B1 | njoh | atzīt |
| J657395 | die Klassenarbeit | B1 | provim me shkrim | kontroldarbs |
| J113866 | der Respekt | B1 | respekt | cieņa |
| J512372 | die Fortbildung | B1 | trajnim | kvalifikācijas celšana |
| J517140 | violett | B1 | vjollcë | violets |
| J869587 | die Reportage | B1 | reportazh | reportāža |
| J378878 | die Rufnummer | B1 | numër telefoni | tālruņa numurs |
| J830118 | chic | B1 | elegant | elegants |
| J599624 | die Diskothek | B1 | diskotekë | diskotēka |
| J402596 | die Türkei | B1 | Turqi | Turcija |
| J988264 | das Abo | B1 | abonim | abonements |
| J302088 | der Umweltschutz | B1 | mbrojtja e mjedisit | vides aizsardzība |
| J187682 | die Zahncreme | B1 | pastë dhëmbësh | zobu pasta |
| J689018 | passiv | B1 | pasiv | pasīvs |
| J375612 | das Golf | B1 | golf | golfs |
| J346722 | der Notruf | B1 | thirrje urgjente | ārkārtas izsaukums |
| J157502 | die Müllabfuhr | B1 | grumbullim i mbeturinave | atkritumu izvešana |
| J782622 | das Prost | B1 | gëzuar | prieka! |
| J275445 | das Mountainbike | B1 | biçikletë malore | kalnu velosipēds |
| J633353 | tagsüber | B1 | gjatë ditës | dienā |
| J491566 | die Mahnung | B1 | kujtesë pagese | atgādinājums (par parādu) |
| J257013 | der Verbrecher | B1 | kriminel | noziedznieks |
| J150609 | Reform | B1 | reformë | reforma |
| J691694 | sinnvoll | B1 | i arsyeshëm | jēgpilns |
| J553372 | der Umtausch | B1 | këmbim | apmaiņa |
| J474203 | abbiegen | B1 | kthehem • nogriezties | nogriezties |
| J258041 | der Pfleger | B1 | kujdestar | kopējs |
| J722628 | die Enttäuschung | B1 | zhgënjim | vilšanās |
| J629351 | anschnallen | B1 | vë rripin | piesprādzēties |
| J157906 | alternativ | B1 | alternativ | alternatīvs |
| J957124 | die Wiederholung | B1 | përsëritje | atkārtojums |
| J478555 | irgendwann | B1 | ndonjëherë | kādreiz |
| J911447 | öfter | B1 | më shpesh | biežāk |
| J441249 | salzig | B1 | i kripur | sāļš |
| J570865 | die Überzeugung | B1 | bindje | pārliecība |
| J792371 | ausreichen | B1 | mjafton | pietikt |
| J172143 | feucht | B1 | i lagësht • mitrs | mitrs |
| J862934 | das Jahrtausend | B1 | mijëvjeçar | gadu tūkstotis |
| J379302 | die Forschung | B1 | kërkim | pētniecība |
| J631509 | stilistisch | B1 | stilistik | stilistisks |
| J533018 | die Halbpension | B1 | gjysmë pension | pusiepansija |
| J424819 | korrigieren | B1 | korrigjoj | labot |
| J759888 | der Kunststoff | B1 | plastikë | plastmasa |
| J843013 | abmachen | B1 | bie dakord | vienoties |
| J798460 | wütend | B1 | furioso | nikns |
| J455604 | die Show | B1 | shfaqje | šovs |
| J163359 | der Pinguin | B1 | pinguin | pingvīns |
| J220566 | die Teilzeit | B1 | kohë e pjesshme | nepilna slodze |
| J956023 | der Laster | B1 | kamion | kravas automašīna |
| J897008 | abheben | B1 | tërheq | izņemt (naudu) |
| J860818 | die Kindertagesstätte | B1 | çerdhe | bērnudārzs |
| J612724 | der Anrufbeantworter | B1 | sekretari telefonike | automātiskais atbildētājs |
| J679431 | der Wissenschaftler | B1 | shkencëtar | zinātnieks |
| J461332 | der Übersetzer | B1 | përkthyes | tulkotājs |
| J141376 | die Metropole | B1 | metropol | metropole |
| J793956 | der Wohnsitz | B1 | vendbanim i përhershëm | dzīvesvieta (deklarētā) |
| J292268 | die Mittelschule | B1 | shkollë e mesme | vidusskola |
| J189995 | dauernd | B1 | vazhdimisht | nepārtraukti |
| J654045 | die Struktur | B1 | strukturë | struktūra |
| J962163 | der Praktikant | B1 | praktikant | praktikants |
| J775531 | der Transport | B1 | transport | transports |
| J121590 | zugehen | B1 | ndodh | notikt |
| J554441 | der Snack | B1 | meze | uzkoda |
| J993369 | die Badewanne | B1 | vaskë | vanna |
| J440077 | googeln | B1 | kërkoj në Google | meklēt Google |
| J630347 | das Hilfsmittel | B1 | mjet ndihmës | palīglīdzeklis |
| J207486 | wütend | B1 | i zemëruar | nikns |
| J781785 | unheimlich | B1 | i frikshëm | baismīgs |
| J539957 | geschieden | B1 | i divorcuar | šķīries |
| J527568 | voraussichtlich | B1 | me gjasë | paredzams |
| J699546 | der/das Plastik | B1 | plastikë | plastmasa |
| J775425 | die Plattform | B1 | platformë | platforma |
| J840781 | virtuell | B1 | virtual | virtuāls |
| J795392 | abbiegen | B1 | kthehem | nogriezties |
| J583871 | die Wirtschaft | B1 | ekonomi | saimniecība |
| J905788 | die Veranstaltung | B1 | aktivitet | pasākums |
| J336960 | inklusive | B1 | përfshirë | ieskaitot |
| J511038 | operieren | B1 | operoj | operēt |
| J377698 | taub | B1 | i shurdhër | kurls |
| J681825 | die Versichertenkarte | B1 | kartë sigurimi shëndetësor | apdrošināšanas karte |
| J508419 | zuständig | B1 | përgjegjës | atbildīgs |
| J271789 | die Theorie | B1 | teori | teorija |
| J966761 | präsentieren | B1 | prezantoj | prezentēt |
| J229793 | die Trennung | B1 | ndarje • šķiršanās | šķiršanās |
| J990683 | abwaschen | B1 | laj enët | mazgāt traukus |
| J937712 | der Song | B1 | këngë | dziesma |
| J182795 | googeln | B1 | i flas me ju | meklēt Google |
| J237071 | Schweiz | B1 | Zvicër | Šveice |
| J315548 | interkulturell | B1 | ndërkulturor | starpkultūru |
| J493393 | die Fachfrau | B1 | specialiste | speciāliste |
| J909251 | der Alltag | B1 | përditshmëri | ikdiena |
| J762531 | die Distanz | B1 | distancë | attālums |
| J294020 | die Lehrstelle | B1 | vend praktike | mācekļa vieta |
| J662593 | das Netzwerk | B1 | rrjet | tīkls |
| J574591 | ernsthaft | B1 | serioz | nopietns |
| J905241 | die Milliarde | B1 | miliard | miljards |
| J140747 | das Suchtmittel | B1 | substancë varësie | atkarību izraisoša viela |
| J956500 | spätestens | B1 | më së voni | vēlākais |
| J446917 | der Migrant | B1 | migrant | migrants |
| J193865 | der Abfalleimer | B1 | kosh plehrash | atkritumu tvertne |
| J711682 | farbig | B1 | shumëngjyrësh | krāsains |
| J214047 | die Präsentation | B1 | prezantim | prezentācija |
| J931811 | reduzieren | B1 | ul | samazināt |
| J687485 | schminken | B1 | grimohem | grimēties |
| J783266 | der Intensivkurs | B1 | kurs intensiv | intensīvais kurss |
| J470476 | die DVD | B1 | DVD | DVD |
| J643688 | die Wolle | B1 | lesh | vilna |
| J664208 | finanziell | B1 | financiar | finansiāls |
| J421027 | der Kloß | B1 | topth brumi | klimpa |
| J991126 | die Umfrage | B1 | sondazh | aptauja |
| J436167 | das Cola | B1 | kola | kola |
| J594167 | der Beleg | B1 | faturë | čeks |
| J530021 | der Manager | B1 | menaxher | menedžeris |
| J352391 | kaputtmachen | B1 | prish | salauzt |
| J746816 | Wunder | B1 | mrekulli | brīnums |
| J759181 | der Klick | B1 | klikim | klikšķis |
| J818349 | ausschließen | B1 | përjashtoj | izslēgt |
| J153046 | ausfallen | B1 | anulohet | nenotikt |
| J502915 | das Amt | B1 | zyrë | iestāde |
| J544053 | die Planung | B1 | planifikim | plānošana |
| J686561 | garantieren | B1 | garantoj | garantēt |
| J409845 | die Integration | B1 | integrim | integrācija |
| J948778 | das Kennzeichen | B1 | targë | numura zīme |
| J975013 | die Schulden | B1 | borxhe | parādi |
| J279262 | der Fachmann | B1 | specialist | speciālists |
| J952433 | das Trinkgeld | B1 | bakshish | dzeramnauda |
| J263325 | der Rechner | B1 | kompjuter | dators |
| J186879 | die Überraschung | B1 | surprizë | pārsteigums |
| J812295 | flexibel | B1 | fleksibël | elastīgs |
| J796566 | der Swimmingpool | B1 | pishinë | peldbaseins |
| J752850 | die Berufsschule | B1 | shkollë profesionale | arodskola |
| J505665 | hochladen | B1 | ngarkoj | augšupielādēt |
| J713554 | ausschließlich | B1 | ekskluzivisht | tikai |
| J127420 | absolut | B1 | absolutisht | absolūti |
| J384047 | theoretisch | B1 | teorik • teorētisks | teorētisks |
| J902069 | ausrichten | B1 | përcjell | nodot (ziņu) |
| J674411 | außen | B1 | jashtë | ārpusē |
| J236188 | die Statistik | B1 | statistikë | statistika |
| J571580 | der Anbieter | B1 | ofrues | pakalpojumu sniedzējs |
| J887603 | die Übersetzung | B1 | përkthim | tulkojums |
| J390236 | die Jugendherberge | B1 | bujtinë rinore | jauniešu viesnīca |
| J648654 | bloggen | B1 | shkruaj blog | rakstīt blogu |
| J997778 | das Waschmittel | B1 | detergjent | mazgāšanas līdzeklis |
| J541136 | die Fußgängerzone | B1 | zonë për këmbësorë | gājēju zona |
| J882374 | die Feuerwehr | B1 | zjarrfikës | ugunsdzēsēji |
| J509469 | rechtlich | B1 | ligjor | juridisks |
| J641864 | schick | B1 | elegant | elegants |
| J523897 | die Broschüre | B1 | broshurë | brošūra |
| J887786 | spazieren | B1 | shëtis | pastaigāties |
| J730856 | siezen | B1 | i flas me ju | uzrunāt ar „Sie” |
| J243781 | die Wirkung | B1 | efekt | iedarbība |
| J890631 | normalerweise | B1 | zakonisht | parasti |
| J282610 | die Qualifikation | B1 | qualifica | kvalifikācija |
| J378090 | umso | B1 | aq më tepër | jo |
| J906346 | die Reklame | B1 | reklamë | reklāma |
| J712608 | das Zertifikat | B1 | certifikatë | sertifikāts |
| J813149 | runterwerfen | B1 | hedh poshtë | nomest lejā |
| J201143 | die Realität | B1 | realitet | realitāte |
| J111461 | genehmigen | B1 | miratoj | atļaut |
| J979581 | vorhin | B1 | pak më parë | nupat |
| J122153 | das Verständnis | B1 | mirëkuptim | sapratne |
| J323428 | betreuen | B1 | kujdesem | aprūpēt |
| J976463 | die Terrasse | B1 | tarracë | terase |
| J880765 | ausreichend | B1 | i mjaftueshëm | pietiekams |
| J760947 | der Strafzettel | B1 | gjobë | soda kvīts |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J400126 | entsorgen | B1 | asgjësoj | utilizēt |
| J543668 | zurechtkommen | B1 | ia dal mbanë | tikt galā |
| J504959 | tanken | B1 | furnizohem me karburant | uzpildīt degvielu |
| J319023 | staubsaugen | B1 | fshij me fshesë elektrike | sūkt putekļus |
| J757118 | begeistert | B1 | i entuziazmuar | sajūsmināts |
| J267095 | der Trend | B1 | prirje | tendence |
| J953043 | die Couch | B1 | divan | dīvāns |
| J973779 | die Rückmeldung | B1 | reagim | atgriezeniskā saite |
| J664148 | abonnieren | B1 | abonohem | abonēt |
| J365287 | der Protest | B1 | protestë | protests |
| J304953 | der Knödel | B1 | topth brumi | klimpa |
| J219229 | der/die Kranke | B1 | i sëmurë | slimnieks |
| J805169 | die Zeichnung | B1 | vizatim | zīmējums |
| J821265 | der Einfall | B1 | ide | ideja |
| J960830 | fair | B1 | i drejtë | godīgs |
| J501114 | der Gehsteig | B1 | trotuar | ietve |
| J892102 | zentral | B1 | qendror | centrāls |
| J222183 | installieren | B1 | instaloj | instalēt |
| J662625 | wahnsinnig | B1 | i çmendur | traks |
| J370259 | hupen | B1 | i bie borisë | taurēt |
| J719963 | der Metzger | B1 | kasap | miesnieks |
| J574153 | ängstlich | B1 | frikacak | bailīgs |
| J722583 | wohl | B1 | ndoshta | laikam |
| J197438 | wiederholt | B1 | vazhdimisht | atkārtoti |
| J767869 | ausdrucken | B1 | printoj | izdrukāt |
| J372151 | sodass | B1 | qendër e qytetit | tā ka |
| J535213 | der Ketschup | B1 | keçap | kečups |
| J173331 | konservativ | B1 | konservator | konservatīvs |
| J457759 | vergnügt | B1 | i gëzuar | jautrs |
| J230810 | die Einzahlung | B1 | depozitë | iemaksa |
| J890040 | der Krankenwagen | B1 | ambulancë | ātrā palīdzība |
| J131851 | der Bürgermeister | B1 | kryetar bashkie | mērs |
| J190874 | die Qualifikation | B1 | kualifikim | kvalifikācija |
| J741029 | waagerecht | B1 | horizontal | horizontāls |
| J449480 | sämtliche | B1 | të gjithë | visi |
| J309358 | das Mineralwasser | B1 | ujë mineral | minerālūdens |
| J209179 | der Wohnsitz | B1 | vendbanim i përhershëm • dzīvesvieta | dzīvesvieta (deklarētā) |
| J229515 | einzahlen | B1 | depozitoj | iemaksāt |
| J903116 | die Technologie | B1 | teknologji | tehnoloģija |
| J322699 | die Überweisung | B1 | transfertë bankare | pārskaitījums |
| J263521 | die Fortsetzung | B1 | vazhdim | turpinājums |
| J526355 | der Wohnort | B1 | vendbanim | dzīvesvieta |
| J247956 | der Verlierer | B1 | humbës | zaudētājs |
| J770975 | das Mobiltelefon | B1 | telefon celular | mobilais tālrunis |
| J510438 | die Steckdose | B1 | prizë | kontaktligzda |
| J677328 | der Zeitpunkt | B1 | moment | brīdis |
| J879500 | anhaben | B1 | vesh | būt mugurā |
| J267527 | der Spot | B1 | spot reklamues | reklāmas klips |
| J572157 | tippen | B1 | shtyp | rakstīt (uz tastatūras) |
| J236561 | der Radfahrer | B1 | çiklist | velosipēdists |
| J905203 | der Tourismus | B1 | turizëm | tūrisms |
| J378797 | ansprechen | B1 | i drejtohem | uzrunāt |
| J324523 | minimal | B1 | minimal | minimāls |
| J978197 | das Verkehrszeichen | B1 | shenjë rrugore | ceļa zīme |
| J620485 | die City | B1 | qendër e qytetit | pilsētas centrs |
| J898176 | die Annonce | B1 | njoftim | sludinājums |
| J753730 | das Amt | B1 | zyrë • iestāde | iestāde |
| J198614 | erkältet | B1 | i ftohur | saaukstējies |
| J168332 | städtisch | B1 | qytetas | pilsētas |
| J229356 | speziell | B1 | i veçantë | īpašs |
| J244452 | die Forderung | B1 | kërkesë | prasība |
| J473774 | die Wanderung | B1 | ecje në natyrë | pārgājiens |
| J131311 | die Zahlung | B1 | pagesë | maksājums |
| J730699 | feststehen | B1 | është e sigurt | būt noteiktam |
| J470066 | selber | B1 | vetë | pats |
| J652483 | Ostsee | B1 | Deti Baltik | Baltijas jūra |
| J234446 | die Erholung | B1 | pushim | atpūta |
| J921057 | der Zeuge | B1 | dëshmitar | liecinieks |
| J997893 | die Konkurrenz | B1 | konkurrencë | konkurence |
| J867523 | der Hersteller | B1 | prodhues | ražotājs |
| J427223 | der Einbruch | B1 | vjedhje me thyerje | ielaušanās |
| J521727 | das Smartphone | B1 | telefon inteligjent | viedtālrunis |
| J170692 | konsumieren | B1 | konsumoj | patērēt |
| J257517 | die Ausgabe | B1 | botim | izdevums |
| J105035 | die Mobilität | B1 | lëvizshmëri | mobilitāte |
| J711549 | der Nationalfeiertag | B1 | festë kombëtare | valsts svētki |
| J852142 | beantragen | B1 | aplikoj | pieprasīt |
| J557378 | begrenzt | B1 | i kufizuar | ierobežots |
| J760584 | die Nachhilfe | B1 | mësim privat | privātstundas |
| J729846 | verpflegen | B1 | ushqej | ēdināt |
| J354729 | der Azubi | B1 | praktikant | māceklis |
| J758103 | das Golfspiel | B1 | lojë golfi | golfa spēle |
| J981882 | türkisch | B1 | turk | turku |
| J374197 | anschaffen | B1 | blej | iegādāties |
| J196562 | die Bestätigung | B1 | konfirmim | apstiprinājums |
| J874902 | die Zeile | B1 | rresht | rinda |
| J738886 | der Profisportler | B1 | sportist profesionist | profesionāls sportists |
| J683628 | dekorieren | B1 | zbukuroj | dekorēt |
| J207726 | das Sandwich | B1 | sanduiç | sviestmaize |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J302623 | anstarren | B2 | ngul sytë | blenzt |
| J996905 | die Suche | B2 | kërkim | meklēšana |
| J436857 | die Geisel | B2 | peng | ķīlnieks |
| J928130 | dramatisch | B2 | dramatik | dramatisks |
| J878884 | kooperieren | B2 | bashkëpunoj | sadarboties |
| J360004 | evakuieren | B2 | evakuoj | evakuēt |
| J181396 | das Tagebuch | B2 | ditar | dienasgrāmata |
| J618858 | aufdecken | B2 | zbuloj | atklāt |
| J157788 | besagen | B2 | do të thotë | nozīmēt |
| J919019 | der Reiz | B2 | tërheqje | pievilcība |
| J715490 | die Mutti | B2 | mami | mammīte |
| J577526 | quitt | B2 | jemi shesh | kvit |
| J414371 | das Tagebuch | B2 | ditar • dienasgrāmata | dienasgrāmata |
| J946192 | vorbeikommen | B2 | passare | iegriezties |
| J490018 | der Butler | B2 | shërbëtor | sulainis |
| J189060 | scannen | B2 | scansionare | skenēt |
| J265476 | weltweit | B2 | mbarëbotëror | pasaulē |
| J833257 | verleihen | B2 | jap hua | aizdot |
| J420138 | spendieren | B2 | qeras | izmaksāt |
| J973550 | der Gouverneur | B2 | guvernator | gubernators |
| J394774 | vorbeikommen | B2 | kaloj | iegriezties |
| J605677 | biologisch | B2 | biologjik | bioloģisks |
| J599680 | flirten | B2 | flirtoj | flirtēt |
| J865989 | herbringen | B2 | sjell këtu | atnest šurp |
| J720313 | der/das Dschungel | B2 | xhungël | džungļi |
| J323277 | der Pudel | B2 | barboncino | pūdelis |
| J245873 | der Ausbruch | B2 | arratisje | izlaušanās |
| J402726 | das Dinner | B2 | darkë | vakariņas |
| J417802 | der Yankee | B2 | janki | jenkijs |
| J321479 | kassieren | B2 | arkëtoj | iekasēt |
| J663379 | das Zeug | B2 | gjëra | lietas |
| J506437 | der Abschaum | B2 | llum | padibenes |
| J811479 | die Halluzination | B2 | halucinacion | halucinācija |
| J325939 | weswegen | B2 | pse | kāpēc |
| J926490 | das Angesicht | B2 | fytyrë | seja |
| J969656 | umbringen | B2 | vras | nogalināt |
| J797721 | futtern | B2 | ha me oreks | ēst (sarunvalodā) |
| J599934 | soweit | B2 | për sa | ciktāl |
| J198693 | die Predigt | B2 | predikim | sprediķis |
| J811990 | die Episode | B2 | episod | sērija |
| J741630 | das Meeting | B2 | takim | sanāksme |
| J192586 | mittlerweile | B2 | ndërkohë | pa to laiku |
| J935177 | offenbaren | B2 | zbuloj | atklāt |
| J673605 | der Hit | B2 | hit | hits |
| J395295 | aufteilen | B2 | ndaj | sadalīt |
| J176773 | die Staffel | B2 | berlinez | sezona (seriāla) |
| J973154 | unsichtbar | B2 | i padukshëm | neredzams |
| J780240 | wimmern | B2 | rënkoj | vaidēt |
| J110791 | der Schurke | B2 | horr | nelietis |
| J445268 | der Bursche | B2 | djalë | puisis |
| J896182 | der Kommunist | B2 | komunist | komunists |
| J398818 | dreckig | B2 | i ndyrë | netīrs |
| J256563 | hopp | B2 | hop | hop |
| J925683 | der Abdruck | B2 | gjurmë | nospiedums |
| J658080 | der Farmer | B2 | fermer | fermeris |
| J479900 | der Gestank | B2 | qelbësirë | smirdoņa |
| J442588 | der Kommandant | B2 | komandant | komandieris |
| J738962 | der Papa | B2 | babi | tētis |
| J837742 | der Prophet | B2 | profet | pravietis |
| J435141 | zueinander | B2 | me njëri-tjetrin | vienam pret otru |
| J751570 | schmuggeln | B2 | kontrabandoj | kontrabandēt |
| J126269 | der Franzose | B2 | francez | francūzis |
| J455938 | lausig | B2 | i keq | nožēlojams |
| J715748 | ausbrechen | B2 | arratisem | izbēgt |
| J167922 | die Mission | B2 | mision | misija |
| J229201 | hinkommen | B2 | arrij atje | nokļūt |
| J364483 | die Parade | B2 | paradë | parāde |
| J483005 | die Sicht | B2 | dukshmëri | redzamība |
| J870074 | der Pudel | B2 | qen pudel | pūdelis |
| J644010 | selbe | B2 | i njëjti | tas pats |
| J109666 | geheimnisvoll | B2 | misterioz | noslēpumains |
| J644602 | die Funktion | B2 | funksion | funkcija |
| J849176 | der Clown | B2 | kloun | klauns |
| J107260 | bewaffnen | B2 | armatos | apbruņot |
| J451618 | ducken | B2 | përkulem | pieliekties |
| J385401 | der Herrgott | B2 | Zot | Dievs Kungs |
| J329495 | hinfahren | B2 | shkoj atje | aizbraukt turp |
| J107678 | bedrohlich | B2 | kërcënues | draudīgs |
| J514093 | spanisch | B2 | spanjoll | spāņu |
| J560749 | hiervon | B2 | nga kjo | no šī |
| J982146 | die Mama | B2 | mama | mamma |
| J539615 | der Applaus | B2 | duartrokitje | aplausi |
| J126687 | der Therapeut | B2 | terapist | terapeits |
| J713948 | das Budget | B2 | buxhet | budžets |
| J954193 | irgend | B2 | ndonjë | kaut |
| J411291 | der Master | B2 | master | maģistra grāds |
| J627796 | der Angreifer | B2 | sulmues | uzbrucējs |
| J309419 | umlegen | B2 | zhvendos | nolikt (citādi) |
| J199149 | wollen | B2 | dua | gribēt |
| J474513 | amerikanisch | B2 | amerikan | amerikāņu |
| J335301 | der Cent | B2 | cent | cents |
| J209292 | erneut | B2 | përsëri | atkal |
| J245366 | ermorden | B2 | vras | noslepkavot |
| J441699 | das Pfund | B2 | paund | mārciņa |
| J676952 | durchsuchen | B2 | kontrolloj | pārmeklēt |
| J118853 | reinziehen | B2 | tërheq brenda | ievilkt |
| J157737 | psychisch | B2 | psikik | psihisks |
| J495518 | japanisch | B2 | japonez | japāņu |
| J601219 | quasi | B2 | pothuajse | tā teikt |
| J697007 | der Nachtisch | B2 | ëmbëlsirë | deserts |
| J380086 | ausrasten | B2 | shpërthej | zaudēt savaldību |
| J946771 | letztendlich | B2 | në fund të fundit | galu galā |
| J692952 | aua | B2 | oh | ai |
| J800324 | widerfahren | B2 | më ndodh | notikt (ar kādu) |
| J828710 | das Autogramm | B2 | autograf | autogrāfs |
| J751545 | einfangen | B2 | dramatik | noķert |
| J381875 | der Rebell | B2 | rebel • dumpinieks | dumpinieks |
| J413183 | bereithalten | B2 | mbaj gati | turēt gatavībā |
| J179805 | der Rebell | B2 | rebel | dumpinieks |
| J710168 | der Brite | B2 | britanik | brits |
| J615621 | psychologisch | B2 | psikologjik | psiholoģisks |
| J141201 | albern | B2 | i trashë | muļķīgs |
| J543465 | der Marsch | B2 | marshim | maršs |
| J820629 | bluffen | B2 | blofoj | blefot |
| J963264 | der Sensor | B2 | sensor | sensors |
| J190433 | piepen | B2 | bën bip | pīkstēt |
| J173288 | die Formel | B2 | formulë | formula |
| J390398 | erstklassig | B2 | i klasit të parë | pirmklasīgs |
| J194164 | irisch | B2 | irlandez | īru |
| J235995 | der Teenager | B2 | adoleshent | pusaudzis |
| J321386 | das Kompliment | B2 | kompliment | kompliments |
| J627306 | der Inspektor | B2 | inspektor | inspektors |
| J817411 | der Mandant | B2 | klient | klients (advokāta) |
| J992747 | das Attentat | B2 | atentat | atentāts |
| J500200 | loswerden | B2 | shpëtoj nga | tikt vaļā |
| J667913 | der Jeep | B2 | xhip | džips |
| J833341 | deaktivieren | B2 | çaktivizoj | deaktivizēt |
| J260403 | der Geier | B2 | shkabë | grifs |
| J781938 | der Baron | B2 | baron | barons |
| J667266 | die Zeremonie | B2 | ceremoni | ceremonija |
| J258823 | der Revolver | B2 | revole | revolveris |
| J985831 | dahinter | B2 | prapa | aiz tā |
| J588284 | adoptieren | B2 | birësoj | adoptēt |
| J290504 | der Fluch | B2 | mallkim | lāsts |
| J945024 | das Experiment | B2 | eksperiment | eksperiments |
| J532719 | misstrauisch | B2 | mosbesues | neuzticīgs |
| J351271 | hinbringen | B2 | çoj | aiznest |
| J315575 | wovor | B2 | nga çfarë | no kā |
| J248622 | hilfreich | B2 | i dobishëm | noderīgs |
| J112610 | homosexuell | B2 | homoseksual | homoseksuāls |
| J819471 | der Whisky | B2 | uiski | viskijs |
| J116223 | medizinisch | B2 | mjekësor | medicīnisks |
| J740175 | die Dimension | B2 | dimension | dimensija |
| J687729 | die Suite | B2 | suitë | luksusnumurs |
| J711527 | logisch | B2 | logjik | loģisks |
| J958277 | weggehen | B2 | largohem | aiziet |
| J580028 | die Ranch | B2 | fermë | rančo |
| J180438 | vorgehen | B2 | veproj | rīkoties |
| J661064 | zusammenbrechen | B2 | shembem | sabrukt |
| J439420 | liebevoll | B2 | i dashur | mīlošs |
| J494968 | die Korrektur | B2 | korrigjim | labojums |
| J468174 | benommen | B2 | i trullosur | apdullis |
| J572665 | eigenartig | B2 | i veçantë | savāds |
| J959445 | bestens | B2 | shkëlqyeshëm | vislabāk |
| J337058 | das Motto | B2 | moto | devīze |
| J285028 | verfluchen | B2 | mallkoj | nolādēt |
| J943720 | auffliegen | B2 | zbulohet | tikt atklātam |
| J127739 | widerstehen | B2 | rezistoj | pretoties |
| J729412 | aufbauen | B2 | ndërtoj | uzbūvēt |
| J155198 | der Tower | B2 | kullë kontrolli | vadības tornis |
| J642143 | vereinen | B2 | bashkoj | apvienot |
| J217246 | betreten | B2 | hyj në | ieiet |
| J236578 | der Abzug | B2 | zbritje | atvilkšana |
| J745271 | der Albtraum | B2 | makth | murgs |
| J930970 | enorm | B2 | i jashtëzakonshëm | milzīgs |
| J586719 | einjagen | B2 | shkaktoj | iedvest (bailes) |
| J917118 | abgefahren | B2 | i çmendur | traks (sarunvalodā) |
| J921324 | der Champion | B2 | kampion | čempions |
| J719232 | das Timing | B2 | koha e duhur | laika izvēle |
| J894794 | drauf | B2 | sipër | virsū |
| J517106 | vorsprechen | B2 | bëj audicion | noklausīties (aktierim) |
| J578712 | antreten | B2 | marr detyrën | stāties (amatā) |
| J198831 | der Priester | B2 | prift | priesteris |
| J979509 | die Bande | B2 | bandë | banda |
| J463056 | der Pfeil | B2 | shigjetë | bulta |
| J293153 | die Autopsie | B2 | autopsi | autopsija |
| J933632 | der Araber | B2 | arab | arābs |
| J330836 | das Anwesen | B2 | pronë | muiža |
| J454156 | der Kurier | B2 | korrier | kurjers |
| J850316 | der Psychopath | B2 | psikopat | psihopāts |
| J158829 | plagen | B2 | mundoj | mocīt |
| J111702 | auftauchen | B2 | shfaqem | parādīties |
| J979579 | der Raub | B2 | grabitje | laupīšana |
| J669956 | leidenschaftlich | B2 | i pasionuar | kaislīgs |
| J395220 | verwunden | B2 | plagos | ievainot |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J166055 | die Emotion | B2 | emocion | emocija |
| J516277 | der Thron | B2 | fron | tronis |
| J600431 | die Kutsche | B2 | karrocë | kariete |
| J989539 | der Standort | B2 | posizione | atrašanās vieta |
| J617860 | die Zelle | B2 | qeli | kamera |
| J232076 | himmlisch | B2 | qiellor | debešķīgs |
| J888826 | hurra | B2 | urra | urā |
| J977486 | anschreien | B2 | i bërtas | uzkliegt |
| J778453 | festnehmen | B2 | arrestoj | aizturēt |
| J144270 | sehnen | B2 | mallëngjehem | ilgoties |
| J580130 | ansetzen | B2 | fissare | noteikt (laiku) |
| J894680 | unfassbar | B2 | i pabesueshëm | neaptverams |
| J990086 | kontaktieren | B2 | kontaktoj | sazināties |
| J241643 | wegtreten | B2 | largohem | atkāpties |
| J701024 | magisch | B2 | magjik | maģisks |
| J505621 | rauslassen | B2 | lëshoj jashtë | izlaist ārā |
| J389806 | hinsetzen | B2 | ulem | apsēsties |
| J545139 | das Biest | B2 | bishë | zvērs |
| J533392 | wegkommen | B2 | largohem | tikt prom |
| J369074 | antun | B2 | i bëj | nodarīt |
| J199505 | eklig | B2 | i neveritshëm | pretīgs |
| J984298 | definieren | B2 | definire | definēt |
| J900958 | vorgeben | B2 | shtirem | izlikties |
| J275665 | anfahren | B2 | godas me makinë | uzbraukt |
| J854540 | der Psychiater | B2 | psikiatër | psihiatrs |
| J442390 | der Besitz | B2 | pronë | īpašums |
| J993050 | der Teufel | B2 | djall | velns |
| J190866 | die Auszeit | B2 | pushim | pārtraukums |
| J106570 | kooperieren | B2 | bashkëpunoj • sadarboties | sadarboties |
| J872062 | britisch | B2 | britanik | britu |
| J672814 | klappern | B2 | kërcëllin | klabēt |
| J712254 | entschieden | B2 | i vendosur | apņēmīgs |
| J253596 | wundervoll | B2 | i mrekullueshëm | brīnišķīgs |
| J311851 | der Krach | B2 | zhurmë | troksnis |
| J959569 | kommunizieren | B2 | komunikoj | sazināties |
| J752688 | die Zigarre | B2 | puro | cigārs |
| J248911 | mitfahren | B2 | udhëtoj bashkë | braukt līdzi |
| J467589 | nachkommen | B2 | vij pas | nākt pakaļ |
| J187789 | der Krieger | B2 | luftëtar | karotājs |
| J402778 | involvieren | B2 | përfshij | iesaistīt |
| J885028 | verhungern | B2 | vdes urie | nomirt badā |
| J140450 | der Zwang | B2 | detyrim | piespiešana |
| J632032 | basieren | B2 | bazohet | balstīties |
| J378084 | ergehen | B2 | i shkon | klāties |
| J935745 | auslassen | B2 | lë jashtë | izlaist |
| J430673 | das Ross | B2 | kalë | zirgs |
| J761510 | erstechen | B2 | pugnalare | nodurt |
| J286361 | der Boss | B2 | shef | boss |
| J640980 | reinlegen | B2 | mashtroj | piemānīt |
| J526195 | der Prinz | B2 | princ | princis |
| J650418 | auffinden | B2 | gjej | atrast |
| J486289 | rauskriegen | B2 | zbuloj | izdibināt |
| J733718 | einzigartig | B2 | unik | unikāls |
| J286277 | die Veranda | B2 | verandë | veranda |
| J820260 | beeindruckend | B2 | mbresëlënës | iespaidīgs |
| J798578 | auftreiben | B2 | gjej | sadabūt |
| J226983 | keineswegs | B2 | aspak | nekādā ziņā |
| J822971 | hingehen | B2 | shkoj atje | aiziet turp |
| J708016 | die Liga | B2 | ligë | līga |
| J156364 | pervers | B2 | i çoroditur | perverss |
| J552033 | worauf | B2 | mbi çfarë | uz ko |
| J973206 | zuliebe | B2 | për hir të | kāda labad |
| J934783 | das Motel | B2 | motel | motelis |
| J209061 | der Abgeordneter | B2 | deputet | deputāts |
| J580937 | das Medium | B2 | medium | medijs |
| J336463 | rauskommen | B2 | dal | iznākt ārā |
| J694596 | engagieren | B2 | angazhoj | angažēt |
| J547597 | der Kardinal | B2 | kardinal | kardināls |
| J638772 | ahnen | B2 | parandiej | nojaust |
| J315372 | die Story | B2 | histori | stāsts |
| J906602 | der Herzog | B2 | dukë | hercogs |
| J582332 | scannen | B2 | skanoj | skenēt |
| J908212 | der Wolf | B2 | ujk | vilks |
| J556140 | die Lektion | B2 | mësim | mācība |
| J778687 | der Donut | B2 | petull | virtulis |
| J313856 | segnen | B2 | bekoj | svētīt |
| J677330 | der Jet | B2 | avion reaktiv | reaktīvā lidmašīna |
| J916367 | womit | B2 | me çfarë | ar ko |
| J157073 | krass | B2 | i ashpër | krass |
| J160445 | ausrechnen | B2 | llogarit | aprēķināt |
| J284184 | die Strategie | B2 | strategji | stratēģija |
| J883942 | der Impuls | B2 | impuls | impulss |
| J734154 | hiermit | B2 | me këtë | ar šo |
| J854737 | der Sektor | B2 | settore | sektors |
| J355119 | der Deal | B2 | marrëveshje | darījums |
| J478740 | der Herrscher | B2 | sundimtar | valdnieks |
| J627042 | das Visier | B2 | shënjestër | tēmeklis |
| J186942 | der Reiz | B2 | mbaroj | pievilcība |
| J254802 | die Wende | B2 | kthesë | pagrieziens |
| J326244 | verloren | B2 | i humbur | pazudis |
| J595961 | antik | B2 | antik | antīks |
| J793433 | der Zauber | B2 | magji | burvība |
| J348032 | die Einsamkeit | B2 | vetmi | vientulība |
| J639000 | wegwerfen | B2 | hedh | izmest |
| J468798 | weitergehen | B2 | vazhdoj | iet tālāk |
| J383731 | das Finale | B2 | finale | fināls |
| J286905 | einbringen | B2 | sjell | ienest |
| J529662 | neidisch | B2 | ziliqar | skaudīgs |
| J148711 | der Verlass | B2 | besueshmëri | paļaušanās |
| J556599 | untergehen | B2 | fundoset | nogrimt |
| J846367 | bewirken | B2 | shkaktoj | panākt |
| J544481 | eiskalt | B2 | i akullt | ledusauksts |
| J542429 | der Berliner | B2 | berlinez | berlīnietis |
| J215219 | der Ranger | B2 | roje pyjore | mežsargs |
| J388497 | anstatt | B2 | në vend të | tā vietā |
| J757004 | die Perle | B2 | perlë | pērle |
| J394840 | schubsen | B2 | shtyj | pagrūst |
| J983657 | wobei | B2 | ndërsa | pie kam |
| J440671 | abwischen | B2 | fshij | noslaucīt |
| J774060 | der Teddy | B2 | arushë pelushi | rotaļu lācītis |
| J101886 | hierhin | B2 | këtu | šurp |
| J418623 | erstaunlich | B2 | befasues | pārsteidzošs |
| J267342 | ohnehin | B2 | gjithsesi | tā kā tā |
| J106553 | abschneiden | B2 | pres | nogriezt |
| J417933 | lutschen | B2 | thith | sūkāt |
| J387954 | die Klippe | B2 | shkëmb | klints |
| J877511 | kichern | B2 | qesh me vete | ķiķināt |
| J804186 | fernhalten | B2 | mbaj larg | turēt pa gabalu |
| J446963 | beichten | B2 | rrëfehem | izsūdzēt grēkus |
| J968955 | der Euro | B2 | euro | eiro |
| J699971 | der Feigling | B2 | frikacak | gļēvulis |
| J979677 | die Heiligkeit | B2 | shenjtëri | svētums |
| J845262 | vergraben | B2 | gropos | aprakt |
| J358924 | die Zivilisation | B2 | qytetërim | civilizācija |
| J301207 | irgendwer | B2 | dikush | kāds |
| J274776 | weitermachen | B2 | vazhdoj | turpināt |
| J767434 | der/das Safe | B2 | kasafortë | seifs |
| J857261 | der Charme | B2 | hijeshi | šarms |
| J547367 | der Zauberer | B2 | magjistar | burvis |
| J995685 | aufsuchen | B2 | vizitoj | apmeklēt |
| J212099 | herumlaufen | B2 | sillem përreth | staigāt apkārt |
| J776672 | der Bursche | B2 | perspektivë | puisis |
| J224994 | anderthalb | B2 | një e gjysmë | pusotra |
| J230838 | chinesisch | B2 | kinez | ķīniešu |
| J730361 | erstellen | B2 | krijoj | izveidot |
| J840080 | das Archiv | B2 | arkiv | arhīvs |
| J304751 | die Melodie | B2 | melodi | melodija |
| J875513 | jedermann | B2 | secili | ikviens |
| J542071 | immerhin | B2 | megjithatë | tomēr |
| J401661 | der Gewinner | B2 | fitues | uzvarētājs |
| J928816 | die Ressource | B2 | burim | resurss |
| J695429 | spirituell | B2 | shpirtëror | garīgs |
| J656790 | weglaufen | B2 | ik | aizbēgt |
| J794474 | einmalig | B2 | i njëhershëm | vienreizējs |
| J688198 | zur | B2 | te | uz (zu + der) |
| J679898 | ausreden | B2 | mbaroj së foluri | izrunāties |
| J466632 | staatlich | B2 | shtetëror | valsts |
| J947486 | drunter | B2 | poshtë | apakšā |
| J591973 | die Witwe | B2 | e ve | atraitne |
| J591523 | die Wanze | B2 | çimkë | blakts |
| J565958 | zurecht | B2 | me të drejtë | pareizi |
| J871856 | klauen | B2 | vjedh | zagt |
| J168873 | pusten | B2 | fryj | pūst |
| J640249 | der Scherz | B2 | shaka | joks |
| J382704 | das Schwert | B2 | shpatë | zobens |
| J646531 | nee | B2 | jo | nē |
| J527275 | nervig | B2 | i bezdisshëm | kaitinošs |
| J846818 | der Tiger | B2 | tigër | tīģeris |
| J174634 | ausprobieren | B2 | armatos | izmēģināt |
| J519134 | hinkriegen | B2 | ia dal • padarīt | padarīt |
| J252037 | der/das Shuttle | B2 | autobus i transfertës | maršruta transports |
| J841163 | diesmal | B2 | këtë herë | šoreiz |
| J545776 | weiterleben | B2 | vazhdoj të jetoj | dzīvot tālāk |
| J548907 | das Nickerchen | B2 | sy gjumë | snauda |
| J270740 | durchstehen | B2 | përballoj | izturēt |
| J251475 | nachsehen | B2 | kontrolloj | pārbaudīt |
| J468082 | reichlich | B2 | me bollëk | bagātīgs |
| J230218 | der Transporter | B2 | furgon | furgons |
| J782392 | zuschlagen | B2 | godas | iesist |
| J258589 | vormachen | B2 | mashtroj | parādīt priekšā |
| J367864 | die Unschuld | B2 | pafajësi | nevainība |
| J619909 | loslegen | B2 | filloj | ķerties klāt |
| J611989 | reinkommen | B2 | hyj | ienākt |
| J901429 | beinhalten | B2 | përmban | ietvert |
| J654069 | absehen | B2 | parashikoj | paredzēt |
| J792886 | der Tempel | B2 | tempull | templis |
| J944074 | recherchieren | B2 | hulumtoj | pētīt |
| J852231 | der Status | B2 | status | statuss |
| J823016 | der Terrorist | B2 | terrorist | terorists |
| J847614 | der Bischof | B2 | peshkop | bīskaps |
| J576249 | einzigartig | B2 | unik • unikāls | unikāls |
| J255663 | das Gebiss | B2 | dhëmbë | zobi |
| J330745 | der Leutnant | B2 | toger | leitnants |
| J128417 | keinerlei | B2 | asnjë | nekāds |
| J960367 | der Zentimeter | B2 | centimetër | centimetrs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J588790 | schiefgehen | B2 | shkon keq | neizdoties |
| J208076 | der Samurai | B2 | samuraj | samurajs |
| J555187 | ablaufen | B2 | zhvillohet | noritēt |
| J961043 | heimkommen | B2 | kthehem në shtëpi | pārnākt mājās |
| J762453 | die Kombination | B2 | kombinim | kombinācija |
| J154689 | reingehen | B2 | hyj brenda | ieiet iekšā |
| J340236 | vorerst | B2 | për momentin | pagaidām |
| J219939 | rammen | B2 | përplas | ietriekties |
| J368292 | simpel | B2 | i thjeshtë | vienkāršs |
| J805371 | stellvertretend | B2 | zëvendës | vietnieka |
| J586033 | das Profil | B2 | profil | profils |
| J301483 | der Schwachkopf | B2 | idiot | muļķis |
| J537163 | die Invasion | B2 | pushtim | iebrukums |
| J926862 | die Kreatur | B2 | krijesë | radījums |
| J639998 | die Option | B2 | opsion | iespēja |
| J929068 | der Produzent | B2 | producent | producents |
| J852053 | besorgt | B2 | i shqetësuar | norūpējies |
| J217768 | italienisch | B2 | italian | itāļu |
| J918964 | moralisch | B2 | moral | morāls |
| J383429 | bestens | B2 | shkëlqyeshëm • vislabāk | vislabāk |
| J715596 | der Graf | B2 | kont | grāfs |
| J856183 | die Pasta | B2 | makarona | pasta (makaroni) |
| J468364 | die Fee | B2 | zanë | feja |
| J609890 | hochgehen | B2 | shpërthen | uzsprāgt |
| J241922 | der Herzinfarkt | B2 | infarkt | infarkts |
| J605460 | einbauen | B2 | montoj | iebūvēt |
| J180023 | der Informant | B2 | informator | informators |
| J477338 | das Turnier | B2 | turne | turnīrs |
| J152942 | wund | B2 | i plagosur | ievainots |
| J762673 | die Karre | B2 | makinë e vjetër | vecs auto |
| J727690 | die Chemikalie | B2 | kimikat | ķīmiska viela |
| J402300 | stundenlang | B2 | me orë të tëra | stundām ilgi |
| J499764 | der Stopp | B2 | stop | stop |
| J226147 | wozu | B2 | për çfarë | kam |
| J922042 | hinlegen | B2 | vendos | nolikt |
| J454249 | hegen | B2 | ushqej | lolot |
| J504386 | das Komitee | B2 | komitet | komiteja |
| J641681 | die Statue | B2 | statujë | statuja |
| J296769 | die Schenke | B2 | tavernë | krogs |
| J654863 | der Knall | B2 | krismë | blīkšķis |
| J631647 | der Italiener | B2 | italian | itālis |
| J644764 | die Ewigkeit | B2 | përjetësi | mūžība |
| J498657 | zehn | B2 | dhjetë | desmit |
| J454651 | ausprobieren | B2 | provoj | izmēģināt |
| J725348 | der/das Tattoo | B2 | tatuazh | tetovējums |
| J716977 | anonym | B2 | anonim | anonīms |
| J990582 | der Fang | B2 | gjah | loms |
| J822274 | wiedergutmachen | B2 | ndreq | izlabot |
| J848667 | auflegen | B2 | mbyll telefonin | nolikt klausuli |
| J612262 | der Karton | B2 | karton | kartona kaste |
| J781203 | der Anblick | B2 | pamje | skats |
| J115962 | die Wirklichkeit | B2 | realitet | īstenība |
| J794324 | das Anzeichen | B2 | shenjë | pazīme |
| J666143 | der Flieger | B2 | aeroplan | lidmašīna |
| J173253 | definieren | B2 | përkufizoj | definēt |
| J430621 | das Casino | B2 | kazino | kazino |
| J965815 | dastehen | B2 | qëndroj | stāvēt |
| J716637 | der Bock | B2 | cjap | āzis |
| J516072 | hinterlassen | B2 | lë pas | atstāt |
| J825963 | der Alkoholiker | B2 | senator | alkoholiķis |
| J189005 | die Abreise | B2 | nisje | aizbraukšana |
| J786161 | die Konzentration | B2 | përqendrim | koncentrēšanās |
| J231925 | aufbringen | B2 | mbledh | sagādāt |
| J355423 | mitspielen | B2 | marr pjesë | spēlēt līdzi |
| J479364 | gigantisch | B2 | gjigant | gigantisks |
| J646029 | der Knecht | B2 | shërbëtor | kalps |
| J307874 | der Liebhaber | B2 | dashnor | mīlētājs |
| J262000 | die Karre | B2 | macinino | vecs auto |
| J213503 | die Medaille | B2 | medalje | medaļa |
| J617786 | das Mail | B2 | email | e-pasts |
| J190447 | die Frequenz | B2 | frekuencë | frekvence |
| J384010 | griechisch | B2 | grek | grieķu |
| J928482 | flehen | B2 | lutem | lūgties |
| J135629 | der Henker | B2 | xhelat | bende |
| J702349 | der Vetter | B2 | kushëri | brālēns |
| J914241 | der Kurier | B2 | klasik | kurjers |
| J980847 | der Wal | B2 | balenë | valis |
| J650766 | nirgendwohin | B2 | askund | nekur |
| J758490 | ausliefern | B2 | ekstradoj | izdot |
| J515877 | das Budget | B2 | buxhet • budžets | budžets |
| J931380 | verschaffen | B2 | siguroj | sagādāt |
| J516806 | vornehm | B2 | fisnik | cēls |
| J458179 | registrieren | B2 | regjistroj | reģistrēt |
| J442931 | englisch | B2 | anglez | angļu |
| J235121 | erschaffen | B2 | krijoj | radīt |
| J846448 | der Orden | B2 | dekoratë | ordenis |
| J603024 | die Legende | B2 | legjendë | leģenda |
| J551814 | wegschicken | B2 | largoj | aizsūtīt prom |
| J329309 | nochmal | B2 | edhe një herë | vēlreiz |
| J634290 | der Sumpf | B2 | moçal | purvs |
| J557652 | beeindrucken | B2 | lë mbresa | atstāt iespaidu |
| J157068 | das Autogramm | B2 | autograf • autogrāfs | autogrāfs |
| J220945 | kreischen | B2 | ulërij | spiegt |
| J914851 | die Ehrlichkeit | B2 | sinqeritet | godīgums |
| J364196 | runterkommen | B2 | zbres | nokāpt lejā |
| J359948 | bunkern | B2 | grumbulloj | uzkrāt |
| J273694 | der Generator | B2 | gjenerator | ģenerators |
| J856032 | der Astronaut | B2 | astronaut | astronauts |
| J136192 | der Japaner | B2 | japonez | japānis |
| J367913 | der Kram | B2 | rraqe | krāmi |
| J967656 | der Roboter | B2 | robot | robots |
| J944819 | vielmals | B2 | shumë | daudzkārt |
| J394013 | egoistisch | B2 | egoist | egoistisks |
| J420684 | aktivieren | B2 | aktivizoj | aktivizēt |
| J832065 | tragisch | B2 | tragjik | traģisks |
| J856844 | die Mafia | B2 | mafie | mafija |
| J371866 | arabisch | B2 | arab | arābu |
| J157021 | durchziehen | B2 | çoj deri në fund | novest līdz galam |
| J652779 | stattdessen | B2 | në vend të kësaj | tā vietā |
| J398241 | der Zwerg | B2 | xhuxh | rūķis |
| J558468 | die Flagge | B2 | flamur | karogs |
| J675180 | pennen | B2 | fle | gulēt (sarunvalodā) |
| J325493 | exzellent | B2 | i shkëlqyer | izcils |
| J815298 | hierherkommen | B2 | vij këtu | atnākt šurp |
| J957811 | die Prinzessin | B2 | princeshë | princese |
| J184771 | das Halloween | B2 | Halloween | Helovīns |
| J275994 | der Pirat | B2 | pirat | pirāts |
| J651077 | der Eindringling | B2 | ndërhyrës | iebrucējs |
| J803444 | aufsteigen | B2 | ngjitem | pacelties |
| J870541 | professionell | B2 | profesional | profesionāls |
| J746984 | sicherlich | B2 | me siguri | noteikti |
| J670302 | heikel | B2 | delikat | delikāts |
| J416253 | mexikanisch | B2 | meksikan | meksikāņu |
| J677977 | die Folter | B2 | torturë | spīdzināšana |
| J940719 | der Jude | B2 | hebre | ebrejs |
| J276185 | zart | B2 | i butë | maigs |
| J253766 | entspannen | B2 | çlodhem | atslābināties |
| J303114 | ansetzen | B2 | caktoj | noteikt (laiku) |
| J262713 | verschonen | B2 | kursej | saudzēt |
| J632451 | das Dynamit | B2 | dinamit | dinamīts |
| J223338 | die Logik | B2 | logjikë | loģika |
| J834743 | die Drohne | B2 | dron | drons |
| J706023 | aufbewahren | B2 | ruaj | glabāt |
| J633527 | ungern | B2 | pa dëshirë | negribīgi |
| J343667 | aufwecken | B2 | zgjoj | pamodināt |
| J501797 | das Pony | B2 | poni | ponijs |
| J801379 | bewusstlos | B2 | pa ndjenja | bezsamaņā |
| J530652 | fesseln | B2 | lidh | sasiet |
| J699470 | freigeben | B2 | liroj | atbrīvot |
| J660975 | die Galaxie | B2 | galaktikë | galaktika |
| J978310 | weitergeben | B2 | përcjell | nodot tālāk |
| J283906 | logisch | B2 | për të ardhur keq | loģisks |
| J994522 | hinkriegen | B2 | ia dal | padarīt |
| J391749 | betteln | B2 | lyp | ubagot |
| J972502 | die Kutsche | B2 | urinoj | kariete |
| J506135 | programmieren | B2 | programoj | programmēt |
| J332912 | dastehen | B2 | tendos | stāvēt |
| J885126 | ausrauben | B2 | grabis | aplaupīt |
| J409982 | der Zugriff | B2 | qasje | piekļuve |
| J681214 | technisch | B2 | teknik | tehnisks |
| J576714 | der Segen | B2 | bekim | svētība |
| J401309 | ausstehen | B2 | duroj | ciest |
| J826948 | genetisch | B2 | gjenetik | ģenētisks |
| J239770 | der Schuft | B2 | maskara | nelietis |
| J543285 | der Amerikaner | B2 | amerikan | amerikānis |
| J859796 | zukommen | B2 | afrohem | tuvoties |
| J849484 | der Hai | B2 | peshkaqen | haizivs |
| J590943 | eingreifen | B2 | ndërhyj | iejaukties |
| J160490 | taugen | B2 | vlen | derēt |
| J244391 | der Dollar | B2 | dollar | dolārs |
| J841437 | der Wahnsinn | B2 | çmenduri | neprāts |
| J111387 | der Sektor | B2 | sektor | sektors |
| J908737 | charmant | B2 | simpatik | burvīgs |
| J506943 | vorfahren | B2 | ndaloj para | piebraukt |
| J681641 | der Assistent | B2 | asistent | asistents |
| J352202 | der Look | B2 | pamje | izskats |
| J398181 | der Zaun | B2 | gardh | žogs |
| J523927 | igitt | B2 | uf | fui |
| J555800 | das Set | B2 | set | komplekts |
| J220279 | das Monster | B2 | përbindësh | briesmonis |
| J881705 | apropos | B2 | meqë ra fjala | starp citu |
| J761577 | die Vision | B2 | vizion | vīzija |
| J438027 | die Zauberei | B2 | magji | burvestība |
| J276651 | provozieren | B2 | provokoj | provocēt |
| J547492 | winzig | B2 | i vockël | sīks |
| J451831 | katholisch | B2 | katolik | katolisks |
| J949384 | woran | B2 | në çfarë | pie kā |
| J517751 | definitiv | B2 | përfundimisht | noteikti |
| J833223 | rummachen | B2 | puthem | skūpstīties |
| J446231 | der Knast | B2 | burg | cietums |
| J287711 | die Wut | B2 | tërbim | niknums |
| J599971 | die Crew | B2 | ekuipazh | apkalpe |
| J585616 | ihretwegen | B2 | për shkak të saj | viņas dēļ |
| J329372 | mitbekommen | B2 | kuptoj | uztvert |
| J830141 | verdecken | B2 | mbuloj | aizsegt |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J512772 | hoffnungslos | B2 | i pashpresë | bezcerīgs |
| J268106 | talentiert | B2 | i talentuar | talantīgs |
| J108570 | auffangen | B2 | kap | noķert |
| J368583 | klammern | B2 | kapem fort | pieķerties |
| J230129 | der Riese | B2 | gjigant | milzis |
| J319924 | durchdrehen | B2 | çmendem | zaudēt savaldību |
| J372917 | der Check | B2 | kontroll | pārbaude |
| J467449 | die Bestie | B2 | bishë | zvērs |
| J709839 | der Kumpel | B2 | shok | draugs |
| J616314 | der Premierminister | B2 | kryeministër | premjerministrs |
| J835164 | massiv | B2 | masiv | masīvs |
| J592883 | verfehlen | B2 | humbas | netrāpīt |
| J440161 | anspannen | B2 | tendos | sasprindzināt |
| J816279 | der Knabe | B2 | djalosh | zēns |
| J586678 | losgehen | B2 | nis | sākties |
| J902215 | die Magd | B2 | shërbëtore | kalpone |
| J724385 | der Altar | B2 | altar | altāris |
| J183227 | der General | B2 | gjeneral | ģenerālis |
| J252202 | der Bandit | B2 | bandit | bandīts |
| J343031 | heulen | B2 | qaj | raudāt |
| J480353 | hinweg | B2 | përmbi | pāri |
| J560808 | wehren | B2 | mbrohem | aizstāvēties |
| J354523 | der Kaiser | B2 | perandor | ķeizars |
| J328111 | voreilig | B2 | i nxituar | pārsteidzīgs |
| J475182 | das Schicksal | B2 | fat | liktenis |
| J672564 | irgendetwas | B2 | diçka | kaut kas |
| J839344 | wegnehmen | B2 | marr | atņemt |
| J636320 | komplex | B2 | kompleks | komplekss |
| J494165 | die Munition | B2 | municion | munīcija |
| J285633 | das Quartier | B2 | strehim | mītne |
| J572915 | reinlassen | B2 | lë të hyjë | ielaist |
| J526451 | christlich | B2 | i krishterë | kristīgs |
| J684779 | wissenschaftlich | B2 | shkencor | zinātnisks |
| J299667 | identisch | B2 | identik | identisks |
| J339576 | hinrichten | B2 | ekzekutoj | sodīt ar nāvi |
| J152513 | vermasseln | B2 | prish | sabojāt |
| J495142 | infrage | B2 | në diskutim | apšaubāms |
| J772241 | die Villa | B2 | vilë | villa |
| J109939 | der Anfall | B2 | krizë | lēkme |
| J129272 | pur | B2 | i pastër | tīrs |
| J573528 | profitieren | B2 | përfitoj | gūt labumu |
| J708576 | wiehern | B2 | hingëllin | zviegt |
| J239609 | pinkeln | B2 | urinoj | čurāt |
| J323225 | der Spinner | B2 | i krisur | trakulis |
| J637883 | der Baseball | B2 | bejzboll | beisbols |
| J196348 | aufgrund | B2 | për shkak të | sakarā ar |
| J457108 | der/das Level | B2 | nivel | līmenis |
| J693742 | dran | B2 | në radhë | klāt |
| J907570 | verbannen | B2 | bandire | izraidīt |
| J171010 | die Meile | B2 | milje | jūdze |
| J626071 | entfernt | B2 | i largët | attāls |
| J646897 | zusammenarbeiten | B2 | bashkëpunoj | sadarboties |
| J426223 | vergeben | B2 | fal | piedot |
| J407026 | rumlaufen | B2 | sillem rreth e rrotull | staigāt apkārt |
| J352280 | armselig | B2 | i mjerë | nožēlojams |
| J951280 | runter | B2 | poshtë | lejā |
| J487317 | die Heirat | B2 | martesë | laulības |
| J538713 | sexuell | B2 | seksual | seksuāls |
| J424646 | der Aufstand | B2 | kryengritje | sacelšanās |
| J690495 | die Allianz | B2 | aleancë | alianse |
| J831312 | hierbleiben | B2 | rri këtu | palikt šeit |
| J147630 | wiederkommen | B2 | kthehem | atnākt atpakaļ |
| J277089 | fertigmachen | B2 | mbaroj | pabeigt |
| J393381 | schwedisch | B2 | suedez | zviedru |
| J178113 | das Ego | B2 | ego | ego |
| J331890 | zerrissen | B2 | i grisur | saplēsts |
| J599135 | der Diamant | B2 | diamant | dimants |
| J955476 | das Argument | B2 | argument | arguments |
| J352228 | klassisch | B2 | klasik | klasisks |
| J771532 | mies | B2 | i keq | slikts |
| J345407 | die Version | B2 | version | versija |
| J326537 | zerbrechen | B2 | thyhet | saplīst |
| J163443 | schnattern | B2 | llomotit | pļāpāt |
| J525454 | irgendjemand | B2 | dikush | kāds |
| J924502 | der Wurm | B2 | krimb | tārps |
| J902104 | die Patrouille | B2 | patrullë | patruļa |
| J884092 | die Dimension | B2 | dimension • dimensija | dimensija |
| J905157 | schnappen | B2 | rrëmbej | sagrābt |
| J962766 | das Exemplar | B2 | ekzemplar | eksemplārs |
| J451983 | riskant | B2 | i rrezikshëm | riskants |
| J683939 | der/das Alien | B2 | jashtëtokësor | citplanētietis |
| J394454 | die Uhrzeit | B2 | ora | pulksteņa laiks |
| J264076 | ausliefern | B2 | luftëtar | izdot |
| J684447 | der Ermittler | B2 | hetues | izmeklētājs |
| J672575 | davonkommen | B2 | shpëtoj | izsprukt |
| J650308 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J641622 | verdorben | B2 | i prishur | sabojāts |
| J878019 | der Klient | B2 | klient | klients |
| J319734 | das Segel | B2 | vela | bura |
| J718943 | zufolge | B2 | sipas | saskaņā ar |
| J981875 | medizinisch | B2 | diamant | medicīnisks |
| J266909 | die Sirene | B2 | sirenë | sirēna |
| J426401 | der Anhang | B2 | shtojcë | pielikums |
| J785849 | hierbei | B2 | në këtë rast | pie tam |
| J343490 | angucken | B2 | shikoj | apskatīt |
| J838696 | der Helikopter | B2 | helikopter | helikopters |
| J563896 | das Tausend | B2 | mijë | tūkstotis |
| J744940 | anfassen | B2 | prek | pieskarties |
| J484840 | die Rakete | B2 | raketë | raķete |
| J763677 | sacht | B2 | ngadalë | viegli |
| J581274 | die Schublade | B2 | sirtar | atvilktne |
| J768140 | der Single | B2 | beqar | neprecēts cilvēks |
| J475201 | der Tumor | B2 | tumor | audzējs |
| J821502 | krachen | B2 | kërcet | brīkšķēt |
| J467098 | erstatten | B2 | rimbursoj | atlīdzināt |
| J832106 | schwindlig | B2 | i trullosur | reibonīgs |
| J634320 | der/das Kilo | B2 | kilogram | kilograms |
| J481564 | der Flecken | B2 | njollë | traips |
| J221362 | der Diener | B2 | shërbëtor | kalps |
| J582435 | der Alkoholiker | B2 | alkoolik | alkoholiķis |
| J384169 | bedauerlich | B2 | për të ardhur keq | nožēlojams |
| J504247 | anheuern | B2 | punësoj | nolīgt |
| J234926 | die Website | B2 | faqe interneti | tīmekļa vietne |
| J178598 | einfangen | B2 | kap | noķert |
| J992310 | infizieren | B2 | infektoj | inficēt |
| J753795 | der Dolch | B2 | kamë | duncis |
| J510170 | die Pest | B2 | murtajë | mēris |
| J400356 | klarmachen | B2 | sqaroj | izskaidrot |
| J920053 | davonlaufen | B2 | ia mbath | aizbēgt |
| J280504 | bemerkenswert | B2 | i shquar | ievērojams |
| J394220 | ruinieren | B2 | shkatërroj | sabojāt |
| J704721 | andermal | B2 | herë tjetër | citreiz |
| J421039 | erstmal | B2 | së pari | vispirms |
| J554935 | der Standort | B2 | vendndodhje | atrašanās vieta |
| J489682 | der Coach | B2 | trajner | treneris |
| J850329 | der Kommunist | B2 | komunist • komunists | komunists |
| J198202 | beeindruckt | B2 | i mahnitur | iespaidots |
| J753061 | verflucht | B2 | i mallkuar | nolādēts |
| J988439 | heutzutage | B2 | në ditët e sotme | mūsdienās |
| J190195 | der Sultan | B2 | sulltan | sultāns |
| J950610 | herrje | B2 | o Zot | ak vai |
| J392383 | abhauen | B2 | ia mbath | aizlaisties |
| J583149 | vorbeischauen | B2 | kaloj nga | ienākt ciemos |
| J863755 | verziehen | B2 | shtrembëroj | saviebt (seju) |
| J425530 | primitiv | B2 | primitiv | primitīvs |
| J360618 | der Therapeut | B2 | terapist • terapeits | terapeits |
| J572403 | der Komplize | B2 | bashkëfajtor | līdzdalībnieks |
| J813392 | der Trip | B2 | udhëtim | brauciens |
| J963028 | wiedererkennen | B2 | njoh | atpazīt |
| J462968 | wiederhaben | B2 | rimarr | dabūt atpakaļ |
| J729882 | weiterhin | B2 | edhe më tej | arī turpmāk |
| J690620 | die Depression | B2 | depresion | depresija |
| J202495 | der Kommissar | B2 | komisar | komisārs |
| J754309 | offensichtlich | B2 | dukshëm | acīmredzami |
| J271133 | zart | B2 | shpërthen | maigs |
| J864403 | ernennen | B2 | emëroj | iecelt |
| J538275 | die Wurzel | B2 | rrënjë | sakne |
| J844816 | die Reichweite | B2 | rreze veprimi | sniedzamība |
| J518014 | flippen | B2 | hedh monedhën | uzsist (monētu) |
| J325569 | doof | B2 | budalla | stulbs |
| J225153 | benennen | B2 | emërtoj | nosaukt |
| J262751 | die Substanz | B2 | substancë | viela |
| J234012 | der Hintern | B2 | prapanicë | dibens |
| J797424 | ausnutzen | B2 | shfrytëzoj | izmantot |
| J434311 | verbannen | B2 | internoj | izraidīt |
| J869920 | die Enge | B2 | ngushtësi | šaurība |
| J761632 | beim | B2 | te | pie (bei + dem) |
| J611818 | schnallen | B2 | kuptoj | saprast (sarunvalodā) |
| J621207 | der Ritter | B2 | kalorës | bruņinieks |
| J884905 | ausdenken | B2 | sajoj | izdomāt |
| J520747 | der Junior | B2 | i ri | juniors |
| J426642 | woraus | B2 | nga çfarë | no kā |
| J367975 | West | B2 | perëndim | rietumi |
| J751674 | das Echo | B2 | jehonë | atbalss |
| J702842 | beschneiden | B2 | krasit | apgriezt |
| J627411 | sicherstellen | B2 | siguroj | nodrošināt |
| J490532 | herausfinden | B2 | zbuloj | noskaidrot |
| J553991 | das Koma | B2 | komë | koma |
| J216175 | ausfindig | B2 | gjej | atrodams (ausfindig machen) |
| J617963 | der Engel | B2 | engjëll | eņģelis |
| J911469 | das Wrack | B2 | rrënojë | vraks |
| J982768 | der Schwachsinn | B2 | marrëzi | muļķības |
| J388272 | die Trompete | B2 | trumbetë | trompete |
| J642179 | verstorben | B2 | i ndjerë | miris |
| J118194 | russisch | B2 | rus | krievu |
| J979635 | ausleihen | B2 | marr hua | aizņemties |
| J427925 | ansonsten | B2 | përndryshe | citādi |
| J938324 | die Dankbarkeit | B2 | mirënjohje | pateicība |
| J124662 | der Freak | B2 | i çuditshëm | dīvainis |
| J968837 | das Privileg | B2 | privilegj | privilēģija |
| J344702 | der Chinese | B2 | kinez | ķīnietis |
| J768259 | aushalten | B2 | duroj | izturēt |
| J811896 | der Pool | B2 | pishinë | baseins |
| J678998 | zusammenhalten | B2 | qëndrojmë bashkë | turēties kopā |
| J968690 | das Kokain | B2 | kokainë | kokaīns |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J481722 | wonach | B2 | pas çfarë | pēc kā |
| J791657 | obdachlos | B2 | i pastrehë | bezpajumtnieks |
| J477642 | derzeit | B2 | aktualisht | pašlaik |
| J949227 | sichergehen | B2 | sigurohem | pārliecināties |
| J489731 | die Staffel | B2 | sezon | sezona (seriāla) |
| J961586 | vertreiben | B2 | dëboj | padzīt |
| J252905 | der Cowboy | B2 | kaubojs | kovbojs |
| J708153 | physisch | B2 | fizik | fizisks |
| J867198 | die Kompanie | B2 | kompani | rota |
| J492968 | der Spion | B2 | spiun | spiegs |
| J278315 | wovon | B2 | nga çfarë | no kā |
| J860934 | woanders | B2 | diku tjetër | kaut kur citur |
| J218018 | ticken | B2 | tik-takon | tikšķēt |
| J762197 | lesbisch | B2 | lezbike | lesbisks |
| J781638 | rausholen | B2 | nxjerr | izvilkt ārā |
| J984696 | die Division | B2 | divizion | divīzija |
| J767722 | die Info | B2 | informacion | informācija |
| J772799 | anvertrauen | B2 | i besoj | uzticēt |
| J624892 | besoffen | B2 | i dehur | piedzēries |
| J795314 | ausflippen | B2 | çmendem | zaudēt savaldību |
| J556721 | das Outfit | B2 | veshje | tērps |
| J598273 | der Trank | B2 | ilaç magjik | dzēriens |
| J654744 | hinsehen | B2 | shikoj | paskatīties |
| J296256 | durchgeknallt | B2 | i krisur | sajucis |
| J624311 | die Kommode | B2 | komo | kumode |
| J277406 | vorwerfen | B2 | qortoj | pārmest |
| J337401 | elektronisch | B2 | elektronik | elektronisks |
| J794764 | der Admiral | B2 | admiral | admirālis |
| J708231 | der Senator | B2 | senator | senators |
| J703047 | die Nachbarschaft | B2 | lagje | apkaime |
| J712366 | der Kater | B2 | maçok | runcis |
| J698176 | aufwachsen | B2 | rritem | uzaugt |
| J928442 | der Transporter | B2 | furgon • furgons | furgons |
| J531010 | fies | B2 | i lig | nejauks |
| J697781 | der Chauffeur | B2 | shofer | šoferis |
| J998527 | das Universum | B2 | gjithësi | Visums |
| J298240 | der Football | B2 | futboll amerikan | amerikāņu futbols |
| J898986 | der Drink | B2 | pije | dzēriens |
| J395584 | naiv | B2 | naiv | naivs |
| J896260 | der Highway | B2 | autostradë | šoseja |
| J328273 | unterliegen | B2 | humb | zaudēt |
| J277640 | das Geschrei | B2 | britma | kliegšana |
| J965217 | ausrasten | B2 | perdere le staffe | zaudēt savaldību |
| J637928 | die Ausschau | B2 | vështrim | raudzīšanās |
| J506750 | aufsetzen | B2 | vë | uzlikt |
| J556306 | erstechen | B2 | ther për vdekje | nodurt |
| J910670 | die Phase | B2 | fazë | fāze |
| J831239 | der Mythos | B2 | mit | mīts |
| J805587 | entgehen | B2 | i shpëtoj | izvairīties |
| J277742 | inspirieren | B2 | frymëzoj | iedvesmot |
| J428932 | wiedererkennen | B2 | qëndroj | atpazīt |
| J308043 | rausgehen | B2 | dal jashtë | iziet ārā |
| J327456 | die Perspektive | B2 | perspektivë | perspektīva |
| J301793 | der/das Radar | B2 | radar | radars |
| J860764 | quietschen | B2 | kërcet | čīkstēt |
| J898568 | das Klo | B2 | tualet | tualete |
| J952609 | einjagen | B2 | incutere | iedvest (bailes) |
| J292120 | das Motiv | B2 | motiv | motīvs |
