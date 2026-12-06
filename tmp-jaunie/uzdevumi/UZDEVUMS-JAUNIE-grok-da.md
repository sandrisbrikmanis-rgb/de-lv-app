# UZDEVUMS: dāņu (DA) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/da.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — DĀŅU (DA).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Pirmais burts lielais. Darbības vārds formā „At …” (At købe). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J775852 | der Mexikaner | A1 | Mexicaner | meksikānis |
| J292390 | der Vermieter | A1 | Udlejer | izīrētājs |
| J956556 | die Ehefrau | A1 | Hustru | sieva |
| J403111 | überweisen | A1 | At overføre | pārskaitīt |
| J547786 | der Familienname | A1 | Efternavn | uzvārds |
| J257259 | das Wort | A1 | Ord | vārds |
| J997289 | Mexiko | A1 | Mexico | Meksika |
| J661896 | die Papiere | A1 | Papirer | dokumenti |
| J856354 | geöffnet | A1 | Åben | atvērts |
| J921843 | die Durchsage | A1 | Højttalermeddelelse | paziņojums pa skaļruni |
| J770995 | das Einzelzimmer | A1 | Enkeltværelse | vienvietīgs numurs |
| J710464 | buchstabieren | A1 | At stave | nosaukt pa burtiem |
| J876663 | die Praxis | A1 | Lægepraksis | ārsta prakse |
| J206993 | ausfüllen | A1 | At udfylde | aizpildīt |
| J565541 | mitbringen | A1 | At tage med | atnest līdzi |
| J246755 | das Hobby | A1 | Hobby | hobijs |
| J292698 | der Test | A1 | Test | tests |
| J941620 | die Oma | A1 | Bedstemor | vecmāmiņa |
| J417741 | die Disco | A1 | Diskotek | diskotēka |
| J593318 | einkaufen | A1 | At handle ind • iepirkties | iepirkties |
| J360859 | der Hausmann | A1 | Hjemmegående mand | mājsaimnieks |
| J424501 | die Wohnung | A1 | Lejlighed | dzīvoklis |
| J529890 | hallo | A1 | Hej | sveiki |
| J463165 | der Ausgang | A1 | Udgang | izeja |
| J884726 | der Ausländer | A1 | Udlænding | ārzemnieks |
| J920853 | die Freizeit | A1 | Fritid | brīvais laiks |
| J784833 | die Auskunft | A1 | Oplysning | uzziņa |
| J238594 | aussehen | A1 | Tyrker | izskatīties |
| J583214 | man | A1 | Man | (vispārīgs teikuma priekšmets) |
| J837732 | der/die Deutsche | A1 | Tysker | vācietis |
| J271147 | Finnland | A1 | Finland | Somija |
| J308873 | wunderbar | A1 | Vidunderlig | brīnišķīgs |
| J446994 | das Fahrrad | A1 | Cykel | velosipēds |
| J948840 | danke | A1 | Tak | paldies |
| J619215 | wir | A1 | Vi | mēs |
| J655493 | das Frühjahr | A1 | Forår | pavasaris |
| J684538 | abfliegen | A1 | At flyve af sted | izlidot |
| J315497 | das Baby | A1 | Baby | zīdainis |
| J527151 | die Zeitung | A1 | Avis | avīze |
| J332107 | circa | A1 | Cirka | apmēram |
| J764264 | der Opa | A1 | Bedstefar | vectētiņš |
| J815916 | möchten | A1 | At ville gerne | vēlēties |
| J912306 | die Fahrkarte | A1 | Billet | braukšanas biļete |
| J389743 | kriegen | A1 | At få | dabūt |
| J938434 | die Finnin | A1 | Finsk kvinde | soma |
| J956661 | ausmachen | A1 | At slukke | izslēgt |
| J400293 | der Finne | A1 | Finne | soms |
| J441623 | die Aussage | A1 | Udsagn | apgalvojums |
| J343070 | der Ehemann | A1 | Ægtemand | vīrs |
| J802746 | duschen | A1 | At gå i bad | iet dušā |
| J289640 | tschüss | A1 | Hej hej | atā |
| J782563 | geschlossen | A1 | Lukket | slēgts |
| J700163 | daneben | A1 | Ved siden af | blakus |
| J189407 | ankreuzen | A1 | At sætte kryds ved | atzīmēt ar krustiņu |
| J195478 | der Verkäufer | A1 | Sælger | pārdevējs |
| J766306 | der Familienname | A1 | etternavn | uzvārds |
| J422974 | minus | A1 | Minus | mīnus |
| J798099 | der Geburtsort | A1 | Fødested | dzimšanas vieta |
| J205572 | der/die Erwachsene | A1 | Voksen | pieaugušais |
| J895233 | zahlen | A1 | At betale | maksāt |
| J991609 | plus | A1 | Plus | plus |
| J419021 | die Ansage | A1 | Meddelelse | paziņojums |
| J402782 | Deutschland | A1 | Tyskland | Vācija |
| J731205 | wohin | A1 | Hvorhen | uz kurieni |
| J594838 | das Geburtsjahr | A1 | Fødselsår | dzimšanas gads |
| J163225 | wohnen | A1 | At bo | dzīvot |
| J507225 | später | A1 | Senere | vēlāk |
| J619939 | das Ausland | A1 | Udland | ārzemes |
| J899249 | der Arbeitsplatz | A1 | Arbejdsplads | darbavieta |
| J472586 | die Hausaufgabe | A1 | Lektie | mājasdarbs |
| J700413 | das Apartment | A1 | Lejlighed | apartaments |
| J374348 | die Praxis | A1 | Lægepraksis • ārsta prakse | ārsta prakse |
| J788197 | das Praktikum | A1 | Praktik | prakse |
| J965572 | aussehen | A1 | At se ud | izskatīties |
| J633399 | mitkommen | A1 | At komme med | nākt līdzi |
| J353693 | die Woche | A1 | Uge | nedēļa |
| J833974 | woher | A1 | Hvorfra | no kurienes |
| J514083 | die Entschuldigung | A1 | Undskyldning | atvainošanās |
| J283378 | einkaufen | A1 | At handle ind | iepirkties |
| J916363 | das Studium | A1 | Studium | studijas |
| J289167 | der Türke | A1 | Tyrker | turks |
| J375237 | der Ausflug | A1 | Udflugt | ekskursija |
| J527682 | das Doppelzimmer | A1 | Dobbeltværelse | divvietīgs numurs |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J416887 | der Supermarkt | A2 | stormarknad | lielveikals |
| J931454 | der Krankenpfleger | A2 | Sygeplejerske | medbrālis |
| J403193 | mittwochs | A2 | Om onsdagen | trešdienās |
| J476338 | der Wunsch | A2 | Ønske | vēlēšanās |
| J451946 | der/das Blog | A2 | Blog | blogs |
| J967074 | der Club | A2 | Klub | klubs |
| J605772 | das Team | A2 | Hold | komanda |
| J459307 | der Sportplatz | A2 | Om onsdagen | sporta laukums |
| J839489 | vorher | A2 | Før | iepriekš |
| J332175 | der Babysitter | A2 | Babysitter | aukle |
| J673563 | der Handwerker | A2 | Håndværker | amatnieks |
| J399537 | der Techniker | A2 | Tekniker | tehniķis |
| J188980 | der Auszubildender | A2 | Lærling | māceklis |
| J957169 | die Baustelle | A2 | Byggeplads | būvlaukums |
| J605682 | das Quiz | A2 | Quiz | viktorīna |
| J727888 | schweizerisch | A2 | Rabat | šveiciešu |
| J574884 | online | A2 | Online | tiešsaistē |
| J739364 | chatten | A2 | At chatte | čatot |
| J541880 | das Taschengeld | A2 | Lommepenge | kabatas nauda |
| J594353 | das Wohnzimmer | A2 | Stue | dzīvojamā istaba |
| J240564 | samstags | A2 | Om lørdagen | sestdienās |
| J280577 | die Geldbörse | A2 | Pung | maks |
| J813312 | der Fahrplan | A2 | Køreplan | kustības saraksts |
| J358812 | die Wurst | A2 | Pølse | desa |
| J662482 | nächste | A2 | Næste | nākamais |
| J972180 | freitags | A2 | Om fredagen | piektdienās |
| J940873 | zeigen | A2 | At vise | rādīt |
| J486863 | der Polizist | A2 | Politibetjent | policists |
| J334190 | der Zettel | A2 | Seddel • zīmīte | zīmīte |
| J183870 | wirklich | A2 | Virkelig | tiešām |
| J667281 | der Star | A2 | Stjerne | zvaigzne |
| J900423 | blöd | A2 | Dum | stulbs |
| J340976 | das Produkt | A2 | Produkt | produkts |
| J484961 | der Schweizer | A2 | Schweizer | šveicietis |
| J709756 | das Rezept | A2 | Opskrift | recepte |
| J590141 | die Ausbildung | A2 | Uddannelse | izglītība |
| J101562 | ausruhen | A2 | At hvile sig | atpūsties |
| J291202 | planen | A2 | At planlægge | plānot |
| J114430 | der Mechaniker | A2 | Mekaniker | mehāniķis |
| J113703 | der Stadtplan | A2 | Bykort | pilsētas plāns |
| J305779 | hoffentlich | A2 | Forhåbentlig | cerams |
| J727763 | renovieren | A2 | At renovere | remontēt |
| J766943 | wenigstens | A2 | I det mindste | vismaz |
| J578606 | das Konzert | A2 | Koncert | koncerts |
| J194834 | Europa | A2 | Europa | Eiropa |
| J299675 | der Motorroller | A2 | Scooter | motorollers |
| J721339 | die Ampel | A2 | Trafiklys | luksofors |
| J573020 | der/das Laptop | A2 | Bærbar computer | klēpjdators |
| J210580 | die Süßigkeiten | A2 | Slik | saldumi |
| J943513 | ausgeben | A2 | At bruge | tērēt |
| J786533 | der Krimi | A2 | Krimi | detektīvfilma |
| J506214 | super | A2 | Super | lielisks |
| J354510 | die Ermäßigung | A2 | Rabat | atlaide |
| J108446 | der Name | A2 | Navn | vārds (personas) |
| J498790 | das Zelt | A2 | Telt | telts |
| J979745 | die Zeitschrift | A2 | Tidsskrift | žurnāls |
| J703863 | die Nudel | A2 | Nudel | nūdele |
| J640264 | der Winter | A2 | Vinter | ziema |
| J269406 | diskutieren | A2 | At diskutere | diskutēt |
| J868950 | das Stockwerk | A2 | Etage | stāvs |
| J450379 | der Fotoapparat | A2 | Kamera | fotoaparāts |
| J563927 | fotografieren | A2 | Quiz | fotografēt |
| J888008 | beenden | A2 | At afslutte | pabeigt |
| J827737 | als | A2 | Som | kā |
| J909328 | der Österreicher | A2 | Østriger | austrietis |
| J857624 | Luxemburg | A2 | Luxembourg | Luksemburga |
| J227705 | vorn | A2 | Foran | priekšā |
| J236243 | preiswert | A2 | Billig | izdevīgs |
| J951249 | die Ahnung | A2 | Anelse | nojauta |
| J953544 | das Poster | A2 | Plakat | plakāts |
| J369004 | buchen | A2 | At booke | rezervēt |
| J652263 | auspacken | A2 | At pakke ud | izsaiņot |
| J576288 | raus | A2 | Ud | ārā |
| J510570 | typisch | A2 | Typisk | tipisks |
| J803104 | das Radio | A2 | Radio | radio |
| J147546 | die Grippe | A2 | Influenza | gripa |
| J663861 | österreichisch | A2 | Østrigsk | austriešu |
| J271333 | witzig | A2 | Morsom | asprātīgs |
| J425678 | der Tipp | A2 | Tip | padoms |
| J941314 | der Ehepartner | A2 | Ægtefælle | laulātais draugs |
| J515728 | das Schlafzimmer | A2 | Soveværelse | guļamistaba |
| J205629 | der/das Link | A2 | Link | saite |
| J223496 | der Angestellter | A2 | Ansat | darbinieks |
| J166522 | der Supermarkt | A2 | Supermarked | lielveikals |
| J586919 | der Hamburger | A2 | Hamburger | hamburgers |
| J984516 | beantworten | A2 | At besvare | atbildēt |
| J623705 | der Rundgang | A2 | Rundvisning | apskates gājiens |
| J402304 | der Luxemburger | A2 | Luxembourger | luksemburgietis |
| J896535 | dienstags | A2 | Om tirsdagen | otrdienās |
| J350576 | sonntags | A2 | Om søndagen | svētdienās |
| J207307 | die Kenntnisse | A2 | Kundskaber | zināšanas |
| J960966 | die Gabel | A2 | Gaffel • dakša | dakša |
| J306220 | kontrollieren | A2 | At kontrollere | pārbaudīt |
| J229857 | der Zettel | A2 | Seddel | zīmīte |
| J353882 | das Zentrum | A2 | Centrum | centrs |
| J442090 | fantastisch | A2 | Fantastisk | fantastisks |
| J503517 | der Witz | A2 | Vittighed | joks |
| J147744 | die Fundsachen | A2 | Hittegods | atrastās mantas |
| J428567 | basteln | A2 | At lave håndarbejde | meistarot |
| J991706 | die Wolke | A2 | Sky | mākonis |
| J673533 | stressig | A2 | Stressende | saspringts |
| J731777 | wünschen | A2 | At ønske | vēlēt |
| J860774 | der Umzug | A2 | Flytning | pārcelšanās |
| J418456 | die Suppe | A2 | Suppe | zupa |
| J605349 | der Arbeitstag | A2 | Arbejdsdag | darbdiena |
| J844760 | sportlich | A2 | Sportslig | sportisks |
| J877680 | der Workshop | A2 | Workshop | darbnīca |
| J487985 | das Festival | A2 | Festival | festivāls |
| J989682 | montags | A2 | Om mandagen | pirmdienās |
| J325248 | außer | A2 | Undtagen | izņemot |
| J888889 | die Zahl | A2 | Tal | skaitlis |
| J808315 | nebenan | A2 | Ved siden af | blakus |
| J385866 | komisch | A2 | Mærkelig | dīvains |
| J107168 | ausgehen | A2 | At gå ud | iziet (izklaidēties) |
| J891106 | das Projekt | A2 | Projekt | projekts |
| J509625 | luxemburgisch | A2 | Luxembourgsk | luksemburgiešu |
| J395639 | die Gabel | A2 | Gaffel | dakša |
| J800588 | Österreich | A2 | Østrig | Austrija |
| J861192 | die Verspätung | A2 | Forsinkelse | kavēšanās |
| J914397 | surfen | A2 | At surfe | sērfot |
| J566216 | sympathisch | A2 | Sympatisk | simpātisks |
| J535434 | die Reinigung | A2 | Renseri | ķīmiskā tīrītava |
| J270492 | leidtun | A2 | At gøre ondt | būt žēl |
| J374534 | romantisch | A2 | Romantisk | romantisks |
| J834558 | aufregend | A2 | Spændende | aizraujošs |
| J434491 | fotografieren | A2 | At fotografere | fotografēt |
| J896339 | das Tablet | A2 | Tablet | planšetdators |
| J999739 | der Zahn | A2 | Tand | zobs |
| J746378 | schweizerisch | A2 | Schweizisk | šveiciešu |
| J716354 | viermal | A2 | Fire gange | četras reizes |
| J571263 | donnerstags | A2 | Om torsdagen | ceturtdienās |
| J854882 | der Sportplatz | A2 | Sportsplads | sporta laukums |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J488395 | überprüfen | B1 | At kontrollere | pārbaudīt |
| J826100 | ausrichten | B1 | framföra | nodot (ziņu) |
| J332558 | Medien | B1 | Medier | plašsaziņas līdzekļi |
| J820405 | ausdrucken | B1 | At printe | izdrukāt |
| J598012 | der Bundeskanzler | B1 | Forbundskansler | federālais kanclers |
| J197948 | der Trend | B1 | Trend | tendence |
| J727550 | das Mobiltelefon | B1 | Mobiltelefon | mobilais tālrunis |
| J572992 | die Überzeugung | B1 | Overbevisning | pārliecība |
| J117171 | die Wiederholung | B1 | Gentagelse | atkārtojums |
| J789322 | die Übernachtung | B1 | Overnatning | nakšņošana |
| J720526 | das Taschentuch | B1 | Lommetørklæde | kabatlakats |
| J461320 | der Architekt | B1 | Arkitekt | arhitekts |
| J169814 | vorne | B1 | Foran | priekšā |
| J418596 | zukünftig | B1 | Fremtidig | nākotnes |
| J226958 | die Entlassung | B1 | Afskedigelse | atlaišana |
| J882254 | virtuell | B1 | Virtuel | virtuāls |
| J526410 | das Golf | B1 | Golf | golfs |
| J840523 | die Entscheidung | B1 | Beslutning | lēmums |
| J869594 | die DVD | B1 | Dvd | DVD |
| J387834 | das Zeichen | B1 | Tegn | zīme |
| J886903 | das Hühnchen | B1 | Kylling | cālis |
| J383987 | die Unterlagen | B1 | Dokumenter • dokumenti | dokumenti |
| J980746 | das Mountainbike | B1 | Mountainbike • kalnu velosipēds | kalnu velosipēds |
| J698050 | das Souvenir | B1 | Souvenir | suvenīrs |
| J826521 | die Wunde | B1 | Sår | brūce |
| J106748 | das Abo | B1 | Abonnement | abonements |
| J494289 | konservativ | B1 | Kylling | konservatīvs |
| J314699 | die Zeugin | B1 | Vidne | lieciniece |
| J914547 | anerkennen | B1 | At anerkende | atzīt |
| J604090 | der Pfleger | B1 | Plejer | kopējs |
| J190455 | die Zange | B1 | Tang | knaibles |
| J708364 | die Forschung | B1 | Forskning | pētniecība |
| J751113 | die Show | B1 | Show | šovs |
| J534036 | der Ausdruck | B1 | Udtryk | izteiciens |
| J455898 | ausreichen | B1 | At slå til | pietikt |
| J400992 | die Mobilität | B1 | rörlighet | mobilitāte |
| J158793 | die Mülltonne | B1 | Skraldespand | atkritumu konteiners |
| J833060 | auseinander | B1 | Fra hinanden | šķirti |
| J204242 | das Wörterbuch | B1 | Ordbog | vārdnīca |
| J159252 | die Wirtschaft | B1 | Økonomi | saimniecība |
| J292432 | mailen | B1 | At maile | sūtīt e-pastu |
| J225879 | das Forum | B1 | Forum | forums |
| J575812 | anschaffen | B1 | At anskaffe | iegādāties |
| J188628 | türkisch | B1 | Tyrkisk | turku |
| J294644 | die Besprechung | B1 | Møde | apspriede |
| J630780 | die Fußgängerzone | B1 | Gågade | gājēju zona |
| J805219 | taub | B1 | Døv | kurls |
| J914438 | das Waschmittel | B1 | Vaskemiddel | mazgāšanas līdzeklis |
| J993187 | die Aushilfe | B1 | Afløser | palīgstrādnieks |
| J503085 | worum | B1 | Hvad ... om | par ko |
| J740748 | der Alltag | B1 | Hverdag | ikdiena |
| J307098 | der/das Plastik | B1 | Plastik • plastmasa | plastmasa |
| J884834 | der Transport | B1 | Transport | transports |
| J178031 | die Integration | B1 | Integration | integrācija |
| J309769 | die Zahncreme | B1 | Tandpasta | zobu pasta |
| J353992 | der Steward | B1 | Steward | stjuarts |
| J172364 | das Verständnis | B1 | Forståelse | sapratne |
| J943299 | hochladen | B1 | At uploade | augšupielādēt |
| J639696 | theoretisch | B1 | Teoretisk | teorētisks |
| J306648 | die Metropole | B1 | Metropol | metropole |
| J264889 | die Ausgabe | B1 | Udgave | izdevums |
| J184991 | traditionell | B1 | Traditionel | tradicionāls |
| J177418 | der Wirt | B1 | Vært | krodzinieks |
| J782222 | der Rechner | B1 | Computer | dators |
| J898172 | betreuen | B1 | At tage sig af | aprūpēt |
| J856665 | ansprechen | B1 | At henvende sig til | uzrunāt |
| J814544 | die Wanderung | B1 | Vandretur | pārgājiens |
| J688271 | die Software | B1 | Software | programmatūra |
| J361045 | soviel | B1 | Så vidt | cik |
| J759045 | realistisch | B1 | Realistisk | reālistisks |
| J285503 | regional | B1 | Regional | reģionāls |
| J803543 | einzahlen | B1 | At indbetale | iemaksāt |
| J822996 | cool | B1 | Sej | forši |
| J260488 | der Bikini | B1 | Bikini | bikini |
| J429543 | die Therapie | B1 | Terapi | terapija |
| J867377 | der Zeitpunkt | B1 | Tidspunkt | brīdis |
| J893840 | vorhaben | B1 | At have i sinde | plānot |
| J983248 | die Biologie | B1 | Biologi | bioloģija |
| J710377 | die Couch | B1 | Sofa | dīvāns |
| J355607 | der Protest | B1 | Protest | protests |
| J764643 | absolut | B1 | Absolut | absolūti |
| J969293 | die Personalien | B1 | Personoplysninger | personas dati |
| J282371 | die Schulden | B1 | Gæld | parādi |
| J258525 | statistisch | B1 | Statistisk | statistisks |
| J471845 | die Sauce | B1 | Sovs | mērce |
| J832810 | der Antwortbogen | B1 | Svarark | atbilžu lapa |
| J102618 | die Tastatur | B1 | Tastatur | tastatūra |
| J867024 | das Buffet | B1 | Buffet | bufete |
| J438071 | die Fachfrau | B1 | Fagkvinde | speciāliste |
| J200445 | anzeigen | B1 | At anmelde | ziņot (policijai) |
| J558282 | die Förderung | B1 | Støtte | atbalsts |
| J158250 | das Müsli | B1 | Müsli | musli |
| J183792 | aufwachen | B1 | At vågne | pamosties |
| J978183 | der Einbruch | B1 | Indbrud | ielaušanās |
| J513499 | die Methode | B1 | Metode | metode |
| J827207 | nützen | B1 | At nytte | noderēt |
| J769743 | das Netzwerk | B1 | Netværk | tīkls |
| J895537 | der Abfalleimer | B1 | Skraldespand | atkritumu tvertne |
| J421366 | der Tagesablauf | B1 | Dagsrytme | dienas kārtība |
| J558615 | der Betreuer | B1 | Vejleder | aprūpētājs |
| J304765 | pauschal | B1 | Samlet | kopumā |
| J701915 | die Kommunikation | B1 | Kommunikation | saziņa |
| J919924 | der Geldautomat | B1 | Pengeautomat | bankomāts |
| J691181 | die Jugendherberge | B1 | Vandrerhjem | jauniešu viesnīca |
| J176577 | feucht | B1 | Fugtig | mitrs |
| J834043 | dekorieren | B1 | At dekorere | dekorēt |
| J144461 | der Umweltschutz | B1 | Miljøbeskyttelse | vides aizsardzība |
| J265139 | die Enttäuschung | B1 | Skuffelse | vilšanās |
| J202984 | jederzeit | B1 | Når som helst | jebkurā laikā |
| J315449 | der/die Studierende | B1 | Studerende | students |
| J792750 | die Mathe | B1 | Matematik | matemātika |
| J830944 | der Kopierer | B1 | Kopimaskine | kopētājs |
| J450915 | die Konkurrenz | B1 | Konkurrence | konkurence |
| J625986 | der Nationalfeiertag | B1 | Nationaldag | valsts svētki |
| J634218 | verschmutzen | B1 | At forurene | piesārņot |
| J689357 | gleichfalls | B1 | I lige måde | tāpat arī jums |
| J801524 | umso | B1 | Desto | jo |
| J248702 | die Müllabfuhr | B1 | Renovation | atkritumu izvešana |
| J634347 | das Dessert | B1 | Forkølet | deserts |
| J333389 | konsumieren | B1 | At forbruge | patērēt |
| J806835 | der Verlierer | B1 | Taber | zaudētājs |
| J656742 | die Einzahlung | B1 | Indbetaling | iemaksa |
| J591536 | das Zertifikat | B1 | Certifikat | sertifikāts |
| J328233 | der Ukrainer | B1 | Ukrainer | ukrainis |
| J626171 | stilistisch | B1 | Stilistisk | stilistisks |
| J828814 | die Reservierung | B1 | Reservation | rezervācija |
| J459972 | der Radfahrer | B1 | Dokumenter | velosipēdists |
| J578820 | voraussichtlich | B1 | Formentlig | paredzams |
| J555591 | die Reklame | B1 | Reklame | reklāma |
| J814423 | zentral | B1 | Central | centrāls |
| J144285 | aufschreiben | B1 | At skrive ned | pierakstīt |
| J158084 | das Studio | B1 | Studie | studija |
| J713255 | anhaben | B1 | At have på | būt mugurā |
| J119729 | die Wirkung | B1 | Virkning | iedarbība |
| J894969 | Daten | B1 | Data | dati |
| J765267 | ankündigen | B1 | At bebude | paziņot |
| J686107 | interkulturell | B1 | Interkulturel | starpkultūru |
| J943303 | hinweisen | B1 | At henvise | norādīt |
| J275217 | strafbar | B1 | Strafbar | sodāms |
| J752192 | zugehen | B1 | At gå for sig | notikt |
| J300783 | die Überstunde | B1 | Overarbejdstime | virsstunda |
| J471775 | das Kennzeichen | B1 | Nummerplade | numura zīme |
| J970516 | der Laster | B1 | Lastbil | kravas automašīna |
| J928923 | der Hersteller | B1 | Producent | ražotājs |
| J812688 | die City | B1 | Bymidte | pilsētas centrs |
| J777010 | Schweiz | B1 | Schweiz | Šveice |
| J485388 | siezen | B1 | At sige De til | uzrunāt ar „Sie” |
| J231889 | hinterher | B1 | Bagefter | pēc tam |
| J679844 | der Anbieter | B1 | Udbyder | pakalpojumu sniedzējs |
| J387261 | zerstören | B1 | At ødelægge | iznīcināt |
| J405399 | viertens | B1 | For det fjerde | ceturtkārt |
| J784288 | die Badewanne | B1 | Badekar | vanna |
| J957058 | unterschiedlich | B1 | Forskellig | atšķirīgs |
| J463175 | der Lerner | B1 | Elev | apguvējs |
| J377536 | befriedigend | B1 | tillfredsställande | apmierinošs |
| J465787 | rauf | B1 | Op | augšā |
| J550560 | sinnvoll | B1 | Meningsfuld | jēgpilns |
| J322641 | wirken | B1 | At virke | iedarboties |
| J605150 | die Grafik | B1 | Grafik | grafika |
| J522552 | zumindest | B1 | I det mindste | vismaz |
| J715060 | die Statistik | B1 | Statistik | statistika |
| J370428 | der/die Tote | B1 | Død | mirušais |
| J610648 | die Struktur | B1 | Struktur | struktūra |
| J740690 | die Fitness | B1 | Fitness | fitness |
| J660471 | alternativ | B1 | Alternativ | alternatīvs |
| J892345 | der Ukrainer | B1 | ukrainare | ukrainis |
| J978855 | genauso | B1 | Lige så | tieši tāpat |
| J634200 | verpflegen | B1 | At forpleje | ēdināt |
| J571641 | worüber | B1 | Hvad ... om | par ko |
| J761804 | violett | B1 | Violet | violets |
| J433270 | das Girokonto | B1 | Lønkonto | norēķinu konts |
| J749934 | der Moderator | B1 | Vært | vadītājs (raidījuma) |
| J385822 | außen | B1 | Udenfor | ārpusē |
| J452688 | zusätzlich | B1 | Ekstra | papildu |
| J369465 | das Erlebnis | B1 | Oplevelse | piedzīvojums |
| J110125 | der Wohnsitz | B1 | Folkeregisteradresse | dzīvesvieta (deklarētā) |
| J569297 | hupen | B1 | At dytte | taurēt |
| J394097 | die Tradition | B1 | Tradition | tradīcija |
| J638033 | städtisch | B1 | Kommunal | pilsētas |
| J255752 | der Snack | B1 | Snack | uzkoda |
| J764740 | entsorgen | B1 | At bortskaffe | utilizēt |
| J435997 | dauernd | B1 | Hele tiden | nepārtraukti |
| J761817 | die Zeichnung | B1 | Tegning | zīmējums |
| J756133 | wütend | B1 | Rasende | nikns |
| J187019 | Ostsee | B1 | Østersøen | Baltijas jūra |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J159131 | das Mineralwasser | B1 | Mineralvand | minerālūdens |
| J488109 | passiv | B1 | Passiv | pasīvs |
| J389124 | runterwerfen | B1 | At kaste ned | nomest lejā |
| J904435 | spüren | B1 | At mærke | sajust |
| J925902 | der Bauernhof | B1 | Bondegård | lauku sēta |
| J332343 | der Mieter | B1 | Lejer | īrnieks |
| J779974 | der Metzger | B1 | Slagter | miesnieks |
| J650517 | anschließen | B1 | At tilslutte | pieslēgt |
| J693224 | die Zustimmung | B1 | Samtykke | piekrišana |
| J275237 | das Trinkgeld | B1 | Drikkepenge | dzeramnauda |
| J905753 | der Tourismus | B1 | Turisme | tūrisms |
| J114748 | die Broschüre | B1 | Brochure | brošūra |
| J138821 | die Unterlagen | B1 | Dokumenter | dokumenti |
| J800806 | genehmigen | B1 | At godkende | atļaut |
| J572756 | spazieren | B1 | At spadsere | pastaigāties |
| J404518 | die Verabredung | B1 | Aftale | tikšanās |
| J822202 | konservativ | B1 | Konservativ | konservatīvs |
| J182528 | die Zweitsprache | B1 | Andetsprog | otrā valoda |
| J212010 | die Erhöhung | B1 | Forhøjelse | paaugstinājums |
| J644915 | abbiegen | B1 | Efteruddannelse | nogriezties |
| J406421 | die Milliarde | B1 | Milliard | miljards |
| J439321 | die Übersetzung | B1 | Oversættelse | tulkojums |
| J196701 | farbig | B1 | Farvet | krāsains |
| J448596 | normalerweise | B1 | Normalt | parasti |
| J420028 | minimal | B1 | Minimal | minimāls |
| J733994 | die Bedienungsanleitung | B1 | Brugsanvisning | lietošanas instrukcija |
| J278864 | die Qualifikation | B1 | Kvalifikation | kvalifikācija |
| J619380 | die Unterstützung | B1 | Støtte | atbalsts |
| J999353 | der Einfall | B1 | Indfald | ideja |
| J421251 | die Anwältin | B1 | Advokat | advokāte |
| J208075 | der Verbrecher | B1 | Forbryder | noziedznieks |
| J557843 | die Wissenschaft | B1 | Videnskab | zinātne |
| J884848 | beruflich | B1 | Faglig | profesionāls |
| J422656 | tagsüber | B1 | Om dagen | dienā |
| J222616 | der Bundestag | B1 | Forbundsdag | Bundestāgs |
| J686605 | die Terrasse | B1 | Terrasse | terase |
| J744127 | anschnallen | B1 | At spænde sikkerhedsselen | piesprādzēties |
| J643913 | der Krankenwagen | B1 | Ambulance | ātrā palīdzība |
| J459126 | das Modul | B1 | Modul | modulis |
| J610127 | die Präsentation | B1 | Præsentation | prezentācija |
| J737839 | vormittags | B1 | Om formiddagen | priekšpusdienā |
| J495790 | die Planung | B1 | Planlægning | plānošana |
| J320859 | wohl | B1 | Nok | laikam |
| J869842 | zahlreich | B1 | Talrig | daudzi |
| J463492 | googeln | B1 | At google | meklēt Google |
| J529545 | waagerecht | B1 | Vandret | horizontāls |
| J362782 | ernsthaft | B1 | Seriøs | nopietns |
| J186653 | der Pinguin | B1 | Pingvin | pingvīns |
| J761012 | ängstlich | B1 | Lærling | bailīgs |
| J204410 | die Wolle | B1 | Uld | vilna |
| J658119 | das Prost | B1 | Skål | prieka! |
| J547703 | ausrichten | B1 | At overbringe | nodot (ziņu) |
| J699125 | die Annonce | B1 | Annonce | sludinājums |
| J521306 | die Migration | B1 | Migration | migrācija |
| J609157 | der Beleg | B1 | Kvittering | čeks |
| J478916 | der Lift | B1 | Elevator | lifts |
| J642422 | das Abonnement | B1 | Abonnement | abonements |
| J230121 | rechtlich | B1 | Juridisk | juridisks |
| J327978 | abwärts | B1 | Nedad | lejup |
| J912590 | sodass | B1 | Så | tā ka |
| J658436 | das Jahrtausend | B1 | Årtusinde | gadu tūkstotis |
| J134816 | der Wohnort | B1 | Bopæl | dzīvesvieta |
| J148563 | die Arbeitsstelle | B1 | Arbejdsplads | darbavieta |
| J102530 | die Zahlung | B1 | Betaling | maksājums |
| J422456 | die Nachhilfe | B1 | Lektiehjælp | privātstundas |
| J691674 | die Uniform | B1 | Uniform | uniforma |
| J874355 | begeistert | B1 | Begejstret | sajūsmināts |
| J839186 | die Akademie | B1 | Akademi | akadēmija |
| J359458 | der Azubi | B1 | Lærling | māceklis |
| J310975 | feststehen | B1 | At stå fast | būt noteiktam |
| J870978 | ausschließen | B1 | At udelukke | izslēgt |
| J858124 | der Gehsteig | B1 | Fortov | ietve |
| J115700 | die Halbpension | B1 | Halvpension | pusiepansija |
| J417260 | ukrainisch | B1 | Ukrainsk | ukraiņu |
| J609986 | der Intensivkurs | B1 | Intensivt kursus | intensīvais kurss |
| J932075 | die Kneipe | B1 | Værtshus | krogs |
| J632510 | präsentieren | B1 | At præsentere | prezentēt |
| J644341 | abmachen | B1 | At aftale | vienoties |
| J738209 | kopieren | B1 | At kopiere | kopēt |
| J270127 | Wunder | B1 | Mirakel | brīnums |
| J651365 | die Zahnbürste | B1 | Tandbørste | zobu birste |
| J940735 | die Versichertenkarte | B1 | Sundhedskort | apdrošināšanas karte |
| J377958 | tippen | B1 | At taste | rakstīt (uz tastatūras) |
| J153198 | der Strafzettel | B1 | Bøde | soda kvīts |
| J319193 | die Fantasie | B1 | Fantasi | fantāzija |
| J986212 | kaputtmachen | B1 | At ødelægge | salauzt |
| J473426 | abonnieren | B1 | At abonnere | abonēt |
| J159683 | selber | B1 | Selv | pats |
| J829984 | das Cola | B1 | Cola | kola |
| J269307 | vermissen | B1 | At savne | ilgoties |
| J769649 | zuschauen | B1 | At se på | skatīties |
| J922279 | das Steak | B1 | Bøf | steiks |
| J343780 | die Vermittlung | B1 | Formidling | starpniecība |
| J270833 | das Alphabet | B1 | Alfabet | alfabēts |
| J818567 | der Profisportler | B1 | Professionel sportsudøver | profesionāls sportists |
| J245375 | zelten | B1 | At campere | dzīvot teltī |
| J872518 | die Zutaten | B1 | Støtte | sastāvdaļas |
| J153431 | der Unternehmer | B1 | Vaskemiddel | uzņēmējs |
| J267502 | der Sozialarbeiter | B1 | Socialrådgiver | sociālais darbinieks |
| J251693 | der Profi | B1 | Professionel | profesionālis |
| J787278 | national | B1 | National | nacionāls |
| J264622 | der Minister | B1 | Minister | ministrs |
| J447933 | Tierpark | B1 | Zoologisk have | zooloģiskais dārzs |
| J758023 | das Tram | B1 | Sporvogn | tramvajs |
| J118705 | vorhin | B1 | Lige før | nupat |
| J255037 | die Feuerwehr | B1 | Brandvæsen | ugunsdzēsēji |
| J141083 | die Mahnung | B1 | Rykker | atgādinājums (par parādu) |
| J907701 | die Unterhaltung | B1 | Samtale | saruna |
| J546339 | die Zutaten | B1 | Ingredienser | sastāvdaļas |
| J946668 | betreuen | B1 | At tage sig af • aprūpēt | aprūpēt |
| J814616 | die Gitarre | B1 | Guitar | ģitāra |
| J699658 | der/das Terminal | B1 | Terminal | terminālis |
| J964470 | das Amt | B1 | Kontor | iestāde |
| J102556 | der Notruf | B1 | Nødopkald | ārkārtas izsaukums |
| J627384 | speziell | B1 | Speciel | īpašs |
| J236187 | die Mobilität | B1 | Mobilitet | mobilitāte |
| J191657 | der Unternehmer | B1 | Iværksætter | uzņēmējs |
| J257096 | der Radfahrer | B1 | Cyklist | velosipēdists |
| J159743 | das Verkehrszeichen | B1 | Færdselstavle | ceļa zīme |
| J694567 | abwaschen | B1 | At vaske op | mazgāt traukus |
| J206481 | Ukraine | B1 | Ukraine | Ukraina |
| J961965 | die Lehrstelle | B1 | Læreplads | mācekļa vieta |
| J539078 | die Türkei | B1 | Tyrkiet | Turcija |
| J159501 | der Kloß | B1 | Kødbolle | klimpa |
| J474476 | nirgendwo | B1 | Ingen steder | nekur |
| J658354 | flexibel | B1 | Fleksibel | elastīgs |
| J955994 | maximal | B1 | Højst | maksimāli |
| J594705 | das Suchtmittel | B1 | Rusmiddel | atkarību izraisoša viela |
| J128703 | zurechtkommen | B1 | At klare sig | tikt galā |
| J909648 | das Lexikon | B1 | Leksikon | enciklopēdija |
| J428666 | gewöhnt | B1 | Vant | pieradis |
| J634091 | der Bürgermeister | B1 | Borgmester | mērs |
| J428621 | die Trennung | B1 | Adskillelse | šķiršanās |
| J294429 | neulich | B1 | Forleden | nesen |
| J568764 | die Veranstaltung | B1 | Arrangement | pasākums |
| J164159 | die Betreuung | B1 | Pleje | aprūpe |
| J262948 | der Kunststoff | B1 | Plast | plastmasa |
| J955706 | der Bundespräsident | B1 | Forbundspræsident | federālais prezidents |
| J902619 | kritisch | B1 | Kritisk | kritisks |
| J321496 | staubsaugen | B1 | At støvsuge | sūkt putekļus |
| J189485 | die Begründung | B1 | Begrundelse | pamatojums |
| J425529 | das Sandwich | B1 | Sandwich | sviestmaize |
| J891421 | der Zeuge | B1 | Vidne | liecinieks |
| J286512 | abbiegen | B1 | At dreje | nogriezties |
| J469506 | ausländisch | B1 | Udenlandsk | ārzemju |
| J951340 | die Zeile | B1 | Linje | rinda |
| J549438 | der Schreck | B1 | Forskrækkelse | izbīlis |
| J482070 | die Überweisung | B1 | Overførsel | pārskaitījums |
| J691754 | salzig | B1 | Salt | sāļš |
| J509409 | spätestens | B1 | Senest | vēlākais |
| J902928 | zuordnen | B1 | At tilordne • piekārtot | piekārtot |
| J649983 | okay | B1 | Okay | labi |
| J218104 | zusagen | B1 | At sige ja | piekrist |
| J870345 | die Plattform | B1 | Platform | platforma |
| J116771 | lila | B1 | Lilla | violets |
| J990418 | die Ausnahme | B1 | Undtagelse | izņēmums |
| J669693 | die Infektion | B1 | Infektion | infekcija |
| J196669 | die Kindertagesstätte | B1 | Daginstitution | bērnudārzs |
| J410483 | zuständig | B1 | Ansvarlig | atbildīgs |
| J497108 | der/das Plastik | B1 | Plastik | plastmasa |
| J261820 | die Berufsschule | B1 | Erhvervsskole | arodskola |
| J403295 | finanziell | B1 | Finansiel | finansiāls |
| J781252 | die Reportage | B1 | Reportage | reportāža |
| J909906 | irgendwann | B1 | En dag | kādreiz |
| J161069 | die Rückmeldung | B1 | Tilbagemelding • atgriezeniskā saite | atgriezeniskā saite |
| J794155 | der Einbrecher | B1 | Indbrudstyv | kramplauzis |
| J577926 | der Song | B1 | Sang | dziesma |
| J695063 | die Überraschung | B1 | Overraskelse | pārsteigums |
| J508342 | die Diskothek | B1 | Diskotek | diskotēka |
| J929230 | der Kontinent | B1 | Kontinent | kontinents |
| J345828 | chic | B1 | Smart | elegants |
| J600421 | der Umtausch | B1 | Ombytning | apmaiņa |
| J593766 | der Swimmingpool | B1 | Swimmingpool | peldbaseins |
| J150148 | der Kloß | B1 | Kødbolle • klimpa | klimpa |
| J905971 | das Golfspiel | B1 | Golfspil | golfa spēle |
| J831549 | zugänglich | B1 | tilgjengelig | pieejams |
| J310787 | die Teilzeit | B1 | Deltid | nepilna slodze |
| J551958 | zuordnen | B1 | At tilordne | piekārtot |
| J686958 | digital | B1 | Digital | digitāls |
| J472127 | mittags | B1 | Ved middagstid | pusdienlaikā |
| J942712 | zählen | B1 | At tælle | skaitīt |
| J395262 | der Friede | B1 | Fred | miers |
| J576822 | die Theorie | B1 | Teori | teorija |
| J107766 | der/die Kranke | B1 | Patient | slimnieks |
| J480101 | sämtliche | B1 | Samtlige | visi |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J462418 | die Betriebsrätin | B1 | Medlem af samarbejdsudvalget | uzņēmuma padomes locekle |
| J390735 | die Fortsetzung | B1 | Fortsættelse | turpinājums |
| J590120 | der Ingenieur | B1 | Ingeniør | inženieris |
| J489318 | wahnsinnig | B1 | Vanvittig | traks |
| J819232 | der Knödel | B1 | Melbolle | klimpa |
| J567122 | geschieden | B1 | Skilt | šķīries |
| J204887 | live | B1 | Direkte | tiešraidē |
| J778613 | voneinander | B1 | Fra hinanden | vienam no otra |
| J319786 | inklusive | B1 | Inklusive | ieskaitot |
| J337487 | der Manager | B1 | Leder | menedžeris |
| J918322 | ängstlich | B1 | Ængstelig | bailīgs |
| J282399 | die Forderung | B1 | Krav | prasība |
| J473130 | der Elefant | B1 | Elefant | zilonis |
| J187504 | twittern | B1 | At tweete | tvītot |
| J914603 | das Mountainbike | B1 | Mountainbike | kalnu velosipēds |
| J316111 | fair | B1 | Fair | godīgs |
| J445245 | zugänglich | B1 | Tilgængelig | pieejams |
| J549561 | die Umfrage | B1 | Undersøgelse | aptauja |
| J787445 | der Fachmann | B1 | Fagmand | speciālists |
| J582170 | der Ketschup | B1 | Ketchup | kečups |
| J661747 | der Kontinent | B1 | Kontinent • kontinents | kontinents |
| J845679 | die Recherche | B1 | Research | izpēte |
| J684668 | die Erholung | B1 | Rekreation | atpūta |
| J867980 | jeweils | B1 | Hver gang | katrreiz |
| J527796 | das Lexikon | B1 | Leksikon • enciklopēdija | enciklopēdija |
| J485315 | öfter | B1 | Oftere | biežāk |
| J339839 | der Wissenschaftler | B1 | Videnskabsmand | zinātnieks |
| J185594 | der Klick | B1 | Klik | klikšķis |
| J947021 | der Respekt | B1 | Respekt | cieņa |
| J249087 | der Akku | B1 | Batteri | akumulators |
| J990508 | korrigieren | B1 | At rette | labot |
| J792942 | gucken | B1 | At kigge | skatīties |
| J881552 | staubsaugen | B1 | Biologi | sūkt putekļus |
| J446191 | die Steckdose | B1 | Stikkontakt | kontaktligzda |
| J584499 | ausfallen | B1 | At blive aflyst | nenotikt |
| J220021 | das Smartphone | B1 | Smartphone | viedtālrunis |
| J101403 | die Mittelschule | B1 | Mellemskole | vidusskola |
| J181993 | die Vermietung | B1 | Udlejning | izīrēšana |
| J269620 | der Praktikant | B1 | Praktikant | praktikants |
| J674140 | das Kraftfahrzeug | B1 | Motorkøretøj | mehāniskais transportlīdzeklis |
| J160065 | fällig | B1 | Forfalden | maksājams |
| J864224 | der Hausmeister | B1 | Vicevært | apsaimniekotājs |
| J184367 | die Klassenarbeit | B1 | Prøve | kontroldarbs |
| J543674 | begrenzt | B1 | Begrænset | ierobežots |
| J785947 | ungewöhnlich | B1 | Usædvanlig | neparasts |
| J130927 | ausschließlich | B1 | Udelukkende | tikai |
| J441941 | unheimlich | B1 | Uhyggelig | baismīgs |
| J870179 | ausreichend | B1 | Tilstrækkelig | pietiekams |
| J630077 | der Spot | B1 | Reklamespot | reklāmas klips |
| J615140 | das Haustier | B1 | Kæledyr | mājdzīvnieks |
| J265360 | bloggen | B1 | At blogge | rakstīt blogu |
| J920974 | der Übersetzer | B1 | Oversætter | tulkotājs |
| J473351 | schick | B1 | Smart | elegants |
| J256353 | schminken | B1 | At sminke sig | grimēties |
| J645874 | die Technologie | B1 | Teknologi | tehnoloģija |
| J730381 | einschließlich | B1 | Inklusive | ieskaitot |
| J501466 | verliebt | B1 | Forelsket | iemīlējies |
| J814635 | die Fortbildung | B1 | Efteruddannelse | kvalifikācijas celšana |
| J463947 | der Killer | B1 | Morder | slepkava |
| J122102 | erkältet | B1 | Forkølet | saaukstējies |
| J605116 | betrunken | B1 | Fuld | piedzēries |
| J360279 | das Dessert | B1 | Dessert | deserts |
| J889087 | das Hilfsmittel | B1 | Hjælpemiddel | palīglīdzeklis |
| J333129 | Reform | B1 | Reform | reforma |
| J905371 | tanken | B1 | At tanke | uzpildīt degvielu |
| J468450 | abheben | B1 | At hæve | izņemt (naudu) |
| J367936 | das Tennis | B1 | Tennis | teniss |
| J724188 | operieren | B1 | At operere | operēt |
| J492337 | die Ausfahrt | B1 | Afkørsel | izbrauktuve |
| J173750 | der Anspruch | B1 | Krav | prasība |
| J800804 | vergnügt | B1 | Fornøjet | jautrs |
| J306774 | der Bundesrat | B1 | Forbundsråd | Bundesrāts |
| J900045 | beantragen | B1 | At ansøge om | pieprasīt |
| J761472 | die Distanz | B1 | Afstand | attālums |
| J809630 | der Migrant | B1 | Migrant | migrants |
| J404225 | die Rufnummer | B1 | Telefonnummer | tālruņa numurs |
| J146160 | die Bestätigung | B1 | Bekræftelse | apstiprinājums |
| J387562 | der Anrufbeantworter | B1 | Telefonsvarer | automātiskais atbildētājs |
| J250846 | der Kursleiter | B1 | Kursusleder | kursa vadītājs |
| J230371 | der Faktor | B1 | Faktor | faktors |
| J588818 | der Rabatt | B1 | Rabat | atlaide |
| J879544 | wiederholt | B1 | Gentagne gange | atkārtoti |
| J371940 | garantieren | B1 | At garantere | garantēt |
| J775508 | die Realität | B1 | Virkelighed | realitāte |
| J394755 | befriedigend | B1 | Tilfredsstillende | apmierinošs |
| J788782 | die Vollzeit | B1 | Fuld tid | pilna slodze |
| J932333 | installieren | B1 | At installere | instalēt |
| J138525 | die Rückmeldung | B1 | Tilbagemelding | atgriezeniskā saite |
| J255096 | reduzieren | B1 | At reducere | samazināt |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J639897 | verdorben | B2 | Fordærvet | sabojāts |
| J317954 | die Munition | B2 | Ammunition | munīcija |
| J582676 | das Quartier | B2 | Kvarter | mītne |
| J556302 | nachkommen | B2 | At komme efter | nākt pakaļ |
| J664450 | deaktivieren | B2 | At deaktivere | deaktivizēt |
| J267857 | die Option | B2 | Mulighed | iespēja |
| J939125 | der Psychiater | B2 | Psykiater | psihiatrs |
| J401072 | der Sensor | B2 | Sensor | sensors |
| J582740 | recherchieren | B2 | At researche | pētīt |
| J470027 | keinerlei | B2 | Ingen som helst | nekāds |
| J313732 | die Crew | B2 | Besætning | apkalpe |
| J614840 | der Anblick | B2 | Syn | skats |
| J460262 | schwedisch | B2 | Svensk | zviedru |
| J344001 | erstaunlich | B2 | Forbløffende | pārsteidzošs |
| J285208 | pinkeln | B2 | At tisse | čurāt |
| J381913 | ablaufen | B2 | At forløbe | noritēt |
| J214546 | der Standort | B2 | Placering | atrašanās vieta |
| J599446 | abgefahren | B2 | Skør • traks | traks (sarunvalodā) |
| J484733 | tragisch | B2 | Tragisk | traģisks |
| J397752 | das Biest | B2 | Bæst | zvērs |
| J775024 | das Dynamit | B2 | Dynamit | dinamīts |
| J135032 | herausfinden | B2 | At finde ud af | noskaidrot |
| J454007 | weglaufen | B2 | At løbe væk | aizbēgt |
| J693133 | nachsehen | B2 | At efterse | pārbaudīt |
| J644811 | der Admiral | B2 | Admiral | admirālis |
| J753596 | der Araber | B2 | Araber | arābs |
| J974956 | drauf | B2 | oppå | virsū |
| J565427 | ergehen | B2 | At gå | klāties |
| J644715 | der/das Safe | B2 | Pengeskab | seifs |
| J647757 | vergraben | B2 | grave ned | aprakt |
| J203613 | die Trompete | B2 | Trompet | trompete |
| J694220 | aktivieren | B2 | At aktivere | aktivizēt |
| J600475 | der Freak | B2 | Særling | dīvainis |
| J222880 | albern | B2 | Fjollet | muļķīgs |
| J867106 | der/das Tattoo | B2 | Tatovering | tetovējums |
| J182080 | der Samurai | B2 | Samurai | samurajs |
| J379757 | verbannen | B2 | At forvise | izraidīt |
| J492642 | zerrissen | B2 | Revet i stykker | saplēsts |
| J286165 | amerikanisch | B2 | Amerikansk | amerikāņu |
| J231845 | der Abgeordneter | B2 | Vidunderlig | deputāts |
| J233575 | der Anfall | B2 | Anfald • lēkme | lēkme |
| J283242 | kontaktieren | B2 | At kontakte | sazināties |
| J822770 | auffinden | B2 | At finde | atrast |
| J985779 | festnehmen | B2 | At anholde | aizturēt |
| J434984 | der Gewinner | B2 | Vinder | uzvarētājs |
| J614431 | die Depression | B2 | Depression | depresija |
| J458451 | letztendlich | B2 | I sidste ende | galu galā |
| J150090 | der Stopp | B2 | Stop | stop |
| J337160 | sicherlich | B2 | Sikkert | noteikti |
| J220164 | involvieren | B2 | At involvere | iesaistīt |
| J548341 | der Reiz | B2 | Tiltrækning | pievilcība |
| J178820 | wollen | B2 | At ville | gribēt |
| J870277 | der Klient | B2 | Klient | klients |
| J905923 | der Football | B2 | Amerikansk fodbold | amerikāņu futbols |
| J139871 | die Ressource | B2 | Ressource | resurss |
| J344898 | hinterlassen | B2 | At efterlade | atstāt |
| J454292 | vorbeischauen | B2 | At kigge forbi | ienākt ciemos |
| J306494 | der Senator | B2 | Senator | senators |
| J531828 | beeindrucken | B2 | At imponere | atstāt iespaidu |
| J306259 | das Gebiss | B2 | Tandsæt | zobi |
| J860209 | der Zwerg | B2 | Dværg | rūķis |
| J750819 | anheuern | B2 | At hyre | nolīgt |
| J706266 | erneut | B2 | Igen | atkal |
| J901568 | die Wirklichkeit | B2 | Virkelighed | īstenība |
| J166565 | flirten | B2 | At flirte | flirtēt |
| J799379 | der Orden | B2 | Orden | ordenis |
| J347275 | naiv | B2 | Naiv | naivs |
| J826589 | igitt | B2 | Føj | fui |
| J723972 | der Check | B2 | Tjek | pārbaude |
| J172616 | umbringen | B2 | At slå ihjel | nogalināt |
| J912527 | der Dolch | B2 | Dolk | duncis |
| J864114 | anonym | B2 | Anonym | anonīms |
| J928260 | kommunizieren | B2 | At kommunikere | sazināties |
| J312368 | betteln | B2 | At tigge | ubagot |
| J472781 | das Motto | B2 | Motto | devīze |
| J317406 | der Schwachsinn | B2 | Vrøvl | muļķības |
| J732917 | der Scherz | B2 | spøk | joks |
| J902448 | weiterhin | B2 | Fortsat | arī turpmāk |
| J750368 | die Villa | B2 | Villa | villa |
| J702566 | bluffen | B2 | At bluffe | blefot |
| J118323 | beim | B2 | Hos | pie (bei + dem) |
| J438248 | definieren | B2 | At definere | definēt |
| J437314 | rumlaufen | B2 | At gå rundt | staigāt apkārt |
| J754610 | rauslassen | B2 | At lukke ud | izlaist ārā |
| J947036 | kreischen | B2 | At skrige | spiegt |
| J974169 | profitieren | B2 | At profitere | gūt labumu |
| J300949 | die Korrektur | B2 | Rettelse | labojums |
| J186598 | aufsteigen | B2 | At stige op | pacelties |
| J246201 | durchsuchen | B2 | At gennemsøge | pārmeklēt |
| J712739 | die Mission | B2 | Mission | misija |
| J161243 | benennen | B2 | At benævne | nosaukt |
| J465921 | die Kombination | B2 | Kombination | kombinācija |
| J568508 | sehnen | B2 | At længes | ilgoties |
| J117696 | der Kardinal | B2 | Kardinal | kardināls |
| J316837 | der Baseball | B2 | Pirat | beisbols |
| J789545 | die Kompanie | B2 | Kompagni | rota |
| J290415 | ihretwegen | B2 | For hendes skyld | viņas dēļ |
| J401401 | der Whisky | B2 | Whisky | viskijs |
| J786006 | hierherkommen | B2 | At komme herhen | atnākt šurp |
| J146603 | rammen | B2 | At ramme | ietriekties |
| J794999 | spirituell | B2 | Åndelig | garīgs |
| J252065 | zur | B2 | Til | uz (zu + der) |
| J142383 | arabisch | B2 | Arabisk | arābu |
| J824923 | der Zwerg | B2 | Klient | rūķis |
| J202742 | der Krieger | B2 | Kriger | karotājs |
| J761053 | das Profil | B2 | Profil | profils |
| J377768 | der Hai | B2 | Haj | haizivs |
| J225009 | sacht | B2 | Sagte | viegli |
| J406272 | hinsetzen | B2 | At sætte sig | apsēsties |
| J815749 | womit | B2 | Hvormed | ar ko |
| J200748 | die Logik | B2 | Logik | loģika |
| J454775 | das Motiv | B2 | Motiv | motīvs |
| J208240 | mittlerweile | B2 | Efterhånden | pa to laiku |
| J374673 | engagieren | B2 | At hyre | angažēt |
| J948878 | elektronisch | B2 | Elektronisk | elektronisks |
| J452084 | der Teufel | B2 | Djævel | velns |
| J769099 | auftauchen | B2 | At dukke op | parādīties |
| J627648 | anderthalb | B2 | Halvanden | pusotra |
| J527172 | der Pfeil | B2 | Pil | bulta |
| J272873 | die Website | B2 | Hjemmeside | tīmekļa vietne |
| J568214 | weiterleben | B2 | At leve videre | dzīvot tālāk |
| J587511 | davonlaufen | B2 | At løbe sin vej | aizbēgt |
| J486230 | besoffen | B2 | Fuld | piedzēries |
| J904162 | der Knast | B2 | Fængsel | cietums |
| J934887 | entschieden | B2 | Bestemt | apņēmīgs |
| J352511 | der Tempel | B2 | Tempel | templis |
| J637242 | flehen | B2 | At bønfalde | lūgties |
| J949795 | hinrichten | B2 | avrätta | sodīt ar nāvi |
| J718009 | soweit | B2 | Så vidt | ciktāl |
| J892161 | der Karton | B2 | Papkasse | kartona kaste |
| J804176 | der Master | B2 | Kandidatgrad | maģistra grāds |
| J942123 | widerstehen | B2 | At modstå | pretoties |
| J999871 | der Charme | B2 | Charme | šarms |
| J185702 | eingreifen | B2 | At gribe ind | iejaukties |
| J769710 | davonkommen | B2 | At gøre færdig | izsprukt |
| J955257 | ungern | B2 | Nødigt | negribīgi |
| J733847 | herbringen | B2 | ta hit | atnest šurp |
| J902465 | einfangen | B2 | At indfange | noķert |
| J330556 | die Mutti | B2 | Mor | mammīte |
| J940416 | der Alkoholiker | B2 | Alkoholiker | alkoholiķis |
| J196868 | wegschicken | B2 | At sende væk | aizsūtīt prom |
| J637306 | der Highway | B2 | Motorvej | šoseja |
| J396163 | liebevoll | B2 | Kærlig | mīlošs |
| J197776 | anstarren | B2 | At stirre på | blenzt |
| J827877 | wovor | B2 | Hvad ... for | no kā |
| J566684 | hierbleiben | B2 | At blive her | palikt šeit |
| J186908 | anstatt | B2 | I stedet for | tā vietā |
| J343308 | irgendwer | B2 | Nogen | kāds |
| J252114 | derzeit | B2 | For tiden | pašlaik |
| J307975 | der Herzog | B2 | Hertug | hercogs |
| J926694 | der Kommunist | B2 | Kommunist | komunists |
| J636853 | der Japaner | B2 | Japaner | japānis |
| J205737 | wozu | B2 | Hvortil | kam |
| J989100 | identisch | B2 | Identisk | identisks |
| J334711 | der Helikopter | B2 | Helikopter | helikopters |
| J887015 | ausflippen | B2 | At flippe ud | zaudēt savaldību |
| J243033 | einbringen | B2 | At indbringe | ienest |
| J156662 | das Angesicht | B2 | Ansigt | seja |
| J944374 | neidisch | B2 | Misundelig | skaudīgs |
| J537545 | charmant | B2 | Charmerende | burvīgs |
| J914903 | die Ehrlichkeit | B2 | Ærlighed | godīgums |
| J643739 | der Teddy | B2 | Bamse | rotaļu lācītis |
| J491865 | die Melodie | B2 | Melodi | melodija |
| J592351 | der Besitz | B2 | Besiddelse | īpašums |
| J307301 | einmalig | B2 | Enestående | vienreizējs |
| J721169 | die Reichweite | B2 | Rækkevidde | sniedzamība |
| J623030 | der/das Radar | B2 | Radar | radars |
| J735640 | der Ranger | B2 | Skovbetjent | mežsargs |
| J890001 | selbe | B2 | Samme | tas pats |
| J592567 | der Vetter | B2 | Fætter | brālēns |
| J362304 | wiehern | B2 | At vrinske | zviegt |
| J807898 | mexikanisch | B2 | Mexicansk | meksikāņu |
| J752796 | die Unschuld | B2 | At tabe | nevainība |
| J948780 | die Dimension | B2 | Dimension | dimensija |
| J922820 | kassieren | B2 | At opkræve | iekasēt |
| J308914 | hierhin | B2 | Herhen | šurp |
| J997267 | die Kreatur | B2 | Skabning | radījums |
| J288329 | die Info | B2 | Info | informācija |
| J194446 | der Status | B2 | Status | statuss |
| J445587 | schmuggeln | B2 | At smugle | kontrabandēt |
| J343993 | biologisch | B2 | Biologisk | bioloģisks |
| J367953 | der Flieger | B2 | Fly | lidmašīna |
| J189901 | West | B2 | Vest | rietumi |
| J762826 | armselig | B2 | Ynkelig | nožēlojams |
| J566752 | pennen | B2 | At sove | gulēt (sarunvalodā) |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J179509 | abhauen | B2 | At stikke af | aizlaisties |
| J407225 | vorbeikommen | B2 | At kigge forbi | iegriezties |
| J388011 | die Heiligkeit | B2 | Hellighed | svētums |
| J718966 | die Substanz | B2 | Stof | viela |
| J639717 | das Mail | B2 | E-mail | e-pasts |
| J134861 | die Bande | B2 | Larm | banda |
| J598040 | wegwerfen | B2 | At smide væk | izmest |
| J146391 | die Zeremonie | B2 | Ceremoni | ceremonija |
| J466335 | britisch | B2 | Britisk | britu |
| J124521 | geheimnisvoll | B2 | Mystisk | noslēpumains |
| J227159 | egoistisch | B2 | Egoistisk | egoistisks |
| J743983 | genetisch | B2 | Genetisk | ģenētisks |
| J784584 | der Ermittler | B2 | Efterforsker | izmeklētājs |
| J998797 | der Pudel | B2 | Puddel | pūdelis |
| J357818 | spanisch | B2 | Spansk | spāņu |
| J501498 | ausrasten | B2 | At flippe ud | zaudēt savaldību |
| J308392 | die Suite | B2 | Suite | luksusnumurs |
| J316472 | logisch | B2 | Logisk | loģisks |
| J214773 | der Tiger | B2 | Tiger | tīģeris |
| J150530 | der Franzose | B2 | Franskmand | francūzis |
| J604927 | aufsuchen | B2 | At opsøge | apmeklēt |
| J682013 | pinkeln | B2 | kissa | čurāt |
| J126122 | nee | B2 | Næ | nē |
| J683790 | der Jet | B2 | Jetfly | reaktīvā lidmašīna |
| J393710 | weitermachen | B2 | At fortsætte | turpināt |
| J596920 | die Ranch | B2 | Ranch | rančo |
| J449497 | aufwecken | B2 | At vække | pamodināt |
| J248053 | die Patrouille | B2 | Patrulje | patruļa |
| J915110 | besorgt | B2 | Bekymret | norūpējies |
| J733247 | anfahren | B2 | At påkøre | uzbraukt |
| J899001 | einzigartig | B2 | Enestående | unikāls |
| J900189 | der Amerikaner | B2 | Amerikaner | amerikānis |
| J951378 | der Impuls | B2 | Impuls | impulss |
| J853260 | das Anzeichen | B2 | Tegn | pazīme |
| J697487 | bunkern | B2 | At hamstre | uzkrāt |
| J470503 | der Leutnant | B2 | Løjtnant | leitnants |
| J461242 | der Kommandant | B2 | Kommandant | komandieris |
| J510225 | voreilig | B2 | Forhastet | pārsteidzīgs |
| J426411 | krachen | B2 | At brage | brīkšķēt |
| J586392 | das Zeug | B2 | Ting | lietas |
| J358646 | der Zauberer | B2 | Troldmand | burvis |
| J966243 | durchziehen | B2 | At gennemføre | novest līdz galam |
| J103520 | bewirken | B2 | At bevirke | panākt |
| J312282 | der Sultan | B2 | Sultan | sultāns |
| J952547 | der Chauffeur | B2 | sjåfør | šoferis |
| J253257 | vergeben | B2 | At tilgive | piedot |
| J858867 | der Produzent | B2 | Producent | producents |
| J818479 | stundenlang | B2 | I timevis | stundām ilgi |
| J546592 | das Kokain | B2 | Kokain | kokaīns |
| J295242 | talentiert | B2 | Talentfuld | talantīgs |
| J444119 | das Klo | B2 | Toilet | tualete |
| J404667 | verleihen | B2 | At udlåne | aizdot |
| J578525 | die Zauberei | B2 | Trolddom | burvestība |
| J165246 | das Experiment | B2 | Eksperiment | eksperiments |
| J648487 | der Knall | B2 | Brag | blīkšķis |
| J124753 | umlegen | B2 | At flytte | nolikt (citādi) |
| J989098 | komplex | B2 | Kompleks | komplekss |
| J512878 | die Kutsche | B2 | Karet | kariete |
| J237039 | spendieren | B2 | At give | izmaksāt |
| J626080 | der Diamant | B2 | Diamant | dimants |
| J568693 | der Krach | B2 | Larm | troksnis |
| J179521 | unterliegen | B2 | At tabe | zaudēt |
| J426506 | der Prophet | B2 | Profet | pravietis |
| J511931 | unfassbar | B2 | Ufattelig | neaptverams |
| J426065 | plagen | B2 | At plage | mocīt |
| J658349 | der Chinese | B2 | Kineser | ķīnietis |
| J147228 | heulen | B2 | At tude | raudāt |
| J741892 | der Fang | B2 | Fangst | loms |
| J416167 | das Halloween | B2 | Halloween | Helovīns |
| J803925 | irgendjemand | B2 | Nogen | kāds |
| J795559 | verwunden | B2 | At såre | ievainot |
| J620630 | reichlich | B2 | Rigelig | bagātīgs |
| J811307 | griechisch | B2 | Græsk | grieķu |
| J855008 | der Junior | B2 | Junior | juniors |
| J875801 | die Galaxie | B2 | Galakse | galaktika |
| J841628 | wundervoll | B2 | Vidunderlig | brīnišķīgs |
| J836727 | weitergeben | B2 | At give videre | nodot tālāk |
| J467849 | davonkommen | B2 | At slippe | izsprukt |
| J883752 | zusammenhalten | B2 | At holde sammen | turēties kopā |
| J791129 | irgend | B2 | Nogen | kaut |
| J185619 | anschreien | B2 | At råbe ad | uzkliegt |
| J181514 | ausfindig | B2 | At opspore | atrodams (ausfindig machen) |
| J849074 | die Wanze | B2 | Væggelus | blakts |
| J386772 | hingehen | B2 | At gå derhen | aiziet turp |
| J530599 | der Knast | B2 | Fængsel • cietums | cietums |
| J178906 | der Hit | B2 | Hit | hits |
| J196784 | das Schwert | B2 | Sværd | zobens |
| J563533 | das Motel | B2 | Motel | motelis |
| J783388 | die Episode | B2 | Episode | sērija |
| J280323 | die Vision | B2 | Vision | vīzija |
| J709933 | die Klippe | B2 | Klippe | klints |
| J465707 | abwischen | B2 | At tørre af | noslaucīt |
| J551884 | sexuell | B2 | Seksuel | seksuāls |
| J553122 | die Invasion | B2 | Invasion | iebrukums |
| J429950 | hinrichten | B2 | At henrette | sodīt ar nāvi |
| J393540 | das Pony | B2 | E-mail | ponijs |
| J109371 | die Frequenz | B2 | Frekvens | frekvence |
| J812211 | loslegen | B2 | At gå i gang | ķerties klāt |
| J407705 | das Casino | B2 | Kasino | kazino |
| J193632 | der Applaus | B2 | Bifald | aplausi |
| J220958 | nervig | B2 | Irriterende | kaitinošs |
| J121052 | drauf | B2 | Ovenpå | virsū |
| J457686 | der Henker | B2 | Bøddel | bende |
| J289293 | naiv | B2 | Naiv • naivs | naivs |
| J940648 | der Boss | B2 | Chef | boss |
| J334966 | die Auszeit | B2 | Pause | pārtraukums |
| J312146 | dreckig | B2 | Beskidt | netīrs |
| J661971 | vereinen | B2 | At forene | apvienot |
| J375620 | magisch | B2 | Magisk | maģisks |
| J264231 | der Bock | B2 | Buk | āzis |
| J309212 | einbauen | B2 | At indbygge | iebūvēt |
| J988331 | hiermit | B2 | Hermed | ar šo |
| J740850 | die Schenke | B2 | Kro | krogs |
| J981165 | der Wal | B2 | Hval | valis |
| J359812 | verflucht | B2 | Forbandet | nolādēts |
| J886050 | massiv | B2 | Massiv | masīvs |
| J224080 | die Legende | B2 | Legende | leģenda |
| J805510 | der Priester | B2 | At benævne | priesteris |
| J747300 | der Inspektor | B2 | Inspektør | inspektors |
| J466842 | mies | B2 | Elendig | slikts |
| J250860 | das Meeting | B2 | Møde | sanāksme |
| J333788 | der Coach | B2 | Træner | treneris |
| J543757 | der Fluch | B2 | Forbandelse | lāsts |
| J186625 | wiederkommen | B2 | At komme igen | atnākt atpakaļ |
| J901144 | verhungern | B2 | At sulte ihjel | nomirt badā |
| J600399 | die Bestie | B2 | Bæst | zvērs |
| J600566 | der Komplize | B2 | Medskyldig | līdzdalībnieks |
| J819410 | beeindruckend | B2 | Imponerende | iespaidīgs |
| J709296 | der Tumor | B2 | Tumor | audzējs |
| J883726 | der Bandit | B2 | Bandit | bandīts |
| J494862 | das Attentat | B2 | Attentat | atentāts |
| J274284 | vorgehen | B2 | At gå frem | rīkoties |
| J745941 | die Wirklichkeit | B2 | Virkelighed • īstenība | īstenība |
| J565044 | vorgeben | B2 | At foregive | izlikties |
| J363579 | die Mutti | B2 | Grib | mammīte |
| J347159 | wegtreten | B2 | At træde af | atkāpties |
| J106494 | woanders | B2 | Et andet sted | kaut kur citur |
| J479348 | beim | B2 | Bæst | pie (bei + dem) |
| J489328 | irgendetwas | B2 | Et eller andet | kaut kas |
| J122703 | wund | B2 | Øm | ievainots |
| J805498 | betreten | B2 | At betræde | ieiet |
| J548408 | entfernt | B2 | Fjern | attāls |
| J170052 | der Zugriff | B2 | Adgang | piekļuve |
| J821580 | der Flecken | B2 | Plet | traips |
| J998876 | der Jeep | B2 | Jeep | džips |
| J968874 | hinweg | B2 | Hen over | pāri |
| J114975 | der Yankee | B2 | Yankee | jenkijs |
| J293009 | der/das Dschungel | B2 | Jungle | džungļi |
| J478884 | heikel | B2 | Kilden | delikāts |
| J108871 | der Gestank | B2 | Stank | smirdoņa |
| J426361 | der Ritter | B2 | Ridder | bruņinieks |
| J377276 | bewusstlos | B2 | Bevidstløs | bezsamaņā |
| J953407 | entspannen | B2 | At slappe af | atslābināties |
| J149547 | infizieren | B2 | At smitte | inficēt |
| J581069 | die Trompete | B2 | Pund | trompete |
| J241601 | der Italiener | B2 | Italiener | itālis |
| J576294 | die Emotion | B2 | Følelse | emocija |
| J478712 | anvertrauen | B2 | At betro | uzticēt |
| J612496 | taugen | B2 | At duge | derēt |
| J386207 | ducken | B2 | dukke seg | pieliekties |
| J380322 | der General | B2 | General | ģenerālis |
| J888279 | keineswegs | B2 | Ingenlunde | nekādā ziņā |
| J265418 | winzig | B2 | Bitte lille | sīks |
| J399344 | schnallen | B2 | At fatte | saprast (sarunvalodā) |
| J492798 | riskant | B2 | Risikabel | riskants |
| J301222 | woraus | B2 | Hvoraf | no kā |
| J264152 | der Angreifer | B2 | Angriber | uzbrucējs |
| J490449 | der Priester | B2 | Præst | priesteris |
| J719714 | technisch | B2 | Teknisk | tehnisks |
| J180470 | die Suche | B2 | Søgning | meklēšana |
| J338289 | antreten | B2 | At tiltræde | stāties (amatā) |
| J554888 | der Baseball | B2 | Baseball | beisbols |
| J172209 | die Zivilisation | B2 | Civilisation | civilizācija |
| J634266 | ausdenken | B2 | At finde på | izdomāt |
| J987372 | freigeben | B2 | At frigive | atbrīvot |
| J280943 | das Echo | B2 | Ekko | atbalss |
| J770331 | erstatten | B2 | At refundere | atlīdzināt |
| J579681 | wimmern | B2 | At klynke | vaidēt |
| J982408 | die Meile | B2 | Mil | jūdze |
| J203571 | der Abdruck | B2 | Aftryk | nospiedums |
| J865053 | der Kram | B2 | Skrammel | krāmi |
| J938465 | der Graf | B2 | Greve | grāfs |
| J904682 | der Trank | B2 | Drik | dzēriens |
| J279522 | basieren | B2 | At basere sig | balstīties |
| J625026 | der/das Level | B2 | Niveau | līmenis |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J576815 | jedermann | B2 | Enhver | ikviens |
| J919076 | der Jude | B2 | Jøde | ebrejs |
| J210886 | die Ewigkeit | B2 | Evighed | mūžība |
| J315097 | das Set | B2 | Sæt | komplekts |
| J745994 | beschneiden | B2 | At beskære | apgriezt |
| J909920 | simpel | B2 | Simpel | vienkāršs |
| J645169 | das Ego | B2 | Ego | ego |
| J732082 | offensichtlich | B2 | Åbenbart | acīmredzami |
| J203286 | der Engel | B2 | Engel | eņģelis |
| J962291 | wobei | B2 | Hvorved | pie kam |
| J384100 | beinhalten | B2 | At indeholde | ietvert |
| J416126 | piepen | B2 | At bippe | pīkstēt |
| J777859 | die Lektion | B2 | Lektion | mācība |
| J865678 | die Funktion | B2 | Funktion | funkcija |
| J394210 | absehen | B2 | At forudse | paredzēt |
| J427236 | hochgehen | B2 | At eksplodere | uzsprāgt |
| J363180 | verdecken | B2 | At skjule | aizsegt |
| J852701 | verstorben | B2 | Afdød | miris |
| J437682 | der Bischof | B2 | Biskop | bīskaps |
| J955933 | entgehen | B2 | At undslippe | izvairīties |
| J243024 | runter | B2 | Ned | lejā |
| J916044 | aufsetzen | B2 | At tage på | uzlikt |
| J994001 | quasi | B2 | Så godt som | tā teikt |
| J723118 | das Dinner | B2 | Middag | vakariņas |
| J730683 | die Fee | B2 | Fe | feja |
| J632074 | hierbei | B2 | Herved | pie tam |
| J474102 | psychologisch | B2 | Psykologisk | psiholoģisks |
| J392837 | heimkommen | B2 | At komme hjem | pārnākt mājās |
| J182155 | der Herzinfarkt | B2 | hjerteinfarkt | infarkts |
| J739008 | die Mama | B2 | Mor | mamma |
| J963987 | dramatisch | B2 | Dramatisk | dramatisks |
| J816107 | reinziehen | B2 | At trække ind | ievilkt |
| J638397 | der Assistent | B2 | Assistent | asistents |
| J867136 | der Schuft | B2 | Skurk | nelietis |
| J862419 | aua | B2 | Av | ai |
| J866760 | der Araber | B2 | Idiot | arābs |
| J797552 | die Staffel | B2 | Sæson | sezona (seriāla) |
| J606536 | segnen | B2 | At velsigne | svētīt |
| J479194 | ausstehen | B2 | At udstå | ciest |
| J547836 | sicherstellen | B2 | At sikre | nodrošināt |
| J345487 | weltweit | B2 | Verdensomspændende | pasaulē |
| J849230 | ausliefern | B2 | At udlevere | izdot |
| J868429 | der Ausbruch | B2 | Flugt | izlaušanās |
| J492831 | lutschen | B2 | At sutte | sūkāt |
| J944332 | englisch | B2 | Engelsk | angļu |
| J560196 | das Outfit | B2 | Påklædning | tērps |
| J746870 | definitiv | B2 | Definitivt | noteikti |
| J748254 | verschaffen | B2 | At skaffe | sagādāt |
| J211549 | technisch | B2 | Øm | tehnisks |
| J296202 | der Anhang | B2 | Vedhæftet fil | pielikums |
| J642337 | lesbisch | B2 | Lesbisk | lesbisks |
| J492438 | worauf | B2 | Hvorpå | uz ko |
| J431349 | die Wende | B2 | Vending | pagrieziens |
| J616641 | hinsehen | B2 | At se efter | paskatīties |
| J939989 | rausgehen | B2 | At gå ud | iziet ārā |
| J514326 | losgehen | B2 | At begynde | sākties |
| J112783 | die Einsamkeit | B2 | Ensomhed | vientulība |
| J443952 | sichergehen | B2 | At sikre sig | pārliecināties |
| J741008 | quietschen | B2 | At knirke | čīkstēt |
| J169103 | durchgeknallt | B2 | Skør | sajucis |
| J608250 | das Budget | B2 | Budget | budžets |
| J460729 | der Diener | B2 | tjänare | kalps |
| J292224 | die Medaille | B2 | Medalje | medaļa |
| J695868 | aufteilen | B2 | At fordele | sadalīt |
| J993270 | ausrauben | B2 | At røve | aplaupīt |
| J527827 | der Liebhaber | B2 | Elsker | mīlētājs |
| J897029 | der Tower | B2 | Kontroltårn | vadības tornis |
| J317054 | die Geisel | B2 | Gidsel | ķīlnieks |
| J494674 | hurra | B2 | Hurra | urā |
| J946005 | der Wahnsinn | B2 | Vanvid | neprāts |
| J990475 | hinfahren | B2 | At køre derhen | aizbraukt turp |
| J798304 | die Zigarre | B2 | Cigar | cigārs |
| J943414 | die Chemikalie | B2 | Kemikalie | ķīmiska viela |
| J729242 | das Geschrei | B2 | Italiensk | kliegšana |
| J260213 | der Zentimeter | B2 | Centimeter | centimetrs |
| J893705 | medizinisch | B2 | Medicinsk | medicīnisks |
| J440843 | der Marsch | B2 | March | maršs |
| J389942 | wiedergutmachen | B2 | At gøre godt igen | izlabot |
| J823027 | aufbewahren | B2 | At opbevare | glabāt |
| J765559 | die Abreise | B2 | Afrejse | aizbraukšana |
| J361188 | die Division | B2 | Division | divīzija |
| J241303 | die Nachbarschaft | B2 | Nabolag | apkaime |
| J466764 | der Bursche | B2 | Knægt | puisis |
| J385811 | heutzutage | B2 | Nu om dage | mūsdienās |
| J117870 | klappern | B2 | At klapre | klabēt |
| J224511 | fies | B2 | Led | nejauks |
| J124938 | das Medium | B2 | Medie | medijs |
| J107311 | der Scherz | B2 | Spøg | joks |
| J673566 | schnattern | B2 | At snakke løs | pļāpāt |
| J607816 | scannen | B2 | At scanne | skenēt |
| J315137 | das Pfund | B2 | Pund | mārciņa |
| J156382 | reinlassen | B2 | At lukke ind | ielaist |
| J577211 | wegnehmen | B2 | At tage væk | atņemt |
| J347402 | anspannen | B2 | At spænde | sasprindzināt |
| J908679 | das Privileg | B2 | Privilegium | privilēģija |
| J165408 | erschaffen | B2 | At skabe | radīt |
| J253290 | klarmachen | B2 | At gøre klart | izskaidrot |
| J459431 | der Herzinfarkt | B2 | Hjerteanfald | infarkts |
| J475689 | der Abgeordneter | B2 | Parlamentsmedlem | deputāts |
| J784375 | die Halluzination | B2 | Hallucination | halucinācija |
| J969399 | zuliebe | B2 | For ... skyld | kāda labad |
| J242923 | das Kompliment | B2 | Kompliment | kompliments |
| J164555 | die Zelle | B2 | Celle | kamera |
| J719670 | der Nachtisch | B2 | Dessert | deserts |
| J700995 | bemerkenswert | B2 | Bemærkelsesværdig | ievērojams |
| J310516 | ernennen | B2 | At udnævne | iecelt |
| J435536 | das Finale | B2 | Finale | fināls |
| J783282 | fesseln | B2 | At binde | sasiet |
| J320511 | zerbrechen | B2 | At gå i stykker | saplīst |
| J933213 | der Rebell | B2 | Oprører | dumpinieks |
| J181773 | wiedererkennen | B2 | At genkende | atpazīt |
| J247588 | die Uhrzeit | B2 | Klokkeslæt | pulksteņa laiks |
| J338226 | zueinander | B2 | Til hinanden | vienam pret otru |
| J354632 | der Brite | B2 | Brite | brits |
| J559971 | die Perle | B2 | Perle | pērle |
| J439057 | das Wrack | B2 | Vrag | vraks |
| J119280 | hiervon | B2 | Heraf | no šī |
| J784857 | ausreden | B2 | At tale ud | izrunāties |
| J284292 | rummachen | B2 | At kysse | skūpstīties |
| J826491 | woran | B2 | Hvorpå | pie kā |
| J546017 | durchstehen | B2 | At klare | izturēt |
| J257908 | das Turnier | B2 | Turnering | turnīrs |
| J757772 | aufbauen | B2 | At opbygge | uzbūvēt |
| J398327 | die Story | B2 | Historie | stāsts |
| J449568 | das Anwesen | B2 | Ejendom | muiža |
| J471022 | erstmal | B2 | Først | vispirms |
| J465034 | ungern | B2 | Nødigt • negribīgi | negribīgi |
| J753919 | aufgrund | B2 | På grund af | sakarā ar |
| J261592 | der Berliner | B2 | Berliner | berlīnietis |
| J277327 | weggehen | B2 | At gå væk | aiziet |
| J360235 | die Autopsie | B2 | Obduktion | autopsija |
| J467268 | klauen | B2 | At stjæle | zagt |
| J603451 | der Abzug | B2 | Fradrag | atvilkšana |
| J228061 | die Phase | B2 | Fase | fāze |
| J141589 | das Komitee | B2 | Komité | komiteja |
| J834392 | pusten | B2 | At puste | pūst |
| J716382 | verschonen | B2 | At skåne | saudzēt |
| J582378 | pervers | B2 | Pervers | perverss |
| J748995 | das Pony | B2 | Pony | ponijs |
| J555742 | der Kater | B2 | Hankat | runcis |
| J407042 | eigenartig | B2 | Ejendommelig | savāds |
| J799005 | ahnen | B2 | At ane | nojaust |
| J233480 | die Parade | B2 | Parade | parāde |
| J545309 | der Pool | B2 | Pool | baseins |
| J757156 | adoptieren | B2 | At adoptere | adoptēt |
| J279442 | ausnutzen | B2 | At udnytte | izmantot |
| J837533 | der Cowboy | B2 | Cowboy | kovbojs |
| J176560 | hinlegen | B2 | At lægge | nolikt |
| J918254 | ohnehin | B2 | Alligevel | tā kā tā |
| J993228 | bedauerlich | B2 | Beklagelig | nožēlojams |
| J878491 | das Argument | B2 | Argument | arguments |
| J717847 | infrage | B2 | På tale | apšaubāms |
| J968107 | der Mandant | B2 | Klient | klients (advokāta) |
| J856633 | der Knecht | B2 | Karl | kalps |
| J935783 | das Ross | B2 | Ganger | zirgs |
| J814214 | die Prinzessin | B2 | Prinsesse | princese |
| J327611 | schnappen | B2 | At snuppe | sagrābt |
| J203711 | wegkommen | B2 | komme seg bort | tikt prom |
| J333952 | wovon | B2 | Hvoraf | no kā |
| J365468 | die Mission | B2 | Mission • misija | misija |
| J540410 | rauskommen | B2 | At komme ud | iznākt ārā |
| J851076 | die Formel | B2 | Formel | formula |
| J617736 | die Pasta | B2 | Pasta | pasta (makaroni) |
| J657256 | der Wolf | B2 | Ulv | vilks |
| J805888 | das Exemplar | B2 | Eksemplar | eksemplārs |
| J746424 | irisch | B2 | Irsk | īru |
| J107857 | moralisch | B2 | Moralsk | morāls |
| J502402 | flippen | B2 | At slå plat og krone | uzsist (monētu) |
| J468427 | der Spinner | B2 | Tosse | trakulis |
| J316134 | vergraben | B2 | At begrave | aprakt |
| J383280 | besagen | B2 | At betyde | nozīmēt |
| J638930 | krass | B2 | Vild | krass |
| J771690 | stellvertretend | B2 | Stedfortrædende | vietnieka |
| J195983 | rauskriegen | B2 | At finde ud af | izdibināt |
| J512266 | ansonsten | B2 | Ellers | citādi |
| J611776 | hopp | B2 | Hop | hop |
| J605397 | der Dollar | B2 | Dollar | dolārs |
| J305550 | die Wurzel | B2 | Rod | sakne |
| J213481 | der Zwang | B2 | Tvang | piespiešana |
| J272065 | involvieren | B2 | involvera | iesaistīt |
| J636340 | die Statue | B2 | Statue | statuja |
| J644661 | ruinieren | B2 | At ruinere | sabojāt |
| J112475 | das Biest | B2 | beist | zvērs |
| J768350 | der Revolver | B2 | Revolver | revolveris |
| J386642 | die Mafia | B2 | Mafia | mafija |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J619323 | wehren | B2 | At forsvare sig | aizstāvēties |
| J884826 | die Enge | B2 | Snæverhed | šaurība |
| J813898 | nirgendwohin | B2 | Ingen steder | nekur |
| J441136 | der Farmer | B2 | Landmand | fermeris |
| J984803 | der Herrgott | B2 | Vorherre | Dievs Kungs |
| J692411 | enorm | B2 | Enorm | milzīgs |
| J112662 | der Feigling | B2 | Kujon | gļēvulis |
| J747503 | mitbekommen | B2 | At opfatte | uztvert |
| J903806 | der Champion | B2 | Mester | čempions |
| J853418 | hinkriegen | B2 | At klare | padarīt |
| J259722 | wonach | B2 | Hvorefter | pēc kā |
| J932723 | der Terrorist | B2 | Terrorist | terorists |
| J863412 | japanisch | B2 | Japansk | japāņu |
| J358298 | reinkommen | B2 | At komme ind | ienākt |
| J678340 | der Abschaum | B2 | Afskum | padibenes |
| J230690 | weswegen | B2 | Hvorfor | kāpēc |
| J549755 | der Gouverneur | B2 | Guvernør | gubernators |
| J903314 | der Thron | B2 | Trone | tronis |
| J204451 | der Deal | B2 | Aftale | darījums |
| J574401 | der Aufstand | B2 | Opstand | sacelšanās |
| J171620 | zukommen | B2 | At komme hen imod | tuvoties |
| J807349 | schubsen | B2 | At skubbe | pagrūst |
| J297541 | bedrohlich | B2 | Truende | draudīgs |
| J774409 | ticken | B2 | At tikke | tikšķēt |
| J647840 | eklig | B2 | Ulækker | pretīgs |
| J294476 | der Trip | B2 | Tur | brauciens |
| J683433 | vorfahren | B2 | At køre frem | piebraukt |
| J875598 | die Kommode | B2 | Kommode | kumode |
| J972101 | schwindlig | B2 | Svimmel | reibonīgs |
| J985827 | der Kaiser | B2 | Kejser | ķeizars |
| J937019 | der Look | B2 | Look | izskats |
| J370472 | der Anfall | B2 | Anfald | lēkme |
| J488187 | die Pest | B2 | Pest | mēris |
| J455389 | nochmal | B2 | Igen | vēlreiz |
| J660604 | hinkommen | B2 | At nå frem | nokļūt |
| J989061 | immerhin | B2 | Trods alt | tomēr |
| J537142 | auffliegen | B2 | At blive afsløret | tikt atklātam |
| J697034 | die Version | B2 | Version | versija |
| J499001 | das Schicksal | B2 | Skæbne | liktenis |
| J123367 | die Folter | B2 | Tortur | spīdzināšana |
| J579236 | quitt | B2 | Kvit | kvit |
| J457749 | der Chauffeur | B2 | Chauffør | šoferis |
| J219549 | die Magd | B2 | Pige | kalpone |
| J955473 | die Heirat | B2 | Giftermål | laulības |
| J144838 | der Single | B2 | Single | neprecēts cilvēks |
| J653583 | der Wurm | B2 | Orm | tārps |
| J573491 | die Karre | B2 | Skrammelkasse | vecs auto |
| J522331 | ausprobieren | B2 | At afprøve | izmēģināt |
| J328358 | angucken | B2 | At kigge på | apskatīt |
| J300018 | die Schublade | B2 | Skuffe | atvilktne |
| J183348 | erstechen | B2 | At stikke ihjel | nodurt |
| J319580 | wegkommen | B2 | At komme væk | tikt prom |
| J882472 | der Eindringling | B2 | Ubuden gæst | iebrucējs |
| J184112 | zart | B2 | Øm | maigs |
| J169957 | widerfahren | B2 | At overgå | notikt (ar kādu) |
| J715040 | ausrechnen | B2 | At udregne | aprēķināt |
| J512288 | die Perspektive | B2 | Perspektiv | perspektīva |
| J215245 | leidenschaftlich | B2 | Lidenskabelig | kaislīgs |
| J400222 | wiederhaben | B2 | At få tilbage | dabūt atpakaļ |
| J983195 | kooperieren | B2 | At samarbejde | sadarboties |
| J105770 | mitfahren | B2 | At køre med | braukt līdzi |
| J367415 | der Hintern | B2 | Bagdel | dibens |
| J134836 | himmlisch | B2 | Himmelsk | debešķīgs |
| J805544 | der Transporter | B2 | Varevogn | furgons |
| J106287 | futtern | B2 | At guffe | ēst (sarunvalodā) |
| J456813 | vertreiben | B2 | At fordrive | padzīt |
| J620667 | dahinter | B2 | Bagved | aiz tā |
| J457480 | bestens | B2 | Bedst muligt | vislabāk |
| J254718 | zurecht | B2 | Med rette | pareizi |
| J818973 | fertigmachen | B2 | At gøre færdig | pabeigt |
| J320442 | vorsprechen | B2 | At gå til audition | noklausīties (aktierim) |
| J331788 | der Generator | B2 | Generator | ģenerators |
| J685793 | zusammenarbeiten | B2 | At samarbejde | sadarboties |
| J171658 | doof | B2 | Dum | stulbs |
| J144113 | die Flagge | B2 | Flag | karogs |
| J503683 | die Konzentration | B2 | Koncentration | koncentrēšanās |
| J124692 | zusammenbrechen | B2 | At bryde sammen | sabrukt |
| J929510 | schiefgehen | B2 | At gå galt | neizdoties |
| J868367 | aufwachsen | B2 | At vokse op | uzaugt |
| J380015 | benommen | B2 | Omtåget | apdullis |
| J478152 | die Allianz | B2 | Alliance | alianse |
| J184821 | runterkommen | B2 | At komme ned | nokāpt lejā |
| J350857 | die Sicht | B2 | Sigt | redzamība |
| J358280 | registrieren | B2 | At registrere | reģistrēt |
| J568348 | der Sumpf | B2 | Sump | purvs |
| J780324 | evakuieren | B2 | At evakuere | evakuēt |
| J177069 | das Visier | B2 | Sigte | tēmeklis |
| J744135 | der Schwachkopf | B2 | Idiot | muļķis |
| J841719 | dran | B2 | På | klāt |
| J685412 | der/das Kilo | B2 | Kilo | kilograms |
| J297068 | beeindruckt | B2 | Imponeret | iespaidots |
| J877697 | gigantisch | B2 | Gigantisk | gigantisks |
| J707611 | programmieren | B2 | At programmere | programmēt |
| J493991 | beichten | B2 | At skrifte | izsūdzēt grēkus |
| J846512 | der Zaun | B2 | Hegn | žogs |
| J215382 | der Drink | B2 | Drink | dzēriens |
| J556432 | hegen | B2 | At nære | lolot |
| J265526 | staatlich | B2 | Statslig | valsts |
| J140034 | inspirieren | B2 | At inspirere | iedvesmot |
| J494307 | der Altar | B2 | Alter | altāris |
| J345249 | zuschlagen | B2 | At slå til | iesist |
| J281498 | durchdrehen | B2 | At flippe ud | zaudēt savaldību |
| J109783 | der Zauber | B2 | Trylleri | burvība |
| J842116 | katholisch | B2 | Katolsk | katolisks |
| J396408 | antun | B2 | At gøre mod | nodarīt |
| J466528 | der Check | B2 | Ranch | pārbaude |
| J233598 | die Unschuld | B2 | Uskyld | nevainība |
| J904503 | vorerst | B2 | Indtil videre | pagaidām |
| J481612 | verfehlen | B2 | At ramme ved siden af | netrāpīt |
| J214048 | der/das Alien | B2 | Rumvæsen | citplanētietis |
| J348151 | der Therapeut | B2 | Terapeut | terapeits |
| J233194 | der Baron | B2 | Baron | barons |
| J139344 | der Teenager | B2 | Teenager | pusaudzis |
| J106151 | der Pirat | B2 | Pirat | pirāts |
| J792412 | der Zivilist | B2 | Civilist | civiliedzīvotājs |
| J240964 | verfluchen | B2 | At forbande | nolādēt |
| J567437 | der Mythos | B2 | Myte | mīts |
| J362594 | diesmal | B2 | Denne gang | šoreiz |
| J672217 | der Clown | B2 | Klovn | klauns |
| J241945 | ducken | B2 | At dukke sig | pieliekties |
| J186864 | der Verlass | B2 | Pålidelighed | paļaušanās |
| J139942 | der Astronaut | B2 | Astronaut | astronauts |
| J382489 | die Witwe | B2 | Enke | atraitne |
| J745967 | ausbrechen | B2 | At bryde ud | izbēgt |
| J362188 | dastehen | B2 | At stå der | stāvēt |
| J239978 | der Albtraum | B2 | Mareridt | murgs |
| J115235 | der Premierminister | B2 | Premierminister | premjerministrs |
| J236115 | zufolge | B2 | Ifølge | saskaņā ar |
| J105188 | die Strategie | B2 | Strategi | stratēģija |
| J616708 | die Bande | B2 | Bande | banda |
| J138342 | der Sektor | B2 | Sektor | sektors |
| J214917 | chinesisch | B2 | Kinesisk | ķīniešu |
| J678710 | ausleihen | B2 | At låne | aizņemties |
| J880170 | sacht | B2 | At gå i gang | viegli |
| J274085 | der Prinz | B2 | Prins | princis |
| J174805 | der/das Shuttle | B2 | Shuttle | maršruta transports |
| J472211 | untergehen | B2 | At synke | nogrimt |
| J867970 | psychisch | B2 | Psykisk | psihisks |
| J739108 | hinbringen | B2 | At bringe hen | aiznest |
| J762941 | der Segen | B2 | Velsignelse | svētība |
| J544735 | rausholen | B2 | At få ud | izvilkt ārā |
| J892982 | der Euro | B2 | Euro | eiro |
| J992500 | bereithalten | B2 | At holde klar | turēt gatavībā |
| J741446 | das Archiv | B2 | Arkiv | arhīvs |
| J621138 | stattdessen | B2 | I stedet | tā vietā |
| J255799 | vormachen | B2 | At vise | parādīt priekšā |
| J492262 | der Diener | B2 | Tjener | kalps |
| J910188 | vornehm | B2 | Fornem | cēls |
| J840831 | der Knabe | B2 | Dreng | zēns |
| J110211 | zehn | B2 | Ti | desmit |
| J879577 | weitergehen | B2 | At gå videre | iet tālāk |
| J473582 | die Sirene | B2 | Sirene | sirēna |
| J394904 | auflegen | B2 | At lægge på | nolikt klausuli |
| J110221 | antik | B2 | Antik | antīks |
| J364616 | der Geier | B2 | Grib | grifs |
| J582456 | der Butler | B2 | Butler | sulainis |
| J569574 | christlich | B2 | Kristen | kristīgs |
| J712298 | vorwerfen | B2 | At bebrejde | pārmest |
| J857191 | der Psychopath | B2 | Psykopat | psihopāts |
| J793431 | anfassen | B2 | At røre ved | pieskarties |
| J464260 | die Suche | B2 | Søgning • meklēšana | meklēšana |
| J359326 | mitspielen | B2 | At spille med | spēlēt līdzi |
| J980612 | die Wut | B2 | Raseri | niknums |
| J466136 | bewaffnen | B2 | At bevæbne | apbruņot |
| J406077 | russisch | B2 | Russisk | krievu |
| J638442 | italienisch | B2 | Italiensk | itāļu |
| J859892 | loswerden | B2 | At blive af med | tikt vaļā |
| J403824 | das Tagebuch | B2 | Dagbog | dienasgrāmata |
| J100144 | primitiv | B2 | Primitiv | primitīvs |
| J365562 | das Universum | B2 | Univers | Visums |
| J952610 | herbringen | B2 | At bringe herhen | atnest šurp |
| J671892 | herumlaufen | B2 | At løbe rundt | staigāt apkārt |
| J947318 | offenbaren | B2 | At åbenbare | atklāt |
| J426145 | abgefahren | B2 | Skør | traks (sarunvalodā) |
| J807673 | klammern | B2 | At klamre sig | pieķerties |
| J609383 | die Veranda | B2 | Veranda | veranda |
| J822385 | der Herrscher | B2 | Hersker | valdnieks |
| J573749 | misstrauisch | B2 | Mistænksom | neuzticīgs |
| J934468 | eiskalt | B2 | Iskold | ledusauksts |
| J532961 | der Informant | B2 | Informant | informators |
| J556120 | auftreiben | B2 | At opdrive | sadabūt |
| J582945 | hilfreich | B2 | Hjælpsom | noderīgs |
| J360558 | der Kommissar | B2 | Kriminalkommissær | komisārs |
| J134243 | kichern | B2 | At fnise | ķiķināt |
| J586537 | erstklassig | B2 | Førsteklasses | pirmklasīgs |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J430413 | exzellent | B2 | Fremragende | izcils |
| J718952 | ansetzen | B2 | At fastsætte | noteikt (laiku) |
| J176960 | woran | B2 | Hvorpå • pie kā | pie kā |
| J464312 | das Geschrei | B2 | Skrigen | kliegšana |
| J100206 | klassisch | B2 | Klassisk | klasisks |
| J503046 | der Schurke | B2 | Skurk | nelietis |
| J760634 | der Kumpel | B2 | Kammerat | draugs |
| J124668 | ermorden | B2 | At myrde | noslepkavot |
| J932056 | aushalten | B2 | At holde ud | izturēt |
| J182375 | das Autogramm | B2 | Autograf | autogrāfs |
| J324930 | verziehen | B2 | At fortrække | saviebt (seju) |
| J450176 | pur | B2 | Ren | tīrs |
| J184190 | obdachlos | B2 | Hjemløs | bezpajumtnieks |
| J860168 | provozieren | B2 | At provokere | provocēt |
| J991656 | auffangen | B2 | At gribe | noķert |
| J492234 | die Drohne | B2 | Drone | drons |
| J230406 | fernhalten | B2 | At holde væk | turēt pa gabalu |
| J841797 | das Koma | B2 | Koma | koma |
| J272481 | abschneiden | B2 | At skære af | nogriezt |
| J655821 | auslassen | B2 | At udelade | izlaist |
| J987463 | lausig | B2 | Elendig | nožēlojams |
| J952143 | andermal | B2 | En anden gang | citreiz |
| J128296 | der Raub | B2 | Røveri | laupīšana |
| J390022 | unsichtbar | B2 | Usynlig | neredzams |
| J659751 | vermasseln | B2 | At forkludre | sabojāt |
| J305883 | die Liga | B2 | Liga | līga |
| J449904 | die Rakete | B2 | Raket | raķete |
| J305329 | die Predigt | B2 | Prædiken | sprediķis |
| J945059 | reinlegen | B2 | At narre | piemānīt |
| J725163 | drunter | B2 | Nedenunder | apakšā |
| J148147 | apropos | B2 | Apropos | starp citu |
| J120365 | das Tausend | B2 | Tusind | tūkstotis |
| J183900 | professionell | B2 | Professionel | profesionāls |
| J624869 | vielmals | B2 | Mange gange | daudzkārt |
| J159605 | aufbringen | B2 | At skaffe | sagādāt |
| J208703 | der Riese | B2 | Kæmpe | milzis |
| J744315 | der Cent | B2 | Cent | cents |
| J275071 | der Roboter | B2 | Robot | robots |
| J812766 | einjagen | B2 | At indjage | iedvest (bailes) |
| J890952 | physisch | B2 | Fysisk | fizisks |
| J359920 | aufdecken | B2 | At afsløre | atklāt |
| J349064 | die Ausschau | B2 | Udkig | raudzīšanās |
| J993323 | reingehen | B2 | At gå ind | ieiet iekšā |
| J337279 | erstellen | B2 | At udarbejde | izveidot |
| J679753 | der Papa | B2 | Far | tētis |
| J739240 | der Spion | B2 | Spion | spiegs |
| J394290 | verloren | B2 | Tabt | pazudis |
| J639112 | wissenschaftlich | B2 | Videnskabelig | zinātnisks |
| J135756 | der Donut | B2 | Donut | virtulis |
| J633336 | herrje | B2 | Du godeste | ak vai |
| J437307 | das Nickerchen | B2 | Lur | snauda |
| J993619 | homosexuell | B2 | Homoseksuel | homoseksuāls |
| J239777 | die Dankbarkeit | B2 | Taknemmelighed | pateicība |
| J176862 | das Segel | B2 | Sejl | bura |
| J848444 | hoffnungslos | B2 | Håbløs | bezcerīgs |
| J199847 | das Monster | B2 | Monster | briesmonis |
| J679116 | das Timing | B2 | Timing | laika izvēle |
| J373234 | der Kurier | B2 | Kurer | kurjers |
