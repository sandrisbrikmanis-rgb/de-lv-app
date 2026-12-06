# UZDEVUMS: grieķu (GR) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/gr.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — GRIEĶU (GR).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Standarta jaunā grieķu valoda, monotoniskā rakstība. Lietvārds BEZ artikla; darbības vārds — 1. personas vienskaitļa tagadne (γράφω). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J328449 | ausmachen | A1 | σβήνω | izslēgt |
| J835418 | die Woche | A1 | εβδομάδα | nedēļa |
| J273862 | zahlen | A1 | πληρώνω | maksāt |
| J250605 | das Studium | A1 | σπουδές | studijas |
| J676912 | der Arbeitsplatz | A1 | θέση εργασίας | darbavieta |
| J268360 | abfliegen | A1 | απογειώνομαι | izlidot |
| J639074 | das Geburtsjahr | A1 | έτος γέννησης | dzimšanas gads |
| J758678 | das Einzelzimmer | A1 | μονόκλινο δωμάτιο | vienvietīgs numurs |
| J175671 | das Doppelzimmer | A1 | δίκλινο δωμάτιο | divvietīgs numurs |
| J841198 | plus | A1 | συν • plus | plus |
| J772184 | der/die Erwachsene | A1 | ενήλικας | pieaugušais |
| J854669 | das Ausland | A1 | εξωτερικό | ārzemes |
| J311479 | duschen | A1 | κάνω ντους | iet dušā |
| J743991 | hallo | A1 | γεια | sveiki |
| J277951 | wohnen | A1 | μένω | dzīvot |
| J621899 | die Ansage | A1 | ανακοίνωση | paziņojums |
| J425990 | mitkommen | A1 | έρχομαι μαζί | nākt līdzi |
| J187926 | das Fahrrad | A1 | ποδήλατο | velosipēds |
| J628691 | die Entschuldigung | A1 | συγγνώμη | atvainošanās |
| J292426 | einkaufen | A1 | ψωνίζω | iepirkties |
| J125995 | man | A1 | κανείς | (vispārīgs teikuma priekšmets) |
| J465896 | die Aussage | A1 | δήλωση | apgalvojums |
| J954104 | Mexiko | A1 | Μεξικό | Meksika |
| J219345 | der Mexikaner | A1 | Μεξικανός | meksikānis |
| J308038 | mitbringen | A1 | φέρνω μαζί | atnest līdzi |
| J525591 | geschlossen | A1 | κλειστό | slēgts |
| J469928 | minus | A1 | μείον | mīnus |
| J894274 | circa | A1 | περίπου | apmēram |
| J800021 | woher | A1 | από πού | no kurienes |
| J947735 | wohin | A1 | πού | uz kurieni |
| J800740 | die Praxis | A1 | ιατρείο | ārsta prakse |
| J747158 | die Papiere | A1 | χαρτιά | dokumenti |
| J238935 | die Auskunft | A1 | πληροφορία | uzziņa |
| J604686 | wir | A1 | εμείς | mēs |
| J330139 | die Freizeit | A1 | ελεύθερος χρόνος | brīvais laiks |
| J105602 | die Hausaufgabe | A1 | εργασία για το σπίτι | mājasdarbs |
| J166370 | wunderbar | A1 | υπέροχος | brīnišķīgs |
| J510989 | der Ausländer | A1 | αλλοδαπός | ārzemnieks |
| J573075 | der Ausflug | A1 | εκδρομή | ekskursija |
| J670930 | das Frühjahr | A1 | άνοιξη | pavasaris |
| J968991 | überweisen | A1 | μεταφέρω χρήματα | pārskaitīt |
| J608019 | das Apartment | A1 | διαμέρισμα | apartaments |
| J225616 | die Fahrkarte | A1 | εισιτήριο | braukšanas biļete |
| J144570 | die Ehefrau | A1 | σύζυγος | sieva |
| J529411 | ankreuzen | A1 | σημειώνω με σταυρό | atzīmēt ar krustiņu |
| J381205 | das Baby | A1 | μωρό | zīdainis |
| J682946 | das Wort | A1 | λέξη | vārds |
| J261574 | der Geburtsort | A1 | τόπος γέννησης | dzimšanas vieta |
| J992021 | der Verkäufer | A1 | πωλητής | pārdevējs |
| J942443 | der Test | A1 | τεστ | tests |
| J669555 | das Hobby | A1 | χόμπι | hobijs |
| J354839 | der Hausmann | A1 | νοικοκύρης | mājsaimnieks |
| J158131 | kriegen | A1 | παίρνω | dabūt |
| J857472 | der Vermieter | A1 | ιδιοκτήτης | izīrētājs |
| J214487 | geöffnet | A1 | ανοιχτό | atvērts |
| J629854 | der Ausgang | A1 | έξοδος | izeja |
| J640351 | die Durchsage | A1 | ανακοίνωση από τα μεγάφωνα | paziņojums pa skaļruni |
| J144842 | möchten | A1 | θέλω | vēlēties |
| J901283 | die Wohnung | A1 | διαμέρισμα | dzīvoklis |
| J353712 | der Finne | A1 | Φινλανδός | soms |
| J831401 | die Disco | A1 | ντίσκο | diskotēka |
| J762450 | das Fahrrad | A1 | Fahrrad | velosipēds |
| J115760 | danke | A1 | ευχαριστώ | paldies |
| J142604 | der Opa | A1 | παππούς | vectētiņš |
| J786001 | das Praktikum | A1 | πρακτική άσκηση | prakse |
| J290824 | der Türke | A1 | Τούρκος | turks |
| J285076 | buchstabieren | A1 | συλλαβίζω | nosaukt pa burtiem |
| J386060 | später | A1 | αργότερα | vēlāk |
| J645606 | der Ehemann | A1 | σύζυγος | vīrs |
| J526424 | daneben | A1 | δίπλα | blakus |
| J457513 | aussehen | A1 | φαίνομαι | izskatīties |
| J985968 | der Test | A1 | Test | tests |
| J186273 | ausfüllen | A1 | συμπληρώνω | aizpildīt |
| J595529 | Finnland | A1 | Φινλανδία | Somija |
| J525420 | der Familienname | A1 | επώνυμο | uzvārds |
| J658449 | die Zeitung | A1 | εφημερίδα | avīze |
| J107767 | die Finnin | A1 | Φινλανδή | soma |
| J663269 | Deutschland | A1 | Γερμανία | Vācija |
| J971109 | tschüss | A1 | γεια | atā |
| J118795 | der/die Deutsche | A1 | Γερμανός | vācietis |
| J886957 | plus | A1 | συν | plus |
| J487601 | die Freizeit | A1 | Freizeit | brīvais laiks |
| J675739 | die Oma | A1 | γιαγιά | vecmāmiņa |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J716665 | der Krimi | A2 | αστυνομικό μυθιστόρημα | detektīvfilma |
| J870295 | der/das Laptop | A2 | φορητός υπολογιστής | klēpjdators |
| J317520 | als | A2 | ως | kā |
| J303415 | die Fundsachen | A2 | τέσσερις φορές | atrastās mantas |
| J794112 | das Schlafzimmer | A2 | υπνοδωμάτιο | guļamistaba |
| J592916 | online | A2 | διαδικτυακά | tiešsaistē |
| J509281 | vorher | A2 | πριν | iepriekš |
| J678997 | der Sportplatz | A2 | γήπεδο | sporta laukums |
| J613808 | das Rezept | A2 | συνταγή | recepte |
| J848731 | die Nudel | A2 | ζυμαρικό | nūdele |
| J277430 | das Zelt | A2 | Zelt | telts |
| J741684 | nächste | A2 | επόμενος | nākamais |
| J904937 | die Reinigung | A2 | καθαριστήριο | ķīmiskā tīrītava |
| J582824 | die Suppe | A2 | σούπα | zupa |
| J807409 | kontrollieren | A2 | ελέγχω | pārbaudīt |
| J439413 | leidtun | A2 | λυπάμαι | būt žēl |
| J309208 | die Ermäßigung | A2 | έκπτωση | atlaide |
| J297431 | der Arbeitstag | A2 | εργάσιμη μέρα | darbdiena |
| J115426 | der Wunsch | A2 | επιθυμία | vēlēšanās |
| J615442 | renovieren | A2 | ανακαινίζω | remontēt |
| J938229 | witzig | A2 | αστείος | asprātīgs |
| J118835 | das Konzert | A2 | συναυλία | koncerts |
| J153030 | der Ehepartner | A2 | σύζυγος | laulātais draugs |
| J577479 | wünschen | A2 | εύχομαι | vēlēt |
| J290288 | der Stadtplan | A2 | χάρτης της πόλης | pilsētas plāns |
| J442750 | das Stockwerk | A2 | όροφος | stāvs |
| J801960 | der/das Blog | A2 | ιστολόγιο | blogs |
| J533988 | Österreich | A2 | Αυστρία | Austrija |
| J773361 | der Handwerker | A2 | τεχνίτης | amatnieks |
| J731363 | der Star | A2 | σταρ | zvaigzne |
| J877613 | vorn | A2 | μπροστά | priekšā |
| J897172 | aufregend | A2 | συναρπαστικός | aizraujošs |
| J722165 | die Wurst | A2 | Wurst | desa |
| J555151 | das Quiz | A2 | κουίζ | viktorīna |
| J870024 | die Fundsachen | A2 | απολεσθέντα αντικείμενα | atrastās mantas |
| J376959 | viermal | A2 | τέσσερις φορές | četras reizes |
| J665285 | stressig | A2 | αγχωτικός | saspringts |
| J166392 | die Wurst | A2 | λουκάνικο | desa |
| J160692 | hoffentlich | A2 | ελπίζω | cerams |
| J521900 | donnerstags | A2 | κάθε Πέμπτη | ceturtdienās |
| J343130 | komisch | A2 | παράξενος | dīvains |
| J463380 | das Projekt | A2 | έργο | projekts |
| J168530 | der Fotoapparat | A2 | φωτογραφική μηχανή | fotoaparāts |
| J871570 | der Schweizer | A2 | Ελβετός | šveicietis |
| J589219 | der/das Link | A2 | σύνδεσμος | saite |
| J916653 | der Name | A2 | όνομα | vārds (personas) |
| J186505 | die Zeitschrift | A2 | περιοδικό | žurnāls |
| J616686 | raus | A2 | έξω | ārā |
| J981371 | das Festival | A2 | φεστιβάλ | festivāls |
| J840052 | romantisch | A2 | ρομαντικός | romantisks |
| J667478 | der Workshop | A2 | εργαστήριο | darbnīca |
| J337294 | der Club | A2 | λέσχη | klubs |
| J308258 | zeigen | A2 | δείχνω | rādīt |
| J992157 | die Gabel | A2 | πιρούνι | dakša |
| J844056 | die Baustelle | A2 | εργοτάξιο | būvlaukums |
| J968291 | der Hamburger | A2 | χάμπουργκερ | hamburgers |
| J883389 | wenigstens | A2 | τουλάχιστον | vismaz |
| J435455 | der Zettel | A2 | σημείωμα | zīmīte |
| J643424 | der Tipp | A2 | συμβουλή | padoms |
| J811947 | diskutieren | A2 | συζητώ | diskutēt |
| J374457 | chatten | A2 | συνομιλώ online | čatot |
| J511449 | die Zahl | A2 | αριθμός | skaitlis |
| J327826 | der Umzug | A2 | μετακόμιση | pārcelšanās |
| J716350 | der Angestellter | A2 | υπάλληλος | darbinieks |
| J407260 | der Motorroller | A2 | σκούτερ | motorollers |
| J283829 | basteln | A2 | κάνω χειροτεχνίες | meistarot |
| J429923 | fantastisch | A2 | φανταστικός | fantastisks |
| J609791 | das Tablet | A2 | τάμπλετ | planšetdators |
| J577998 | mittwochs | A2 | κάθε Τετάρτη | trešdienās |
| J236589 | surfen | A2 | σερφάρω | sērfot |
| J965741 | außer | A2 | εκτός από | izņemot |
| J595835 | österreichisch | A2 | αυστριακός | austriešu |
| J689176 | sportlich | A2 | αθλητικός | sportisks |
| J290858 | der Österreicher | A2 | Αυστριακός | austrietis |
| J332462 | das Zentrum | A2 | κέντρο | centrs |
| J664101 | sympathisch | A2 | συμπαθητικός | simpātisks |
| J196121 | das Taschengeld | A2 | χαρτζιλίκι | kabatas nauda |
| J253993 | der Supermarkt | A2 | σουπερμάρκετ | lielveikals |
| J889560 | auspacken | A2 | ξεπακετάρω | izsaiņot |
| J945995 | fotografieren | A2 | φωτογραφίζω | fotografēt |
| J416890 | der Fahrplan | A2 | δρομολόγια | kustības saraksts |
| J713157 | die Süßigkeiten | A2 | γλυκά | saldumi |
| J536012 | donnerstags | A2 | εκτός από | ceturtdienās |
| J698390 | super | A2 | τέλειος | lielisks |
| J450506 | preiswert | A2 | φθηνός | izdevīgs |
| J258788 | der Luxemburger | A2 | Λουξεμβούργιος | luksemburgietis |
| J437059 | wirklich | A2 | πραγματικά | tiešām |
| J270387 | der Krankenpfleger | A2 | νοσηλευτής | medbrālis |
| J712769 | der Auszubildender | A2 | μαθητευόμενος | māceklis |
| J512208 | samstags | A2 | κάθε Σάββατο | sestdienās |
| J504534 | die Wolke | A2 | σύννεφο | mākonis |
| J319566 | die Ausbildung | A2 | εκπαίδευση | izglītība |
| J142516 | die Ampel | A2 | φανάρι | luksofors |
| J669927 | das Poster | A2 | αφίσα | plakāts |
| J172243 | beantworten | A2 | απαντώ σε | atbildēt |
| J416941 | luxemburgisch | A2 | λουξεμβουργιανός | luksemburgiešu |
| J328397 | buchen | A2 | κλείνω | rezervēt |
| J358717 | beenden | A2 | τελειώνω | pabeigt |
| J509813 | das Zelt | A2 | σκηνή | telts |
| J741055 | die Verspätung | A2 | καθυστέρηση | kavēšanās |
| J239824 | die Geldbörse | A2 | πορτοφόλι | maks |
| J577429 | das Produkt | A2 | προϊόν | produkts |
| J784494 | ausgeben | A2 | ξοδεύω | tērēt |
| J540651 | freitags | A2 | κάθε Παρασκευή | piektdienās |
| J558015 | typisch | A2 | τυπικός | tipisks |
| J233053 | blöd | A2 | ανόητος | stulbs |
| J555138 | Europa | A2 | Ευρώπη | Eiropa |
| J452684 | Luxemburg | A2 | Λουξεμβούργο | Luksemburga |
| J996786 | der Polizist | A2 | αστυνομικός | policists |
| J885211 | der Witz | A2 | ανέκδοτο | joks |
| J261631 | montags | A2 | κάθε Δευτέρα | pirmdienās |
| J800527 | planen | A2 | σχεδιάζω | plānot |
| J683763 | sonntags | A2 | κάθε Κυριακή | svētdienās |
| J472472 | der Techniker | A2 | τεχνικός | tehniķis |
| J642783 | die Ahnung | A2 | προαίσθημα | nojauta |
| J893052 | das Team | A2 | ομάδα | komanda |
| J731276 | das Rezept | A2 | Rezept | recepte |
| J949011 | der Winter | A2 | χειμώνας | ziema |
| J413085 | dienstags | A2 | κάθε Τρίτη | otrdienās |
| J201513 | ausruhen | A2 | ξεκουράζομαι | atpūsties |
| J411729 | der Mechaniker | A2 | μηχανικός αυτοκινήτων | mehāniķis |
| J251617 | schweizerisch | A2 | ελβετικός | šveiciešu |
| J709188 | ausgehen | A2 | βγαίνω | iziet (izklaidēties) |
| J871255 | nebenan | A2 | δίπλα | blakus |
| J622548 | das Wohnzimmer | A2 | σαλόνι | dzīvojamā istaba |
| J208563 | die Grippe | A2 | γρίπη | gripa |
| J796366 | das Radio | A2 | ραδιόφωνο | radio |
| J471884 | die Kenntnisse | A2 | γνώσεις | zināšanas |
| J491605 | der Babysitter | A2 | μπέιμπι σίτερ | aukle |
| J362539 | surfen | A2 | σερφάρω • sērfot | sērfot |
| J829139 | der Zahn | A2 | δόντι | zobs |
| J586900 | der Rundgang | A2 | περιήγηση | apskates gājiens |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J111697 | ausschließlich | B1 | αποκλειστικά | tikai |
| J776855 | das Mineralwasser | B1 | μεταλλικό νερό | minerālūdens |
| J953170 | hinterher | B1 | μετά | pēc tam |
| J481431 | viertens | B1 | τέταρτον | ceturtkārt |
| J804627 | der Intensivkurs | B1 | εντατικό μάθημα | intensīvais kurss |
| J355795 | abwärts | B1 | προς τα κάτω | lejup |
| J559415 | Reform | B1 | μεταρρύθμιση | reforma |
| J885114 | die Integration | B1 | ένταξη | integrācija |
| J474746 | die Zahncreme | B1 | οδοντόκρεμα | zobu pasta |
| J627414 | die Bestätigung | B1 | επιβεβαίωση | apstiprinājums |
| J699229 | zentral | B1 | κεντρικός | centrāls |
| J606515 | das Jahrtausend | B1 | χιλιετία | gadu tūkstotis |
| J152028 | abheben | B1 | αποσύρω | izņemt (naudu) |
| J757556 | der Metzger | B1 | χασάπης | miesnieks |
| J547013 | der Trend | B1 | τάση | tendence |
| J490969 | der Sozialarbeiter | B1 | κοινωνικός λειτουργός | sociālais darbinieks |
| J403395 | die Vermietung | B1 | ενοικίαση | izīrēšana |
| J625983 | der Akku | B1 | μπαταρία | akumulators |
| J606196 | das Modul | B1 | ενότητα | modulis |
| J999584 | das Wörterbuch | B1 | λεξικό | vārdnīca |
| J462772 | der Laster | B1 | φορτηγό | kravas automašīna |
| J149430 | die Ausgabe | B1 | έκδοση | izdevums |
| J157369 | der/das Terminal | B1 | τερματικός σταθμός | terminālis |
| J899649 | der Profisportler | B1 | επαγγελματίας αθλητής | profesionāls sportists |
| J786374 | begeistert | B1 | ενθουσιασμένος | sajūsmināts |
| J278828 | geschieden | B1 | διαζευγμένος | šķīries |
| J490524 | das Tram | B1 | τραμ | tramvajs |
| J596384 | sodass | B1 | έτσι ώστε | tā ka |
| J303972 | betrunken | B1 | μεθυσμένος | piedzēries |
| J506732 | der/die Studierende | B1 | φοιτητής | students |
| J343873 | Wunder | B1 | θαύμα | brīnums |
| J639048 | die Struktur | B1 | δομή | struktūra |
| J768139 | ausdrucken | B1 | εκτυπώνω | izdrukāt |
| J694126 | tanken | B1 | βάζω βενζίνη | uzpildīt degvielu |
| J672452 | die Jugendherberge | B1 | ξενώνας νεότητας | jauniešu viesnīca |
| J477502 | die Statistik | B1 | στατιστική | statistika |
| J172970 | das Studio | B1 | στούντιο | studija |
| J195786 | der Migrant | B1 | μετανάστης | migrants |
| J293668 | jederzeit | B1 | οποιαδήποτε στιγμή | jebkurā laikā |
| J380786 | der Tagesablauf | B1 | καθημερινό πρόγραμμα | dienas kārtība |
| J119258 | hinweisen | B1 | επισημαίνω | norādīt |
| J459496 | absolut | B1 | απολύτως | absolūti |
| J318914 | die Präsentation | B1 | παρουσίαση | prezentācija |
| J520170 | die Zahlung | B1 | πληκτρολογώ | maksājums |
| J772104 | vermissen | B1 | μου λείπει | ilgoties |
| J934931 | die Kneipe | B1 | ταβέρνα | krogs |
| J656969 | neulich | B1 | πρόσφατα | nesen |
| J172044 | der Alltag | B1 | πεποίθηση | ikdiena |
| J259835 | wirken | B1 | επιδρώ | iedarboties |
| J159801 | worüber | B1 | για τι | par ko |
| J346767 | das Amt | B1 | υπηρεσία | iestāde |
| J977894 | die Schulden | B1 | χρέη | parādi |
| J317419 | schminken | B1 | βάφομαι | grimēties |
| J891943 | das Abonnement | B1 | συνδρομή | abonements |
| J658284 | der Rechner | B1 | υπολογιστής | dators |
| J215679 | die Planung | B1 | σχεδιασμός | plānošana |
| J909744 | tippen | B1 | πληκτρολογώ | rakstīt (uz tastatūras) |
| J859274 | die Übernachtung | B1 | διανυκτέρευση | nakšņošana |
| J624752 | der Kunststoff | B1 | πλαστικό | plastmasa |
| J611477 | die Reklame | B1 | διαφήμιση | reklāma |
| J500343 | die Reservierung | B1 | κράτηση | rezervācija |
| J180697 | die Vollzeit | B1 | πλήρης απασχόληση | pilna slodze |
| J640722 | die Wirtschaft | B1 | οικονομία | saimniecība |
| J934572 | die Einzahlung | B1 | κατάθεση | iemaksa |
| J796166 | dekorieren | B1 | διακοσμώ | dekorēt |
| J341530 | der Wohnsitz | B1 | μόνιμη κατοικία | dzīvesvieta (deklarētā) |
| J371942 | der Praktikant | B1 | ασκούμενος | praktikants |
| J405696 | installieren | B1 | εγκαθιστώ | instalēt |
| J439453 | finanziell | B1 | οικονομικός | finansiāls |
| J410158 | wiederholt | B1 | επανειλημμένα | atkārtoti |
| J274090 | sämtliche | B1 | όλοι | visi |
| J694255 | waagerecht | B1 | οριζόντιος | horizontāls |
| J576103 | die Broschüre | B1 | φυλλάδιο | brošūra |
| J148578 | ausrichten | B1 | μεταφέρω | nodot (ziņu) |
| J271328 | das Forum | B1 | φόρουμ | forums |
| J974292 | die Mülltonne | B1 | κάδος σκουπιδιών | atkritumu konteiners |
| J846908 | die City | B1 | κέντρο της πόλης | pilsētas centrs |
| J260393 | irgendwann | B1 | κάποτε | kādreiz |
| J145135 | staubsaugen | B1 | σκουπίζω με ηλεκτρική σκούπα | sūkt putekļus |
| J287299 | der Einbrecher | B1 | διαρρήκτης | kramplauzis |
| J623447 | das Golf | B1 | γκολφ | golfs |
| J249262 | mittags | B1 | το μεσημέρι | pusdienlaikā |
| J443203 | der Anrufbeantworter | B1 | τηλεφωνητής | automātiskais atbildētājs |
| J197404 | rauf | B1 | πάνω | augšā |
| J924156 | vormittags | B1 | το πρωί | priekšpusdienā |
| J215364 | beruflich | B1 | επαγγελματικός | profesionāls |
| J759493 | die Badewanne | B1 | μπανιέρα | vanna |
| J363826 | der Bundesrat | B1 | Ομοσπονδιακό Συμβούλιο | Bundesrāts |
| J239415 | das Tennis | B1 | τένις | teniss |
| J814564 | googeln | B1 | γκουγκλάρω | meklēt Google |
| J423905 | abmachen | B1 | συμφωνώ | vienoties |
| J814593 | der Ingenieur | B1 | μηχανικός | inženieris |
| J674700 | zukünftig | B1 | μελλοντικός | nākotnes |
| J399353 | die Biologie | B1 | βιολογία | bioloģija |
| J769975 | die Forderung | B1 | απαίτηση | prasība |
| J157958 | spazieren | B1 | κάνω βόλτα | pastaigāties |
| J207132 | unheimlich | B1 | απόκοσμος | baismīgs |
| J699074 | die Zeile | B1 | γραμμή | rinda |
| J835753 | entsorgen | B1 | απορρίπτω | utilizēt |
| J556699 | ausländisch | B1 | ξένος | ārzemju |
| J651586 | der Snack | B1 | σνακ | uzkoda |
| J317616 | speziell | B1 | ειδικός | īpašs |
| J300957 | virtuell | B1 | εικονικός | virtuāls |
| J902044 | das Prost | B1 | στην υγειά μας | prieka! |
| J489764 | die Steckdose | B1 | μητρόπολη | kontaktligzda |
| J443431 | feucht | B1 | υγρός | mitrs |
| J628346 | die Türkei | B1 | Τουρκία | Turcija |
| J186324 | die Fitness | B1 | γυμναστική | fitness |
| J915727 | ankündigen | B1 | ανακοινώνω | paziņot |
| J269724 | die Personalien | B1 | αιτιολόγηση | personas dati |
| J812957 | die Fortsetzung | B1 | συνέχεια | turpinājums |
| J316707 | die Veranstaltung | B1 | εκδήλωση | pasākums |
| J335766 | viertens | B1 | τέταρτον • ceturtkārt | ceturtkārt |
| J411996 | die Plattform | B1 | πλατφόρμα | platforma |
| J467683 | unterschiedlich | B1 | διαφορετικός | atšķirīgs |
| J450913 | die Diskothek | B1 | ντισκοτέκ | diskotēka |
| J647380 | der Verbrecher | B1 | εγκληματίας | noziedznieks |
| J475430 | Ukraine | B1 | Ουκρανία | Ukraina |
| J436465 | die Realität | B1 | πραγματικότητα | realitāte |
| J331639 | der Rabatt | B1 | έκπτωση | atlaide |
| J975211 | die Verabredung | B1 | ραντεβού | tikšanās |
| J912271 | der Pfleger | B1 | νοσοκόμος | kopējs |
| J279059 | die Personalien | B1 | προσωπικά στοιχεία | personas dati |
| J449999 | die Uniform | B1 | στολή | uniforma |
| J244531 | gleichfalls | B1 | επίσης | tāpat arī jums |
| J557848 | einschließlich | B1 | συμπεριλαμβανομένου | ieskaitot |
| J121086 | der Lerner | B1 | μαθητής | apguvējs |
| J725478 | die Enttäuschung | B1 | απογοήτευση | vilšanās |
| J977634 | die Entlassung | B1 | απόλυση | atlaišana |
| J331058 | reduzieren | B1 | reduzieren | samazināt |
| J875294 | Medien | B1 | μέσα ενημέρωσης | plašsaziņas līdzekļi |
| J102379 | die Anwältin | B1 | δικηγόρος | advokāte |
| J543088 | zelten | B1 | κατασκηνώνω | dzīvot teltī |
| J385528 | das Souvenir | B1 | σουβενίρ | suvenīrs |
| J129828 | twittern | B1 | τουιτάρω | tvītot |
| J796251 | vorne | B1 | μπροστά | priekšā |
| J550592 | der Spot | B1 | διαφημιστικό | reklāmas klips |
| J269545 | die Versichertenkarte | B1 | κάρτα ασφάλισης υγείας | apdrošināšanas karte |
| J796035 | siezen | B1 | μιλώ στον πληθυντικό | uzrunāt ar „Sie” |
| J900577 | der Bundeskanzler | B1 | ομοσπονδιακός καγκελάριος | federālais kanclers |
| J320833 | die Betreuung | B1 | φροντίδα | aprūpe |
| J373117 | das Haustier | B1 | κατοικίδιο | mājdzīvnieks |
| J145395 | realistisch | B1 | ρεαλιστικός | reālistisks |
| J633363 | garantieren | B1 | εγγυώμαι | garantēt |
| J593730 | passiv | B1 | παθητικός | pasīvs |
| J706872 | die Mathe | B1 | μαθηματικά | matemātika |
| J768418 | das Steak | B1 | μπριζόλα | steiks |
| J255983 | die Ausfahrt | B1 | έξοδος | izbrauktuve |
| J449203 | mailen | B1 | στέλνω email | sūtīt e-pastu |
| J316376 | die Show | B1 | σόου | šovs |
| J121875 | der Krankenwagen | B1 | ασθενοφόρο | ātrā palīdzība |
| J547199 | die Überweisung | B1 | έμβασμα | pārskaitījums |
| J588024 | der Zeuge | B1 | μάρτυρας | liecinieks |
| J986431 | zugänglich | B1 | προσβάσιμος | pieejams |
| J193817 | die Wiederholung | B1 | επανάληψη | atkārtojums |
| J391607 | worum | B1 | για τι | par ko |
| J430938 | betreuen | B1 | φροντίζω | aprūpēt |
| J839621 | passiv | B1 | ζωντανά | pasīvs |
| J669962 | verpflegen | B1 | σιτίζω | ēdināt |
| J598152 | der Wohnort | B1 | τόπος κατοικίας | dzīvesvieta |
| J277259 | die Übersetzung | B1 | μετάφραση | tulkojums |
| J293995 | der Steward | B1 | αεροσυνοδός | stjuarts |
| J769538 | der Betreuer | B1 | φροντιστής | aprūpētājs |
| J351562 | der Respekt | B1 | σεβασμός | cieņa |
| J184768 | genauso | B1 | το ίδιο | tieši tāpat |
| J685545 | der Lift | B1 | ασανσέρ | lifts |
| J779195 | zahlreich | B1 | πολυάριθμος | daudzi |
| J865648 | statistisch | B1 | στατιστικός | statistisks |
| J200615 | das Mobiltelefon | B1 | κινητό τηλέφωνο | mobilais tālrunis |
| J381066 | der Killer | B1 | δολοφόνος | slepkava |
| J716685 | genehmigen | B1 | εγκρίνω | atļaut |
| J599242 | das Kraftfahrzeug | B1 | μηχανοκίνητο όχημα | mehāniskais transportlīdzeklis |
| J176254 | gucken | B1 | κοιτάζω | skatīties |
| J180368 | der Tourismus | B1 | τουρισμός | tūrisms |
| J749049 | ukrainisch | B1 | ουκρανικός | ukraiņu |
| J541067 | das Verkehrszeichen | B1 | οδικό σήμα | ceļa zīme |
| J385414 | die Klassenarbeit | B1 | διαγώνισμα | kontroldarbs |
| J485551 | Tierpark | B1 | ζωολογικός κήπος | zooloģiskais dārzs |
| J284433 | anzeigen | B1 | καταγγέλλω | ziņot (policijai) |
| J898477 | die Ausnahme | B1 | εξαίρεση | izņēmums |
| J636335 | verliebt | B1 | ερωτευμένος | iemīlējies |
| J934569 | zurechtkommen | B1 | τα βγάζω πέρα | tikt galā |
| J783734 | der Alltag | B1 | καθημερινότητα | ikdiena |
| J835246 | die Feuerwehr | B1 | πυροσβεστική | ugunsdzēsēji |
| J229158 | das Jahrtausend | B1 | χιλιετία • gadu tūkstotis | gadu tūkstotis |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J157990 | wahnsinnig | B1 | τρελός | traks |
| J592628 | die Wissenschaft | B1 | επιστήμη | zinātne |
| J588103 | der Nationalfeiertag | B1 | εθνική εορτή | valsts svētki |
| J613492 | einzahlen | B1 | καταθέτω | iemaksāt |
| J883988 | soviel | B1 | απ' όσο | cik |
| J311230 | der Kopierer | B1 | φωτοτυπικό | kopētājs |
| J142288 | konservativ | B1 | συντηρητικός | konservatīvs |
| J964231 | vorhin | B1 | πριν από λίγο | nupat |
| J172248 | theoretisch | B1 | θεωρητικός | teorētisks |
| J231777 | die Betriebsrätin | B1 | μέλος του εργατικού συμβουλίου | uzņēmuma padomes locekle |
| J915474 | die Metropole | B1 | μητρόπολη | metropole |
| J696365 | der Architekt | B1 | αρχιτέκτονας | arhitekts |
| J774879 | außen | B1 | έξω | ārpusē |
| J986786 | das Verständnis | B1 | κατανόηση | sapratne |
| J335658 | die Wirkung | B1 | επίδραση | iedarbība |
| J225211 | ausreichend | B1 | επαρκής | pietiekams |
| J241427 | der Klick | B1 | κλικ | klikšķis |
| J820657 | der Wissenschaftler | B1 | επιστήμονας | zinātnieks |
| J929850 | runterwerfen | B1 | ερωτευμένος | nomest lejā |
| J349972 | die Tradition | B1 | παράδοση | tradīcija |
| J264327 | das Erlebnis | B1 | εμπειρία | piedzīvojums |
| J558447 | die Mittelschule | B1 | γυμνάσιο | vidusskola |
| J813869 | der Swimmingpool | B1 | πισίνα | peldbaseins |
| J835978 | der Protest | B1 | διαμαρτυρία | protests |
| J505118 | die Müllabfuhr | B1 | αποκομιδή απορριμμάτων | atkritumu izvešana |
| J893636 | anerkennen | B1 | αναγνωρίζω | atzīt |
| J244091 | der Gehsteig | B1 | πεζοδρόμιο | ietve |
| J975719 | abwaschen | B1 | πλένω τα πιάτα | mazgāt traukus |
| J647090 | der Übersetzer | B1 | μεταφραστής | tulkotājs |
| J552780 | der Mieter | B1 | ενοικιαστής | īrnieks |
| J276281 | die Entscheidung | B1 | απόφαση | lēmums |
| J152704 | die Unterlagen | B1 | έγγραφα | dokumenti |
| J378368 | die Erholung | B1 | ανάπαυση | atpūta |
| J339205 | der Song | B1 | τραγούδι | dziesma |
| J950099 | die Grafik | B1 | γραφικά | grafika |
| J423298 | der Moderator | B1 | παρουσιαστής | vadītājs (raidījuma) |
| J616481 | die Vermittlung | B1 | μεσολάβηση | starpniecība |
| J218494 | die Recherche | B1 | έρευνα | izpēte |
| J206657 | anschließen | B1 | συνδέω | pieslēgt |
| J352246 | der Pinguin | B1 | πιγκουίνος | pingvīns |
| J433419 | der Radfahrer | B1 | ποδηλάτης | velosipēdists |
| J790625 | voneinander | B1 | ο ένας από τον άλλον | vienam no otra |
| J183700 | okay | B1 | εντάξει | labi |
| J478889 | die Begründung | B1 | αιτιολόγηση | pamatojums |
| J272179 | die Distanz | B1 | απόσταση | attālums |
| J696306 | die Teilzeit | B1 | μερική απασχόληση | nepilna slodze |
| J743600 | normalerweise | B1 | συνήθως | parasti |
| J637448 | auseinander | B1 | χωριστά | šķirti |
| J295477 | der Antwortbogen | B1 | φύλλο απαντήσεων | atbilžu lapa |
| J429264 | befriedigend | B1 | ικανοποιητικός | apmierinošs |
| J126921 | die Steckdose | B1 | πρίζα | kontaktligzda |
| J860967 | das Cola | B1 | κόλα | kola |
| J304789 | das Girokonto | B1 | τρεχούμενος λογαριασμός | norēķinu konts |
| J621698 | taub | B1 | κουφός | kurls |
| J190135 | zuordnen | B1 | αντιστοιχίζω | piekārtot |
| J972154 | nirgendwo | B1 | πουθενά | nekur |
| J681778 | die Zutaten | B1 | υλικά | sastāvdaļas |
| J484662 | der Friede | B1 | ειρήνη | miers |
| J482553 | die Milliarde | B1 | δισεκατομμύριο | miljards |
| J415730 | die Tastatur | B1 | πληκτρολόγιο | tastatūra |
| J472509 | die Aushilfe | B1 | προσωρινός βοηθός | palīgstrādnieks |
| J451108 | der/das Plastik | B1 | πλαστικό | plastmasa |
| J931166 | das Netzwerk | B1 | δίκτυο | tīkls |
| J844669 | fair | B1 | επαγγελματίας αθλητής | godīgs |
| J539529 | interkulturell | B1 | διαπολιτισμικός | starpkultūru |
| J717069 | der Hausmeister | B1 | επιστάτης | apsaimniekotājs |
| J927229 | Schweiz | B1 | Ελβετία | Šveice |
| J747915 | die Rufnummer | B1 | αριθμός τηλεφώνου | tālruņa numurs |
| J169774 | kopieren | B1 | αντιγράφω | kopēt |
| J343021 | die Gitarre | B1 | κιθάρα | ģitāra |
| J929374 | die Infektion | B1 | λοίμωξη | infekcija |
| J368891 | das Sandwich | B1 | σάντουιτς | sviestmaize |
| J702999 | vorhaben | B1 | σκοπεύω | plānot |
| J174730 | die Sauce | B1 | σάλτσα | mērce |
| J399533 | abbiegen | B1 | στρίβω | nogriezties |
| J290175 | live | B1 | ζωντανά | tiešraidē |
| J896128 | der Profi | B1 | επαγγελματίας | profesionālis |
| J676417 | die Migration | B1 | μετανάστευση | migrācija |
| J369619 | der Anspruch | B1 | αξίωση | prasība |
| J207094 | aufschreiben | B1 | σημειώνω | pierakstīt |
| J905544 | die Fachfrau | B1 | ειδικός | speciāliste |
| J651137 | die Unterhaltung | B1 | συζήτηση | saruna |
| J401479 | aufwachen | B1 | ξυπνώ | pamosties |
| J962517 | digital | B1 | ψηφιακός | digitāls |
| J998878 | die Zeichnung | B1 | σχέδιο | zīmējums |
| J561007 | der Notruf | B1 | κλήση έκτακτης ανάγκης | ārkārtas izsaukums |
| J518229 | der Ketschup | B1 | κέτσαπ | kečups |
| J817963 | zerstören | B1 | καταστρέφω | iznīcināt |
| J498827 | die Zweitsprache | B1 | δεύτερη γλώσσα | otrā valoda |
| J776460 | abonnieren | B1 | γίνομαι συνδρομητής | abonēt |
| J666443 | die Zahlung | B1 | πληρωμή | maksājums |
| J913497 | die Lehrstelle | B1 | θέση μαθητείας | mācekļa vieta |
| J110336 | der/das Plastik | B1 | δισεκατομμύριο | plastmasa |
| J165834 | die Qualifikation | B1 | προσόν | kvalifikācija |
| J503965 | das Smartphone | B1 | έξυπνο κινητό | viedtālrunis |
| J854788 | die Arbeitsstelle | B1 | θέση εργασίας | darbavieta |
| J987624 | ausfallen | B1 | ακυρώνομαι | nenotikt |
| J634680 | das Hilfsmittel | B1 | βοήθημα | palīglīdzeklis |
| J799106 | der/die Kranke | B1 | ασθενής | slimnieks |
| J265982 | das Zeichen | B1 | σημάδι | zīme |
| J190328 | zugehen | B1 | συμβαίνει | notikt |
| J225795 | die Kindertagesstätte | B1 | παιδικός σταθμός | bērnudārzs |
| J840868 | die Nachhilfe | B1 | Nachhilfe | privātstundas |
| J574924 | der Azubi | B1 | μαθητευόμενος | māceklis |
| J275308 | die Akademie | B1 | ακαδημία | akadēmija |
| J486171 | sämtliche | B1 | ακαδημία | visi |
| J148728 | die Software | B1 | λογισμικό | programmatūra |
| J849381 | die Überstunde | B1 | υπερωρία | virsstunda |
| J438162 | kritisch | B1 | κριτικός | kritisks |
| J227226 | der Einfall | B1 | ιδέα | ideja |
| J968519 | minimal | B1 | ελάχιστος | minimāls |
| J822525 | bloggen | B1 | γράφω σε ιστολόγιο | rakstīt blogu |
| J528680 | der Bundestag | B1 | Ομοσπονδιακή Βουλή | Bundestāgs |
| J787004 | begrenzt | B1 | περιορισμένος | ierobežots |
| J578309 | dauernd | B1 | συνεχώς | nepārtraukti |
| J897018 | der Bikini | B1 | μπικίνι | bikini |
| J699194 | der Zeitpunkt | B1 | χρονική στιγμή | brīdis |
| J787368 | alternativ | B1 | εναλλακτικός | alternatīvs |
| J998326 | der/die Tote | B1 | νεκρός | mirušais |
| J236614 | Daten | B1 | δεδομένα | dati |
| J247700 | fällig | B1 | ληξιπρόθεσμος | maksājams |
| J481024 | der Bürgermeister | B1 | δήμαρχος | mērs |
| J184814 | national | B1 | εθνικός | nacionāls |
| J229733 | die Rufnummer | B1 | επαγγελματίας αθλητής | tālruņa numurs |
| J957520 | chic | B1 | κομψός | elegants |
| J556744 | gewöhnt | B1 | συνηθισμένος | pieradis |
| J499906 | zumindest | B1 | τουλάχιστον | vismaz |
| J916276 | zusätzlich | B1 | επιπλέον | papildu |
| J817248 | die Überzeugung | B1 | πεποίθηση | pārliecība |
| J374369 | die Verabredung | B1 | συζήτηση | tikšanās |
| J649608 | die Wolle | B1 | μαλλί | vilna |
| J181205 | erkältet | B1 | κρυωμένος | saaukstējies |
| J562528 | reduzieren | B1 | μειώνω | samazināt |
| J463307 | die Annonce | B1 | αγγελία | sludinājums |
| J618031 | ausreichen | B1 | αρκώ | pietikt |
| J125866 | konsumieren | B1 | καταναλώνω | patērēt |
| J128072 | violett | B1 | σημειώνω | violets |
| J299779 | ausschließen | B1 | αποκλείω | izslēgt |
| J401385 | die Zeugin | B1 | μάρτυρας | lieciniece |
| J514687 | die Zahnbürste | B1 | οδοντόβουρτσα | zobu birste |
| J196210 | die Terrasse | B1 | βεράντα | terase |
| J913436 | ansprechen | B1 | απευθύνομαι σε | uzrunāt |
| J439844 | der Faktor | B1 | παράγοντας | faktors |
| J638363 | anschaffen | B1 | αποκτώ | iegādāties |
| J546477 | die Bedienungsanleitung | B1 | οδηγίες χρήσης | lietošanas instrukcija |
| J857106 | cool | B1 | κουλ | forši |
| J778991 | die Halbpension | B1 | ημιδιατροφή | pusiepansija |
| J140416 | die Trennung | B1 | χωρισμός | šķiršanās |
| J506315 | ungewöhnlich | B1 | ασυνήθιστος | neparasts |
| J434121 | der Elefant | B1 | ελέφαντας | zilonis |
| J691400 | zuständig | B1 | αρμόδιος | atbildīgs |
| J779238 | Ostsee | B1 | Βαλτική Θάλασσα | Baltijas jūra |
| J220139 | stilistisch | B1 | υφολογικός | stilistisks |
| J609015 | das Müsli | B1 | μούσλι | musli |
| J655082 | die Zange | B1 | πένσα | knaibles |
| J274934 | runterwerfen | B1 | πετάω κάτω | nomest lejā |
| J886622 | städtisch | B1 | δημοτικός | pilsētas |
| J804719 | zusagen | B1 | δέχομαι | piekrist |
| J107276 | die Fantasie | B1 | φαντασία | fantāzija |
| J640845 | die Therapie | B1 | θεραπεία | terapija |
| J198610 | der Anbieter | B1 | πάροχος | pakalpojumu sniedzējs |
| J595773 | salzig | B1 | αλμυρός | sāļš |
| J993666 | das Hühnchen | B1 | κοτόπουλο | cālis |
| J790069 | der Transport | B1 | μεταφορά | transports |
| J704847 | überprüfen | B1 | ελέγχω | pārbaudīt |
| J828273 | die Fußgängerzone | B1 | πεζόδρομος | gājēju zona |
| J399728 | vergnügt | B1 | εύθυμος | jautrs |
| J772940 | der Minister | B1 | υπουργός | ministrs |
| J158048 | das Trinkgeld | B1 | φιλοδώρημα | dzeramnauda |
| J996095 | der Schreck | B1 | τρόμος | izbīlis |
| J781163 | rechtlich | B1 | νομικός | juridisks |
| J264080 | die Nachhilfe | B1 | ιδιαίτερα μαθήματα | privātstundas |
| J639354 | die Umfrage | B1 | δημοσκόπηση | aptauja |
| J961356 | das Dessert | B1 | επιδόρπιο | deserts |
| J366326 | selber | B1 | ο ίδιος | pats |
| J840815 | ausdrucken | B1 | αναγνωρίζω | izdrukāt |
| J261187 | ernsthaft | B1 | σοβαρός | nopietns |
| J254514 | der Kursleiter | B1 | εκπαιδευτής | kursa vadītājs |
| J410727 | die Forschung | B1 | έρευνα | pētniecība |
| J100268 | die DVD | B1 | DVD | DVD |
| J368026 | öfter | B1 | συχνότερα | biežāk |
| J507074 | der Bundespräsident | B1 | ομοσπονδιακός πρόεδρος | federālais prezidents |
| J812480 | traditionell | B1 | παραδοσιακός | tradicionāls |
| J725071 | die Besprechung | B1 | σύσκεψη | apspriede |
| J931883 | operieren | B1 | χειρουργώ | operēt |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J389652 | lila | B1 | μωβ | violets |
| J277696 | die Mahnung | B1 | υπενθύμιση πληρωμής | atgādinājums (par parādu) |
| J388354 | der Ausdruck | B1 | έκφραση | izteiciens |
| J909566 | hochladen | B1 | ανεβάζω | augšupielādēt |
| J976124 | umso | B1 | τόσο περισσότερο | jo |
| J890091 | pauschal | B1 | συνολικός | kopumā |
| J498288 | die Mobilität | B1 | κινητικότητα | mobilitāte |
| J583882 | das Mobiltelefon | B1 | βιολογία | mobilais tālrunis |
| J932225 | nützen | B1 | χρησιμεύω | noderēt |
| J891212 | schick | B1 | κομψός | elegants |
| J218086 | wütend | B1 | έξαλλος | nikns |
| J749378 | regional | B1 | περιφερειακός | reģionāls |
| J589784 | das Waschmittel | B1 | απορρυπαντικό | mazgāšanas līdzeklis |
| J128968 | strafbar | B1 | αξιόποινος | sodāms |
| J172316 | inklusive | B1 | συμπεριλαμβανομένου | ieskaitot |
| J722645 | farbig | B1 | πολύχρωμος | krāsains |
| J424945 | die Reportage | B1 | ρεπορτάζ | reportāža |
| J348829 | feststehen | B1 | είναι βέβαιο | būt noteiktam |
| J312493 | die Wanderung | B1 | πεζοπορία | pārgājiens |
| J678334 | korrigieren | B1 | διορθώνω | labot |
| J155287 | das Mountainbike | B1 | ποδήλατο βουνού | kalnu velosipēds |
| J349716 | die Theorie | B1 | θεωρία | teorija |
| J602415 | violett | B1 | βιολετί | violets |
| J385731 | ängstlich | B1 | φοβιτσιάρης | bailīgs |
| J410637 | jeweils | B1 | κάθε φορά | katrreiz |
| J857489 | das Taschentuch | B1 | μαντήλι | kabatlakats |
| J859857 | das Suchtmittel | B1 | εξαρτησιογόνος ουσία | atkarību izraisoša viela |
| J269306 | flexibel | B1 | ευέλικτος | elastīgs |
| J920948 | die Erhöhung | B1 | αύξηση | paaugstinājums |
| J759524 | wohl | B1 | μάλλον | laikam |
| J281046 | wohl | B1 | wohl | laikam |
| J108820 | der Hersteller | B1 | κατασκευαστής | ražotājs |
| J914664 | spüren | B1 | νιώθω | sajust |
| J405783 | die Wunde | B1 | πληγή | brūce |
| J237948 | sinnvoll | B1 | λογικός | jēgpilns |
| J371250 | beantragen | B1 | υποβάλλω αίτηση | pieprasīt |
| J347750 | der Knödel | B1 | κνέντελ | klimpa |
| J787947 | anschnallen | B1 | δένω τη ζώνη | piesprādzēties |
| J424008 | anschließen | B1 | συνδέω • pieslēgt | pieslēgt |
| J690348 | der Einbruch | B1 | διάρρηξη | ielaušanās |
| J619299 | die Konkurrenz | B1 | ανταγωνισμός | konkurence |
| J128176 | die Rückmeldung | B1 | ανατροφοδότηση | atgriezeniskā saite |
| J326842 | das Lexikon | B1 | εγκυκλοπαίδεια | enciklopēdija |
| J267178 | türkisch | B1 | τουρκικός | turku |
| J727574 | das Kennzeichen | B1 | πινακίδα κυκλοφορίας | numura zīme |
| J388933 | die Berufsschule | B1 | επαγγελματική σχολή | arodskola |
| J429785 | der Abfalleimer | B1 | κάδος απορριμμάτων | atkritumu tvertne |
| J555337 | der Strafzettel | B1 | κλήση | soda kvīts |
| J542517 | der Verlierer | B1 | χαμένος | zaudētājs |
| J234763 | das Zertifikat | B1 | πιστοποιητικό | sertifikāts |
| J159627 | kaputtmachen | B1 | σπάω | salauzt |
| J328552 | die Zustimmung | B1 | συναίνεση | piekrišana |
| J203298 | die Kommunikation | B1 | επικοινωνία | saziņa |
| J296773 | der Fachmann | B1 | ειδικός | speciālists |
| J308005 | der Wirt | B1 | ταβερνιάρης | krodzinieks |
| J367550 | präsentieren | B1 | παρουσιάζω | prezentēt |
| J141357 | der Kontinent | B1 | ήπειρος | kontinents |
| J797028 | spätestens | B1 | το αργότερο | vēlākais |
| J209128 | maximal | B1 | το πολύ | maksimāli |
| J538308 | der Geldautomat | B1 | ΑΤΜ | bankomāts |
| J742841 | der Ukrainer | B1 | Ουκρανός | ukrainis |
| J593995 | anhaben | B1 | φοράω | būt mugurā |
| J111688 | verschmutzen | B1 | ρυπαίνω | piesārņot |
| J143917 | die Couch | B1 | καναπές | dīvāns |
| J899279 | zählen | B1 | μετρώ | skaitīt |
| J499964 | hupen | B1 | κορνάρω | taurēt |
| J511678 | das Hühnchen | B1 | επιστήμονας | cālis |
| J636190 | der Anspruch | B1 | προς τα κάτω | prasība |
| J733444 | fair | B1 | δίκαιος | godīgs |
| J458406 | die Technologie | B1 | τεχνολογία | tehnoloģija |
| J713112 | die Förderung | B1 | υποστήριξη | atbalsts |
| J229062 | die Unterstützung | B1 | υποστήριξη | atbalsts |
| J783443 | voraussichtlich | B1 | πιθανώς | paredzams |
| J957829 | das Golfspiel | B1 | παιχνίδι γκολφ | golfa spēle |
| J380127 | das Buffet | B1 | μπουφές | bufete |
| J162787 | der Bauernhof | B1 | αγρόκτημα | lauku sēta |
| J362994 | die Überraschung | B1 | έκπληξη | pārsteigums |
| J471646 | der Unternehmer | B1 | επιχειρηματίας | uzņēmējs |
| J642024 | der Umweltschutz | B1 | προστασία του περιβάλλοντος | vides aizsardzība |
| J155987 | der Beleg | B1 | απόδειξη | čeks |
| J982840 | die Methode | B1 | μέθοδος | metode |
| J974516 | der Manager | B1 | διευθυντής | menedžeris |
| J922901 | zuschauen | B1 | παρακολουθώ | skatīties |
| J953534 | die Fortbildung | B1 | επιμόρφωση | kvalifikācijas celšana |
| J585309 | das Abo | B1 | συνδρομή | abonements |
| J298575 | der Kloß | B1 | κνέντελ | klimpa |
| J573228 | tagsüber | B1 | κατά τη διάρκεια της ημέρας | dienā |
| J816704 | das Alphabet | B1 | αλφάβητο | alfabēts |
| J953700 | der Umtausch | B1 | ανταλλαγή | apmaiņa |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J586526 | ausflippen | B2 | φρικάρω • zaudēt savaldību | zaudēt savaldību |
| J426468 | wund | B2 | πληγωμένος | ievainots |
| J135554 | hopp | B2 | χοπ | hop |
| J403265 | mitfahren | B2 | πάω μαζί | braukt līdzi |
| J980274 | beichten | B2 | εξομολογούμαι | izsūdzēt grēkus |
| J831951 | der Sultan | B2 | σουλτάνος | sultāns |
| J234186 | bewusstlos | B2 | αναίσθητος | bezsamaņā |
| J381116 | der Master | B2 | μεταπτυχιακό | maģistra grāds |
| J853102 | himmlisch | B2 | ουράνιος | debešķīgs |
| J975504 | die Frequenz | B2 | συχνότητα | frekvence |
| J320703 | der Herrscher | B2 | ηγεμόνας | valdnieks |
| J927590 | hinkriegen | B2 | γύπας | padarīt |
| J919518 | bewaffnen | B2 | οπλίζω | apbruņot |
| J731749 | der Flieger | B2 | αεροπλάνο | lidmašīna |
| J804292 | der Produzent | B2 | παραγωγός | producents |
| J773679 | vorerst | B2 | προς το παρόν | pagaidām |
| J925027 | profitieren | B2 | επωφελούμαι | gūt labumu |
| J345051 | klappern | B2 | κροταλίζω | klabēt |
| J149817 | zurecht | B2 | δικαίως | pareizi |
| J627484 | die Chemikalie | B2 | χημική ουσία | ķīmiska viela |
| J702500 | russisch | B2 | ρωσικός | krievu |
| J357761 | lausig | B2 | άθλιος | nožēlojams |
| J468709 | professionell | B2 | επαγγελματικός | profesionāls |
| J866443 | die Bestie | B2 | θηρίο | zvērs |
| J177812 | quitt | B2 | πάτσι | kvit |
| J967387 | die Mafia | B2 | μαφία | mafija |
| J941106 | weswegen | B2 | γιατί | kāpēc |
| J605193 | der Abdruck | B2 | αποτύπωμα | nospiedums |
| J229473 | eigenartig | B2 | ιδιόρρυθμος | savāds |
| J521376 | der Cent | B2 | σεντ | cents |
| J964529 | anschreien | B2 | φωνάζω σε | uzkliegt |
| J969998 | der Whisky | B2 | ουίσκι | viskijs |
| J382121 | das Monster | B2 | τέρας | briesmonis |
| J512298 | antreten | B2 | αναλαμβάνω | stāties (amatā) |
| J134337 | ansonsten | B2 | κατά τα άλλα | citādi |
| J691265 | die Legende | B2 | θρύλος | leģenda |
| J718139 | durchstehen | B2 | αντέχω | izturēt |
| J972164 | die Enge | B2 | στενότητα | šaurība |
| J848231 | das Tausend | B2 | χίλια | tūkstotis |
| J933713 | der Anblick | B2 | θέαμα | skats |
| J862551 | scannen | B2 | σαρώνω | skenēt |
| J902684 | die Statue | B2 | άγαλμα | statuja |
| J226743 | das Casino | B2 | καζίνο | kazino |
| J136300 | umbringen | B2 | σκοτώνω | nogalināt |
| J410554 | der Zwang | B2 | καταναγκασμός | piespiešana |
| J147194 | der Astronaut | B2 | αστροναύτης | astronauts |
| J364849 | erstklassig | B2 | πρώτης τάξεως | pirmklasīgs |
| J991285 | der Herrgott | B2 | Herrgott | Dievs Kungs |
| J465330 | die Rakete | B2 | πύραυλος | raķete |
| J399595 | der Orden | B2 | παράσημο | ordenis |
| J252773 | diesmal | B2 | αυτή τη φορά • šoreiz | šoreiz |
| J488345 | das Wrack | B2 | ναυάγιο | vraks |
| J170161 | das Motiv | B2 | κίνητρο | motīvs |
| J310204 | der/das Kilo | B2 | κιλό | kilograms |
| J582491 | das Privileg | B2 | προνόμιο | privilēģija |
| J938463 | hoffnungslos | B2 | απελπιστικός | bezcerīgs |
| J206934 | ausfindig | B2 | εντοπίζω | atrodams (ausfindig machen) |
| J999604 | wovor | B2 | από τι | no kā |
| J899539 | davonlaufen | B2 | το σκάω | aizbēgt |
| J777017 | der Ranger | B2 | δασοφύλακας | mežsargs |
| J914751 | bereithalten | B2 | έχω έτοιμο | turēt gatavībā |
| J838243 | zart | B2 | τρυφερός | maigs |
| J770364 | der Fang | B2 | ψαριά | loms |
| J760627 | der Admiral | B2 | ναύαρχος | admirālis |
| J720573 | identisch | B2 | πανομοιότυπος | identisks |
| J669250 | massiv | B2 | συμπαγής | masīvs |
| J848389 | ausnutzen | B2 | εκμεταλλεύομαι | izmantot |
| J144081 | das Komitee | B2 | επιτροπή | komiteja |
| J699420 | der Applaus | B2 | χειροκρότημα | aplausi |
| J594801 | das Klo | B2 | τουαλέτα | tualete |
| J426171 | auftauchen | B2 | εμφανίζομαι | parādīties |
| J267428 | kassieren | B2 | εισπράττω | iekasēt |
| J438411 | ausstehen | B2 | ανέχομαι | ciest |
| J925451 | vergraben | B2 | θάβω | aprakt |
| J106111 | der Check | B2 | έλεγχος | pārbaude |
| J669965 | anfahren | B2 | χτυπώ με αυτοκίνητο | uzbraukt |
| J604362 | der Herzinfarkt | B2 | έμφραγμα | infarkts |
| J507924 | klammern | B2 | klammern | pieķerties |
| J164734 | armselig | B2 | αξιοθρήνητος | nožēlojams |
| J494945 | ausreden | B2 | τελειώνω αυτό που λέω | izrunāties |
| J820151 | klauen | B2 | κλέβω | zagt |
| J886403 | italienisch | B2 | ιταλικός | itāļu |
| J962337 | der Clown | B2 | κλόουν | klauns |
| J521713 | anvertrauen | B2 | εμπιστεύομαι | uzticēt |
| J784448 | durchdrehen | B2 | τρελαίνομαι | zaudēt savaldību |
| J694471 | erstellen | B2 | δημιουργώ | izveidot |
| J391419 | der Gewinner | B2 | νικητής | uzvarētājs |
| J806655 | geheimnisvoll | B2 | μυστηριώδης | noslēpumains |
| J874896 | der Wal | B2 | φάλαινα | valis |
| J399255 | der Ausbruch | B2 | απόδραση | izlaušanās |
| J446307 | definitiv | B2 | σίγουρα | noteikti |
| J840944 | davonkommen | B2 | τη γλιτώνω | izsprukt |
| J166664 | die Ranch | B2 | ράντσο | rančo |
| J688211 | herrje | B2 | Θεέ μου | ak vai |
| J279512 | die Kutsche | B2 | άμαξα | kariete |
| J783709 | wissenschaftlich | B2 | επιστημονικός | zinātnisks |
| J948335 | die Einsamkeit | B2 | μοναξιά | vientulība |
| J801961 | untergehen | B2 | βουλιάζω | nogrimt |
| J938095 | die Mama | B2 | μαμά | mamma |
| J544428 | das Budget | B2 | προϋπολογισμός | budžets |
| J293625 | beichten | B2 | γαντζώνομαι | izsūdzēt grēkus |
| J763198 | der Fluch | B2 | κατάρα | lāsts |
| J309925 | das Dynamit | B2 | δυναμίτης | dinamīts |
| J892337 | beschneiden | B2 | κλαδεύω | apgriezt |
| J510503 | hinsehen | B2 | κοιτάζω | paskatīties |
| J146734 | anstatt | B2 | αντί για | tā vietā |
| J239871 | der Senator | B2 | γερουσιαστής | senators |
| J392709 | auffangen | B2 | πιάνω | noķert |
| J809930 | die Heirat | B2 | γάμος | laulības |
| J493219 | ausprobieren | B2 | δοκιμάζω | izmēģināt |
| J484256 | der Spion | B2 | κατάσκοπος | spiegs |
| J185966 | programmieren | B2 | προγραμματίζω | programmēt |
| J394772 | die Reichweite | B2 | εμβέλεια | sniedzamība |
| J183446 | rammen | B2 | εμβολίζω | ietriekties |
| J836935 | hierbei | B2 | σε αυτό | pie tam |
| J332836 | der Besitz | B2 | ιδιοκτησία | īpašums |
| J498743 | klammern | B2 | γαντζώνομαι | pieķerties |
| J779290 | der Tempel | B2 | ναός | templis |
| J450684 | absehen | B2 | προβλέπω | paredzēt |
| J312900 | der Kater | B2 | γάτος | runcis |
| J188390 | zuschlagen | B2 | χτυπώ | iesist |
| J684599 | vertreiben | B2 | διώχνω | padzīt |
| J274624 | der Kaiser | B2 | αυτοκράτορας | ķeizars |
| J663451 | die Story | B2 | ιστορία | stāsts |
| J624435 | der Kumpel | B2 | φιλαράκος | draugs |
| J854482 | aufteilen | B2 | μοιράζω | sadalīt |
| J820408 | erstatten | B2 | επιστρέφω | atlīdzināt |
| J543107 | dastehen | B2 | στέκομαι εκεί | stāvēt |
| J901132 | wegkommen | B2 | φεύγω | tikt prom |
| J478692 | rummachen | B2 | φασώνομαι | skūpstīties |
| J715828 | der Priester | B2 | ιερέας | priesteris |
| J549649 | das Quartier | B2 | κατάλυμα | mītne |
| J588891 | heulen | B2 | κλαίω | raudāt |
| J693275 | umlegen | B2 | ζήτω | nolikt (citādi) |
| J712975 | die Funktion | B2 | λειτουργία | funkcija |
| J618510 | verdecken | B2 | καλύπτω | aizsegt |
| J958914 | der Jeep | B2 | τζιπ | džips |
| J436992 | durchziehen | B2 | φέρνω εις πέρας | novest līdz galam |
| J176201 | die Veranda | B2 | βεράντα | veranda |
| J417474 | der Berliner | B2 | Βερολινέζος | berlīnietis |
| J769216 | das Zeug | B2 | πράγματα | lietas |
| J253608 | verbannen | B2 | εξορίζω | izraidīt |
| J203295 | die Bande | B2 | συμμορία | banda |
| J721686 | kichern | B2 | χαχανίζω | ķiķināt |
| J850346 | hinterlassen | B2 | αφήνω | atstāt |
| J797452 | die Sicht | B2 | ορατότητα | redzamība |
| J443805 | mitspielen | B2 | συμμετέχω | spēlēt līdzi |
| J694588 | flippen | B2 | στρίβω κέρμα | uzsist (monētu) |
| J247986 | loslegen | B2 | ξεκινώ | ķerties klāt |
| J243050 | ahnen | B2 | προαισθάνομαι | nojaust |
| J831216 | spanisch | B2 | ισπανικός | spāņu |
| J954179 | der Butler | B2 | μπάτλερ | sulainis |
| J986762 | der Diener | B2 | υπηρέτης • kalps | kalps |
| J105519 | hochgehen | B2 | εκρήγνυμαι | uzsprāgt |
| J522130 | wundervoll | B2 | υπέροχος | brīnišķīgs |
| J384519 | offenbaren | B2 | αποκαλύπτω | atklāt |
| J455717 | das Tagebuch | B2 | ημερολόγιο | dienasgrāmata |
| J885919 | die Trompete | B2 | τρομπέτα | trompete |
| J141808 | hoffnungslos | B2 | φιλαράκος | bezcerīgs |
| J546948 | sexuell | B2 | σεξουαλικός | seksuāls |
| J294880 | vornehm | B2 | αριστοκρατικός | cēls |
| J812907 | schwindlig | B2 | ζαλισμένος | reibonīgs |
| J274235 | reinziehen | B2 | τραβώ μέσα | ievilkt |
| J804996 | woran | B2 | σε τι | pie kā |
| J866424 | ticken | B2 | κάνω τικ τακ | tikšķēt |
| J260280 | irisch | B2 | ιρλανδικός | īru |
| J297266 | erneut | B2 | εκ νέου | atkal |
| J522219 | herbringen | B2 | φέρνω εδώ | atnest šurp |
| J848671 | der Zaun | B2 | φράχτης | žogs |
| J680808 | das Nickerchen | B2 | υπνάκος | snauda |
| J828647 | hilfreich | B2 | χρήσιμος | noderīgs |
| J952835 | hinrichten | B2 | εκτελώ | sodīt ar nāvi |
| J436994 | die Invasion | B2 | καουμπόι | iebrukums |
| J192434 | drunter | B2 | από κάτω | apakšā |
| J754063 | der Bock | B2 | τράγος | āzis |
| J665725 | der Jude | B2 | Εβραίος | ebrejs |
| J431541 | ruinieren | B2 | καταστρέφω | sabojāt |
| J482525 | losgehen | B2 | αρχίζω | sākties |
| J117611 | der Sumpf | B2 | βάλτος | purvs |
| J224323 | vorbeikommen | B2 | περνάω | iegriezties |
| J992535 | die Heiligkeit | B2 | αγιότητα | svētums |
| J199572 | der Wolf | B2 | λύκος | vilks |
| J818992 | der Japaner | B2 | Ιάπωνας | japānis |
| J705554 | die Substanz | B2 | ουσία | viela |
| J693077 | involvieren | B2 | εμπλέκω | iesaistīt |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J719104 | das Argument | B2 | επιχείρημα | arguments |
| J876901 | rauskriegen | B2 | ανακαλύπτω | izdibināt |
| J586590 | entfernt | B2 | απομακρυσμένος | attāls |
| J202180 | die Phase | B2 | φάση | fāze |
| J238973 | das Medium | B2 | μέντιουμ | medijs |
| J947757 | das Kokain | B2 | κοκαΐνη | kokaīns |
| J907968 | der Therapeut | B2 | θεραπευτής | terapeits |
| J222058 | chinesisch | B2 | κινεζικός | ķīniešu |
| J606336 | ausdenken | B2 | επινοώ | izdomāt |
| J505235 | die Unschuld | B2 | αθωότητα | nevainība |
| J680199 | quasi | B2 | σχεδόν | tā teikt |
| J392241 | kontaktieren | B2 | επικοινωνώ με | sazināties |
| J494848 | die Klippe | B2 | γκρεμός | klints |
| J914194 | der Liebhaber | B2 | εραστής | mīlētājs |
| J630432 | wimmern | B2 | κλαψουρίζω | vaidēt |
| J645779 | durchsuchen | B2 | ψάχνω | pārmeklēt |
| J276606 | rausgehen | B2 | βγαίνω έξω | iziet ārā |
| J883548 | die Sirene | B2 | σειρήνα | sirēna |
| J304200 | der Zauber | B2 | μαγεία | burvība |
| J433814 | plagen | B2 | βασανίζω | mocīt |
| J808477 | ausrechnen | B2 | υπολογίζω | aprēķināt |
| J529423 | der Pool | B2 | πισίνα | baseins |
| J237361 | englisch | B2 | αγγλικός | angļu |
| J830807 | beim | B2 | στο | pie (bei + dem) |
| J845113 | das Set | B2 | σετ | komplekts |
| J484523 | der Transporter | B2 | πράγματα | furgons |
| J167717 | nochmal | B2 | ξανά | vēlreiz |
| J963916 | worauf | B2 | σε τι | uz ko |
| J103329 | der Herzog | B2 | δούκας | hercogs |
| J477120 | die Ehrlichkeit | B2 | ειλικρίνεια | godīgums |
| J388037 | der Boss | B2 | αφεντικό | boss |
| J104438 | sichergehen | B2 | βεβαιώνομαι | pārliecināties |
| J884477 | die Invasion | B2 | εισβολή | iebrukums |
| J756828 | hinkommen | B2 | φτάνω | nokļūt |
| J693335 | das Ross | B2 | άτι | zirgs |
| J343817 | sehnen | B2 | λαχταρώ | ilgoties |
| J556960 | das Biest | B2 | θηρίο | zvērs |
| J805126 | aufsuchen | B2 | επισκέπτομαι | apmeklēt |
| J149216 | moralisch | B2 | ηθικός | morāls |
| J169241 | der Standort | B2 | τοποθεσία | atrašanās vieta |
| J782431 | wegnehmen | B2 | παίρνω | atņemt |
| J189021 | wonach | B2 | τι | pēc kā |
| J679358 | die Zelle | B2 | κελί | kamera |
| J367243 | die Mission | B2 | αποστολή | misija |
| J962958 | zur | B2 | στην | uz (zu + der) |
| J641749 | infrage | B2 | υπό αμφισβήτηση | apšaubāms |
| J286832 | das Meeting | B2 | συνάντηση | sanāksme |
| J857012 | der Angreifer | B2 | επιτιθέμενος | uzbrucējs |
| J136495 | bedauerlich | B2 | λυπηρός | nožēlojams |
| J244671 | der Impuls | B2 | ώθηση | impulss |
| J432784 | die Abreise | B2 | αναχώρηση | aizbraukšana |
| J920724 | reinlassen | B2 | αφήνω να μπει | ielaist |
| J851297 | entschieden | B2 | αποφασιστικός | apņēmīgs |
| J253344 | diesmal | B2 | αυτή τη φορά | šoreiz |
| J678175 | verschonen | B2 | λυπάμαι | saudzēt |
| J539561 | die Division | B2 | μεραρχία | divīzija |
| J159428 | das Anwesen | B2 | κτήμα | muiža |
| J777667 | weltweit | B2 | παγκοσμίως | pasaulē |
| J784019 | charmant | B2 | γοητευτικός | burvīgs |
| J834551 | der Abzug | B2 | έκπτωση | atvilkšana |
| J472786 | aufwachsen | B2 | μεγαλώνω | uzaugt |
| J825376 | die Liga | B2 | πρωτάθλημα | līga |
| J146108 | vorgehen | B2 | ενεργώ | rīkoties |
| J850790 | aufsteigen | B2 | ανεβαίνω | pacelties |
| J140556 | das Ego | B2 | εγώ | ego |
| J873011 | verfluchen | B2 | καταριέμαι | nolādēt |
| J986146 | das Profil | B2 | προφίλ | profils |
| J237264 | kommunizieren | B2 | επικοινωνώ | sazināties |
| J294707 | der Schurke | B2 | κακοποιός | nelietis |
| J322026 | adoptieren | B2 | υιοθετώ | adoptēt |
| J925457 | anspannen | B2 | τεντώνω | sasprindzināt |
| J897666 | klarmachen | B2 | ξεκαθαρίζω | izskaidrot |
| J804480 | albern | B2 | χαζός | muļķīgs |
| J275739 | nee | B2 | όχι | nē |
| J867515 | weiterhin | B2 | εξακολουθώ να | arī turpmāk |
| J909018 | voreilig | B2 | βιαστικός | pārsteidzīgs |
| J866659 | recherchieren | B2 | ερευνώ | pētīt |
| J180323 | definieren | B2 | ορίζω | definēt |
| J968608 | beeindruckt | B2 | εντυπωσιασμένος | iespaidots |
| J516150 | der Riese | B2 | γίγαντας | milzis |
| J983551 | krachen | B2 | βροντώ | brīkšķēt |
| J524944 | die Suche | B2 | αναζήτηση | meklēšana |
| J259294 | physisch | B2 | σωματικός | fizisks |
| J916589 | die Medaille | B2 | μετάλλιο • medaļa | medaļa |
| J502374 | vorgeben | B2 | προσποιούμαι | izlikties |
| J220718 | aufwecken | B2 | ξυπνώ | pamodināt |
| J242236 | der Kurier | B2 | κούριερ | kurjers |
| J307730 | der Tumor | B2 | όγκος | audzējs |
| J494687 | der Deal | B2 | συμφωνία | darījums |
| J802707 | provozieren | B2 | προκαλώ | provocēt |
| J344669 | futtern | B2 | τρώω | ēst (sarunvalodā) |
| J784969 | der Zentimeter | B2 | εκατοστό | centimetrs |
| J872991 | der Eindringling | B2 | εισβολέας | iebrucējs |
| J559994 | mittlerweile | B2 | στο μεταξύ | pa to laiku |
| J346962 | verhungern | B2 | πεθαίνω από την πείνα | nomirt badā |
| J648113 | tragisch | B2 | τραγικός | traģisks |
| J532415 | das Universum | B2 | σύμπαν | Visums |
| J480737 | der Psychopath | B2 | ψυχοπαθής | psihopāts |
| J631441 | der/das Dschungel | B2 | ζούγκλα | džungļi |
| J518126 | der Komplize | B2 | συνεργός | līdzdalībnieks |
| J364372 | der Baron | B2 | βαρόνος | barons |
| J833609 | der Rebell | B2 | αντάρτης | dumpinieks |
| J383068 | schubsen | B2 | σπρώχνω | pagrūst |
| J288550 | der/das Alien | B2 | εξωγήινος | citplanētietis |
| J655717 | wehren | B2 | αμύνομαι | aizstāvēties |
| J370379 | wovon | B2 | από τι | no kā |
| J884552 | einzigartig | B2 | μοναδικός | unikāls |
| J682984 | vorsprechen | B2 | περνάω από οντισιόν | noklausīties (aktierim) |
| J362855 | der Schwachsinn | B2 | βλακεία | muļķības |
| J219573 | eiskalt | B2 | παγωμένος | ledusauksts |
| J494054 | das Autogramm | B2 | αυτόγραφο | autogrāfs |
| J582873 | vermasseln | B2 | τα κάνω θάλασσα | sabojāt |
| J637980 | pinkeln | B2 | κατουράω | čurāt |
| J599218 | eingreifen | B2 | επεμβαίνω | iejaukties |
| J970102 | auftreiben | B2 | βρίσκω | sadabūt |
| J537779 | die Ewigkeit | B2 | αιωνιότητα | mūžība |
| J282793 | mexikanisch | B2 | μεξικανικός | meksikāņu |
| J753221 | der Teufel | B2 | διάβολος | velns |
| J342861 | widerfahren | B2 | συμβαίνει | notikt (ar kādu) |
| J418705 | psychologisch | B2 | psychologisch | psiholoģisks |
| J941511 | der Transporter | B2 | βαν | furgons |
| J881456 | technisch | B2 | τεχνικός | tehnisks |
| J933650 | naiv | B2 | αφελής | naivs |
| J683507 | vereinen | B2 | vereinen | apvienot |
| J910654 | die Pest | B2 | πανούκλα | mēris |
| J427232 | schnattern | B2 | φλυαρώ | pļāpāt |
| J351881 | der Wurm | B2 | σκουλήκι | tārps |
| J912386 | zukommen | B2 | πλησιάζω | tuvoties |
| J942078 | pusten | B2 | pusten | pūst |
| J943824 | britisch | B2 | βρετανικός | britu |
| J483331 | kreischen | B2 | τσιρίζω | spiegt |
| J327648 | der Thron | B2 | θρόνος | tronis |
| J670707 | festnehmen | B2 | συλλαμβάνω | aizturēt |
| J317446 | obdachlos | B2 | άστεγος | bezpajumtnieks |
| J573798 | der Informant | B2 | γειτονιά | informators |
| J697408 | das Mail | B2 | email | e-pasts |
| J212116 | weggehen | B2 | φεύγω | aiziet |
| J826564 | die Witwe | B2 | χήρα | atraitne |
| J855727 | zehn | B2 | δέκα | desmit |
| J553088 | der Albtraum | B2 | εφιάλτης | murgs |
| J894824 | bluffen | B2 | μπλοφάρω | blefot |
| J102527 | erstmal | B2 | πρώτα | vispirms |
| J644519 | unsichtbar | B2 | αόρατος | neredzams |
| J201727 | fesseln | B2 | δένω | sasiet |
| J162182 | der Donut | B2 | ντόνατ | virtulis |
| J124642 | der Araber | B2 | Άραβας | arābs |
| J614449 | apropos | B2 | παρεμπιπτόντως | starp citu |
| J155883 | vorwerfen | B2 | κατηγορώ • pārmest | pārmest |
| J896471 | zerrissen | B2 | σκισμένος | saplēsts |
| J386417 | einfangen | B2 | αιχμαλωτίζω | noķert |
| J668309 | fernhalten | B2 | κρατώ μακριά | turēt pa gabalu |
| J439315 | die Flagge | B2 | σημαία | karogs |
| J400254 | die Ressource | B2 | πόρος | resurss |
| J556355 | die Option | B2 | επιλογή | iespēja |
| J750107 | die Zeremonie | B2 | τελετή | ceremonija |
| J210203 | evakuieren | B2 | εκκενώνω | evakuēt |
| J555758 | der Ritter | B2 | ιππότης | bruņinieks |
| J904183 | ausrasten | B2 | χειροκρότημα | zaudēt savaldību |
| J415486 | der Abschaum | B2 | αποβράσματα | padibenes |
| J237223 | aushalten | B2 | αντέχω | izturēt |
| J684458 | einjagen | B2 | προκαλώ | iedvest (bailes) |
| J317691 | reinkommen | B2 | μπαίνω | ienākt |
| J467550 | hinweg | B2 | πάνω από | pāri |
| J312561 | armselig | B2 | φρικάρω | nožēlojams |
| J877406 | runter | B2 | κάτω | lejā |
| J412976 | der Aufstand | B2 | εξέγερση | sacelšanās |
| J456648 | lutschen | B2 | πιπιλίζω | sūkāt |
| J566907 | flehen | B2 | ικετεύω | lūgties |
| J180489 | der Champion | B2 | πρωταθλητής | čempions |
| J967462 | jedermann | B2 | ο καθένας | ikviens |
| J846900 | die Kommode | B2 | συρταριέρα | kumode |
| J859330 | ausliefern | B2 | εκδίδω | izdot |
| J790605 | der Kommunist | B2 | κομμουνιστής | komunists |
| J251948 | vielmals | B2 | πολύ | daudzkārt |
| J481777 | der Samurai | B2 | σαμουράι | samurajs |
| J934942 | ausflippen | B2 | φρικάρω | zaudēt savaldību |
| J633208 | unfassbar | B2 | απίστευτος | neaptverams |
| J575284 | das Dinner | B2 | δείπνο | vakariņas |
| J309895 | die Kombination | B2 | συνδυασμός | kombinācija |
| J741375 | die Magd | B2 | υπηρέτρια | kalpone |
| J112844 | christlich | B2 | χριστιανικός | kristīgs |
| J979809 | psychisch | B2 | ψυχικός | psihisks |
| J188231 | die Mutti | B2 | μανούλα | mammīte |
| J484168 | anonym | B2 | ανώνυμος | anonīms |
| J984080 | griechisch | B2 | ελληνικός | grieķu |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J582916 | abschneiden | B2 | κόβω | nogriezt |
| J374013 | hinfahren | B2 | πηγαίνω εκεί | aizbraukt turp |
| J383674 | verflucht | B2 | καταραμένος | nolādēts |
| J235763 | liebevoll | B2 | στοργικός | mīlošs |
| J633477 | eklig | B2 | αηδιαστικός | pretīgs |
| J178894 | das Timing | B2 | συγχρονισμός | laika izvēle |
| J765313 | der Yankee | B2 | Γιάνκης | jenkijs |
| J192947 | widerstehen | B2 | αντιστέκομαι | pretoties |
| J369072 | mitbekommen | B2 | αντιλαμβάνομαι | uztvert |
| J767626 | schnallen | B2 | καταλαβαίνω | saprast (sarunvalodā) |
| J475415 | die Prinzessin | B2 | πριγκίπισσα | princese |
| J907553 | der/das Shuttle | B2 | λεωφορείο μεταφοράς | maršruta transports |
| J671573 | die Zivilisation | B2 | πολιτισμός | civilizācija |
| J605684 | biologisch | B2 | βιολογικός | bioloģisks |
| J575433 | der Italiener | B2 | Ιταλός | itālis |
| J194947 | ausbrechen | B2 | δραπετεύω • izbēgt | izbēgt |
| J102799 | quietschen | B2 | τρίζω | čīkstēt |
| J508640 | der Inspektor | B2 | επιθεωρητής | inspektors |
| J872593 | infizieren | B2 | μολύνω | inficēt |
| J917548 | der Herrgott | B2 | Θεός | Dievs Kungs |
| J357177 | die Formel | B2 | Formel | formula |
| J779632 | komplex | B2 | σύνθετος | komplekss |
| J798641 | antik | B2 | αρχαίος | antīks |
| J819418 | besorgt | B2 | ανήσυχος | norūpējies |
| J160878 | die Fee | B2 | νεράιδα | feja |
| J953736 | fies | B2 | κακός | nejauks |
| J195606 | der Single | B2 | εργένης | neprecēts cilvēks |
| J861779 | letztendlich | B2 | τελικά | galu galā |
| J650408 | der Geier | B2 | γύπας | grifs |
| J347854 | spendieren | B2 | κερνάω | izmaksāt |
| J501241 | neidisch | B2 | ζηλιάρης | skaudīgs |
| J787509 | der/das Level | B2 | επίπεδο | līmenis |
| J200886 | japanisch | B2 | ιαπωνικός | japāņu |
| J347135 | der Hintern | B2 | πισινός | dibens |
| J228235 | die Schublade | B2 | συρτάρι | atvilktne |
| J151495 | katholisch | B2 | καθολικός | katolisks |
| J700997 | bemerkenswert | B2 | αξιοσημείωτος | ievērojams |
| J753713 | ihretwegen | B2 | εξαιτίας της | viņas dēļ |
| J893774 | das Schicksal | B2 | μοίρα | liktenis |
| J260980 | verstorben | B2 | αποθανών | miris |
| J310165 | vergeben | B2 | συγχωρώ | piedot |
| J740015 | die Wirklichkeit | B2 | πραγματικότητα | īstenība |
| J304064 | egoistisch | B2 | εγωιστής | egoistisks |
| J746079 | erstaunlich | B2 | εκπληκτικός | pārsteidzošs |
| J467455 | der Pudel | B2 | κανίς | pūdelis |
| J919056 | doof | B2 | χαζός | stulbs |
| J972488 | der General | B2 | στρατηγός | ģenerālis |
| J744702 | ausrauben | B2 | ληστεύω | aplaupīt |
| J928334 | wiederkommen | B2 | ξαναέρχομαι | atnākt atpakaļ |
| J348911 | anfassen | B2 | αγγίζω | pieskarties |
| J607527 | der Scherz | B2 | αστείο | joks |
| J981035 | die Ausschau | B2 | επιφυλακή | raudzīšanās |
| J678192 | elektronisch | B2 | ηλεκτρονικός • elektronisks | elektronisks |
| J590016 | der Gouverneur | B2 | κυβερνήτης | gubernators |
| J785786 | irgendjemand | B2 | οποιοσδήποτε | kāds |
| J359866 | der/das Tattoo | B2 | τατουάζ | tetovējums |
| J826055 | ergehen | B2 | τα πάω | klāties |
| J566331 | stundenlang | B2 | επί ώρες | stundām ilgi |
| J539465 | zueinander | B2 | ο ένας προς τον άλλον | vienam pret otru |
| J880792 | spirituell | B2 | πνευματικός | garīgs |
| J282925 | der Zivilist | B2 | πολίτης | civiliedzīvotājs |
| J987625 | das Segel | B2 | πανί | bura |
| J311856 | der Diamant | B2 | προγραμματίζω | dimants |
| J490615 | nachkommen | B2 | έρχομαι αργότερα | nākt pakaļ |
| J852414 | der Hai | B2 | καρχαρίας | haizivs |
| J483301 | hingehen | B2 | πηγαίνω εκεί | aiziet turp |
| J440914 | leidenschaftlich | B2 | Ιάπωνας | kaislīgs |
| J619160 | der Euro | B2 | ευρώ | eiro |
| J553082 | gigantisch | B2 | γιγάντιος | gigantisks |
| J552013 | die Folter | B2 | βασανιστήριο | spīdzināšana |
| J775975 | der Feigling | B2 | δειλός | gļēvulis |
| J682092 | die Konzentration | B2 | συγκέντρωση | koncentrēšanās |
| J576003 | aufgrund | B2 | λόγω | sakarā ar |
| J242417 | piepen | B2 | κάνω μπιπ | pīkstēt |
| J503705 | aufbringen | B2 | συγκεντρώνω | sagādāt |
| J711900 | die Staffel | B2 | σεζόν | sezona (seriāla) |
| J634658 | der Zwerg | B2 | νάνος | rūķis |
| J774349 | die Villa | B2 | βίλα | villa |
| J163991 | riskant | B2 | ριψοκίνδυνος | riskants |
| J585933 | der Prinz | B2 | πρίγκιπας | princis |
| J101515 | der Tiger | B2 | τίγρη | tīģeris |
| J294813 | die Episode | B2 | επεισόδιο | sērija |
| J539773 | das Koma | B2 | κώμα | koma |
| J916056 | die Wanze | B2 | κοριός | blakts |
| J911420 | der Henker | B2 | Henker | bende |
| J289395 | psychologisch | B2 | ψυχολογικός | psiholoģisks |
| J574448 | der Teddy | B2 | λούτρινο αρκουδάκι | rotaļu lācītis |
| J562612 | wiedergutmachen | B2 | επανορθώνω | izlabot |
| J104895 | krass | B2 | τρελός | krass |
| J231912 | der Ermittler | B2 | ανακριτής | izmeklētājs |
| J431962 | zuliebe | B2 | για χάρη | kāda labad |
| J108899 | der Highway | B2 | αυτοκινητόδρομος | šoseja |
| J823023 | reichlich | B2 | άφθονος | bagātīgs |
| J988610 | stellvertretend | B2 | αναπληρωτής | vietnieka |
| J458969 | magisch | B2 | μαγικός | maģisks |
| J704742 | schiefgehen | B2 | πάω στραβά | neizdoties |
| J654863 | abgefahren | B2 | τρελό | traks (sarunvalodā) |
| J538461 | die Strategie | B2 | στρατηγική | stratēģija |
| J401957 | weitermachen | B2 | συνεχίζω | turpināt |
| J294993 | der Brite | B2 | Βρετανός | brits |
| J750841 | auffliegen | B2 | αποκαλύπτομαι | tikt atklātam |
| J989221 | der Chinese | B2 | Κινέζος | ķīnietis |
| J437539 | benennen | B2 | ονομάζω | nosaukt |
| J868662 | verleihen | B2 | δανείζω | aizdot |
| J179185 | ungern | B2 | απρόθυμα | negribīgi |
| J909548 | igitt | B2 | μπλιαχ | fui |
| J297142 | das Pony | B2 | πόνι | ponijs |
| J211231 | elektronisch | B2 | ηλεκτρονικός | elektronisks |
| J893803 | ansetzen | B2 | ορίζω | noteikt (laiku) |
| J504114 | das Geschrei | B2 | φωνές | kliegšana |
| J430194 | irgendetwas | B2 | οτιδήποτε | kaut kas |
| J250134 | auslassen | B2 | παραλείπω | izlaist |
| J501479 | die Kompanie | B2 | λόχος | rota |
| J772064 | reingehen | B2 | μπαίνω μέσα | ieiet iekšā |
| J872989 | der Leutnant | B2 | υπολοχαγός | leitnants |
| J881116 | der Krach | B2 | φασαρία • troksnis | troksnis |
| J937331 | woraus | B2 | από τι | no kā |
| J412916 | woanders | B2 | αλλού | kaut kur citur |
| J430594 | irgendwer | B2 | κάποιος | kāds |
| J703096 | wozu | B2 | για ποιο λόγο | kam |
| J226219 | der Reiz | B2 | γοητεία | pievilcība |
| J492143 | anheuern | B2 | προσλαμβάνω | nolīgt |
| J771855 | talentiert | B2 | ταλαντούχος | talantīgs |
| J960439 | freigeben | B2 | απελευθερώνω | atbrīvot |
| J589661 | einmalig | B2 | μοναδικός | vienreizējs |
| J744681 | die Parade | B2 | παρέλαση | parāde |
| J327477 | bestens | B2 | άριστα | vislabāk |
| J787100 | nervig | B2 | ενοχλητικός | kaitinošs |
| J478158 | derzeit | B2 | επί του παρόντος | pašlaik |
| J646239 | der Assistent | B2 | βοηθός | asistents |
| J269693 | drauf | B2 | πάνω | virsū |
| J280655 | reinlegen | B2 | εξαπατώ | piemānīt |
| J307000 | sacht | B2 | απαλά | viegli |
| J865926 | wiedererkennen | B2 | αναγνωρίζω | atpazīt |
| J853038 | die Munition | B2 | πυρομαχικά | munīcija |
| J844550 | der Hit | B2 | επιτυχία | hits |
| J951328 | der Terrorist | B2 | τρομοκράτης | terorists |
| J433993 | umlegen | B2 | μετακινώ | nolikt (citādi) |
| J757317 | der Sektor | B2 | τομέας | sektors |
| J927080 | die Dimension | B2 | διάσταση | dimensija |
| J595191 | die Emotion | B2 | συναίσθημα | emocija |
| J611129 | rumlaufen | B2 | τριγυρίζω | staigāt apkārt |
| J224113 | runterkommen | B2 | κατεβαίνω | nokāpt lejā |
| J985911 | die Dankbarkeit | B2 | ευγνωμοσύνη | pateicība |
| J715461 | durchgeknallt | B2 | τρελαμένος | sajucis |
| J754343 | registrieren | B2 | καταχωρίζω | reģistrēt |
| J708309 | der Wurm | B2 | αξιοθρήνητος | tārps |
| J929076 | wiehern | B2 | χλιμιντρίζω | zviegt |
| J588693 | dramatisch | B2 | δραματικός | dramatisks |
| J689579 | das Visier | B2 | σκόπευτρο | tēmeklis |
| J405064 | die Mafia | B2 | μαφία • mafija | mafija |
| J185158 | weitergeben | B2 | μεταβιβάζω | nodot tālāk |
| J520651 | aufsetzen | B2 | φοράω | uzlikt |
| J647854 | der Henker | B2 | δήμιος | bende |
| J919901 | ernennen | B2 | διορίζω | iecelt |
| J985833 | wollen | B2 | θέλω | gribēt |
| J806548 | das Turnier | B2 | τουρνουά | turnīrs |
| J627697 | die Auszeit | B2 | διάλειμμα | pārtraukums |
| J787017 | der Abgeordneter | B2 | βουλευτής | deputāts |
| J263574 | der Verlass | B2 | αξιοπιστία | paļaušanās |
| J580278 | der Bandit | B2 | ληστής | bandīts |
| J510173 | besoffen | B2 | μεθυσμένος | piedzēries |
| J400162 | der Klient | B2 | πελάτης | klients |
| J870639 | der Anfall | B2 | κρίση | lēkme |
| J359166 | einbringen | B2 | αποφέρω | ienest |
| J499344 | aufdecken | B2 | αποκαλύπτω | atklāt |
| J247783 | arabisch | B2 | αραβικός | arābu |
| J220677 | ducken | B2 | σκύβω | pieliekties |
| J389301 | genetisch | B2 | γενετικός | ģenētisks |
| J109533 | der Schuft | B2 | κάθαρμα | nelietis |
| J795836 | auflegen | B2 | κλείνω το τηλέφωνο | nolikt klausuli |
| J551983 | ausleihen | B2 | δανείζομαι | aizņemties |
| J297496 | benommen | B2 | ζαλισμένος | apdullis |
| J168372 | das Motel | B2 | μοτέλ | motelis |
| J533670 | abhauen | B2 | το σκάω | aizlaisties |
| J123544 | der Mandant | B2 | εντολέας | klients (advokāta) |
| J163032 | herausfinden | B2 | ανακαλύπτω | noskaidrot |
| J617616 | zusammenhalten | B2 | μένουμε ενωμένοι | turēties kopā |
| J880868 | der Premierminister | B2 | πρωθυπουργός | premjerministrs |
| J225074 | leidenschaftlich | B2 | παθιασμένος | kaislīgs |
| J771202 | die Depression | B2 | κατάθλιψη | depresija |
| J469359 | vorfahren | B2 | σταματώ μπροστά | piebraukt |
| J442991 | beinhalten | B2 | περιέχω | ietvert |
| J569258 | anderthalb | B2 | ενάμισης | pusotra |
| J426177 | verdorben | B2 | χαλασμένος | sabojāts |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J287247 | die Meile | B2 | μίλι | jūdze |
| J814720 | der Marsch | B2 | πορεία | maršs |
| J681629 | kooperieren | B2 | συνεργάζομαι | sadarboties |
| J755046 | die Perspektive | B2 | προοπτική | perspektīva |
| J750074 | einbauen | B2 | εντοιχίζω | iebūvēt |
| J367623 | die Karre | B2 | σαράβαλο | vecs auto |
| J978468 | West | B2 | δύση | rietumi |
| J904302 | herumlaufen | B2 | περιφέρομαι | staigāt apkārt |
| J493410 | verfehlen | B2 | αστοχώ | netrāpīt |
| J588199 | hiervon | B2 | από αυτό | no šī |
| J357031 | der Papa | B2 | μπαμπάς | tētis |
| J990873 | andermal | B2 | άλλη φορά | citreiz |
| J260129 | der Anhang | B2 | συνημμένο | pielikums |
| J788863 | weiterleben | B2 | συνεχίζω να ζω | dzīvot tālāk |
| J420342 | stattdessen | B2 | αντί γι' αυτό | tā vietā |
| J371367 | irgend | B2 | κάποιος | kaut |
| J620276 | der Nachtisch | B2 | επιδόρπιο | deserts |
| J936919 | die Kreatur | B2 | πλάσμα | radījums |
| J575293 | verschaffen | B2 | εξασφαλίζω | sagādāt |
| J148901 | der Knast | B2 | φυλακή | cietums |
| J749641 | die Wurzel | B2 | ρίζα | sakne |
| J252981 | der Junior | B2 | νεότερος | juniors |
| J728068 | der Bursche | B2 | νεαρός | puisis |
| J199142 | bewirken | B2 | προκαλώ | panākt |
| J387606 | auffinden | B2 | εντοπίζω | atrast |
| J322839 | die Logik | B2 | λογική | loģika |
| J106082 | die Suite | B2 | σουίτα | luksusnumurs |
| J996633 | die Zauberei | B2 | μαγεία | burvestība |
| J275129 | der Pfeil | B2 | βέλος | bulta |
| J403891 | betteln | B2 | ζητιανεύω | ubagot |
| J753149 | der Status | B2 | κατάσταση | statuss |
| J954205 | der Zugriff | B2 | πρόσβαση | piekļuve |
| J683889 | der Krach | B2 | φασαρία | troksnis |
| J369940 | das Motto | B2 | σύνθημα | devīze |
| J704853 | abwischen | B2 | σκουπίζω | noslaucīt |
| J364930 | der Karton | B2 | χαρτόκουτο | kartona kaste |
| J886503 | der Freak | B2 | φρικιό | dīvainis |
| J604265 | soweit | B2 | στο μέτρο που | ciktāl |
| J442854 | angucken | B2 | κοιτάζω | apskatīt |
| J279980 | pennen | B2 | κοιμάμαι | gulēt (sarunvalodā) |
| J518225 | zufolge | B2 | σύμφωνα με | saskaņā ar |
| J447534 | der Baseball | B2 | μπέιζμπολ | beisbols |
| J197835 | das Experiment | B2 | πείραμα | eksperiments |
| J355145 | enorm | B2 | τεράστιος | milzīgs |
| J644613 | die Allianz | B2 | συμμαχία | alianse |
| J736070 | der Bischof | B2 | επίσκοπος | bīskaps |
| J720689 | die Crew | B2 | πλήρωμα | apkalpe |
| J789212 | entgehen | B2 | ξεφεύγω | izvairīties |
| J116724 | der Knecht | B2 | υπηρέτης | kalps |
| J547618 | anstarren | B2 | κοιτάζω επίμονα | blenzt |
| J238580 | homosexuell | B2 | ομοφυλόφιλος | homoseksuāls |
| J446071 | hinkriegen | B2 | τα καταφέρνω | padarīt |
| J913667 | das Archiv | B2 | αρχείο | arhīvs |
| J656983 | loswerden | B2 | ξεφορτώνομαι | tikt vaļā |
| J457353 | flirten | B2 | φλερτάρω | flirtēt |
| J167526 | hierherkommen | B2 | έρχομαι εδώ | atnākt šurp |
| J681842 | die Formel | B2 | τύπος | formula |
| J677177 | zerbrechen | B2 | σπάω | saplīst |
| J678041 | klassisch | B2 | κλασικός | klasisks |
| J930493 | weglaufen | B2 | το σκάω | aizbēgt |
| J994399 | erschaffen | B2 | δημιουργώ | radīt |
| J705472 | aufbauen | B2 | χτίζω | uzbūvēt |
| J417307 | die Patrouille | B2 | περίπολος | patruļa |
| J904532 | der Graf | B2 | κόμης | grāfs |
| J533654 | erstechen | B2 | μαχαιρώνω | nodurt |
| J629875 | der Dollar | B2 | δολάριο | dolārs |
| J276889 | taugen | B2 | αξίζω | derēt |
| J719055 | hiermit | B2 | με το παρόν | ar šo |
| J100278 | wiederhaben | B2 | παίρνω πίσω | dabūt atpakaļ |
| J353934 | hinsetzen | B2 | κάθομαι | apsēsties |
| J635142 | rauskommen | B2 | βγαίνω | iznākt ārā |
| J305079 | segnen | B2 | ευλογώ | svētīt |
| J804524 | der Dolch | B2 | εγχειρίδιο | duncis |
| J977451 | der Alkoholiker | B2 | αλκοολικός | alkoholiķis |
| J406567 | hegen | B2 | τρέφω | lolot |
| J694445 | die Lektion | B2 | μάθημα | mācība |
| J918116 | das Anzeichen | B2 | ένδειξη | pazīme |
| J578412 | inspirieren | B2 | εμπνέω | iedvesmot |
| J729498 | besagen | B2 | σημαίνω | nozīmēt |
| J409233 | hinbringen | B2 | πηγαίνω | aiznest |
| J678607 | dran | B2 | σειρά | klāt |
| J529015 | der Diener | B2 | υπηρέτης | kalps |
| J299530 | der Teenager | B2 | έφηβος | pusaudzis |
| J131258 | der Look | B2 | εμφάνιση | izskats |
| J978521 | registrieren | B2 | registrieren | reģistrēt |
| J526521 | der Altar | B2 | βωμός | altāris |
| J997531 | ermorden | B2 | δολοφονώ | noslepkavot |
| J896623 | das Echo | B2 | ηχώ | atbalss |
| J389475 | der Vetter | B2 | ξάδερφος | brālēns |
| J441802 | der Diamant | B2 | διαμάντι | dimants |
| J618034 | pervers | B2 | διεστραμμένος | perverss |
| J801944 | ohnehin | B2 | έτσι κι αλλιώς | tā kā tā |
| J488391 | der Psychiater | B2 | ψυχίατρος | psihiatrs |
| J539777 | aufbewahren | B2 | φυλάω | glabāt |
| J611055 | der Chauffeur | B2 | σοφέρ | šoferis |
| J868360 | der Amerikaner | B2 | Αμερικανός | amerikānis |
| J400049 | die Medaille | B2 | μετάλλιο | medaļa |
| J810686 | das Halloween | B2 | Χαλοουίν | Helovīns |
| J250561 | der Drink | B2 | ποτό | dzēriens |
| J418113 | antun | B2 | κάνω | nodarīt |
| J702814 | vorbeischauen | B2 | περνάω | ienākt ciemos |
| J682810 | die Pasta | B2 | ζυμαρικά | pasta (makaroni) |
| J730062 | der Engel | B2 | άγγελος | eņģelis |
| J564079 | der Spinner | B2 | τρελάρας | trakulis |
| J722803 | das Gebiss | B2 | δόντια | zobi |
| J549536 | der Tower | B2 | πύργος ελέγχου | vadības tornis |
| J921163 | der/das Safe | B2 | χρηματοκιβώτιο | seifs |
| J593531 | simpel | B2 | απλός | vienkāršs |
| J985124 | die Perle | B2 | μαργαριτάρι | pērle |
| J186717 | medizinisch | B2 | ιατρικός | medicīnisks |
| J451728 | der Roboter | B2 | ρομπότ | robots |
| J938355 | ablaufen | B2 | εξελίσσομαι | noritēt |
| J129128 | womit | B2 | με τι | ar ko |
| J817231 | der Schwachkopf | B2 | ηλίθιος | muļķis |
| J589220 | sicherlich | B2 | sicherlich | noteikti |
| J635782 | wegwerfen | B2 | πετάω | izmest |
| J208734 | schwedisch | B2 | σουηδικός | zviedru |
| J891455 | der Prophet | B2 | προφήτης | pravietis |
| J864382 | die Wende | B2 | στροφή | pagrieziens |
| J500033 | der/das Shuttle | B2 | εκκενώνω | maršruta transports |
| J149035 | wegtreten | B2 | λύνω τους ζυγούς | atkāpties |
| J711628 | heutzutage | B2 | σήμερα | mūsdienās |
| J774840 | die Vision | B2 | όραμα | vīzija |
| J235856 | das Outfit | B2 | ντύσιμο | tērps |
| J713344 | winzig | B2 | μικροσκοπικός | sīks |
| J651799 | die Halluzination | B2 | ψευδαίσθηση | halucinācija |
| J840683 | beeindrucken | B2 | εντυπωσιάζω | atstāt iespaidu |
| J594891 | der Raub | B2 | ληστεία | laupīšana |
| J229182 | heimkommen | B2 | γυρίζω σπίτι | pārnākt mājās |
| J204949 | nachsehen | B2 | ελέγχω | pārbaudīt |
| J332261 | das Pfund | B2 | λίρα | mārciņa |
| J859817 | der Kardinal | B2 | καρδινάλιος | kardināls |
| J606148 | beeindruckend | B2 | εντυπωσιακός | iespaidīgs |
| J636145 | provozieren | B2 | τρομπέτα | provocēt |
| J844250 | wegschicken | B2 | διώχνω | aizsūtīt prom |
| J423771 | heikel | B2 | λεπτός | delikāts |
| J762718 | pur | B2 | σκέτος | tīrs |
| J969699 | der Football | B2 | αμερικανικό ποδόσφαιρο | amerikāņu futbols |
| J579023 | die Korrektur | B2 | διόρθωση | labojums |
| J804231 | misstrauisch | B2 | καχύποπτος | neuzticīgs |
| J444209 | weitergehen | B2 | συνεχίζω | iet tālāk |
| J797967 | hurra | B2 | ζήτω | urā |
| J223868 | die Uhrzeit | B2 | ώρα | pulksteņa laiks |
| J186635 | der Zauberer | B2 | μάγος | burvis |
| J611822 | amerikanisch | B2 | αμερικανικός | amerikāņu |
| J306835 | schmuggeln | B2 | λαθρεμπορεύομαι | kontrabandēt |
| J744591 | verwunden | B2 | τραυματίζω | ievainot |
| J414298 | der Trip | B2 | ταξίδι | brauciens |
| J515082 | die Wut | B2 | οργή | niknums |
| J133332 | der Pirat | B2 | πειρατής | pirāts |
| J371950 | das Finale | B2 | τελικός | fināls |
| J579059 | das Angesicht | B2 | πρόσωπο | seja |
| J875501 | der Informant | B2 | πληροφοριοδότης | informators |
| J850263 | der Segen | B2 | ευλογία | svētība |
| J158066 | die Autopsie | B2 | νεκροψία | autopsija |
| J495910 | die Melodie | B2 | μελωδία | melodija |
| J643097 | dahinter | B2 | από πίσω | aiz tā |
| J522942 | hinlegen | B2 | ακουμπώ | nolikt |
| J294099 | der Flecken | B2 | λεκές | traips |
| J237038 | betreten | B2 | μπαίνω σε | ieiet |
| J870592 | rausholen | B2 | βγάζω | izvilkt ārā |
| J611123 | verloren | B2 | χαμένος | pazudis |
| J832029 | der Cowboy | B2 | καουμπόι | kovbojs |
| J612798 | zusammenbrechen | B2 | καταρρέω | sabrukt |
| J365797 | die Geisel | B2 | όμηρος | ķīlnieks |
| J486945 | die Schenke | B2 | ταβέρνα | krogs |
| J982115 | pusten | B2 | φυσώ | pūst |
| J161832 | mies | B2 | χάλια | slikts |
| J337586 | die Drohne | B2 | μη επανδρωμένο αεροσκάφος | drons |
| J787471 | der Gestank | B2 | δυσοσμία | smirdoņa |
| J687156 | rauslassen | B2 | αφήνω να βγει | izlaist ārā |
| J400257 | offensichtlich | B2 | προφανώς | acīmredzami |
| J248156 | lesbisch | B2 | λεσβιακός | lesbisks |
| J421028 | der Krieger | B2 | πολεμιστής | karotājs |
| J482863 | ausrasten | B2 | εκνευρίζομαι | zaudēt savaldību |
| J295025 | der Knall | B2 | κρότος | blīkšķis |
| J387731 | nirgendwohin | B2 | πουθενά | nekur |
| J562202 | die Version | B2 | εκδοχή | versija |
| J842709 | der Charme | B2 | γοητεία | šarms |
| J108089 | das Exemplar | B2 | αντίτυπο | eksemplārs |
| J628001 | die Website | B2 | ιστότοπος | tīmekļa vietne |
| J707032 | der Stopp | B2 | στοπ | stop |
| J500754 | vereinen | B2 | ενώνω | apvienot |
| J958168 | vormachen | B2 | δείχνω | parādīt priekšā |
| J685089 | der Kram | B2 | παλιατζούρες | krāmi |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J582445 | die Galaxie | B2 | γαλαξίας | galaktika |
| J379987 | der/das Radar | B2 | ραντάρ | radars |
| J959073 | sicherstellen | B2 | διασφαλίζω | nodrošināt |
| J400166 | aktivieren | B2 | ενεργοποιώ | aktivizēt |
| J636370 | der Sumpf | B2 | βάλτος • purvs | purvs |
| J955561 | wobei | B2 | οπότε | pie kam |
| J719460 | logisch | B2 | λογικός | loģisks |
| J255734 | exzellent | B2 | εξαιρετικός | izcils |
| J469578 | das Schwert | B2 | σπαθί | zobens |
| J962858 | der Wahnsinn | B2 | τρέλα | neprāts |
| J608441 | weglaufen | B2 | γάμος | aizbēgt |
| J699239 | der Revolver | B2 | περίστροφο | revolveris |
| J489058 | hierhin | B2 | εδώ | šurp |
| J473537 | die Nachbarschaft | B2 | γειτονιά | apkaime |
| J725413 | deaktivieren | B2 | απενεργοποιώ | deaktivizēt |
| J947313 | andermal | B2 | έτσι κι αλλιώς | citreiz |
| J515124 | hierbleiben | B2 | μένω εδώ | palikt šeit |
| J982251 | das Kompliment | B2 | κομπλιμέντο | kompliments |
| J459850 | basieren | B2 | βασίζομαι | balstīties |
| J949720 | keinerlei | B2 | κανένας | nekāds |
| J414373 | der Krieger | B2 | καουμπόι | karotājs |
| J957377 | der Jet | B2 | τζετ | reaktīvā lidmašīna |
| J748591 | keineswegs | B2 | με κανέναν τρόπο | nekādā ziņā |
| J458629 | unterliegen | B2 | ηττώμαι | zaudēt |
| J522526 | verziehen | B2 | στραβώνω | saviebt (seju) |
| J163979 | der Generator | B2 | γεννήτρια | ģenerators |
| J535151 | bunkern | B2 | αποθηκεύω | uzkrāt |
| J858788 | selbe | B2 | ίδιος | tas pats |
| J794891 | der Sensor | B2 | αισθητήρας | sensors |
| J372341 | primitiv | B2 | πρωτόγονος | primitīvs |
| J418276 | vorwerfen | B2 | κατηγορώ | pārmest |
| J393451 | der Kommissar | B2 | αστυνόμος | komisārs |
| J476179 | schnappen | B2 | αρπάζω | sagrābt |
| J769735 | aua | B2 | άου | ai |
| J806662 | der Mythos | B2 | μύθος | mīts |
| J651281 | die Predigt | B2 | κήρυγμα | sprediķis |
| J590861 | der Helikopter | B2 | ελικόπτερο | helikopters |
| J816610 | das Attentat | B2 | απόπειρα δολοφονίας | atentāts |
| J364793 | zusammenarbeiten | B2 | συνεργάζομαι | sadarboties |
| J546905 | ausbrechen | B2 | δραπετεύω | izbēgt |
| J972788 | die Meile | B2 | Meile | jūdze |
| J515602 | der Farmer | B2 | αγρότης | fermeris |
| J911414 | entspannen | B2 | χαλαρώνω | atslābināties |
| J835865 | schiefgehen | B2 | schiefgehen | neizdoties |
| J706318 | fertigmachen | B2 | τελειώνω | pabeigt |
| J101505 | die Zigarre | B2 | πούρο | cigārs |
| J960002 | der Kommandant | B2 | διοικητής | komandieris |
| J733826 | der Trank | B2 | φίλτρο | dzēriens |
| J433470 | der Knabe | B2 | αγόρι | zēns |
| J833312 | der Coach | B2 | προπονητής | treneris |
| J952110 | die Info | B2 | πληροφορία | informācija |
| J867339 | staatlich | B2 | κρατικός | valsts |
| J128761 | dreckig | B2 | βρόμικος | netīrs |
| J819430 | der Franzose | B2 | Γάλλος | francūzis |
| J763319 | engagieren | B2 | προσλαμβάνω | angažēt |
| J231788 | sicherlich | B2 | σίγουρα | noteikti |
| J124492 | bedrohlich | B2 | απειλητικός | draudīgs |
| J769949 | immerhin | B2 | παρ' όλα αυτά | tomēr |
