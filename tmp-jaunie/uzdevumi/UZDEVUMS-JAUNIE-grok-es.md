# UZDEVUMS: spāņu (ES) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/es.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — SPĀŅU (ES).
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
| J385378 | die Woche | A1 | semana | nedēļa |
| J494611 | die Durchsage | A1 | aviso por megafonía | paziņojums pa skaļruni |
| J206372 | wohin | A1 | adónde | uz kurieni |
| J548565 | das Praktikum | A1 | prácticas | prakse |
| J134074 | die Hausaufgabe | A1 | deberes | mājasdarbs |
| J617227 | die Wohnung | A1 | piso | dzīvoklis |
| J996531 | ausfüllen | A1 | rellenar | aizpildīt |
| J431420 | das Hobby | A1 | afición | hobijs |
| J690442 | das Geburtsjahr | A1 | año de nacimiento | dzimšanas gads |
| J406448 | ausmachen | A1 | apagar | izslēgt |
| J200216 | der/die Deutsche | A1 | alemán | vācietis |
| J971935 | die Aussage | A1 | declaración | apgalvojums |
| J900717 | der Finne | A1 | finlandés | soms |
| J518200 | minus | A1 | menos | mīnus |
| J340768 | hallo | A1 | hola | sveiki |
| J670303 | das Wort | A1 | palabra | vārds |
| J488028 | mitbringen | A1 | traer | atnest līdzi |
| J479192 | Finnland | A1 | Finlandia | Somija |
| J506081 | duschen | A1 | ducharse | iet dušā |
| J578237 | Mexiko | A1 | México | Meksika |
| J412079 | der Ausflug | A1 | excursión | ekskursija |
| J498177 | die Freizeit | A1 | tiempo libre | brīvais laiks |
| J777188 | mitkommen | A1 | venir con | nākt līdzi |
| J550067 | geöffnet | A1 | abierto | atvērts |
| J874771 | wohnen | A1 | vivir | dzīvot |
| J795351 | die Disco | A1 | discoteca | diskotēka |
| J704979 | der/die Erwachsene | A1 | adulto | pieaugušais |
| J708967 | der Ausländer | A1 | extranjero | ārzemnieks |
| J613065 | der Ehemann | A1 | marido | vīrs |
| J684981 | das Einzelzimmer | A1 | habitación individual | vienvietīgs numurs |
| J107544 | daneben | A1 | al lado | blakus |
| J908176 | der Ausgang | A1 | salida | izeja |
| J196854 | die Auskunft | A1 | información | uzziņa |
| J893397 | die Zeitung | A1 | periódico | avīze |
| J696435 | buchstabieren | A1 | deletrear | nosaukt pa burtiem |
| J157439 | später | A1 | amo de casa | vēlāk |
| J143265 | das Baby | A1 | bebé | zīdainis |
| J248385 | die Fahrkarte | A1 | billete | braukšanas biļete |
| J385171 | das Studium | A1 | estudios | studijas |
| J703234 | die Entschuldigung | A1 | disculpa | atvainošanās |
| J514163 | die Finnin | A1 | finlandesa | soma |
| J302601 | tschüss | A1 | adiós | atā |
| J905400 | kriegen | A1 | conseguir | dabūt |
| J856186 | die Oma | A1 | abuela | vecmāmiņa |
| J193078 | der Vermieter | A1 | arrendador | izīrētājs |
| J889253 | später | A1 | más tarde | vēlāk |
| J423940 | woher | A1 | de dónde | no kurienes |
| J635383 | der Türke | A1 | turco | turks |
| J858146 | der Opa | A1 | abuelo | vectētiņš |
| J617653 | überweisen | A1 | transferir | pārskaitīt |
| J481853 | geschlossen | A1 | cerrado | slēgts |
| J570787 | circa | A1 | aproximadamente | apmēram |
| J561480 | die Praxis | A1 | consulta | ārsta prakse |
| J374352 | die Ansage | A1 | anuncio | paziņojums |
| J614940 | abfliegen | A1 | despegar | izlidot |
| J412723 | der Arbeitsplatz | A1 | puesto de trabajo | darbavieta |
| J119653 | Deutschland | A1 | Alemania | Vācija |
| J743423 | möchten | A1 | querer | vēlēties |
| J718924 | der Test | A1 | prueba | tests |
| J221545 | das Frühjahr | A1 | primavera | pavasaris |
| J432245 | man | A1 | aviso por megafonía | (vispārīgs teikuma priekšmets) |
| J763871 | das Fahrrad | A1 | bicicleta | velosipēds |
| J623957 | wir | A1 | nosotros | mēs |
| J818749 | man | A1 | uno | (vispārīgs teikuma priekšmets) |
| J535430 | der Geburtsort | A1 | lugar de nacimiento | dzimšanas vieta |
| J190272 | zahlen | A1 | pagar | maksāt |
| J335792 | einkaufen | A1 | hacer la compra | iepirkties |
| J342779 | die Papiere | A1 | documentos | dokumenti |
| J940809 | der Familienname | A1 | apellido | uzvārds |
| J442770 | die Ehefrau | A1 | esposa | sieva |
| J950745 | danke | A1 | gracias | paldies |
| J623609 | das Doppelzimmer | A1 | habitación doble | divvietīgs numurs |
| J714957 | das Ausland | A1 | extranjero | ārzemes |
| J287902 | das Einzelzimmer | A1 | piso | vienvietīgs numurs |
| J513225 | ankreuzen | A1 | marcar con una cruz | atzīmēt ar krustiņu |
| J989292 | das Apartment | A1 | apartamento | apartaments |
| J814708 | circa | A1 | cerca de | apmēram |
| J757992 | der Hausmann | A1 | amo de casa | mājsaimnieks |
| J949783 | aussehen | A1 | parecer | izskatīties |
| J784685 | der Mexikaner | A1 | mexicano | meksikānis |
| J311121 | wunderbar | A1 | maravilloso | brīnišķīgs |
| J884401 | plus | A1 | más | plus |
| J365309 | der Verkäufer | A1 | vendedor | pārdevējs |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J359271 | ausruhen | A2 | descansar | atpūsties |
| J560924 | der Hamburger | A2 | hamburguesa | hamburgers |
| J223289 | typisch | A2 | típico | tipisks |
| J863131 | der Mechaniker | A2 | mecánico | mehāniķis |
| J958359 | die Ausbildung | A2 | formación | izglītība |
| J355111 | die Reinigung | A2 | tintorería | ķīmiskā tīrītava |
| J833449 | witzig | A2 | gracioso | asprātīgs |
| J669163 | der/das Blog | A2 | blog | blogs |
| J966539 | die Zeitschrift | A2 | revista | žurnāls |
| J276260 | chatten | A2 | chatear | čatot |
| J134463 | der Winter | A2 | invierno | ziema |
| J598440 | buchen | A2 | reservar | rezervēt |
| J736426 | nächste | A2 | próximo | nākamais |
| J498068 | mittwochs | A2 | los miércoles | trešdienās |
| J979123 | der Babysitter | A2 | ama | aukle |
| J704392 | donnerstags | A2 | los jueves | ceturtdienās |
| J489377 | die Gabel | A2 | tenedor | dakša |
| J449831 | der Techniker | A2 | técnico | tehniķis |
| J246905 | sympathisch | A2 | simpático | simpātisks |
| J153284 | das Schlafzimmer | A2 | dormitorio | guļamistaba |
| J682379 | der Rundgang | A2 | recorrido | apskates gājiens |
| J238135 | der Angestellter | A2 | empleado | darbinieks |
| J659647 | der Fahrplan | A2 | horario | kustības saraksts |
| J399033 | die Wurst | A2 | salchicha | desa |
| J265935 | komisch | A2 | raro | dīvains |
| J801299 | viermal | A2 | cuatro veces | četras reizes |
| J493576 | schweizerisch | A2 | suizo | šveiciešu |
| J165868 | der Motorroller | A2 | escúter | motorollers |
| J620594 | der Star | A2 | estrella | zvaigzne |
| J651775 | der Sportplatz | A2 | campo de deportes | sporta laukums |
| J939011 | vorher | A2 | antes | iepriekš |
| J296893 | die Zahl | A2 | número | skaitlis |
| J233327 | der Luxemburger | A2 | luxemburgués | luksemburgietis |
| J748379 | planen | A2 | planear | plānot |
| J134892 | vorn | A2 | delante | priekšā |
| J156293 | der Krimi | A2 | novela policíaca | detektīvfilma |
| J238556 | freitags | A2 | los viernes | piektdienās |
| J266005 | der Name | A2 | nombre | vārds (personas) |
| J844271 | die Verspätung | A2 | retraso | kavēšanās |
| J995316 | der Rundgang | A2 | fideo | apskates gājiens |
| J389425 | diskutieren | A2 | discutir | diskutēt |
| J353855 | wünschen | A2 | novela policíaca | vēlēt |
| J933919 | das Konzert | A2 | concierto | koncerts |
| J317078 | der Handwerker | A2 | artesano | amatnieks |
| J358121 | der/das Link | A2 | enlace | saite |
| J449481 | das Projekt | A2 | proyecto | projekts |
| J799075 | das Radio | A2 | radio | radio |
| J762134 | die Ampel | A2 | semáforo | luksofors |
| J316091 | leidtun | A2 | sentir | būt žēl |
| J848406 | der Schweizer | A2 | suizo | šveicietis |
| J809380 | blöd | A2 | tonto | stulbs |
| J964515 | surfen | A2 | navigare | sērfot |
| J134966 | super | A2 | genial | lielisks |
| J814309 | fantastisch | A2 | fantástico | fantastisks |
| J209704 | fotografieren | A2 | fotografiar | fotografēt |
| J247581 | außer | A2 | excepto | izņemot |
| J207320 | der Witz | A2 | chiste | joks |
| J545716 | romantisch | A2 | romántico | romantisks |
| J190805 | der Österreicher | A2 | austriaco | austrietis |
| J303047 | das Stockwerk | A2 | planta | stāvs |
| J827692 | wenigstens | A2 | al menos | vismaz |
| J369418 | das Taschengeld | A2 | paga | kabatas nauda |
| J585860 | der Umzug | A2 | mudanza | pārcelšanās |
| J937821 | Luxemburg | A2 | Luxemburgo | Luksemburga |
| J685530 | der Krankenpfleger | A2 | enfermero | medbrālis |
| J295866 | der Workshop | A2 | taller | darbnīca |
| J567141 | stressig | A2 | estresante | saspringts |
| J991870 | der Polizist | A2 | policía | policists |
| J399176 | das Quiz | A2 | concurso | viktorīna |
| J696244 | das Poster | A2 | póster | plakāts |
| J775026 | das Rezept | A2 | receta | recepte |
| J499037 | beantworten | A2 | responder | atbildēt |
| J127299 | wirklich | A2 | realmente | tiešām |
| J756691 | der Tipp | A2 | consejo | padoms |
| J238353 | nebenan | A2 | al lado | blakus |
| J970859 | österreichisch | A2 | austriaco | austriešu |
| J325540 | renovieren | A2 | renovar | remontēt |
| J908095 | das Festival | A2 | festival | festivāls |
| J206865 | dienstags | A2 | los martes | otrdienās |
| J194783 | die Süßigkeiten | A2 | dulces | saldumi |
| J712854 | auspacken | A2 | escúter | izsaiņot |
| J786447 | aufregend | A2 | emocionante | aizraujošs |
| J629963 | die Baustelle | A2 | obra | būvlaukums |
| J506241 | der Supermarkt | A2 | supermercado | lielveikals |
| J130441 | der Arbeitstag | A2 | jornada laboral | darbdiena |
| J263387 | der/das Laptop | A2 | portátil | klēpjdators |
| J380916 | sportlich | A2 | deportista | sportisks |
| J815796 | raus | A2 | fuera | ārā |
| J500327 | die Ermäßigung | A2 | descuento | atlaide |
| J907081 | auspacken | A2 | desempaquetar | izsaiņot |
| J358583 | das Zelt | A2 | tienda de campaña | telts |
| J134609 | preiswert | A2 | económico | izdevīgs |
| J726503 | zeigen | A2 | mostrar | rādīt |
| J974995 | Europa | A2 | Europa | Eiropa |
| J721151 | luxemburgisch | A2 | luxemburgués | luksemburgiešu |
| J742309 | surfen | A2 | navegar | sērfot |
| J615125 | das Zentrum | A2 | centro | centrs |
| J574175 | die Ahnung | A2 | presentimiento | nojauta |
| J104152 | ausgehen | A2 | salir | iziet (izklaidēties) |
| J696050 | Österreich | A2 | Austria | Austrija |
| J405252 | hoffentlich | A2 | ojalá | cerams |
| J402371 | das Tablet | A2 | tableta | planšetdators |
| J456419 | samstags | A2 | los sábados | sestdienās |
| J200839 | der Stadtplan | A2 | plano de la ciudad | pilsētas plāns |
| J830920 | der Zettel | A2 | nota | zīmīte |
| J119097 | der Fotoapparat | A2 | cámara de fotos | fotoaparāts |
| J752243 | als | A2 | como | kā |
| J386371 | die Suppe | A2 | sopa | zupa |
| J708406 | online | A2 | en línea | tiešsaistē |
| J647504 | der Babysitter | A2 | niñera | aukle |
| J267577 | der Ehepartner | A2 | cónyuge | laulātais draugs |
| J546841 | das Produkt | A2 | producto | produkts |
| J439260 | die Kenntnisse | A2 | conocimientos | zināšanas |
| J872512 | basteln | A2 | hacer manualidades | meistarot |
| J679089 | die Nudel | A2 | fideo | nūdele |
| J207951 | der Wunsch | A2 | deseo | vēlēšanās |
| J882191 | kontrollieren | A2 | controlar | pārbaudīt |
| J728438 | montags | A2 | los lunes | pirmdienās |
| J215747 | der Club | A2 | club | klubs |
| J504473 | wünschen | A2 | desear | vēlēt |
| J440083 | sonntags | A2 | los domingos | svētdienās |
| J625453 | der Zahn | A2 | diente | zobs |
| J689422 | die Fundsachen | A2 | objetos perdidos | atrastās mantas |
| J999590 | das Team | A2 | equipo | komanda |
| J458948 | das Wohnzimmer | A2 | salón | dzīvojamā istaba |
| J801175 | die Wolke | A2 | nube | mākonis |
| J840632 | der Motorroller | A2 | número | motorollers |
| J300860 | die Grippe | A2 | gripe | gripa |
| J763730 | der Auszubildender | A2 | aprendiz | māceklis |
| J607044 | ausgeben | A2 | gastar | tērēt |
| J486698 | die Geldbörse | A2 | monedero | maks |
| J445574 | beenden | A2 | terminar | pabeigt |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J257541 | tagsüber | B1 | durante el día | dienā |
| J688222 | twittern | B1 | tuitear | tvītot |
| J189540 | vergnügt | B1 | alegre | jautrs |
| J536113 | das Netzwerk | B1 | red | tīkls |
| J366208 | Wunder | B1 | milagro | brīnums |
| J502158 | live | B1 | en directo | tiešraidē |
| J493425 | der Antwortbogen | B1 | hoja de respuestas | atbilžu lapa |
| J183317 | die Realität | B1 | realidad | realitāte |
| J287660 | die Überraschung | B1 | sorpresa | pārsteigums |
| J458312 | die Terrasse | B1 | terraza | terase |
| J429168 | die Biologie | B1 | biología | bioloģija |
| J249169 | die Fortsetzung | B1 | continuación | turpinājums |
| J557197 | die Besprechung | B1 | reunión | apspriede |
| J225828 | die Annonce | B1 | anuncio | sludinājums |
| J393580 | der Krankenwagen | B1 | ambulancia | ātrā palīdzība |
| J856936 | der Einbruch | B1 | robo con allanamiento | ielaušanās |
| J544729 | der Profisportler | B1 | deportista profesional | profesionāls sportists |
| J106010 | befriedigend | B1 | satisfactorio | apmierinošs |
| J654117 | vorne | B1 | delante | priekšā |
| J260312 | die Aushilfe | B1 | trabajador temporal | palīgstrādnieks |
| J987447 | das Lexikon | B1 | enciclopedia | enciklopēdija |
| J608340 | der/die Tote | B1 | muerto | mirušais |
| J605124 | vorhin | B1 | hace un momento | nupat |
| J436243 | die Betreuung | B1 | cuidado | aprūpe |
| J707565 | die Kneipe | B1 | bar | krogs |
| J837608 | zuordnen | B1 | asignar | piekārtot |
| J844268 | der Hersteller | B1 | fabricante | ražotājs |
| J395843 | die Überzeugung | B1 | convicción | pārliecība |
| J979480 | der Steward | B1 | auxiliar de vuelo | stjuarts |
| J102528 | der Wissenschaftler | B1 | científico | zinātnieks |
| J675680 | die Fortbildung | B1 | formación continua | kvalifikācijas celšana |
| J955136 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J313787 | die Konkurrenz | B1 | competencia | konkurence |
| J983246 | ankündigen | B1 | anunciar | paziņot |
| J341970 | die Halbpension | B1 | media pensión | pusiepansija |
| J468902 | die City | B1 | centro de la ciudad | pilsētas centrs |
| J973827 | das Tram | B1 | tranvía | tramvajs |
| J913542 | dauernd | B1 | constantemente | nepārtraukti |
| J512326 | abonnieren | B1 | suscribirse | abonēt |
| J141411 | das Girokonto | B1 | cuenta corriente | norēķinu konts |
| J721927 | korrigieren | B1 | corregir | labot |
| J260324 | das Wörterbuch | B1 | diccionario | vārdnīca |
| J287508 | farbig | B1 | de colores | krāsains |
| J262703 | der Ingenieur | B1 | ingeniero | inženieris |
| J183590 | ansprechen | B1 | dirigirse a | uzrunāt |
| J864988 | die Fantasie | B1 | imaginación | fantāzija |
| J828372 | hinweisen | B1 | señalar | norādīt |
| J211103 | der Praktikant | B1 | becario | praktikants |
| J462305 | der Radfahrer | B1 | ciclista | velosipēdists |
| J662305 | der Tourismus | B1 | turismo | tūrisms |
| J162409 | die Veranstaltung | B1 | evento | pasākums |
| J208020 | theoretisch | B1 | teórico | teorētisks |
| J935707 | die Entscheidung | B1 | decisión | lēmums |
| J672674 | konservativ | B1 | conservador | konservatīvs |
| J772102 | begeistert | B1 | entusiasmado | sajūsmināts |
| J748750 | zelten | B1 | acampar | dzīvot teltī |
| J612017 | der Protest | B1 | protesta | protests |
| J659407 | wütend | B1 | furioso | nikns |
| J280571 | das Golf | B1 | golf | golfs |
| J253263 | auseinander | B1 | separados | šķirti |
| J351397 | abheben | B1 | sacar | izņemt (naudu) |
| J346729 | die Entlassung | B1 | despido | atlaišana |
| J413987 | außen | B1 | fuera | ārpusē |
| J375185 | der Faktor | B1 | factor | faktors |
| J410878 | die Mülltonne | B1 | contenedor de basura | atkritumu konteiners |
| J207239 | verschmutzen | B1 | contaminar | piesārņot |
| J545190 | stilistisch | B1 | estilístico | stilistisks |
| J262620 | das Alphabet | B1 | alfabeto | alfabēts |
| J343270 | die Zahlung | B1 | pago | maksājums |
| J918699 | die Planung | B1 | planificación | plānošana |
| J904847 | die Bedienungsanleitung | B1 | instrucciones de uso | lietošanas instrukcija |
| J136863 | öfter | B1 | más a menudo | biežāk |
| J604065 | der Bikini | B1 | biquini | bikini |
| J246020 | zugehen | B1 | ocurrir | notikt |
| J705348 | reduzieren | B1 | reducir | samazināt |
| J618424 | die Überweisung | B1 | transferencia | pārskaitījums |
| J795967 | zählen | B1 | contar | skaitīt |
| J356821 | das Dessert | B1 | postre | deserts |
| J321500 | die Entscheidung | B1 | decisão | lēmums |
| J338190 | der Abfalleimer | B1 | papelera | atkritumu tvertne |
| J597420 | wirken | B1 | surtir efecto | iedarboties |
| J298804 | die Fußgängerzone | B1 | zona peatonal | gājēju zona |
| J765194 | das Trinkgeld | B1 | propina | dzeramnauda |
| J653621 | die Mobilität | B1 | movilidad | mobilitāte |
| J621098 | der Wohnsitz | B1 | domicilio | dzīvesvieta (deklarētā) |
| J848441 | vermissen | B1 | echar de menos | ilgoties |
| J314096 | der Minister | B1 | ministro • ministrs | ministrs |
| J705612 | installieren | B1 | instalar | instalēt |
| J853650 | beantragen | B1 | solicitar | pieprasīt |
| J719776 | die Kommunikation | B1 | comunicación | saziņa |
| J740751 | das Modul | B1 | módulo | modulis |
| J472557 | die Zeichnung | B1 | dibujo | zīmējums |
| J249879 | die Vermietung | B1 | alquiler | izīrēšana |
| J425869 | der Anrufbeantworter | B1 | contestador automático | automātiskais atbildētājs |
| J971176 | taub | B1 | sordo | kurls |
| J282613 | der Elefant | B1 | elefante | zilonis |
| J609484 | der Bauernhof | B1 | granja | lauku sēta |
| J802716 | die Uniform | B1 | uniforme | uniforma |
| J734678 | fair | B1 | justo | godīgs |
| J813568 | die Show | B1 | espectáculo | šovs |
| J569001 | der/das Plastik | B1 | plástico | plastmasa |
| J809556 | die Jugendherberge | B1 | albergue juvenil | jauniešu viesnīca |
| J328572 | die Wunde | B1 | herida | brūce |
| J202393 | der Azubi | B1 | apprendista | māceklis |
| J393882 | googeln | B1 | buscar en Google | meklēt Google |
| J622408 | national | B1 | nacional | nacionāls |
| J570665 | die Wirkung | B1 | efecto | iedarbība |
| J594144 | der Friede | B1 | paz • miers | miers |
| J680575 | die Reportage | B1 | reportaje | reportāža |
| J876642 | die Couch | B1 | sofá | dīvāns |
| J795112 | regional | B1 | regional | reģionāls |
| J718680 | der Zeuge | B1 | testigo | liecinieks |
| J298972 | der Manager | B1 | gerente | menedžeris |
| J285748 | finanziell | B1 | financiero | finansiāls |
| J373600 | kaputtmachen | B1 | romper | salauzt |
| J309071 | absolut | B1 | absolutamente | absolūti |
| J592328 | die Mittelschule | B1 | escuela secundaria | vidusskola |
| J321412 | die Schulden | B1 | deudas | parādi |
| J943530 | der Pfleger | B1 | cuidador | kopējs |
| J620297 | die Bestätigung | B1 | confirmación | apstiprinājums |
| J224096 | zurechtkommen | B1 | arreglárselas | tikt galā |
| J840575 | das Zertifikat | B1 | certificado | sertifikāts |
| J830082 | die Wanderung | B1 | excursión a pie | pārgājiens |
| J771432 | die Vollzeit | B1 | jornada completa | pilna slodze |
| J289755 | maximal | B1 | como máximo | maksimāli |
| J422980 | die Verabredung | B1 | cita | tikšanās |
| J847527 | der Ukrainer | B1 | asignar | ukrainis |
| J548955 | selber | B1 | mismo | pats |
| J240479 | der Metzger | B1 | carnicero | miesnieks |
| J313885 | die Qualifikation | B1 | cualificación | kvalifikācija |
| J890184 | der Azubi | B1 | aprendiz | māceklis |
| J594060 | der Snack | B1 | tentempié | uzkoda |
| J480425 | der Bundesrat | B1 | tanto más | Bundesrāts |
| J415389 | schick | B1 | elegante | elegants |
| J180764 | der Einbrecher | B1 | ladrón | kramplauzis |
| J770360 | die Betriebsrätin | B1 | miembro del comité de empresa | uzņēmuma padomes locekle |
| J375883 | die Unterlagen | B1 | documentación | dokumenti |
| J726604 | Ostsee | B1 | mar Báltico | Baltijas jūra |
| J399688 | rauf | B1 | arriba | augšā |
| J340266 | das Suchtmittel | B1 | sustancia adictiva | atkarību izraisoša viela |
| J908866 | der Respekt | B1 | respeto | cieņa |
| J604852 | ausreichend | B1 | suficiente | pietiekams |
| J971367 | das Mobiltelefon | B1 | teléfono móvil | mobilais tālrunis |
| J465911 | die Sauce | B1 | salsa | mērce |
| J514406 | feststehen | B1 | estar decidido | būt noteiktam |
| J522947 | nützen | B1 | servir | noderēt |
| J277697 | genauso | B1 | igual | tieši tāpat |
| J274522 | das Jahrtausend | B1 | milenio | gadu tūkstotis |
| J115503 | staubsaugen | B1 | pasar la aspiradora | sūkt putekļus |
| J229755 | mailen | B1 | enviar un correo | sūtīt e-pastu |
| J117577 | mittags | B1 | al mediodía | pusdienlaikā |
| J203656 | der/die Studierende | B1 | estudiante | students |
| J266342 | das Mountainbike | B1 | bicicleta de montaña | kalnu velosipēds |
| J369050 | abwaschen | B1 | fregar los platos | mazgāt traukus |
| J553982 | das Abonnement | B1 | suscripción | abonements |
| J127159 | das Cola | B1 | cola | kola |
| J726120 | abmachen | B1 | acordar | vienoties |
| J661517 | die Technologie | B1 | tecnología | tehnoloģija |
| J341998 | die Struktur | B1 | estructura | struktūra |
| J727345 | realistisch | B1 | realista | reālistisks |
| J236497 | sodass | B1 | de modo que | tā ka |
| J343083 | die Zutaten | B1 | ingredientes | sastāvdaļas |
| J736577 | die Personalien | B1 | datos personales | personas dati |
| J962755 | schminken | B1 | maquillarse | grimēties |
| J395098 | die Diskothek | B1 | discoteca | diskotēka |
| J734786 | die Therapie | B1 | terapia | terapija |
| J598493 | die Wiederholung | B1 | repetición | atkārtojums |
| J549690 | das Haustier | B1 | mascota | mājdzīvnieks |
| J921106 | flexibel | B1 | flexible | elastīgs |
| J758639 | korrigieren | B1 | corrigir | labot |
| J543641 | die Klassenarbeit | B1 | examen | kontroldarbs |
| J424223 | der Beleg | B1 | recibo | čeks |
| J706522 | sämtliche | B1 | todos | visi |
| J502917 | Medien | B1 | medios de comunicación | plašsaziņas līdzekļi |
| J434655 | der Transport | B1 | transporte | transports |
| J417836 | gewöhnt | B1 | acostumbrado | pieradis |
| J823066 | die Gitarre | B1 | guitarra | ģitāra |
| J773443 | die Tastatur | B1 | teclado | tastatūra |
| J139261 | der Kloß | B1 | albóndiga | klimpa |
| J800172 | der Tagesablauf | B1 | rutina diaria | dienas kārtība |
| J933711 | gleichfalls | B1 | señal de tráfico | tāpat arī jums |
| J337601 | der Schreck | B1 | susto | izbīlis |
| J919226 | der Unternehmer | B1 | empresario | uzņēmējs |
| J700964 | anhaben | B1 | llevar puesto | būt mugurā |
| J331321 | nirgendwo | B1 | en ninguna parte | nekur |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J323179 | der Betreuer | B1 | cuidador | aprūpētājs |
| J422139 | der Friede | B1 | paz | miers |
| J869508 | zuständig | B1 | responsable | atbildīgs |
| J958064 | ausrichten | B1 | transmitir | nodot (ziņu) |
| J127419 | die Wissenschaft | B1 | ciencia | zinātne |
| J611629 | der/die Kranke | B1 | enfermo | slimnieks |
| J843474 | alternativ | B1 | alternativo | alternatīvs |
| J792656 | der Anspruch | B1 | derecho | prasība |
| J713218 | die Unterhaltung | B1 | conversación | saruna |
| J454473 | die Zustimmung | B1 | aprobación | piekrišana |
| J265942 | die Wolle | B1 | lana | vilna |
| J400713 | gucken | B1 | mirar | skatīties |
| J438544 | abwärts | B1 | hacia abajo | lejup |
| J971037 | operieren | B1 | operar | operēt |
| J644624 | ungewöhnlich | B1 | inusual | neparasts |
| J447341 | aufschreiben | B1 | apuntar | pierakstīt |
| J822887 | das Amt | B1 | oficina | iestāde |
| J266431 | spazieren | B1 | pasear | pastaigāties |
| J388385 | der Kopierer | B1 | fotocopiadora | kopētājs |
| J381557 | ängstlich | B1 | miedoso | bailīgs |
| J132736 | umso | B1 | tanto más | jo |
| J984996 | Tierpark | B1 | zoológico | zooloģiskais dārzs |
| J775503 | violett | B1 | violeta | violets |
| J540611 | das Prost | B1 | salud | prieka! |
| J354129 | die Türkei | B1 | Turquía | Turcija |
| J932192 | der Fachmann | B1 | especialista | speciālists |
| J551520 | der Song | B1 | canción | dziesma |
| J666613 | spüren | B1 | sentir | sajust |
| J271108 | das Kraftfahrzeug | B1 | vehículo de motor | mehāniskais transportlīdzeklis |
| J588075 | interkulturell | B1 | intercultural | starpkultūru |
| J129635 | einschließlich | B1 | incluido | ieskaitot |
| J145161 | bloggen | B1 | bloguear | rakstīt blogu |
| J500982 | vormittags | B1 | por la mañana | priekšpusdienā |
| J311930 | tanken | B1 | echar gasolina | uzpildīt degvielu |
| J569617 | die Theorie | B1 | teoría | teorija |
| J214731 | wiederholt | B1 | repetidamente | atkārtoti |
| J717028 | der Umweltschutz | B1 | protección del medio ambiente | vides aizsardzība |
| J451751 | die Begründung | B1 | justificación | pamatojums |
| J540316 | die Metropole | B1 | metrópoli | metropole |
| J234320 | die Badewanne | B1 | bañera | vanna |
| J521083 | wahnsinnig | B1 | loco | traks |
| J936464 | die Überstunde | B1 | hora extra | virsstunda |
| J177460 | präsentieren | B1 | presentar | prezentēt |
| J568105 | vorhaben | B1 | tener previsto | plānot |
| J344847 | der Architekt | B1 | arquitecto | arhitekts |
| J350643 | chic | B1 | elegante | elegants |
| J820510 | der Trend | B1 | tendencia | tendence |
| J539185 | die Fachfrau | B1 | especialista | speciāliste |
| J974904 | der Akku | B1 | batería | akumulators |
| J241530 | entsorgen | B1 | desechar | utilizēt |
| J930800 | zusätzlich | B1 | adicional | papildu |
| J512381 | anschaffen | B1 | adquirir | iegādāties |
| J183299 | die Integration | B1 | integración | integrācija |
| J973066 | die Mahnung | B1 | recordatorio de pago | atgādinājums (par parādu) |
| J573516 | virtuell | B1 | virtual | virtuāls |
| J435963 | der Kontinent | B1 | continente | kontinents |
| J779452 | konsumieren | B1 | consumir | patērēt |
| J336080 | geschieden | B1 | divorciado | šķīries |
| J922120 | die Zeugin | B1 | testigo | lieciniece |
| J101231 | der Praktikant | B1 | factor | praktikants |
| J506059 | abwaschen | B1 | tabernero | mazgāt traukus |
| J165586 | der Rabatt | B1 | descuento | atlaide |
| J215655 | der Gehsteig | B1 | acera | ietve |
| J661622 | die Reklame | B1 | publicidad | reklāma |
| J913957 | dekorieren | B1 | decorar • dekorēt | dekorēt |
| J171867 | aufwachen | B1 | despertarse | pamosties |
| J315440 | ausschließen | B1 | excluir | izslēgt |
| J996971 | das Waschmittel | B1 | detergente | mazgāšanas līdzeklis |
| J364883 | die Recherche | B1 | investigación | izpēte |
| J487186 | jeweils | B1 | cada vez | katrreiz |
| J765019 | Daten | B1 | datos | dati |
| J949725 | die Fitness | B1 | fitness | fitness |
| J186433 | die Reservierung | B1 | reserva | rezervācija |
| J524717 | die Personalien | B1 | dados pessoais | personas dati |
| J442466 | hupen | B1 | tocar el claxon | taurēt |
| J475812 | der Knödel | B1 | albóndiga | klimpa |
| J574766 | der Swimmingpool | B1 | piscina | peldbaseins |
| J146558 | der Ukrainer | B1 | ucraniano | ukrainis |
| J134864 | anschnallen | B1 | abrocharse el cinturón | piesprādzēties |
| J557993 | lila | B1 | morado | violets |
| J609350 | der Hausmeister | B1 | conserje | apsaimniekotājs |
| J736353 | okay | B1 | vale | labi |
| J809347 | die Distanz | B1 | distancia | attālums |
| J511599 | der Sozialarbeiter | B1 | trabajador social | sociālais darbinieks |
| J105194 | die Förderung | B1 | apoyo | atbalsts |
| J158661 | passiv | B1 | pasivo | pasīvs |
| J508559 | ausdrucken | B1 | imprimir | izdrukāt |
| J610593 | ausreichen | B1 | bastar | pietikt |
| J956259 | das Müsli | B1 | muesli | musli |
| J410648 | voneinander | B1 | el uno del otro | vienam no otra |
| J466510 | die Tradition | B1 | tradición | tradīcija |
| J316736 | die Anwältin | B1 | abogada | advokāte |
| J735073 | soviel | B1 | que yo sepa | cik |
| J989619 | der Ketschup | B1 | kétchup | kečups |
| J900115 | die Versichertenkarte | B1 | tarjeta sanitaria | apdrošināšanas karte |
| J405640 | das Golfspiel | B1 | partido de golf | golfa spēle |
| J620393 | die Halbpension | B1 | zoológico | pusiepansija |
| J807192 | kopieren | B1 | copiar | kopēt |
| J977577 | feucht | B1 | húmedo | mitrs |
| J922084 | der Strafzettel | B1 | multa | soda kvīts |
| J422838 | das Hilfsmittel | B1 | medio auxiliar | palīglīdzeklis |
| J596439 | der Lift | B1 | ascensor | lifts |
| J403624 | das Souvenir | B1 | recuerdo | suvenīrs |
| J611699 | zentral | B1 | céntrico | centrāls |
| J686849 | die Milliarde | B1 | mil millones | miljards |
| J532419 | der Moderator | B1 | presentador | vadītājs (raidījuma) |
| J841522 | das Verkehrszeichen | B1 | señal de tráfico | ceļa zīme |
| J393380 | der Profi | B1 | profesional | profesionālis |
| J323382 | der Zeitpunkt | B1 | momento | brīdis |
| J506861 | der Kunststoff | B1 | plástico | plastmasa |
| J379335 | das Smartphone | B1 | teléfono inteligente | viedtālrunis |
| J432810 | zumindest | B1 | al menos | vismaz |
| J846508 | siezen | B1 | tratar de usted | uzrunāt ar „Sie” |
| J332860 | der Pinguin | B1 | pingüino | pingvīns |
| J220122 | verpflegen | B1 | alimentar | ēdināt |
| J195219 | überprüfen | B1 | comprobar | pārbaudīt |
| J816911 | irgendwann | B1 | algún día | kādreiz |
| J598926 | städtisch | B1 | municipal | pilsētas |
| J976576 | zusagen | B1 | aceptar | piekrist |
| J202437 | die Forderung | B1 | exigencia | prasība |
| J275377 | der Nationalfeiertag | B1 | fiesta nacional | valsts svētki |
| J240738 | der Mieter | B1 | inquilino | īrnieks |
| J752811 | das Zeichen | B1 | señal | zīme |
| J821189 | genehmigen | B1 | autorizar | atļaut |
| J496007 | abbiegen | B1 | girar | nogriezties |
| J581117 | der Klick | B1 | clic | klikšķis |
| J234928 | zugänglich | B1 | accesible | pieejams |
| J319436 | spätestens | B1 | a más tardar | vēlākais |
| J642094 | der Umtausch | B1 | cambio | apmaiņa |
| J890558 | die Zahnbürste | B1 | cepillo de dientes | zobu birste |
| J942654 | der Intensivkurs | B1 | curso intensivo | intensīvais kurss |
| J658248 | die Einzahlung | B1 | ingreso | iemaksa |
| J438223 | die DVD | B1 | DVD | DVD |
| J801770 | die Vermittlung | B1 | mediación | starpniecība |
| J721901 | unheimlich | B1 | siniestro | baismīgs |
| J606677 | der Geldautomat | B1 | cajero automático | bankomāts |
| J151560 | die Steckdose | B1 | enchufe | kontaktligzda |
| J243883 | worüber | B1 | sobre qué | par ko |
| J622873 | die Forschung | B1 | investigación | pētniecība |
| J692764 | die Grafik | B1 | gráfico | grafika |
| J622004 | die Zeile | B1 | línea | rinda |
| J156629 | die Müllabfuhr | B1 | recogida de basura | atkritumu izvešana |
| J816484 | ausfallen | B1 | suspenderse | nenotikt |
| J263842 | der Verbrecher | B1 | delincuente | noziedznieks |
| J668525 | ukrainisch | B1 | ucraniano | ukraiņu |
| J840235 | das Forum | B1 | foro | forums |
| J245946 | das Tennis | B1 | tenis | teniss |
| J831262 | türkisch | B1 | turco | turku |
| J248706 | gleichfalls | B1 | igualmente | tāpat arī jums |
| J798262 | die Arbeitsstelle | B1 | puesto de trabajo | darbavieta |
| J320223 | das Taschentuch | B1 | pañuelo | kabatlakats |
| J185698 | normalerweise | B1 | normalmente | parasti |
| J632998 | fällig | B1 | pagadero | maksājams |
| J629399 | verliebt | B1 | enamorado | iemīlējies |
| J609631 | das Kennzeichen | B1 | matrícula | numura zīme |
| J776945 | der Minister | B1 | ministro | ministrs |
| J933277 | wohl | B1 | probablemente | laikam |
| J338748 | die Kindertagesstätte | B1 | guardería | bērnudārzs |
| J307597 | das Abo | B1 | suscripción | abonements |
| J481842 | das Sandwich | B1 | sándwich | sviestmaize |
| J249554 | der Verlierer | B1 | perdedor | zaudētājs |
| J174808 | zuschauen | B1 | mirar | skatīties |
| J489941 | traditionell | B1 | tradicional | tradicionāls |
| J796283 | die Wirtschaft | B1 | economía | saimniecība |
| J562144 | der Übersetzer | B1 | traductor | tulkotājs |
| J594092 | viertens | B1 | en cuarto lugar | ceturtkārt |
| J174721 | die Plattform | B1 | plataforma | platforma |
| J134860 | die Ausfahrt | B1 | salida | izbrauktuve |
| J602091 | die Übersetzung | B1 | traducción | tulkojums |
| J213674 | der Alltag | B1 | vida cotidiana | ikdiena |
| J114258 | die Wolle | B1 | lã | vilna |
| J487327 | die Akademie | B1 | academia | akadēmija |
| J834933 | die Grafik | B1 | romper | grafika |
| J490504 | cool | B1 | guay | forši |
| J388328 | die Software | B1 | software | programmatūra |
| J201854 | die Zahncreme | B1 | pasta de dientes | zobu pasta |
| J316303 | die Rufnummer | B1 | número de teléfono | tālruņa numurs |
| J501550 | minimal | B1 | mínimo | minimāls |
| J632704 | der Rechner | B1 | ordenador | dators |
| J490437 | das Steak | B1 | filete | steiks |
| J483934 | das Mineralwasser | B1 | agua mineral | minerālūdens |
| J549206 | unterschiedlich | B1 | diferente | atšķirīgs |
| J602627 | voraussichtlich | B1 | previsiblemente | paredzams |
| J635542 | der Elefant | B1 | acera | zilonis |
| J704140 | der Bundesrat | B1 | Consejo Federal | Bundesrāts |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J359916 | die Methode | B1 | método | metode |
| J916450 | worum | B1 | de qué | par ko |
| J557525 | hochladen | B1 | subir | augšupielādēt |
| J302764 | dekorieren | B1 | decorar | dekorēt |
| J456916 | zerstören | B1 | destruir | iznīcināt |
| J408179 | die Enttäuschung | B1 | decepción | vilšanās |
| J241803 | anzeigen | B1 | denunciar | ziņot (policijai) |
| J448356 | der Wohnort | B1 | lugar de residencia | dzīvesvieta |
| J454765 | der Anbieter | B1 | proveedor | pakalpojumu sniedzējs |
| J432719 | die Rückmeldung | B1 | respuesta | atgriezeniskā saite |
| J884322 | das Studio | B1 | estudio | studija |
| J280907 | beruflich | B1 | profesional | profesionāls |
| J709774 | ausländisch | B1 | extranjero • ārzemju | ārzemju |
| J299414 | pauschal | B1 | en total | kopumā |
| J848957 | der Spot | B1 | anuncio | reklāmas klips |
| J489910 | tippen | B1 | teclear | rakstīt (uz tastatūras) |
| J145305 | kritisch | B1 | crítico | kritisks |
| J199246 | die Migration | B1 | migración | migrācija |
| J572028 | die Ausnahme | B1 | excepción | izņēmums |
| J545542 | die Akademie | B1 | accademia | akadēmija |
| J318397 | die Präsentation | B1 | presentación | prezentācija |
| J983868 | konservativ | B1 | conservatore | konservatīvs |
| J887713 | der Killer | B1 | asesino | slepkava |
| J242095 | ausländisch | B1 | extranjero | ārzemju |
| J389040 | die Unterstützung | B1 | apoyo | atbalsts |
| J612295 | das Zeichen | B1 | efecto | zīme |
| J412180 | neulich | B1 | hace poco | nesen |
| J871880 | digital | B1 | digital | digitāls |
| J884011 | jederzeit | B1 | en cualquier momento | jebkurā laikā |
| J743000 | speziell | B1 | especial | īpašs |
| J600938 | die Trennung | B1 | separación | šķiršanās |
| J658684 | inklusive | B1 | incluido | ieskaitot |
| J456208 | der Lerner | B1 | estudiante | apguvējs |
| J137602 | das Erlebnis | B1 | experiencia | piedzīvojums |
| J885197 | ausschließlich | B1 | exclusivamente | tikai |
| J551082 | sinnvoll | B1 | sensato | jēgpilns |
| J614102 | die Teilzeit | B1 | media jornada | nepilna slodze |
| J147093 | zahlreich | B1 | numeroso | daudzi |
| J177170 | die Feuerwehr | B1 | bomberos | ugunsdzēsēji |
| J175195 | waagerecht | B1 | horizontal | horizontāls |
| J411547 | Ukraine | B1 | Ucrania | Ukraina |
| J918682 | die Mathe | B1 | matemáticas | matemātika |
| J289226 | anerkennen | B1 | reconocer | atzīt |
| J180855 | der Bundespräsident | B1 | presidente federal • federālais prezidents | federālais prezidents |
| J809473 | strafbar | B1 | punible | sodāms |
| J652752 | begrenzt | B1 | limitado | ierobežots |
| J984759 | die Infektion | B1 | infección | infekcija |
| J447007 | der Kursleiter | B1 | profesor del curso | kursa vadītājs |
| J735699 | anschließen | B1 | conectar | pieslēgt |
| J380343 | der Notruf | B1 | llamada de emergencia | ārkārtas izsaukums |
| J540747 | hinterher | B1 | después | pēc tam |
| J357712 | die Überzeugung | B1 | convicción • pārliecība | pārliecība |
| J603023 | das Hühnchen | B1 | pollo | cālis |
| J519194 | rechtlich | B1 | jurídico | juridisks |
| J597217 | die Zweitsprache | B1 | segunda lengua | otrā valoda |
| J120792 | Reform | B1 | reforma | reforma |
| J329459 | garantieren | B1 | garantizar | garantēt |
| J729873 | ernsthaft | B1 | serio | nopietns |
| J979652 | die Erhöhung | B1 | aumento | paaugstinājums |
| J217047 | betrunken | B1 | borracho | piedzēries |
| J997422 | das Verständnis | B1 | comprensión | sapratne |
| J575203 | die Übernachtung | B1 | pernoctación | nakšņošana |
| J419622 | der/das Terminal | B1 | terminal | terminālis |
| J648945 | die Zange | B1 | alicates | knaibles |
| J629552 | der Wirt | B1 | tabernero | krodzinieks |
| J408969 | der Ausdruck | B1 | expresión | izteiciens |
| J860660 | statistisch | B1 | estadístico | statistisks |
| J431637 | die Umfrage | B1 | encuesta | aptauja |
| J521581 | die Lehrstelle | B1 | plaza de aprendiz | mācekļa vieta |
| J545023 | der Bundeskanzler | B1 | canciller federal | federālais kanclers |
| J326316 | die Nachhilfe | B1 | clases particulares | privātstundas |
| J225038 | die Erholung | B1 | descanso | atpūta |
| J207121 | die Statistik | B1 | estadística | statistika |
| J902601 | der Laster | B1 | camión | kravas automašīna |
| J110864 | die Broschüre | B1 | folleto | brošūra |
| J404353 | der Einfall | B1 | ocurrencia | ideja |
| J167521 | runterwerfen | B1 | tirar abajo | nomest lejā |
| J414915 | erkältet | B1 | resfriado | saaukstējies |
| J171305 | salzig | B1 | salado | sāļš |
| J235771 | Schweiz | B1 | Suiza | Šveice |
| J889795 | einzahlen | B1 | ingresar | iemaksāt |
| J131034 | der Migrant | B1 | migrante | migrants |
| J261408 | der Bürgermeister | B1 | alcalde | mērs |
| J537890 | die Ausgabe | B1 | edición | izdevums |
| J380215 | das Buffet | B1 | bufé | bufete |
| J246993 | der Bundespräsident | B1 | presidente federal | federālais prezidents |
| J780938 | die Berufsschule | B1 | escuela de formación profesional | arodskola |
| J299672 | betreuen | B1 | atender | aprūpēt |
| J646786 | zukünftig | B1 | futuro | nākotnes |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J389613 | vornehm | B2 | distinto | cēls |
| J180711 | physisch | B2 | físico | fizisks |
| J398773 | die Mission | B2 | misión | misija |
| J434925 | der Generator | B2 | generador | ģenerators |
| J880945 | hinweg | B2 | por encima | pāri |
| J250635 | ergehen | B2 | ir | klāties |
| J368153 | das Motel | B2 | motel | motelis |
| J846031 | lausig | B2 | pésimo | nožēlojams |
| J687390 | die Uhrzeit | B2 | hora | pulksteņa laiks |
| J725032 | eigenartig | B2 | peculiar | savāds |
| J130574 | beeindruckt | B2 | impresionado | iespaidots |
| J911118 | winzig | B2 | diminuto | sīks |
| J335863 | simpel | B2 | de qué | vienkāršs |
| J311451 | der Baseball | B2 | béisbol | beisbols |
| J846774 | kommunizieren | B2 | comunicarse | sazināties |
| J835533 | verschonen | B2 | perdonar | saudzēt |
| J691459 | wegkommen | B2 | escaparse | tikt prom |
| J839986 | das Archiv | B2 | archivo | arhīvs |
| J758425 | die Schenke | B2 | taberna | krogs |
| J404161 | genetisch | B2 | genético | ģenētisks |
| J275863 | der Coach | B2 | entrenador | treneris |
| J790542 | ansonsten | B2 | por lo demás | citādi |
| J720854 | himmlisch | B2 | celestial | debešķīgs |
| J453213 | der Brite | B2 | británico | brits |
| J225808 | die Mafia | B2 | mafia | mafija |
| J426684 | abhauen | B2 | largarse | aizlaisties |
| J596773 | der Ritter | B2 | caballero | bruņinieks |
| J953353 | ausrasten | B2 | perder los estribos | zaudēt savaldību |
| J517927 | der Rebell | B2 | rebelde | dumpinieks |
| J439091 | rumlaufen | B2 | andar por ahí | staigāt apkārt |
| J452554 | die Liga | B2 | liga | līga |
| J954611 | hinrichten | B2 | ejecutar | sodīt ar nāvi |
| J577447 | der Geier | B2 | buitre | grifs |
| J710790 | der Jude | B2 | judío | ebrejs |
| J999764 | bemerkenswert | B2 | notable | ievērojams |
| J172236 | der Master | B2 | máster | maģistra grāds |
| J228576 | das Budget | B2 | presupuesto | budžets |
| J326524 | der Papa | B2 | papá | tētis |
| J489146 | aufwecken | B2 | despertar | pamodināt |
| J329038 | krachen | B2 | estrellarse | brīkšķēt |
| J847089 | antun | B2 | hacer | nodarīt |
| J863796 | benennen | B2 | nombrar • nosaukt | nosaukt |
| J320874 | aufbauen | B2 | construir | uzbūvēt |
| J137443 | auffinden | B2 | encontrar | atrast |
| J536842 | untergehen | B2 | hundirse | nogrimt |
| J799197 | beschneiden | B2 | podar | apgriezt |
| J560968 | der Eindringling | B2 | intruso | iebrucējs |
| J130483 | die Logik | B2 | lógica | loģika |
| J534504 | das Echo | B2 | eco | atbalss |
| J346967 | amerikanisch | B2 | estadounidense | amerikāņu |
| J279684 | zueinander | B2 | el uno al otro | vienam pret otru |
| J203498 | die Heirat | B2 | boda | laulības |
| J155427 | vorfahren | B2 | detenerse delante | piebraukt |
| J546759 | das Quartier | B2 | alojamiento | mītne |
| J639072 | verstorben | B2 | fallecido | miris |
| J772817 | herausfinden | B2 | averiguar | noskaidrot |
| J601007 | die Vision | B2 | visión | vīzija |
| J210795 | loswerden | B2 | deshacerse de | tikt vaļā |
| J418457 | ohnehin | B2 | de todos modos | tā kā tā |
| J570872 | hierbei | B2 | en esto | pie tam |
| J825036 | schwedisch | B2 | sueco | zviedru |
| J752262 | pinkeln | B2 | mear | čurāt |
| J401749 | hinfahren | B2 | ir allí | aizbraukt turp |
| J852321 | anstarren | B2 | mirar fijamente | blenzt |
| J729635 | die Wirklichkeit | B2 | realidad | īstenība |
| J913002 | zuschlagen | B2 | golpear | iesist |
| J994430 | nirgendwohin | B2 | a ninguna parte | nekur |
| J292012 | hopp | B2 | mismo | hop |
| J990006 | der/das Dschungel | B2 | selva | džungļi |
| J897002 | ausrechnen | B2 | calcular | aprēķināt |
| J801826 | die Suite | B2 | suite | luksusnumurs |
| J912226 | der Kommissar | B2 | comisario | komisārs |
| J397425 | verdorben | B2 | estropeado | sabojāts |
| J223740 | recherchieren | B2 | investigar | pētīt |
| J325411 | geheimnisvoll | B2 | misterioso | noslēpumains |
| J810189 | talentiert | B2 | talentoso | talantīgs |
| J557813 | der Altar | B2 | altar | altāris |
| J536424 | der Pfeil | B2 | flecha | bulta |
| J923369 | wiederhaben | B2 | recuperar | dabūt atpakaļ |
| J867333 | der Sensor | B2 | sensor | sensors |
| J602514 | der/das Tattoo | B2 | tatuaje | tetovējums |
| J580299 | kooperieren | B2 | cooperar | sadarboties |
| J293151 | aua | B2 | ay | ai |
| J497297 | das Komitee | B2 | comité | komiteja |
| J494718 | spendieren | B2 | invitar | izmaksāt |
| J477011 | hinkriegen | B2 | conseguir | padarīt |
| J694860 | die Autopsie | B2 | autopsia | autopsija |
| J606538 | das Experiment | B2 | experimento | eksperiments |
| J357663 | das Kokain | B2 | cocaína | kokaīns |
| J157281 | ruinieren | B2 | arruinar | sabojāt |
| J206375 | wissenschaftlich | B2 | científico | zinātnisks |
| J675960 | der Herzog | B2 | duque | hercogs |
| J100088 | mies | B2 | malo | slikts |
| J604563 | der Boss | B2 | jefe | boss |
| J324502 | anfassen | B2 | tocar | pieskarties |
| J903377 | erstechen | B2 | apuñalar | nodurt |
| J101265 | arabisch | B2 | árabe | arābu |
| J245712 | der Liebhaber | B2 | amante | mīlētājs |
| J884231 | pusten | B2 | soplar | pūst |
| J527302 | die Rakete | B2 | cohete | raķete |
| J548472 | nee | B2 | no | nē |
| J759104 | die Kombination | B2 | anhelar | kombinācija |
| J625221 | liebevoll | B2 | cariñoso | mīlošs |
| J651062 | mitfahren | B2 | ir con | braukt līdzi |
| J238582 | das Pony | B2 | poni | ponijs |
| J898727 | das Exemplar | B2 | ejemplar | eksemplārs |
| J205715 | durchdrehen | B2 | perder los nervios | zaudēt savaldību |
| J738840 | der Franzose | B2 | francés | francūzis |
| J647582 | das Motiv | B2 | motivo | motīvs |
| J645689 | das Privileg | B2 | privilegio | privilēģija |
| J127892 | auffliegen | B2 | ser descubierto | tikt atklātam |
| J967514 | klauen | B2 | robar | zagt |
| J147105 | plagen | B2 | atormentar | mocīt |
| J272691 | durchsuchen | B2 | registrar | pārmeklēt |
| J364331 | der Krieger | B2 | guerrero | karotājs |
| J172940 | der Zugriff | B2 | acceso | piekļuve |
| J593245 | nervig | B2 | pesado | kaitinošs |
| J327720 | betreten | B2 | entrar en | ieiet |
| J594528 | pur | B2 | puro | tīrs |
| J580079 | der Trip | B2 | viaje • brauciens | brauciens |
| J274641 | gigantisch | B2 | gigantesco | gigantisks |
| J671620 | definitiv | B2 | definitivamente | noteikti |
| J676216 | der/das Radar | B2 | radar | radars |
| J922290 | heimkommen | B2 | volver a casa | pārnākt mājās |
| J532909 | die Dankbarkeit | B2 | gratitud | pateicība |
| J929241 | quietschen | B2 | chirriar | čīkstēt |
| J834885 | verhungern | B2 | morir de hambre | nomirt badā |
| J243972 | anschreien | B2 | gritar a | uzkliegt |
| J522656 | sacht | B2 | suavemente | viegli |
| J636049 | der Reiz | B2 | atractivo | pievilcība |
| J226293 | der Krach | B2 | ruido | troksnis |
| J693483 | bedauerlich | B2 | lamentable | nožēlojams |
| J464320 | anstatt | B2 | en lugar de | tā vietā |
| J754298 | das Dinner | B2 | desactivar | vakariņas |
| J943177 | aufsteigen | B2 | ascender | pacelties |
| J593131 | der Gestank | B2 | hedor | smirdoņa |
| J393927 | das Autogramm | B2 | autógrafo | autogrāfs |
| J377030 | lutschen | B2 | chupar • sūkāt | sūkāt |
| J824628 | fernhalten | B2 | mantener alejado | turēt pa gabalu |
| J894240 | der Zentimeter | B2 | centímetro | centimetrs |
| J376257 | absehen | B2 | prever | paredzēt |
| J799181 | West | B2 | por qué | rietumi |
| J839946 | pervers | B2 | pervertido | perverss |
| J753782 | die Veranda | B2 | veranda | veranda |
| J367268 | rauslassen | B2 | dejar salir | izlaist ārā |
| J845468 | ungern | B2 | de mala gana | negribīgi |
| J435662 | fertigmachen | B2 | terminar | pabeigt |
| J309939 | flirten | B2 | coquetear | flirtēt |
| J861284 | der Check | B2 | revisión | pārbaude |
| J117428 | ablaufen | B2 | transcurrir | noritēt |
| J368191 | der Kram | B2 | princesa | krāmi |
| J743731 | ticken | B2 | hacer tictac | tikšķēt |
| J255009 | andermal | B2 | otro día | citreiz |
| J829373 | irgendwer | B2 | alguien | kāds |
| J707681 | der Football | B2 | fútbol americano | amerikāņu futbols |
| J784469 | der Trank | B2 | poción | dzēriens |
| J955176 | die Legende | B2 | leyenda | leģenda |
| J809187 | die Kombination | B2 | combinación | kombinācija |
| J141768 | logisch | B2 | lógico | loģisks |
| J419085 | vorgehen | B2 | proceder | rīkoties |
| J570891 | vorbeischauen | B2 | pasarse | ienākt ciemos |
| J666772 | lutschen | B2 | chupar | sūkāt |
| J319914 | verziehen | B2 | torcer | saviebt (seju) |
| J201116 | auffangen | B2 | atrapar | noķert |
| J545999 | der Euro | B2 | euro | eiro |
| J740944 | evakuieren | B2 | evacuar | evakuēt |
| J985782 | unfassbar | B2 | increíble | neaptverams |
| J782480 | hinsetzen | B2 | sentarse | apsēsties |
| J388222 | der Kram | B2 | trastos | krāmi |
| J936096 | losgehen | B2 | empezar | sākties |
| J711744 | die Zeremonie | B2 | ceremonia | ceremonija |
| J607311 | das Universum | B2 | universo | Visums |
| J589199 | die Ausschau | B2 | vigilancia | raudzīšanās |
| J213555 | betteln | B2 | mendigar | ubagot |
| J957342 | christlich | B2 | cristiano | kristīgs |
| J234444 | flippen | B2 | lanzar una moneda | uzsist (monētu) |
| J295825 | mittlerweile | B2 | entretanto | pa to laiku |
| J437353 | der Schurke | B2 | villano | nelietis |
| J863520 | simpel | B2 | simple | vienkāršs |
| J262952 | staatlich | B2 | estatal | valsts |
| J127266 | drunter | B2 | debajo | apakšā |
| J221830 | mitspielen | B2 | participar | spēlēt līdzi |
| J298082 | die Fee | B2 | hada | feja |
| J279361 | das Anwesen | B2 | finca | muiža |
| J284745 | reichlich | B2 | abundante | bagātīgs |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J416416 | die Zauberei | B2 | magia | burvestība |
| J311837 | wundervoll | B2 | maravilloso | brīnišķīgs |
| J232687 | freigeben | B2 | liberar | atbrīvot |
| J759967 | bunkern | B2 | acaparar | uzkrāt |
| J867653 | der Berliner | B2 | berlinés | berlīnietis |
| J844727 | das Profil | B2 | perfil | profils |
| J358789 | der Bischof | B2 | obispo | bīskaps |
| J287110 | charmant | B2 | encantador | burvīgs |
| J713901 | der Spion | B2 | espía | spiegs |
| J378018 | durchstehen | B2 | superar | izturēt |
| J559348 | der Abdruck | B2 | huella | nospiedums |
| J962541 | weglaufen | B2 | huir | aizbēgt |
| J349580 | die Schublade | B2 | cajón | atvilktne |
| J544902 | beeindruckt | B2 | impressionado | iespaidots |
| J738509 | vorwerfen | B2 | reprochar | pārmest |
| J484364 | anheuern | B2 | contratar | nolīgt |
| J773575 | der Feigling | B2 | cobarde | gļēvulis |
| J457432 | homosexuell | B2 | homosexual | homoseksuāls |
| J613940 | immerhin | B2 | al fin y al cabo | tomēr |
| J742863 | das Klo | B2 | váter | tualete |
| J229978 | der Spinner | B2 | chiflado | trakulis |
| J268994 | schnallen | B2 | pillar | saprast (sarunvalodā) |
| J927698 | die Medaille | B2 | medalla | medaļa |
| J252859 | der Terrorist | B2 | terrorista | terorists |
| J188347 | weitergeben | B2 | pasar | nodot tālāk |
| J812419 | dreckig | B2 | sucio | netīrs |
| J486935 | der Produzent | B2 | productor | producents |
| J659854 | identisch | B2 | idéntico | identisks |
| J869525 | der Zwang | B2 | coacción | piespiešana |
| J473404 | der Transporter | B2 | furgoneta | furgons |
| J586745 | die Zigarre | B2 | puro | cigārs |
| J603616 | der Teufel | B2 | diablo | velns |
| J297961 | die Mama | B2 | mamá | mamma |
| J741554 | der Wolf | B2 | lobo | vilks |
| J739848 | der Ermittler | B2 | investigador | izmeklētājs |
| J116414 | vermasseln | B2 | fastidiar | sabojāt |
| J858754 | spirituell | B2 | espiritual | garīgs |
| J553716 | der Riese | B2 | gigante | milzis |
| J901199 | selbe | B2 | mismo | tas pats |
| J958705 | beichten | B2 | confesar | izsūdzēt grēkus |
| J104597 | West | B2 | oeste | rietumi |
| J172973 | erstatten | B2 | reembolsar • atlīdzināt | atlīdzināt |
| J784558 | der Engel | B2 | ángel | eņģelis |
| J244655 | schubsen | B2 | empujar | pagrūst |
| J694175 | der Verlass | B2 | fiabilidad | paļaušanās |
| J288199 | einbauen | B2 | instalar | iebūvēt |
| J338372 | das Wrack | B2 | contratar | vraks |
| J231360 | der Schwachkopf | B2 | imbécil | muļķis |
| J265955 | aufgrund | B2 | debido a | sakarā ar |
| J786417 | elektronisch | B2 | electrónico | elektronisks |
| J199136 | der Karton | B2 | caja de cartón | kartona kaste |
| J871501 | vorbeikommen | B2 | pasarse | iegriezties |
| J281173 | der Admiral | B2 | almirante | admirālis |
| J292847 | die Staffel | B2 | temporada | sezona (seriāla) |
| J569888 | erneut | B2 | de nuevo | atkal |
| J396770 | der Standort | B2 | ubicación | atrašanās vieta |
| J294675 | erstklassig | B2 | de primera | pirmklasīgs |
| J137459 | komplex | B2 | complejo | komplekss |
| J618371 | kassieren | B2 | cobrar • iekasēt | iekasēt |
| J335528 | anonym | B2 | anónimo | anonīms |
| J282577 | das Biest | B2 | bestia | zvērs |
| J531305 | irgendjemand | B2 | alguien | kāds |
| J890441 | wonach | B2 | qué | pēc kā |
| J631876 | der Kommandant | B2 | comandante | komandieris |
| J476123 | die Version | B2 | versión | versija |
| J562480 | der Anhang | B2 | anexo | pielikums |
| J949430 | sicherlich | B2 | seguramente | noteikti |
| J153436 | auftauchen | B2 | aparecer | parādīties |
| J956931 | der Abgeordneter | B2 | diputado | deputāts |
| J748480 | woanders | B2 | en otra parte | kaut kur citur |
| J994577 | der Tower | B2 | torre de control | vadības tornis |
| J578807 | medizinisch | B2 | médico | medicīnisks |
| J693753 | der Gewinner | B2 | ganador | uzvarētājs |
| J339785 | fies | B2 | malo | nejauks |
| J575222 | besagen | B2 | significar | nozīmēt |
| J627382 | wiederkommen | B2 | volver | atnākt atpakaļ |
| J956197 | wegnehmen | B2 | quitar | atņemt |
| J494650 | stundenlang | B2 | durante horas | stundām ilgi |
| J218126 | die Perle | B2 | perla | pērle |
| J663413 | womit | B2 | con qué | ar ko |
| J270644 | das Ross | B2 | corcel | zirgs |
| J980129 | weltweit | B2 | en todo el mundo | pasaulē |
| J641129 | wovon | B2 | de qué | no kā |
| J757914 | die Geisel | B2 | rehén | ķīlnieks |
| J172064 | das Timing | B2 | sincronización | laika izvēle |
| J608705 | zufolge | B2 | según | saskaņā ar |
| J846091 | ahnen | B2 | intuir | nojaust |
| J745262 | der Highway | B2 | autopista | šoseja |
| J158934 | der Nachtisch | B2 | postre | deserts |
| J678833 | die Pasta | B2 | pasta | pasta (makaroni) |
| J537824 | verfluchen | B2 | maldecir | nolādēt |
| J145091 | wund | B2 | herido | ievainots |
| J203747 | der Japaner | B2 | japonés | japānis |
| J634298 | der Deal | B2 | trato | darījums |
| J930248 | das Tagebuch | B2 | diario | dienasgrāmata |
| J468505 | der Kater | B2 | gato macho | runcis |
| J334937 | die Bande | B2 | banda | banda |
| J380293 | die Story | B2 | historia | stāsts |
| J283443 | hiermit | B2 | por la presente | ar šo |
| J895789 | spanisch | B2 | español | spāņu |
| J333899 | reinziehen | B2 | meter | ievilkt |
| J813571 | die Pest | B2 | peste | mēris |
| J492826 | davonkommen | B2 | librarse | izsprukt |
| J364428 | kichern | B2 | reírse por lo bajo | ķiķināt |
| J143125 | durchgeknallt | B2 | chiflado | sajucis |
| J107807 | aufteilen | B2 | repartir | sadalīt |
| J836557 | die Einsamkeit | B2 | soledad | vientulība |
| J590279 | verbannen | B2 | desterrar | izraidīt |
| J911407 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J339776 | der Samurai | B2 | samurái | samurajs |
| J843728 | widerfahren | B2 | suceder | notikt (ar kādu) |
| J223739 | diesmal | B2 | esta vez | šoreiz |
| J928662 | hiervon | B2 | de esto | no šī |
| J948144 | wiedererkennen | B2 | reconocer | atpazīt |
| J312764 | die Statue | B2 | estatua | statuja |
| J131254 | der Dolch | B2 | puñal | duncis |
| J321970 | infrage | B2 | en cuestión | apšaubāms |
| J902325 | armselig | B2 | miserable | nožēlojams |
| J615331 | hoffnungslos | B2 | desesperado | bezcerīgs |
| J708820 | der Vetter | B2 | primo | brālēns |
| J605143 | letztendlich | B2 | al final | galu galā |
| J712909 | der Abzug | B2 | deducción | atvilkšana |
| J488723 | der Albtraum | B2 | pesadilla | murgs |
| J944177 | vergraben | B2 | enterrar | aprakt |
| J866595 | irisch | B2 | irlandés | īru |
| J288116 | das Wrack | B2 | restos del naufragio | vraks |
| J167413 | die Schenke | B2 | en la medida en que | krogs |
| J769731 | heulen | B2 | llorar | raudāt |
| J444456 | das Attentat | B2 | atentado | atentāts |
| J782099 | sexuell | B2 | sexual | seksuāls |
| J291443 | infizieren | B2 | infectar | inficēt |
| J214519 | der Applaus | B2 | aplauso | aplausi |
| J942401 | klappern | B2 | traquetear | klabēt |
| J383564 | der Zwerg | B2 | enano | rūķis |
| J495419 | engagieren | B2 | contratar | angažēt |
| J759059 | der Anfall | B2 | ataque | lēkme |
| J528962 | der Herrgott | B2 | Dios | Dievs Kungs |
| J579068 | aufbringen | B2 | reunir | sagādāt |
| J364912 | runter | B2 | abajo | lejā |
| J262686 | aufdecken | B2 | destapar | atklāt |
| J488268 | stattdessen | B2 | en cambio | tā vietā |
| J937412 | hinkommen | B2 | llegar | nokļūt |
| J428326 | der Yankee | B2 | ianque | jenkijs |
| J274478 | wozu | B2 | para qué | kam |
| J129120 | der Prophet | B2 | profeta | pravietis |
| J674029 | sicherstellen | B2 | asegurar | nodrošināt |
| J101626 | zur | B2 | à | uz (zu + der) |
| J772033 | der Kaiser | B2 | emperador | ķeizars |
| J277877 | der/das Alien | B2 | extraterrestre | citplanētietis |
| J366166 | die Klippe | B2 | acantilado | klints |
| J775447 | ausprobieren | B2 | probar | izmēģināt |
| J128217 | primitiv | B2 | primitivo | primitīvs |
| J532425 | das Zeug | B2 | cosas | lietas |
| J670703 | bewaffnen | B2 | armar | apbruņot |
| J246750 | nachsehen | B2 | comprobar | pārbaudīt |
| J874948 | erschaffen | B2 | crear | radīt |
| J347603 | abwischen | B2 | limpiar | noslaucīt |
| J172772 | dahinter | B2 | detrás | aiz tā |
| J248731 | moralisch | B2 | moral | morāls |
| J910733 | die Formel | B2 | fórmula | formula |
| J211694 | der Senator | B2 | senador | senators |
| J553138 | auftreiben | B2 | conseguir | sadabūt |
| J723122 | sichergehen | B2 | asegurarse | pārliecināties |
| J623947 | die Melodie | B2 | melodia | melodija |
| J149188 | die Mutti | B2 | mamá | mammīte |
| J999835 | enorm | B2 | enorme | milzīgs |
| J365578 | die Funktion | B2 | función | funkcija |
| J320556 | zur | B2 | a la | uz (zu + der) |
| J952190 | die Kutsche | B2 | carruaje | kariete |
| J663703 | erstellen | B2 | crear | izveidot |
| J571367 | das Meeting | B2 | reunión | sanāksme |
| J888459 | psychologisch | B2 | psicológico | psiholoģisks |
| J305935 | der Stopp | B2 | alto | stop |
| J128764 | die Halluzination | B2 | alucinación | halucinācija |
| J231461 | die Zelle | B2 | celda | kamera |
| J320171 | womit | B2 | con qué • ar ko | ar ko |
| J636815 | die Kompanie | B2 | compañía | rota |
| J979929 | die Patrouille | B2 | patrulla | patruļa |
| J291790 | der Diener | B2 | criado | kalps |
| J930795 | russisch | B2 | ruso | krievu |
| J484227 | die Kommode | B2 | cómoda | kumode |
| J477871 | staatlich | B2 | entrar en | valsts |
| J997566 | der Herzinfarkt | B2 | infarto | infarkts |
| J129622 | neidisch | B2 | envidioso | skaudīgs |
| J919778 | das Geschrei | B2 | griterío | kliegšana |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J337493 | das Motto | B2 | lema | devīze |
| J236875 | entgehen | B2 | escapar | izvairīties |
| J725015 | umbringen | B2 | matar | nogalināt |
| J124373 | der Amerikaner | B2 | estadounidense | amerikānis |
| J299114 | wobei | B2 | con lo cual | pie kam |
| J661021 | dastehen | B2 | estar ahí | stāvēt |
| J171006 | schmuggeln | B2 | contrabandear | kontrabandēt |
| J708922 | wiehern | B2 | relinchar | zviegt |
| J572032 | das Finale | B2 | final | fināls |
| J880284 | vertreiben | B2 | expulsar | padzīt |
| J269922 | das Dinner | B2 | cena | vakariņas |
| J497500 | vielmals | B2 | muchas | daudzkārt |
| J942828 | das Angesicht | B2 | rostro | seja |
| J702502 | der Kumpel | B2 | colega | draugs |
| J467000 | klarmachen | B2 | dejar claro | izskaidrot |
| J106036 | ausfindig | B2 | localizar | atrodams (ausfindig machen) |
| J841003 | bluffen | B2 | farolear | blefot |
| J154082 | der Clown | B2 | payaso | klauns |
| J163900 | der Pirat | B2 | pirata | pirāts |
| J700635 | einbringen | B2 | aportar | ienest |
| J303212 | die Kreatur | B2 | criatura | radījums |
| J792701 | der/das Shuttle | B2 | lanzadera | maršruta transports |
| J818018 | der Mandant | B2 | cliente | klients (advokāta) |
| J898313 | wimmern | B2 | sermón | vaidēt |
| J460957 | provozieren | B2 | provocar | provocēt |
| J871222 | zusammenbrechen | B2 | derrumbarse | sabrukt |
| J237818 | schnattern | B2 | parlotear | pļāpāt |
| J709066 | runterkommen | B2 | bajar | nokāpt lejā |
| J228415 | der Aufstand | B2 | sublevación | sacelšanās |
| J570864 | reinlegen | B2 | engañar | piemānīt |
| J546694 | beinhalten | B2 | contener | ietvert |
| J886020 | die Lektion | B2 | lección | mācība |
| J130155 | hinweg | B2 | autopsia | pāri |
| J823457 | der Komplize | B2 | cómplice | līdzdalībnieks |
| J416433 | psychisch | B2 | psíquico | psihisks |
| J441811 | die Strategie | B2 | estrategia | stratēģija |
| J857300 | die Drohne | B2 | dron | drons |
| J345329 | durchziehen | B2 | llevar a cabo | novest līdz galam |
| J119438 | kommunizieren | B2 | infundir | sazināties |
| J168673 | der Kardinal | B2 | cardenal | kardināls |
| J473432 | die Chemikalie | B2 | sustancia química | ķīmiska viela |
| J344746 | hilfreich | B2 | útil | noderīgs |
| J723562 | die Meile | B2 | milla | jūdze |
| J219097 | klammern | B2 | aferrarse | pieķerties |
| J372001 | der Donut | B2 | dónut | virtulis |
| J959203 | die Trompete | B2 | trompeta | trompete |
| J501434 | die Website | B2 | sitio web | tīmekļa vietne |
| J134449 | woraus | B2 | de qué | no kā |
| J408541 | hopp | B2 | hop | hop |
| J779338 | der Freak | B2 | friki | dīvainis |
| J362876 | der Schwachsinn | B2 | tontería | muļķības |
| J667292 | anderthalb | B2 | uno y medio | pusotra |
| J354898 | das Anzeichen | B2 | indicio | pazīme |
| J728766 | vorgeben | B2 | fingir | izlikties |
| J258959 | der Cent | B2 | céntimo | cents |
| J290766 | der Bock | B2 | macho cabrío | āzis |
| J499664 | der Bursche | B2 | muchacho | puisis |
| J771087 | die Abreise | B2 | salida | aizbraukšana |
| J532231 | eklig | B2 | asqueroso | pretīgs |
| J775005 | rauskommen | B2 | salir | iznākt ārā |
| J374112 | verwunden | B2 | herir | ievainot |
| J389046 | erstatten | B2 | reembolsar | atlīdzināt |
| J113717 | das Mail | B2 | correo electrónico | e-pasts |
| J549575 | der Sultan | B2 | sultán | sultāns |
| J332391 | derzeit | B2 | actualmente | pašlaik |
| J835502 | irgendetwas | B2 | algo | kaut kas |
| J254512 | der Schuft | B2 | canalla | nelietis |
| J855518 | massiv | B2 | macizo | masīvs |
| J316529 | offensichtlich | B2 | obviamente | acīmredzami |
| J600436 | reingehen | B2 | entrar | ieiet iekšā |
| J356460 | rausgehen | B2 | salir | iziet ārā |
| J170270 | wollen | B2 | querer | gribēt |
| J475199 | beeindrucken | B2 | impresionar | atstāt iespaidu |
| J572339 | der Fang | B2 | captura | loms |
| J946187 | lesbisch | B2 | lesbiana | lesbisks |
| J436090 | doof | B2 | mexicano | stulbs |
| J674839 | der Astronaut | B2 | astronauta | astronauts |
| J878867 | vornehm | B2 | distinguido | cēls |
| J884236 | der Single | B2 | soltero | neprecēts cilvēks |
| J779313 | nochmal | B2 | otra vez | vēlreiz |
| J459862 | die Ewigkeit | B2 | eternidad | mūžība |
| J357297 | flehen | B2 | suplicar | lūgties |
| J119704 | entfernt | B2 | lejano | attāls |
| J332098 | aufwachsen | B2 | crecer | uzaugt |
| J955881 | beeindruckend | B2 | impresionante | iespaidīgs |
| J223745 | der Marsch | B2 | marcha | maršs |
| J107989 | der Jeep | B2 | jeep | džips |
| J985164 | die Enge | B2 | estrechez | šaurība |
| J316575 | der Flecken | B2 | mancha | traips |
| J837825 | die Reichweite | B2 | alcance | sniedzamība |
| J144831 | verloren | B2 | perdido | pazudis |
| J840698 | der Herrscher | B2 | soberano | valdnieks |
| J891632 | entschieden | B2 | decidido | apņēmīgs |
| J271033 | ducken | B2 | agacharse | pieliekties |
| J162474 | der Priester | B2 | sacerdote | priesteris |
| J659665 | der Kommunist | B2 | comunista | komunists |
| J235613 | der Assistent | B2 | asistente | asistents |
| J583180 | krass | B2 | bestial | krass |
| J327515 | schiefgehen | B2 | salir mal | neizdoties |
| J703090 | offenbaren | B2 | revelar | atklāt |
| J257678 | weiterhin | B2 | todavía | arī turpmāk |
| J140221 | das Argument | B2 | argumento | arguments |
| J944307 | zusammenarbeiten | B2 | colaborar | sadarboties |
| J907147 | ausflippen | B2 | flipar | zaudēt savaldību |
| J760064 | wegtreten | B2 | retirarse | atkāpties |
| J909929 | die Sirene | B2 | sirena | sirēna |
| J710757 | der Araber | B2 | árabe | arābs |
| J717338 | der Knabe | B2 | muchacho | zēns |
| J556858 | definieren | B2 | definir | definēt |
| J613640 | das Schicksal | B2 | destino | liktenis |
| J319523 | mitbekommen | B2 | enterarse | uztvert |
| J121873 | der Zauber | B2 | magia | burvība |
| J107742 | exzellent | B2 | excelente | izcils |
| J240740 | abschneiden | B2 | cortar | nogriezt |
| J794970 | aufsetzen | B2 | ponerse | uzlikt |
| J604893 | verfehlen | B2 | fallar • netrāpīt | netrāpīt |
| J953188 | verdecken | B2 | tapar | aizsegt |
| J168047 | scannen | B2 | escanear | skenēt |
| J203870 | rauskriegen | B2 | averiguar | izdibināt |
| J122472 | angucken | B2 | mirar | apskatīt |
| J472308 | einfangen | B2 | capturar | noķert |
| J884218 | der Prinz | B2 | príncipe | princis |
| J241217 | der Henker | B2 | verdugo | bende |
| J882169 | hochgehen | B2 | explotar | uzsprāgt |
| J297219 | der Raub | B2 | robo | laupīšana |
| J849324 | die Auszeit | B2 | descanso | pārtraukums |
| J172351 | die Substanz | B2 | sustancia | viela |
| J960667 | herbringen | B2 | traer aquí | atnest šurp |
| J888413 | der Pool | B2 | piscina | baseins |
| J459089 | der Champion | B2 | campeón | čempions |
| J376979 | der Leutnant | B2 | teniente | leitnants |
| J777362 | apropos | B2 | a propósito | starp citu |
| J143824 | der Knecht | B2 | mozo | kalps |
| J890851 | der Samurai | B2 | samurai | samurajs |
| J502839 | keineswegs | B2 | de ninguna manera | nekādā ziņā |
| J457957 | der Abschaum | B2 | escoria | padibenes |
| J990544 | die Episode | B2 | episodio | sērija |
| J833004 | das Anwesen | B2 | propriedade | muiža |
| J530736 | fesseln | B2 | atar | sasiet |
| J506867 | bewirken | B2 | provocar | panākt |
| J826240 | ausrauben | B2 | robar | aplaupīt |
| J473195 | kassieren | B2 | cobrar | iekasēt |
| J589594 | der Zauberer | B2 | mago | burvis |
| J167151 | der Status | B2 | estatus | statuss |
| J558794 | heikel | B2 | delicado | delikāts |
| J788413 | der Psychiater | B2 | psiquiatra | psihiatrs |
| J100520 | die Galaxie | B2 | galaxia | galaktika |
| J343687 | die Predigt | B2 | sermón | sprediķis |
| J497384 | vorsprechen | B2 | hacer una audición | noklausīties (aktierim) |
| J422283 | der Alkoholiker | B2 | alcohólico | alkoholiķis |
| J680741 | die Allianz | B2 | alianza | alianse |
| J907454 | dramatisch | B2 | dramático | dramatisks |
| J467967 | ansetzen | B2 | fijar | noteikt (laiku) |
| J526367 | der Psychopath | B2 | psicópata | psihopāts |
| J558948 | hierherkommen | B2 | venir aquí | atnākt šurp |
| J876340 | hinterlassen | B2 | dejar | atstāt |
| J198747 | der Teddy | B2 | osito de peluche | rotaļu lācītis |
| J738914 | japanisch | B2 | japonés | japāņu |
| J864252 | vergeben | B2 | perdonar | piedot |
| J489150 | voreilig | B2 | precipitado | pārsteidzīgs |
| J437442 | die Crew | B2 | tripulación | apkalpe |
| J893235 | dran | B2 | en ello | klāt |
| J277831 | irgend | B2 | algún | kaut |
| J790000 | die Villa | B2 | villa | villa |
| J579376 | verleihen | B2 | prestar | aizdot |
| J220176 | das Halloween | B2 | Halloween | Helovīns |
| J251069 | der Informant | B2 | informante | informators |
| J357165 | bereithalten | B2 | tener preparado | turēt gatavībā |
| J703732 | italienisch | B2 | italiano | itāļu |
| J624344 | taugen | B2 | servir | derēt |
| J343007 | heutzutage | B2 | hoy en día | mūsdienās |
| J704583 | der Bandit | B2 | bandido | bandīts |
| J568199 | der Tiger | B2 | tigre | tīģeris |
| J496997 | der Besitz | B2 | propiedad | īpašums |
| J466219 | bedrohlich | B2 | amenazante | draudīgs |
| J810502 | das Visier | B2 | mira | tēmeklis |
| J538763 | das Pfund | B2 | libra | mārciņa |
| J455243 | vorerst | B2 | por ahora | pagaidām |
| J893288 | die Wende | B2 | giro | pagrieziens |
| J297840 | adoptieren | B2 | adoptar | adoptēt |
| J567915 | der Orden | B2 | condecoración | ordenis |
| J126782 | angucken | B2 | mirar • apskatīt | apskatīt |
| J813780 | das Outfit | B2 | atuendo | tērps |
| J646068 | der Scherz | B2 | broma | joks |
| J317543 | wehren | B2 | defenderse | aizstāvēties |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J267247 | zurecht | B2 | con razón | pareizi |
| J573295 | die Karre | B2 | cacharro | vecs auto |
| J334010 | segnen | B2 | bendecir | svētīt |
| J928654 | das Gebiss | B2 | dentadura | zobi |
| J654326 | ausstehen | B2 | soportar | ciest |
| J743782 | der Jet | B2 | reactor | reaktīvā lidmašīna |
| J492665 | der Helikopter | B2 | helicóptero | helikopters |
| J984132 | die Konzentration | B2 | concentración | koncentrēšanās |
| J192244 | der Hai | B2 | tiburón | haizivs |
| J235447 | benommen | B2 | aturdido | apdullis |
| J739529 | quitt | B2 | en paz | kvit |
| J107789 | eingreifen | B2 | intervenir | iejaukties |
| J635979 | aufsuchen | B2 | visitar | apmeklēt |
| J230487 | piepen | B2 | pitar | pīkstēt |
| J489977 | riskant | B2 | arriesgado | riskants |
| J551937 | antik | B2 | antiguo | antīks |
| J589082 | die Emotion | B2 | emoción | emocija |
| J454826 | zerrissen | B2 | roto | saplēsts |
| J458301 | der Ranger | B2 | guardabosques | mežsargs |
| J213236 | der Thron | B2 | trono | tronis |
| J536541 | das Medium | B2 | médium • medijs | medijs |
| J512809 | nachkommen | B2 | seguir | nākt pakaļ |
| J624077 | das Casino | B2 | casino | kazino |
| J516908 | der Chauffeur | B2 | chófer | šoferis |
| J560618 | involvieren | B2 | involucrar | iesaistīt |
| J165950 | aktivieren | B2 | activar | aktivizēt |
| J853920 | weswegen | B2 | por qué | kāpēc |
| J248271 | das Monster | B2 | monstruo | briesmonis |
| J736905 | woran | B2 | en qué | pie kā |
| J458541 | hinbringen | B2 | llevar | aiznest |
| J691392 | der Trip | B2 | viaje | brauciens |
| J343778 | unterliegen | B2 | perder | zaudēt |
| J681922 | unsichtbar | B2 | invisible | neredzams |
| J658393 | der Wahnsinn | B2 | locura | neprāts |
| J878098 | deaktivieren | B2 | desactivar | deaktivizēt |
| J694256 | ausdenken | B2 | inventar | izdomāt |
| J178203 | stellvertretend | B2 | adjunto | vietnieka |
| J764527 | die Invasion | B2 | invasión | iebrukums |
| J731900 | katholisch | B2 | católico | katolisks |
| J591903 | der Klient | B2 | cliente | klients |
| J119682 | die Wanze | B2 | chinche | blakts |
| J234066 | rausholen | B2 | sacar | izvilkt ārā |
| J211361 | ihretwegen | B2 | por ella | viņas dēļ |
| J466609 | einzigartig | B2 | único | unikāls |
| J614598 | kontaktieren | B2 | contactar | sazināties |
| J460570 | besoffen | B2 | borracho | piedzēries |
| J676805 | pennen | B2 | dormir | gulēt (sarunvalodā) |
| J644571 | der/das Safe | B2 | caja fuerte | seifs |
| J163538 | das Quartier | B2 | alojamento | mītne |
| J430372 | inspirieren | B2 | inspirar | iedvesmot |
| J620410 | die Phase | B2 | fase | fāze |
| J958221 | mexikanisch | B2 | mexicano | meksikāņu |
| J574255 | der Look | B2 | estilo | izskats |
| J453695 | die Ranch | B2 | rancho | rančo |
| J406018 | schnappen | B2 | agarrar | sagrābt |
| J706426 | ermorden | B2 | asesinar | noslepkavot |
| J629693 | der Sektor | B2 | sector | sektors |
| J310512 | zart | B2 | tierno | maigs |
| J451911 | der Graf | B2 | conde | grāfs |
| J286243 | der/das Kilo | B2 | kilo | kilograms |
| J983459 | der Tumor | B2 | tumor | audzējs |
| J646747 | das Kompliment | B2 | cumplido | kompliments |
| J426784 | der Revolver | B2 | revólver | revolveris |
| J981925 | wegwerfen | B2 | tirar | izmest |
| J516135 | registrieren | B2 | registrar | reģistrēt |
| J436354 | das Nickerchen | B2 | siesta | snauda |
| J172666 | der Kurier | B2 | mensajero | kurjers |
| J360423 | der Butler | B2 | mayordomo | sulainis |
| J130771 | misstrauisch | B2 | desconfiado | neuzticīgs |
| J799746 | die Dimension | B2 | dimensión | dimensija |
| J243754 | rummachen | B2 | enrollarse | skūpstīties |
| J699578 | kreischen | B2 | chillar | spiegt |
| J854371 | das Schwert | B2 | espada | zobens |
| J847314 | der Whisky | B2 | whisky | viskijs |
| J256034 | basieren | B2 | basarse | balstīties |
| J106144 | der Tempel | B2 | templo | templis |
| J920203 | der Yankee | B2 | yanqui | jenkijs |
| J877028 | englisch | B2 | inglés | angļu |
| J999033 | der Knall | B2 | estallido | blīkšķis |
| J454821 | hingehen | B2 | ir allí | aiziet turp |
| J742741 | herrje | B2 | madre mía | ak vai |
| J583077 | weitergehen | B2 | seguir | iet tālāk |
| J483191 | reinkommen | B2 | entrar | ienākt |
| J666480 | das Turnier | B2 | torneo | turnīrs |
| J610387 | sehnen | B2 | anhelar | ilgoties |
| J887945 | der Baron | B2 | barón | barons |
| J263595 | der Flieger | B2 | avión | lidmašīna |
| J395490 | der/das Level | B2 | nivel | līmenis |
| J649943 | der Zaun | B2 | valla | žogs |
| J955397 | auslassen | B2 | omitir | izlaist |
| J116052 | bestens | B2 | perfectamente | vislabāk |
| J117033 | igitt | B2 | puaj | fui |
| J336028 | antreten | B2 | asumir | stāties (amatā) |
| J644868 | die Wurzel | B2 | raíz | sakne |
| J715475 | die Korrektur | B2 | corrección | labojums |
| J471482 | zusammenhalten | B2 | mantenerse unidos | turēties kopā |
| J345608 | armselig | B2 | miserable • nožēlojams | nožēlojams |
| J757630 | abgefahren | B2 | alucinante | traks (sarunvalodā) |
| J768443 | benennen | B2 | nombrar | nosaukt |
| J828071 | der General | B2 | general | ģenerālis |
| J583736 | der Italiener | B2 | italiano | itālis |
| J116636 | wiedergutmachen | B2 | reparar | izlabot |
| J621845 | das Medium | B2 | médium | medijs |
| J920863 | das Tausend | B2 | mil | tūkstotis |
| J402638 | die Witwe | B2 | viuda | atraitne |
| J677869 | doof | B2 | tonto | stulbs |
| J424265 | wegschicken | B2 | despachar | aizsūtīt prom |
| J629469 | das Set | B2 | juego | komplekts |
| J650888 | verschaffen | B2 | proporcionar | sagādāt |
| J227347 | der Master | B2 | mestrado | maģistra grāds |
| J355008 | der Pudel | B2 | caniche | pūdelis |
| J389250 | die Depression | B2 | depresión | depresija |
| J380355 | naiv | B2 | ingenuo | naivs |
| J868869 | vormachen | B2 | enseñar | parādīt priekšā |
| J299078 | zerbrechen | B2 | romperse | saplīst |
| J430218 | griechisch | B2 | griego | grieķu |
| J872431 | die Flagge | B2 | bandera | karogs |
| J918831 | der Impuls | B2 | impulso | impulss |
| J971472 | wiederhaben | B2 | explotar | dabūt atpakaļ |
| J564572 | der Farmer | B2 | granjero | fermeris |
| J552946 | weggehen | B2 | irse | aiziet |
| J995080 | weiterleben | B2 | seguir viviendo | dzīvot tālāk |
| J884313 | der Ausbruch | B2 | fuga | izlaušanās |
| J602664 | herumlaufen | B2 | andar por ahí | staigāt apkārt |
| J452172 | beim | B2 | en el | pie (bei + dem) |
| J414954 | der Premierminister | B2 | primer ministro | premjerministrs |
| J232693 | anspannen | B2 | tensar | sasprindzināt |
| J381804 | besorgt | B2 | preocupado | norūpējies |
| J445584 | egoistisch | B2 | egoísta | egoistisks |
| J278353 | der Inspektor | B2 | inspector | inspektors |
| J817267 | worauf | B2 | en qué | uz ko |
| J903027 | die Folter | B2 | tortura | spīdzināšana |
| J293881 | hegen | B2 | albergar | lolot |
| J277059 | auflegen | B2 | colgar | nolikt klausuli |
| J284128 | professionell | B2 | profesional | profesionāls |
| J541034 | ausnutzen | B2 | aprovecharse de | izmantot |
| J538038 | albern | B2 | tonto | muļķīgs |
| J505678 | das Segel | B2 | vela | bura |
| J946829 | die Nachbarschaft | B2 | vecindario | apkaime |
| J932139 | die Division | B2 | división | divīzija |
| J201297 | hierhin | B2 | aquí | šurp |
| J850241 | das Exemplar | B2 | exemplar | eksemplārs |
| J759632 | hinsehen | B2 | mirar | paskatīties |
| J775121 | die Prinzessin | B2 | princesa | princese |
| J324307 | die Ressource | B2 | recurso | resurss |
| J626728 | der Teenager | B2 | adolescente | pusaudzis |
| J640536 | die Parade | B2 | desfile | parāde |
| J328473 | die Bestie | B2 | bestia | zvērs |
| J560530 | eiskalt | B2 | helado | ledusauksts |
| J654732 | der Anblick | B2 | vista | skats |
| J728189 | die Suche | B2 | búsqueda | meklēšana |
| J638595 | weitermachen | B2 | continuar | turpināt |
| J600447 | der Mythos | B2 | mito | mīts |
| J689854 | die Wut | B2 | rabia | niknums |
| J452234 | die Heiligkeit | B2 | santidad | svētums |
| J309960 | keinerlei | B2 | ningún | nekāds |
| J421814 | der Segen | B2 | bendición | svētība |
| J360791 | festnehmen | B2 | detener | aizturēt |
| J432980 | technisch | B2 | técnico | tehnisks |
| J347232 | vereinen | B2 | unir | apvienot |
| J652256 | die Unschuld | B2 | inocencia | nevainība |
| J915556 | der Drink | B2 | copa | dzēriens |
| J869370 | hierbleiben | B2 | quedarse aquí | palikt šeit |
| J127267 | der Roboter | B2 | robot | robots |
| J180890 | quasi | B2 | prácticamente | tā teikt |
| J318051 | jedermann | B2 | todo el mundo | ikviens |
| J984162 | loslegen | B2 | empezar | ķerties klāt |
| J615907 | der Hit | B2 | éxito | hits |
| J535560 | magisch | B2 | mágico | maģisks |
| J316819 | schwindlig | B2 | mareado | reibonīgs |
| J339989 | leidenschaftlich | B2 | apasionado | kaislīgs |
| J421596 | der Gewinner | B2 | vencedor | uzvarētājs |
| J954367 | umlegen | B2 | trasladar | nolikt (citādi) |
| J761614 | wovor | B2 | de qué | no kā |
| J773901 | das Dynamit | B2 | dinamita | dinamīts |
| J318173 | davonlaufen | B2 | huir | aizbēgt |
| J172129 | der Wal | B2 | ballena | valis |
| J146900 | wimmern | B2 | gimotear | vaidēt |
| J206042 | klassisch | B2 | clásico | klasisks |
| J230673 | ausleihen | B2 | tomar prestado | aizņemties |
| J192969 | die Ehrlichkeit | B2 | honradez | godīgums |
| J963556 | ausbrechen | B2 | escaparse | izbēgt |
| J595241 | britisch | B2 | británico | britu |
| J388227 | bewusstlos | B2 | inconsciente | bezsamaņā |
| J686728 | die Munition | B2 | munición | munīcija |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J142939 | der Whisky | B2 | uísque | viskijs |
| J589703 | zuliebe | B2 | por | kāda labad |
| J602360 | der Dollar | B2 | dólar | dolārs |
| J245720 | einmalig | B2 | único | vienreizējs |
| J257607 | chinesisch | B2 | chino | ķīniešu |
| J285654 | entspannen | B2 | relajarse | atslābināties |
| J150793 | profitieren | B2 | beneficiarse | gūt labumu |
| J567853 | der Sumpf | B2 | pantano | purvs |
| J229613 | die Option | B2 | opción | iespēja |
| J469613 | verflucht | B2 | maldito | nolādēts |
| J788483 | rammen | B2 | embestir | ietriekties |
| J415789 | der Wurm | B2 | gusano | tārps |
| J348333 | der Therapeut | B2 | terapeuta | terapeits |
| J764847 | der Hintern | B2 | trasero | dibens |
| J625376 | einjagen | B2 | infundir | iedvest (bailes) |
| J342939 | obdachlos | B2 | sin hogar | bezpajumtnieks |
| J711168 | ernennen | B2 | nombrar | iecelt |
| J159831 | drauf | B2 | encima | virsū |
| J151179 | zukommen | B2 | acercarse | tuvoties |
| J374337 | das Koma | B2 | coma | koma |
| J220264 | aufbewahren | B2 | guardar | glabāt |
| J524442 | erstmal | B2 | primero | vispirms |
| J776065 | die Zivilisation | B2 | civilización | civilizācija |
| J305387 | der Chinese | B2 | chino | ķīnietis |
| J904237 | widerstehen | B2 | resistir | pretoties |
| J157641 | der Fluch | B2 | maldición | lāsts |
| J196851 | der Knast | B2 | trena | cietums |
| J467817 | die Perspektive | B2 | perspectiva | perspektīva |
| J874855 | anfahren | B2 | atropellar | uzbraukt |
| J931370 | auffinden | B2 | malo | atrast |
| J537581 | zehn | B2 | diez | desmit |
| J629431 | der Gouverneur | B2 | gobernador | gubernators |
| J564471 | aushalten | B2 | aguantar | izturēt |
| J694334 | der Angreifer | B2 | atacante | uzbrucējs |
| J420773 | die Melodie | B2 | melodía | melodija |
| J789183 | futtern | B2 | zampar | ēst (sarunvalodā) |
| J582652 | biologisch | B2 | biológico | bioloģisks |
| J214310 | die Magd | B2 | criada | kalpone |
| J872338 | soweit | B2 | en la medida en que | ciktāl |
| J706343 | der Cowboy | B2 | vaquero | kovbojs |
| J742876 | reinlassen | B2 | dejar entrar | ielaist |
| J706557 | die Info | B2 | información | informācija |
| J895726 | die Sicht | B2 | visibilidad | redzamība |
| J690436 | anvertrauen | B2 | confiar | uzticēt |
| J241481 | verfehlen | B2 | fallar | netrāpīt |
| J271111 | der Junior | B2 | júnior | juniors |
| J713176 | hinlegen | B2 | dejar | nolikt |
| J520216 | der Charme | B2 | encanto | šarms |
| J111551 | hurra | B2 | hurra | urā |
| J747192 | der Diamant | B2 | diamante | dimants |
| J815714 | die Frequenz | B2 | frecuencia | frekvence |
| J126445 | programmieren | B2 | programar | programmēt |
| J514300 | das Ego | B2 | ego | ego |
| J630041 | zusammenbrechen | B2 | derrumbarse • sabrukt | sabrukt |
| J967676 | ausliefern | B2 | entregar | izdot |
| J580915 | erstaunlich | B2 | asombroso | pārsteidzošs |
| J651432 | tragisch | B2 | trágico | traģisks |
| J837864 | ausreden | B2 | terminar de hablar | izrunāties |
