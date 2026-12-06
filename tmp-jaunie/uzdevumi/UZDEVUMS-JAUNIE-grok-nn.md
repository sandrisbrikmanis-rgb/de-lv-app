# UZDEVUMS: norvēģu nīnorsks (NN) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/nn.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — NORVĒĢU NĪNORSKS (NN).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Nynorsk norma (Nynorskordboka). Darbības vārds — nenoteiksme bez „å”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J901953 | die Disco | A1 | diskotek | diskotēka |
| J369945 | Finnland | A1 | Finland | Somija |
| J144035 | das Ausland | A1 | utlandet | ārzemes |
| J186574 | später | A1 | seinare | vēlāk |
| J504014 | die Praxis | A1 | legekontor | ārsta prakse |
| J196349 | der Test | A1 | test | tests |
| J166146 | mitbringen | A1 | ta med | atnest līdzi |
| J589036 | das Frühjahr | A1 | vår | pavasaris |
| J126800 | duschen | A1 | dusja | iet dušā |
| J847564 | daneben | A1 | ved sida av | blakus |
| J384919 | plus | A1 | pluss | plus |
| J363472 | geöffnet | A1 | open | atvērts |
| J897530 | die Fahrkarte | A1 | billett | braukšanas biļete |
| J961390 | minus | A1 | minus | mīnus |
| J188727 | das Hobby | A1 | hobby | hobijs |
| J507409 | das Wort | A1 | ord | vārds |
| J276066 | wir | A1 | vi | mēs |
| J270673 | die Oma | A1 | bestemor | vecmāmiņa |
| J455568 | hallo | A1 | hei | sveiki |
| J621418 | das Baby | A1 | baby | zīdainis |
| J344827 | circa | A1 | cirka | apmēram |
| J687158 | man | A1 | ein | (vispārīgs teikuma priekšmets) |
| J958364 | die Durchsage | A1 | høgtalarmelding | paziņojums pa skaļruni |
| J266611 | die Auskunft | A1 | opplysning | uzziņa |
| J356037 | wohnen | A1 | bu | dzīvot |
| J748482 | die Finnin | A1 | finsk kvinne | soma |
| J630119 | der Ausflug | A1 | utflukt | ekskursija |
| J553294 | Deutschland | A1 | Tyskland | Vācija |
| J652734 | wunderbar | A1 | vidunderleg | brīnišķīgs |
| J190473 | der Arbeitsplatz | A1 | arbeidsplass • darbavieta | darbavieta |
| J948802 | der Familienname | A1 | etternamn | uzvārds |
| J522881 | das Apartment | A1 | leilegheit | apartaments |
| J618099 | die Freizeit | A1 | fritid | brīvais laiks |
| J322660 | das Geburtsjahr | A1 | fødselsår | dzimšanas gads |
| J565580 | die Aussage | A1 | utsegn | apgalvojums |
| J383808 | die Ehefrau | A1 | kone | sieva |
| J711707 | kriegen | A1 | få | dabūt |
| J517236 | der Mexikaner | A1 | meksikanar | meksikānis |
| J956785 | der Ehemann | A1 | ektemann • vīrs | vīrs |
| J851375 | die Entschuldigung | A1 | orsaking | atvainošanās |
| J607903 | Mexiko | A1 | Mexico | Meksika |
| J400271 | der Hausmann | A1 | heimeverande mann | mājsaimnieks |
| J233676 | der Ausländer | A1 | utlending | ārzemnieks |
| J945688 | die Zeitung | A1 | avis | avīze |
| J754728 | aussehen | A1 | sjå ut | izskatīties |
| J204800 | buchstabieren | A1 | stava | nosaukt pa burtiem |
| J255702 | ausfüllen | A1 | fylla ut | aizpildīt |
| J489580 | der Vermieter | A1 | utleigar | izīrētājs |
| J284386 | einkaufen | A1 | handla | iepirkties |
| J526635 | das Studium | A1 | studium | studijas |
| J324931 | tschüss | A1 | ha det | atā |
| J596659 | das Einzelzimmer | A1 | enkeltrom | vienvietīgs numurs |
| J572549 | der Geburtsort | A1 | fødestad | dzimšanas vieta |
| J814136 | der Türke | A1 | tyrkar | turks |
| J830290 | das Praktikum | A1 | praksis | prakse |
| J493978 | wohin | A1 | vi | uz kurieni |
| J548510 | das Doppelzimmer | A1 | dobbeltrom | divvietīgs numurs |
| J817522 | der Verkäufer | A1 | seljar | pārdevējs |
| J568887 | abfliegen | A1 | fly av garde | izlidot |
| J149849 | woher | A1 | kvar frå | no kurienes |
| J212691 | die Papiere | A1 | papir | dokumenti |
| J361139 | danke | A1 | takk | paldies |
| J415444 | ausmachen | A1 | slå av • izslēgt | izslēgt |
| J994985 | ausmachen | A1 | slå av | izslēgt |
| J533197 | die Wohnung | A1 | leilegheit | dzīvoklis |
| J977029 | der/die Erwachsene | A1 | vaksen | pieaugušais |
| J388988 | geschlossen | A1 | stengd | slēgts |
| J942638 | ankreuzen | A1 | kryssa av | atzīmēt ar krustiņu |
| J438940 | die Hausaufgabe | A1 | lekse | mājasdarbs |
| J576571 | der/die Deutsche | A1 | tyskar | vācietis |
| J843145 | zahlen | A1 | betala | maksāt |
| J888383 | überweisen | A1 | overføra | pārskaitīt |
| J933203 | der Opa | A1 | bestefar | vectētiņš |
| J518357 | der Finne | A1 | finne | soms |
| J500792 | wohin | A1 | kvar | uz kurieni |
| J145179 | die Woche | A1 | veke | nedēļa |
| J635770 | möchten | A1 | vilja gjerne | vēlēties |
| J954864 | der Arbeitsplatz | A1 | arbeidsplass | darbavieta |
| J418926 | die Ansage | A1 | kunngjering | paziņojums |
| J662447 | das Fahrrad | A1 | sykkel | velosipēds |
| J218222 | der Ausgang | A1 | utgang | izeja |
| J239676 | der Ehemann | A1 | ektemann | vīrs |
| J626735 | mitkommen | A1 | bli med | nākt līdzi |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J747455 | blöd | A2 | dum | stulbs |
| J746715 | der Babysitter | A2 | barnevakt | aukle |
| J519036 | witzig | A2 | morosam | asprātīgs |
| J557866 | der Luxemburger | A2 | luxembourgar | luksemburgietis |
| J599585 | Österreich | A2 | Austerrike | Austrija |
| J430352 | Europa | A2 | Europa | Eiropa |
| J159333 | ausgehen | A2 | gå ut | iziet (izklaidēties) |
| J280130 | auspacken | A2 | pakka ut | izsaiņot |
| J253704 | nächste | A2 | neste | nākamais |
| J319487 | der Stadtplan | A2 | bykart | pilsētas plāns |
| J172763 | der Club | A2 | klubb | klubs |
| J477369 | zeigen | A2 | visa | rādīt |
| J117473 | fantastisch | A2 | fantastisk | fantastisks |
| J686882 | die Fundsachen | A2 | hittegods | atrastās mantas |
| J654680 | die Zeitschrift | A2 | tidsskrift | žurnāls |
| J487118 | freitags | A2 | på fredagar | piektdienās |
| J632301 | planen | A2 | planleggja | plānot |
| J208356 | surfen | A2 | surfa | sērfot |
| J990671 | das Stockwerk | A2 | etasje | stāvs |
| J532661 | aufregend | A2 | spennande | aizraujošs |
| J503565 | komisch | A2 | rar | dīvains |
| J621543 | romantisch | A2 | romantisk | romantisks |
| J618253 | die Ausbildung | A2 | utdanning | izglītība |
| J146990 | raus | A2 | ut | ārā |
| J639123 | das Projekt | A2 | prosjekt | projekts |
| J687402 | der Supermarkt | A2 | supermarknad | lielveikals |
| J754904 | das Rezept | A2 | oppskrift | recepte |
| J425821 | der Krimi | A2 | krim | detektīvfilma |
| J508727 | die Ermäßigung | A2 | rabatt | atlaide |
| J855915 | der Zettel | A2 | lapp | zīmīte |
| J557376 | sportlich | A2 | sporty • sportisks | sportisks |
| J655904 | preiswert | A2 | rimeleg | izdevīgs |
| J947812 | der Polizist | A2 | politimann | policists |
| J916906 | sympathisch | A2 | sympatisk | simpātisks |
| J731105 | renovieren | A2 | pussa opp | remontēt |
| J764331 | die Ampel | A2 | trafikklys | luksofors |
| J658997 | viermal | A2 | fire gonger | četras reizes |
| J584973 | die Wolke | A2 | sky | mākonis |
| J333946 | wenigstens | A2 | i det minste | vismaz |
| J162468 | der Witz | A2 | vits | joks |
| J517542 | der Handwerker | A2 | handverkar | amatnieks |
| J321393 | der/das Link | A2 | lenkje | saite |
| J532949 | luxemburgisch | A2 | luxembourgsk | luksemburgiešu |
| J461671 | die Gabel | A2 | gaffel | dakša |
| J816285 | der/das Laptop | A2 | berbar datamaskin | klēpjdators |
| J292210 | das Quiz | A2 | quiz | viktorīna |
| J469857 | hoffentlich | A2 | forhåpentlegvis | cerams |
| J371925 | die Wurst | A2 | pølse | desa |
| J979618 | der Arbeitstag | A2 | arbeidsdag | darbdiena |
| J440837 | beantworten | A2 | svara på | atbildēt |
| J424434 | die Nudel | A2 | nudel | nūdele |
| J257613 | die Geldbörse | A2 | lommebok | maks |
| J191415 | der Umzug | A2 | flytting | pārcelšanās |
| J753915 | mittwochs | A2 | på onsdagar | trešdienās |
| J962911 | buchen | A2 | bestilla | rezervēt |
| J507285 | typisch | A2 | typisk | tipisks |
| J376769 | das Festival | A2 | festival | festivāls |
| J660734 | fotografieren | A2 | fotografera | fotografēt |
| J478106 | der Workshop | A2 | verkstad | darbnīca |
| J121246 | das Team | A2 | lag | komanda |
| J888427 | der Österreicher | A2 | rabatt | austrietis |
| J273793 | chatten | A2 | chatta | čatot |
| J980193 | der Schweizer | A2 | sveitsar | šveicietis |
| J122426 | das Zentrum | A2 | sentrum | centrs |
| J382680 | die Ahnung | A2 | aning | nojauta |
| J985030 | kontrollieren | A2 | kontrollera | pārbaudīt |
| J334676 | außer | A2 | unnateke | izņemot |
| J496062 | der Zahn | A2 | tann | zobs |
| J741506 | der Fotoapparat | A2 | kamera | fotoaparāts |
| J803264 | der Motorroller | A2 | scooter | motorollers |
| J311754 | der Sportplatz | A2 | idrettsplass | sporta laukums |
| J642920 | österreichisch | A2 | austerriksk | austriešu |
| J647601 | der Österreicher | A2 | austerrikar | austrietis |
| J968369 | das Quiz | A2 | quiz • viktorīna | viktorīna |
| J750601 | die Suppe | A2 | suppe | zupa |
| J623012 | der Hamburger | A2 | hamburgar | hamburgers |
| J459147 | zeigen | A2 | visa • rādīt | rādīt |
| J605291 | ausruhen | A2 | kvila seg | atpūsties |
| J704373 | leidtun | A2 | vera lei seg | būt žēl |
| J241032 | der Star | A2 | stjerne | zvaigzne |
| J375703 | montags | A2 | på måndagar | pirmdienās |
| J524653 | der Name | A2 | namn | vārds (personas) |
| J110468 | diskutieren | A2 | diskutera | diskutēt |
| J491283 | online | A2 | på nett | tiešsaistē |
| J282852 | das Taschengeld | A2 | lommepengar | kabatas nauda |
| J646225 | der Wunsch | A2 | ønske | vēlēšanās |
| J912619 | sonntags | A2 | på sundagar | svētdienās |
| J930519 | schweizerisch | A2 | sveitsisk | šveiciešu |
| J876299 | die Kenntnisse | A2 | kunnskapar | zināšanas |
| J983839 | der Techniker | A2 | teknikar | tehniķis |
| J703029 | vorn | A2 | framme | priekšā |
| J231432 | sportlich | A2 | sporty | sportisks |
| J256819 | das Zelt | A2 | telt | telts |
| J554401 | das Tablet | A2 | nettbrett | planšetdators |
| J162722 | der Auszubildender | A2 | lærling | māceklis |
| J591342 | wirklich | A2 | verkeleg | tiešām |
| J818102 | der Winter | A2 | vinter | ziema |
| J717228 | die Süßigkeiten | A2 | godteri | saldumi |
| J691010 | der/das Blog | A2 | blogg | blogs |
| J114355 | wünschen | A2 | ønskja | vēlēt |
| J238741 | die Reinigung | A2 | reinseri | ķīmiskā tīrītava |
| J554135 | mittwochs | A2 | på onsdagar • trešdienās | trešdienās |
| J984666 | die Grippe | A2 | influensa | gripa |
| J405360 | als | A2 | som | kā |
| J595883 | das Konzert | A2 | konsert | koncerts |
| J948309 | der Rundgang | A2 | omvising | apskates gājiens |
| J601832 | donnerstags | A2 | på torsdagar | ceturtdienās |
| J692051 | der Krankenpfleger | A2 | sjukepleiar | medbrālis |
| J150428 | das Produkt | A2 | produkt | produkts |
| J802612 | das Radio | A2 | radio | radio |
| J914626 | vorher | A2 | før | iepriekš |
| J560184 | beenden | A2 | avslutta | pabeigt |
| J247729 | der Angestellter | A2 | tilsett | darbinieks |
| J367021 | Luxemburg | A2 | Luxembourg | Luksemburga |
| J127073 | dienstags | A2 | på tysdagar | otrdienās |
| J573509 | der Mechaniker | A2 | mekanikar | mehāniķis |
| J504503 | samstags | A2 | på laurdagar | sestdienās |
| J920683 | super | A2 | supert | lielisks |
| J498355 | der Ehepartner | A2 | ektefelle | laulātais draugs |
| J368748 | die Zahl | A2 | tal | skaitlis |
| J544011 | das Schlafzimmer | A2 | soverom | guļamistaba |
| J992356 | nebenan | A2 | ved sida av | blakus |
| J600836 | die Baustelle | A2 | byggjeplass | būvlaukums |
| J952574 | stressig | A2 | stressande | saspringts |
| J482454 | das Wohnzimmer | A2 | stove | dzīvojamā istaba |
| J160266 | der Fahrplan | A2 | rutetabell | kustības saraksts |
| J165840 | diskutieren | A2 | etasje | diskutēt |
| J250849 | das Poster | A2 | plakat | plakāts |
| J386429 | ausgeben | A2 | bruka | tērēt |
| J884510 | basteln | A2 | snikra | meistarot |
| J246549 | die Verspätung | A2 | forseinking | kavēšanās |
| J583886 | der Tipp | A2 | tips | padoms |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J446776 | schick | B1 | elegant | elegants |
| J425825 | die Wolle | B1 | ull | vilna |
| J480690 | die Infektion | B1 | infeksjon | infekcija |
| J363060 | die Technologie | B1 | teknologi | tehnoloģija |
| J222126 | anschließen | B1 | kopla til | pieslēgt |
| J405935 | der Protest | B1 | protest | protests |
| J459329 | der Zeitpunkt | B1 | registreringsskilt | brīdis |
| J517037 | installieren | B1 | installera | instalēt |
| J891030 | begrenzt | B1 | avgrensa | ierobežots |
| J281978 | der Moderator | B1 | programleiar | vadītājs (raidījuma) |
| J227976 | violett | B1 | fiolett | violets |
| J373833 | flexibel | B1 | fleksibel | elastīgs |
| J477474 | abwärts | B1 | nedover | lejup |
| J327603 | der Steward | B1 | flyvert | stjuarts |
| J300113 | die Schulden | B1 | gjeld | parādi |
| J397169 | abmachen | B1 | avtala | vienoties |
| J670320 | dauernd | B1 | stadig | nepārtraukti |
| J693153 | die Planung | B1 | planlegging | plānošana |
| J553723 | der Verbrecher | B1 | brotsmann | noziedznieks |
| J675822 | abwaschen | B1 | vaska opp | mazgāt traukus |
| J536922 | die Mobilität | B1 | mobilitet | mobilitāte |
| J448374 | nützen | B1 | nytta | noderēt |
| J409561 | die Ausnahme | B1 | unntak | izņēmums |
| J419276 | die Realität | B1 | røyndom | realitāte |
| J403750 | anhaben | B1 | ha på seg | būt mugurā |
| J819170 | das Verkehrszeichen | B1 | trafikkskilt | ceļa zīme |
| J121522 | absolut | B1 | absolutt | absolūti |
| J967041 | der Umtausch | B1 | byte | apmaiņa |
| J224609 | die Fortsetzung | B1 | framhald | turpinājums |
| J157171 | der Ukrainer | B1 | ukrainar | ukrainis |
| J755534 | das Jahrtausend | B1 | årtusen | gadu tūkstotis |
| J878021 | das Hühnchen | B1 | kylling | cālis |
| J821298 | vorhaben | B1 | ha i tankane | plānot |
| J303893 | die Personalien | B1 | personopplysningar | personas dati |
| J925344 | theoretisch | B1 | teoretisk | teorētisks |
| J337772 | die Betreuung | B1 | omsorg | aprūpe |
| J569677 | der Fachmann | B1 | fagmann | speciālists |
| J719933 | die Verabredung | B1 | avtale | tikšanās |
| J600186 | Ostsee | B1 | Austersjøen | Baltijas jūra |
| J529021 | der Wohnsitz | B1 | bustadadresse | dzīvesvieta (deklarētā) |
| J256147 | der Architekt | B1 | arkitekt | arhitekts |
| J248833 | der Rechner | B1 | datamaskin | dators |
| J178169 | begeistert | B1 | yrkesmessig | sajūsmināts |
| J320869 | maximal | B1 | maksimalt | maksimāli |
| J776818 | jeweils | B1 | kvar gong | katrreiz |
| J263983 | lila | B1 | lilla | violets |
| J764208 | inklusive | B1 | inklusive • ieskaitot | ieskaitot |
| J437637 | mittags | B1 | ved lunsjtid | pusdienlaikā |
| J903637 | die Kneipe | B1 | kneipe | krogs |
| J488219 | live | B1 | direkte | tiešraidē |
| J636772 | ausländisch | B1 | utanlandsk | ārzemju |
| J896972 | abonnieren | B1 | abonnera | abonēt |
| J626865 | das Smartphone | B1 | smarttelefon | viedtālrunis |
| J568661 | ausrichten | B1 | overbringa | nodot (ziņu) |
| J418616 | zukünftig | B1 | framtidig | nākotnes |
| J557352 | das Souvenir | B1 | suvenir | suvenīrs |
| J187649 | die Terrasse | B1 | terrasse | terase |
| J646887 | die Jugendherberge | B1 | vandrarheim | jauniešu viesnīca |
| J615124 | die Reservierung | B1 | reservasjon | rezervācija |
| J891145 | umso | B1 | desto | jo |
| J687384 | der Azubi | B1 | lærling | māceklis |
| J584695 | genehmigen | B1 | godkjenna | atļaut |
| J238329 | die Aushilfe | B1 | vikar | palīgstrādnieks |
| J749813 | der Strafzettel | B1 | bot | soda kvīts |
| J176134 | anschaffen | B1 | skaffa | iegādāties |
| J906012 | feststehen | B1 | stå fast | būt noteiktam |
| J340443 | der Bürgermeister | B1 | ordførar | mērs |
| J673842 | inklusive | B1 | inklusive | ieskaitot |
| J872352 | zurechtkommen | B1 | klara seg | tikt galā |
| J199855 | das Forum | B1 | forum | forums |
| J442600 | abbiegen | B1 | svinga | nogriezties |
| J581844 | einschließlich | B1 | inkludert | ieskaitot |
| J284419 | zumindest | B1 | i det minste | vismaz |
| J715153 | der Wohnort | B1 | bustad | dzīvesvieta |
| J458716 | cool | B1 | kul | forši |
| J986725 | voneinander | B1 | frå kvarandre | vienam no otra |
| J532641 | die Akademie | B1 | akademi | akadēmija |
| J879315 | erkältet | B1 | forkjølt | saaukstējies |
| J135351 | die Unterlagen | B1 | dokument | dokumenti |
| J223288 | der Kursleiter | B1 | kursleiar | kursa vadītājs |
| J645117 | der Profisportler | B1 | profesjonell idrettsutøvar | profesionāls sportists |
| J659305 | garantieren | B1 | garantera | garantēt |
| J584583 | der Bikini | B1 | bikini | bikini |
| J726460 | die Unterhaltung | B1 | samtale | saruna |
| J551948 | die Theorie | B1 | teori | teorija |
| J589827 | der Kunststoff | B1 | plast | plastmasa |
| J336814 | fair | B1 | rettferdig | godīgs |
| J780722 | jederzeit | B1 | når som helst | jebkurā laikā |
| J845743 | die Entlassung | B1 | oppseiing • atlaišana | atlaišana |
| J559216 | die Konkurrenz | B1 | konkurranse | konkurence |
| J441321 | ungewöhnlich | B1 | uvanleg | neparasts |
| J700297 | die Bestätigung | B1 | terrengsykkel | apstiprinājums |
| J874961 | der Antwortbogen | B1 | svarark | atbilžu lapa |
| J687296 | das Studio | B1 | studio | studija |
| J418220 | spazieren | B1 | utleige | pastaigāties |
| J736343 | Reform | B1 | reform | reforma |
| J533198 | konsumieren | B1 | konsumera | patērēt |
| J771483 | die Forderung | B1 | krav | prasība |
| J246365 | die Badewanne | B1 | badekar | vanna |
| J269477 | geschieden | B1 | absolutt | šķīries |
| J608534 | das Steak | B1 | biff | steiks |
| J811860 | die Entscheidung | B1 | avgjerd | lēmums |
| J211049 | okay | B1 | ok | labi |
| J822395 | die City | B1 | sentrum | pilsētas centrs |
| J229541 | begeistert | B1 | begeistra | sajūsmināts |
| J478960 | die Mittelschule | B1 | ungdomsskule | vidusskola |
| J368320 | präsentieren | B1 | presentera | prezentēt |
| J881835 | worüber | B1 | kva ... om | par ko |
| J898911 | die Distanz | B1 | avstand | attālums |
| J327645 | kritisch | B1 | kritisk | kritisks |
| J664246 | tanken | B1 | fylla bensin | uzpildīt degvielu |
| J649823 | hupen | B1 | tuta | taurēt |
| J391635 | das Sandwich | B1 | sandwich | sviestmaize |
| J343710 | der Anrufbeantworter | B1 | telefonsvarar | automātiskais atbildētājs |
| J933421 | operieren | B1 | operera | operēt |
| J944427 | gucken | B1 | kikka | skatīties |
| J962170 | chic | B1 | elegant | elegants |
| J585104 | googeln | B1 | google | meklēt Google |
| J741142 | die Enttäuschung | B1 | skuffelse | vilšanās |
| J548368 | der Profi | B1 | proff | profesionālis |
| J510752 | der/das Terminal | B1 | terminal | terminālis |
| J424723 | der Knödel | B1 | klubb | klimpa |
| J263160 | der Klick | B1 | klikk | klikšķis |
| J178964 | der Ingenieur | B1 | ingeniør | inženieris |
| J910300 | die Mülltonne | B1 | søppeldunk | atkritumu konteiners |
| J147285 | die Zweitsprache | B1 | andrespråk | otrā valoda |
| J800661 | städtisch | B1 | kommunal | pilsētas |
| J625348 | zählen | B1 | telja | skaitīt |
| J564335 | die Vermietung | B1 | utleige | izīrēšana |
| J542826 | die Überzeugung | B1 | overtyding | pārliecība |
| J159763 | die Zustimmung | B1 | samtykke | piekrišana |
| J513558 | Wunder | B1 | mirakel | brīnums |
| J555247 | der Spot | B1 | reklameinnslag | reklāmas klips |
| J598332 | spazieren | B1 | spasera | pastaigāties |
| J982483 | die Übersetzung | B1 | omsetjing | tulkojums |
| J959430 | der Rabatt | B1 | rabatt | atlaide |
| J129203 | die Gitarre | B1 | gitar | ģitāra |
| J326405 | die Statistik | B1 | statistikk | statistika |
| J661260 | farbig | B1 | fargerik | krāsains |
| J547489 | aufschreiben | B1 | skriva ned | pierakstīt |
| J750326 | unheimlich | B1 | uhyggeleg | baismīgs |
| J543640 | der Faktor | B1 | faktor | faktors |
| J831308 | der Verlierer | B1 | taper | zaudētājs |
| J155395 | strafbar | B1 | straffbar | sodāms |
| J175265 | die Migration | B1 | migrasjon | migrācija |
| J954317 | der Tagesablauf | B1 | dagsrytme | dienas kārtība |
| J499266 | die Wiederholung | B1 | gjentaking | atkārtojums |
| J480192 | der Wirt | B1 | vert | krodzinieks |
| J336850 | voraussichtlich | B1 | truleg | paredzams |
| J826317 | die Veranstaltung | B1 | arrangement | pasākums |
| J435953 | dekorieren | B1 | dekorera | dekorēt |
| J506893 | der Pinguin | B1 | pingvin | pingvīns |
| J531051 | Tierpark | B1 | dyrepark | zooloģiskais dārzs |
| J631272 | die Förderung | B1 | stønad | atbalsts |
| J358421 | worum | B1 | kva ... om | par ko |
| J567326 | der Transport | B1 | transport | transports |
| J411537 | der Bundesrat | B1 | kikka | Bundesrāts |
| J465978 | der Alltag | B1 | kvardag | ikdiena |
| J372536 | finanziell | B1 | finansiell | finansiāls |
| J561912 | korrigieren | B1 | retta | labot |
| J969543 | das Abo | B1 | abonnement | abonements |
| J194711 | der Einbrecher | B1 | innbrotstjuv | kramplauzis |
| J864703 | die Besprechung | B1 | møte | apspriede |
| J813694 | der Trend | B1 | trend | tendence |
| J553292 | vergnügt | B1 | nøgd | jautrs |
| J587198 | rechtlich | B1 | juridisk | juridisks |
| J758029 | die Kindertagesstätte | B1 | barnehage | bērnudārzs |
| J927852 | ankündigen | B1 | kunngjera | paziņot |
| J443062 | der/die Studierende | B1 | student | students |
| J992175 | wahnsinnig | B1 | vanvitig | traks |
| J146311 | der Ketschup | B1 | ketchup | kečups |
| J300444 | zusagen | B1 | takka ja | piekrist |
| J434315 | die Annonce | B1 | annonse | sludinājums |
| J465467 | der Bundesrat | B1 | forbundsråd | Bundesrāts |
| J593421 | das Golfspiel | B1 | golfspel | golfa spēle |
| J711974 | der Friede | B1 | fred | miers |
| J662895 | ukrainisch | B1 | ukrainsk | ukraiņu |
| J570378 | der Bundeskanzler | B1 | forbundskanslar | federālais kanclers |
| J888471 | die Überstunde | B1 | overtidstime | virsstunda |
| J766496 | finanziell | B1 | finansiell • finansiāls | finansiāls |
| J593064 | salzig | B1 | salt | sāļš |
| J552348 | das Mobiltelefon | B1 | mobiltelefon | mobilais tālrunis |
| J103511 | die Wirtschaft | B1 | økonomi | saimniecība |
| J137834 | das Mountainbike | B1 | terrengsykkel | kalnu velosipēds |
| J788377 | das Erlebnis | B1 | oppleving | piedzīvojums |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J516912 | mailen | B1 | senda e-post | sūtīt e-pastu |
| J188771 | regional | B1 | regional | reģionāls |
| J649485 | die Feuerwehr | B1 | brannvesen | ugunsdzēsēji |
| J260061 | abheben | B1 | ta ut | izņemt (naudu) |
| J969785 | der Praktikant | B1 | praktikant | praktikants |
| J413458 | runterwerfen | B1 | kasta ned | nomest lejā |
| J388656 | der Lerner | B1 | elev | apguvējs |
| J443266 | die Betriebsrätin | B1 | medlem av bedriftsrådet | uzņēmuma padomes locekle |
| J589568 | ausdrucken | B1 | skriva ut | izdrukāt |
| J583546 | der Gehsteig | B1 | fortau | ietve |
| J187467 | zahlreich | B1 | talrik | daudzi |
| J653629 | ausreichend | B1 | tilstrekkeleg | pietiekams |
| J734805 | die Couch | B1 | sofa | dīvāns |
| J815009 | der Krankenwagen | B1 | ambulanse | ātrā palīdzība |
| J273104 | die Wunde | B1 | sår | brūce |
| J902968 | der/das Plastik | B1 | plast | plastmasa |
| J290095 | anzeigen | B1 | melda | ziņot (policijai) |
| J944122 | zelten | B1 | telta | dzīvot teltī |
| J535404 | der Minister | B1 | minister | ministrs |
| J989698 | der Betreuer | B1 | rettleiar | aprūpētājs |
| J577119 | die Zahlung | B1 | betaling | maksājums |
| J305775 | die Recherche | B1 | undersøking • izpēte | izpēte |
| J709848 | die Erholung | B1 | kvile | atpūta |
| J372907 | hinterher | B1 | etterpå | pēc tam |
| J945520 | der Bauernhof | B1 | gard | lauku sēta |
| J541577 | die Lehrstelle | B1 | læreplass | mācekļa vieta |
| J686492 | der/die Kranke | B1 | sjuk | slimnieks |
| J397700 | betrunken | B1 | full | piedzēries |
| J759278 | das Mineralwasser | B1 | mineralvatn | minerālūdens |
| J223942 | genauso | B1 | like | tieši tāpat |
| J953452 | die Fußgängerzone | B1 | gågate | gājēju zona |
| J433461 | entsorgen | B1 | kasta | utilizēt |
| J639210 | das Dessert | B1 | dessert | deserts |
| J853658 | der Manager | B1 | leiar | menedžeris |
| J710354 | der Hersteller | B1 | produsent | ražotājs |
| J611665 | tippen | B1 | tasta | rakstīt (uz tastatūras) |
| J409798 | der Unternehmer | B1 | gründar | uzņēmējs |
| J853885 | die Ausgabe | B1 | utgåve | izdevums |
| J155061 | die Uniform | B1 | uniform | uniforma |
| J141272 | ängstlich | B1 | engsteleg | bailīgs |
| J297637 | das Suchtmittel | B1 | rusmiddel | atkarību izraisoša viela |
| J619312 | vorhin | B1 | nett no | nupat |
| J863532 | schminken | B1 | sminka seg | grimēties |
| J394049 | der Verlierer | B1 | taper • zaudētājs | zaudētājs |
| J226800 | die Erhöhung | B1 | auke | paaugstinājums |
| J105236 | zugänglich | B1 | tilgjengeleg | pieejams |
| J406383 | die Metropole | B1 | metropol | metropole |
| J268765 | sämtliche | B1 | samtlege | visi |
| J192091 | der Respekt | B1 | respekt | cieņa |
| J248072 | geschieden | B1 | skild | šķīries |
| J774813 | der/die Tote | B1 | daud | mirušais |
| J532134 | der Ausdruck | B1 | uttrykk | izteiciens |
| J752738 | die Mahnung | B1 | purring | atgādinājums (par parādu) |
| J674727 | nirgendwo | B1 | ingen stad | nekur |
| J179787 | vermissen | B1 | purring | ilgoties |
| J686310 | die Fachfrau | B1 | fagkvinne | speciāliste |
| J269661 | twittern | B1 | tvitra | tvītot |
| J528248 | fällig | B1 | forfallen | maksājams |
| J725985 | stilistisch | B1 | stilistisk | stilistisks |
| J763580 | das Cola | B1 | cola | kola |
| J133145 | die Reklame | B1 | reklame | reklāma |
| J165521 | verschmutzen | B1 | ureina | piesārņot |
| J899762 | auseinander | B1 | frå kvarandre | šķirti |
| J859651 | das Buffet | B1 | buffet | bufete |
| J156201 | alternativ | B1 | alternativ | alternatīvs |
| J241865 | die Versichertenkarte | B1 | helsekort | apdrošināšanas karte |
| J140285 | das Verständnis | B1 | forståing | sapratne |
| J960413 | zuordnen | B1 | tilordna | piekārtot |
| J339336 | die Fantasie | B1 | fantasi | fantāzija |
| J480429 | ausfallen | B1 | verta avlyst | nenotikt |
| J624090 | der Übersetzer | B1 | omsetjar | tulkotājs |
| J762287 | die Struktur | B1 | struktur | struktūra |
| J288791 | der Nationalfeiertag | B1 | nasjonaldag | valsts svētki |
| J803898 | verpflegen | B1 | forpleia | ēdināt |
| J577325 | beantragen | B1 | søkja om | pieprasīt |
| J857869 | die Fitness | B1 | trening | fitness |
| J839961 | der Mieter | B1 | leigetakar | īrnieks |
| J497432 | der Migrant | B1 | migrant | migrants |
| J761278 | der Einbruch | B1 | innbrot | ielaušanās |
| J801638 | der Killer | B1 | mordar | slepkava |
| J617906 | öfter | B1 | oftare | biežāk |
| J584213 | die Broschüre | B1 | brosjyre | brošūra |
| J735642 | zentral | B1 | sentral | centrāls |
| J660441 | die Reportage | B1 | reportasje | reportāža |
| J712410 | ernsthaft | B1 | seriøs | nopietns |
| J992029 | die Arbeitsstelle | B1 | arbeidsplass | darbavieta |
| J249127 | die Umfrage | B1 | spørjeundersøking | aptauja |
| J778980 | selber | B1 | sjølv | pats |
| J518333 | rauf | B1 | opp | augšā |
| J490489 | der Swimmingpool | B1 | symjebasseng | peldbaseins |
| J248990 | die Zahncreme | B1 | tannkrem | zobu pasta |
| J791964 | die Anwältin | B1 | advokat | advokāte |
| J889519 | wirken | B1 | verka | iedarboties |
| J750283 | türkisch | B1 | tyrkisk | turku |
| J384024 | ausschließlich | B1 | utelukkande | tikai |
| J650921 | das Waschmittel | B1 | vaskemiddel | mazgāšanas līdzeklis |
| J934823 | das Müsli | B1 | müsli | musli |
| J795204 | der Anbieter | B1 | leverandør | pakalpojumu sniedzējs |
| J433355 | die Nachhilfe | B1 | leksehjelp | privātstundas |
| J461886 | die Vermittlung | B1 | formidling | starpniecība |
| J962886 | betreuen | B1 | ta seg av | aprūpēt |
| J978273 | reduzieren | B1 | redusera | samazināt |
| J489400 | ausschließen | B1 | utelukka | izslēgt |
| J709117 | das Taschentuch | B1 | lommetørkle | kabatlakats |
| J696811 | die Einzahlung | B1 | innskot | iemaksa |
| J987051 | waagerecht | B1 | vassrett | horizontāls |
| J602775 | schminken | B1 | golf | grimēties |
| J247979 | der Lift | B1 | heis | lifts |
| J882466 | der Song | B1 | song | dziesma |
| J890054 | die Tastatur | B1 | tastatur | tastatūra |
| J534556 | staubsaugen | B1 | støvsuga | sūkt putekļus |
| J217378 | die Qualifikation | B1 | kvalifikasjon | kvalifikācija |
| J755449 | hinweisen | B1 | visa til | norādīt |
| J221462 | beruflich | B1 | yrkesmessig | profesionāls |
| J500205 | die Fortbildung | B1 | etterutdanning | kvalifikācijas celšana |
| J445154 | digital | B1 | digital | digitāls |
| J308060 | der Bundespräsident | B1 | forbundspresident | federālais prezidents |
| J383056 | die Teilzeit | B1 | deltid | nepilna slodze |
| J474370 | die Wirkung | B1 | verknad | iedarbība |
| J829978 | vermissen | B1 | sakna | ilgoties |
| J114250 | gleichfalls | B1 | i like måte | tāpat arī jums |
| J957297 | das Amt | B1 | kontor | iestāde |
| J463643 | der Metzger | B1 | slaktar | miesnieks |
| J798133 | der Zeitpunkt | B1 | tidspunkt | brīdis |
| J161811 | das Girokonto | B1 | brukskonto | norēķinu konts |
| J175513 | der Kontinent | B1 | kontinent | kontinents |
| J841528 | das Kraftfahrzeug | B1 | motorvogn | mehāniskais transportlīdzeklis |
| J305428 | die Zeile | B1 | linje | rinda |
| J271424 | das Prost | B1 | skål • prieka! | prieka! |
| J872637 | die Show | B1 | show | šovs |
| J435546 | die Bestätigung | B1 | stadfesting | apstiprinājums |
| J480623 | die Vollzeit | B1 | heiltid | pilna slodze |
| J816543 | der Schreck | B1 | skrekk | izbīlis |
| J589800 | der Kopierer | B1 | kopimaskin | kopētājs |
| J710388 | die Tradition | B1 | tradisjon | tradīcija |
| J891866 | das Zeichen | B1 | teikn | zīme |
| J361247 | feucht | B1 | fuktig | mitrs |
| J446954 | die Zange | B1 | tong | knaibles |
| J468932 | das Haustier | B1 | kjæledyr | mājdzīvnieks |
| J639962 | zerstören | B1 | øydeleggja | iznīcināt |
| J465271 | der Umweltschutz | B1 | miljøvern | vides aizsardzība |
| J486746 | der Sozialarbeiter | B1 | sosialarbeidar | sociālais darbinieks |
| J158051 | das Prost | B1 | skål | prieka! |
| J452424 | die Diskothek | B1 | diskotek | diskotēka |
| J149677 | Ukraine | B1 | Ukraina | Ukraina |
| J828727 | das Mobiltelefon | B1 | mobiltelefon • mobilais tālrunis | mobilais tālrunis |
| J676536 | vorne | B1 | framme | priekšā |
| J707519 | irgendwann | B1 | ein gong | kādreiz |
| J363841 | der Bundestag | B1 | forbundsdag | Bundestāgs |
| J748708 | befriedigend | B1 | tilfredsstillande | apmierinošs |
| J794511 | die Wissenschaft | B1 | vitskap | zinātne |
| J667157 | aufwachen | B1 | vakna | pamosties |
| J268879 | die Begründung | B1 | grunngjeving | pamatojums |
| J359247 | die Wanderung | B1 | fottur | pārgājiens |
| J777235 | der Zeuge | B1 | vitne | liecinieks |
| J630700 | der Kloß | B1 | klubb | klimpa |
| J798201 | statistisch | B1 | statistisk | statistisks |
| J372319 | der Krankenwagen | B1 | ambulanse • ātrā palīdzība | ātrā palīdzība |
| J415880 | das Lexikon | B1 | leksikon • enciklopēdija | enciklopēdija |
| J279730 | die Biologie | B1 | biologi | bioloģija |
| J588089 | der Tourismus | B1 | turisme | tūrisms |
| J481658 | minimal | B1 | minimal | minimāls |
| J991104 | das Lexikon | B1 | leksikon | enciklopēdija |
| J918148 | die Steckdose | B1 | stikkontakt | kontaktligzda |
| J772995 | siezen | B1 | seia De til | uzrunāt ar „Sie” |
| J947481 | das Golf | B1 | golf | golfs |
| J459432 | national | B1 | nasjonal | nacionāls |
| J920959 | das Zertifikat | B1 | sertifikat | sertifikāts |
| J112934 | bloggen | B1 | blogga | rakstīt blogu |
| J144182 | zuschauen | B1 | sjå på | skatīties |
| J483566 | die Sauce | B1 | saus | mērce |
| J658860 | taub | B1 | døv | kurls |
| J695102 | der Laster | B1 | lastebil | kravas automašīna |
| J538541 | Schweiz | B1 | Sveits | Šveice |
| J460359 | die Überraschung | B1 | overrasking | pārsteigums |
| J745422 | die Halbpension | B1 | halvpensjon | pusiepansija |
| J278530 | sinnvoll | B1 | meiningsfull | jēgpilns |
| J539644 | ausreichen | B1 | strekkja til | pietikt |
| J906170 | virtuell | B1 | virtuell | virtuāls |
| J948122 | die Integration | B1 | integrering | integrācija |
| J448237 | die Müllabfuhr | B1 | søppeltømming | atkritumu izvešana |
| J148316 | einzahlen | B1 | setja inn | iemaksāt |
| J500346 | passiv | B1 | passiv | pasīvs |
| J467532 | das Forum | B1 | forum • forums | forums |
| J674550 | das Netzwerk | B1 | nettverk | tīkls |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J640684 | die Recherche | B1 | undersøking | izpēte |
| J213777 | die Bedienungsanleitung | B1 | bruksrettleiing | lietošanas instrukcija |
| J900483 | der Radfahrer | B1 | syklist | velosipēdists |
| J817191 | die Forschung | B1 | forsking | pētniecība |
| J796971 | die Trennung | B1 | separasjon | šķiršanās |
| J726644 | unterschiedlich | B1 | ulik | atšķirīgs |
| J721430 | realistisch | B1 | realistisk | reālistisks |
| J426222 | die Übernachtung | B1 | overnatting | nakšņošana |
| J631606 | die Methode | B1 | metode | metode |
| J719727 | installieren | B1 | installera • instalēt | instalēt |
| J830035 | die Plattform | B1 | plattform | platforma |
| J353218 | die Zutaten | B1 | ingrediensar | sastāvdaļas |
| J337378 | spätestens | B1 | seinast | vēlākais |
| J407114 | der Akku | B1 | batteri | akumulators |
| J874127 | kaputtmachen | B1 | øydeleggja | salauzt |
| J808713 | die Rufnummer | B1 | telefonnummer | tālruņa numurs |
| J510813 | speziell | B1 | spesiell | īpašs |
| J813260 | das Abonnement | B1 | abonnement | abonements |
| J998398 | Medien | B1 | medium | plašsaziņas līdzekļi |
| J264063 | der Wissenschaftler | B1 | forskar | zinātnieks |
| J430106 | die Klassenarbeit | B1 | prøve | kontroldarbs |
| J252866 | die Überweisung | B1 | overføring | pārskaitījums |
| J529292 | die Zeugin | B1 | vitne | lieciniece |
| J834474 | das Hilfsmittel | B1 | hjelpemiddel | palīglīdzeklis |
| J380500 | normalerweise | B1 | vanlegvis | parasti |
| J977105 | wohl | B1 | nok | laikam |
| J624540 | Daten | B1 | data | dati |
| J474999 | die Software | B1 | programvare | programmatūra |
| J381117 | die Therapie | B1 | terapi | terapija |
| J199588 | die Unterstützung | B1 | støtte | atbalsts |
| J576883 | soviel | B1 | så vidt | cik |
| J728069 | die Zahnbürste | B1 | tannbørste | zobu birste |
| J180199 | die Aushilfe | B1 | vikar • palīgstrādnieks | palīgstrādnieks |
| J161823 | das Alphabet | B1 | alfabet | alfabēts |
| J509268 | die DVD | B1 | dvd | DVD |
| J326028 | das Wörterbuch | B1 | ordbok | vārdnīca |
| J433971 | neulich | B1 | nyleg | nesen |
| J932732 | der Beleg | B1 | kvittering | čeks |
| J777277 | das Kennzeichen | B1 | registreringsskilt | numura zīme |
| J906041 | konservativ | B1 | konservativ | konservatīvs |
| J179467 | die Rückmeldung | B1 | tilbakemelding | atgriezeniskā saite |
| J539980 | zusätzlich | B1 | ekstra | papildu |
| J567233 | die Entlassung | B1 | oppseiing | atlaišana |
| J835851 | das Trinkgeld | B1 | tips | dzeramnauda |
| J243648 | die Mathe | B1 | matte | matemātika |
| J390020 | die Grafik | B1 | grafikk | grafika |
| J797590 | die Berufsschule | B1 | yrkesskule | arodskola |
| J100197 | der Hausmeister | B1 | vaktmeister | apsaimniekotājs |
| J525628 | traditionell | B1 | tradisjonell | tradicionāls |
| J371852 | die Präsentation | B1 | presentasjon | prezentācija |
| J731135 | die Zeichnung | B1 | teikning | zīmējums |
| J750164 | anerkennen | B1 | godkjenna | atzīt |
| J162923 | das Tennis | B1 | tennis | teniss |
| J497252 | vorhaben | B1 | søkja om | plānot |
| J266317 | gewöhnt | B1 | van | pieradis |
| J615718 | die Türkei | B1 | Tyrkia | Turcija |
| J888450 | die Kommunikation | B1 | kommunikasjon | saziņa |
| J836743 | der Pfleger | B1 | pleiar | kopējs |
| J153855 | überprüfen | B1 | kontrollera | pārbaudīt |
| J603216 | wiederholt | B1 | gong på gong | atkārtoti |
| J162097 | die Ausfahrt | B1 | avkøyrsle | izbrauktuve |
| J309362 | die Technologie | B1 | teknologi • tehnoloģija | tehnoloģija |
| J751613 | der Intensivkurs | B1 | intensivkurs | intensīvais kurss |
| J915327 | viertens | B1 | for det fjerde | ceturtkārt |
| J436081 | der Elefant | B1 | elefant | zilonis |
| J282893 | der Anspruch | B1 | krav | prasība |
| J215601 | anschnallen | B1 | spenna seg fast | piesprādzēties |
| J620914 | interkulturell | B1 | interkulturell | starpkultūru |
| J164568 | der Notruf | B1 | naudsamtale | ārkārtas izsaukums |
| J767285 | der Einfall | B1 | innfall | ideja |
| J216161 | ansprechen | B1 | venda seg til | uzrunāt |
| J530987 | die Milliarde | B1 | milliard | miljards |
| J102025 | das Tram | B1 | trikk | tramvajs |
| J715217 | der Abfalleimer | B1 | søppelbøtte | atkritumu tvertne |
| J567504 | vormittags | B1 | om føremiddagen | priekšpusdienā |
| J940351 | verliebt | B1 | forelska | iemīlējies |
| J287821 | hochladen | B1 | lasta opp | augšupielādēt |
| J585801 | der Geldautomat | B1 | minibank | bankomāts |
| J295555 | wütend | B1 | rasande | nikns |
| J234951 | kopieren | B1 | kopiera | kopēt |
| J775644 | außen | B1 | utanfor | ārpusē |
| J871092 | sodass | B1 | slik at | tā ka |
| J442378 | spüren | B1 | merka | sajust |
| J847387 | tagsüber | B1 | om dagen | dienā |
| J501976 | pauschal | B1 | samla | kopumā |
| J279906 | das Modul | B1 | modul | modulis |
| J998885 | der Snack | B1 | snacks | uzkoda |
| J793421 | zugehen | B1 | gå føre seg | notikt |
| J623787 | zuständig | B1 | ansvarleg | atbildīgs |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J954386 | der Italiener | B2 | italienar | itālis |
| J215389 | wegschicken | B2 | senda bort | aizsūtīt prom |
| J560256 | die Schenke | B2 | kro • krogs | krogs |
| J394170 | der Schuft | B2 | skurk | nelietis |
| J851769 | durchdrehen | B2 | flippa ut | zaudēt savaldību |
| J557902 | kreischen | B2 | skrika | spiegt |
| J168158 | der Albtraum | B2 | mareritt | murgs |
| J806273 | die Wut | B2 | raseri | niknums |
| J373572 | massiv | B2 | massiv | masīvs |
| J779819 | nirgendwohin | B2 | ingen stad | nekur |
| J225557 | der Baseball | B2 | baseball | beisbols |
| J531288 | hinterlassen | B2 | etterlata | atstāt |
| J633352 | der Teenager | B2 | tenåring | pusaudzis |
| J665105 | zart | B2 | mør | maigs |
| J513145 | pennen | B2 | sova | gulēt (sarunvalodā) |
| J128435 | ausliefern | B2 | utlevera | izdot |
| J593680 | der Farmer | B2 | bonde | fermeris |
| J574652 | das Nickerchen | B2 | blund | snauda |
| J249802 | der/das Tattoo | B2 | tatovering | tetovējums |
| J876854 | die Suche | B2 | søk | meklēšana |
| J172132 | programmieren | B2 | programmera | programmēt |
| J300060 | mitspielen | B2 | spela med | spēlēt līdzi |
| J272596 | aufbewahren | B2 | ta vare på | glabāt |
| J431017 | derzeit | B2 | for tida | pašlaik |
| J201505 | das Visier | B2 | sikte | tēmeklis |
| J437944 | der Bandit | B2 | banditt | bandīts |
| J994995 | zehn | B2 | ti | desmit |
| J782880 | der Teddy | B2 | teddybjørn | rotaļu lācītis |
| J304005 | zur | B2 | til | uz (zu + der) |
| J257797 | ausreden | B2 | snakka ferdig | izrunāties |
| J358827 | der Angreifer | B2 | åtakar | uzbrucējs |
| J248604 | zusammenarbeiten | B2 | samarbeida | sadarboties |
| J442120 | das Halloween | B2 | altar | Helovīns |
| J572216 | definieren | B2 | definera | definēt |
| J845479 | provozieren | B2 | provosera | provocēt |
| J846147 | krachen | B2 | braka | brīkšķēt |
| J144166 | vorbeikommen | B2 | stikka innom | iegriezties |
| J740445 | der Anfall | B2 | anfall • lēkme | lēkme |
| J790820 | der Karton | B2 | pappeske | kartona kaste |
| J922466 | der Coach | B2 | trenar | treneris |
| J395981 | unsichtbar | B2 | usynleg | neredzams |
| J616850 | betteln | B2 | tigga | ubagot |
| J125536 | chinesisch | B2 | kinesisk | ķīniešu |
| J694051 | beeindruckend | B2 | imponerande | iespaidīgs |
| J670604 | der Klient | B2 | klient | klients |
| J543851 | die Kutsche | B2 | vogn | kariete |
| J134296 | wiederkommen | B2 | koma tilbake | atnākt atpakaļ |
| J303323 | der Trip | B2 | tur | brauciens |
| J630856 | piepen | B2 | pipa | pīkstēt |
| J477776 | stundenlang | B2 | i timevis | stundām ilgi |
| J298003 | sacht | B2 | varsamt | viegli |
| J267488 | der Aufstand | B2 | opprør | sacelšanās |
| J913702 | der Senator | B2 | senator | senators |
| J535967 | weitermachen | B2 | halda fram | turpināt |
| J665326 | der Admiral | B2 | admiral | admirālis |
| J293780 | pinkeln | B2 | tissa | čurāt |
| J642747 | wundervoll | B2 | vidunderleg | brīnišķīgs |
| J135636 | ausflippen | B2 | flippa ut | zaudēt savaldību |
| J675805 | abhauen | B2 | stikka av | aizlaisties |
| J270324 | weglaufen | B2 | springa bort | aizbēgt |
| J300774 | das Motiv | B2 | motiv | motīvs |
| J818871 | bemerkenswert | B2 | merkverdig | ievērojams |
| J644361 | reinkommen | B2 | koma inn | ienākt |
| J794657 | der Teufel | B2 | djevel | velns |
| J232534 | der Araber | B2 | arabar | arābs |
| J461215 | vorgeben | B2 | late som | izlikties |
| J323464 | absehen | B2 | sjå føre | paredzēt |
| J610866 | das Privileg | B2 | privilegium | privilēģija |
| J139187 | antreten | B2 | tiltre | stāties (amatā) |
| J847710 | der Chauffeur | B2 | sjåfør | šoferis |
| J895390 | die Kreatur | B2 | skapning | radījums |
| J587699 | das Geschrei | B2 | skrik | kliegšana |
| J125598 | die Depression | B2 | depresjon | depresija |
| J117568 | armselig | B2 | ynkeleg | nožēlojams |
| J816919 | die Liga | B2 | liga | līga |
| J702828 | albern | B2 | fjollete | muļķīgs |
| J396624 | elektronisch | B2 | elektronisk | elektronisks |
| J367282 | hochgehen | B2 | eksplodera | uzsprāgt |
| J640085 | das Gebiss | B2 | tenner | zobi |
| J648394 | das Komitee | B2 | komité | komiteja |
| J870748 | davonkommen | B2 | sleppa unna | izsprukt |
| J811229 | hinsetzen | B2 | setja seg | apsēsties |
| J918163 | mies | B2 | elendig | slikts |
| J294437 | sicherstellen | B2 | sikra | nodrošināt |
| J178847 | der Dollar | B2 | dollar | dolārs |
| J712519 | der Zwerg | B2 | dverg | rūķis |
| J162570 | der Komplize | B2 | medskuldig | līdzdalībnieks |
| J994562 | der Status | B2 | status | statuss |
| J768243 | heimkommen | B2 | koma heim | pārnākt mājās |
| J295203 | klassisch | B2 | klassisk | klasisks |
| J192260 | die Reichweite | B2 | rekkjevidd | sniedzamība |
| J894729 | hierhin | B2 | hit | šurp |
| J306537 | woran | B2 | kva ... på | pie kā |
| J978093 | der Terrorist | B2 | terrorist | terorists |
| J210699 | benennen | B2 | namngje | nosaukt |
| J724020 | das Wrack | B2 | vrak | vraks |
| J615325 | die Munition | B2 | ammunisjon | munīcija |
| J394986 | besorgt | B2 | uroleg | norūpējies |
| J434804 | auftreiben | B2 | få tak i | sadabūt |
| J643535 | wiedergutmachen | B2 | gjera godt att | izlabot |
| J947476 | hinfahren | B2 | køyra dit | aizbraukt turp |
| J639517 | die Invasion | B2 | invasjon | iebrukums |
| J513271 | anfahren | B2 | køyra på | uzbraukt |
| J658920 | apropos | B2 | apropos | starp citu |
| J125052 | der Champion | B2 | meister | čempions |
| J111406 | der Amerikaner | B2 | amerikanar | amerikānis |
| J915053 | hinweg | B2 | over | pāri |
| J902335 | die Dimension | B2 | dimensjon | dimensija |
| J640255 | der Sultan | B2 | sultan | sultāns |
| J761573 | irgend | B2 | nokon | kaut |
| J399047 | nochmal | B2 | ein gong til | vēlreiz |
| J999916 | woanders | B2 | ein annan stad | kaut kur citur |
| J649124 | aufbauen | B2 | byggja opp | uzbūvēt |
| J510271 | doof | B2 | dum | stulbs |
| J382966 | der Boss | B2 | sjef | boss |
| J379175 | sicherlich | B2 | sikkert | noteikti |
| J210063 | kooperieren | B2 | samarbeida | sadarboties |
| J281278 | die Unschuld | B2 | uskuld | nevainība |
| J616276 | beeindruckt | B2 | imponert | iespaidots |
| J548622 | das Medium | B2 | medium | medijs |
| J446182 | pervers | B2 | pervers | perverss |
| J676331 | kassieren | B2 | krevja inn | iekasēt |
| J589126 | der Abdruck | B2 | avtrykk | nospiedums |
| J125487 | japanisch | B2 | japansk | japāņu |
| J391051 | recherchieren | B2 | undersøkja | pētīt |
| J546862 | der Reiz | B2 | tiltrekking | pievilcība |
| J507564 | involvieren | B2 | involvera | iesaistīt |
| J156569 | beeindrucken | B2 | imponera | atstāt iespaidu |
| J800744 | der Fang | B2 | fangst | loms |
| J599594 | der Kommissar | B2 | politiinspektør | komisārs |
| J848544 | der Informant | B2 | informant | informators |
| J278862 | der Bock | B2 | bukk | āzis |
| J129136 | runterkommen | B2 | koma ned | nokāpt lejā |
| J150988 | registrieren | B2 | registrera | reģistrēt |
| J971165 | der Zugriff | B2 | tilgang | piekļuve |
| J181129 | der Roboter | B2 | robot | robots |
| J404105 | die Halluzination | B2 | hallusinasjon | halucinācija |
| J687320 | das Schwert | B2 | sverd | zobens |
| J155564 | vormachen | B2 | visa | parādīt priekšā |
| J456248 | die Korrektur | B2 | retting | labojums |
| J482895 | erstellen | B2 | utarbeida | izveidot |
| J854455 | der Gestank | B2 | stank | smirdoņa |
| J800045 | physisch | B2 | fysisk | fizisks |
| J987626 | aufbringen | B2 | skaffa | sagādāt |
| J826330 | reinlassen | B2 | sleppa inn | ielaist |
| J389127 | verstorben | B2 | avliden | miris |
| J944694 | verschonen | B2 | skåna | saudzēt |
| J101872 | die Info | B2 | info | informācija |
| J234864 | auslassen | B2 | utelata | izlaist |
| J918333 | der Highway | B2 | motorveg | šoseja |
| J616618 | ansetzen | B2 | fastsetja | noteikt (laiku) |
| J659001 | anderthalb | B2 | halvannan | pusotra |
| J626676 | homosexuell | B2 | homofil | homoseksuāls |
| J948423 | der Papa | B2 | pappa | tētis |
| J775825 | die Pest | B2 | pest | mēris |
| J980637 | die Trompete | B2 | trompet | trompete |
| J490729 | die Lektion | B2 | lekse | mācība |
| J306877 | der Franzose | B2 | franskmann | francūzis |
| J556080 | das Kokain | B2 | kokain | kokaīns |
| J379965 | umlegen | B2 | flytta | nolikt (citādi) |
| J326100 | spanisch | B2 | spansk | spāņu |
| J380079 | herausfinden | B2 | finna ut | noskaidrot |
| J848704 | die Wanze | B2 | veggdyr | blakts |
| J776024 | die Website | B2 | nettstad | tīmekļa vietne |
| J399916 | mitfahren | B2 | sitja på | braukt līdzi |
| J918619 | griechisch | B2 | gresk | grieķu |
| J704172 | die Folter | B2 | tortur | spīdzināšana |
| J255668 | ausnutzen | B2 | utnytta | izmantot |
| J639991 | wimmern | B2 | klynka | vaidēt |
| J641431 | rauslassen | B2 | sleppa ut | izlaist ārā |
| J142637 | entspannen | B2 | slappa av | atslābināties |
| J268116 | spendieren | B2 | spandera | izmaksāt |
| J448225 | bedrohlich | B2 | trugande | draudīgs |
| J555264 | irgendwer | B2 | nokon | kāds |
| J443194 | der Liebhaber | B2 | elskar | mīlētājs |
| J446901 | der Zaun | B2 | gjerde | žogs |
| J167571 | loswerden | B2 | verta kvitt | tikt vaļā |
| J753896 | vereinen | B2 | sameina • apvienot | apvienot |
| J278264 | der Therapeut | B2 | terapeut | terapeits |
| J830288 | verschaffen | B2 | skaffa | sagādāt |
| J379574 | herumlaufen | B2 | springa rundt | staigāt apkārt |
| J643499 | auffinden | B2 | finna | atrast |
| J188967 | die Ressource | B2 | ressurs | resurss |
| J432066 | verwunden | B2 | såra | ievainot |
| J240832 | die Auszeit | B2 | pause | pārtraukums |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J162512 | hilfreich | B2 | hjelpsam | noderīgs |
| J883812 | der Zauber | B2 | trolldom | burvība |
| J626999 | der Schwachkopf | B2 | idiot | muļķis |
| J506003 | die Nachbarschaft | B2 | nabolag | apkaime |
| J565630 | der Verlass | B2 | pålitelegheit | paļaušanās |
| J187512 | besoffen | B2 | full | piedzēries |
| J332746 | fesseln | B2 | binda | sasiet |
| J665791 | vorerst | B2 | førebels | pagaidām |
| J868490 | antik | B2 | antikk | antīks |
| J238371 | bluffen | B2 | bløffa | blefot |
| J745183 | der Wolf | B2 | ulv | vilks |
| J905636 | aufdecken | B2 | avsløra | atklāt |
| J705458 | der Herzog | B2 | hertug | hercogs |
| J948623 | der Drink | B2 | drink | dzēriens |
| J228975 | ausrauben | B2 | rana | aplaupīt |
| J890612 | benommen | B2 | omtåka | apdullis |
| J144551 | die Rakete | B2 | rakett | raķete |
| J798952 | die Enge | B2 | trongt | šaurība |
| J313064 | der/das Dschungel | B2 | jungel | džungļi |
| J744615 | das Motto | B2 | motto | devīze |
| J983011 | bewaffnen | B2 | væpna | apbruņot |
| J758692 | irgendjemand | B2 | nokon | kāds |
| J916073 | herrje | B2 | du store | ak vai |
| J804720 | drauf | B2 | oppå | virsū |
| J357566 | enorm | B2 | enorm | milzīgs |
| J825139 | heutzutage | B2 | no til dags | mūsdienās |
| J391555 | die Ausschau | B2 | utkikk | raudzīšanās |
| J418422 | das Mail | B2 | e-post | e-pasts |
| J416874 | die Statue | B2 | statue | statuja |
| J997340 | ausbrechen | B2 | rømma | izbēgt |
| J749110 | aufteilen | B2 | fordela | sadalīt |
| J874613 | der Bischof | B2 | biskop | bīskaps |
| J623009 | bunkern | B2 | hamstra | uzkrāt |
| J325904 | der Sensor | B2 | sensor | sensors |
| J844864 | umbringen | B2 | drepa | nogalināt |
| J938231 | der Jeep | B2 | jeep | džips |
| J738147 | naiv | B2 | naiv | naivs |
| J963287 | der Anfall | B2 | anfall | lēkme |
| J458831 | dreckig | B2 | skitten | netīrs |
| J697042 | das Tagebuch | B2 | dagbok • dienasgrāmata | dienasgrāmata |
| J760721 | einbauen | B2 | byggja inn | iebūvēt |
| J719047 | vermasseln | B2 | øydeleggja | sabojāt |
| J862125 | ungern | B2 | nødig | negribīgi |
| J848615 | wovor | B2 | kva ... for | no kā |
| J986615 | segnen | B2 | velsigna | svētīt |
| J241129 | das Timing | B2 | timing | laika izvēle |
| J970446 | stattdessen | B2 | i stedet | tā vietā |
| J782477 | dran | B2 | på | klāt |
| J824924 | die Uhrzeit | B2 | klokkeslett | pulksteņa laiks |
| J451318 | nachsehen | B2 | sjekka | pārbaudīt |
| J338072 | die Mama | B2 | mamma | mamma |
| J337165 | zerrissen | B2 | rive sund | saplēsts |
| J150236 | ahnen | B2 | ana | nojaust |
| J719021 | hinkriegen | B2 | få til | padarīt |
| J494468 | vorfahren | B2 | køyra fram | piebraukt |
| J245342 | der Zentimeter | B2 | centimeter | centimetrs |
| J973957 | die Patrouille | B2 | patrulje | patruļa |
| J196003 | bestens | B2 | framifrå | vislabāk |
| J528280 | komplex | B2 | kompleks | komplekss |
| J285145 | hinsehen | B2 | sjå etter | paskatīties |
| J886752 | plagen | B2 | plaga | mocīt |
| J638690 | der Abschaum | B2 | avskum | padibenes |
| J555648 | profitieren | B2 | tena på | gūt labumu |
| J663889 | wonach | B2 | kva ... etter | pēc kā |
| J620496 | der Champion | B2 | romvesen | čempions |
| J876402 | letztendlich | B2 | til sjuande og sist | galu galā |
| J846076 | stellvertretend | B2 | fungerande | vietnieka |
| J806297 | einfangen | B2 | fange inn | noķert |
| J561158 | schnallen | B2 | skjøna | saprast (sarunvalodā) |
| J716175 | die Flagge | B2 | flagg | karogs |
| J350788 | das Archiv | B2 | arkiv | arhīvs |
| J597304 | widerstehen | B2 | motstå | pretoties |
| J194582 | durchstehen | B2 | koma gjennom | izturēt |
| J549748 | soweit | B2 | så vidt | ciktāl |
| J549177 | die Schublade | B2 | skuffe | atvilktne |
| J725681 | mexikanisch | B2 | meksikansk | meksikāņu |
| J843638 | einjagen | B2 | jaga | iedvest (bailes) |
| J116523 | erstklassig | B2 | førsteklasses | pirmklasīgs |
| J152188 | der Anblick | B2 | syn | skats |
| J762029 | abgefahren | B2 | sprø | traks (sarunvalodā) |
| J640601 | der Tower | B2 | kontrolltårn | vadības tornis |
| J760017 | der Spinner | B2 | tulling • trakulis | trakulis |
| J581239 | aktivieren | B2 | aktivera | aktivizēt |
| J238515 | unfassbar | B2 | ufatteleg • neaptverams | neaptverams |
| J672724 | vertreiben | B2 | fordriva | padzīt |
| J695705 | der Hintern | B2 | rumpe | dibens |
| J436949 | ausdenken | B2 | finna på | izdomāt |
| J197650 | der Abzug | B2 | frådrag | atvilkšana |
| J974161 | riskant | B2 | risikabel | riskants |
| J302672 | die Veranda | B2 | veranda | veranda |
| J923755 | die Dankbarkeit | B2 | takksemd | pateicība |
| J555943 | erschaffen | B2 | skapa | radīt |
| J249345 | der Wal | B2 | kval | valis |
| J976397 | der Freak | B2 | raring | dīvainis |
| J203205 | egoistisch | B2 | egoistisk | egoistisks |
| J661608 | der Pool | B2 | basseng | baseins |
| J637911 | ausfindig | B2 | spora opp | atrodams (ausfindig machen) |
| J122052 | der Wahnsinn | B2 | galskap • neprāts | neprāts |
| J546757 | der/das Alien | B2 | romvesen | citplanētietis |
| J770080 | der Rebell | B2 | opprørar | dumpinieks |
| J274039 | hinlegen | B2 | leggja frå seg | nolikt |
| J510933 | der Zauberer | B2 | trollmann | burvis |
| J426775 | die Kommode | B2 | kommode | kumode |
| J985291 | die Klippe | B2 | klippe | klints |
| J975013 | der Produzent | B2 | produsent | producents |
| J937279 | der/das Radar | B2 | radar | radars |
| J218237 | dramatisch | B2 | dramatisk | dramatisks |
| J114546 | der Priester | B2 | prest | priesteris |
| J497211 | der Psychiater | B2 | psykiater | psihiatrs |
| J904177 | rauskommen | B2 | koma ut | iznākt ārā |
| J767973 | beinhalten | B2 | innehalda | ietvert |
| J176966 | die Meile | B2 | mil | jūdze |
| J279093 | die Crew | B2 | mannskap | apkalpe |
| J982995 | flippen | B2 | kasta mynt | uzsist (monētu) |
| J461015 | das Quartier | B2 | losji | mītne |
| J125316 | der/das Kilo | B2 | kilo | kilograms |
| J997955 | der Flecken | B2 | flekk | traips |
| J278204 | der Ausbruch | B2 | rømming | izlaušanās |
| J404184 | hegen | B2 | næra | lolot |
| J181462 | der Whisky | B2 | whisky | viskijs |
| J416363 | anonym | B2 | anonym | anonīms |
| J227523 | vorsprechen | B2 | gå på audition • noklausīties | noklausīties (aktierim) |
| J982566 | der Leutnant | B2 | løytnant | leitnants |
| J645635 | die Karre | B2 | kjerre | vecs auto |
| J484619 | heulen | B2 | grina | raudāt |
| J257619 | irgendjemand | B2 | trollmann | kāds |
| J939111 | der Bursche | B2 | kar | puisis |
| J564182 | losgehen | B2 | byrja | sākties |
| J528033 | der Pfeil | B2 | pil | bulta |
| J311595 | talentiert | B2 | talentfull | talantīgs |
| J595982 | der Junior | B2 | junior | juniors |
| J413701 | liebevoll | B2 | kjærleg | mīlošs |
| J527793 | staatlich | B2 | statleg | valsts |
| J821363 | der Generator | B2 | generator | ģenerators |
| J172582 | wegwerfen | B2 | kasta | izmest |
| J399526 | betreten | B2 | gå inn i | ieiet |
| J259832 | freigeben | B2 | frigje | atbrīvot |
| J940934 | wozu | B2 | kvifor | kam |
| J897310 | die Perspektive | B2 | perspektiv | perspektīva |
| J363041 | die Zauberei | B2 | trolldom | burvestība |
| J241902 | die Melodie | B2 | melodi | melodija |
| J122909 | das Kompliment | B2 | kompliment | kompliments |
| J285493 | schnattern | B2 | skravla | pļāpāt |
| J986737 | der/das Safe | B2 | safe | seifs |
| J824271 | kommunizieren | B2 | kommunisera | sazināties |
| J999086 | die Fee | B2 | fe | feja |
| J368734 | die Division | B2 | divisjon | divīzija |
| J716312 | anvertrauen | B2 | betru | uzticēt |
| J172088 | psychologisch | B2 | psykologisk | psiholoģisks |
| J512733 | ausleihen | B2 | låna | aizņemties |
| J605498 | reinziehen | B2 | dra inn | ievilkt |
| J446556 | wegtreten | B2 | tre av | atkāpties |
| J370850 | rammen | B2 | ramma | ietriekties |
| J579709 | immerhin | B2 | i alle fall | tomēr |
| J613659 | das Ego | B2 | ego | ego |
| J164447 | profitieren | B2 | tena på • gūt labumu | gūt labumu |
| J735118 | anschreien | B2 | skrika til | uzkliegt |
| J619374 | der Impuls | B2 | impuls | impulss |
| J242819 | der Gouverneur | B2 | guvernør | gubernators |
| J618282 | der Sumpf | B2 | myr | purvs |
| J625853 | der Single | B2 | singel | neprecēts cilvēks |
| J437356 | das Motel | B2 | motell | motelis |
| J781180 | der Brite | B2 | brite | brits |
| J658680 | die Chemikalie | B2 | kjemikalie | ķīmiska viela |
| J122623 | der Prinz | B2 | prins | princis |
| J959842 | unterliegen | B2 | tapa | zaudēt |
| J171136 | die Kompanie | B2 | kompani | rota |
| J428664 | der Euro | B2 | euro | eiro |
| J802468 | das Universum | B2 | univers | Visums |
| J379613 | die Emotion | B2 | kjensle | emocija |
| J328019 | der Alkoholiker | B2 | alkoholikar | alkoholiķis |
| J243239 | der Kaiser | B2 | keisar | ķeizars |
| J789196 | der Spinner | B2 | tulling | trakulis |
| J795883 | unfassbar | B2 | ufatteleg | neaptverams |
| J839382 | wund | B2 | sår | ievainots |
| J409453 | fertigmachen | B2 | gjera ferdig | pabeigt |
| J628943 | klammern | B2 | klamra seg | pieķerties |
| J400766 | die Perle | B2 | perle | pērle |
| J591320 | der Berliner | B2 | teddybjørn | berlīnietis |
| J391762 | misstrauisch | B2 | mistenksam | neuzticīgs |
| J246530 | hinbringen | B2 | føra dit | aiznest |
| J403079 | die Ehrlichkeit | B2 | ærlegdom | godīgums |
| J435441 | der Zwang | B2 | tvang | piespiešana |
| J976521 | die Meile | B2 | rein | jūdze |
| J355183 | nervig | B2 | irriterande | kaitinošs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J728498 | die Mission | B2 | oppdrag | misija |
| J879458 | pur | B2 | rein | tīrs |
| J944348 | der Wurm | B2 | mark | tārps |
| J499792 | weiterhin | B2 | framleis | arī turpmāk |
| J284182 | vorerst | B2 | førebels • pagaidām | pagaidām |
| J592731 | die Option | B2 | alternativ | iespēja |
| J235951 | der Charme | B2 | sjarm | šarms |
| J259719 | hiermit | B2 | med dette | ar šo |
| J170336 | verdorben | B2 | skjemd | sabojāts |
| J568049 | der Applaus | B2 | applaus | aplausi |
| J761752 | entfernt | B2 | fjern | attāls |
| J254899 | die Wanze | B2 | mør | blakts |
| J440403 | die Funktion | B2 | funksjon | funkcija |
| J833976 | hoffnungslos | B2 | håplaus | bezcerīgs |
| J114783 | der/das Shuttle | B2 | skyttelbuss • maršruta transports | maršruta transports |
| J674865 | scannen | B2 | skanna | skenēt |
| J703660 | der Wahnsinn | B2 | galskap | neprāts |
| J611859 | aufwachsen | B2 | vokse opp | uzaugt |
| J851657 | schiefgehen | B2 | gå gale | neizdoties |
| J617720 | der Nachtisch | B2 | dessert | deserts |
| J517214 | der Kardinal | B2 | til kvarandre | kardināls |
| J430663 | logisch | B2 | logisk | loģisks |
| J987689 | erstaunlich | B2 | forbløffande | pārsteidzošs |
| J435492 | offensichtlich | B2 | openbert | acīmredzami |
| J617111 | aufwecken | B2 | kompani | pamodināt |
| J466857 | auffliegen | B2 | verta avslørt | tikt atklātam |
| J483810 | zurecht | B2 | med rette | pareizi |
| J271004 | der Herrgott | B2 | Herregud | Dievs Kungs |
| J395028 | exzellent | B2 | framifrå | izcils |
| J769059 | vornehm | B2 | fornem | cēls |
| J602398 | identisch | B2 | identisk | identisks |
| J381001 | das Dynamit | B2 | dynamitt | dinamīts |
| J459297 | durchziehen | B2 | gjennomføra | novest līdz galam |
| J813187 | definitiv | B2 | definitivt | noteikti |
| J149141 | der General | B2 | general | ģenerālis |
| J521639 | hierherkommen | B2 | koma hit | atnākt šurp |
| J211399 | diesmal | B2 | kjærleg | šoreiz |
| J827281 | die Autopsie | B2 | obduksjon | autopsija |
| J317166 | die Schenke | B2 | kro | krogs |
| J561908 | der Bischof | B2 | i staden for | bīskaps |
| J106661 | kichern | B2 | fnisa | ķiķināt |
| J995137 | igitt | B2 | æsj | fui |
| J742634 | der Spion | B2 | spion | spiegs |
| J654174 | widerfahren | B2 | henda | notikt (ar kādu) |
| J670091 | der Diener | B2 | tenar | kalps |
| J794434 | stattdessen | B2 | i staden | tā vietā |
| J717891 | die Kombination | B2 | kombinasjon | kombinācija |
| J637619 | der Hit | B2 | hit | hits |
| J822744 | reinlegen | B2 | lura | piemānīt |
| J969937 | leidenschaftlich | B2 | lidenskapleg | kaislīgs |
| J121040 | vergraben | B2 | grava ned | aprakt |
| J976339 | die Substanz | B2 | substans | viela |
| J399893 | zuliebe | B2 | for ... skuld | kāda labad |
| J425637 | der Prophet | B2 | profet | pravietis |
| J826224 | fies | B2 | slem | nejauks |
| J911840 | arabisch | B2 | arabisk | arābu |
| J786316 | obdachlos | B2 | heimlaus | bezpajumtnieks |
| J304105 | der Ranger | B2 | oppsynsmann | mežsargs |
| J655139 | aua | B2 | au | ai |
| J889481 | der/das Shuttle | B2 | skyttelbuss | maršruta transports |
| J110929 | wiederhaben | B2 | få tilbake | dabūt atpakaļ |
| J392964 | eklig | B2 | ekkel | pretīgs |
| J437673 | der Schwachsinn | B2 | tull | muļķības |
| J573493 | lausig | B2 | elendig | nožēlojams |
| J398532 | die Konzentration | B2 | konsentrasjon | koncentrēšanās |
| J948008 | herbringen | B2 | ta hit | atnest šurp |
| J790828 | der Baron | B2 | baron | barons |
| J220486 | der Pirat | B2 | pirat | pirāts |
| J467742 | bereithalten | B2 | halda klar | turēt gatavībā |
| J399199 | tragisch | B2 | tragisk | traģisks |
| J377254 | auflegen | B2 | leggja på | nolikt klausuli |
| J641427 | verleihen | B2 | låna ut | aizdot |
| J414639 | moralisch | B2 | moralsk | morāls |
| J654793 | der Cent | B2 | cent | cents |
| J451526 | der Tiger | B2 | tiger | tīģeris |
| J778419 | auftauchen | B2 | dukka opp | parādīties |
| J737273 | wovon | B2 | kva ... av | no kā |
| J118837 | zueinander | B2 | til kvarandre | vienam pret otru |
| J421367 | der Zivilist | B2 | sivilist | civiliedzīvotājs |
| J108501 | ducken | B2 | dukka seg | pieliekties |
| J951953 | hiervon | B2 | av dette | no šī |
| J235130 | ansetzen | B2 | fastsette | noteikt (laiku) |
| J940410 | der Kater | B2 | hannkatt | runcis |
| J376734 | der Thron | B2 | trone | tronis |
| J973433 | schwindlig | B2 | svimmel | reibonīgs |
| J800781 | der Knecht | B2 | dreng | kalps |
| J493911 | ermorden | B2 | myrda | noslepkavot |
| J188041 | ohnehin | B2 | uansett | tā kā tā |
| J505474 | der Cowboy | B2 | cowboy | kovbojs |
| J301027 | das Casino | B2 | kasino | kazino |
| J464229 | schmuggeln | B2 | smugla | kontrabandēt |
| J325744 | der Hai | B2 | hai | haizivs |
| J907035 | der Yankee | B2 | yankee | jenkijs |
| J137118 | eigenartig | B2 | eigenarta | savāds |
| J141039 | krass | B2 | heftig | krass |
| J914337 | christlich | B2 | kristen | kristīgs |
| J148024 | die Abreise | B2 | avreise | aizbraukšana |
| J953549 | das Exemplar | B2 | eksemplar | eksemplārs |
| J486361 | verdecken | B2 | dekkja til | aizsegt |
| J134882 | weitergeben | B2 | gje vidare | nodot tālāk |
| J881316 | vorbeischauen | B2 | stikka innom | ienākt ciemos |
| J787369 | hinrichten | B2 | avretta | sodīt ar nāvi |
| J211067 | weitergehen | B2 | gå vidare | iet tālāk |
| J501116 | geheimnisvoll | B2 | mystisk | noslēpumains |
| J703226 | der Mythos | B2 | myte | mīts |
| J422498 | der Berliner | B2 | berlinar | berlīnietis |
| J572330 | die Sicht | B2 | sikt | redzamība |
| J463436 | das Pony | B2 | ponni | ponijs |
| J614962 | die Ewigkeit | B2 | æve | mūžība |
| J250404 | der Ermittler | B2 | etterforskar | izmeklētājs |
| J686754 | der Stopp | B2 | stopp | stop |
| J598170 | vergeben | B2 | tilgje | piedot |
| J957875 | der Graf | B2 | greve | grāfs |
| J991228 | aufsteigen | B2 | stiga opp | pacelties |
| J977968 | das Segel | B2 | segl | bura |
| J588401 | ausstehen | B2 | tola | ciest |
| J319695 | das Pfund | B2 | pund | mārciņa |
| J828359 | das Autogramm | B2 | autograf | autogrāfs |
| J862935 | der Master | B2 | mastergrad | maģistra grāds |
| J203762 | die Einsamkeit | B2 | einsemd | vientulība |
| J696199 | flirten | B2 | flørta | flirtēt |
| J893300 | aufbringen | B2 | skaffe | sagādāt |
| J549105 | ruinieren | B2 | ruinera | sabojāt |
| J243237 | das Schicksal | B2 | lagnad | liktenis |
| J217556 | verflucht | B2 | forbanna | nolādēts |
| J687401 | die Version | B2 | versjon | versija |
| J709284 | vorgehen | B2 | gå fram | rīkoties |
| J751493 | der Marsch | B2 | marsj | maršs |
| J478007 | die Sirene | B2 | sirene | sirēna |
| J221866 | selbe | B2 | same | tas pats |
| J755935 | pusten | B2 | blåsa | pūst |
| J784908 | verhungern | B2 | svelta i hel | nomirt badā |
| J424450 | der Fluch | B2 | forbanning | lāsts |
| J500590 | wollen | B2 | vilja | gribēt |
| J188026 | ergehen | B2 | gå | klāties |
| J932949 | anstatt | B2 | i staden for | tā vietā |
| J502260 | durchgeknallt | B2 | sprø | sajucis |
| J291345 | ausrechnen | B2 | rekna ut | aprēķināt |
| J486991 | der Orden | B2 | orden | ordenis |
| J163914 | der Standort | B2 | plassering | atrašanās vieta |
| J839275 | vereinen | B2 | sameina | apvienot |
| J897756 | verloren | B2 | tapt | pazudis |
| J506611 | hierbleiben | B2 | bli her | palikt šeit |
| J783579 | professionell | B2 | profesjonell | profesionāls |
| J122908 | die Witwe | B2 | enkje | atraitne |
| J460057 | sehnen | B2 | lengta | ilgoties |
| J494213 | rausholen | B2 | få ut | izvilkt ārā |
| J640104 | aufwecken | B2 | vekkja | pamodināt |
| J371276 | das Tausend | B2 | tusen | tūkstotis |
| J657889 | quietschen | B2 | knirka | čīkstēt |
| J328887 | medizinisch | B2 | medisinsk | medicīnisks |
| J183141 | hopp | B2 | hopp | hop |
| J464992 | hurra | B2 | hurra | urā |
| J522230 | die Suite | B2 | suite | luksusnumurs |
| J594478 | mittlerweile | B2 | etter kvart | pa to laiku |
| J844813 | der Bandit | B2 | banditt • bandīts | bandīts |
| J356013 | der Gewinner | B2 | vinnar | uzvarētājs |
| J254125 | der Kurier | B2 | kurer | kurjers |
| J397663 | magisch | B2 | magisk | maģisks |
| J809823 | das Geschrei | B2 | skrik • kliegšana | kliegšana |
| J240389 | die Zivilisation | B2 | sivilisasjon | civilizācija |
| J875341 | himmlisch | B2 | himmelsk | debešķīgs |
| J979719 | woraus | B2 | kva ... av | no kā |
| J369733 | ihretwegen | B2 | for hennar skuld | viņas dēļ |
| J133200 | das Klo | B2 | do | tualete |
| J897011 | andermal | B2 | ein annan gong | citreiz |
| J582401 | die Ranch | B2 | ranch | rančo |
| J748133 | abschneiden | B2 | skjera av | nogriezt |
| J241417 | ernennen | B2 | utnemna | iecelt |
| J832493 | das Dinner | B2 | middag | vakariņas |
| J311215 | worauf | B2 | kva ... på | uz ko |
| J650463 | die Allianz | B2 | allianse | alianse |
| J264584 | entgehen | B2 | unngå | izvairīties |
| J985406 | keinerlei | B2 | ingen som helst | nekāds |
| J858883 | die Vision | B2 | visjon | vīzija |
| J517145 | der Football | B2 | amerikansk fotball | amerikāņu futbols |
| J587978 | schwedisch | B2 | svensk | zviedru |
| J656439 | das Finale | B2 | finale | fināls |
| J589412 | anfassen | B2 | ta på | pieskarties |
| J406612 | das Set | B2 | sett | komplekts |
| J530045 | der Abgeordneter | B2 | stortingsrepresentant | deputāts |
| J129901 | der Tumor | B2 | svulst | audzējs |
| J186092 | der Check | B2 | sjekk | pārbaude |
| J738160 | durchsuchen | B2 | gjennomsøkja | pārmeklēt |
| J766917 | irgendetwas | B2 | noko | kaut kas |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J814140 | anspannen | B2 | spenna | sasprindzināt |
| J463873 | quasi | B2 | så godt som | tā teikt |
| J388261 | voreilig | B2 | forhasta | pārsteidzīgs |
| J186420 | die Mutti | B2 | mamma | mammīte |
| J640899 | charmant | B2 | sjarmerande | burvīgs |
| J559739 | zufolge | B2 | ifølgje | saskaņā ar |
| J865696 | dastehen | B2 | stå der | stāvēt |
| J885172 | weltweit | B2 | verda over | pasaulē |
| J671986 | genetisch | B2 | genetisk | ģenētisks |
| J793145 | die Parade | B2 | parade | parāde |
| J913568 | der Japaner | B2 | japanar | japānis |
| J376396 | das Biest | B2 | beist | zvērs |
| J417475 | der Look | B2 | stil | izskats |
| J243819 | einfangen | B2 | fanga inn | noķert |
| J759460 | das Ross | B2 | ganger | zirgs |
| J996178 | die Prinzessin | B2 | prinsesse | princese |
| J434727 | lutschen | B2 | suga | sūkāt |
| J385288 | primitiv | B2 | primitiv | primitīvs |
| J501411 | dahinter | B2 | bak | aiz tā |
| J586197 | zerbrechen | B2 | gå i stykke | saplīst |
| J642882 | davonlaufen | B2 | springa sin veg | aizbēgt |
| J764484 | loslegen | B2 | setja i gang | ķerties klāt |
| J753931 | das Anzeichen | B2 | teikn | pazīme |
| J289504 | neidisch | B2 | misunneleg | skaudīgs |
| J940896 | hinkommen | B2 | koma dit | nokļūt |
| J330269 | der Helikopter | B2 | helikopter | helikopters |
| J650891 | der Tempel | B2 | tempel | templis |
| J838016 | irisch | B2 | irsk | īru |
| J234192 | die Story | B2 | historie | stāsts |
| J589648 | ausprobieren | B2 | prøva ut | izmēģināt |
| J215072 | das Zeug | B2 | greier | lietas |
| J285294 | inspirieren | B2 | inspirera | iedvesmot |
| J155836 | der Donut | B2 | smultring | virtulis |
| J652485 | das Monster | B2 | monster | briesmonis |
| J764010 | der Knall | B2 | smell | blīkšķis |
| J821300 | nee | B2 | nei | nē |
| J573922 | weswegen | B2 | kvifor | kāpēc |
| J434221 | der Transporter | B2 | varebil | furgons |
| J151985 | die Medaille | B2 | medalje | medaļa |
| J468745 | der Jet | B2 | jetfly | reaktīvā lidmašīna |
| J103287 | die Wurzel | B2 | rot | sakne |
| J572690 | wobei | B2 | der | pie kam |
| J604418 | wiehern | B2 | kneggja | zviegt |
| J383222 | klauen | B2 | stela | zagt |
| J279141 | untergehen | B2 | søkka | nogrimt |
| J421855 | der Hai | B2 | hai • haizivs | haizivs |
| J636923 | spirituell | B2 | åndeleg | garīgs |
| J430015 | nachkommen | B2 | koma etter | nākt pakaļ |
| J171505 | rummachen | B2 | klina | skūpstīties |
| J264805 | der Kram | B2 | skrot | krāmi |
| J560720 | futtern | B2 | eta | ēst (sarunvalodā) |
| J309885 | der/das Level | B2 | nivå | līmenis |
| J602907 | das Budget | B2 | budsjett | budžets |
| J530461 | beschneiden | B2 | halda saman | apgriezt |
| J242237 | deaktivieren | B2 | deaktivera | deaktivizēt |
| J260065 | winzig | B2 | bitteliten | sīks |
| J271930 | offenbaren | B2 | openberra | atklāt |
| J128896 | der Kumpel | B2 | kompis | draugs |
| J695719 | der Kommandant | B2 | kommandant | komandieris |
| J549568 | englisch | B2 | engelsk | angļu |
| J829217 | abwischen | B2 | tørka av | noslaucīt |
| J623431 | gigantisch | B2 | gigantisk | gigantisks |
| J210001 | psychisch | B2 | psykisk | psihisks |
| J400136 | die Predigt | B2 | preike | sprediķis |
| J114006 | heikel | B2 | ømtolig | delikāts |
| J468554 | die Wende | B2 | vending | pagrieziens |
| J853998 | eiskalt | B2 | iskald | ledusauksts |
| J894525 | britisch | B2 | britisk | britu |
| J647660 | russisch | B2 | russisk | krievu |
| J383035 | aushalten | B2 | halda ut | izturēt |
| J551802 | rauskriegen | B2 | finna ut | izdibināt |
| J455889 | verziehen | B2 | forvrida | saviebt (seju) |
| J734240 | aufsuchen | B2 | oppsøkja | apmeklēt |
| J579035 | beschneiden | B2 | skjera til | apgriezt |
| J988138 | der Knecht | B2 | logisk | kalps |
| J477994 | der Revolver | B2 | revolver | revolveris |
| J478704 | der Besitz | B2 | eigedom | īpašums |
| J184945 | das Echo | B2 | ekko | atbalss |
| J999207 | das Attentat | B2 | attentat | atentāts |
| J922396 | der Clown | B2 | klovn | klauns |
| J569845 | jedermann | B2 | kvar og ein | ikviens |
| J490813 | das Koma | B2 | koma | koma |
| J486867 | die Zelle | B2 | celle | kamera |
| J191583 | kontaktieren | B2 | kontakta | sazināties |
| J227137 | die Frequenz | B2 | frekvens | frekvence |
| J245499 | adoptieren | B2 | adoptera | adoptēt |
| J185295 | katholisch | B2 | katolsk | katolisks |
| J661256 | anheuern | B2 | hyra | nolīgt |
| J519495 | biologisch | B2 | biologisk | bioloģisks |
| J459029 | die Pasta | B2 | pasta | pasta (makaroni) |
| J856790 | der Feigling | B2 | feiging | gļēvulis |
| J205924 | erstechen | B2 | stikka i hel | nodurt |
| J677191 | beim | B2 | hos | pie (bei + dem) |
| J322472 | der Kardinal | B2 | kardinal | kardināls |
| J942142 | weggehen | B2 | gå bort | aiziet |
| J222264 | sexuell | B2 | seksuell | seksuāls |
| J961947 | verfehlen | B2 | bomma | netrāpīt |
| J441015 | bedauerlich | B2 | leitt | nožēlojams |
| J344164 | engagieren | B2 | engasjera | angažēt |
| J127104 | die Bestie | B2 | beist | zvērs |
| J887604 | erneut | B2 | på nytt | atkal |
| J759682 | der Schurke | B2 | skurk | nelietis |
| J908444 | der Herzinfarkt | B2 | hjarteinfarkt | infarkts |
| J540568 | weiterleben | B2 | leva vidare | dzīvot tālāk |
| J139032 | die Wirklichkeit | B2 | røyndom | īstenība |
| J618735 | der Vetter | B2 | fetter | brālēns |
| J772895 | das Experiment | B2 | eksperiment | eksperiments |
| J118250 | verbannen | B2 | forvisa | izraidīt |
| J980627 | der Segen | B2 | velsigning | svētība |
| J533922 | der Raub | B2 | ran | laupīšana |
| J363140 | die Heirat | B2 | giftarmål | laulības |
| J643565 | ausrasten | B2 | klikka | zaudēt savaldību |
| J920466 | der Eindringling | B2 | inntrengjar | iebrucējs |
| J779534 | die Mafia | B2 | mafia | mafija |
| J833691 | das Angesicht | B2 | andlet | seja |
| J829798 | runter | B2 | ned | lejā |
| J900694 | angucken | B2 | sjå på | apskatīt |
| J852567 | die Magd | B2 | tenestejente | kalpone |
| J340365 | klappern | B2 | klapra | klabēt |
| J794618 | der Flieger | B2 | fly | lidmašīna |
| J220874 | der Mandant | B2 | klient | klients (advokāta) |
| J651345 | die Staffel | B2 | sesong | sezona (seriāla) |
| J418182 | der Priester | B2 | prest • priesteris | priesteris |
| J374075 | die Formel | B2 | formel | formula |
| J931164 | die Logik | B2 | logikk | loģika |
| J171304 | klarmachen | B2 | gjera klart | izskaidrot |
| J544093 | vorwerfen | B2 | klandra | pārmest |
| J455604 | der Krieger | B2 | krigar | karotājs |
| J339413 | technisch | B2 | teknisk | tehnisks |
| J104469 | auffangen | B2 | fanga opp | noķert |
| J690147 | festnehmen | B2 | arrestera | aizturēt |
| J801854 | der Knast | B2 | fengsel | cietums |
| J440863 | bewusstlos | B2 | medvitslaus | bezsamaņā |
| J848614 | reingehen | B2 | gå inn | ieiet iekšā |
| J662837 | schubsen | B2 | dytta | pagrūst |
| J185868 | sichergehen | B2 | forsikra seg | pārliecināties |
| J488606 | bewirken | B2 | føra til | panākt |
| J434545 | aufwachsen | B2 | veksa opp | uzaugt |
| J691804 | der Whisky | B2 | puddel | viskijs |
| J635200 | der Inspektor | B2 | inspektør | inspektors |
| J816149 | der Herrscher | B2 | herskar | valdnieks |
| J310971 | wissenschaftlich | B2 | vitskapleg | zinātnisks |
| J905616 | der Astronaut | B2 | astronaut | astronauts |
| J730432 | hierbei | B2 | her | pie tam |
| J944000 | der Assistent | B2 | assistent | asistents |
| J120720 | infrage | B2 | aktuell | apšaubāms |
| J462953 | der Scherz | B2 | spøk | joks |
| J241961 | der Deal | B2 | avtale | darījums |
| J592759 | der Samurai | B2 | samurai | samurajs |
| J924840 | keineswegs | B2 | på ingen måte | nekādā ziņā |
| J506568 | die Geisel | B2 | gissel | ķīlnieks |
| J197286 | der Riese | B2 | kjempe | milzis |
| J770560 | der Krach | B2 | bråk | troksnis |
| J776321 | drunter | B2 | under | apakšā |
| J195586 | wegnehmen | B2 | ta bort | atņemt |
| J815956 | der Geier | B2 | gribb | grifs |
| J814001 | taugen | B2 | duga | derēt |
| J913286 | das Argument | B2 | argument | arguments |
| J609389 | amerikanisch | B2 | amerikansk | amerikāņu |
| J522345 | besagen | B2 | tyda | nozīmēt |
| J548079 | der Pudel | B2 | puddel | pūdelis |
| J707708 | der Butler | B2 | butlar | sulainis |
| J220974 | mitbekommen | B2 | få med seg | uztvert |
| J420829 | basieren | B2 | byggja på | balstīties |
| J745391 | vielmals | B2 | mange gonger | daudzkārt |
| J452010 | der Diamant | B2 | diamant | dimants |
| J961996 | diesmal | B2 | denne gongen | šoreiz |
| J984793 | zusammenhalten | B2 | halda saman | turēties kopā |
| J827606 | womit | B2 | kva ... med | ar ko |
| J467960 | lesbisch | B2 | lesbisk | lesbisks |
| J983329 | die Episode | B2 | episode | sērija |
| J240493 | der Dolch | B2 | dolk | duncis |
| J740012 | simpel | B2 | enkel | vienkāršs |
| J448357 | die Drohne | B2 | drone | drons |
| J313796 | das Turnier | B2 | turnering | turnīrs |
| J983482 | die Villa | B2 | villa | villa |
| J103578 | aufsetzen | B2 | ta på | uzlikt |
| J412212 | die Heiligkeit | B2 | heilagdom | svētums |
| J669194 | eingreifen | B2 | gripa inn | iejaukties |
| J961788 | der Baron | B2 | meister | barons |
| J808923 | zukommen | B2 | koma mot | tuvoties |
| J384864 | der Bock | B2 | bukk • āzis | āzis |
| J964624 | ablaufen | B2 | gå føre seg | noritēt |
| J193056 | vorsprechen | B2 | gå på audition | noklausīties (aktierim) |
| J558483 | ticken | B2 | tikka | tikšķēt |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J251511 | wehren | B2 | forsvara seg | aizstāvēties |
| J710709 | evakuieren | B2 | evakuera | evakuēt |
| J982830 | das Halloween | B2 | halloween | Helovīns |
| J297326 | der Altar | B2 | altar | altāris |
| J202097 | die Galaxie | B2 | galakse | galaktika |
| J436582 | die Legende | B2 | legende | leģenda |
| J313106 | wegkommen | B2 | koma seg bort | tikt prom |
| J471151 | hingehen | B2 | gå dit | aiziet turp |
| J255921 | der Chinese | B2 | kinesar | ķīnietis |
| J376848 | das Tagebuch | B2 | dagbok | dienasgrāmata |
| J913571 | beichten | B2 | skrifta | izsūdzēt grēkus |
| J787903 | die Strategie | B2 | strategi | stratēģija |
| J629671 | schnappen | B2 | snappa | sagrābt |
| J430833 | der Premierminister | B2 | statsminister | premjerministrs |
| J101225 | fertigmachen | B2 | banditt | pabeigt |
| J622921 | quitt | B2 | kvitt | kvit |
| J819567 | antun | B2 | gjera mot | nodarīt |
| J434757 | einzigartig | B2 | eineståande | unikāls |
| J370370 | zuschlagen | B2 | slå til | iesist |
| J154826 | der Anhang | B2 | vedlegg | pielikums |
| J564530 | flehen | B2 | trygla | lūgties |
| J922589 | die Phase | B2 | fase | fāze |
| J376067 | das Meeting | B2 | møte | sanāksme |
| J201384 | der Psychopath | B2 | psykopat | psihopāts |
| J387843 | erstmal | B2 | først | vispirms |
| J884790 | der Kommunist | B2 | kommunist | komunists |
| J766841 | die Zeremonie | B2 | seremoni | ceremonija |
| J430891 | der Knabe | B2 | gut | zēns |
| J756788 | reichlich | B2 | rikeleg | bagātīgs |
| J133420 | der Trank | B2 | trolldrikk | dzēriens |
| J380725 | erstatten | B2 | refundera | atlīdzināt |
| J549905 | die Zigarre | B2 | sigar | cigārs |
| J654771 | der Jude | B2 | jøde | ebrejs |
| J784351 | anstarren | B2 | stira på | blenzt |
| J585116 | West | B2 | vest | rietumi |
| J879520 | infizieren | B2 | smitta | inficēt |
| J401509 | wiedererkennen | B2 | kjenna att | atpazīt |
| J266313 | der Henker | B2 | bøddel | bende |
| J313781 | der Engel | B2 | engel | eņģelis |
| J776006 | das Anwesen | B2 | eigedom | muiža |
| J949500 | die Bande | B2 | bande | banda |
| J558378 | rumlaufen | B2 | gå rundt | staigāt apkārt |
| J295036 | das Profil | B2 | profil | profils |
| J776436 | italienisch | B2 | italiensk | itāļu |
| J560143 | entschieden | B2 | bestemt | apņēmīgs |
| J248593 | einbringen | B2 | innbringa | ienest |
| J481473 | zerbrechen | B2 | preike | saplīst |
| J635499 | das Outfit | B2 | antrekk | tērps |
| J483606 | der Sektor | B2 | sektor | sektors |
| J140839 | ansonsten | B2 | elles | citādi |
| J619437 | aufgrund | B2 | på grunn av | sakarā ar |
| J963279 | rausgehen | B2 | gå ut | iziet ārā |
| J283177 | der Ritter | B2 | riddar | bruņinieks |
| J730650 | zusammenbrechen | B2 | bryta saman | sabrukt |
| J706887 | verfluchen | B2 | forbanna | nolādēt |
| J998469 | fernhalten | B2 | halda unna | turēt pa gabalu |
| J694100 | einmalig | B2 | eineståande | vienreizējs |
| J852350 | das Budget | B2 | stela | budžets |
