# UZDEVUMS: zviedru (SV) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/sv.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — ZVIEDRU (SV).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme bez „att”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J685707 | der Familienname | A1 | efternamn | uzvārds |
| J300212 | abfliegen | A1 | flyga iväg | izlidot |
| J979302 | der Geburtsort | A1 | födelseort | dzimšanas vieta |
| J343356 | der Test | A1 | test | tests |
| J792986 | das Fahrrad | A1 | cykel | velosipēds |
| J451049 | die Aussage | A1 | uttalande | apgalvojums |
| J497275 | daneben | A1 | bredvid | blakus |
| J710678 | die Freizeit | A1 | fritid | brīvais laiks |
| J989609 | kriegen | A1 | få | dabūt |
| J642409 | möchten | A1 | vilja | vēlēties |
| J802333 | Mexiko | A1 | Mexiko | Meksika |
| J523698 | der Vermieter | A1 | hyresvärd | izīrētājs |
| J158616 | die Hausaufgabe | A1 | läxa | mājasdarbs |
| J373362 | der/die Deutsche | A1 | tysk | vācietis |
| J262875 | minus | A1 | minus | mīnus |
| J976360 | die Auskunft | A1 | upplysning | uzziņa |
| J787879 | das Geburtsjahr | A1 | födelseår | dzimšanas gads |
| J542107 | die Wohnung | A1 | lägenhet | dzīvoklis |
| J513938 | geöffnet | A1 | öppen | atvērts |
| J512810 | geschlossen | A1 | stängd | slēgts |
| J654282 | hallo | A1 | hej | sveiki |
| J437318 | mitkommen | A1 | följa med | nākt līdzi |
| J737015 | später | A1 | senare | vēlāk |
| J199451 | buchstabieren | A1 | stava | nosaukt pa burtiem |
| J869866 | mitbringen | A1 | ta med | atnest līdzi |
| J235090 | wohnen | A1 | bo | dzīvot |
| J994316 | die Papiere | A1 | papper | dokumenti |
| J408261 | die Oma | A1 | mormor | vecmāmiņa |
| J901713 | der Arbeitsplatz | A1 | arbetsplats | darbavieta |
| J260572 | das Ausland | A1 | utlandet | ārzemes |
| J124290 | duschen | A1 | duscha | iet dušā |
| J330255 | das Frühjahr | A1 | vår | pavasaris |
| J817514 | der Mexikaner | A1 | mexikan | meksikānis |
| J123483 | der Hausmann | A1 | hemmaman | mājsaimnieks |
| J130843 | der Ausflug | A1 | utflykt | ekskursija |
| J384939 | das Studium | A1 | studier | studijas |
| J283197 | der Finne | A1 | finländare | soms |
| J548811 | die Disco | A1 | disco | diskotēka |
| J698073 | der Verkäufer | A1 | försäljare • pārdevējs | pārdevējs |
| J546131 | circa | A1 | cirka | apmēram |
| J195376 | das Hobby | A1 | hobby | hobijs |
| J360973 | danke | A1 | tack | paldies |
| J131824 | woher | A1 | varifrån | no kurienes |
| J414445 | der Geburtsort | A1 | bredvid | dzimšanas vieta |
| J266133 | der Türke | A1 | turk | turks |
| J665176 | Finnland | A1 | Finland | Somija |
| J968133 | das Baby | A1 | spädbarn | zīdainis |
| J904948 | wunderbar | A1 | underbar | brīnišķīgs |
| J554536 | ausmachen | A1 | stänga av | izslēgt |
| J129555 | der Ausländer | A1 | utlänning | ārzemnieks |
| J430051 | das Praktikum | A1 | praktik | prakse |
| J662588 | das Apartment | A1 | lägenhet | apartaments |
| J577502 | die Entschuldigung | A1 | ursäkt | atvainošanās |
| J877210 | das Einzelzimmer | A1 | enkelrum | vienvietīgs numurs |
| J104321 | ankreuzen | A1 | kryssa i | atzīmēt ar krustiņu |
| J713247 | die Praxis | A1 | mottagning | ārsta prakse |
| J592973 | der Ausgang | A1 | utgång | izeja |
| J590713 | Deutschland | A1 | Tyskland | Vācija |
| J532434 | der/die Erwachsene | A1 | vuxen | pieaugušais |
| J701945 | aussehen | A1 | se ut | izskatīties |
| J998886 | die Zeitung | A1 | tidning | avīze |
| J304495 | die Ansage | A1 | meddelande | paziņojums |
| J679782 | die Fahrkarte | A1 | biljett | braukšanas biļete |
| J814763 | der Verkäufer | A1 | försäljare | pārdevējs |
| J555948 | wohin | A1 | Hvorhen | uz kurieni |
| J152415 | die Durchsage | A1 | högtalarmeddelande | paziņojums pa skaļruni |
| J901624 | überweisen | A1 | överföra | pārskaitīt |
| J378204 | das Doppelzimmer | A1 | dubbelrum | divvietīgs numurs |
| J773550 | die Ehefrau | A1 | hustru | sieva |
| J778916 | wohin | A1 | vart | uz kurieni |
| J736813 | die Woche | A1 | vecka | nedēļa |
| J134121 | einkaufen | A1 | handla | iepirkties |
| J776663 | das Wort | A1 | ord | vārds |
| J256750 | wir | A1 | vi | mēs |
| J855290 | zahlen | A1 | betala | maksāt |
| J315439 | tschüss | A1 | hej då | atā |
| J969316 | man | A1 | man | (vispārīgs teikuma priekšmets) |
| J122389 | Finnland | A1 | Finland • Somija | Somija |
| J654514 | der Ehemann | A1 | make | vīrs |
| J219108 | die Finnin | A1 | finländska | soma |
| J715984 | der Opa | A1 | morfar | vectētiņš |
| J802085 | plus | A1 | plus | plus |
| J917711 | ausfüllen | A1 | fylla i | aizpildīt |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J814442 | der Sportplatz | A2 | idrottsplats | sporta laukums |
| J987177 | die Nudel | A2 | nudel | nūdele |
| J164434 | viermal | A2 | fyra gånger | četras reizes |
| J494848 | der Wunsch | A2 | önskan | vēlēšanās |
| J271751 | das Taschengeld | A2 | fickpengar | kabatas nauda |
| J340768 | der Hamburger | A2 | hamburgare | hamburgers |
| J306891 | beenden | A2 | avsluta | pabeigt |
| J478968 | komisch | A2 | konstig | dīvains |
| J984293 | Österreich | A2 | Österrike | Austrija |
| J600558 | die Baustelle | A2 | byggarbetsplats | būvlaukums |
| J239584 | online | A2 | online | tiešsaistē |
| J189320 | das Zelt | A2 | tält | telts |
| J602188 | basteln | A2 | pyssla | meistarot |
| J972260 | der Winter | A2 | vinter | ziema |
| J200170 | die Grippe | A2 | influensa | gripa |
| J139385 | der Arbeitstag | A2 | arbetsdag | darbdiena |
| J226468 | der Ehepartner | A2 | make | laulātais draugs |
| J235345 | raus | A2 | ut | ārā |
| J546207 | die Ampel | A2 | trafikljus | luksofors |
| J520304 | das Wohnzimmer | A2 | vardagsrum | dzīvojamā istaba |
| J295677 | der/das Blog | A2 | blogg | blogs |
| J775988 | der Workshop | A2 | workshop | darbnīca |
| J699503 | das Quiz | A2 | frågesport | viktorīna |
| J218425 | surfen | A2 | surfa | sērfot |
| J220162 | mittwochs | A2 | på onsdagar • trešdienās | trešdienās |
| J591357 | wenigstens | A2 | åtminstone | vismaz |
| J488774 | der Angestellter | A2 | anställd | darbinieks |
| J818776 | das Team | A2 | lag | komanda |
| J660503 | der Fahrplan | A2 | tidtabell | kustības saraksts |
| J329908 | ausgehen | A2 | At gå ud | iziet (izklaidēties) |
| J669668 | die Geldbörse | A2 | plånbok | maks |
| J646110 | der Polizist | A2 | polis | policists |
| J359572 | mittwochs | A2 | på onsdagar | trešdienās |
| J703891 | stressig | A2 | stressig | saspringts |
| J843682 | der Supermarkt | A2 | stormarknad | lielveikals |
| J558136 | luxemburgisch | A2 | luxemburgsk | luksemburgiešu |
| J701022 | schweizerisch | A2 | schweizisk | šveiciešu |
| J468813 | samstags | A2 | på lördagar | sestdienās |
| J983673 | dienstags | A2 | på tisdagar | otrdienās |
| J659963 | der Name | A2 | namn | vārds (personas) |
| J237565 | der/das Laptop | A2 | bärbar dator | klēpjdators |
| J736595 | das Produkt | A2 | produkt | produkts |
| J101949 | der Handwerker | A2 | hantverkare | amatnieks |
| J706539 | ausruhen | A2 | vila sig | atpūsties |
| J391297 | als | A2 | som | kā |
| J853078 | aufregend | A2 | spännande | aizraujošs |
| J937070 | der Luxemburger | A2 | luxemburgare | luksemburgietis |
| J577948 | auspacken | A2 | packa upp | izsaiņot |
| J269404 | der Techniker | A2 | tekniker | tehniķis |
| J587633 | das Rezept | A2 | recept | recepte |
| J374180 | blöd | A2 | dum | stulbs |
| J340942 | vorher | A2 | innan | iepriekš |
| J741190 | freitags | A2 | på fredagar | piektdienās |
| J543291 | leidtun | A2 | beklaga | būt žēl |
| J517346 | nächste | A2 | nästa | nākamais |
| J439776 | der Mechaniker | A2 | mekaniker | mehāniķis |
| J174315 | der Rundgang | A2 | rundtur | apskates gājiens |
| J846613 | das Tablet | A2 | surfplatta | planšetdators |
| J510201 | der Babysitter | A2 | barnvakt | aukle |
| J901696 | das Festival | A2 | festival | festivāls |
| J388829 | fotografieren | A2 | fotografera | fotografēt |
| J866487 | die Wurst | A2 | korv | desa |
| J358587 | Europa | A2 | Europa | Eiropa |
| J894019 | vorn | A2 | framme | priekšā |
| J333227 | österreichisch | A2 | korv | austriešu |
| J885321 | preiswert | A2 | prisvärd | izdevīgs |
| J606464 | typisch | A2 | typisk | tipisks |
| J831718 | zeigen | A2 | visa | rādīt |
| J938698 | ausgeben | A2 | spendera | tērēt |
| J622724 | donnerstags | A2 | på torsdagar | ceturtdienās |
| J631923 | der Fotoapparat | A2 | kamera | fotoaparāts |
| J658763 | der Star | A2 | stjärna | zvaigzne |
| J149999 | die Kenntnisse | A2 | kunskaper | zināšanas |
| J172653 | diskutieren | A2 | diskutera | diskutēt |
| J425028 | chatten | A2 | chatta | čatot |
| J883038 | romantisch | A2 | romantisk | romantisks |
| J422930 | die Reinigung | A2 | kemtvätt | ķīmiskā tīrītava |
| J564542 | Luxemburg | A2 | Luxemburg | Luksemburga |
| J586208 | renovieren | A2 | renovera | remontēt |
| J200532 | kontrollieren | A2 | kontrollera | pārbaudīt |
| J276131 | das Poster | A2 | affisch | plakāts |
| J753556 | beantworten | A2 | besvara | atbildēt |
| J936618 | der Krimi | A2 | deckare | detektīvfilma |
| J193104 | die Zeitschrift | A2 | tidskrift | žurnāls |
| J292910 | das Zentrum | A2 | centrum | centrs |
| J539727 | der Schweizer | A2 | schweizare | šveicietis |
| J930583 | ausgehen | A2 | gå ut | iziet (izklaidēties) |
| J173055 | österreichisch | A2 | österrikisk | austriešu |
| J130418 | planen | A2 | planera | plānot |
| J866476 | super | A2 | super | lielisks |
| J696567 | das Schlafzimmer | A2 | sovrum | guļamistaba |
| J371350 | der Motorroller | A2 | skoter | motorollers |
| J163313 | die Wolke | A2 | moln | mākonis |
| J458243 | wünschen | A2 | önska | vēlēt |
| J277776 | die Fundsachen | A2 | hittegods | atrastās mantas |
| J315199 | der Club | A2 | klubb | klubs |
| J789773 | das Radio | A2 | radio | radio |
| J799382 | der Umzug | A2 | flyttning | pārcelšanās |
| J901820 | sympathisch | A2 | sympatisk | simpātisks |
| J695679 | das Projekt | A2 | projekt | projekts |
| J499328 | das Konzert | A2 | konsert | koncerts |
| J351434 | der Krimi | A2 | sjuksköterska | detektīvfilma |
| J309726 | der Österreicher | A2 | österrikare | austrietis |
| J421682 | die Verspätung | A2 | försening | kavēšanās |
| J479785 | der Stadtplan | A2 | stadskarta | pilsētas plāns |
| J949297 | der Zahn | A2 | tand | zobs |
| J109398 | wirklich | A2 | verkligen | tiešām |
| J707532 | die Zahl | A2 | tal | skaitlis |
| J915923 | der/das Link | A2 | länk | saite |
| J260515 | hoffentlich | A2 | förhoppningsvis | cerams |
| J791068 | die Gabel | A2 | gaffel | dakša |
| J817403 | sportlich | A2 | sportig | sportisks |
| J754747 | nebenan | A2 | bredvid | blakus |
| J510364 | der Auszubildender | A2 | lärling | māceklis |
| J528048 | der Witz | A2 | skämt | joks |
| J986760 | montags | A2 | på måndagar | pirmdienās |
| J522662 | die Reinigung | A2 | Renseri | ķīmiskā tīrītava |
| J666359 | die Ahnung | A2 | aning | nojauta |
| J956348 | buchen | A2 | boka | rezervēt |
| J145648 | die Ermäßigung | A2 | rabatt | atlaide |
| J792692 | witzig | A2 | rolig | asprātīgs |
| J229662 | die Suppe | A2 | soppa | zupa |
| J599916 | außer | A2 | utom | izņemot |
| J327833 | der Krankenpfleger | A2 | sjuksköterska | medbrālis |
| J388780 | der Zettel | A2 | lapp | zīmīte |
| J407297 | das Taschengeld | A2 | fickpengar • kabatas nauda | kabatas nauda |
| J216627 | der Tipp | A2 | tips | padoms |
| J293458 | die Süßigkeiten | A2 | sötsaker | saldumi |
| J257029 | fantastisch | A2 | fantastisk | fantastisks |
| J336412 | sonntags | A2 | på söndagar | svētdienās |
| J962345 | die Ausbildung | A2 | utbildning | izglītība |
| J434029 | das Stockwerk | A2 | våning | stāvs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J740585 | die Halbpension | B1 | halvpension | pusiepansija |
| J955987 | zugänglich | B1 | tillgänglig | pieejams |
| J463183 | der Ukrainer | B1 | ukrainare | ukrainis |
| J357273 | die Schulden | B1 | skulder | parādi |
| J906921 | googeln | B1 | googla | meklēt Google |
| J190783 | das Wörterbuch | B1 | ordbok | vārdnīca |
| J326938 | präsentieren | B1 | presentera | prezentēt |
| J717090 | die Zustimmung | B1 | samtycke | piekrišana |
| J802708 | ausländisch | B1 | utländsk | ārzemju |
| J656325 | der Beleg | B1 | kvitto | čeks |
| J533149 | ausrichten | B1 | framföra | nodot (ziņu) |
| J455267 | ausschließen | B1 | utesluta | izslēgt |
| J444903 | der Rabatt | B1 | rabatt | atlaide |
| J771819 | die Fußgängerzone | B1 | gågata | gājēju zona |
| J670866 | das Netzwerk | B1 | nätverk | tīkls |
| J728986 | die Überstunde | B1 | Overarbejdstime | virsstunda |
| J341463 | die Überweisung | B1 | överföring | pārskaitījums |
| J253365 | wahnsinnig | B1 | galen | traks |
| J983698 | die City | B1 | city | pilsētas centrs |
| J847340 | die Tradition | B1 | tradition | tradīcija |
| J197625 | stilistisch | B1 | stilistisk | stilistisks |
| J452958 | das Mobiltelefon | B1 | mobiltelefon | mobilais tālrunis |
| J136660 | traditionell | B1 | traditionell | tradicionāls |
| J485431 | befriedigend | B1 | stå fast | apmierinošs |
| J850954 | zahlreich | B1 | talrik | daudzi |
| J458395 | vormittags | B1 | sår | priekšpusdienā |
| J661081 | aufschreiben | B1 | skriva upp | pierakstīt |
| J496121 | anschließen | B1 | ansluta | pieslēgt |
| J374926 | die Türkei | B1 | Turkiet | Turcija |
| J608531 | anschnallen | B1 | spänna fast sig | piesprādzēties |
| J252171 | der Wohnsitz | B1 | hemvist | dzīvesvieta (deklarētā) |
| J613415 | der Snack | B1 | mellanmål | uzkoda |
| J758864 | die Badewanne | B1 | badkar | vanna |
| J925121 | gucken | B1 | titta | skatīties |
| J288776 | hochladen | B1 | ladda upp | augšupielādēt |
| J999238 | anhaben | B1 | ha på sig | būt mugurā |
| J381555 | betrunken | B1 | full | piedzēries |
| J529462 | das Abo | B1 | prenumeration | abonements |
| J716901 | die Show | B1 | show | šovs |
| J736864 | die Theorie | B1 | teori | teorija |
| J214601 | außen | B1 | utanför | ārpusē |
| J611830 | die Überzeugung | B1 | övertygelse | pārliecība |
| J707068 | der Lerner | B1 | inlärare | apguvējs |
| J864887 | der Strafzettel | B1 | parkeringsböter | soda kvīts |
| J862304 | twittern | B1 | twittra | tvītot |
| J994782 | spätestens | B1 | senast | vēlākais |
| J274061 | das Modul | B1 | modul | modulis |
| J833418 | der Antwortbogen | B1 | svarsblankett | atbilžu lapa |
| J242496 | die Wanderung | B1 | vandring | pārgājiens |
| J971849 | das Cola | B1 | cola | kola |
| J907822 | die Annonce | B1 | annons | sludinājums |
| J622650 | feststehen | B1 | stå fast | būt noteiktam |
| J893069 | konservativ | B1 | konservativ | konservatīvs |
| J220415 | das Haustier | B1 | husdjur | mājdzīvnieks |
| J197632 | der/die Tote | B1 | död | mirušais |
| J951847 | das Haustier | B1 | dvd | mājdzīvnieks |
| J782219 | das Waschmittel | B1 | tvättmedel | mazgāšanas līdzeklis |
| J508244 | gewöhnt | B1 | van | pieradis |
| J239119 | Wunder | B1 | under | brīnums |
| J735223 | operieren | B1 | operera | operēt |
| J708331 | die Wirkung | B1 | verkan | iedarbība |
| J633822 | zuschauen | B1 | titta på | skatīties |
| J796984 | sinnvoll | B1 | nedåt | jēgpilns |
| J701121 | der Profisportler | B1 | professionell idrottare | profesionāls sportists |
| J267019 | abwaschen | B1 | diska | mazgāt traukus |
| J109640 | die Plattform | B1 | Platform | platforma |
| J973844 | die Zweitsprache | B1 | krav | otrā valoda |
| J462885 | digital | B1 | digital | digitāls |
| J789336 | die Betreuung | B1 | omsorg | aprūpe |
| J434563 | theoretisch | B1 | teoretisk | teorētisks |
| J165472 | die Ausgabe | B1 | utgåva | izdevums |
| J261196 | die Zeugin | B1 | vittne | lieciniece |
| J281615 | ängstlich | B1 | ängslig | bailīgs |
| J778027 | rechtlich | B1 | juridisk | juridisks |
| J888660 | der Einbruch | B1 | inbrott | ielaušanās |
| J110260 | ungewöhnlich | B1 | ovanlig | neparasts |
| J679929 | die Forderung | B1 | krav | prasība |
| J123597 | Daten | B1 | data | dati |
| J592417 | die Umfrage | B1 | enkät | aptauja |
| J409732 | wütend | B1 | rasande | nikns |
| J244227 | alternativ | B1 | alternativ | alternatīvs |
| J907590 | soviel | B1 | såvitt | cik |
| J670287 | jeweils | B1 | varje gång | katrreiz |
| J914278 | hupen | B1 | tuta | taurēt |
| J358869 | der Gehsteig | B1 | trottoar | ietve |
| J620931 | zukünftig | B1 | framtida | nākotnes |
| J232968 | minimal | B1 | minimal | minimāls |
| J155017 | nirgendwo | B1 | ingenstans | nekur |
| J901578 | die Forschung | B1 | forskning | pētniecība |
| J692448 | die Veranstaltung | B1 | evenemang | pasākums |
| J839255 | abbiegen | B1 | svänga | nogriezties |
| J390425 | die Klassenarbeit | B1 | prov | kontroldarbs |
| J724905 | anschaffen | B1 | skaffa | iegādāties |
| J307457 | der Einbrecher | B1 | inbrottstjuv | kramplauzis |
| J899723 | der/das Plastik | B1 | plast | plastmasa |
| J155536 | korrigieren | B1 | rätta | labot |
| J477904 | der Verbrecher | B1 | brottsling | noziedznieks |
| J755201 | die Broschüre | B1 | broschyr | brošūra |
| J524688 | der Alltag | B1 | vardag | ikdiena |
| J250454 | die Fortbildung | B1 | fortbildning | kvalifikācijas celšana |
| J461211 | das Hilfsmittel | B1 | hjälpmedel | palīglīdzeklis |
| J640481 | die Methode | B1 | metod | metode |
| J230056 | flexibel | B1 | flexibel | elastīgs |
| J216864 | der Schreck | B1 | skräck | izbīlis |
| J482443 | ernsthaft | B1 | allvarlig | nopietns |
| J910703 | die Konkurrenz | B1 | konkurrens | konkurence |
| J556852 | maximal | B1 | högst | maksimāli |
| J172447 | die Akademie | B1 | akademi | akadēmija |
| J150196 | türkisch | B1 | turkisk | turku |
| J689100 | ausreichen | B1 | räcka | pietikt |
| J929699 | der Radfahrer | B1 | cyklist | velosipēdists |
| J602375 | die Mahnung | B1 | påminnelse | atgādinājums (par parādu) |
| J747589 | verschmutzen | B1 | förorena | piesārņot |
| J870301 | die Mobilität | B1 | rörlighet | mobilitāte |
| J130449 | verpflegen | B1 | förpläga | ēdināt |
| J654955 | das Müsli | B1 | müsli | musli |
| J999969 | das Verständnis | B1 | förståelse | sapratne |
| J851918 | der Lift | B1 | hiss | lifts |
| J816504 | kaputtmachen | B1 | förstöra | salauzt |
| J631281 | die Vermietung | B1 | uthyrning | izīrēšana |
| J267795 | der Kunststoff | B1 | plast | plastmasa |
| J743262 | die Jugendherberge | B1 | vandrarhem | jauniešu viesnīca |
| J196614 | der Ausdruck | B1 | uttryck | izteiciens |
| J691329 | tanken | B1 | tanka | uzpildīt degvielu |
| J499561 | der Azubi | B1 | lärling | māceklis |
| J709738 | einschließlich | B1 | inklusive | ieskaitot |
| J466406 | schick | B1 | snygg | elegants |
| J755435 | der Spot | B1 | reklamfilm | reklāmas klips |
| J137993 | tippen | B1 | skriva | rakstīt (uz tastatūras) |
| J275668 | die Unterhaltung | B1 | samtal | saruna |
| J164864 | die Aushilfe | B1 | vikarie | palīgstrādnieks |
| J738326 | der Geldautomat | B1 | bankomat | bankomāts |
| J459031 | die Einzahlung | B1 | insättning | iemaksa |
| J228072 | das Erlebnis | B1 | upplevelse | piedzīvojums |
| J874414 | die Fortsetzung | B1 | fortsättning | turpinājums |
| J922714 | farbig | B1 | färgglad | krāsains |
| J313976 | überprüfen | B1 | kontrollera | pārbaudīt |
| J425805 | live | B1 | direkt | tiešraidē |
| J900533 | der Bundesrat | B1 | förbundsråd | Bundesrāts |
| J288588 | wohl | B1 | nog | laikam |
| J424880 | ausdrucken | B1 | skriva ut | izdrukāt |
| J838416 | zugehen | B1 | gå till | notikt |
| J126866 | die Versichertenkarte | B1 | försäkringskort | apdrošināšanas karte |
| J490442 | Schweiz | B1 | Schweiz | Šveice |
| J391833 | die Infektion | B1 | infektion | infekcija |
| J828356 | worüber | B1 | vad ... om | par ko |
| J981402 | virtuell | B1 | virtuell | virtuāls |
| J862211 | die Milliarde | B1 | miljard | miljards |
| J448233 | fair | B1 | rättvis | godīgs |
| J897923 | die Mülltonne | B1 | soptunna | atkritumu konteiners |
| J271050 | die Kommunikation | B1 | kommunikation | saziņa |
| J235342 | die Distanz | B1 | avstånd | attālums |
| J258095 | dauernd | B1 | ständigt • nepārtraukti | nepārtraukti |
| J183389 | aufwachen | B1 | vakna | pamosties |
| J861829 | zuständig | B1 | ansvarig | atbildīgs |
| J364328 | das Jahrtausend | B1 | årtusende | gadu tūkstotis |
| J521179 | zerstören | B1 | förstöra | iznīcināt |
| J586666 | das Abonnement | B1 | prenumeration | abonements |
| J735681 | die Rückmeldung | B1 | återkoppling | atgriezeniskā saite |
| J468577 | der Friede | B1 | fred | miers |
| J958190 | genauso | B1 | lika | tieši tāpat |
| J324916 | die Integration | B1 | integration | integrācija |
| J768264 | interkulturell | B1 | interkulturell | starpkultūru |
| J603881 | die Zahncreme | B1 | tandkräm | zobu pasta |
| J601364 | die Teilzeit | B1 | deltid | nepilna slodze |
| J667582 | die Gitarre | B1 | gitarr | ģitāra |
| J238411 | vorhaben | B1 | ha för avsikt | plānot |
| J952928 | das Sandwich | B1 | smörgås | sviestmaize |
| J947699 | ausschließlich | B1 | uteslutande | tikai |
| J171307 | die Qualifikation | B1 | kvalifikation | kvalifikācija |
| J991257 | die Erhöhung | B1 | höjning | paaugstinājums |
| J429282 | die Vermittlung | B1 | förmedling | starpniecība |
| J920776 | der/das Terminal | B1 | terminal | terminālis |
| J771396 | absolut | B1 | absolut | absolūti |
| J635820 | städtisch | B1 | kommunal | pilsētas |
| J276956 | die Enttäuschung | B1 | besvikelse | vilšanās |
| J983749 | das Trinkgeld | B1 | dricks | dzeramnauda |
| J943387 | der Einfall | B1 | infall | ideja |
| J763789 | der Unternehmer | B1 | företagare | uzņēmējs |
| J645775 | die Zutaten | B1 | ingredienser | sastāvdaļas |
| J111383 | zuordnen | B1 | tilldela | piekārtot |
| J725480 | das Dessert | B1 | efterrätt | deserts |
| J674222 | chic | B1 | elegant | elegants |
| J842663 | das Kraftfahrzeug | B1 | motorfordon | mehāniskais transportlīdzeklis |
| J862744 | der Profi | B1 | proffs | profesionālis |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J340481 | erkältet | B1 | förkyld | saaukstējies |
| J904427 | der Knödel | B1 | klimp | klimpa |
| J594223 | vorne | B1 | framtill | priekšā |
| J503182 | speziell | B1 | speciell | īpašs |
| J518898 | das Tennis | B1 | tennis | teniss |
| J753783 | das Steak | B1 | biff | steiks |
| J799374 | ausreichend | B1 | tillräcklig | pietiekams |
| J627293 | die Feuerwehr | B1 | brandkår | ugunsdzēsēji |
| J386041 | die Mittelschule | B1 | mellanstadium | vidusskola |
| J492158 | statistisch | B1 | tilltala | statistisks |
| J566124 | die Lehrstelle | B1 | lärlingsplats | mācekļa vieta |
| J182081 | reduzieren | B1 | minska | samazināt |
| J760132 | das Lexikon | B1 | uppslagsverk | enciklopēdija |
| J918791 | die Mathe | B1 | matte | matemātika |
| J593286 | die Therapie | B1 | terapi | terapija |
| J236416 | die Uniform | B1 | uniform | uniforma |
| J704368 | der Transport | B1 | transport | transports |
| J719982 | der Anrufbeantworter | B1 | telefonsvarare | automātiskais atbildētājs |
| J887224 | hinterher | B1 | efteråt | pēc tam |
| J491733 | anerkennen | B1 | erkänna | atzīt |
| J662904 | schminken | B1 | sminka sig | grimēties |
| J492200 | sinnvoll | B1 | meningsfull | jēgpilns |
| J992514 | sodass | B1 | så att | tā ka |
| J276404 | die Betriebsrätin | B1 | ledamot i företagsrådet | uzņēmuma padomes locekle |
| J394557 | konsumieren | B1 | konsumera | patērēt |
| J537628 | der Pfleger | B1 | vårdare | kopējs |
| J634493 | der Hersteller | B1 | tillverkare | ražotājs |
| J801336 | das Forum | B1 | diskotek | forums |
| J550302 | der Laster | B1 | lastbil | kravas automašīna |
| J748853 | vermissen | B1 | sakna | ilgoties |
| J808016 | das Souvenir | B1 | souvenir | suvenīrs |
| J195327 | bloggen | B1 | blogga | rakstīt blogu |
| J877037 | sämtliche | B1 | samtliga | visi |
| J434609 | das Golf | B1 | golf | golfs |
| J653039 | die Wissenschaft | B1 | vetenskap | zinātne |
| J575889 | die Kindertagesstätte | B1 | förskola | bērnudārzs |
| J966729 | die Couch | B1 | soffa | dīvāns |
| J274703 | gleichfalls | B1 | detsamma | tāpat arī jums |
| J362339 | garantieren | B1 | garantera | garantēt |
| J304337 | die Fantasie | B1 | fantasi | fantāzija |
| J655903 | der Architekt | B1 | arkitekt | arhitekts |
| J694354 | voraussichtlich | B1 | förmodligen | paredzams |
| J948051 | der Zeitpunkt | B1 | tidpunkt | brīdis |
| J419955 | zentral | B1 | central | centrāls |
| J876065 | die Kneipe | B1 | krog | krogs |
| J695655 | das Zeichen | B1 | tecken | zīme |
| J651046 | dekorieren | B1 | dekorera | dekorēt |
| J844534 | tagsüber | B1 | under dagen | dienā |
| J895249 | die Steckdose | B1 | eluttag | kontaktligzda |
| J313373 | okay | B1 | okej | labi |
| J273594 | googeln | B1 | alfabet | meklēt Google |
| J871561 | umso | B1 | desto | jo |
| J538034 | realistisch | B1 | realistisk | reālistisks |
| J148500 | das Amt | B1 | myndighet | iestāde |
| J406129 | inklusive | B1 | inklusive | ieskaitot |
| J137569 | das Smartphone | B1 | smarttelefon | viedtālrunis |
| J380811 | der Tourismus | B1 | turism | tūrisms |
| J109404 | Ostsee | B1 | Östersjön | Baltijas jūra |
| J872776 | der Wirt | B1 | krögare | krodzinieks |
| J813332 | der Akku | B1 | batteri | akumulators |
| J610000 | cool | B1 | cool | forši |
| J722903 | viertens | B1 | för det fjärde | ceturtkārt |
| J837505 | der Moderator | B1 | programledare | vadītājs (raidījuma) |
| J289356 | die Migration | B1 | migration | migrācija |
| J633332 | die Sauce | B1 | sås | mērce |
| J651762 | die Bestätigung | B1 | bekräftelse | apstiprinājums |
| J400496 | fällig | B1 | förfallen | maksājams |
| J440171 | entsorgen | B1 | kassera | utilizēt |
| J972127 | der Zeuge | B1 | vittne | liecinieks |
| J326000 | die Fitness | B1 | fitness | fitness |
| J987972 | das Smartphone | B1 | Smartphone | viedtālrunis |
| J400435 | der Anspruch | B1 | anspråk | prasība |
| J263945 | mittags | B1 | vid lunchtid | pusdienlaikā |
| J206602 | ansprechen | B1 | tilltala | uzrunāt |
| J975261 | der Anbieter | B1 | leverantör | pakalpojumu sniedzējs |
| J766060 | die Realität | B1 | verklighet | realitāte |
| J498067 | taub | B1 | döv | kurls |
| J667029 | jederzeit | B1 | när som helst | jebkurā laikā |
| J940354 | anzeigen | B1 | anmäla | ziņot (policijai) |
| J438244 | die Struktur | B1 | struktur | struktūra |
| J589211 | die Ausfahrt | B1 | avfart | izbrauktuve |
| J613449 | die Berufsschule | B1 | yrkesskola | arodskola |
| J578459 | die Bedienungsanleitung | B1 | bruksanvisning | lietošanas instrukcija |
| J270624 | die Zange | B1 | tång | knaibles |
| J734533 | der Wissenschaftler | B1 | forskare | zinātnieks |
| J586693 | die Zahlung | B1 | betalning | maksājums |
| J458996 | die Übersetzung | B1 | översättning | tulkojums |
| J812943 | der Minister | B1 | minister | ministrs |
| J528394 | das Hühnchen | B1 | kyckling | cālis |
| J481194 | abheben | B1 | ta ut | izņemt (naudu) |
| J110510 | das Mineralwasser | B1 | mineralvatten | minerālūdens |
| J131551 | der Abfalleimer | B1 | soptunna | atkritumu tvertne |
| J832129 | die Terrasse | B1 | terrass | terase |
| J640803 | dauernd | B1 | ständigt | nepārtraukti |
| J686089 | die Recherche | B1 | efterforskning | izpēte |
| J624076 | geschieden | B1 | frånskild | šķīries |
| J642817 | der Betreuer | B1 | handledare | aprūpētājs |
| J645768 | der Metzger | B1 | slaktare | miesnieks |
| J260821 | die Besprechung | B1 | möte | apspriede |
| J732793 | der Migrant | B1 | migrant | migrants |
| J210722 | das Golfspiel | B1 | golfspel | golfa spēle |
| J304828 | unterschiedlich | B1 | olika | atšķirīgs |
| J878571 | abonnieren | B1 | prenumerera | abonēt |
| J581081 | das Alphabet | B1 | alfabet | alfabēts |
| J458718 | der Sozialarbeiter | B1 | socialarbetare | sociālais darbinieks |
| J352484 | auseinander | B1 | isär | šķirti |
| J190688 | lila | B1 | lila | violets |
| J149570 | das Studio | B1 | studio | studija |
| J655018 | die Ausnahme | B1 | undantag • izņēmums | izņēmums |
| J490594 | der Klick | B1 | klick | klikšķis |
| J557779 | der Bundespräsident | B1 | förbundspresident | federālais prezidents |
| J953495 | das Suchtmittel | B1 | beroendeframkallande medel | atkarību izraisoša viela |
| J274358 | der Elefant | B1 | elefant | zilonis |
| J934528 | passiv | B1 | passiv | pasīvs |
| J911460 | die Wirtschaft | B1 | ekonomi | saimniecība |
| J698497 | zumindest | B1 | åtminstone | vismaz |
| J253683 | zelten | B1 | tälta | dzīvot teltī |
| J784694 | die Förderung | B1 | stöd | atbalsts |
| J327483 | die Plattform | B1 | plattform | platforma |
| J264910 | die Technologie | B1 | teknik | tehnoloģija |
| J163632 | die Tastatur | B1 | tangentbord | tastatūra |
| J951781 | die Rufnummer | B1 | telefonnummer | tālruņa numurs |
| J616276 | siezen | B1 | nia | uzrunāt ar „Sie” |
| J673579 | der Kloß | B1 | klimp | klimpa |
| J111679 | der Bundeskanzler | B1 | förbundskansler | federālais kanclers |
| J502341 | das Verkehrszeichen | B1 | vägmärke | ceļa zīme |
| J590133 | der Kursleiter | B1 | kursledare | kursa vadītājs |
| J990070 | die Reservierung | B1 | bokning | rezervācija |
| J267462 | die Verabredung | B1 | träff | tikšanās |
| J868217 | regional | B1 | regional | reģionāls |
| J940958 | normalerweise | B1 | normalt | parasti |
| J405062 | die Begründung | B1 | motivering | pamatojums |
| J151305 | die Fachfrau | B1 | expert | speciāliste |
| J542120 | Tierpark | B1 | djurpark | zooloģiskais dārzs |
| J527891 | die Mahnung | B1 | påminnelse • atgādinājums | atgādinājums (par parādu) |
| J839055 | das Buffet | B1 | Buffet | bufete |
| J896895 | kopieren | B1 | kopiera | kopēt |
| J627776 | die Zeichnung | B1 | teckning | zīmējums |
| J739586 | das Prost | B1 | skål | prieka! |
| J931887 | anschließen | B1 | annons | pieslēgt |
| J450443 | maximal | B1 | mountainbike | maksimāli |
| J542535 | der Bürgermeister | B1 | borgmästare | mērs |
| J944758 | national | B1 | nationell | nacionāls |
| J164643 | der Bikini | B1 | bikini | bikini |
| J536566 | das Tram | B1 | spårvagn | tramvajs |
| J130588 | die Metropole | B1 | metropol | metropole |
| J304386 | zusagen | B1 | tacka ja | piekrist |
| J901839 | der Kopierer | B1 | kopiator | kopētājs |
| J352254 | abmachen | B1 | komma överens | vienoties |
| J537705 | die Reklame | B1 | reklam | reklāma |
| J566097 | die Übernachtung | B1 | övernattning | nakšņošana |
| J525482 | der Bundestag | B1 | förbundsdag | Bundestāgs |
| J760352 | spazieren | B1 | promenera | pastaigāties |
| J278066 | worum | B1 | vad ... om | par ko |
| J577253 | der Killer | B1 | mördare | slepkava |
| J863581 | der Steward | B1 | steward | stjuarts |
| J781747 | das Girokonto | B1 | lönekonto | norēķinu konts |
| J908000 | die Personalien | B1 | personuppgifter | personas dati |
| J888026 | runterwerfen | B1 | kasta ner | nomest lejā |
| J132094 | vergnügt | B1 | glad | jautrs |
| J478558 | ankündigen | B1 | tillkännage | paziņot |
| J294499 | der Mieter | B1 | hyresgäst | īrnieks |
| J871781 | spüren | B1 | känna | sajust |
| J383870 | der Protest | B1 | protest | protests |
| J643613 | die Vollzeit | B1 | heltid | pilna slodze |
| J403682 | der Respekt | B1 | respekt | cieņa |
| J876919 | begrenzt | B1 | begränsad | ierobežots |
| J775511 | salzig | B1 | salt | sāļš |
| J102844 | statistisch | B1 | statistisk | statistisks |
| J725524 | die Biologie | B1 | biologi | bioloģija |
| J479106 | begeistert | B1 | entusiastisk | sajūsmināts |
| J317585 | der Song | B1 | låt | dziesma |
| J290063 | der Hausmeister | B1 | vaktmästare | apsaimniekotājs |
| J587515 | die Anwältin | B1 | advokat | advokāte |
| J471999 | die Wolle | B1 | ull | vilna |
| J284188 | die Planung | B1 | planering | plānošana |
| J298504 | der Manager | B1 | chef | menedžeris |
| J410830 | die Überstunde | B1 | övertidstimme | virsstunda |
| J510718 | voneinander | B1 | från varandra | vienam no otra |
| J866942 | der Bauernhof | B1 | husdjur | lauku sēta |
| J742463 | die Arbeitsstelle | B1 | arbetsplats | darbavieta |
| J796600 | die Erholung | B1 | vila | atpūta |
| J838618 | öfter | B1 | oftare | biežāk |
| J550743 | das Taschentuch | B1 | näsduk | kabatlakats |
| J918687 | abwärts | B1 | nedåt | lejup |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J491778 | die DVD | B1 | dvd | DVD |
| J227943 | Reform | B1 | reform | reforma |
| J889951 | die Ausnahme | B1 | undantag | izņēmums |
| J853390 | der Wohnort | B1 | bostadsort | dzīvesvieta |
| J264152 | feucht | B1 | fuktig | mitrs |
| J325572 | der Pinguin | B1 | pingvin | pingvīns |
| J655844 | wirken | B1 | verka | iedarboties |
| J913334 | befriedigend | B1 | tillfredsställande | apmierinošs |
| J212705 | die Software | B1 | programvara | programmatūra |
| J270824 | beruflich | B1 | yrkesmässig | profesionāls |
| J323601 | das Kennzeichen | B1 | registreringsskylt | numura zīme |
| J772610 | der Kontinent | B1 | kontinent | kontinents |
| J107059 | Medien | B1 | medier | plašsaziņas līdzekļi |
| J823891 | kritisch | B1 | kritisk | kritisks |
| J404656 | der Tagesablauf | B1 | dagsrutin | dienas kārtība |
| J807917 | pauschal | B1 | sammanlagd | kopumā |
| J881459 | der Rechner | B1 | dator | dators |
| J103436 | ukrainisch | B1 | ukrainsk | ukraiņu |
| J804469 | die Müllabfuhr | B1 | sophämtning | atkritumu izvešana |
| J360764 | die Wiederholung | B1 | upprepning | atkārtojums |
| J792819 | der Umtausch | B1 | byte | apmaiņa |
| J638602 | die Grafik | B1 | grafik | grafika |
| J746431 | betreuen | B1 | ta hand om | aprūpēt |
| J169352 | die Nachhilfe | B1 | läxhjälp | privātstundas |
| J975774 | unheimlich | B1 | kuslig | baismīgs |
| J477336 | das Zertifikat | B1 | certifikat | sertifikāts |
| J769115 | das Mountainbike | B1 | mountainbike | kalnu velosipēds |
| J617053 | der Krankenwagen | B1 | ambulans | ātrā palīdzība |
| J603496 | der Swimmingpool | B1 | simbassäng | peldbaseins |
| J322657 | neulich | B1 | nyligen | nesen |
| J994291 | die Zahnbürste | B1 | tandborste | zobu birste |
| J256263 | die Unterstützung | B1 | stöd | atbalsts |
| J960980 | zurechtkommen | B1 | klara sig | tikt galā |
| J502457 | selber | B1 | själv | pats |
| J912432 | die Wunde | B1 | sår | brūce |
| J660569 | einzahlen | B1 | sätta in | iemaksāt |
| J943102 | die Zeile | B1 | rad | rinda |
| J971173 | rauf | B1 | upp | augšā |
| J724560 | der Umweltschutz | B1 | miljöskydd | vides aizsardzība |
| J712362 | die Diskothek | B1 | diskotek | diskotēka |
| J804869 | der Praktikant | B1 | praktikant | praktikants |
| J409316 | der Fachmann | B1 | fackman | speciālists |
| J400468 | die Anwältin | B1 | förkyld | advokāte |
| J875735 | der Notruf | B1 | nödsamtal | ārkārtas izsaukums |
| J738283 | die Personalien | B1 | personuppgifter • personas dati | personas dati |
| J599327 | wiederholt | B1 | upprepade gånger | atkārtoti |
| J845014 | installieren | B1 | installera | instalēt |
| J147531 | hinweisen | B1 | hänvisa | norādīt |
| J154661 | die Zweitsprache | B1 | andraspråk | otrā valoda |
| J201681 | strafbar | B1 | straffbar | sodāms |
| J291043 | die Überraschung | B1 | överraskning | pārsteigums |
| J988314 | staubsaugen | B1 | dammsuga | sūkt putekļus |
| J996137 | die Entscheidung | B1 | beslut | lēmums |
| J834911 | Ukraine | B1 | Ukraina | Ukraina |
| J431365 | der Intensivkurs | B1 | intensivkurs | intensīvais kurss |
| J355990 | der Bauernhof | B1 | bondgård | lauku sēta |
| J485143 | der Profisportler | B1 | Professionel sportsudøver | profesionāls sportists |
| J789385 | die Statistik | B1 | statistik | statistika |
| J436108 | die Entlassung | B1 | uppsägning | atlaišana |
| J519095 | ausfallen | B1 | ställas in | nenotikt |
| J806571 | der Ingenieur | B1 | ingenjör | inženieris |
| J232087 | violett | B1 | violett | violets |
| J631621 | die Präsentation | B1 | presentation | prezentācija |
| J869455 | die Reportage | B1 | reportage | reportāža |
| J152687 | finanziell | B1 | finansiell | finansiāls |
| J135561 | das Taschentuch | B1 | upprepade gånger | kabatlakats |
| J585081 | die Trennung | B1 | separation | šķiršanās |
| J804418 | nützen | B1 | gagna | noderēt |
| J429868 | beantragen | B1 | ansöka om | pieprasīt |
| J195945 | zählen | B1 | räkna | skaitīt |
| J603833 | der/die Kranke | B1 | sjuk | slimnieks |
| J485149 | das Forum | B1 | forum | forums |
| J447419 | der Trend | B1 | trend | tendence |
| J162415 | genehmigen | B1 | godkänna | atļaut |
| J343024 | vormittags | B1 | på förmiddagen | priekšpusdienā |
| J966769 | verliebt | B1 | förälskad | iemīlējies |
| J510773 | der Verlierer | B1 | förlorare | zaudētājs |
| J679978 | der Nationalfeiertag | B1 | nationaldag | valsts svētki |
| J996522 | vorhin | B1 | nyss | nupat |
| J146955 | irgendwann | B1 | någon gång | kādreiz |
| J344649 | die Unterlagen | B1 | handlingar | dokumenti |
| J718767 | das Buffet | B1 | buffé | bufete |
| J980756 | der Übersetzer | B1 | översättare | tulkotājs |
| J401067 | der Faktor | B1 | faktor | faktors |
| J764210 | mailen | B1 | mejla | sūtīt e-pastu |
| J437180 | zusätzlich | B1 | ytterligare | papildu |
| J743817 | der/die Studierende | B1 | student | students |
| J882677 | waagerecht | B1 | vågrät | horizontāls |
| J751756 | der Ketschup | B1 | ketchup | kečups |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J529395 | der Sensor | B2 | sensor | sensors |
| J238322 | obdachlos | B2 | hemlös | bezpajumtnieks |
| J539995 | reichlich | B2 | riklig | bagātīgs |
| J107629 | der Jet | B2 | jetplan | reaktīvā lidmašīna |
| J105174 | die Formel | B2 | formel | formula |
| J157949 | sexuell | B2 | sexuell | seksuāls |
| J553937 | abwischen | B2 | torka av | noslaucīt |
| J796886 | der Diener | B2 | tjänare | kalps |
| J284827 | hingehen | B2 | gå dit | aiziet turp |
| J954512 | segnen | B2 | välsigna | svētīt |
| J365180 | die Fee | B2 | fe | feja |
| J474699 | der Knecht | B2 | dräng | kalps |
| J317707 | der Mythos | B2 | myt | mīts |
| J977255 | der Tiger | B2 | tiger | tīģeris |
| J152723 | der Tempel | B2 | såvitt | templis |
| J677334 | aua | B2 | aj | ai |
| J628873 | erstaunlich | B2 | häpnadsväckande | pārsteidzošs |
| J147602 | der Liebhaber | B2 | älskare | mīlētājs |
| J580740 | spirituell | B2 | andlig | garīgs |
| J449432 | der Anhang | B2 | bilaga | pielikums |
| J254796 | immerhin | B2 | i alla fall | tomēr |
| J603676 | vielmals | B2 | många gånger | daudzkārt |
| J521903 | mitspielen | B2 | spela med | spēlēt līdzi |
| J125453 | ausnutzen | B2 | utnyttja | izmantot |
| J420897 | stellvertretend | B2 | ställföreträdande | vietnieka |
| J999359 | pinkeln | B2 | kissa | čurāt |
| J278111 | italienisch | B2 | italiensk | itāļu |
| J860742 | hierherkommen | B2 | komma hit | atnākt šurp |
| J812973 | logisch | B2 | logisk | loģisks |
| J583901 | der Brite | B2 | britt | brits |
| J146650 | antreten | B2 | uppror | stāties (amatā) |
| J817416 | der Graf | B2 | greve | grāfs |
| J914785 | der Trip | B2 | resa | brauciens |
| J586919 | egoistisch | B2 | egoistisk | egoistisks |
| J909538 | der/das Safe | B2 | kassaskåp | seifs |
| J558769 | verdorben | B2 | skämd | sabojāts |
| J344624 | staatlich | B2 | statlig | valsts |
| J181695 | die Enge | B2 | trångt utrymme | šaurība |
| J784143 | die Predigt | B2 | predikan | sprediķis |
| J851687 | der Aufstand | B2 | uppror | sacelšanās |
| J452916 | zurecht | B2 | med rätta | pareizi |
| J766101 | sehnen | B2 | längta | ilgoties |
| J595168 | homosexuell | B2 | homosexuell | homoseksuāls |
| J884293 | der Psychiater | B2 | psykiater | psihiatrs |
| J940659 | wegnehmen | B2 | ta bort | atņemt |
| J563862 | die Zeremonie | B2 | ceremoni | ceremonija |
| J179984 | quasi | B2 | så gott som | tā teikt |
| J490805 | der Herrscher | B2 | härskare | valdnieks |
| J998045 | primitiv | B2 | primitiv | primitīvs |
| J565858 | die Emotion | B2 | känsla | emocija |
| J516249 | quietschen | B2 | gnissla | čīkstēt |
| J920628 | die Kombination | B2 | kombination | kombinācija |
| J738850 | West | B2 | väst | rietumi |
| J299618 | die Bestie | B2 | best | zvērs |
| J158062 | nirgendwohin | B2 | ingenstans | nekur |
| J565644 | der Trank | B2 | dryck | dzēriens |
| J280062 | wehren | B2 | försvara sig | aizstāvēties |
| J109959 | aufteilen | B2 | dela upp | sadalīt |
| J818138 | das Archiv | B2 | arkiv | arhīvs |
| J260567 | schnallen | B2 | fatta | saprast (sarunvalodā) |
| J912550 | der/das Radar | B2 | radar • radars | radars |
| J117916 | das Schicksal | B2 | öde | liktenis |
| J814506 | die Schublade | B2 | låda | atvilktne |
| J226233 | der Jeep | B2 | jeep | džips |
| J729565 | wissenschaftlich | B2 | vetenskaplig | zinātnisks |
| J245768 | provozieren | B2 | provocera | provocēt |
| J507287 | der Chauffeur | B2 | chaufför | šoferis |
| J109156 | der Henker | B2 | bödel | bende |
| J416998 | die Allianz | B2 | allians | alianse |
| J278610 | das Pony | B2 | ponny | ponijs |
| J830627 | beinhalten | B2 | innehålla | ietvert |
| J624637 | ausrasten | B2 | tappa besinningen | zaudēt savaldību |
| J242501 | hinrichten | B2 | avrätta | sodīt ar nāvi |
| J597826 | ahnen | B2 | ana | nojaust |
| J262275 | das Universum | B2 | universum | Visums |
| J241292 | vorwerfen | B2 | förebrå | pārmest |
| J516074 | bedrohlich | B2 | hotfull | draudīgs |
| J754909 | anstarren | B2 | stirra på | blenzt |
| J881984 | anfassen | B2 | röra vid | pieskarties |
| J665598 | das Echo | B2 | eko | atbalss |
| J452634 | bluffen | B2 | bluffa | blefot |
| J675711 | verbannen | B2 | förvisa | izraidīt |
| J892463 | futtern | B2 | käka | ēst (sarunvalodā) |
| J224825 | das Angesicht | B2 | ansikte | seja |
| J138231 | der Inspektor | B2 | inspektör | inspektors |
| J664031 | hierbei | B2 | härvid | pie tam |
| J495056 | das Motel | B2 | motell | motelis |
| J942011 | kontaktieren | B2 | kontakta | sazināties |
| J271214 | die Wurzel | B2 | rot | sakne |
| J331864 | der Bandit | B2 | bandit | bandīts |
| J913789 | hinkommen | B2 | komma dit | nokļūt |
| J206445 | der Dollar | B2 | dollar | dolārs |
| J828513 | hinfahren | B2 | åka dit | aizbraukt turp |
| J541999 | der/das Radar | B2 | radar | radars |
| J742154 | klappern | B2 | slamra | klabēt |
| J489007 | einbauen | B2 | bygga in | iebūvēt |
| J980921 | drunter | B2 | under | apakšā |
| J121687 | das Kompliment | B2 | komplimang | kompliments |
| J714234 | der/das Kilo | B2 | kilo | kilograms |
| J302938 | womit | B2 | varmed | ar ko |
| J840069 | schnappen | B2 | hugga | sagrābt |
| J143141 | die Unschuld | B2 | oskuld | nevainība |
| J548362 | wiehern | B2 | gnägga | zviegt |
| J479339 | benommen | B2 | omtöcknad | apdullis |
| J389389 | das Tagebuch | B2 | dagbok | dienasgrāmata |
| J647680 | flippen | B2 | singla slant | uzsist (monētu) |
| J456409 | sicherstellen | B2 | säkerställa | nodrošināt |
| J362310 | ausliefern | B2 | utlämna | izdot |
| J671884 | der Mandant | B2 | klient | klients (advokāta) |
| J406185 | abhauen | B2 | sticka | aizlaisties |
| J461351 | himmlisch | B2 | himmelsk | debešķīgs |
| J320940 | der Check | B2 | kontroll | pārbaude |
| J324621 | der/das Tattoo | B2 | tatuering | tetovējums |
| J430052 | ohnehin | B2 | ändå | tā kā tā |
| J837653 | zukommen | B2 | närma sig | tuvoties |
| J560303 | rauskommen | B2 | komma ut | iznākt ārā |
| J271728 | einzigartig | B2 | unik | unikāls |
| J122622 | ausfindig | B2 | spåra upp | atrodams (ausfindig machen) |
| J141230 | anfahren | B2 | köra på | uzbraukt |
| J821178 | die Zivilisation | B2 | civilisation | civilizācija |
| J277811 | der Kaiser | B2 | kejsare | ķeizars |
| J593946 | irgendjemand | B2 | någon | kāds |
| J240681 | igitt | B2 | räckvidd | fui |
| J619580 | das Biest | B2 | best | zvērs |
| J139394 | das Gebiss | B2 | tänder | zobi |
| J934063 | der Whisky | B2 | whisky | viskijs |
| J156324 | festnehmen | B2 | gripa | aizturēt |
| J724860 | vergraben | B2 | gräva ner | aprakt |
| J173618 | durchsuchen | B2 | genomsöka | pārmeklēt |
| J190069 | recherchieren | B2 | efterforska | pētīt |
| J823697 | das Set | B2 | set | komplekts |
| J590728 | ergehen | B2 | gå | klāties |
| J626547 | verdecken | B2 | dölja | aizsegt |
| J114912 | der Amerikaner | B2 | amerikan | amerikānis |
| J493172 | der Abschaum | B2 | avskum | padibenes |
| J406749 | profitieren | B2 | dra nytta | gūt labumu |
| J554606 | der Papa | B2 | pappa | tētis |
| J184900 | doof | B2 | dum | stulbs |
| J835777 | die Medaille | B2 | medalj | medaļa |
| J205977 | derzeit | B2 | för närvarande | pašlaik |
| J737996 | moralisch | B2 | moralisk | morāls |
| J599884 | das Geschrei | B2 | skrik | kliegšana |
| J986945 | der Junior | B2 | junior | juniors |
| J422881 | durchgeknallt | B2 | knäpp | sajucis |
| J389690 | die Crew | B2 | besättning | apkalpe |
| J614964 | erstellen | B2 | upprätta | izveidot |
| J318319 | hurra | B2 | hurra | urā |
| J671674 | dahinter | B2 | bakom • aiz tā | aiz tā |
| J734975 | dran | B2 | stopp | klāt |
| J904936 | dreckig | B2 | smutsig | netīrs |
| J814934 | umbringen | B2 | döda | nogalināt |
| J450362 | das Zeug | B2 | grejer | lietas |
| J584474 | die Korrektur | B2 | rättelse | labojums |
| J890897 | massiv | B2 | massiv | masīvs |
| J138731 | naiv | B2 | naiv | naivs |
| J834183 | vormachen | B2 | visa | parādīt priekšā |
| J261568 | heimkommen | B2 | komma hem | pārnākt mājās |
| J355052 | die Heiligkeit | B2 | helighet | svētums |
| J664155 | der Informant | B2 | informatör | informators |
| J226047 | verschonen | B2 | skona | saudzēt |
| J516308 | anschreien | B2 | skrika åt | uzkliegt |
| J413048 | kassieren | B2 | kassera in | iekasēt |
| J762494 | der Herzog | B2 | hertig | hercogs |
| J412918 | christlich | B2 | butler | kristīgs |
| J684856 | entschieden | B2 | bestämd | apņēmīgs |
| J447665 | die Halluzination | B2 | hallucination | halucinācija |
| J599442 | adoptieren | B2 | adoptera | adoptēt |
| J959450 | der Spinner | B2 | tokstolle | trakulis |
| J669810 | der Sumpf | B2 | träsk | purvs |
| J560579 | anonym | B2 | anonym | anonīms |
| J875342 | der Zwang | B2 | tvång | piespiešana |
| J764522 | die Reichweite | B2 | räckvidd | sniedzamība |
| J209728 | die Wirklichkeit | B2 | verklighet | īstenība |
| J943109 | geheimnisvoll | B2 | hemlighetsfull | noslēpumains |
| J295284 | vorbeikommen | B2 | titta förbi | iegriezties |
| J377899 | krachen | B2 | braka | brīkšķēt |
| J849990 | abschneiden | B2 | skära av | nogriezt |
| J979325 | durchstehen | B2 | klara av | izturēt |
| J228976 | anderthalb | B2 | en och en halv | pusotra |
| J279990 | das Schwert | B2 | svärd | zobens |
| J103392 | das Outfit | B2 | klädsel | tērps |
| J533020 | der Knabe | B2 | gosse | zēns |
| J901389 | der Sultan | B2 | sultan | sultāns |
| J567822 | wegkommen | B2 | komma bort | tikt prom |
| J429088 | der Chinese | B2 | kines | ķīnietis |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J131378 | magisch | B2 | magisk | maģisks |
| J938153 | die Mission | B2 | uppdrag | misija |
| J413149 | das Dynamit | B2 | dynamit | dinamīts |
| J468124 | der Baron | B2 | baron | barons |
| J118316 | definieren | B2 | definiera | definēt |
| J488146 | der Feigling | B2 | feg stackare | gļēvulis |
| J115143 | taugen | B2 | duga | derēt |
| J370605 | rumlaufen | B2 | gå omkring | staigāt apkārt |
| J598728 | irgendetwas | B2 | något | kaut kas |
| J625499 | die Auszeit | B2 | paus | pārtraukums |
| J371532 | der Clown | B2 | clown | klauns |
| J670372 | bunkern | B2 | hamstra | uzkrāt |
| J257366 | christlich | B2 | kristen | kristīgs |
| J296500 | neidisch | B2 | avundsjuk • skaudīgs | skaudīgs |
| J877884 | weiterhin | B2 | fortfarande | arī turpmāk |
| J729811 | der Impuls | B2 | impuls | impulss |
| J356334 | der Farmer | B2 | bonde | fermeris |
| J529436 | zart | B2 | mör | maigs |
| J303956 | technisch | B2 | teknisk | tehnisks |
| J991981 | albern | B2 | löjlig | muļķīgs |
| J902082 | dahinter | B2 | bakom | aiz tā |
| J155222 | auffangen | B2 | fånga | noķert |
| J777411 | die Schenke | B2 | krog | krogs |
| J353868 | rausgehen | B2 | gå ut | iziet ārā |
| J148244 | die Wut | B2 | ilska | niknums |
| J287449 | involvieren | B2 | At involvere | iesaistīt |
| J438607 | verflucht | B2 | fördömd | nolādēts |
| J429367 | die Geisel | B2 | gisslan | ķīlnieks |
| J346487 | der Therapeut | B2 | terapeut | terapeits |
| J991892 | die Wende | B2 | vändning | pagrieziens |
| J159196 | quitt | B2 | kvitt | kvit |
| J493497 | die Suche | B2 | sökande | meklēšana |
| J787897 | jedermann | B2 | alla | ikviens |
| J995447 | die Vision | B2 | vision | vīzija |
| J601902 | zueinander | B2 | till varandra | vienam pret otru |
| J948055 | der Herrgott | B2 | Herre Gud | Dievs Kungs |
| J249000 | ruinieren | B2 | ruinera | sabojāt |
| J588074 | der Cent | B2 | cent | cents |
| J615649 | der Produzent | B2 | producent | producents |
| J989593 | die Magd | B2 | piga | kalpone |
| J874724 | das Halloween | B2 | halloween | Helovīns |
| J894817 | der Highway | B2 | motorväg | šoseja |
| J541945 | weggehen | B2 | gå iväg | aiziet |
| J916619 | logisch | B2 | vetenskaplig | loģisks |
| J102727 | widerfahren | B2 | hända | notikt (ar kādu) |
| J403532 | arabisch | B2 | arabisk • arābu | arābu |
| J127467 | die Info | B2 | info | informācija |
| J996450 | der Pudel | B2 | pudel | pūdelis |
| J347298 | die Division | B2 | division | divīzija |
| J238326 | fesseln | B2 | binda | sasiet |
| J638040 | die Heirat | B2 | giftermål | laulības |
| J304925 | zerrissen | B2 | Revet i stykker | saplēsts |
| J852756 | irgendwer | B2 | någon | kāds |
| J413273 | der Wal | B2 | val | valis |
| J641799 | zusammenarbeiten | B2 | samarbeta | sadarboties |
| J462477 | ihretwegen | B2 | för hennes skull | viņas dēļ |
| J352336 | losgehen | B2 | börja | sākties |
| J572406 | erstechen | B2 | knivhugga ihjäl | nodurt |
| J214260 | weitergehen | B2 | gå vidare | iet tālāk |
| J452671 | der/das Dschungel | B2 | djungel | džungļi |
| J187893 | komplex | B2 | komplex | komplekss |
| J790613 | bewusstlos | B2 | medvetslös | bezsamaņā |
| J416353 | schnattern | B2 | pladdra | pļāpāt |
| J432976 | fernhalten | B2 | ammunition | turēt pa gabalu |
| J252943 | die Phase | B2 | fas | fāze |
| J385035 | wovon | B2 | varav | no kā |
| J649906 | die Dimension | B2 | dimension | dimensija |
| J327678 | professionell | B2 | professionell | profesionāls |
| J570764 | griechisch | B2 | grekisk | grieķu |
| J331827 | die Funktion | B2 | funktion | funkcija |
| J877074 | der Kommandant | B2 | kommendant | komandieris |
| J109696 | untergehen | B2 | sjunka | nogrimt |
| J937694 | der Schwachsinn | B2 | strunt | muļķības |
| J167515 | definitiv | B2 | definitivt | noteikti |
| J826292 | das Exemplar | B2 | exemplar | eksemplārs |
| J998686 | durchdrehen | B2 | flippa ut | zaudēt savaldību |
| J281558 | verstorben | B2 | avliden | miris |
| J825071 | tragisch | B2 | tragisk | traģisks |
| J895248 | die Folter | B2 | tortyr | spīdzināšana |
| J770610 | irisch | B2 | irländsk | īru |
| J296651 | ermorden | B2 | mörda | noslepkavot |
| J660843 | antreten | B2 | tillträda | stāties (amatā) |
| J885332 | die Mafia | B2 | maffia | mafija |
| J246028 | der Coach | B2 | tränare | treneris |
| J303119 | der Butler | B2 | butler | sulainis |
| J763808 | runterkommen | B2 | komma ner | nokāpt lejā |
| J926671 | die Melodie | B2 | melodi | melodija |
| J426304 | einfangen | B2 | fånga in | noķert |
| J570675 | der Teddy | B2 | nalle | rotaļu lācītis |
| J804879 | der Zaun | B2 | staket | žogs |
| J998123 | das Ego | B2 | ego | ego |
| J740533 | der Wurm | B2 | mask | tārps |
| J779700 | igitt | B2 | usch | fui |
| J222802 | der Krach | B2 | oväsen | troksnis |
| J806029 | reinkommen | B2 | komma in | ienākt |
| J992387 | der Eindringling | B2 | inkräktare | iebrucējs |
| J969594 | auffinden | B2 | hitta | atrast |
| J879201 | der/das Level | B2 | nivå | līmenis |
| J316455 | der Hintern | B2 | bak | dibens |
| J990526 | hinsetzen | B2 | sätta sig | apsēsties |
| J128456 | soweit | B2 | såvitt | ciktāl |
| J920440 | der Jude | B2 | jude | ebrejs |
| J592818 | die Bande | B2 | liga | banda |
| J170158 | kooperieren | B2 | samarbeta | sadarboties |
| J733585 | hinlegen | B2 | lägga ner | nolikt |
| J653919 | wozu | B2 | varför | kam |
| J642144 | der Admiral | B2 | amiral | admirālis |
| J639519 | ausleihen | B2 | låna | aizņemties |
| J883373 | der Kommissar | B2 | kommissarie | komisārs |
| J777424 | aufbauen | B2 | bygga upp | uzbūvēt |
| J216776 | infrage | B2 | i fråga | apšaubāms |
| J375768 | bedauerlich | B2 | beklaglig | nožēlojams |
| J256497 | die Lektion | B2 | lektion | mācība |
| J108982 | aufwecken | B2 | väcka | pamodināt |
| J515686 | das Budget | B2 | budget | budžets |
| J693180 | der Terrorist | B2 | terrorist | terorists |
| J788767 | gigantisch | B2 | gigantisk | gigantisks |
| J751631 | der Ranger | B2 | parkvakt | mežsargs |
| J158554 | verwunden | B2 | såra | ievainot |
| J493804 | spendieren | B2 | bjuda på | izmaksāt |
| J396956 | die Statue | B2 | staty | statuja |
| J572793 | registrieren | B2 | registrera | reģistrēt |
| J650749 | programmieren | B2 | programmera | programmēt |
| J643549 | hinweg | B2 | över | pāri |
| J381842 | der Deal | B2 | deal | darījums |
| J227034 | der Abzug | B2 | avdrag | atvilkšana |
| J731003 | der Altar | B2 | altare | altāris |
| J323458 | betreten | B2 | beträda | ieiet |
| J573556 | beeindruckt | B2 | imponerad | iespaidots |
| J344216 | eklig | B2 | äcklig | pretīgs |
| J119652 | weglaufen | B2 | springa iväg | aizbēgt |
| J107558 | der Assistent | B2 | assistent | asistents |
| J814737 | die Legende | B2 | legend | leģenda |
| J692038 | der Kurier | B2 | kurir | kurjers |
| J948372 | das Dinner | B2 | middag | vakariņas |
| J829118 | der Standort | B2 | Placering | atrašanās vieta |
| J649167 | infizieren | B2 | smitta | inficēt |
| J419520 | der Cowboy | B2 | cowboy | kovbojs |
| J714438 | das Pfund | B2 | pund | mārciņa |
| J345067 | einmalig | B2 | unik | vienreizējs |
| J685115 | die Mutti | B2 | mamma | mammīte |
| J793837 | die Flagge | B2 | flagga | karogs |
| J828751 | neidisch | B2 | avundsjuk | skaudīgs |
| J660026 | der Marsch | B2 | marsch | maršs |
| J450726 | vermasseln | B2 | sabba | sabojāt |
| J474273 | das Visier | B2 | sikte | tēmeklis |
| J945279 | mexikanisch | B2 | mexikansk | meksikāņu |
| J462531 | davonlaufen | B2 | springa sin väg | aizbēgt |
| J588199 | winzig | B2 | mycket liten | sīks |
| J786872 | das Archiv | B2 | bock | arhīvs |
| J159548 | ausrechnen | B2 | räkna ut | aprēķināt |
| J136332 | anvertrauen | B2 | anförtro | uzticēt |
| J422302 | abgefahren | B2 | galen | traks (sarunvalodā) |
| J307739 | erstmal | B2 | bjuda på | vispirms |
| J708843 | unfassbar | B2 | ofattbar | neaptverams |
| J980526 | japanisch | B2 | japansk | japāņu |
| J153921 | verdecken | B2 | ta hit | aizsegt |
| J399474 | aufwachsen | B2 | växa upp | uzaugt |
| J815104 | die Frequenz | B2 | frekvens | frekvence |
| J969524 | die Kompanie | B2 | kompani | rota |
| J715573 | der Segen | B2 | välsignelse | svētība |
| J572579 | benennen | B2 | benämna | nosaukt |
| J397725 | der Orden | B2 | orden | ordenis |
| J618733 | der Flecken | B2 | fläck | traips |
| J669489 | eiskalt | B2 | iskall | ledusauksts |
| J618839 | lausig | B2 | usel | nožēlojams |
| J907792 | erstmal | B2 | först | vispirms |
| J365586 | ansetzen | B2 | fastställa | noteikt (laiku) |
| J571331 | flehen | B2 | bönfalla | lūgties |
| J367421 | genetisch | B2 | genetisk | ģenētisks |
| J172473 | besoffen | B2 | packad | piedzēries |
| J975745 | das Komitee | B2 | kommitté | komiteja |
| J687357 | der Aufstand | B2 | Opstand | sacelšanās |
| J950822 | mitfahren | B2 | åka med | braukt līdzi |
| J221686 | vorerst | B2 | tills vidare • pagaidām | pagaidām |
| J262876 | der Football | B2 | amerikansk fotboll | amerikāņu futbols |
| J544918 | auftauchen | B2 | dyka upp | parādīties |
| J819058 | schubsen | B2 | knuffa | pagrūst |
| J274251 | hinterlassen | B2 | lämna efter sig | atstāt |
| J874201 | die Pest | B2 | pest | mēris |
| J438562 | der Herzinfarkt | B2 | hjärtinfarkt | infarkts |
| J791184 | der Zwerg | B2 | dvärg | rūķis |
| J164160 | nochmal | B2 | en gång till | vēlreiz |
| J492130 | loslegen | B2 | sätta igång | ķerties klāt |
| J639473 | diesmal | B2 | den här gången | šoreiz |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J174141 | der Gouverneur | B2 | guvernör | gubernators |
| J850854 | die Kommode | B2 | byrå | kumode |
| J395523 | die Ranch | B2 | ranch | rančo |
| J989511 | psychisch | B2 | psykisk | psihisks |
| J650501 | der Anblick | B2 | anblick | skats |
| J179940 | der Geier | B2 | gam | grifs |
| J604560 | anspannen | B2 | spänna | sasprindzināt |
| J956596 | wegtreten | B2 | träda av | atkāpties |
| J923871 | runter | B2 | ner | lejā |
| J521537 | wimmern | B2 | gnälla | vaidēt |
| J211767 | der Riese | B2 | jätte | milzis |
| J184933 | der Premierminister | B2 | premiärminister | premjerministrs |
| J424211 | vorgeben | B2 | låtsas | izlikties |
| J506830 | die Karre | B2 | kärra | vecs auto |
| J609660 | der Drink | B2 | drink | dzēriens |
| J128990 | ducken | B2 | ducka | pieliekties |
| J240929 | wonach | B2 | varefter | pēc kā |
| J157323 | der Kommunist | B2 | kommunist | komunists |
| J564959 | der Pirat | B2 | pirat | pirāts |
| J353859 | keineswegs | B2 | ingalunda | nekādā ziņā |
| J508973 | aufsuchen | B2 | uppsöka | apmeklēt |
| J461790 | antik | B2 | antik | antīks |
| J747849 | die Witwe | B2 | änka | atraitne |
| J919170 | reinlegen | B2 | lura | piemānīt |
| J620547 | der Nachtisch | B2 | efterrätt | deserts |
| J927859 | absehen | B2 | kissa | paredzēt |
| J756177 | das Profil | B2 | profil | profils |
| J507941 | ungern | B2 | ogärna | negribīgi |
| J634919 | misstrauisch | B2 | misstänksam | neuzticīgs |
| J402944 | der Schurke | B2 | skurk | nelietis |
| J721260 | die Prinzessin | B2 | prinsessa | princese |
| J558017 | verleihen | B2 | låna ut | aizdot |
| J880889 | absehen | B2 | förutse | paredzēt |
| J644703 | die Konzentration | B2 | koncentration | koncentrēšanās |
| J590028 | pervers | B2 | pervers | perverss |
| J379586 | aufdecken | B2 | avslöja | atklāt |
| J380590 | bemerkenswert | B2 | anmärkningsvärd | ievērojams |
| J239195 | die Villa | B2 | villa | villa |
| J981925 | herausfinden | B2 | ta reda på | noskaidrot |
| J862826 | die Staffel | B2 | säsong | sezona (seriāla) |
| J836134 | der Spion | B2 | spion | spiegs |
| J891236 | der Krieger | B2 | krigare | karotājs |
| J210819 | freigeben | B2 | frige | atbrīvot |
| J276198 | der Franzose | B2 | fransman | francūzis |
| J431708 | die Sirene | B2 | siren | sirēna |
| J746127 | der Champion | B2 | mästare | čempions |
| J195421 | das Motto | B2 | motto | devīze |
| J914461 | der Dolch | B2 | dolk | duncis |
| J897074 | wiedererkennen | B2 | känna igen | atpazīt |
| J354627 | hilfreich | B2 | hjälpsam | noderīgs |
| J405898 | ausflippen | B2 | flippa ut | zaudēt savaldību |
| J105988 | wobei | B2 | varvid | pie kam |
| J589348 | der Kardinal | B2 | kardinal | kardināls |
| J619879 | der Berliner | B2 | berlinare | berlīnietis |
| J481640 | der Albtraum | B2 | mardröm | murgs |
| J840911 | klammern | B2 | klamra sig | pieķerties |
| J451789 | die Drohne | B2 | drönare | drons |
| J105536 | die Wanze | B2 | vägglus | blakts |
| J256534 | der Schuft | B2 | skurk | nelietis |
| J491257 | entfernt | B2 | avlägsen | attāls |
| J524061 | der Standort | B2 | plats | atrašanās vieta |
| J729662 | heutzutage | B2 | nuförtiden | mūsdienās |
| J165724 | dran | B2 | på | klāt |
| J143875 | das Timing | B2 | tajming | laika izvēle |
| J141760 | der Abgeordneter | B2 | parlamentsledamot | deputāts |
| J539084 | die Zauberei | B2 | trolldom | burvestība |
| J311918 | der Baseball | B2 | baseboll | beisbols |
| J717000 | der Komplize | B2 | medbrottsling | līdzdalībnieks |
| J199175 | pur | B2 | ren | tīrs |
| J314067 | davonlaufen | B2 | At løbe sin vej | aizbēgt |
| J606454 | psychologisch | B2 | psykologisk | psiholoģisks |
| J159929 | die Nachbarschaft | B2 | grannskap | apkaime |
| J123880 | der Schwachkopf | B2 | idiot | muļķis |
| J540643 | der Hit | B2 | hit | hits |
| J633338 | klassisch | B2 | klassisk | klasisks |
| J343262 | das Casino | B2 | kasino | kazino |
| J661904 | spanisch | B2 | spansk | spāņu |
| J923006 | hiervon | B2 | härav | no šī |
| J586359 | wiedergutmachen | B2 | gottgöra | izlabot |
| J893851 | reinlassen | B2 | släppa in | ielaist |
| J319626 | unsichtbar | B2 | osynlig | neredzams |
| J297898 | mittlerweile | B2 | numera | pa to laiku |
| J962039 | das Mail | B2 | mejl | e-pasts |
| J731217 | das Anzeichen | B2 | tecken | pazīme |
| J845148 | wund | B2 | öm | ievainots |
| J456021 | nervig | B2 | irriterande | kaitinošs |
| J598894 | der Thron | B2 | tron | tronis |
| J598995 | der Zauberer | B2 | trollkarl | burvis |
| J722362 | das Motiv | B2 | motiv | motīvs |
| J642790 | das Experiment | B2 | experiment | eksperiments |
| J253280 | aufbewahren | B2 | förvara | glabāt |
| J424718 | der Bursche | B2 | grabb | puisis |
| J733839 | enorm | B2 | enorm | milzīgs |
| J343482 | wiederhaben | B2 | få tillbaka | dabūt atpakaļ |
| J362551 | der Psychopath | B2 | psykopat | psihopāts |
| J532153 | talentiert | B2 | begåvad | talantīgs |
| J815900 | die Perspektive | B2 | perspektiv | perspektīva |
| J460715 | der Flieger | B2 | flygplan | lidmašīna |
| J856403 | der Diamant | B2 | diamant | dimants |
| J454577 | irgend | B2 | någon | kaut |
| J455607 | simpel | B2 | enkel | vienkāršs |
| J298177 | der Helikopter | B2 | helikopter | helikopters |
| J289344 | aufsetzen | B2 | sätta på | uzlikt |
| J233714 | erschaffen | B2 | skapa | radīt |
| J491767 | rauslassen | B2 | släppa ut | izlaist ārā |
| J705364 | der Besitz | B2 | ägo | īpašums |
| J818982 | aufsteigen | B2 | stiga | pacelties |
| J596282 | der Zauber | B2 | trolldom | burvība |
| J185835 | die Option | B2 | alternativ | iespēja |
| J242438 | die Dankbarkeit | B2 | tacksamhet | pateicība |
| J579448 | der Ermittler | B2 | utredare | izmeklētājs |
| J486426 | die Strategie | B2 | strategi | stratēģija |
| J496111 | aktivieren | B2 | aktivera | aktivizēt |
| J532648 | der Status | B2 | status | statuss |
| J798952 | drauf | B2 | ovanpå | virsū |
| J867720 | vornehm | B2 | förnäm | cēls |
| J816053 | scannen | B2 | skanna | skenēt |
| J626804 | der Donut | B2 | munk | virtulis |
| J736258 | die Story | B2 | historia | stāsts |
| J802904 | kichern | B2 | fnissa | ķiķināt |
| J702374 | der Wahnsinn | B2 | vansinne | neprāts |
| J908801 | vorerst | B2 | tills vidare | pagaidām |
| J539366 | zerrissen | B2 | sönderriven | saplēsts |
| J362035 | wollen | B2 | vilja | gribēt |
| J616706 | hochgehen | B2 | explodera | uzsprāgt |
| J550089 | nachsehen | B2 | kontrollera | pārbaudīt |
| J275318 | auslassen | B2 | utelämna | izlaist |
| J866608 | andermal | B2 | en annan gång | citreiz |
| J260259 | erstatten | B2 | ersätta | atlīdzināt |
| J572486 | der Wolf | B2 | varg | vilks |
| J762922 | medizinisch | B2 | medicinsk | medicīnisks |
| J644664 | erstklassig | B2 | förstklassig | pirmklasīgs |
| J602994 | klauen | B2 | sno | zagt |
| J409605 | das Koma | B2 | koma | koma |
| J940752 | der Roboter | B2 | robot | robots |
| J516299 | ticken | B2 | ticka | tikšķēt |
| J295358 | ablaufen | B2 | förlöpa | noritēt |
| J104382 | der Astronaut | B2 | astronaut | astronauts |
| J586699 | pusten | B2 | blåsa | pūst |
| J198099 | erneut | B2 | åter | atkal |
| J590399 | auflegen | B2 | lägga på | nolikt klausuli |
| J280397 | plagen | B2 | plåga | mocīt |
| J641908 | die Suite | B2 | svit | luksusnumurs |
| J204524 | der Tempel | B2 | tempel | templis |
| J294478 | der Teenager | B2 | tonåring | pusaudzis |
| J791798 | hinkriegen | B2 | fixa | padarīt |
| J666860 | besagen | B2 | betyda | nozīmēt |
| J585056 | der Engel | B2 | ängel | eņģelis |
| J730692 | zufolge | B2 | enligt | saskaņā ar |
| J182842 | der Anfall | B2 | anfall | lēkme |
| J757687 | die Sicht | B2 | sikt | redzamība |
| J234460 | wundervoll | B2 | underbar | brīnišķīgs |
| J186135 | der General | B2 | general | ģenerālis |
| J904364 | auftreiben | B2 | få tag på | sadabūt |
| J952415 | der Prinz | B2 | prins | princis |
| J633500 | der Stopp | B2 | stopp | stop |
| J752582 | mies | B2 | usel | slikts |
| J996545 | der Prophet | B2 | profet | pravietis |
| J746519 | das Privileg | B2 | privilegium | privilēģija |
| J746570 | das Segel | B2 | segel | bura |
| J444646 | die Version | B2 | version | versija |
| J666332 | weltweit | B2 | världen över | pasaulē |
| J168062 | rammen | B2 | ramma | ietriekties |
| J211121 | eingreifen | B2 | ingripa | iejaukties |
| J586286 | die Depression | B2 | depression | depresija |
| J982122 | charmant | B2 | charmig | burvīgs |
| J337329 | heikel | B2 | känslig | delikāts |
| J998432 | der Zugriff | B2 | åtkomst | piekļuve |
| J108999 | aushalten | B2 | stå ut med | izturēt |
| J603438 | physisch | B2 | fysisk | fizisks |
| J427104 | zuschlagen | B2 | slå till | iesist |
| J659048 | unterliegen | B2 | förlora | zaudēt |
| J681190 | die Liga | B2 | liga | līga |
| J512429 | anstatt | B2 | i stället för | tā vietā |
| J745675 | widerstehen | B2 | motstå | pretoties |
| J550816 | die Kutsche | B2 | vagn | kariete |
| J191896 | der Pool | B2 | pool | baseins |
| J432929 | reinziehen | B2 | dra in | ievilkt |
| J100569 | verschaffen | B2 | skaffa | sagādāt |
| J885420 | involvieren | B2 | involvera | iesaistīt |
| J588669 | der Klient | B2 | klient | klients |
| J996766 | rausholen | B2 | få ut | izvilkt ārā |
| J481349 | der Samurai | B2 | samuraj | samurajs |
| J741851 | wegwerfen | B2 | slänga | izmest |
| J156471 | kreischen | B2 | skrika | spiegt |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J949008 | ohnehin | B2 | spänna | tā kā tā |
| J319660 | der Abdruck | B2 | avtryck | nospiedums |
| J159702 | die Perle | B2 | pärla | pērle |
| J705757 | bewirken | B2 | åstadkomma | panākt |
| J104516 | die Episode | B2 | avsnitt | sērija |
| J725566 | der Pfeil | B2 | pil | bulta |
| J651598 | englisch | B2 | engelsk | angļu |
| J880574 | ausreden | B2 | tala till punkt | izrunāties |
| J318620 | die Substanz | B2 | substans | viela |
| J718005 | weiterleben | B2 | leva vidare | dzīvot tālāk |
| J106869 | ausbrechen | B2 | rymma | izbēgt |
| J411759 | der/das Shuttle | B2 | skyttelbuss | maršruta transports |
| J685666 | exzellent | B2 | utmärkt | izcils |
| J723083 | die Ehrlichkeit | B2 | ärlighet | godīgums |
| J206767 | betteln | B2 | tigga | ubagot |
| J576742 | ernennen | B2 | utnämna | iecelt |
| J120116 | nachkommen | B2 | komma efter | nākt pakaļ |
| J382008 | letztendlich | B2 | till syvende och sist | galu galā |
| J684340 | vertreiben | B2 | fördriva | padzīt |
| J702382 | durchziehen | B2 | genomföra | novest līdz galam |
| J437282 | der Thron | B2 | tron • tronis | tronis |
| J666472 | die Munition | B2 | ammunition | munīcija |
| J774914 | verloren | B2 | förlorad | pazudis |
| J263362 | dramatisch | B2 | dramatisk | dramatisks |
| J301419 | der Raub | B2 | rån | laupīšana |
| J175606 | der Zentimeter | B2 | centimeter | centimetrs |
| J186046 | liebevoll | B2 | kärleksfull | mīlošs |
| J109917 | die Klippe | B2 | klippa | klints |
| J649213 | basieren | B2 | basera sig | balstīties |
| J593179 | verfluchen | B2 | förbanna | nolādēt |
| J305938 | ausdenken | B2 | hitta på | izdomāt |
| J456208 | vereinen | B2 | förena | apvienot |
| J900713 | schmuggeln | B2 | smuggla | kontrabandēt |
| J101402 | der Kram | B2 | skräp | krāmi |
| J152822 | flirten | B2 | flörta | flirtēt |
| J793040 | der Gestank | B2 | stank | smirdoņa |
| J874893 | rauskriegen | B2 | ta reda på | izdibināt |
| J589964 | der Knast | B2 | fängelse | cietums |
| J394298 | das Anwesen | B2 | egendom • muiža | muiža |
| J579187 | der Applaus | B2 | applåd | aplausi |
| J190823 | der Zivilist | B2 | civilperson | civiliedzīvotājs |
| J396470 | die Einsamkeit | B2 | ensamhet | vientulība |
| J689141 | zuliebe | B2 | för ... skull | kāda labad |
| J682428 | der Hai | B2 | haj | haizivs |
| J655941 | stattdessen | B2 | i stället | tā vietā |
| J584818 | mittlerweile | B2 | Efterhånden | pa to laiku |
| J386233 | lutschen | B2 | suga | sūkāt |
| J152588 | hinsehen | B2 | titta • paskatīties | paskatīties |
| J172127 | die Ewigkeit | B2 | evighet | mūžība |
| J681488 | worauf | B2 | varpå | uz ko |
| J821347 | britisch | B2 | brittisk | britu |
| J216241 | die Parade | B2 | parad | parāde |
| J621144 | voreilig | B2 | förhastad | pārsteidzīgs |
| J676230 | die Kompanie | B2 | kompani • rota | rota |
| J480417 | der Gewinner | B2 | vinnare | uzvarētājs |
| J174535 | woraus | B2 | varav | no kā |
| J485927 | reingehen | B2 | gå in | ieiet iekšā |
| J565802 | der Boss | B2 | chef | boss |
| J822301 | russisch | B2 | rysk | krievu |
| J255628 | die Uhrzeit | B2 | klockslag | pulksteņa laiks |
| J237584 | der Revolver | B2 | revolver | revolveris |
| J513043 | stundenlang | B2 | i timmar | stundām ilgi |
| J545505 | bereithalten | B2 | hålla redo | turēt gatavībā |
| J432795 | rummachen | B2 | hångla | skūpstīties |
| J742746 | vorsprechen | B2 | provspela | noklausīties (aktierim) |
| J408245 | hinsehen | B2 | titta | paskatīties |
| J442658 | bewaffnen | B2 | beväpna | apbruņot |
| J444050 | weitergeben | B2 | vidarebefordra | nodot tālāk |
| J555825 | das Kokain | B2 | kokain | kokaīns |
| J689648 | die Mama | B2 | mamma | mamma |
| J641922 | ausstehen | B2 | utstå | ciest |
| J337292 | der Charme | B2 | charm | šarms |
| J950938 | umlegen | B2 | flytta | nolikt (citādi) |
| J137720 | der Priester | B2 | präst | priesteris |
| J412529 | die Website | B2 | webbplats | tīmekļa vietne |
| J371973 | der Alkoholiker | B2 | alkoholist | alkoholiķis |
| J222885 | krass | B2 | känna igen | krass |
| J777661 | angucken | B2 | titta på | apskatīt |
| J267330 | vorbeischauen | B2 | titta in | ienākt ciemos |
| J618622 | fies | B2 | elak | nejauks |
| J555154 | hinbringen | B2 | föra dit | aiznest |
| J609061 | evakuieren | B2 | evakuera | evakuēt |
| J364894 | der Single | B2 | singel | neprecēts cilvēks |
| J462960 | der Transporter | B2 | skåpbil | furgons |
| J222695 | davonkommen | B2 | klara sig | izsprukt |
| J672487 | der Leutnant | B2 | löjtnant | leitnants |
| J508163 | die Wende | B2 | vändning • pagrieziens | pagrieziens |
| J392928 | beim | B2 | hos | pie (bei + dem) |
| J227824 | der Sektor | B2 | sektor | sektors |
| J303533 | der Senator | B2 | senator | senators |
| J106768 | die Ressource | B2 | resurs | resurss |
| J198366 | inspirieren | B2 | inspirera | iedvesmot |
| J306275 | kommunizieren | B2 | kommunicera | sazināties |
| J503518 | zerbrechen | B2 | gå sönder | saplīst |
| J418996 | schwindlig | B2 | yr | reibonīgs |
| J305218 | herrje | B2 | herregud | ak vai |
| J454172 | die Zelle | B2 | cell | kamera |
| J592293 | der Knall | B2 | smäll | blīkšķis |
| J314729 | der Japaner | B2 | japan | japānis |
| J931749 | entgehen | B2 | undgå | izvairīties |
| J375241 | der Yankee | B2 | jänkare | jenkijs |
| J328037 | weitermachen | B2 | fortsätta | turpināt |
| J961296 | einjagen | B2 | injaga | iedvest (bailes) |
| J222011 | krass | B2 | häftig | krass |
| J690271 | herbringen | B2 | ta hit | atnest šurp |
| J141091 | die Invasion | B2 | invasion | iebrukums |
| J250989 | der Bischof | B2 | biskop | bīskaps |
| J841386 | die Chemikalie | B2 | kemikalie | ķīmiska viela |
| J874566 | die Trompete | B2 | trumpet | trompete |
| J577917 | der Fluch | B2 | förbannelse | lāsts |
| J488056 | wiederkommen | B2 | komma tillbaka | atnākt atpakaļ |
| J401077 | herumlaufen | B2 | springa omkring | staigāt apkārt |
| J905353 | beschneiden | B2 | beskära | apgriezt |
| J438370 | beeindrucken | B2 | imponera | atstāt iespaidu |
| J521103 | die Veranda | B2 | veranda | veranda |
| J530800 | wegkommen | B2 | At komme væk | tikt prom |
| J100584 | entspannen | B2 | koppla av | atslābināties |
| J248141 | biologisch | B2 | biologisk | bioloģisks |
| J811595 | der Ausbruch | B2 | rymning | izlaušanās |
| J403143 | das Wrack | B2 | vrak | vraks |
| J832283 | der Kater | B2 | hankatt | runcis |
| J459423 | vorfahren | B2 | köra fram | piebraukt |
| J896200 | der Look | B2 | stil | izskats |
| J475768 | der Master | B2 | masterexamen | maģistra grāds |
| J500694 | sichergehen | B2 | försäkra sig | pārliecināties |
| J608416 | dastehen | B2 | stå där | stāvēt |
| J615638 | woanders | B2 | någon annanstans | kaut kur citur |
| J434161 | der Scherz | B2 | skämt | joks |
| J826524 | der Karton | B2 | kartong | kartona kaste |
| J448235 | ausprobieren | B2 | pröva | izmēģināt |
| J386245 | sacht | B2 | sakta | viegli |
| J946042 | mitbekommen | B2 | uppfatta | uztvert |
| J568372 | der Generator | B2 | generator | ģenerators |
| J252633 | chinesisch | B2 | kinesisk | ķīniešu |
| J456759 | aufbringen | B2 | uppbringa | sagādāt |
| J799194 | piepen | B2 | pipa | pīkstēt |
| J185143 | die Zigarre | B2 | cigarr | cigārs |
| J544253 | der/das Alien | B2 | utomjording | citplanētietis |
| J451850 | verziehen | B2 | förvrida | saviebt (seju) |
| J983393 | das Anwesen | B2 | egendom | muiža |
| J937880 | fernhalten | B2 | hålla borta | turēt pa gabalu |
| J665493 | primitiv | B2 | primitiv • primitīvs | primitīvs |
| J962528 | verfehlen | B2 | inte träffa | netrāpīt |
| J326785 | weitermachen | B2 | jetplan | turpināt |
| J422875 | der Araber | B2 | arab | arābs |
| J227926 | pennen | B2 | sova | gulēt (sarunvalodā) |
| J186231 | hierhin | B2 | hit | šurp |
| J512630 | hierbleiben | B2 | stanna här | palikt šeit |
| J411707 | fertigmachen | B2 | göra färdig | pabeigt |
| J962729 | klarmachen | B2 | klargöra | izskaidrot |
| J999020 | amerikanisch | B2 | amerikansk | amerikāņu |
| J212853 | der Reiz | B2 | lockelse | pievilcība |
| J854191 | nee | B2 | nä | nē |
| J905506 | loswerden | B2 | bli av med | tikt vaļā |
| J752403 | aufgrund | B2 | på grund av | sakarā ar |
| J957900 | katholisch | B2 | katolsk | katolisks |
| J339377 | elektronisch | B2 | elektronisk | elektronisks |
| J327510 | die Logik | B2 | logik | loģika |
| J941312 | zehn | B2 | tio | desmit |
| J145746 | der Euro | B2 | euro | eiro |
| J991884 | verhungern | B2 | svälta ihjäl | nomirt badā |
| J280022 | der Bock | B2 | bock | āzis |
| J270299 | hiermit | B2 | härmed | ar šo |
| J463933 | das Ross | B2 | springare | zirgs |
| J402070 | schiefgehen | B2 | gå snett | neizdoties |
| J811313 | zusammenbrechen | B2 | bryta ihop | sabrukt |
| J608873 | das Nickerchen | B2 | tupplur | snauda |
| J158436 | die Meile | B2 | mil | jūdze |
| J520489 | auffliegen | B2 | avslöjas | tikt atklātam |
| J623581 | woran | B2 | varpå | pie kā |
| J453251 | das Klo | B2 | toa | tualete |
| J200921 | wegschicken | B2 | skicka iväg | aizsūtīt prom |
| J516854 | riskant | B2 | riskabel | riskants |
| J655869 | hoffnungslos | B2 | hopplös | bezcerīgs |
| J454804 | die Kreatur | B2 | varelse | radījums |
| J538675 | die Autopsie | B2 | obduktion | autopsija |
| J253072 | die Pasta | B2 | pasta | pasta (makaroni) |
| J494383 | schwedisch | B2 | svensk | zviedru |
| J278967 | der Rebell | B2 | rebell | dumpinieks |
| J604888 | der Fang | B2 | fångst | loms |
| J214761 | der Ritter | B2 | riddare | bruņinieks |
| J802799 | anheuern | B2 | anställa | nolīgt |
| J113404 | das Tausend | B2 | tusen | tūkstotis |
| J142962 | der Geier | B2 | Grib | grifs |
| J480094 | das Autogramm | B2 | autograf | autogrāfs |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J264589 | die Rakete | B2 | raket | raķete |
| J274988 | der Angreifer | B2 | angripare | uzbrucējs |
| J754106 | sicherlich | B2 | säkert | noteikti |
| J808031 | ausrauben | B2 | råna | aplaupīt |
| J322220 | zusammenhalten | B2 | hålla ihop | turēties kopā |
| J642268 | antun | B2 | göra mot | nodarīt |
| J459993 | eigenartig | B2 | egendomlig | savāds |
| J704632 | engagieren | B2 | anlita | angažēt |
| J316630 | der Teufel | B2 | djävul | velns |
| J212512 | beeindruckend | B2 | imponerande | iespaidīgs |
| J471003 | hegen | B2 | hysa | lolot |
| J519365 | identisch | B2 | identisk | identisks |
| J200139 | der Italiener | B2 | italienare | itālis |
| J477494 | heulen | B2 | gråta | raudāt |
| J412341 | das Attentat | B2 | attentat | atentāts |
| J709596 | das Turnier | B2 | turnering | turnīrs |
| J423655 | einbringen | B2 | inbringa | ienest |
| J141078 | der Kumpel | B2 | kompis | draugs |
| J320199 | die Abreise | B2 | avresa | aizbraukšana |
| J890024 | der Knast | B2 | fnissa | cietums |
| J114717 | lesbisch | B2 | lesbisk | lesbisks |
| J446867 | ansonsten | B2 | annars | citādi |
| J504741 | runter | B2 | Ned | lejā |
| J512992 | offensichtlich | B2 | uppenbarligen | acīmredzami |
| J563871 | arabisch | B2 | arabisk | arābu |
| J235654 | die Patrouille | B2 | patrull | patruļa |
| J829591 | der Verlass | B2 | pålitlighet | paļaušanās |
| J472672 | selbe | B2 | samma | tas pats |
| J229599 | programmieren | B2 | At programmere | programmēt |
| J233116 | der Freak | B2 | freak | dīvainis |
| J745859 | wovor | B2 | vad ... för | no kā |
| J403932 | das Medium | B2 | medium | medijs |
| J847376 | das Meeting | B2 | möte | sanāksme |
| J364563 | der Tumor | B2 | tumör | audzējs |
| J365572 | armselig | B2 | ynklig | nožēlojams |
| J122796 | vorgehen | B2 | gå tillväga | rīkoties |
| J862349 | das Monster | B2 | monster | briesmonis |
| J291741 | leidenschaftlich | B2 | passionerad | kaislīgs |
| J178919 | offenbaren | B2 | uppenbara | atklāt |
| J247303 | der Whisky | B2 | whisky • viskijs | viskijs |
| J551091 | weswegen | B2 | varför | kāpēc |
| J757546 | vergeben | B2 | förlåta | piedot |
| J503846 | das Argument | B2 | argument | arguments |
| J812809 | zur | B2 | till | uz (zu + der) |
| J738955 | keinerlei | B2 | ingen som helst | nekāds |
| J457547 | der Tower | B2 | flygledartorn | vadības tornis |
| J800504 | beinhalten | B2 | At indeholde | ietvert |
| J683329 | bestens | B2 | utmärkt | vislabāk |
| J353948 | hopp | B2 | hopp | hop |
| J239321 | besorgt | B2 | orolig | norūpējies |
| J879317 | die Ausschau | B2 | utkik | raudzīšanās |
| J946616 | deaktivieren | B2 | inaktivera | deaktivizēt |
| J604831 | apropos | B2 | apropå | starp citu |
| J768607 | der Vetter | B2 | kusin | brālēns |
| J695062 | die Galaxie | B2 | galax | galaktika |
| J538050 | das Quartier | B2 | logi | mītne |
| J361292 | das Finale | B2 | final | fināls |
| J195085 | beichten | B2 | bikta | izsūdzēt grēkus |
