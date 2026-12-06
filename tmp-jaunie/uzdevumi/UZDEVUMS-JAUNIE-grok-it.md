# UZDEVUMS: itāļu (IT) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/it.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — ITĀĻU (IT).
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
| J702875 | wunderbar | A1 | meraviglioso | brīnišķīgs |
| J903207 | duschen | A1 | fare la doccia | iet dušā |
| J883903 | abfliegen | A1 | decollare | izlidot |
| J872329 | die Ansage | A1 | anuncio | paziņojums |
| J703498 | die Freizeit | A1 | tempo libero | brīvais laiks |
| J437483 | buchstabieren | A1 | deletrear | nosaukt pa burtiem |
| J324819 | wohin | A1 | dove | uz kurieni |
| J835319 | der Geburtsort | A1 | luogo di nascita | dzimšanas vieta |
| J493854 | einkaufen | A1 | fare la spesa | iepirkties |
| J708075 | wir | A1 | noi | mēs |
| J770121 | das Geburtsjahr | A1 | anno di nascita | dzimšanas gads |
| J657769 | Deutschland | A1 | Germania | Vācija |
| J759993 | die Finnin | A1 | finlandese | soma |
| J185146 | tschüss | A1 | ciao | atā |
| J530086 | das Frühjahr | A1 | primavera | pavasaris |
| J566647 | kriegen | A1 | ricevere | dabūt |
| J267399 | die Oma | A1 | nonna | vecmāmiņa |
| J578572 | der Hausmann | A1 | casalingo | mājsaimnieks |
| J670749 | der Familienname | A1 | cognome | uzvārds |
| J374028 | das Baby | A1 | neonato | zīdainis |
| J366430 | die Wohnung | A1 | appartamento | dzīvoklis |
| J655874 | ausmachen | A1 | spegnere | izslēgt |
| J732797 | buchstabieren | A1 | compitare | nosaukt pa burtiem |
| J226756 | der/die Erwachsene | A1 | adulto | pieaugušais |
| J398153 | mitbringen | A1 | portare | atnest līdzi |
| J466671 | mitkommen | A1 | venire con | nākt līdzi |
| J137350 | geschlossen | A1 | chiuso | slēgts |
| J859721 | das Hobby | A1 | hobby | hobijs |
| J457801 | die Aussage | A1 | dichiarazione | apgalvojums |
| J800133 | die Entschuldigung | A1 | scusa | atvainošanās |
| J497531 | das Fahrrad | A1 | bicicletta | velosipēds |
| J860232 | später | A1 | più tardi | vēlāk |
| J558150 | danke | A1 | grazie | paldies |
| J860259 | der Finne | A1 | finlandés | soms |
| J696560 | der Finne | A1 | finlandese | soms |
| J536486 | der Ausländer | A1 | straniero | ārzemnieks |
| J429568 | ausfüllen | A1 | adulto | aizpildīt |
| J650776 | geöffnet | A1 | aperto | atvērts |
| J477384 | hallo | A1 | ciao | sveiki |
| J400808 | man | A1 | si | (vispārīgs teikuma priekšmets) |
| J974761 | das Apartment | A1 | appartamento | apartaments |
| J857355 | zahlen | A1 | pagare | maksāt |
| J940044 | die Durchsage | A1 | annuncio all'altoparlante | paziņojums pa skaļruni |
| J886318 | die Hausaufgabe | A1 | compito a casa | mājasdarbs |
| J273961 | der Ausgang | A1 | uscita | izeja |
| J691175 | plus | A1 | più | plus |
| J856684 | circa | A1 | circa | apmēram |
| J291539 | das Studium | A1 | studi | studijas |
| J484674 | der Arbeitsplatz | A1 | posto di lavoro | darbavieta |
| J283397 | der Ausflug | A1 | gita | ekskursija |
| J316291 | der Test | A1 | test | tests |
| J676966 | das Einzelzimmer | A1 | camera singola | vienvietīgs numurs |
| J196737 | der Ehemann | A1 | marito | vīrs |
| J815192 | der Türke | A1 | turco | turks |
| J824403 | möchten | A1 | volere | vēlēties |
| J438054 | wohnen | A1 | abitare | dzīvot |
| J244995 | Mexiko | A1 | Messico | Meksika |
| J834801 | aussehen | A1 | sembrare | izskatīties |
| J481907 | das Wort | A1 | parola | vārds |
| J990350 | minus | A1 | meno | mīnus |
| J266508 | das Ausland | A1 | estero | ārzemes |
| J490817 | die Disco | A1 | discoteca | diskotēka |
| J663450 | überweisen | A1 | bonificare | pārskaitīt |
| J293355 | der Vermieter | A1 | locatore | izīrētājs |
| J585004 | die Woche | A1 | settimana | nedēļa |
| J373620 | ankreuzen | A1 | barrare | atzīmēt ar krustiņu |
| J648570 | die Papiere | A1 | documenti | dokumenti |
| J890435 | woher | A1 | da dove | no kurienes |
| J556714 | die Praxis | A1 | studio medico | ārsta prakse |
| J191570 | Finnland | A1 | Finlandia | Somija |
| J358437 | der Opa | A1 | nonno | vectētiņš |
| J266910 | die Zeitung | A1 | giornale | avīze |
| J649520 | daneben | A1 | accanto | blakus |
| J109785 | die Fahrkarte | A1 | biglietto | braukšanas biļete |
| J220852 | ausfüllen | A1 | compilare | aizpildīt |
| J687414 | der Mexikaner | A1 | messicano | meksikānis |
| J907342 | der Verkäufer | A1 | commesso | pārdevējs |
| J876567 | der/die Deutsche | A1 | tedesco | vācietis |
| J393976 | die Auskunft | A1 | informazione | uzziņa |
| J683858 | das Praktikum | A1 | tirocinio | prakse |
| J476100 | die Ansage | A1 | annuncio | paziņojums |
| J762076 | das Doppelzimmer | A1 | camera doppia | divvietīgs numurs |
| J645276 | die Ehefrau | A1 | moglie | sieva |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J521451 | ausgeben | A2 | spendere | tērēt |
| J459545 | das Wohnzimmer | A2 | soggiorno | dzīvojamā istaba |
| J649240 | der Fahrplan | A2 | orario | kustības saraksts |
| J161525 | donnerstags | A2 | il giovedì | ceturtdienās |
| J912217 | montags | A2 | il lunedì | pirmdienās |
| J381816 | der Zahn | A2 | dente | zobs |
| J967622 | der Club | A2 | club | klubs |
| J888057 | sonntags | A2 | la domenica | svētdienās |
| J578615 | preiswert | A2 | conveniente | izdevīgs |
| J690258 | der Star | A2 | stella | zvaigzne |
| J380107 | viermal | A2 | quattro volte | četras reizes |
| J533399 | das Stockwerk | A2 | piano | stāvs |
| J609213 | das Radio | A2 | radio | radio |
| J800770 | ausgehen | A2 | uscire | iziet (izklaidēties) |
| J403130 | wenigstens | A2 | almeno • vismaz | vismaz |
| J876220 | romantisch | A2 | romantico | romantisks |
| J171779 | wünschen | A2 | augurare | vēlēt |
| J412025 | der Tipp | A2 | consiglio | padoms |
| J130600 | der Wunsch | A2 | desiderio | vēlēšanās |
| J736529 | der Winter | A2 | inverno | ziema |
| J830151 | österreichisch | A2 | austriaco | austriešu |
| J143895 | das Team | A2 | squadra | komanda |
| J536045 | buchen | A2 | prenotare | rezervēt |
| J835003 | der Umzug | A2 | trasloco | pārcelšanās |
| J732647 | das Tablet | A2 | tablet | planšetdators |
| J760743 | nebenan | A2 | accanto | blakus |
| J116216 | ausruhen | A2 | riposarsi | atpūsties |
| J910359 | der Arbeitstag | A2 | giornata lavorativa | darbdiena |
| J169119 | der Name | A2 | nome | vārds (personas) |
| J973327 | die Suppe | A2 | zuppa | zupa |
| J323515 | Österreich | A2 | Austria | Austrija |
| J775112 | planen | A2 | pianificare | plānot |
| J188899 | beenden | A2 | terminare | pabeigt |
| J271872 | der/das Blog | A2 | blog • blogs | blogs |
| J226100 | fantastisch | A2 | fantastico | fantastisks |
| J850113 | der Stadtplan | A2 | pianta della città | pilsētas plāns |
| J767329 | typisch | A2 | tipico | tipisks |
| J325405 | der Workshop | A2 | laboratorio | darbnīca |
| J435474 | das Taschengeld | A2 | paghetta | kabatas nauda |
| J395325 | wenigstens | A2 | almeno | vismaz |
| J373690 | diskutieren | A2 | discutere | diskutēt |
| J753328 | die Nudel | A2 | pasta | nūdele |
| J778103 | der/das Blog | A2 | blog | blogs |
| J168205 | die Süßigkeiten | A2 | dolciumi | saldumi |
| J113773 | die Wurst | A2 | salsiccia | desa |
| J295636 | beantworten | A2 | rispondere | atbildēt |
| J111882 | der Schweizer | A2 | svizzero | šveicietis |
| J183133 | der Angestellter | A2 | impiegato | darbinieks |
| J516660 | die Ahnung | A2 | presentimento | nojauta |
| J908089 | mittwochs | A2 | il mercoledì | trešdienās |
| J482230 | dienstags | A2 | il martedì | otrdienās |
| J714782 | das Festival | A2 | festival | festivāls |
| J420316 | sportlich | A2 | sportivo | sportisks |
| J450223 | das Poster | A2 | poster | plakāts |
| J997138 | der Luxemburger | A2 | lussemburghese | luksemburgietis |
| J975845 | das Schlafzimmer | A2 | camera da letto | guļamistaba |
| J592951 | der Babysitter | A2 | babysitter | aukle |
| J349316 | der/das Link | A2 | link | saite |
| J255087 | das Rezept | A2 | ricetta | recepte |
| J600442 | die Fundsachen | A2 | oggetti smarriti | atrastās mantas |
| J967380 | auspacken | A2 | disfare | izsaiņot |
| J542955 | blöd | A2 | stupido | stulbs |
| J493844 | der Krimi | A2 | giallo | detektīvfilma |
| J999351 | der Techniker | A2 | tecnico | tehniķis |
| J334045 | vorn | A2 | davanti | priekšā |
| J370531 | der/das Laptop | A2 | portatile | klēpjdators |
| J423154 | Luxemburg | A2 | Lussemburgo | Luksemburga |
| J525088 | schweizerisch | A2 | svizzero | šveiciešu |
| J656900 | der Motorroller | A2 | scooter | motorollers |
| J113628 | das Quiz | A2 | quiz | viktorīna |
| J169383 | basteln | A2 | fare lavoretti | meistarot |
| J434980 | die Grippe | A2 | influenza | gripa |
| J136715 | der Österreicher | A2 | austriaco | austrietis |
| J326118 | zeigen | A2 | mostrare | rādīt |
| J215944 | das Konzert | A2 | concerto | koncerts |
| J308197 | die Gabel | A2 | forchetta | dakša |
| J423749 | samstags | A2 | giro | sestdienās |
| J266152 | samstags | A2 | il sabato | sestdienās |
| J415561 | donnerstags | A2 | il lunedì | ceturtdienās |
| J256975 | die Grippe | A2 | gripe | gripa |
| J192068 | das Zentrum | A2 | centro | centrs |
| J765511 | vorher | A2 | prima | iepriekš |
| J906277 | nächste | A2 | prossimo | nākamais |
| J893133 | Europa | A2 | Europa | Eiropa |
| J604226 | fotografieren | A2 | fotografare | fotografēt |
| J973462 | der Fotoapparat | A2 | macchina fotografica | fotoaparāts |
| J413296 | super | A2 | fantastico | lielisks |
| J489942 | außer | A2 | tranne | izņemot |
| J592499 | der Hamburger | A2 | hamburger | hamburgers |
| J229608 | online | A2 | online | tiešsaistē |
| J593713 | der Rundgang | A2 | giro | apskates gājiens |
| J243952 | der Mechaniker | A2 | meccanico | mehāniķis |
| J176578 | chatten | A2 | chattare | čatot |
| J592183 | kontrollieren | A2 | controllare | pārbaudīt |
| J781513 | die Baustelle | A2 | cantiere | būvlaukums |
| J331009 | der Auszubildender | A2 | apprendista | māceklis |
| J542666 | der Ehepartner | A2 | coniuge | laulātais draugs |
| J805315 | wirklich | A2 | davvero | tiešām |
| J893591 | der Supermarkt | A2 | supermercato | lielveikals |
| J650229 | die Verspätung | A2 | ritardo | kavēšanās |
| J203955 | die Zahl | A2 | numero | skaitlis |
| J838968 | luxemburgisch | A2 | lussemburghese | luksemburgiešu |
| J475051 | das Produkt | A2 | prodotto | produkts |
| J986783 | das Zelt | A2 | tenda | telts |
| J323837 | der Zettel | A2 | biglietto | zīmīte |
| J153573 | die Ermäßigung | A2 | riduzione | atlaide |
| J150508 | die Wolke | A2 | nuvola | mākonis |
| J555597 | renovieren | A2 | ristrutturare | remontēt |
| J203045 | stressig | A2 | stressante | saspringts |
| J958106 | die Kenntnisse | A2 | conoscenze | zināšanas |
| J309021 | die Zeitschrift | A2 | rivista | žurnāls |
| J773245 | die Reinigung | A2 | tintoria | ķīmiskā tīrītava |
| J350676 | witzig | A2 | spiritoso | asprātīgs |
| J471414 | komisch | A2 | strano | dīvains |
| J460303 | aufregend | A2 | emozionante | aizraujošs |
| J773711 | der Polizist | A2 | poliziotto | policists |
| J741121 | der Sportplatz | A2 | campo sportivo | sporta laukums |
| J427860 | sympathisch | A2 | simpatico | simpātisks |
| J777037 | die Geldbörse | A2 | portafoglio | maks |
| J731696 | der Krankenpfleger | A2 | infermiere | medbrālis |
| J730889 | das Projekt | A2 | progetto | projekts |
| J587179 | leidtun | A2 | dispiacere | būt žēl |
| J366761 | hoffentlich | A2 | speriamo | cerams |
| J229498 | freitags | A2 | il venerdì | piektdienās |
| J229409 | surfen | A2 | navigare | sērfot |
| J723025 | die Ampel | A2 | semaforo | luksofors |
| J953417 | raus | A2 | fuori | ārā |
| J876183 | die Ausbildung | A2 | formazione | izglītība |
| J328654 | als | A2 | come | kā |
| J371407 | der Witz | A2 | barzelletta | joks |
| J266165 | der Handwerker | A2 | artigiano | amatnieks |
| J970281 | blöd | A2 | stupido • stulbs | stulbs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J831014 | die Ausnahme | B1 | eccezione | izņēmums |
| J937719 | jeweils | B1 | ogni volta | katrreiz |
| J836968 | zerstören | B1 | distruggere | iznīcināt |
| J165448 | entsorgen | B1 | smaltire | utilizēt |
| J651757 | das Mineralwasser | B1 | acqua minerale | minerālūdens |
| J319094 | abonnieren | B1 | abbonarsi | abonēt |
| J845294 | das Alphabet | B1 | rivolgersi a | alfabēts |
| J641573 | zelten | B1 | campeggiare | dzīvot teltī |
| J227548 | kopieren | B1 | copiare | kopēt |
| J672914 | präsentieren | B1 | presentare | prezentēt |
| J666441 | die Feuerwehr | B1 | vigili del fuoco | ugunsdzēsēji |
| J825926 | die Kommunikation | B1 | comunicazione | saziņa |
| J181286 | der Einfall | B1 | idea | ideja |
| J484890 | die Fantasie | B1 | fantasia | fantāzija |
| J525713 | die Broschüre | B1 | opuscolo | brošūra |
| J652910 | begrenzt | B1 | limitato | ierobežots |
| J526571 | die Enttäuschung | B1 | delusione | vilšanās |
| J893635 | der Kloß | B1 | gnocco | klimpa |
| J973947 | die Metropole | B1 | metropoli | metropole |
| J988550 | das Haustier | B1 | animale domestico | mājdzīvnieks |
| J139413 | die Technologie | B1 | tecnologia | tehnoloģija |
| J275533 | der Einbruch | B1 | furto con scasso | ielaušanās |
| J277910 | der Profisportler | B1 | sportivo professionista | profesionāls sportists |
| J304307 | die Erhöhung | B1 | aumento | paaugstinājums |
| J316009 | die Infektion | B1 | infezione | infekcija |
| J589249 | das Erlebnis | B1 | esperienza | piedzīvojums |
| J821103 | wohl | B1 | probabilmente | laikam |
| J380649 | der Minister | B1 | ministro | ministrs |
| J274731 | die Überraschung | B1 | sorpresa | pārsteigums |
| J726839 | der Schreck | B1 | spavento | izbīlis |
| J892556 | zuständig | B1 | competente | atbildīgs |
| J599627 | die Unterstützung | B1 | sostegno | atbalsts |
| J613534 | die Forderung | B1 | richiesta | prasība |
| J773970 | googeln | B1 | cercare su Google | meklēt Google |
| J911413 | ungewöhnlich | B1 | insolito | neparasts |
| J942007 | der Killer | B1 | killer | slepkava |
| J547852 | der Zeuge | B1 | testimone | liecinieks |
| J569150 | schick | B1 | elegante | elegants |
| J867104 | das Hilfsmittel | B1 | ausilio | palīglīdzeklis |
| J517198 | inklusive | B1 | incluso | ieskaitot |
| J657105 | wütend | B1 | furioso | nikns |
| J151112 | die Couch | B1 | divano | dīvāns |
| J885326 | anzeigen | B1 | denunciare | ziņot (policijai) |
| J579250 | rechtlich | B1 | giuridico | juridisks |
| J449507 | okay | B1 | va bene | labi |
| J255780 | interkulturell | B1 | interculturale | starpkultūru |
| J391551 | das Zeichen | B1 | segno | zīme |
| J218063 | soviel | B1 | per quanto | cik |
| J399827 | der Ukrainer | B1 | ucraino | ukrainis |
| J401558 | wahnsinnig | B1 | pazzo | traks |
| J971191 | die Zahnbürste | B1 | spazzolino da denti | zobu birste |
| J472788 | die Trennung | B1 | separazione | šķiršanās |
| J845714 | ausrichten | B1 | riferire | nodot (ziņu) |
| J593631 | die Zeichnung | B1 | disegno | zīmējums |
| J567440 | überprüfen | B1 | verificare | pārbaudīt |
| J763825 | einzahlen | B1 | versare | iemaksāt |
| J789015 | minimal | B1 | minimo | minimāls |
| J775528 | speziell | B1 | speciale | īpašs |
| J709387 | ausfallen | B1 | essere annullato | nenotikt |
| J328710 | irgendwann | B1 | prima o poi | kādreiz |
| J857315 | die Müllabfuhr | B1 | raccolta dei rifiuti | atkritumu izvešana |
| J517887 | sinnvoll | B1 | sensato | jēgpilns |
| J524748 | die Umfrage | B1 | sondaggio | aptauja |
| J541635 | die Mülltonne | B1 | bidone della spazzatura | atkritumu konteiners |
| J974934 | die Einzahlung | B1 | versamento | iemaksa |
| J886259 | Medien | B1 | media | plašsaziņas līdzekļi |
| J123210 | die Unterhaltung | B1 | conversazione | saruna |
| J190830 | jederzeit | B1 | in qualsiasi momento | jebkurā laikā |
| J308002 | erkältet | B1 | raffreddato | saaukstējies |
| J373013 | strafbar | B1 | punibile | sodāms |
| J757388 | die Jugendherberge | B1 | albergue juvenil | jauniešu viesnīca |
| J998098 | der Klick | B1 | clic | klikšķis |
| J429095 | die Vermietung | B1 | affitto | izīrēšana |
| J749359 | die Zeile | B1 | riga | rinda |
| J744496 | die Betreuung | B1 | assistenza | aprūpe |
| J255882 | sämtliche | B1 | chitarra | visi |
| J843634 | die Show | B1 | spettacolo | šovs |
| J927911 | geschieden | B1 | divorziato | šķīries |
| J727513 | das Waschmittel | B1 | detersivo | mazgāšanas līdzeklis |
| J705965 | die Therapie | B1 | terapia | terapija |
| J495884 | live | B1 | in diretta | tiešraidē |
| J558593 | der Friede | B1 | pace | miers |
| J809717 | der Nationalfeiertag | B1 | accademia | valsts svētki |
| J951252 | zentral | B1 | centrale | centrāls |
| J990714 | die Wirtschaft | B1 | economia | saimniecība |
| J526742 | die Übernachtung | B1 | pernottamento | nakšņošana |
| J792189 | das Jahrtausend | B1 | millennio | gadu tūkstotis |
| J181403 | die Fußgängerzone | B1 | mar Baltico | gājēju zona |
| J238853 | zusätzlich | B1 | aggiuntivo | papildu |
| J291073 | die Software | B1 | software | programmatūra |
| J706914 | die Zustimmung | B1 | realtà | piekrišana |
| J514159 | der Bundeskanzler | B1 | cancelliere federale | federālais kanclers |
| J593839 | der Wohnsitz | B1 | residenza | dzīvesvieta (deklarētā) |
| J839258 | der/die Studierende | B1 | studente | students |
| J536252 | kaputtmachen | B1 | rompere | salauzt |
| J510192 | maximal | B1 | al massimo | maksimāli |
| J372960 | öfter | B1 | più spesso | biežāk |
| J629709 | beantragen | B1 | richiedere | pieprasīt |
| J177611 | der Profi | B1 | professionista | profesionālis |
| J722708 | die Gitarre | B1 | chitarra | ģitāra |
| J416324 | die Zutaten | B1 | ingredienti | sastāvdaļas |
| J245428 | nirgendwo | B1 | da nessuna parte | nekur |
| J922660 | die Übersetzung | B1 | traduzione | tulkojums |
| J240288 | virtuell | B1 | virtuale | virtuāls |
| J576227 | die Sauce | B1 | salsa • mērce | mērce |
| J402246 | anerkennen | B1 | riconoscere | atzīt |
| J611867 | siezen | B1 | dare del Lei | uzrunāt ar „Sie” |
| J789214 | außen | B1 | fuori • ārpusē | ārpusē |
| J287599 | die Teilzeit | B1 | part-time | nepilna slodze |
| J160743 | fair | B1 | corretto | godīgs |
| J794397 | selber | B1 | da solo | pats |
| J384751 | ausreichen | B1 | bastare | pietikt |
| J638978 | das Amt | B1 | ufficio | iestāde |
| J903507 | vergnügt | B1 | allegro | jautrs |
| J311972 | vorhin | B1 | poco fa | nupat |
| J452214 | die Struktur | B1 | struttura | struktūra |
| J375450 | die Wolle | B1 | lana | vilna |
| J260311 | das Forum | B1 | forum | forums |
| J996470 | unheimlich | B1 | inquietante | baismīgs |
| J348949 | farbig | B1 | colorato | krāsains |
| J365529 | die Mobilität | B1 | mobilità | mobilitāte |
| J967271 | digital | B1 | digitale | digitāls |
| J330410 | ansprechen | B1 | rivolgersi a | uzrunāt |
| J345493 | die Steckdose | B1 | presa di corrente | kontaktligzda |
| J228881 | Reform | B1 | riforma | reforma |
| J542549 | der Swimmingpool | B1 | piscina | peldbaseins |
| J564528 | die Wirkung | B1 | effetto | iedarbība |
| J606376 | tippen | B1 | digitare | rakstīt (uz tastatūras) |
| J560325 | die Wiederholung | B1 | statistica | atkārtojums |
| J689051 | der Lift | B1 | ascensore | lifts |
| J261411 | garantieren | B1 | garantire | garantēt |
| J322558 | die Verabredung | B1 | appuntamento | tikšanās |
| J701986 | das Hühnchen | B1 | pollo | cālis |
| J443157 | der Wirt | B1 | oste | krodzinieks |
| J345145 | das Tram | B1 | tram | tramvajs |
| J538280 | vorne | B1 | davanti | priekšā |
| J811245 | zugehen | B1 | accadere | notikt |
| J762620 | violett | B1 | viola | violets |
| J586280 | der Nationalfeiertag | B1 | festa nazionale | valsts svētki |
| J139800 | das Zertifikat | B1 | certificato | sertifikāts |
| J423926 | die Nachhilfe | B1 | ripetizioni | privātstundas |
| J786229 | spazieren | B1 | passeggiare | pastaigāties |
| J248871 | der Unternehmer | B1 | imprenditore | uzņēmējs |
| J707140 | die Präsentation | B1 | presentazione | prezentācija |
| J890738 | flexibel | B1 | flessibile | elastīgs |
| J749603 | die Zange | B1 | pinza | knaibles |
| J623554 | der Ketschup | B1 | ketchup | kečups |
| J425491 | der Azubi | B1 | apprendista | māceklis |
| J844706 | die Wissenschaft | B1 | scienza | zinātne |
| J378454 | fällig | B1 | scaduto | maksājams |
| J636272 | Tierpark | B1 | zoo | zooloģiskais dārzs |
| J555107 | schminken | B1 | truccarsi | grimēties |
| J667201 | die Annonce | B1 | inserzione | sludinājums |
| J405488 | das Müsli | B1 | muesli | musli |
| J147941 | der Wohnort | B1 | luogo di residenza | dzīvesvieta |
| J901956 | das Buffet | B1 | buffet | bufete |
| J149019 | verschmutzen | B1 | inquinare | piesārņot |
| J445295 | das Verständnis | B1 | comprensione | sapratne |
| J336997 | die Wiederholung | B1 | ripetizione | atkārtojums |
| J593931 | der Trend | B1 | tendenza | tendence |
| J663956 | abbiegen | B1 | svoltare | nogriezties |
| J429833 | ängstlich | B1 | pauroso | bailīgs |
| J872505 | die Reportage | B1 | servizio | reportāža |
| J633061 | realistisch | B1 | realistico | reālistisks |
| J275274 | die Zahlung | B1 | pagamento | maksājums |
| J682488 | rauf | B1 | su | augšā |
| J393975 | der Sozialarbeiter | B1 | assistente sociale | sociālais darbinieks |
| J638276 | die Berufsschule | B1 | scuola professionale | arodskola |
| J970266 | die Rückmeldung | B1 | riscontro | atgriezeniskā saite |
| J881314 | die Klassenarbeit | B1 | compito in classe | kontroldarbs |
| J189521 | der Praktikant | B1 | tirocinante | praktikants |
| J246409 | die Entscheidung | B1 | decisione | lēmums |
| J906014 | der/das Plastik | B1 | plastica | plastmasa |
| J106136 | die Milliarde | B1 | miliardo • miljards | miljards |
| J955351 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J243545 | neulich | B1 | di recente | nesen |
| J972745 | zahlreich | B1 | numeroso | daudzi |
| J975717 | genauso | B1 | altrettanto | tieši tāpat |
| J337383 | gucken | B1 | guardare | skatīties |
| J982385 | die Konkurrenz | B1 | concorrenza | konkurence |
| J736765 | die City | B1 | centro città | pilsētas centrs |
| J357050 | die Zweitsprache | B1 | seconda lingua | otrā valoda |
| J502104 | der/die Tote | B1 | morto | mirušais |
| J648607 | aufwachen | B1 | svegliarsi | pamosties |
| J218196 | der Übersetzer | B1 | traduttore | tulkotājs |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J291189 | die Anwältin | B1 | avvocata | advokāte |
| J698001 | normalerweise | B1 | normalmente | parasti |
| J648525 | der Steward | B1 | steward | stjuarts |
| J400108 | vorhaben | B1 | avere in programma | plānot |
| J969677 | die Schulden | B1 | debiti | parādi |
| J358292 | städtisch | B1 | comunale | pilsētas |
| J732788 | der Tagesablauf | B1 | giornata tipo | dienas kārtība |
| J451655 | national | B1 | nazionale | nacionāls |
| J837666 | die Fitness | B1 | fitness | fitness |
| J717197 | die Bestätigung | B1 | conferma | apstiprinājums |
| J965637 | der Lerner | B1 | discente | apguvējs |
| J132993 | der Bürgermeister | B1 | sindaco | mērs |
| J266251 | die Plattform | B1 | piattaforma | platforma |
| J605671 | installieren | B1 | installare | instalēt |
| J780111 | vormittags | B1 | di mattina | priekšpusdienā |
| J580041 | türkisch | B1 | turco | turku |
| J884947 | der Manager | B1 | manager | menedžeris |
| J358852 | die Sauce | B1 | salsa | mērce |
| J623626 | die Terrasse | B1 | terrazza | terase |
| J240795 | die Zustimmung | B1 | consenso | piekrišana |
| J736486 | der Rechner | B1 | computer | dators |
| J618523 | der Notruf | B1 | chiamata d'emergenza | ārkārtas izsaukums |
| J738007 | das Studio | B1 | studio | studija |
| J470704 | der Anspruch | B1 | diritto | prasība |
| J161835 | speziell | B1 | membro del consiglio aziendale | īpašs |
| J953649 | ankündigen | B1 | annunciare | paziņot |
| J319434 | befriedigend | B1 | soddisfacente | apmierinošs |
| J307146 | der Krankenwagen | B1 | ambulanza | ātrā palīdzība |
| J177178 | die Uniform | B1 | uniforme | uniforma |
| J290024 | zugänglich | B1 | accessibile | pieejams |
| J267814 | konsumieren | B1 | consumare | patērēt |
| J476445 | die Wunde | B1 | ferita | brūce |
| J750226 | Schweiz | B1 | Svizzera | Šveice |
| J747761 | zusagen | B1 | accettare | piekrist |
| J280690 | der Wissenschaftler | B1 | scienziato | zinātnieks |
| J257900 | die Integration | B1 | integrazione | integrācija |
| J400650 | der Bikini | B1 | bikini | bikini |
| J133611 | das Tennis | B1 | detersivo | teniss |
| J147198 | das Lexikon | B1 | enciclopedia | enciklopēdija |
| J293038 | der/die Kranke | B1 | malato | slimnieks |
| J651911 | die Zeugin | B1 | testimone | lieciniece |
| J229242 | das Mobiltelefon | B1 | telefono cellulare | mobilais tālrunis |
| J455300 | der Betreuer | B1 | assistente | aprūpētājs |
| J944922 | zuordnen | B1 | abbinare | piekārtot |
| J808470 | begeistert | B1 | entusiasta | sajūsmināts |
| J972957 | das Sandwich | B1 | panino | sviestmaize |
| J244340 | die Grafik | B1 | grafica | grafika |
| J695313 | das Kennzeichen | B1 | targa | numura zīme |
| J120737 | der Anbieter | B1 | fornitore | pakalpojumu sniedzējs |
| J773431 | das Verkehrszeichen | B1 | segnale stradale | ceļa zīme |
| J732810 | der Faktor | B1 | fattore | faktors |
| J249443 | die Diskothek | B1 | discoteca | diskotēka |
| J716177 | zählen | B1 | contare | skaitīt |
| J613768 | mittags | B1 | a mezzogiorno | pusdienlaikā |
| J427440 | taub | B1 | sordo | kurls |
| J733749 | unterschiedlich | B1 | diverso | atšķirīgs |
| J885686 | chic | B1 | elegante | elegants |
| J623547 | korrigieren | B1 | correggere | labot |
| J980237 | der Hausmeister | B1 | custode | apsaimniekotājs |
| J615484 | verliebt | B1 | innamorato | iemīlējies |
| J480978 | worüber | B1 | di che cosa | par ko |
| J231159 | tagsüber | B1 | durante il giorno | dienā |
| J719155 | ansprechen | B1 | rivolgersi a • uzrunāt | uzrunāt |
| J214636 | der Alltag | B1 | vita quotidiana | ikdiena |
| J269008 | der Zeitpunkt | B1 | momento | brīdis |
| J219844 | der Geldautomat | B1 | bancomat | bankomāts |
| J301769 | der Rabatt | B1 | sconto | atlaide |
| J353102 | der Umtausch | B1 | cambio | apmaiņa |
| J686303 | der Knödel | B1 | canederlo | klimpa |
| J909571 | der Tourismus | B1 | turismo | tūrisms |
| J650897 | die Besprechung | B1 | riunione | apspriede |
| J562061 | die Fortsetzung | B1 | seguito | turpinājums |
| J938461 | ausschließlich | B1 | esclusivamente | tikai |
| J997408 | die Überzeugung | B1 | convinzione | pārliecība |
| J174591 | beruflich | B1 | professionale | profesionāls |
| J478349 | statistisch | B1 | statistico | statistisks |
| J454989 | die Überweisung | B1 | bonifico | pārskaitījums |
| J285761 | die Forschung | B1 | ricerca | pētniecība |
| J113742 | anzeigen | B1 | denunciare • ziņot | ziņot (policijai) |
| J780614 | die Fachfrau | B1 | esperta | speciāliste |
| J102508 | die Tastatur | B1 | tastiera | tastatūra |
| J825586 | hinweisen | B1 | far notare | norādīt |
| J118611 | der Song | B1 | canzone | dziesma |
| J923654 | außen | B1 | fuori | ārpusē |
| J871575 | der Migrant | B1 | migrante | migrants |
| J756786 | finanziell | B1 | finanziario | finansiāls |
| J730773 | der Umweltschutz | B1 | tutela dell'ambiente | vides aizsardzība |
| J268230 | das Modul | B1 | modulo | modulis |
| J621303 | die Unterlagen | B1 | documenti | dokumenti |
| J625454 | passiv | B1 | passivo | pasīvs |
| J315133 | die Fußgängerzone | B1 | zona pedonale | gājēju zona |
| J729246 | der Protest | B1 | protesta | protests |
| J548926 | die Kneipe | B1 | osteria | krogs |
| J204649 | die Fortbildung | B1 | aggiornamento professionale | kvalifikācijas celšana |
| J692962 | nützen | B1 | servire | noderēt |
| J337452 | cool | B1 | figo | forši |
| J165985 | anschaffen | B1 | acquistare | iegādāties |
| J640231 | der Strafzettel | B1 | multa | soda kvīts |
| J967887 | die Begründung | B1 | motivazione | pamatojums |
| J109477 | der Ausdruck | B1 | espressione | izteiciens |
| J896479 | viertens | B1 | quarto | ceturtkārt |
| J278638 | gleichfalls | B1 | altrettanto | tāpat arī jums |
| J965256 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J801169 | aufschreiben | B1 | annotare | pierakstīt |
| J188161 | die Tradition | B1 | tradizione | tradīcija |
| J201552 | der Verbrecher | B1 | criminale | noziedznieks |
| J213397 | der Bürgermeister | B1 | salsa | mērs |
| J120034 | ausländisch | B1 | straniero | ārzemju |
| J823760 | salzig | B1 | salato | sāļš |
| J434916 | das Steak | B1 | bistecca | steiks |
| J673783 | das Wörterbuch | B1 | dizionario | vārdnīca |
| J690916 | die Aushilfe | B1 | lavoratore temporaneo | palīgstrādnieks |
| J837875 | der Einbrecher | B1 | scassinatore | kramplauzis |
| J553505 | Ukraine | B1 | Ucraina | Ukraina |
| J762954 | das Girokonto | B1 | conto corrente | norēķinu konts |
| J199244 | googeln | B1 | buscar en Google | meklēt Google |
| J383407 | stilistisch | B1 | fornitore | stilistisks |
| J363659 | ausreichend | B1 | sufficiente | pietiekams |
| J485915 | Ostsee | B1 | mar Baltico | Baltijas jūra |
| J921886 | die Türkei | B1 | Turchia | Turcija |
| J996295 | Wunder | B1 | miracolo | brīnums |
| J764623 | die Qualifikation | B1 | cualificación | kvalifikācija |
| J361312 | die Halbpension | B1 | mezza pensione | pusiepansija |
| J740605 | staubsaugen | B1 | passare l'aspirapolvere | sūkt putekļus |
| J268226 | hupen | B1 | suonare il clacson | taurēt |
| J878061 | die Zahncreme | B1 | dentifricio | zobu pasta |
| J813957 | das Prost | B1 | salute | prieka! |
| J193742 | die Mahnung | B1 | sollecito | atgādinājums (par parādu) |
| J562679 | zuschauen | B1 | guardare | skatīties |
| J459843 | die Statistik | B1 | statistica | statistika |
| J596299 | der Metzger | B1 | macellaio | miesnieks |
| J777108 | die Mathe | B1 | matematica | matemātika |
| J378344 | die Erholung | B1 | riposo | atpūta |
| J602872 | der Snack | B1 | spuntino | uzkoda |
| J864191 | dauernd | B1 | continuamente | nepārtraukti |
| J614440 | zumindest | B1 | almeno | vismaz |
| J916471 | ausdrucken | B1 | stampare | izdrukāt |
| J436654 | die Vollzeit | B1 | tempo pieno | pilna slodze |
| J891893 | die Entlassung | B1 | licenziamento | atlaišana |
| J146680 | traditionell | B1 | tradizionale | tradicionāls |
| J599751 | die Biologie | B1 | biologia | bioloģija |
| J660142 | das Alphabet | B1 | alfabeto | alfabēts |
| J605770 | alternativ | B1 | alternativo | alternatīvs |
| J850473 | pauschal | B1 | forfettario | kopumā |
| J480562 | zurechtkommen | B1 | cavarsela | tikt galā |
| J331886 | der Kunststoff | B1 | plastica | plastmasa |
| J265482 | umso | B1 | tanto più | jo |
| J922211 | reduzieren | B1 | ridurre | samazināt |
| J831474 | die Kindertagesstätte | B1 | asilo nido | bērnudārzs |
| J790286 | der Pinguin | B1 | pinguino | pingvīns |
| J849849 | das Mountainbike | B1 | mountain bike | kalnu velosipēds |
| J110142 | betrunken | B1 | ubriaco | piedzēries |
| J222497 | spüren | B1 | sentire • sajust | sajust |
| J427273 | feststehen | B1 | essere certo | būt noteiktam |
| J671049 | der Architekt | B1 | architetto | arhitekts |
| J817496 | die Veranstaltung | B1 | evento | pasākums |
| J727111 | konservativ | B1 | conservatore | konservatīvs |
| J323143 | die Bedienungsanleitung | B1 | istruzioni per l'uso | lietošanas instrukcija |
| J898530 | sämtliche | B1 | tutti | visi |
| J272626 | die Badewanne | B1 | vasca da bagno | vanna |
| J750473 | tanken | B1 | fare benzina | uzpildīt degvielu |
| J209519 | Daten | B1 | dati | dati |
| J828401 | der Gehsteig | B1 | marciapiede | ietve |
| J973531 | das Souvenir | B1 | souvenir | suvenīrs |
| J330983 | anschließen | B1 | collegare | pieslēgt |
| J523216 | der Laster | B1 | camion | kravas automašīna |
| J833098 | auseinander | B1 | separati | šķirti |
| J870324 | wiederholt | B1 | ripetutamente | atkārtoti |
| J859681 | stilistisch | B1 | stilistico | stilistisks |
| J931531 | die Qualifikation | B1 | qualifica | kvalifikācija |
| J554004 | die Rufnummer | B1 | número de teléfono | tālruņa numurs |
| J952106 | die Förderung | B1 | sostegno | atbalsts |
| J373450 | die Methode | B1 | metodo | metode |
| J433877 | hochladen | B1 | caricare | augšupielādēt |
| J162929 | die Akademie | B1 | accademia | akadēmija |
| J894659 | die Wanderung | B1 | escursione | pārgājiens |
| J155626 | die Distanz | B1 | distanza | attālums |
| J421516 | voneinander | B1 | l'uno dall'altro | vienam no otra |
| J187199 | die Reservierung | B1 | prenotazione | rezervācija |
| J975382 | der/das Terminal | B1 | terminal | terminālis |
| J295451 | twittern | B1 | twittare | tvītot |
| J803169 | das Trinkgeld | B1 | mancia | dzeramnauda |
| J321683 | der Verlierer | B1 | perdente | zaudētājs |
| J792057 | ukrainisch | B1 | ucraino | ukraiņu |
| J873867 | anhaben | B1 | indossare | būt mugurā |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J942036 | die Recherche | B1 | ricerca | izpēte |
| J727371 | lila | B1 | viola | violets |
| J705380 | betreuen | B1 | assistere | aprūpēt |
| J276304 | die Ausfahrt | B1 | uscita | izbrauktuve |
| J728121 | feucht | B1 | umido | mitrs |
| J467040 | das Netzwerk | B1 | rete | tīkls |
| J701531 | operieren | B1 | operare | operēt |
| J422326 | der Bauernhof | B1 | fattoria | lauku sēta |
| J994871 | abwaschen | B1 | lavare i piatti | mazgāt traukus |
| J505015 | abwärts | B1 | verso il basso | lejup |
| J911602 | mailen | B1 | mandare un'e-mail | sūtīt e-pastu |
| J593860 | der Hersteller | B1 | produttore | ražotājs |
| J889137 | der Moderator | B1 | conduttore | vadītājs (raidījuma) |
| J845438 | das Kraftfahrzeug | B1 | autoveicolo | mehāniskais transportlīdzeklis |
| J622105 | das Golfspiel | B1 | partita di golf | golfa spēle |
| J230061 | anschnallen | B1 | allacciare la cintura | piesprādzēties |
| J817578 | abheben | B1 | prelevare | izņemt (naudu) |
| J680344 | das Abonnement | B1 | abbonamento | abonements |
| J827379 | die Reklame | B1 | pubblicità | reklāma |
| J829137 | das Abo | B1 | abbonamento | abonements |
| J491489 | die Ausgabe | B1 | edizione | izdevums |
| J927302 | der Pfleger | B1 | infermiere | kopējs |
| J419495 | die DVD | B1 | DVD | DVD |
| J819058 | waagerecht | B1 | orizzontale | horizontāls |
| J887911 | bloggen | B1 | bloggare | rakstīt blogu |
| J348985 | der Antwortbogen | B1 | foglio delle risposte | atbilžu lapa |
| J924988 | die Migration | B1 | migrazione | migrācija |
| J649091 | voraussichtlich | B1 | presumibilmente | paredzams |
| J710128 | der Akku | B1 | batteria | akumulators |
| J163751 | das Tennis | B1 | tennis | teniss |
| J649729 | die Vermittlung | B1 | mediazione | starpniecība |
| J219848 | wirken | B1 | fare effetto | iedarboties |
| J526126 | abmachen | B1 | concordare | vienoties |
| J713120 | der Bundespräsident | B1 | presidente federale | federālais prezidents |
| J645202 | der Abfalleimer | B1 | cestino | atkritumu tvertne |
| J856296 | der Anrufbeantworter | B1 | segreteria telefonica | automātiskais atbildētājs |
| J379020 | ausschließen | B1 | escludere | izslēgt |
| J149462 | einschließlich | B1 | compreso | ieskaitot |
| J131601 | runterwerfen | B1 | buttare giù | nomest lejā |
| J797807 | die Betriebsrätin | B1 | membro del consiglio aziendale | uzņēmuma padomes locekle |
| J898102 | die Mittelschule | B1 | scuola media | vidusskola |
| J751478 | die Rufnummer | B1 | numero di telefono | tālruņa numurs |
| J730482 | die Theorie | B1 | teoria | teorija |
| J887226 | der Ingenieur | B1 | ingegnere | inženieris |
| J165433 | die Lehrstelle | B1 | posto di apprendistato | mācekļa vieta |
| J606760 | kritisch | B1 | critico | kritisks |
| J120442 | die Realität | B1 | realtà | realitāte |
| J651715 | der Kursleiter | B1 | docente del corso | kursa vadītājs |
| J879735 | hinterher | B1 | dopo | pēc tam |
| J591102 | dekorieren | B1 | decorare | dekorēt |
| J517485 | das Taschentuch | B1 | fazzoletto | kabatlakats |
| J693267 | theoretisch | B1 | teorico | teorētisks |
| J591203 | das Golf | B1 | golf | golfs |
| J686456 | verpflegen | B1 | sfamare | ēdināt |
| J534709 | der Kopierer | B1 | fotocopiatrice | kopētājs |
| J299687 | der Radfahrer | B1 | ciclista | velosipēdists |
| J463741 | das Dessert | B1 | dessert | deserts |
| J528852 | absolut | B1 | assolutamente | absolūti |
| J750199 | die Versichertenkarte | B1 | tessera sanitaria | apdrošināšanas karte |
| J684824 | die Planung | B1 | pianificazione | plānošana |
| J265319 | die Arbeitsstelle | B1 | posto di lavoro | darbavieta |
| J615009 | die Personalien | B1 | generalità | personas dati |
| J526943 | die Überstunde | B1 | ora di straordinario | virsstunda |
| J976096 | regional | B1 | regionale | reģionāls |
| J440141 | sodass | B1 | cosicché | tā ka |
| J139586 | die Milliarde | B1 | miliardo | miljards |
| J658543 | worum | B1 | di che cosa | par ko |
| J255409 | die Jugendherberge | B1 | ostello della gioventù | jauniešu viesnīca |
| J793694 | das Cola | B1 | cola | kola |
| J437441 | spüren | B1 | sentire | sajust |
| J369402 | ernsthaft | B1 | serio | nopietns |
| J731405 | das Smartphone | B1 | smartphone | viedtālrunis |
| J218045 | zukünftig | B1 | futuro | nākotnes |
| J692098 | der Fachmann | B1 | esperto | speciālists |
| J402670 | der Kloß | B1 | gnocco • klimpa | klimpa |
| J579738 | die Förderung | B1 | apoyo | atbalsts |
| J616092 | gewöhnt | B1 | abituato | pieradis |
| J218397 | das Suchtmittel | B1 | sostanza stupefacente | atkarību izraisoša viela |
| J340267 | der Transport | B1 | trasporto | transports |
| J173342 | der Beleg | B1 | ricevuta | čeks |
| J916477 | der Elefant | B1 | elefante | zilonis |
| J809970 | vermissen | B1 | sentire la mancanza | ilgoties |
| J756311 | spätestens | B1 | al più tardi | vēlākais |
| J830835 | der Respekt | B1 | rispetto | cieņa |
| J855488 | der Kontinent | B1 | continente | kontinents |
| J309727 | genehmigen | B1 | approvare | atļaut |
| J266708 | der Spot | B1 | spot | reklāmas klips |
| J368512 | der Mieter | B1 | inquilino | īrnieks |
| J984580 | der Intensivkurs | B1 | corso intensivo | intensīvais kurss |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J399781 | der Mythos | B2 | mito | mīts |
| J502722 | der Karton | B2 | scatola di cartone | kartona kaste |
| J758689 | der Fluch | B2 | maledizione | lāsts |
| J739299 | aufgrund | B2 | a causa di | sakarā ar |
| J799904 | wiederkommen | B2 | tornare | atnākt atpakaļ |
| J211000 | wiedererkennen | B2 | riconoscere | atpazīt |
| J101573 | der Zaun | B2 | recinto | žogs |
| J436363 | hinkriegen | B2 | riuscire | padarīt |
| J714629 | der Berliner | B2 | berlinese | berlīnietis |
| J529928 | der Champion | B2 | campione | čempions |
| J959118 | spirituell | B2 | spirituale | garīgs |
| J762135 | der/das Safe | B2 | cassaforte | seifs |
| J794889 | das Anwesen | B2 | tenuta | muiža |
| J118113 | kooperieren | B2 | cooperare | sadarboties |
| J439912 | ausstehen | B2 | sopportare | ciest |
| J325504 | unsichtbar | B2 | invisibile | neredzams |
| J639010 | das Dynamit | B2 | dinamite | dinamīts |
| J951111 | bedrohlich | B2 | minaccioso | draudīgs |
| J881691 | rumlaufen | B2 | girovagare | staigāt apkārt |
| J360373 | hiermit | B2 | con la presente | ar šo |
| J299116 | pusten | B2 | soffiare | pūst |
| J193174 | winzig | B2 | minuscolo | sīks |
| J755855 | die Ressource | B2 | risorsa | resurss |
| J749038 | die Halluzination | B2 | allucinazione | halucinācija |
| J318594 | erstmal | B2 | prima | vispirms |
| J887335 | weitermachen | B2 | continuare | turpināt |
| J428364 | wehren | B2 | difendersi | aizstāvēties |
| J584939 | der Zwerg | B2 | nano | rūķis |
| J631538 | der Riese | B2 | gigante | milzis |
| J734424 | der Cent | B2 | centesimo | cents |
| J171082 | reingehen | B2 | entrare | ieiet iekšā |
| J203444 | die Legende | B2 | leggenda | leģenda |
| J356220 | offenbaren | B2 | rivelare | atklāt |
| J288052 | das Monster | B2 | mostro | briesmonis |
| J647635 | der Tempel | B2 | tempio | templis |
| J657808 | profitieren | B2 | approfittare | gūt labumu |
| J825536 | die Schenke | B2 | osteria | krogs |
| J264338 | der Zauber | B2 | magia | burvība |
| J129602 | bemerkenswert | B2 | notevole | ievērojams |
| J426851 | zukommen | B2 | avvicinarsi | tuvoties |
| J306448 | der Baseball | B2 | baseball | beisbols |
| J983298 | das Motiv | B2 | movente | motīvs |
| J191047 | selbe | B2 | stesso | tas pats |
| J951675 | der Kumpel | B2 | amico | draugs |
| J388474 | hurra | B2 | urrà | urā |
| J725424 | flehen | B2 | implorare | lūgties |
| J225462 | stellvertretend | B2 | vice | vietnieka |
| J360010 | der Psychiater | B2 | psichiatra | psihiatrs |
| J603407 | der Diener | B2 | servitore | kalps |
| J728210 | der Spion | B2 | spia | spiegs |
| J850485 | englisch | B2 | inglese | angļu |
| J904178 | ruinieren | B2 | rovinare | sabojāt |
| J481820 | wund | B2 | ferito | ievainots |
| J752332 | zufolge | B2 | secondo | saskaņā ar |
| J856190 | wozu | B2 | a che scopo | kam |
| J155827 | der Yankee | B2 | yankee | jenkijs |
| J547076 | die Suche | B2 | ricerca | meklēšana |
| J695550 | verziehen | B2 | storcere | saviebt (seju) |
| J320865 | freigeben | B2 | liberare | atbrīvot |
| J925442 | der Deal | B2 | accordo | darījums |
| J359637 | zart | B2 | tenero | maigs |
| J871639 | der/das Alien | B2 | alieno | citplanētietis |
| J368018 | fertigmachen | B2 | finire | pabeigt |
| J425186 | hinlegen | B2 | posare | nolikt |
| J392346 | der Samurai | B2 | samurai | samurajs |
| J778985 | die Zauberei | B2 | magia | burvestība |
| J411901 | die Flagge | B2 | bandiera | karogs |
| J681109 | physisch | B2 | fisico | fizisks |
| J612458 | die Predigt | B2 | predica | sprediķis |
| J325877 | das Koma | B2 | coma | koma |
| J418761 | flippen | B2 | lanciare una moneta | uzsist (monētu) |
| J664158 | inspirieren | B2 | ispirare | iedvesmot |
| J902523 | der Herrgott | B2 | Signore | Dievs Kungs |
| J691579 | der Teddy | B2 | orsacchiotto | rotaļu lācītis |
| J277453 | das Meeting | B2 | motto | sanāksme |
| J258108 | das Klo | B2 | gabinetto | tualete |
| J201613 | die Mafia | B2 | mafia | mafija |
| J767658 | vorfahren | B2 | fermarsi davanti | piebraukt |
| J337024 | italienisch | B2 | italiano | itāļu |
| J142718 | immerhin | B2 | comunque | tomēr |
| J431591 | die Zeremonie | B2 | cerimonia | ceremonija |
| J748308 | hegen | B2 | nutrire | lolot |
| J862925 | der Dollar | B2 | dollaro | dolārs |
| J736332 | einbringen | B2 | fruttare | ienest |
| J953860 | die Konzentration | B2 | concentrazione | koncentrēšanās |
| J638337 | flirten | B2 | flirtare | flirtēt |
| J397982 | die Wurzel | B2 | radice | sakne |
| J236907 | anfassen | B2 | toccare | pieskarties |
| J839034 | herbringen | B2 | portare qui | atnest šurp |
| J106954 | geheimnisvoll | B2 | misterioso | noslēpumains |
| J125287 | die Wut | B2 | rabbia | niknums |
| J252672 | wollen | B2 | volere | gribēt |
| J994245 | aktivieren | B2 | attivare | aktivizēt |
| J538866 | das Visier | B2 | mirino | tēmeklis |
| J744557 | der Teenager | B2 | adolescente | pusaudzis |
| J655089 | die Witwe | B2 | vedova | atraitne |
| J733917 | infrage | B2 | in discussione | apšaubāms |
| J607019 | der Gestank | B2 | puzza | smirdoņa |
| J283226 | der Geier | B2 | avvoltoio | grifs |
| J555486 | die Ressource | B2 | risorsa • resurss | resurss |
| J280242 | widerfahren | B2 | capitare | notikt (ar kādu) |
| J772421 | ansonsten | B2 | altrimenti | citādi |
| J663368 | die Logik | B2 | logica | loģika |
| J733884 | die Geisel | B2 | ostaggio | ķīlnieks |
| J203715 | psychisch | B2 | psichico | psihisks |
| J929672 | der Leutnant | B2 | tenente | leitnants |
| J538681 | schmuggeln | B2 | contrabbandare | kontrabandēt |
| J187460 | der Rebell | B2 | ribelle | dumpinieks |
| J596729 | weitergeben | B2 | passare | nodot tālāk |
| J334955 | krachen | B2 | schiantarsi | brīkšķēt |
| J409465 | vielmals | B2 | tante | daudzkārt |
| J244196 | das Mail | B2 | e-mail | e-pasts |
| J765272 | aua | B2 | ahi | ai |
| J680216 | der Knast | B2 | galera | cietums |
| J713336 | das Argument | B2 | argomento | arguments |
| J601627 | beinhalten | B2 | contenere | ietvert |
| J956817 | das Tagebuch | B2 | diario | dienasgrāmata |
| J721970 | hiervon | B2 | di questo | no šī |
| J492545 | vorbeikommen | B2 | passare | iegriezties |
| J412870 | aufteilen | B2 | suddividere | sadalīt |
| J686326 | eingreifen | B2 | intervenire | iejaukties |
| J938348 | der Psychopath | B2 | psicopatico | psihopāts |
| J622440 | die Enge | B2 | strettezza | šaurība |
| J615959 | mies | B2 | schifoso | slikts |
| J368341 | der/das Shuttle | B2 | navetta | maršruta transports |
| J465496 | verleihen | B2 | prestare | aizdot |
| J627963 | das Anzeichen | B2 | segno | pazīme |
| J776976 | verschaffen | B2 | procurare | sagādāt |
| J708102 | quietschen | B2 | cigolare | čīkstēt |
| J377225 | anonym | B2 | anonimo | anonīms |
| J448573 | der Jet | B2 | jet | reaktīvā lidmašīna |
| J238260 | der Trank | B2 | pozione | dzēriens |
| J303579 | ausdenken | B2 | inventare | izdomāt |
| J431418 | verschonen | B2 | risparmiare | saudzēt |
| J468910 | das Medium | B2 | medium | medijs |
| J181912 | die Wirklichkeit | B2 | realtà | īstenība |
| J372970 | die Schublade | B2 | cassetto | atvilktne |
| J548548 | der Sektor | B2 | settore | sektors |
| J666558 | technisch | B2 | tecnico | tehnisks |
| J879505 | der Hintern | B2 | sedere | dibens |
| J960617 | anstatt | B2 | invece di | tā vietā |
| J960595 | das Wrack | B2 | relitto | vraks |
| J793125 | definieren | B2 | definire | definēt |
| J606602 | die Sicht | B2 | visibilità | redzamība |
| J349038 | die Kommode | B2 | cassettone | kumode |
| J585038 | der Revolver | B2 | revolver | revolveris |
| J271393 | hierbei | B2 | in questo caso | pie tam |
| J577824 | die Kutsche | B2 | carrozza | kariete |
| J694775 | benommen | B2 | stordito | apdullis |
| J793867 | ausnutzen | B2 | approfittare di | izmantot |
| J854884 | die Phase | B2 | fase | fāze |
| J264013 | ermorden | B2 | assassinare | noslepkavot |
| J203612 | der Italiener | B2 | italiano | itālis |
| J846227 | vorwerfen | B2 | rimproverare | pārmest |
| J588233 | leidenschaftlich | B2 | appassionato • kaislīgs | kaislīgs |
| J388861 | das Gebiss | B2 | dentatura | zobi |
| J131332 | die Abreise | B2 | partenza | aizbraukšana |
| J530668 | wundervoll | B2 | meraviglioso | brīnišķīgs |
| J631924 | entschieden | B2 | deciso | apņēmīgs |
| J483084 | der Terrorist | B2 | terrorista | terorists |
| J366685 | wegnehmen | B2 | togliere | atņemt |
| J430800 | ernennen | B2 | nominare | iecelt |
| J749202 | logisch | B2 | logico | loģisks |
| J736918 | weitergehen | B2 | proseguire | iet tālāk |
| J860001 | irgendwer | B2 | qualcuno | kāds |
| J797586 | wegwerfen | B2 | buttare via | izmest |
| J902738 | rummachen | B2 | pomiciare | skūpstīties |
| J675337 | der Junior | B2 | junior | juniors |
| J946633 | die Trompete | B2 | tromba | trompete |
| J871181 | adoptieren | B2 | adottare | adoptēt |
| J369942 | kommunizieren | B2 | comunicare | sazināties |
| J460183 | die Munition | B2 | munizioni | munīcija |
| J761087 | aufbewahren | B2 | conservare | glabāt |
| J161692 | die Emotion | B2 | emozione | emocija |
| J982409 | moralisch | B2 | morale | morāls |
| J513767 | der Bock | B2 | caprone | āzis |
| J794283 | provozieren | B2 | provocare | provocēt |
| J886228 | kreischen | B2 | strillare | spiegt |
| J373411 | umbringen | B2 | ammazzare | nogalināt |
| J555382 | mexikanisch | B2 | messicano | meksikāņu |
| J904596 | der Flieger | B2 | aereo | lidmašīna |
| J816516 | durchdrehen | B2 | impazzire | zaudēt savaldību |
| J171244 | weiterhin | B2 | ancora | arī turpmāk |
| J474800 | registrieren | B2 | registrare | reģistrēt |
| J529303 | ablaufen | B2 | svolgersi | noritēt |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J788139 | die Wanze | B2 | cimice | blakts |
| J130534 | ihretwegen | B2 | per lei | viņas dēļ |
| J237777 | programmieren | B2 | programmare | programmēt |
| J259361 | der Rebell | B2 | posare | dumpinieks |
| J763071 | der Zivilist | B2 | civile | civiliedzīvotājs |
| J690236 | das Ross | B2 | corcel | zirgs |
| J922704 | anfahren | B2 | investire | uzbraukt |
| J766816 | charmant | B2 | affascinante | burvīgs |
| J903066 | der Abgeordneter | B2 | deputato | deputāts |
| J667095 | wobei | B2 | per cui | pie kam |
| J989893 | hinkommen | B2 | arrivare | nokļūt |
| J358131 | das Nickerchen | B2 | pisolino | snauda |
| J643859 | der Farmer | B2 | agricoltore | fermeris |
| J870429 | aufwachsen | B2 | crescere | uzaugt |
| J883357 | der Henker | B2 | boia | bende |
| J439790 | der Priester | B2 | prete | priesteris |
| J794594 | der Sultan | B2 | sultano | sultāns |
| J836939 | komplex | B2 | complesso | komplekss |
| J363977 | piepen | B2 | suonare | pīkstēt |
| J222765 | das Quartier | B2 | alloggio | mītne |
| J138129 | krass | B2 | pazzesco | krass |
| J974049 | der Stopp | B2 | stop | stop |
| J952211 | vergeben | B2 | perdonare | piedot |
| J972647 | jedermann | B2 | chiunque | ikviens |
| J136424 | griechisch | B2 | greco | grieķu |
| J278345 | auftreiben | B2 | procurarsi | sadabūt |
| J409149 | die Medaille | B2 | medaglia | medaļa |
| J456779 | beichten | B2 | confessare | izsūdzēt grēkus |
| J710760 | simpel | B2 | semplice | vienkāršs |
| J997614 | der Highway | B2 | autostrada | šoseja |
| J957241 | fernhalten | B2 | tenere lontano | turēt pa gabalu |
| J872714 | die Liga | B2 | campionato | līga |
| J318778 | aufwecken | B2 | svegliare | pamodināt |
| J299228 | elektronisch | B2 | elettronico | elektronisks |
| J241506 | verwunden | B2 | ferire | ievainot |
| J582908 | loslegen | B2 | cominciare | ķerties klāt |
| J142885 | der Nachtisch | B2 | dolce | deserts |
| J381991 | auffinden | B2 | ritrovare | atrast |
| J187617 | die Dimension | B2 | dimensione | dimensija |
| J116960 | keinerlei | B2 | nessuno | nekāds |
| J215735 | hinsetzen | B2 | sedersi | apsēsties |
| J441457 | der Araber | B2 | arabo | arābs |
| J887451 | nirgendwohin | B2 | da nessuna parte | nekur |
| J499667 | der Zwang | B2 | costrizione | piespiešana |
| J507658 | aushalten | B2 | sopportare | izturēt |
| J476584 | exzellent | B2 | eccellente | izcils |
| J585479 | pennen | B2 | dormire | gulēt (sarunvalodā) |
| J876091 | schnappen | B2 | afferrare | sagrābt |
| J514379 | ducken | B2 | abbassarsi | pieliekties |
| J614031 | ansonsten | B2 | por lo demás | citādi |
| J783792 | der Eindringling | B2 | serva | iebrucējs |
| J314677 | die Rakete | B2 | razzo | raķete |
| J169189 | die Mutti | B2 | mamma | mammīte |
| J178729 | kassieren | B2 | incassare | iekasēt |
| J174432 | die Story | B2 | storia • stāsts | stāsts |
| J567828 | der/das Level | B2 | livello | līmenis |
| J275602 | mitbekommen | B2 | accorgersi | uztvert |
| J169257 | der Tower | B2 | torre di controllo | vadības tornis |
| J254005 | runter | B2 | giù • lejā | lejā |
| J268660 | vorgehen | B2 | procedere | rīkoties |
| J595394 | loswerden | B2 | sbarazzarsi di | tikt vaļā |
| J431746 | die Lektion | B2 | lezione | mācība |
| J745104 | heutzutage | B2 | oggigiorno | mūsdienās |
| J489219 | aufbringen | B2 | raccogliere | sagādāt |
| J107706 | bunkern | B2 | accumulare | uzkrāt |
| J808739 | unfassbar | B2 | incredibile | neaptverams |
| J616034 | die Reichweite | B2 | portata | sniedzamība |
| J212178 | der Sensor | B2 | sensore | sensors |
| J144502 | der Charme | B2 | fascino | šarms |
| J124346 | wovon | B2 | di che cosa | no kā |
| J870125 | der Check | B2 | controllo | pārbaude |
| J754229 | der/das Kilo | B2 | chilo | kilograms |
| J517019 | hinterlassen | B2 | lasciare | atstāt |
| J368095 | zusammenarbeiten | B2 | collaborare | sadarboties |
| J455183 | der Alkoholiker | B2 | alcolizzato | alkoholiķis |
| J287646 | das Echo | B2 | eco | atbalss |
| J439647 | der Tumor | B2 | tumore | audzējs |
| J879443 | verdecken | B2 | coprire | aizsegt |
| J616181 | vertreiben | B2 | cacciare | padzīt |
| J253726 | albern | B2 | sciocco | muļķīgs |
| J155464 | die Formel | B2 | formula | formula |
| J364543 | der Kommandant | B2 | comandante | komandieris |
| J946776 | das Halloween | B2 | Halloween | Helovīns |
| J709081 | dran | B2 | sopra | klāt |
| J780487 | himmlisch | B2 | celestiale • debešķīgs | debešķīgs |
| J432169 | vereinen | B2 | unire | apvienot |
| J268300 | betteln | B2 | mendicare | ubagot |
| J286506 | der Kater | B2 | gatto maschio | runcis |
| J595440 | erstellen | B2 | creare | izveidot |
| J331438 | beeindrucken | B2 | impressionare | atstāt iespaidu |
| J325455 | hierbleiben | B2 | restare qui | palikt šeit |
| J743397 | der Donut | B2 | ciambella | virtulis |
| J242327 | die Bande | B2 | banda | banda |
| J954680 | abschneiden | B2 | tagliare | nogriezt |
| J897808 | das Motto | B2 | motto | devīze |
| J900237 | das Profil | B2 | profilo | profils |
| J946352 | japanisch | B2 | giapponese | japāņu |
| J267431 | die Patrouille | B2 | pattuglia | patruļa |
| J843952 | deaktivieren | B2 | disattivare | deaktivizēt |
| J125245 | der Pudel | B2 | barboncino | pūdelis |
| J447279 | der Pirat | B2 | pirata | pirāts |
| J304423 | auftauchen | B2 | comparire | parādīties |
| J339503 | der Prinz | B2 | principe | princis |
| J728999 | der Generator | B2 | generatore | ģenerators |
| J557656 | heulen | B2 | piangere | raudāt |
| J667045 | der Astronaut | B2 | astronauta | astronauts |
| J874635 | davonlaufen | B2 | scappare | aizbēgt |
| J145985 | die Fee | B2 | fata | feja |
| J561111 | die Substanz | B2 | sostanza | viela |
| J398403 | herumlaufen | B2 | girare | staigāt apkārt |
| J621961 | wovor | B2 | di che cosa | no kā |
| J551888 | die Ranch | B2 | ranch | rančo |
| J586619 | weglaufen | B2 | scappare | aizbēgt |
| J118591 | der Prophet | B2 | profeta | pravietis |
| J698631 | dreckig | B2 | sporco | netīrs |
| J501041 | der General | B2 | generale | ģenerālis |
| J259382 | vermasseln | B2 | rovinare | sabojāt |
| J253922 | der Gouverneur | B2 | governatore | gubernators |
| J622308 | heimkommen | B2 | tornare a casa | pārnākt mājās |
| J441242 | schwindlig | B2 | stordito | reibonīgs |
| J827577 | der Hit | B2 | successo | hits |
| J259443 | doof | B2 | stupido | stulbs |
| J275806 | woraus | B2 | da che cosa | no kā |
| J322779 | die Funktion | B2 | funzione | funkcija |
| J150663 | der Ermittler | B2 | investigatore | izmeklētājs |
| J135686 | derzeit | B2 | attualmente | pašlaik |
| J950316 | der Engel | B2 | angelo | eņģelis |
| J775834 | der Scherz | B2 | scherzo | joks |
| J601032 | verloren | B2 | perso | pazudis |
| J561325 | leidenschaftlich | B2 | appassionato | kaislīgs |
| J663333 | weggehen | B2 | andarsene | aiziet |
| J450705 | der Herzog | B2 | duca | hercogs |
| J961574 | reinlegen | B2 | fregare | piemānīt |
| J893032 | aufbauen | B2 | costruire | uzbūvēt |
| J258277 | ausrasten | B2 | perdere le staffe | zaudēt savaldību |
| J666680 | keineswegs | B2 | per niente | nekādā ziņā |
| J658529 | der/das Dschungel | B2 | giungla | džungļi |
| J809765 | der Mandant | B2 | cliente • klients | klients (advokāta) |
| J115614 | entfernt | B2 | lontano | attāls |
| J740790 | die Sicht | B2 | contenere | redzamība |
| J427807 | der Euro | B2 | euro | eiro |
| J427660 | pinkeln | B2 | macinino | čurāt |
| J524475 | die Zigarre | B2 | sigaro | cigārs |
| J226070 | der Flecken | B2 | macchia | traips |
| J358446 | quasi | B2 | quasi | tā teikt |
| J116582 | der Klient | B2 | cliente | klients |
| J705633 | die Strategie | B2 | strategia | stratēģija |
| J910015 | eklig | B2 | schifoso | pretīgs |
| J173668 | der Chauffeur | B2 | autista | šoferis |
| J278925 | der Diamant | B2 | diamante | dimants |
| J526355 | beeindruckt | B2 | colpito | iespaidots |
| J783181 | kontaktieren | B2 | contattare | sazināties |
| J418699 | der Abschaum | B2 | feccia | padibenes |
| J292656 | bluffen | B2 | bluffare | blefot |
| J856238 | der Hai | B2 | squalo | haizivs |
| J108325 | liebevoll | B2 | affettuoso • mīlošs | mīlošs |
| J223818 | verbannen | B2 | bandire | izraidīt |
| J823254 | woanders | B2 | altrove | kaut kur citur |
| J707575 | die Autopsie | B2 | autopsia | autopsija |
| J617337 | wegschicken | B2 | mandare via | aizsūtīt prom |
| J655857 | besorgt | B2 | preoccupato | norūpējies |
| J238149 | zufolge | B2 | según | saskaņā ar |
| J502907 | bewusstlos | B2 | privo di sensi | bezsamaņā |
| J459716 | fesseln | B2 | legare | sasiet |
| J425497 | ausrauben | B2 | rapinare | aplaupīt |
| J687492 | womit | B2 | con che cosa | ar ko |
| J534668 | nachsehen | B2 | controllare | pārbaudīt |
| J333749 | der Abzug | B2 | detrazione | atvilkšana |
| J111810 | dahinter | B2 | dietro | aiz tā |
| J417259 | durchsuchen | B2 | perquisire | pārmeklēt |
| J817026 | die Invasion | B2 | invasione | iebrukums |
| J241199 | der Informant | B2 | informatore | informators |
| J373471 | hilfreich | B2 | utile | noderīgs |
| J407571 | der Kommissar | B2 | commissario | komisārs |
| J901477 | die Perle | B2 | perla | pērle |
| J773651 | die Version | B2 | versione | versija |
| J411929 | dastehen | B2 | stare lì | stāvēt |
| J653275 | drauf | B2 | sopra | virsū |
| J558183 | wimmern | B2 | piagnucolare | vaidēt |
| J439822 | der Segen | B2 | benedizione | svētība |
| J307047 | der Impuls | B2 | impulso | impulss |
| J852076 | besagen | B2 | significare | nozīmēt |
| J688110 | armselig | B2 | misero | nožēlojams |
| J913527 | klappern | B2 | sferragliare | klabēt |
| J526325 | ticken | B2 | ticchettare | tikšķēt |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J463568 | medizinisch | B2 | medico | medicīnisks |
| J700322 | umlegen | B2 | spostare | nolikt (citādi) |
| J866031 | der Bursche | B2 | ragazzo | puisis |
| J806202 | die Info | B2 | info | informācija |
| J754997 | das Pony | B2 | pony | ponijs |
| J877312 | entspannen | B2 | rilassarsi | atslābināties |
| J188952 | der Kardinal | B2 | cardinale | kardināls |
| J701841 | der Baron | B2 | barone | barons |
| J825595 | die Zelle | B2 | cella | kamera |
| J595462 | antik | B2 | antico | antīks |
| J705077 | rausholen | B2 | tirare fuori | izvilkt ārā |
| J655549 | der Transporter | B2 | furgone | furgons |
| J197992 | schnallen | B2 | capire | saprast (sarunvalodā) |
| J264726 | die Vision | B2 | visione | vīzija |
| J489868 | homosexuell | B2 | omosessuale | homoseksuāls |
| J160930 | widerfahren | B2 | capitare • notikt | notikt (ar kādu) |
| J962612 | scannen | B2 | scansionare | skenēt |
| J808730 | der Sumpf | B2 | palude | purvs |
| J862037 | hoffnungslos | B2 | disperato | bezcerīgs |
| J695765 | erschaffen | B2 | creare | radīt |
| J258608 | beim | B2 | presso il | pie (bei + dem) |
| J686581 | das Zeug | B2 | roba | lietas |
| J169805 | eiskalt | B2 | gelido | ledusauksts |
| J886650 | das Meeting | B2 | riunione | sanāksme |
| J103987 | auftreiben | B2 | generale | sadabūt |
| J105440 | die Folter | B2 | tortura | spīdzināšana |
| J327685 | die Korrektur | B2 | correzione | labojums |
| J813768 | der Wahnsinn | B2 | follia | neprāts |
| J303886 | biologisch | B2 | biologico | bioloģisks |
| J702458 | dramatisch | B2 | drammatico | dramatisks |
| J247437 | der Master | B2 | master | maģistra grāds |
| J205117 | der Abdruck | B2 | impronta | nospiedums |
| J379610 | ohnehin | B2 | comunque | tā kā tā |
| J646069 | mittlerweile | B2 | nel frattempo | pa to laiku |
| J505123 | die Magd | B2 | serva | kalpone |
| J720592 | sacht | B2 | piano | viegli |
| J466970 | ausliefern | B2 | consegnare | izdot |
| J439544 | angucken | B2 | guardare | apskatīt |
| J970311 | russisch | B2 | russo | krievu |
| J601847 | die Story | B2 | storia | stāsts |
| J888491 | erstechen | B2 | pugnalare | nodurt |
| J208382 | der Premierminister | B2 | primo ministro | premjerministrs |
| J704513 | kreischen | B2 | schiantarsi | spiegt |
| J412534 | der Bischof | B2 | vescovo | bīskaps |
| J218466 | die Ehrlichkeit | B2 | onestà | godīgums |
| J135645 | genetisch | B2 | genetico | ģenētisks |
| J804180 | das Kompliment | B2 | complimento | kompliments |
| J443775 | bedauerlich | B2 | deplorevole | nožēlojams |
| J446753 | der Pfeil | B2 | freccia | bulta |
| J993891 | die Melodie | B2 | melodia | melodija |
| J646046 | verdorben | B2 | guasto | sabojāts |
| J146729 | evakuieren | B2 | evacuare | evakuēt |
| J831671 | letztendlich | B2 | alla fine • galu galā | galu galā |
| J311802 | der Football | B2 | football americano | amerikāņu futbols |
| J476167 | die Suite | B2 | suite | luksusnumurs |
| J354234 | der Knecht | B2 | servo | kalps |
| J172265 | der Altar | B2 | altare | altāris |
| J450140 | der Kaiser | B2 | imperatore | ķeizars |
| J866343 | katholisch | B2 | cattolico | katolisks |
| J986324 | auffliegen | B2 | essere scoperto | tikt atklātam |
| J310639 | ansetzen | B2 | fissare | noteikt (laiku) |
| J223154 | der Jeep | B2 | jeep | džips |
| J764990 | das Ego | B2 | ego | ego |
| J265352 | der Papa | B2 | papà | tētis |
| J268590 | das Segel | B2 | vela | bura |
| J166610 | der Japaner | B2 | giapponese | japānis |
| J749040 | spendieren | B2 | offrire | izmaksāt |
| J321983 | der Komplize | B2 | complice | līdzdalībnieks |
| J834970 | das Casino | B2 | casinò | kazino |
| J579910 | abhauen | B2 | filarsela | aizlaisties |
| J290659 | die Dankbarkeit | B2 | gratitudine | pateicība |
| J275441 | die Mama | B2 | mamma | mamma |
| J904342 | die Kompanie | B2 | compagnia | rota |
| J976273 | taugen | B2 | valere | derēt |
| J454393 | losgehen | B2 | cominciare | sākties |
| J683593 | die Crew | B2 | equipaggio | apkalpe |
| J852909 | weiterleben | B2 | continuare a vivere | dzīvot tālāk |
| J714916 | lutschen | B2 | succhiare | sūkāt |
| J139228 | der Kurier | B2 | corriere | kurjers |
| J269419 | christlich | B2 | cristiano | kristīgs |
| J462205 | auslassen | B2 | tralasciare | izlaist |
| J285544 | durchziehen | B2 | portare a termine | novest līdz galam |
| J119558 | der Baseball | B2 | terrorista | beisbols |
| J102855 | erstatten | B2 | rimborsare | atlīdzināt |
| J787813 | der Eindringling | B2 | intruso | iebrucējs |
| J345384 | himmlisch | B2 | celestiale | debešķīgs |
| J869892 | die Pasta | B2 | pasta | pasta (makaroni) |
| J778663 | zerbrechen | B2 | rompersi | saplīst |
| J586915 | der Boss | B2 | capo | boss |
| J260276 | der Therapeut | B2 | terapeuta | terapeits |
| J152453 | der Wal | B2 | balena | valis |
| J294904 | der Thron | B2 | trono | tronis |
| J341252 | der Drink | B2 | drink | dzēriens |
| J208988 | segnen | B2 | benedire | svētīt |
| J556031 | beschneiden | B2 | potare | apgriezt |
| J129433 | der Schurke | B2 | furfante | nelietis |
| J793803 | misstrauisch | B2 | diffidente • neuzticīgs | neuzticīgs |
| J481215 | der Fang | B2 | pescato | loms |
| J720918 | abgefahren | B2 | pazzesco | traks (sarunvalodā) |
| J382635 | abwischen | B2 | pulire | noslaucīt |
| J449571 | obdachlos | B2 | senzatetto | bezpajumtnieks |
| J470695 | erneut | B2 | di nuovo | atkal |
| J388126 | die Einsamkeit | B2 | solitudine | vientulība |
| J310491 | der Zugriff | B2 | accesso | piekļuve |
| J366488 | der Look | B2 | look | izskats |
| J393149 | hierherkommen | B2 | venire qui | atnākt šurp |
| J454531 | das Tausend | B2 | mille | tūkstotis |
| J932580 | zuschlagen | B2 | colpire | iesist |
| J274461 | der Brite | B2 | britannico | brits |
| J211857 | der Kommunist | B2 | comunista | komunists |
| J715414 | der/das Radar | B2 | radar | radars |
| J896965 | besoffen | B2 | ubriaco | piedzēries |
| J544220 | die Klippe | B2 | scogliera | klints |
| J142299 | durchgeknallt | B2 | pazzo | sajucis |
| J916132 | die Perspektive | B2 | prospettiva | perspektīva |
| J377144 | lausig | B2 | pessimo | nožēlojams |
| J701076 | tragisch | B2 | tragico | traģisks |
| J891674 | der Tiger | B2 | tigre | tīģeris |
| J168513 | erstklassig | B2 | di prima classe | pirmklasīgs |
| J979037 | sichergehen | B2 | accertarsi | pārliecināties |
| J891209 | vornehm | B2 | distinto | cēls |
| J711017 | zuliebe | B2 | per amore di | kāda labad |
| J566806 | die Option | B2 | opzione | iespēja |
| J923357 | zusammenbrechen | B2 | crollare | sabrukt |
| J693479 | ergehen | B2 | andare | klāties |
| J824227 | anstarren | B2 | fissare | blenzt |
| J825997 | die Drohne | B2 | drone | drons |
| J260776 | der Ranger | B2 | ranger | mežsargs |
| J866735 | hinsehen | B2 | guardare | paskatīties |
| J442577 | der Zauberer | B2 | mago • burvis | burvis |
| J354922 | vorgeben | B2 | fingere | izlikties |
| J774204 | die Prinzessin | B2 | principessa | princese |
| J426169 | der Cowboy | B2 | cowboy | kovbojs |
| J168635 | das Quartier | B2 | intervenire | mītne |
| J574966 | anschreien | B2 | urlare contro | uzkliegt |
| J651511 | zusammenhalten | B2 | restare uniti | turēties kopā |
| J975012 | vergraben | B2 | seppellire | aprakt |
| J727704 | der Angreifer | B2 | aggressore | uzbrucējs |
| J353839 | der Reiz | B2 | fascino | pievilcība |
| J242594 | der Roboter | B2 | robot | robots |
| J773613 | West | B2 | ovest | rietumi |
| J897971 | der Produzent | B2 | produttore | producents |
| J299858 | einmalig | B2 | unico | vienreizējs |
| J308834 | der Pool | B2 | piscina | baseins |
| J154833 | die Pest | B2 | peste | mēris |
| J194391 | der Wurm | B2 | verme | tārps |
| J878587 | der Highway | B2 | autostrada • šoseja | šoseja |
| J532899 | eigenartig | B2 | strano | savāds |
| J543890 | hinbringen | B2 | portare | aiznest |
| J794054 | der Anblick | B2 | vista | skats |
| J715425 | mitspielen | B2 | partecipare | spēlēt līdzi |
| J319197 | zerrissen | B2 | strappato | saplēsts |
| J228674 | wiehern | B2 | nitrire | zviegt |
| J788478 | die Heirat | B2 | matrimonio | laulības |
| J181362 | hingehen | B2 | cattivo | aiziet turp |
| J598378 | staatlich | B2 | statale | valsts |
| J887276 | aufsteigen | B2 | salire | pacelties |
| J256564 | fies | B2 | cattivo | nejauks |
| J412633 | ahnen | B2 | presagire | nojaust |
| J190594 | das Experiment | B2 | esperimento | eksperiments |
| J589955 | das Attentat | B2 | attentato | atentāts |
| J268398 | verstorben | B2 | defunto | miris |
| J255277 | bewaffnen | B2 | armare | apbruņot |
| J413587 | hingehen | B2 | andarci | aiziet turp |
| J320369 | aufdecken | B2 | scoprire | atklāt |
| J991716 | der Anhang | B2 | allegato | pielikums |
| J556836 | bestens | B2 | benissimo | vislabāk |
| J483197 | auffangen | B2 | afferrare | noķert |
| J282110 | verfluchen | B2 | maledire | nolādēt |
| J875109 | die Wende | B2 | svolta | pagrieziens |
| J494411 | apropos | B2 | a proposito | starp citu |
| J144606 | die Staffel | B2 | stagione | sezona (seriāla) |
| J339457 | schwindlig | B2 | mareado | reibonīgs |
| J649090 | involvieren | B2 | coinvolgere | iesaistīt |
| J671369 | runterkommen | B2 | scendere | nokāpt lejā |
| J921294 | hochgehen | B2 | esplodere | uzsprāgt |
| J394760 | professionell | B2 | professionale | profesionāls |
| J703257 | ausleihen | B2 | prendere in prestito | aizņemties |
| J233229 | primitiv | B2 | primitivo | primitīvs |
| J919359 | der Clown | B2 | pagliaccio | klauns |
| J697198 | riskant | B2 | rischioso | riskants |
| J333691 | definitiv | B2 | definitivamente | noteikti |
| J886270 | das Geschrei | B2 | urla | kliegšana |
| J745405 | amerikanisch | B2 | americano | amerikāņu |
| J470165 | der Schuft | B2 | mascalzone | nelietis |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J899852 | verflucht | B2 | maledetto | nolādēts |
| J242630 | das Turnier | B2 | torneo | turnīrs |
| J620969 | naiv | B2 | ingenuo | naivs |
| J355909 | die Frequenz | B2 | frequenza | frekvence |
| J783248 | schnattern | B2 | chiacchierare | pļāpāt |
| J582768 | fertigmachen | B2 | terminar | pabeigt |
| J844553 | nervig | B2 | fastidioso | kaitinošs |
| J173679 | der Liebhaber | B2 | amante | mīlētājs |
| J618251 | herausfinden | B2 | scoprire | noskaidrot |
| J855735 | sicherstellen | B2 | assicurare | nodrošināt |
| J141968 | letztendlich | B2 | alla fine | galu galā |
| J929784 | die Episode | B2 | episodio | sērija |
| J599301 | rauskommen | B2 | uscire | iznākt ārā |
| J175188 | antun | B2 | fare | nodarīt |
| J740999 | das Set | B2 | set | komplekts |
| J301654 | enorm | B2 | enorme | milzīgs |
| J554383 | der Verlass | B2 | affidabilità | paļaušanās |
| J645941 | das Autogramm | B2 | autografo • autogrāfs | autogrāfs |
| J447642 | die Sirene | B2 | sirena | sirēna |
| J470459 | das Dinner | B2 | cena | vakariņas |
| J609816 | klassisch | B2 | classico | klasisks |
| J654092 | irgendetwas | B2 | qualcosa | kaut kas |
| J748665 | der Kater | B2 | gato macho | runcis |
| J964990 | festnehmen | B2 | arrestare | aizturēt |
| J500658 | wissenschaftlich | B2 | scientifico | zinātnisks |
| J255998 | widerstehen | B2 | resistere | pretoties |
| J633274 | die Division | B2 | divisione | divīzija |
| J747277 | betreten | B2 | entrare in | ieiet |
| J499163 | einfangen | B2 | catturare | noķert |
| J763581 | das Komitee | B2 | comitato | komiteja |
| J509545 | auflegen | B2 | riattaccare | nolikt klausuli |
| J410617 | absehen | B2 | prevedere | paredzēt |
| J612682 | die Kombination | B2 | combinazione | kombinācija |
| J717776 | krachen | B2 | estrellarse | brīkšķēt |
| J782729 | der Helikopter | B2 | elicottero | helikopters |
| J223391 | chinesisch | B2 | cinese | ķīniešu |
| J763522 | drunter | B2 | sotto | apakšā |
| J634497 | hopp | B2 | op | hop |
| J801962 | zurecht | B2 | a ragione | pareizi |
| J338310 | zueinander | B2 | l'uno verso l'altro | vienam pret otru |
| J770862 | herrje | B2 | oddio | ak vai |
| J852240 | magisch | B2 | magico | maģisks |
| J804629 | nochmal | B2 | ancora una volta | vēlreiz |
| J107842 | entgehen | B2 | sfuggire | izvairīties |
| J968011 | die Mission | B2 | missione | misija |
| J316994 | misstrauisch | B2 | diffidente | neuzticīgs |
| J210938 | die Statue | B2 | statua | statuja |
| J267741 | das Motel | B2 | motel | motelis |
| J910516 | das Budget | B2 | budget | budžets |
| J254263 | aufsuchen | B2 | andare a trovare | apmeklēt |
| J300309 | die Website | B2 | sito web | tīmekļa vietne |
| J169528 | die Bestie | B2 | bestia | zvērs |
| J522695 | das Universum | B2 | universo | Visums |
| J600456 | diesmal | B2 | questa volta | šoreiz |
| J505591 | reinlassen | B2 | far entrare | ielaist |
| J158725 | der/das Tattoo | B2 | tatuaggio | tetovējums |
| J127952 | der Senator | B2 | senatore | senators |
| J879283 | reichlich | B2 | abbondante | bagātīgs |
| J530269 | einbauen | B2 | installare | iebūvēt |
| J990042 | wegtreten | B2 | rompere le righe | atkāpties |
| J899050 | der Inspektor | B2 | ispettore | inspektors |
| J330238 | unterliegen | B2 | soccombere | zaudēt |
| J880276 | recherchieren | B2 | fare ricerche | pētīt |
| J290397 | die Ewigkeit | B2 | eternità | mūžība |
| J301314 | hierhin | B2 | qui | šurp |
| J568959 | anderthalb | B2 | uno e mezzo | pusotra |
| J872530 | andermal | B2 | un'altra volta | citreiz |
| J501302 | irgend | B2 | qualche | kaut |
| J626608 | worauf | B2 | su che cosa | uz ko |
| J432297 | flirten | B2 | coquetear | flirtēt |
| J252376 | weswegen | B2 | perché | kāpēc |
| J914200 | der Aufstand | B2 | rivolta | sacelšanās |
| J788834 | klammern | B2 | aggrapparsi | pieķerties |
| J793367 | der Zauberer | B2 | mago | burvis |
| J277990 | futtern | B2 | mangiare | ēst (sarunvalodā) |
| J714790 | das Archiv | B2 | archivio | arhīvs |
| J313028 | sexuell | B2 | sessuale | seksuāls |
| J262374 | wonach | B2 | che cosa | pēc kā |
| J867369 | der Graf | B2 | conte | grāfs |
| J454413 | der Zentimeter | B2 | centimetro | centimetrs |
| J996915 | das Exemplar | B2 | esemplare | eksemplārs |
| J713257 | der Kaiser | B2 | emperador | ķeizars |
| J750225 | hinfahren | B2 | andarci | aizbraukt turp |
| J671586 | liebevoll | B2 | affettuoso | mīlošs |
| J198059 | der Bandit | B2 | bandito | bandīts |
| J325614 | der Applaus | B2 | applauso | aplausi |
| J854221 | vorbeischauen | B2 | fare un salto | ienākt ciemos |
| J413110 | irisch | B2 | irlandese | īru |
| J498969 | irgendjemand | B2 | qualcuno | kāds |
| J925404 | offensichtlich | B2 | evidentemente | acīmredzami |
| J992534 | antreten | B2 | assumere | stāties (amatā) |
| J679982 | anvertrauen | B2 | affidare | uzticēt |
| J495081 | bewirken | B2 | provocare | panākt |
| J208145 | der Amerikaner | B2 | americano | amerikānis |
| J908669 | schiefgehen | B2 | andare storto | neizdoties |
| J605149 | der Status | B2 | status | statuss |
| J943840 | das Outfit | B2 | look | tērps |
| J856992 | der Raub | B2 | rapina | laupīšana |
| J737405 | die Kreatur | B2 | creatura | radījums |
| J553488 | das Finale | B2 | finale | fināls |
| J388307 | der Herrscher | B2 | sovrano | valdnieks |
| J676147 | das Pfund | B2 | libbra | mārciņa |
| J400850 | die Chemikalie | B2 | sostanza chimica | ķīmiska viela |
| J245487 | der Assistent | B2 | assistente | asistents |
| J877830 | basieren | B2 | basarsi | balstīties |
| J450840 | psychologisch | B2 | psicologico | psiholoģisks |
| J738965 | futtern | B2 | mafia | ēst (sarunvalodā) |
| J739488 | die Unschuld | B2 | innocenza | nevainība |
| J303063 | die Ausschau | B2 | vedetta | raudzīšanās |
| J630153 | der Spinner | B2 | matto | trakulis |
| J545403 | die Heiligkeit | B2 | santità | svētums |
| J459128 | die Chemikalie | B2 | sustancia química | ķīmiska viela |
| J343072 | der Whisky | B2 | whisky | viskijs |
| J510678 | das Kokain | B2 | cocaina | kokaīns |
| J494266 | die Parade | B2 | parata | parāde |
| J569708 | die Meile | B2 | miglio | jūdze |
| J253710 | der Gewinner | B2 | vincitore | uzvarētājs |
| J820184 | plagen | B2 | tormentare | mocīt |
| J840795 | klarmachen | B2 | chiarire | izskaidrot |
| J851790 | der Feigling | B2 | codardo | gļēvulis |
| J316046 | der Marsch | B2 | marcia | maršs |
| J690661 | das Biest | B2 | bestia | zvērs |
| J213888 | klauen | B2 | rubare | zagt |
| J887171 | vormachen | B2 | mostrare | parādīt priekšā |
| J645061 | der Admiral | B2 | ammiraglio | admirālis |
| J460307 | das Timing | B2 | tempismo | laika izvēle |
| J147787 | aufsetzen | B2 | mettere | uzlikt |
| J849687 | bereithalten | B2 | tenere pronto | turēt gatavībā |
| J400370 | hinrichten | B2 | giustiziare | sodīt ar nāvi |
| J400685 | der Ausbruch | B2 | evasione | izlaušanās |
| J140450 | quitt | B2 | pari | kvit |
| J516479 | der Butler | B2 | maggiordomo | sulainis |
| J872713 | einjagen | B2 | incutere | iedvest (bailes) |
| J146227 | sehnen | B2 | desiderare | ilgoties |
| J182642 | der Single | B2 | single | neprecēts cilvēks |
| J140980 | ausfindig | B2 | rintracciare | atrodams (ausfindig machen) |
| J393636 | weltweit | B2 | in tutto il mondo | pasaulē |
| J463955 | talentiert | B2 | talentuoso | talantīgs |
| J752614 | der Wolf | B2 | lupo | vilks |
| J359351 | erstaunlich | B2 | sorprendente | pārsteidzošs |
| J718921 | engagieren | B2 | ingaggiare | angažēt |
| J869281 | voreilig | B2 | affrettato | pārsteidzīgs |
| J291664 | britisch | B2 | britannico | britu |
| J375780 | wegkommen | B2 | andare via | tikt prom |
| J294294 | zehn | B2 | dieci | desmit |
| J708637 | das Ross | B2 | destriero | zirgs |
| J996958 | der Krach | B2 | rumore | troksnis |
| J170059 | davonkommen | B2 | cavarsela | izsprukt |
| J394608 | die Allianz | B2 | alleanza | alianse |
| J414850 | der Orden | B2 | onorificenza | ordenis |
| J881026 | die Folter | B2 | cliente | spīdzināšana |
| J979337 | soweit | B2 | per quanto | ciktāl |
| J310468 | schwedisch | B2 | svedese | zviedru |
| J563244 | verfehlen | B2 | mancare | netrāpīt |
| J738816 | spanisch | B2 | spagnolo | spāņu |
| J163940 | die Uhrzeit | B2 | ora | pulksteņa laiks |
| J993096 | ausbrechen | B2 | evadere | izbēgt |
| J252424 | das Angesicht | B2 | volto | seja |
| J463618 | vorerst | B2 | per ora | pagaidām |
| J662432 | der Kram | B2 | roba | krāmi |
| J334575 | nee | B2 | no | nē |
| J369550 | der Schwachkopf | B2 | idiota | muļķis |
| J864891 | lesbisch | B2 | lesbica | lesbisks |
| J698582 | ausreden | B2 | finire di parlare | izrunāties |
| J866975 | wiederhaben | B2 | riavere | dabūt atpakaļ |
| J692425 | rammen | B2 | speronare | ietriekties |
| J278090 | pur | B2 | puro | tīrs |
| J350753 | benennen | B2 | denominare | nosaukt |
| J205985 | eiskalt | B2 | helado | ledusauksts |
| J809176 | anheuern | B2 | ingaggiare | nolīgt |
| J497145 | der Standort | B2 | posizione | atrašanās vieta |
| J852748 | egoistisch | B2 | egoista | egoistisks |
| J994965 | nachkommen | B2 | seguire | nākt pakaļ |
| J672692 | die Auszeit | B2 | pausa | pārtraukums |
| J751149 | igitt | B2 | che schifo | fui |
| J462852 | infizieren | B2 | infettare | inficēt |
| J926680 | rauslassen | B2 | far uscire | izlaist ārā |
| J639106 | ausprobieren | B2 | provare | izmēģināt |
| J364318 | spendieren | B2 | offrire • izmaksāt | izmaksāt |
| J371153 | durchstehen | B2 | superare | izturēt |
| J878471 | die Galaxie | B2 | galassia | galaktika |
| J851660 | der Dolch | B2 | pugnale | duncis |
| J950587 | pinkeln | B2 | fare pipì | čurāt |
| J953875 | der Ritter | B2 | cavaliere | bruņinieks |
| J923355 | die Geisel | B2 | concentrazione | ķīlnieks |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J595683 | der Teufel | B2 | diavolo | velns |
| J687576 | der Freak | B2 | strambo | dīvainis |
| J233549 | der Knabe | B2 | ragazzo | zēns |
| J518031 | das Schicksal | B2 | destino | liktenis |
| J735995 | der Krieger | B2 | guerriero | karotājs |
| J250197 | massiv | B2 | massiccio | masīvs |
| J247176 | mitfahren | B2 | andare con | braukt līdzi |
| J949200 | anspannen | B2 | tendere | sasprindzināt |
| J975798 | zur | B2 | alla | uz (zu + der) |
| J750653 | der Herzinfarkt | B2 | infarto | infarkts |
| J717480 | vorsprechen | B2 | fare un provino | noklausīties (aktierim) |
| J974693 | verhungern | B2 | morire di fame | nomirt badā |
| J578166 | der Schwachsinn | B2 | stupidaggine | muļķības |
| J469723 | neidisch | B2 | invidioso | skaudīgs |
| J648355 | der Franzose | B2 | francese | francūzis |
| J970297 | die Villa | B2 | villa | villa |
| J898629 | der Anfall | B2 | attacco | lēkme |
| J481420 | beeindruckend | B2 | impressionante | iespaidīgs |
| J660286 | das Autogramm | B2 | autografo | autogrāfs |
| J423794 | der Chinese | B2 | cinese | ķīnietis |
| J561386 | der Besitz | B2 | possesso | īpašums |
| J555603 | schubsen | B2 | spingere | pagrūst |
| J185997 | die Nachbarschaft | B2 | vicinato | apkaime |
| J663745 | einzigartig | B2 | unico | unikāls |
| J486304 | der Knall | B2 | botto | blīkšķis |
| J561810 | sicherlich | B2 | sicuramente | noteikti |
| J502482 | die Karre | B2 | macinino | vecs auto |
| J508857 | die Depression | B2 | depressione | depresija |
| J595552 | identisch | B2 | identico | identisks |
| J784135 | heikel | B2 | delicato | delikāts |
| J490193 | untergehen | B2 | affondare | nogrimt |
| J812220 | runter | B2 | giù | lejā |
| J277521 | der Coach | B2 | allenatore | treneris |
| J925336 | stattdessen | B2 | invece | tā vietā |
| J931470 | der Albtraum | B2 | incubo | murgs |
| J788517 | ungern | B2 | malvolentieri | negribīgi |
| J505427 | ausrechnen | B2 | calcolare | aprēķināt |
| J585626 | hinweg | B2 | sopra | pāri |
| J271226 | der Vetter | B2 | cugino | brālēns |
| J409510 | gigantisch | B2 | gigantesco | gigantisks |
| J222082 | die Zivilisation | B2 | civiltà | civilizācija |
| J648196 | pervers | B2 | perverso | perverss |
| J355293 | rauskriegen | B2 | scoprire | izdibināt |
| J292793 | kichern | B2 | ridacchiare | ķiķināt |
| J141282 | reinziehen | B2 | tirare dentro | ievilkt |
| J265877 | das Schwert | B2 | spada | zobens |
| J215280 | rausgehen | B2 | uscire | iziet ārā |
| J928205 | arabisch | B2 | arabo | arābu |
| J671621 | wiedergutmachen | B2 | rimediare | izlabot |
| J202148 | woran | B2 | a che cosa | pie kā |
| J810788 | stundenlang | B2 | per ore | stundām ilgi |
| J768794 | der Trip | B2 | viaggio | brauciens |
| J204913 | der Mandant | B2 | cliente | klients (advokāta) |
| J564257 | ausflippen | B2 | dare di matto | zaudēt savaldību |
| J684449 | das Privileg | B2 | privilegio | privilēģija |
| J270523 | der Jude | B2 | ebreo | ebrejs |
| J440656 | die Veranda | B2 | veranda | veranda |
| J719507 | reinkommen | B2 | entrare | ienākt |
