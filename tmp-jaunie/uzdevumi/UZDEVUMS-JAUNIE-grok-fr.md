# UZDEVUMS: franču (FR) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/fr.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — FRANČU (FR).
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
| J155656 | der Opa | A1 | papi | vectētiņš |
| J323269 | der Ausflug | A1 | excursion | ekskursija |
| J503339 | das Einzelzimmer | A1 | chambre simple | vienvietīgs numurs |
| J340736 | daneben | A1 | à côté | blakus |
| J619697 | die Finnin | A1 | Finlandaise | soma |
| J885689 | die Finnin | A1 | excuse | soma |
| J508797 | der Ausgang | A1 | sortie | izeja |
| J395017 | die Ansage | A1 | annonce | paziņojums |
| J726323 | abfliegen | A1 | décoller | izlidot |
| J739386 | das Doppelzimmer | A1 | chambre double | divvietīgs numurs |
| J618545 | der/die Erwachsene | A1 | adulte | pieaugušais |
| J111816 | aussehen | A1 | avoir l'air | izskatīties |
| J200427 | geöffnet | A1 | ouvert | atvērts |
| J598077 | das Frühjahr | A1 | primavera | pavasaris |
| J881030 | das Studium | A1 | études | studijas |
| J434948 | der Ausländer | A1 | étranger | ārzemnieks |
| J643836 | geschlossen | A1 | fermé | slēgts |
| J935806 | die Wohnung | A1 | appartement | dzīvoklis |
| J384841 | das Fahrrad | A1 | vélo | velosipēds |
| J660523 | ausmachen | A1 | éteindre | izslēgt |
| J367363 | der Geburtsort | A1 | lieu de naissance | dzimšanas vieta |
| J645526 | minus | A1 | moins | mīnus |
| J487610 | buchstabieren | A1 | épeler | nosaukt pa burtiem |
| J112532 | danke | A1 | merci | paldies |
| J361472 | wir | A1 | nous | mēs |
| J979651 | man | A1 | on | (vispārīgs teikuma priekšmets) |
| J282606 | das Ausland | A1 | étranger | ārzemes |
| J971646 | einkaufen | A1 | faire les courses | iepirkties |
| J722124 | das Hobby | A1 | passe-temps | hobijs |
| J819887 | Mexiko | A1 | Mexique | Meksika |
| J395415 | der Arbeitsplatz | A1 | lieu de travail | darbavieta |
| J700119 | die Ehefrau | A1 | épouse | sieva |
| J200611 | Finnland | A1 | Finlande | Somija |
| J900227 | woher | A1 | d'où | no kurienes |
| J201984 | duschen | A1 | se doucher | iet dušā |
| J922070 | der Familienname | A1 | nom de famille | uzvārds |
| J333067 | der Mexikaner | A1 | Mexicain | meksikānis |
| J618922 | die Woche | A1 | semaine | nedēļa |
| J780817 | tschüss | A1 | salut | atā |
| J493597 | das Praktikum | A1 | stage | prakse |
| J163729 | die Auskunft | A1 | renseignement | uzziņa |
| J483989 | die Papiere | A1 | papiers | dokumenti |
| J896683 | die Entschuldigung | A1 | excuse | atvainošanās |
| J469571 | die Hausaufgabe | A1 | devoirs | mājasdarbs |
| J906087 | wohin | A1 | où | uz kurieni |
| J559790 | später | A1 | plus tard | vēlāk |
| J106624 | die Disco | A1 | discothèque | diskotēka |
| J160240 | die Aussage | A1 | déclaration | apgalvojums |
| J417273 | die Zeitung | A1 | journal | avīze |
| J663090 | ankreuzen | A1 | cocher | atzīmēt ar krustiņu |
| J219269 | ausfüllen | A1 | remplir | aizpildīt |
| J729048 | wunderbar | A1 | merveilleux | brīnišķīgs |
| J741209 | überweisen | A1 | virer | pārskaitīt |
| J390925 | die Durchsage | A1 | annonce par haut-parleur | paziņojums pa skaļruni |
| J184729 | die Oma | A1 | mamie | vecmāmiņa |
| J143711 | das Wort | A1 | mot | vārds |
| J168721 | der/die Deutsche | A1 | Allemand | vācietis |
| J935384 | der Verkäufer | A1 | vendeur | pārdevējs |
| J678226 | das Einzelzimmer | A1 | remplir | vienvietīgs numurs |
| J341056 | das Apartment | A1 | appartement | apartaments |
| J638696 | zahlen | A1 | payer | maksāt |
| J506983 | die Fahrkarte | A1 | billet | braukšanas biļete |
| J322595 | das Geburtsjahr | A1 | année de naissance | dzimšanas gads |
| J908957 | der Hausmann | A1 | homme au foyer | mājsaimnieks |
| J830413 | der Vermieter | A1 | propriétaire | izīrētājs |
| J999340 | wohnen | A1 | habiter | dzīvot |
| J156389 | wohnen | A1 | abitare | dzīvot |
| J538896 | Deutschland | A1 | Allemagne | Vācija |
| J434243 | circa | A1 | environ | apmēram |
| J345612 | der Türke | A1 | Turc | turks |
| J870291 | hallo | A1 | salut | sveiki |
| J459995 | die Praxis | A1 | cabinet médical | ārsta prakse |
| J966619 | mitkommen | A1 | venir avec | nākt līdzi |
| J138323 | der Ehemann | A1 | mari | vīrs |
| J105528 | das Baby | A1 | bébé | zīdainis |
| J932105 | der Test | A1 | test | tests |
| J929882 | das Frühjahr | A1 | printemps | pavasaris |
| J252157 | plus | A1 | plus | plus |
| J677920 | kriegen | A1 | obtenir | dabūt |
| J429646 | die Freizeit | A1 | temps libre | brīvais laiks |
| J852027 | mitbringen | A1 | apporter | atnest līdzi |
| J138026 | möchten | A1 | vouloir | vēlēties |
| J617829 | der Finne | A1 | Finlandais | soms |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J117931 | blöd | A2 | bête | stulbs |
| J445544 | der Österreicher | A2 | Autrichien | austrietis |
| J159654 | als | A2 | comme | kā |
| J554615 | das Wohnzimmer | A2 | salon | dzīvojamā istaba |
| J478569 | die Zeitschrift | A2 | magazine | žurnāls |
| J993092 | die Fundsachen | A2 | objets trouvés | atrastās mantas |
| J666970 | der Tipp | A2 | conseil | padoms |
| J398739 | mittwochs | A2 | le mercredi | trešdienās |
| J249073 | der Fotoapparat | A2 | appareil photo | fotoaparāts |
| J141869 | das Poster | A2 | poster | plakāts |
| J152418 | das Schlafzimmer | A2 | chambre à coucher | guļamistaba |
| J683577 | österreichisch | A2 | autrichien | austriešu |
| J394970 | Österreich | A2 | Autriche | Austrija |
| J763616 | der Zettel | A2 | bout de papier | zīmīte |
| J993118 | surfen | A2 | surfer | sērfot |
| J511812 | samstags | A2 | le samedi | sestdienās |
| J311579 | die Ampel | A2 | feu de circulation | luksofors |
| J497393 | das Produkt | A2 | produit | produkts |
| J942708 | der Luxemburger | A2 | Luxembourgeois | luksemburgietis |
| J113595 | der Krimi | A2 | polar | detektīvfilma |
| J969278 | das Stockwerk | A2 | étage | stāvs |
| J592592 | die Reinigung | A2 | pressing | ķīmiskā tīrītava |
| J260035 | ausgeben | A2 | dépenser | tērēt |
| J579057 | romantisch | A2 | romantique | romantisks |
| J707603 | der/das Blog | A2 | blog | blogs |
| J354464 | sympathisch | A2 | sympathique | simpātisks |
| J928136 | wirklich | A2 | vraiment | tiešām |
| J827800 | der/das Laptop | A2 | ordinateur portable | klēpjdators |
| J370554 | zeigen | A2 | montrer | rādīt |
| J602394 | leidtun | A2 | regretter | būt žēl |
| J742361 | der/das Link | A2 | lien | saite |
| J188080 | der Auszubildender | A2 | apprenti | māceklis |
| J405405 | luxemburgisch | A2 | luxembourgeois | luksemburgiešu |
| J776826 | ausgehen | A2 | sortir | iziet (izklaidēties) |
| J479741 | Luxemburg | A2 | Luxembourg | Luksemburga |
| J757853 | hoffentlich | A2 | j'espère | cerams |
| J951064 | kontrollieren | A2 | contrôler | pārbaudīt |
| J862327 | der Mechaniker | A2 | mécanicien | mehāniķis |
| J217256 | super | A2 | super | lielisks |
| J722220 | preiswert | A2 | bon marché | izdevīgs |
| J362230 | das Taschengeld | A2 | argent de poche | kabatas nauda |
| J400994 | online | A2 | online | tiešsaistē |
| J963218 | das Tablet | A2 | tablette | planšetdators |
| J995216 | viermal | A2 | quatre fois | četras reizes |
| J872788 | stressig | A2 | stressant | saspringts |
| J492644 | der Workshop | A2 | atelier | darbnīca |
| J717401 | die Wolke | A2 | nuage | mākonis |
| J402519 | beantworten | A2 | répondre à | atbildēt |
| J379075 | nächste | A2 | prochain | nākamais |
| J169858 | die Ahnung | A2 | pressentiment | nojauta |
| J658713 | auspacken | A2 | déballer | izsaiņot |
| J662534 | die Nudel | A2 | nouille | nūdele |
| J131453 | donnerstags | A2 | le jeudi | ceturtdienās |
| J266569 | wünschen | A2 | souhaiter | vēlēt |
| J991281 | das Quiz | A2 | quiz | viktorīna |
| J685333 | die Kenntnisse | A2 | connaissances | zināšanas |
| J199539 | die Wurst | A2 | saucisse | desa |
| J987090 | der Krankenpfleger | A2 | infirmier | medbrālis |
| J427048 | der Hamburger | A2 | hamburger | hamburgers |
| J688790 | die Zahl | A2 | nombre | skaitlis |
| J745149 | der Stadtplan | A2 | plan de la ville | pilsētas plāns |
| J182242 | das Radio | A2 | radio | radio |
| J248108 | die Ausbildung | A2 | formation | izglītība |
| J120922 | das Rezept | A2 | recette | recepte |
| J306817 | die Ermäßigung | A2 | réduction | atlaide |
| J873952 | der Babysitter | A2 | baby-sitter | aukle |
| J937910 | online | A2 | en ligne | tiešsaistē |
| J267697 | planen | A2 | planifier | plānot |
| J808823 | basteln | A2 | bricoler | meistarot |
| J600832 | montags | A2 | le lundi | pirmdienās |
| J798855 | fantastisch | A2 | fantastique | fantastisks |
| J632839 | schweizerisch | A2 | suisse | šveiciešu |
| J285923 | der Rundgang | A2 | visite | apskates gājiens |
| J775890 | der Schweizer | A2 | Suisse | šveicietis |
| J845246 | typisch | A2 | typique | tipisks |
| J154295 | sonntags | A2 | le dimanche | svētdienās |
| J172378 | der Supermarkt | A2 | supermarché | lielveikals |
| J183814 | renovieren | A2 | rénover | remontēt |
| J157914 | chatten | A2 | chattare | čatot |
| J775039 | sportlich | A2 | sportif | sportisks |
| J903817 | sonntags | A2 | le dimanche • svētdienās | svētdienās |
| J518433 | der Sportplatz | A2 | terrain de sport | sporta laukums |
| J256821 | der Club | A2 | club | klubs |
| J304613 | das Projekt | A2 | projet | projekts |
| J755279 | vorher | A2 | avant | iepriekš |
| J434660 | witzig | A2 | drôle | asprātīgs |
| J650265 | nebenan | A2 | à côté | blakus |
| J748391 | der Handwerker | A2 | artisan | amatnieks |
| J580107 | die Gabel | A2 | fourchette | dakša |
| J347684 | der Angestellter | A2 | employé | darbinieks |
| J999615 | komisch | A2 | bizarre | dīvains |
| J978348 | die Baustelle | A2 | chantier | būvlaukums |
| J526856 | der Motorroller | A2 | scooter | motorollers |
| J411228 | chatten | A2 | chatter | čatot |
| J973501 | der Fahrplan | A2 | horaire | kustības saraksts |
| J663086 | das Team | A2 | équipe | komanda |
| J934671 | der Witz | A2 | blague | joks |
| J490047 | raus | A2 | dehors | ārā |
| J769185 | fotografieren | A2 | photographier | fotografēt |
| J681815 | der Ehepartner | A2 | conjoint | laulātais draugs |
| J521302 | ausruhen | A2 | se reposer | atpūsties |
| J791311 | das Konzert | A2 | concert | koncerts |
| J223016 | vorn | A2 | devant | priekšā |
| J796259 | aufregend | A2 | passionnant | aizraujošs |
| J985101 | buchen | A2 | réserver | rezervēt |
| J284021 | der Star | A2 | vedette | zvaigzne |
| J416440 | außer | A2 | sauf | izņemot |
| J400397 | die Verspätung | A2 | retard | kavēšanās |
| J717409 | der Zahn | A2 | dent | zobs |
| J851547 | der Umzug | A2 | déménagement | pārcelšanās |
| J115425 | das Festival | A2 | festival | festivāls |
| J517903 | dienstags | A2 | le mardi | otrdienās |
| J220928 | der Polizist | A2 | policier | policists |
| J780342 | die Grippe | A2 | grippe | gripa |
| J206486 | witzig | A2 | spiritoso | asprātīgs |
| J971062 | beenden | A2 | terminer | pabeigt |
| J851889 | der Winter | A2 | hiver | ziema |
| J312897 | der Arbeitstag | A2 | journée de travail | darbdiena |
| J652975 | die Geldbörse | A2 | porte-monnaie | maks |
| J915466 | der Name | A2 | nom | vārds (personas) |
| J622054 | diskutieren | A2 | discuter | diskutēt |
| J600305 | Europa | A2 | Europe | Eiropa |
| J504327 | das Projekt | A2 | magazine | projekts |
| J900863 | freitags | A2 | le vendredi | piektdienās |
| J639836 | die Süßigkeiten | A2 | sucreries | saldumi |
| J662749 | die Suppe | A2 | soupe | zupa |
| J772919 | der Wunsch | A2 | souhait | vēlēšanās |
| J131300 | wenigstens | A2 | au moins | vismaz |
| J808394 | das Zelt | A2 | tente | telts |
| J657200 | das Zentrum | A2 | centre | centrs |
| J180597 | der Techniker | A2 | technicien | tehniķis |
| J209713 | fantastisch | A2 | nuage | fantastisks |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J160435 | die Struktur | B1 | structure | struktūra |
| J818306 | die Bedienungsanleitung | B1 | mode d'emploi | lietošanas instrukcija |
| J183203 | die Vermittlung | B1 | médiation | starpniecība |
| J476722 | der Sozialarbeiter | B1 | travailleur social | sociālais darbinieks |
| J115117 | der Strafzettel | B1 | contravention | soda kvīts |
| J168387 | die Zahncreme | B1 | dentifrice | zobu pasta |
| J296471 | wohl | B1 | sans doute | laikam |
| J260828 | waagerecht | B1 | horizontal | horizontāls |
| J775492 | die Zahlung | B1 | paiement | maksājums |
| J284916 | die Wissenschaft | B1 | science | zinātne |
| J810435 | das Netzwerk | B1 | réseau | tīkls |
| J445985 | worum | B1 | de quoi | par ko |
| J798789 | abwärts | B1 | vers le bas | lejup |
| J835755 | zuordnen | B1 | attribuer | piekārtot |
| J370420 | betrunken | B1 | ivre | piedzēries |
| J568771 | passiv | B1 | passif | pasīvs |
| J300036 | schminken | B1 | se maquiller | grimēties |
| J876012 | ausschließen | B1 | exclure | izslēgt |
| J453079 | fair | B1 | équitable | godīgs |
| J530541 | siezen | B1 | vouvoyer | uzrunāt ar „Sie” |
| J524605 | die Mahnung | B1 | rappel | atgādinājums (par parādu) |
| J745594 | die Zange | B1 | pince | knaibles |
| J894450 | die Einzahlung | B1 | versement | iemaksa |
| J225174 | die Betriebsrätin | B1 | membre du comité d'entreprise | uzņēmuma padomes locekle |
| J972503 | die Erhöhung | B1 | augmentation | paaugstinājums |
| J463342 | der Laster | B1 | camion | kravas automašīna |
| J685308 | Ukraine | B1 | Ukraine | Ukraina |
| J176894 | der Wissenschaftler | B1 | scientifique | zinātnieks |
| J452211 | der Tagesablauf | B1 | emploi du temps | dienas kārtība |
| J507224 | national | B1 | national | nacionāls |
| J241907 | nirgendwo | B1 | nulle part | nekur |
| J185046 | das Mineralwasser | B1 | eau minérale | minerālūdens |
| J129761 | die Übersetzung | B1 | traduction | tulkojums |
| J744317 | das Abonnement | B1 | abonnement | abonements |
| J540408 | das Studio | B1 | studio | studija |
| J536604 | jeweils | B1 | chaque fois | katrreiz |
| J174706 | feststehen | B1 | être certain | būt noteiktam |
| J598204 | verliebt | B1 | amoureux | iemīlējies |
| J936318 | das Hühnchen | B1 | poulet | cālis |
| J299038 | der/die Tote | B1 | mort | mirušais |
| J543850 | die Wirkung | B1 | effet • iedarbība | iedarbība |
| J642003 | die Anwältin | B1 | avocate | advokāte |
| J861767 | rechtlich | B1 | juridique | juridisks |
| J411135 | der Profisportler | B1 | sportif professionnel | profesionāls sportists |
| J815998 | die Tastatur | B1 | clavier | tastatūra |
| J821788 | der Gehsteig | B1 | trottoir | ietve |
| J736540 | ansprechen | B1 | aborder | uzrunāt |
| J747041 | der Swimmingpool | B1 | piscine | peldbaseins |
| J284474 | öfter | B1 | plus souvent | biežāk |
| J925500 | der Knödel | B1 | boulette | klimpa |
| J151805 | die Unterlagen | B1 | documents | dokumenti |
| J986017 | aufschreiben | B1 | noter | pierakstīt |
| J352297 | die Wiederholung | B1 | répétition | atkārtojums |
| J321019 | unterschiedlich | B1 | différent | atšķirīgs |
| J156661 | die Personalien | B1 | identité | personas dati |
| J391960 | wirken | B1 | agir | iedarboties |
| J769035 | der Betreuer | B1 | accompagnateur | aprūpētājs |
| J813642 | die Unterhaltung | B1 | conversation | saruna |
| J234030 | die Bestätigung | B1 | confirmation | apstiprinājums |
| J940700 | der/das Terminal | B1 | terminal | terminālis |
| J384414 | die Besprechung | B1 | réunion | apspriede |
| J293018 | der Moderator | B1 | présentateur | vadītājs (raidījuma) |
| J168618 | gleichfalls | B1 | pareillement | tāpat arī jums |
| J149959 | installieren | B1 | installer | instalēt |
| J434728 | der Manager | B1 | manager | menedžeris |
| J300125 | Tierpark | B1 | zoo | zooloģiskais dārzs |
| J473256 | nützen | B1 | servir | noderēt |
| J763962 | anzeigen | B1 | porter plainte contre | ziņot (policijai) |
| J691627 | die Software | B1 | logiciel | programmatūra |
| J247531 | das Smartphone | B1 | smartphone | viedtālrunis |
| J420908 | das Zertifikat | B1 | certificat | sertifikāts |
| J444814 | die Broschüre | B1 | brochure | brošūra |
| J504381 | die Versichertenkarte | B1 | carte d'assuré | apdrošināšanas karte |
| J842636 | strafbar | B1 | punissable | sodāms |
| J439607 | irgendwann | B1 | un jour | kādreiz |
| J613517 | ausdrucken | B1 | imprimer | izdrukāt |
| J407498 | vermissen | B1 | regretter | ilgoties |
| J174496 | der Einfall | B1 | idée | ideja |
| J531976 | lila | B1 | violet | violets |
| J598683 | zählen | B1 | compter | skaitīt |
| J606200 | die Klassenarbeit | B1 | contrôle | kontroldarbs |
| J784430 | kaputtmachen | B1 | casser | salauzt |
| J825957 | die Zeile | B1 | ligne | rinda |
| J457916 | ankündigen | B1 | annoncer | paziņot |
| J794341 | der Anrufbeantworter | B1 | répondeur | automātiskais atbildētājs |
| J130114 | das Waschmittel | B1 | lessive | mazgāšanas līdzeklis |
| J108313 | befriedigend | B1 | satisfaisant | apmierinošs |
| J760485 | maximal | B1 | au maximum | maksimāli |
| J276895 | der Einbrecher | B1 | cambrioleur | kramplauzis |
| J911519 | der Radfahrer | B1 | cycliste | velosipēdists |
| J465837 | der Intensivkurs | B1 | cours intensif | intensīvais kurss |
| J178273 | der Kloß | B1 | boulette | klimpa |
| J992056 | die Verabredung | B1 | rendez-vous | tikšanās |
| J485904 | wütend | B1 | furieux | nikns |
| J240810 | das Abo | B1 | abonnement | abonements |
| J128465 | der Pinguin | B1 | manchot | pingvīns |
| J855174 | der Notruf | B1 | appel d'urgence | ārkārtas izsaukums |
| J890504 | zuständig | B1 | compétent | atbildīgs |
| J260540 | der Anspruch | B1 | droit | prasība |
| J940652 | die Trennung | B1 | séparation | šķiršanās |
| J444421 | hinweisen | B1 | signaler | norādīt |
| J465154 | ukrainisch | B1 | ukrainien | ukraiņu |
| J939001 | die Türkei | B1 | Turquie | Turcija |
| J406748 | das Golfspiel | B1 | partie de golf | golfa spēle |
| J676375 | das Forum | B1 | forum | forums |
| J770537 | der Antwortbogen | B1 | feuille de réponses | atbilžu lapa |
| J192533 | das Mobiltelefon | B1 | téléphone portable | mobilais tālrunis |
| J565897 | Daten | B1 | plateforme | dati |
| J583212 | die Migration | B1 | migration | migrācija |
| J436644 | anschließen | B1 | brancher | pieslēgt |
| J812838 | der Mieter | B1 | locataire | īrnieks |
| J370660 | die Lehrstelle | B1 | place d'apprentissage | mācekļa vieta |
| J221535 | der Zeuge | B1 | testimone | liecinieks |
| J894224 | die Jugendherberge | B1 | auberge de jeunesse | jauniešu viesnīca |
| J114242 | die Fitness | B1 | fitness | fitness |
| J481022 | die Gitarre | B1 | guitare | ģitāra |
| J791776 | dauernd | B1 | sans arrêt | nepārtraukti |
| J804234 | voraussichtlich | B1 | probablement | paredzams |
| J825135 | der Ketschup | B1 | ketchup | kečups |
| J324123 | selber | B1 | soi-même | pats |
| J339385 | ausreichend | B1 | suffisant | pietiekams |
| J650695 | das Kennzeichen | B1 | plaque d'immatriculation | numura zīme |
| J436885 | die Arbeitsstelle | B1 | emploi | darbavieta |
| J367923 | der Lerner | B1 | apprenant | apguvējs |
| J772959 | der Ausdruck | B1 | expression | izteiciens |
| J679734 | die Rückmeldung | B1 | retour | atgriezeniskā saite |
| J523802 | der Migrant | B1 | migrant | migrants |
| J412683 | rauf | B1 | en haut | augšā |
| J764176 | die Betreuung | B1 | prise en charge | aprūpe |
| J887508 | anschaffen | B1 | acquérir | iegādāties |
| J428151 | anerkennen | B1 | reconnaître | atzīt |
| J127630 | die Wirkung | B1 | effet | iedarbība |
| J637308 | soviel | B1 | autant que | cik |
| J372559 | der/die Studierende | B1 | étudiant | students |
| J489851 | okay | B1 | d'accord | labi |
| J738791 | wahnsinnig | B1 | fou | traks |
| J662364 | tanken | B1 | faire le plein | uzpildīt degvielu |
| J868927 | zugehen | B1 | se passer | notikt |
| J949656 | die Zeichnung | B1 | dessin | zīmējums |
| J170476 | zentral | B1 | central | centrāls |
| J566444 | konsumieren | B1 | consommer | patērēt |
| J446866 | die Distanz | B1 | distance | attālums |
| J127702 | die Berufsschule | B1 | lycée professionnel | arodskola |
| J875213 | die Wunde | B1 | ferita | brūce |
| J470392 | die Akademie | B1 | académie | akadēmija |
| J133326 | die Reklame | B1 | publicité | reklāma |
| J896373 | feucht | B1 | humide | mitrs |
| J738316 | der Bauernhof | B1 | ferme | lauku sēta |
| J785510 | die Mülltonne | B1 | poubelle | atkritumu konteiners |
| J552879 | die Feuerwehr | B1 | présenter | ugunsdzēsēji |
| J325684 | der Friede | B1 | paix | miers |
| J432349 | die Entscheidung | B1 | décision | lēmums |
| J519885 | türkisch | B1 | turc | turku |
| J550159 | wiederholt | B1 | à plusieurs reprises | atkārtoti |
| J102827 | pauschal | B1 | forfaitaire | kopumā |
| J273930 | der Respekt | B1 | respect | cieņa |
| J720787 | alternativ | B1 | alternatif | alternatīvs |
| J808512 | die Überzeugung | B1 | conviction | pārliecība |
| J928533 | der Tourismus | B1 | tourisme | tūrisms |
| J866548 | der Wohnort | B1 | lieu de résidence | dzīvesvieta |
| J191687 | umso | B1 | d'autant plus | jo |
| J151806 | das Haustier | B1 | clic | mājdzīvnieks |
| J509947 | die Methode | B1 | clic | metode |
| J514347 | der Lift | B1 | ascenseur | lifts |
| J520562 | das Hilfsmittel | B1 | aide | palīglīdzeklis |
| J128931 | der Bundespräsident | B1 | président fédéral | federālais prezidents |
| J230935 | der Verbrecher | B1 | criminel | noziedznieks |
| J257791 | die Überstunde | B1 | heure supplémentaire | virsstunda |
| J367327 | das Souvenir | B1 | souvenir | suvenīrs |
| J670920 | die Fußgängerzone | B1 | zone piétonne | gājēju zona |
| J906739 | cool | B1 | cool | forši |
| J424566 | das Taschentuch | B1 | mouchoir | kabatlakats |
| J736753 | die Zeugin | B1 | témoin | lieciniece |
| J694607 | stilistisch | B1 | stylistique | stilistisks |
| J718668 | der Azubi | B1 | apprenti | māceklis |
| J922413 | der Protest | B1 | protestation | protests |
| J555946 | der Klick | B1 | clic | klikšķis |
| J757598 | die Wirtschaft | B1 | économie | saimniecība |
| J252144 | jederzeit | B1 | à tout moment | jebkurā laikā |
| J145733 | mittags | B1 | à midi | pusdienlaikā |
| J101537 | soviel | B1 | autant que • cik | cik |
| J708117 | entsorgen | B1 | smaltire | utilizēt |
| J512604 | die Couch | B1 | canapé | dīvāns |
| J903905 | die Theorie | B1 | théorie | teorija |
| J219457 | vorne | B1 | devant | priekšā |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J574393 | kopieren | B1 | copier | kopēt |
| J461327 | die Nachhilfe | B1 | cours de soutien | privātstundas |
| J602992 | die Kneipe | B1 | bistrot | krogs |
| J990550 | virtuell | B1 | virtuel | virtuāls |
| J184660 | der Ingenieur | B1 | ingénieur | inženieris |
| J552473 | die Integration | B1 | intégration | integrācija |
| J255444 | der Geldautomat | B1 | distributeur automatique | bankomāts |
| J255618 | zusagen | B1 | accepter | piekrist |
| J162376 | der Bundeskanzler | B1 | chancelier fédéral | federālais kanclers |
| J223120 | der Einbruch | B1 | cambriolage | ielaušanās |
| J337684 | begeistert | B1 | enthousiaste | sajūsmināts |
| J205552 | die Aushilfe | B1 | intérimaire | palīgstrādnieks |
| J389699 | ernsthaft | B1 | sérieux | nopietns |
| J662951 | der Rabatt | B1 | remise | atlaide |
| J975446 | das Erlebnis | B1 | expérience | piedzīvojums |
| J829232 | vergnügt | B1 | joyeux | jautrs |
| J815728 | die Mobilität | B1 | mobilité | mobilitāte |
| J424263 | regional | B1 | régional | reģionāls |
| J500235 | das Sandwich | B1 | sandwich | sviestmaize |
| J462282 | digital | B1 | numérique | digitāls |
| J111699 | unheimlich | B1 | inquiétant | baismīgs |
| J955815 | die Übernachtung | B1 | nuitée | nakšņošana |
| J234798 | der Hausmeister | B1 | concierge | apsaimniekotājs |
| J840717 | der Transport | B1 | transport | transports |
| J348835 | tagsüber | B1 | pendant la journée | dienā |
| J938712 | das Zeichen | B1 | signe | zīme |
| J121641 | der Kontinent | B1 | continent | kontinents |
| J257255 | zerstören | B1 | détruire | iznīcināt |
| J363092 | die Ausfahrt | B1 | sortie | izbrauktuve |
| J319779 | die Fortsetzung | B1 | suite | turpinājums |
| J483588 | zumindest | B1 | du moins | vismaz |
| J374617 | das Wörterbuch | B1 | apprenant | vārdnīca |
| J397597 | gewöhnt | B1 | habitué | pieradis |
| J573147 | der Wirt | B1 | aubergiste | krodzinieks |
| J712578 | die Ausgabe | B1 | édition | izdevums |
| J228633 | das Dessert | B1 | dessert | deserts |
| J135390 | beantragen | B1 | richiedere | pieprasīt |
| J100473 | das Verkehrszeichen | B1 | panneau de signalisation | ceļa zīme |
| J128748 | garantieren | B1 | garantir | garantēt |
| J720076 | die Umfrage | B1 | sondage | aptauja |
| J295947 | die Realität | B1 | réalité | realitāte |
| J914109 | die Kindertagesstätte | B1 | crèche | bērnudārzs |
| J737159 | der Verlierer | B1 | perdant | zaudētājs |
| J708109 | staubsaugen | B1 | passer l'aspirateur | sūkt putekļus |
| J945887 | spazieren | B1 | se promener | pastaigāties |
| J153422 | die Halbpension | B1 | demi-pension | pusiepansija |
| J865744 | zelten | B1 | campeggiare | dzīvot teltī |
| J765440 | die Forderung | B1 | revendication | prasība |
| J667977 | mailen | B1 | envoyer un e-mail | sūtīt e-pastu |
| J355689 | traditionell | B1 | traditionnel | tradicionāls |
| J373688 | beruflich | B1 | professionnel | profesionāls |
| J456497 | der Praktikant | B1 | stagiaire | praktikants |
| J543435 | das Jahrtausend | B1 | millénaire | gadu tūkstotis |
| J280189 | abmachen | B1 | convenir | vienoties |
| J990178 | das Kraftfahrzeug | B1 | véhicule à moteur | mehāniskais transportlīdzeklis |
| J837133 | der Krankenwagen | B1 | ambulance | ātrā palīdzība |
| J548168 | interkulturell | B1 | interculturel | starpkultūru |
| J618409 | der Killer | B1 | tueur | slepkava |
| J633417 | der Akku | B1 | batterie | akumulators |
| J542110 | Ostsee | B1 | mer Baltique | Baltijas jūra |
| J755781 | verpflegen | B1 | nourrir | ēdināt |
| J381648 | das Girokonto | B1 | compte courant | norēķinu konts |
| J327430 | das Verständnis | B1 | compréhension | sapratne |
| J510133 | die Methode | B1 | méthode | metode |
| J835644 | national | B1 | paiement | nacionāls |
| J783028 | die Präsentation | B1 | présentation | prezentācija |
| J921217 | verschmutzen | B1 | polluer | piesārņot |
| J272098 | der Umweltschutz | B1 | tutela dell'ambiente | vides aizsardzība |
| J724504 | geschieden | B1 | divorcé | šķīries |
| J364225 | die Fantasie | B1 | imagination | fantāzija |
| J642187 | ausfallen | B1 | être annulé | nenotikt |
| J342260 | der Steward | B1 | steward | stjuarts |
| J234229 | das Golf | B1 | golf | golfs |
| J625414 | die Unterstützung | B1 | soutien | atbalsts |
| J714930 | der Rechner | B1 | ordinateur | dators |
| J901695 | zugänglich | B1 | accessible | pieejams |
| J130964 | die Infektion | B1 | infection | infekcija |
| J423563 | violett | B1 | violet | violets |
| J165502 | ausreichen | B1 | suffire | pietikt |
| J393610 | theoretisch | B1 | théorique | teorētisks |
| J406403 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J482880 | die Therapie | B1 | thérapie | terapija |
| J282104 | der Snack | B1 | en-cas | uzkoda |
| J928553 | das Trinkgeld | B1 | pourboire | dzeramnauda |
| J750554 | die Planung | B1 | planification | plānošana |
| J144392 | das Alphabet | B1 | alphabet | alfabēts |
| J463414 | das Tram | B1 | tram | tramvajs |
| J613687 | die Distanz | B1 | distanza | attālums |
| J548397 | die Förderung | B1 | soutien | atbalsts |
| J265928 | fällig | B1 | exigible | maksājams |
| J477811 | ausschließlich | B1 | exclusivement | tikai |
| J368182 | abheben | B1 | retirer | izņemt (naudu) |
| J342152 | der Anbieter | B1 | fournisseur | pakalpojumu sniedzējs |
| J577636 | live | B1 | en direct | tiešraidē |
| J573427 | Medien | B1 | médias | plašsaziņas līdzekļi |
| J934890 | reduzieren | B1 | réduire | samazināt |
| J194145 | sinnvoll | B1 | judicieux | jēgpilns |
| J286422 | die Fachfrau | B1 | spécialiste | speciāliste |
| J441054 | die Sauce | B1 | sauce | mērce |
| J515040 | der Abfalleimer | B1 | poubelle | atkritumu tvertne |
| J874187 | zurechtkommen | B1 | se débrouiller | tikt galā |
| J119506 | die Plattform | B1 | plateforme | platforma |
| J973836 | abonnieren | B1 | s'abonner | abonēt |
| J734326 | die Grafik | B1 | graphique | grafika |
| J588706 | die City | B1 | centre-ville | pilsētas centrs |
| J243844 | normalerweise | B1 | normalement | parasti |
| J411240 | der Metzger | B1 | boucher | miesnieks |
| J736186 | kritisch | B1 | critique | kritisks |
| J909484 | zusätzlich | B1 | supplémentaire | papildu |
| J163175 | die Vollzeit | B1 | temps plein | pilna slodze |
| J855181 | runterwerfen | B1 | jeter en bas | nomest lejā |
| J154884 | chic | B1 | chic | elegants |
| J516109 | die Biologie | B1 | biologie | bioloģija |
| J106407 | hinterher | B1 | après | pēc tam |
| J952408 | die Rufnummer | B1 | numéro de téléphone | tālruņa numurs |
| J456969 | der Übersetzer | B1 | traducteur | tulkotājs |
| J728887 | die Wolle | B1 | laine | vilna |
| J879939 | dekorieren | B1 | décorer | dekorēt |
| J817610 | spätestens | B1 | au plus tard | vēlākais |
| J328806 | ungewöhnlich | B1 | inhabituel | neparasts |
| J534622 | absolut | B1 | absolument | absolūti |
| J239961 | beantragen | B1 | demander | pieprasīt |
| J767611 | der Fachmann | B1 | spécialiste | speciālists |
| J815869 | die Milliarde | B1 | milliard | miljards |
| J668834 | die Show | B1 | spectacle | šovs |
| J908995 | die Veranstaltung | B1 | manifestation | pasākums |
| J397238 | der Trend | B1 | tendance | tendence |
| J925105 | der Schreck | B1 | frayeur | izbīlis |
| J982028 | das Prost | B1 | santé | prieka! |
| J373789 | die Steckdose | B1 | prise de courant | kontaktligzda |
| J720896 | gucken | B1 | regarder | skatīties |
| J346098 | die Entlassung | B1 | licenciement | atlaišana |
| J169038 | die Zutaten | B1 | ingrédients | sastāvdaļas |
| J900684 | ausländisch | B1 | étranger | ārzemju |
| J460429 | farbig | B1 | coloré | krāsains |
| J105805 | vormittags | B1 | le matin | priekšpusdienā |
| J441771 | twittern | B1 | tweeter | tvītot |
| J234830 | Daten | B1 | données | dati |
| J756099 | die Bestätigung | B1 | conferma | apstiprinājums |
| J877964 | die Technologie | B1 | technologie | tehnoloģija |
| J508714 | außen | B1 | dehors | ārpusē |
| J489782 | der Architekt | B1 | architecte | arhitekts |
| J216614 | der/das Plastik | B1 | plastique | plastmasa |
| J682560 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J562271 | die Enttäuschung | B1 | déception | vilšanās |
| J273954 | begrenzt | B1 | limité | ierobežots |
| J559905 | operieren | B1 | opérer | operēt |
| J239652 | aufwachen | B1 | se réveiller | pamosties |
| J922868 | genauso | B1 | tout aussi | tieši tāpat |
| J597864 | die Konkurrenz | B1 | concurrence | konkurence |
| J282405 | voneinander | B1 | l'un de l'autre | vienam no otra |
| J667970 | zukünftig | B1 | futur | nākotnes |
| J311922 | ängstlich | B1 | craintif | bailīgs |
| J384915 | die Überraschung | B1 | surprise | pārsteigums |
| J602586 | der Kunststoff | B1 | plastique | plastmasa |
| J771376 | das Wörterbuch | B1 | dictionnaire | vārdnīca |
| J385345 | der Ukrainer | B1 | Ukrainien | ukrainis |
| J638275 | der Minister | B1 | ministre | ministrs |
| J879931 | der Nationalfeiertag | B1 | fête nationale | valsts svētki |
| J625126 | der Kopierer | B1 | photocopieuse | kopētājs |
| J478610 | das Haustier | B1 | animal de compagnie | mājdzīvnieks |
| J844754 | worüber | B1 | de quoi | par ko |
| J284509 | die Zange | B1 | pince • knaibles | knaibles |
| J968699 | vorhaben | B1 | avoir l'intention | plānot |
| J644093 | speziell | B1 | spécial | īpašs |
| J711652 | die Qualifikation | B1 | qualification | kvalifikācija |
| J994311 | hupen | B1 | klaxonner | taurēt |
| J127045 | der Azubi | B1 | apprenti • māceklis | māceklis |
| J871139 | der Kursleiter | B1 | formateur | kursa vadītājs |
| J799291 | die Metropole | B1 | métropole | metropole |
| J457614 | erkältet | B1 | enrhumé | saaukstējies |
| J290022 | das Mountainbike | B1 | VTT | kalnu velosipēds |
| J217272 | zuschauen | B1 | regarder | skatīties |
| J939374 | städtisch | B1 | municipal | pilsētas |
| J233416 | die Müllabfuhr | B1 | ramassage des ordures | atkritumu izvešana |
| J166631 | die Forschung | B1 | recherche | pētniecība |
| J666920 | die Erholung | B1 | repos | atpūta |
| J889183 | neulich | B1 | récemment | nesen |
| J366618 | die Tradition | B1 | tradition | tradīcija |
| J318184 | anschnallen | B1 | attacher sa ceinture | piesprādzēties |
| J148007 | sämtliche | B1 | tous | visi |
| J139614 | die Zustimmung | B1 | accord | piekrišana |
| J119485 | die Mobilität | B1 | mobilité • mobilitāte | mobilitāte |
| J466309 | der Song | B1 | chanson | dziesma |
| J830683 | die Uniform | B1 | uniforme | uniforma |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J561400 | die Teilzeit | B1 | temps partiel | nepilna slodze |
| J478662 | korrigieren | B1 | corriger | labot |
| J206225 | abbiegen | B1 | tourner | nogriezties |
| J951527 | die Mittelschule | B1 | collège | vidusskola |
| J793873 | die Fortbildung | B1 | formation continue | kvalifikācijas celšana |
| J842685 | die Schulden | B1 | dettes | parādi |
| J258249 | das Tennis | B1 | tennis | teniss |
| J756021 | Reform | B1 | spécialiste | reforma |
| J350999 | überprüfen | B1 | vérifier | pārbaudīt |
| J375871 | das Modul | B1 | module | modulis |
| J140923 | der Beleg | B1 | reçu | čeks |
| J723547 | mittags | B1 | à midi • pusdienlaikā | pusdienlaikā |
| J189646 | der Spot | B1 | spot publicitaire | reklāmas klips |
| J609361 | finanziell | B1 | financier | finansiāls |
| J381254 | das Suchtmittel | B1 | substance addictive | atkarību izraisoša viela |
| J846345 | sodass | B1 | si bien que | tā ka |
| J628481 | ausrichten | B1 | transmettre | nodot (ziņu) |
| J844972 | der Bikini | B1 | bikini | bikini |
| J424011 | der Alltag | B1 | quotidien | ikdiena |
| J317655 | auseinander | B1 | séparés | šķirti |
| J963931 | der Hersteller | B1 | fabricant | ražotājs |
| J713078 | zelten | B1 | camper | dzīvot teltī |
| J771305 | der Umtausch | B1 | échange | apmaiņa |
| J348627 | konservativ | B1 | conservateur | konservatīvs |
| J372935 | die Statistik | B1 | statistique | statistika |
| J760918 | der Faktor | B1 | facteur | faktors |
| J311315 | statistisch | B1 | statistique | statistisks |
| J936164 | flexibel | B1 | flexible | elastīgs |
| J487729 | der Pfleger | B1 | aide-soignant | kopējs |
| J845996 | die Reportage | B1 | reportage | reportāža |
| J839013 | einzahlen | B1 | verser | iemaksāt |
| J420469 | tippen | B1 | taper | rakstīt (uz tastatūras) |
| J925623 | der Zeuge | B1 | témoin | liecinieks |
| J686056 | die Zweitsprache | B1 | langue seconde | otrā valoda |
| J184531 | realistisch | B1 | réaliste | reālistisks |
| J750048 | die Reservierung | B1 | réservation | rezervācija |
| J684451 | viertens | B1 | quatrièmement | ceturtkārt |
| J153799 | die Annonce | B1 | petite annonce | sludinājums |
| J173512 | zahlreich | B1 | nombreux | daudzi |
| J125329 | salzig | B1 | salé | sāļš |
| J585755 | das Steak | B1 | steak | steiks |
| J830055 | die Begründung | B1 | justification | pamatojums |
| J563525 | entsorgen | B1 | éliminer | utilizēt |
| J545114 | schick | B1 | chic | elegants |
| J680847 | der Umweltschutz | B1 | protection de l'environnement | vides aizsardzība |
| J209413 | taub | B1 | sourd | kurls |
| J422907 | die Mathe | B1 | maths | matemātika |
| J668744 | bloggen | B1 | bloguer | rakstīt blogu |
| J698145 | das Cola | B1 | cola | kola |
| J179004 | das Amt | B1 | administration | iestāde |
| J620947 | der Bürgermeister | B1 | maire | mērs |
| J399970 | der Elefant | B1 | éléphant | zilonis |
| J704738 | Wunder | B1 | miracle | brīnums |
| J953295 | abwaschen | B1 | faire la vaisselle | mazgāt traukus |
| J662066 | vorhin | B1 | tout à l'heure | nupat |
| J286849 | minimal | B1 | minimal | minimāls |
| J275087 | spazieren | B1 | passeggiare | pastaigāties |
| J693048 | anhaben | B1 | porter | būt mugurā |
| J763382 | die Wunde | B1 | blessure | brūce |
| J644926 | der/die Kranke | B1 | malade | slimnieks |
| J881687 | die Wanderung | B1 | randonnée | pārgājiens |
| J378794 | die Badewanne | B1 | baignoire | vanna |
| J117541 | die Überweisung | B1 | virement | pārskaitījums |
| J640543 | die Ausnahme | B1 | exception | izņēmums |
| J159927 | die DVD | B1 | DVD | DVD |
| J597953 | der Unternehmer | B1 | entrepreneur | uzņēmējs |
| J436886 | Reform | B1 | réforme | reforma |
| J562790 | die Kommunikation | B1 | communication | saziņa |
| J404713 | googeln | B1 | googler | meklēt Google |
| J221806 | genehmigen | B1 | autoriser | atļaut |
| J609663 | die Vermietung | B1 | location | izīrēšana |
| J538384 | einschließlich | B1 | y compris | ieskaitot |
| J261037 | der Profi | B1 | professionnel | profesionālis |
| J968151 | der Zeitpunkt | B1 | moment | brīdis |
| J967011 | der Wohnsitz | B1 | domicile | dzīvesvieta (deklarētā) |
| J242449 | die Terrasse | B1 | terrasse | terase |
| J141783 | die Diskothek | B1 | discothèque | diskotēka |
| J379211 | inklusive | B1 | compris | ieskaitot |
| J618905 | präsentieren | B1 | présenter | prezentēt |
| J785376 | das Müsli | B1 | muesli | musli |
| J661842 | betreuen | B1 | s'occuper de | aprūpēt |
| J913933 | hochladen | B1 | télécharger | augšupielādēt |
| J135293 | das Lexikon | B1 | encyclopédie | enciklopēdija |
| J111873 | die Zahnbürste | B1 | brosse à dents | zobu birste |
| J625158 | das Buffet | B1 | buffet | bufete |
| J556589 | spüren | B1 | sentir | sajust |
| J696024 | die Feuerwehr | B1 | pompiers | ugunsdzēsēji |
| J285318 | Schweiz | B1 | Suisse | Šveice |
| J580498 | die Recherche | B1 | recherche | izpēte |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J688768 | der Ritter | B2 | chevalier | bruņinieks |
| J569592 | der Herzog | B2 | duc | hercogs |
| J141214 | rausgehen | B2 | sortir | iziet ārā |
| J856625 | erstmal | B2 | d'abord | vispirms |
| J108529 | die Ranch | B2 | ranch | rančo |
| J294996 | homosexuell | B2 | homosexuel | homoseksuāls |
| J537565 | das Gebiss | B2 | dentition | zobi |
| J495959 | angucken | B2 | regarder | apskatīt |
| J513966 | ablaufen | B2 | se dérouler | noritēt |
| J465585 | rausholen | B2 | sortir | izvilkt ārā |
| J539059 | bewaffnen | B2 | armer | apbruņot |
| J591637 | das Echo | B2 | eco | atbalss |
| J634808 | der Psychiater | B2 | psichiatra | psihiatrs |
| J747515 | die Drohne | B2 | drone | drons |
| J598706 | das Timing | B2 | timing | laika izvēle |
| J528663 | womit | B2 | avec quoi | ar ko |
| J691699 | der Mythos | B2 | mythe | mīts |
| J401744 | der Pool | B2 | piscine | baseins |
| J947898 | heikel | B2 | délicat | delikāts |
| J954764 | der Zauber | B2 | magie | burvība |
| J842349 | die Karre | B2 | guimbarde | vecs auto |
| J712884 | der Berliner | B2 | sucer | berlīnietis |
| J909021 | der Cent | B2 | centime | cents |
| J540436 | katholisch | B2 | catholique | katolisks |
| J379231 | die Wurzel | B2 | racine | sakne |
| J508931 | plagen | B2 | tourmenter | mocīt |
| J717905 | unsichtbar | B2 | invisible | neredzams |
| J291683 | weswegen | B2 | pourquoi | kāpēc |
| J946690 | vorgehen | B2 | procéder | rīkoties |
| J924384 | bluffen | B2 | bluffer | blefot |
| J628148 | der/das Dschungel | B2 | jungle | džungļi |
| J200843 | der Zugriff | B2 | accès | piekļuve |
| J809555 | ausleihen | B2 | emprunter | aizņemties |
| J711007 | der Pirat | B2 | matou | pirāts |
| J311040 | chinesisch | B2 | chinois | ķīniešu |
| J781514 | der Whisky | B2 | whisky • viskijs | viskijs |
| J259838 | die Mafia | B2 | mafia | mafija |
| J935666 | das Visier | B2 | viseur | tēmeklis |
| J716133 | rammen | B2 | percuter | ietriekties |
| J647257 | kommunizieren | B2 | communiquer | sazināties |
| J386794 | der Zauberer | B2 | magicien | burvis |
| J471848 | widerstehen | B2 | résister | pretoties |
| J690823 | massiv | B2 | massif | masīvs |
| J128005 | die Perspektive | B2 | perspective | perspektīva |
| J660473 | der Herzinfarkt | B2 | infarctus | infarkts |
| J235476 | lausig | B2 | minable | nožēlojams |
| J526563 | das Privileg | B2 | privilège | privilēģija |
| J654228 | sichergehen | B2 | s'assurer • pārliecināties | pārliecināties |
| J341203 | die Einsamkeit | B2 | solitude | vientulība |
| J483377 | rumlaufen | B2 | traîner | staigāt apkārt |
| J382612 | sichergehen | B2 | s'assurer | pārliecināties |
| J506540 | nochmal | B2 | encore une fois | vēlreiz |
| J348653 | die Rakete | B2 | fusée | raķete |
| J455283 | der Papa | B2 | papa | tētis |
| J655539 | durchsuchen | B2 | fouiller | pārmeklēt |
| J179682 | ausrauben | B2 | dévaliser | aplaupīt |
| J687529 | eingreifen | B2 | intervenir | iejaukties |
| J627413 | wiederkommen | B2 | revenir | atnākt atpakaļ |
| J705002 | das Motel | B2 | motel | motelis |
| J161405 | anfahren | B2 | heurter | uzbraukt |
| J405712 | quitt | B2 | quitte | kvit |
| J929603 | verloren | B2 | perdu | pazudis |
| J887511 | hilfreich | B2 | utile | noderīgs |
| J222325 | die Munition | B2 | munitions | munīcija |
| J973650 | der Aufstand | B2 | soulèvement | sacelšanās |
| J611768 | vereinen | B2 | unir | apvienot |
| J900102 | aufsetzen | B2 | mettre | uzlikt |
| J261173 | drauf | B2 | dessus | virsū |
| J983875 | das Biest | B2 | bête | zvērs |
| J394295 | der Rebell | B2 | rebelle | dumpinieks |
| J206777 | die Predigt | B2 | sermon | sprediķis |
| J669878 | physisch | B2 | physique | fizisks |
| J870854 | der Highway | B2 | autoroute | šoseja |
| J885049 | der Tiger | B2 | tigre | tīģeris |
| J115418 | benommen | B2 | étourdi | apdullis |
| J179268 | sicherlich | B2 | certainement | noteikti |
| J349142 | hierhin | B2 | ici | šurp |
| J516548 | der Altar | B2 | autel | altāris |
| J535610 | der Charme | B2 | charme | šarms |
| J354246 | weitergehen | B2 | continuer | iet tālāk |
| J130822 | die Sirene | B2 | sirène | sirēna |
| J989657 | der Impuls | B2 | impulso | impulss |
| J173433 | aufdecken | B2 | découvrir | atklāt |
| J657896 | der Engel | B2 | ange | eņģelis |
| J819155 | der Dollar | B2 | dollar | dolārs |
| J235106 | aushalten | B2 | supporter | izturēt |
| J240403 | der Gestank | B2 | puanteur | smirdoņa |
| J444479 | die Galaxie | B2 | galaxie | galaktika |
| J520382 | der Klient | B2 | client | klients |
| J227827 | reinlassen | B2 | laisser entrer | ielaist |
| J617327 | logisch | B2 | logique | loģisks |
| J717080 | der Orden | B2 | décoration | ordenis |
| J467623 | der Wahnsinn | B2 | folie | neprāts |
| J974361 | der Knabe | B2 | garçon | zēns |
| J202627 | das Quartier | B2 | logement | mītne |
| J923026 | anheuern | B2 | embaucher | nolīgt |
| J194023 | elektronisch | B2 | électronique | elektronisks |
| J445704 | der Assistent | B2 | assistant | asistents |
| J604780 | der Whisky | B2 | whisky | viskijs |
| J137530 | wehren | B2 | se défendre | aizstāvēties |
| J115640 | verdorben | B2 | avarié | sabojāts |
| J562259 | die Zigarre | B2 | cigare | cigārs |
| J568896 | verdecken | B2 | cacher | aizsegt |
| J697646 | die Kombination | B2 | combinaison • kombinācija | kombinācija |
| J662711 | auftauchen | B2 | apparaître | parādīties |
| J615883 | die Version | B2 | version • versija | versija |
| J804266 | die Story | B2 | histoire | stāsts |
| J989435 | bedrohlich | B2 | menaçant | draudīgs |
| J442873 | psychologisch | B2 | psychologique | psiholoģisks |
| J569374 | weglaufen | B2 | vol | aizbēgt |
| J975592 | das Finale | B2 | finale | fināls |
| J859519 | der Bock | B2 | bouc | āzis |
| J278733 | geheimnisvoll | B2 | mystérieux | noslēpumains |
| J630649 | der/das Kilo | B2 | kilo | kilograms |
| J700947 | rauskommen | B2 | sortir | iznākt ārā |
| J536128 | rummachen | B2 | se peloter | skūpstīties |
| J981504 | staatlich | B2 | public | valsts |
| J290876 | der Kram | B2 | bazar | krāmi |
| J515025 | der Sultan | B2 | sultan | sultāns |
| J635169 | hinbringen | B2 | emmener | aiznest |
| J688989 | die Suite | B2 | suite | luksusnumurs |
| J766432 | hinkriegen | B2 | réussir | padarīt |
| J509076 | freigeben | B2 | libérer | atbrīvot |
| J402036 | die Trompete | B2 | trompette | trompete |
| J247715 | die Meile | B2 | mille | jūdze |
| J575896 | englisch | B2 | anglais | angļu |
| J177496 | stellvertretend | B2 | adjoint | vietnieka |
| J510531 | der Trank | B2 | potion | dzēriens |
| J715850 | der Anfall | B2 | crise | lēkme |
| J276720 | fertigmachen | B2 | terminer | pabeigt |
| J894909 | der Kommunist | B2 | communiste | komunists |
| J183458 | der Drink | B2 | verre | dzēriens |
| J176695 | der Revolver | B2 | revolver | revolveris |
| J377441 | das Universum | B2 | univers | Visums |
| J209753 | die Wirklichkeit | B2 | réalité | īstenība |
| J426608 | der Jude | B2 | Juif | ebrejs |
| J968376 | der Produzent | B2 | producteur | producents |
| J291038 | ausflippen | B2 | péter un câble | zaudēt savaldību |
| J345016 | zur | B2 | à la | uz (zu + der) |
| J412001 | drunter | B2 | en dessous | apakšā |
| J318115 | der Henker | B2 | bourreau | bende |
| J466596 | der Spinner | B2 | cinglé | trakulis |
| J857487 | der Cowboy | B2 | cow-boy | kovbojs |
| J180067 | irgendetwas | B2 | quelque chose | kaut kas |
| J203474 | die Staffel | B2 | saison | sezona (seriāla) |
| J897839 | die Ressource | B2 | ressource | resurss |
| J355582 | offensichtlich | B2 | manifestement | acīmredzami |
| J806620 | klammern | B2 | s'accrocher | pieķerties |
| J856219 | der Abzug | B2 | déduction | atvilkšana |
| J875172 | voreilig | B2 | hâtif | pārsteidzīgs |
| J400567 | ausnutzen | B2 | profiter de | izmantot |
| J753672 | rauslassen | B2 | laisser sortir | izlaist ārā |
| J657475 | auffangen | B2 | rattraper | noķert |
| J162246 | erneut | B2 | de nouveau | atkal |
| J210941 | die Ewigkeit | B2 | éternité | mūžība |
| J994970 | nachkommen | B2 | suivre | nākt pakaļ |
| J842606 | entgehen | B2 | échapper | izvairīties |
| J291586 | das Nickerchen | B2 | sieste | snauda |
| J197887 | zusammenbrechen | B2 | s'effondrer | sabrukt |
| J802881 | der Spion | B2 | espion | spiegs |
| J824711 | wiehern | B2 | hennir | zviegt |
| J184013 | ausstehen | B2 | supporter | ciest |
| J876373 | zukommen | B2 | s'approcher | tuvoties |
| J270272 | der Schwachsinn | B2 | bêtises | muļķības |
| J709686 | der Kumpel | B2 | pote | draugs |
| J177509 | der Sumpf | B2 | marais | purvs |
| J582144 | exzellent | B2 | excellent | izcils |
| J519390 | der Psychiater | B2 | psychiatre | psihiatrs |
| J585549 | abhauen | B2 | se tirer | aizlaisties |
| J658709 | klarmachen | B2 | faire comprendre | izskaidrot |
| J465797 | nachsehen | B2 | vérifier | pārbaudīt |
| J814170 | die Uhrzeit | B2 | heure | pulksteņa laiks |
| J615873 | riskant | B2 | risqué | riskants |
| J369673 | anfassen | B2 | toucher | pieskarties |
| J140770 | das Turnier | B2 | tournoi | turnīrs |
| J109512 | das Casino | B2 | casino | kazino |
| J363669 | der Knecht | B2 | valet de ferme | kalps |
| J817269 | krass | B2 | dingue | krass |
| J711076 | der Araber | B2 | Arabe | arābs |
| J722249 | die Unschuld | B2 | innocence | nevainība |
| J582640 | das Motiv | B2 | mobile | motīvs |
| J731875 | moralisch | B2 | moral | morāls |
| J813184 | der Butler | B2 | majordome | sulainis |
| J248393 | ohnehin | B2 | de toute façon | tā kā tā |
| J755780 | das Echo | B2 | écho | atbalss |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J554889 | der Vetter | B2 | cousin | brālēns |
| J773709 | deaktivieren | B2 | désactiver | deaktivizēt |
| J701772 | enorm | B2 | énorme | milzīgs |
| J449038 | beim | B2 | chez le | pie (bei + dem) |
| J402238 | komplex | B2 | complexe • komplekss | komplekss |
| J292575 | schnallen | B2 | piger | saprast (sarunvalodā) |
| J897004 | die Vision | B2 | vision | vīzija |
| J539570 | eklig | B2 | dégoûtant | pretīgs |
| J675139 | hinsetzen | B2 | sortir | apsēsties |
| J858116 | dran | B2 | dessus | klāt |
| J829474 | der Zentimeter | B2 | centimètre | centimetrs |
| J982023 | der Alkoholiker | B2 | alcoolique | alkoholiķis |
| J235139 | die Mutti | B2 | maman | mammīte |
| J421011 | erschaffen | B2 | créer | radīt |
| J995158 | anstatt | B2 | au lieu de | tā vietā |
| J149119 | die Fee | B2 | fée | feja |
| J731768 | der Zwang | B2 | contrainte | piespiešana |
| J110872 | wiederhaben | B2 | récupérer | dabūt atpakaļ |
| J382654 | der Geier | B2 | vautour | grifs |
| J106580 | anstarren | B2 | comte | blenzt |
| J769569 | der Status | B2 | statut | statuss |
| J602972 | die Depression | B2 | dépression | depresija |
| J108503 | die Liga | B2 | ligue | līga |
| J470823 | ahnen | B2 | pressentir | nojaust |
| J924249 | komplex | B2 | complexe | komplekss |
| J422943 | zusammenhalten | B2 | se serrer les coudes | turēties kopā |
| J806071 | doof | B2 | bête | stulbs |
| J502603 | der Knast | B2 | taule | cietums |
| J487187 | zart | B2 | tendre | maigs |
| J555087 | ruinieren | B2 | ruiner | sabojāt |
| J172261 | schmuggeln | B2 | faire de la contrebande | kontrabandēt |
| J559902 | vormachen | B2 | montrer | parādīt priekšā |
| J463402 | runterkommen | B2 | descendre | nokāpt lejā |
| J321278 | ausliefern | B2 | livrer | izdot |
| J997276 | ausreden | B2 | finir de parler | izrunāties |
| J480197 | der Leutnant | B2 | lieutenant | leitnants |
| J780490 | ermorden | B2 | assassiner | noslepkavot |
| J932385 | die Kommode | B2 | commode | kumode |
| J351681 | der Ranger | B2 | garde forestier | mežsargs |
| J472193 | eiskalt | B2 | glacial | ledusauksts |
| J743393 | der Pudel | B2 | caniche | pūdelis |
| J225212 | stundenlang | B2 | pendant des heures | stundām ilgi |
| J475902 | der Applaus | B2 | applauso | aplausi |
| J609711 | ausrechnen | B2 | calculer | aprēķināt |
| J971306 | psychisch | B2 | psychique | psihisks |
| J504648 | die Ausschau | B2 | guet | raudzīšanās |
| J747846 | durchgeknallt | B2 | cinglé | sajucis |
| J157847 | schnattern | B2 | jacasser | pļāpāt |
| J122764 | neidisch | B2 | envieux | skaudīgs |
| J754496 | japanisch | B2 | japonais | japāņu |
| J714821 | abschneiden | B2 | couper | nogriezt |
| J608061 | der Dolch | B2 | poignard | duncis |
| J803905 | pusten | B2 | souffler | pūst |
| J608657 | verziehen | B2 | grimacer | saviebt (seju) |
| J791588 | das Wrack | B2 | épave | vraks |
| J372507 | heimkommen | B2 | rentrer | pārnākt mājās |
| J768263 | anonym | B2 | anonyme | anonīms |
| J495387 | festnehmen | B2 | arrêter | aizturēt |
| J915642 | die Auszeit | B2 | pause | pārtraukums |
| J472766 | einbringen | B2 | rapporter | ienest |
| J641211 | der Brite | B2 | Britannique | brits |
| J570980 | das Profil | B2 | profil | profils |
| J968623 | der Schuft | B2 | crapule | nelietis |
| J958438 | der Yankee | B2 | yankee | jenkijs |
| J683010 | magisch | B2 | magique | maģisks |
| J245584 | die Strategie | B2 | stratégie | stratēģija |
| J525939 | nervig | B2 | énervant | kaitinošs |
| J387855 | die Statue | B2 | statue | statuja |
| J357667 | die Funktion | B2 | se promener | funkcija |
| J442676 | die Website | B2 | site web | tīmekļa vietne |
| J164623 | zusammenarbeiten | B2 | collaborer | sadarboties |
| J729921 | weltweit | B2 | dans le monde entier | pasaulē |
| J614731 | besagen | B2 | signifier | nozīmēt |
| J856756 | arabisch | B2 | arabe | arābu |
| J155924 | kooperieren | B2 | coopérer | sadarboties |
| J829156 | offenbaren | B2 | révéler | atklāt |
| J577818 | unfassbar | B2 | incroyable | neaptverams |
| J221190 | der Teufel | B2 | diable | velns |
| J795029 | besoffen | B2 | soûl | piedzēries |
| J381592 | der Raub | B2 | vol | laupīšana |
| J313329 | umbringen | B2 | tuer | nogalināt |
| J711236 | rauskriegen | B2 | découvrir | izdibināt |
| J328250 | einmalig | B2 | unique | vienreizējs |
| J171107 | die Wende | B2 | tournant | pagrieziens |
| J316558 | ausprobieren | B2 | essayer | izmēģināt |
| J223691 | lesbisch | B2 | lesbienne | lesbisks |
| J119074 | der Astronaut | B2 | astronaute | astronauts |
| J322448 | der Komplize | B2 | complice | līdzdalībnieks |
| J256461 | der Pirat | B2 | pirate | pirāts |
| J330772 | herbringen | B2 | amener ici | atnest šurp |
| J202176 | ausrasten | B2 | péter les plombs | zaudēt savaldību |
| J597470 | derzeit | B2 | actuellement | pašlaik |
| J424039 | die Emotion | B2 | émotion | emocija |
| J667289 | der Sensor | B2 | capteur | sensors |
| J777873 | die Frequenz | B2 | fréquence | frekvence |
| J609808 | antik | B2 | antique | antīks |
| J919816 | der/das Safe | B2 | coffre-fort | seifs |
| J700629 | der Football | B2 | football américain | amerikāņu futbols |
| J114717 | hiermit | B2 | par la présente | ar šo |
| J484428 | die Option | B2 | option | iespēja |
| J789799 | verleihen | B2 | prêter | aizdot |
| J764609 | reinziehen | B2 | tirer dedans | ievilkt |
| J970707 | die Pest | B2 | peste | mēris |
| J287072 | ausbrechen | B2 | s'évader | izbēgt |
| J715729 | die Division | B2 | division | divīzija |
| J760931 | zuliebe | B2 | pour | kāda labad |
| J772486 | die Heiligkeit | B2 | sainteté | svētums |
| J201737 | obdachlos | B2 | pièce jointe | bezpajumtnieks |
| J958596 | vergeben | B2 | pardonner | piedot |
| J821342 | betreten | B2 | entrer dans | ieiet |
| J858926 | betteln | B2 | mendier | ubagot |
| J559019 | armselig | B2 | misérable | nožēlojams |
| J886137 | hiervon | B2 | de cela | no šī |
| J414774 | einzigartig | B2 | unique | unikāls |
| J660849 | das Mail | B2 | e-mail | e-pasts |
| J186859 | verfluchen | B2 | maudire | nolādēt |
| J988806 | beichten | B2 | se confesser | izsūdzēt grēkus |
| J238291 | leidenschaftlich | B2 | passionné | kaislīgs |
| J302793 | das Medium | B2 | médium | medijs |
| J766219 | verfehlen | B2 | manquer | netrāpīt |
| J250191 | runter | B2 | en bas | lejā |
| J104443 | der Fang | B2 | prise | loms |
| J299825 | vorbeischauen | B2 | passer | ienākt ciemos |
| J816337 | heutzutage | B2 | de nos jours | mūsdienās |
| J289152 | der Kaiser | B2 | empereur | ķeizars |
| J480409 | die Schenke | B2 | taverne | krogs |
| J550914 | die Substanz | B2 | aucun | viela |
| J500672 | der Freak | B2 | marginal | dīvainis |
| J785560 | die Phase | B2 | phase | fāze |
| J678729 | tragisch | B2 | tragique | traģisks |
| J783615 | das Anzeichen | B2 | signe | pazīme |
| J396490 | die Wut | B2 | colère | niknums |
| J772676 | andermal | B2 | une autre fois | citreiz |
| J860286 | die Nachbarschaft | B2 | voisinage | apkaime |
| J526001 | wobei | B2 | sachant que | pie kam |
| J186062 | der Zwerg | B2 | nain | rūķis |
| J969769 | die Flagge | B2 | drapeau | karogs |
| J595414 | die Patrouille | B2 | patrouille | patruļa |
| J624325 | das Ross | B2 | coursier | zirgs |
| J199655 | die Dimension | B2 | dimension | dimensija |
| J156001 | aufsuchen | B2 | aller voir | apmeklēt |
| J594301 | russisch | B2 | russe | krievu |
| J823592 | der Japaner | B2 | Japonais | japānis |
| J788466 | die Kreatur | B2 | créature | radījums |
| J269011 | durchziehen | B2 | mener à bien | novest līdz galam |
| J428467 | das Klo | B2 | toilettes | tualete |
| J706999 | irisch | B2 | irlandais | īru |
| J967767 | die Invasion | B2 | invasion | iebrukums |
| J748397 | bewusstlos | B2 | inconscient | bezsamaņā |
| J339952 | aufgrund | B2 | en raison de | sakarā ar |
| J703181 | die Logik | B2 | logique | loģika |
| J722770 | wegkommen | B2 | partir | tikt prom |
| J494017 | das Segel | B2 | voile | bura |
| J335507 | die Enge | B2 | étroitesse | šaurība |
| J897784 | der Flecken | B2 | tache | traips |
| J636387 | loswerden | B2 | se débarrasser de | tikt vaļā |
| J712100 | einbauen | B2 | installer | iebūvēt |
| J155466 | der Psychopath | B2 | psychopathe | psihopāts |
| J271203 | die Info | B2 | info | informācija |
| J397965 | vielmals | B2 | beaucoup | daudzkārt |
| J693499 | scannen | B2 | scanner | skenēt |
| J919104 | der Jeep | B2 | jeep | džips |
| J243253 | umlegen | B2 | déplacer | nolikt (citādi) |
| J523940 | bereithalten | B2 | tenir prêt | turēt gatavībā |
| J483563 | das Koma | B2 | coma | koma |
| J957514 | das Komitee | B2 | comité | komiteja |
| J953394 | die Zauberei | B2 | magie | burvestība |
| J409464 | die Korrektur | B2 | correction | labojums |
| J869794 | der Hai | B2 | requin | haizivs |
| J617157 | mies | B2 | minable | slikts |
| J821527 | technisch | B2 | technique | tehnisks |
| J118151 | der Flieger | B2 | avion | lidmašīna |
| J436360 | wonach | B2 | après quoi | pēc kā |
| J583184 | der Italiener | B2 | Italien | itālis |
| J148096 | mitspielen | B2 | jouer le jeu | spēlēt līdzi |
| J640801 | weiterhin | B2 | toujours | arī turpmāk |
| J831902 | biologisch | B2 | biologique | bioloģisks |
| J646100 | der Single | B2 | conserver | neprecēts cilvēks |
| J996925 | piepen | B2 | biper | pīkstēt |
| J994656 | entfernt | B2 | éloigné | attāls |
| J163632 | anvertrauen | B2 | confier | uzticēt |
| J458409 | ausfindig | B2 | dénicher | atrodams (ausfindig machen) |
| J168789 | pervers | B2 | pervers | perverss |
| J246019 | der Helikopter | B2 | hélicoptère | helikopters |
| J170536 | woanders | B2 | ailleurs | kaut kur citur |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J155168 | der Samurai | B2 | samouraï | samurajs |
| J539669 | dahinter | B2 | derrière | aiz tā |
| J432546 | der Donut | B2 | beignet | virtulis |
| J190360 | die Wanze | B2 | punaise | blakts |
| J558754 | primitiv | B2 | primitif | primitīvs |
| J561239 | der Standort | B2 | emplacement | atrašanās vieta |
| J373702 | hinrichten | B2 | exécuter | sodīt ar nāvi |
| J285629 | medizinisch | B2 | médical | medicīnisks |
| J344213 | die Zelle | B2 | cellule | kamera |
| J522871 | das Geschrei | B2 | cris | kliegšana |
| J137362 | die Mission | B2 | mission | misija |
| J375100 | provozieren | B2 | provoquer | provocēt |
| J228482 | der Coach | B2 | entraîneur | treneris |
| J476945 | der Scherz | B2 | plaisanterie | joks |
| J251461 | die Sicht | B2 | visibilité | redzamība |
| J775862 | loslegen | B2 | s'y mettre | ķerties klāt |
| J578805 | der Junior | B2 | junior | juniors |
| J548907 | verbannen | B2 | bannir | izraidīt |
| J680093 | entschieden | B2 | résolu | apņēmīgs |
| J428599 | reingehen | B2 | entrer | ieiet iekšā |
| J128135 | hopp | B2 | hop | hop |
| J169944 | die Villa | B2 | villa | villa |
| J658836 | der Anblick | B2 | vue | skats |
| J902008 | die Crew | B2 | équipage | apkalpe |
| J706224 | krachen | B2 | s'écraser | brīkšķēt |
| J633167 | hinsetzen | B2 | s'asseoir | apsēsties |
| J374791 | das Autogramm | B2 | autographe | autogrāfs |
| J915809 | letztendlich | B2 | finalement | galu galā |
| J384423 | definieren | B2 | définir | definēt |
| J482242 | die Zivilisation | B2 | civilisation | civilizācija |
| J792865 | der Karton | B2 | carton | kartona kaste |
| J108588 | ticken | B2 | faire tic-tac | tikšķēt |
| J366874 | der Zaun | B2 | clôture | žogs |
| J808130 | der Wal | B2 | baleine | valis |
| J747849 | die Konzentration | B2 | concentration | koncentrēšanās |
| J524525 | schwindlig | B2 | pris de vertige | reibonīgs |
| J615255 | verstorben | B2 | décédé | miris |
| J979207 | wovon | B2 | de quoi | no kā |
| J106070 | hinkommen | B2 | y arriver | nokļūt |
| J944607 | wissenschaftlich | B2 | scientifique | zinātnisks |
| J981664 | involvieren | B2 | impliquer | iesaistīt |
| J783707 | der Mandant | B2 | client | klients (advokāta) |
| J954733 | aua | B2 | aïe | ai |
| J798390 | der Reiz | B2 | attrait | pievilcība |
| J398049 | der Impuls | B2 | impulsion | impulss |
| J529326 | erstellen | B2 | créer | izveidot |
| J903366 | hurra | B2 | hourra | urā |
| J884417 | spirituell | B2 | spirituel | garīgs |
| J413019 | ernennen | B2 | nommer | iecelt |
| J337321 | das Budget | B2 | budget | budžets |
| J923825 | wollen | B2 | vouloir | gribēt |
| J912720 | vorerst | B2 | pour l'instant | pagaidām |
| J479313 | der/das Tattoo | B2 | tatouage | tetovējums |
| J470506 | eigenartig | B2 | étrange | savāds |
| J718687 | widerfahren | B2 | arriver | notikt (ar kādu) |
| J199684 | der Bandit | B2 | bandit | bandīts |
| J967510 | das Tagebuch | B2 | journal intime | dienasgrāmata |
| J981635 | der Albtraum | B2 | cauchemar | murgs |
| J289810 | die Zeremonie | B2 | cérémonie | ceremonija |
| J406079 | klassisch | B2 | classique | klasisks |
| J338305 | flippen | B2 | jouer à pile ou face | uzsist (monētu) |
| J272032 | griechisch | B2 | grec | grieķu |
| J554811 | talentiert | B2 | talentueux | talantīgs |
| J204403 | wiedergutmachen | B2 | réparer | izlabot |
| J308250 | engagieren | B2 | engager | angažēt |
| J736873 | aufwecken | B2 | réveiller | pamodināt |
| J108178 | der Segen | B2 | bénédiction | svētība |
| J509210 | das Kokain | B2 | cocaïne | kokaīns |
| J567614 | der Single | B2 | célibataire | neprecēts cilvēks |
| J652525 | hoffnungslos | B2 | désespéré | bezcerīgs |
| J880194 | vorgeben | B2 | prétendre | izlikties |
| J287478 | der Franzose | B2 | Français | francūzis |
| J854865 | wegschicken | B2 | renvoyer | aizsūtīt prom |
| J413035 | der Euro | B2 | euro | eiro |
| J681490 | himmlisch | B2 | céleste | debešķīgs |
| J273762 | pinkeln | B2 | faire pipi | čurāt |
| J991779 | vergraben | B2 | enterrer | aprakt |
| J631210 | der Transporter | B2 | camionnette | furgons |
| J983841 | segnen | B2 | bénir | svētīt |
| J943582 | auslassen | B2 | omettre | izlaist |
| J909845 | quietschen | B2 | grincer | čīkstēt |
| J587644 | beinhalten | B2 | comprendre | ietvert |
| J494298 | sehnen | B2 | aspirer | ilgoties |
| J892450 | adoptieren | B2 | adopter | adoptēt |
| J724802 | der Wolf | B2 | loup | vilks |
| J992446 | woraus | B2 | de quoi | no kā |
| J182107 | evakuieren | B2 | évacuer | evakuēt |
| J291217 | erstklassig | B2 | de premier ordre | pirmklasīgs |
| J620325 | weiterleben | B2 | continuer à vivre | dzīvot tālāk |
| J995250 | der Riese | B2 | géant | milzis |
| J122955 | das Halloween | B2 | Halloween | Helovīns |
| J404349 | dreckig | B2 | malédiction | netīrs |
| J182094 | worauf | B2 | sur quoi | uz ko |
| J162728 | dreckig | B2 | sale | netīrs |
| J246444 | kreischen | B2 | hurler | spiegt |
| J523709 | fies | B2 | méchant | nejauks |
| J412350 | flehen | B2 | supplier | lūgties |
| J581616 | medizinisch | B2 | medico | medicīnisks |
| J962367 | der Cowboy | B2 | décédé | kovbojs |
| J317397 | reinlegen | B2 | rouler | piemānīt |
| J696690 | hegen | B2 | nourrir | lolot |
| J140434 | basieren | B2 | reposer | balstīties |
| J422226 | wiedererkennen | B2 | reconnaître | atpazīt |
| J554819 | das Angesicht | B2 | visage | seja |
| J748899 | die Veranda | B2 | véranda | veranda |
| J547054 | das Ego | B2 | ego | ego |
| J506401 | der Hit | B2 | tube | hits |
| J241059 | apropos | B2 | à propos | starp citu |
| J502095 | aufbringen | B2 | arriver | sagādāt |
| J919405 | die Substanz | B2 | substance | viela |
| J942042 | obdachlos | B2 | sans abri | bezpajumtnieks |
| J353918 | zurecht | B2 | à juste titre | pareizi |
| J449329 | der Therapeut | B2 | thérapeute | terapeits |
| J196131 | der Tumor | B2 | tumeur | audzējs |
| J264458 | pur | B2 | pur | tīrs |
| J151575 | die Perle | B2 | perle | pērle |
| J706693 | das Attentat | B2 | attentat | atentāts |
| J386971 | der Feigling | B2 | lâche | gļēvulis |
| J191783 | anstarren | B2 | fixer | blenzt |
| J960382 | der Liebhaber | B2 | amant | mīlētājs |
| J528232 | zerbrechen | B2 | se briser | saplīst |
| J459418 | reichlich | B2 | abondant | bagātīgs |
| J607914 | hierbleiben | B2 | manquer | palikt šeit |
| J802279 | der Premierminister | B2 | Premier ministre | premjerministrs |
| J581401 | aufbauen | B2 | construire | uzbūvēt |
| J342273 | keinerlei | B2 | aucun | nekāds |
| J416528 | der Abgeordneter | B2 | député | deputāts |
| J827446 | erstaunlich | B2 | étonnant | pārsteidzošs |
| J484748 | rauslassen | B2 | far uscire | izlaist ārā |
| J383981 | das Kompliment | B2 | compliment | kompliments |
| J647752 | der Kater | B2 | matou | runcis |
| J302464 | West | B2 | ouest | rietumi |
| J148297 | aktivieren | B2 | activer | aktivizēt |
| J703057 | ihretwegen | B2 | à cause d'elle | viņas dēļ |
| J583183 | kontaktieren | B2 | contacter | sazināties |
| J623170 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J239105 | der Bursche | B2 | gars | puisis |
| J997073 | verhungern | B2 | mourir de faim | nomirt badā |
| J967209 | britisch | B2 | britannique | britu |
| J351801 | wimmern | B2 | gémir | vaidēt |
| J643296 | das Pony | B2 | poney | ponijs |
| J710978 | der Teenager | B2 | adolescent | pusaudzis |
| J398927 | umbringen | B2 | réussir | nogalināt |
| J210329 | der Boss | B2 | patron | boss |
| J797099 | der Abschaum | B2 | racaille | padibenes |
| J524258 | vermasseln | B2 | foirer | sabojāt |
| J477359 | dramatisch | B2 | dramatique | dramatisks |
| J356976 | lutschen | B2 | sucer | sūkāt |
| J796557 | hierbleiben | B2 | rester ici | palikt šeit |
| J523059 | der Herrgott | B2 | Seigneur | Dievs Kungs |
| J867444 | antreten | B2 | prendre | stāties (amatā) |
| J143026 | bewirken | B2 | provoquer | panākt |
| J814256 | der Schwachkopf | B2 | crétin | muļķis |
| J988134 | der Admiral | B2 | amiral | admirālis |
| J962558 | das Exemplar | B2 | exemplaire | eksemplārs |
| J621738 | taugen | B2 | valoir | derēt |
| J137563 | keineswegs | B2 | nullement | nekādā ziņā |
| J353560 | der Anhang | B2 | pièce jointe | pielikums |
| J644918 | die Autopsie | B2 | autopsie | autopsija |
| J590964 | die Version | B2 | version | versija |
| J367952 | die Abreise | B2 | départ | aizbraukšana |
| J821787 | ungern | B2 | à contrecœur | negribīgi |
| J986842 | sacht | B2 | doucement | viegli |
| J966155 | die Prinzessin | B2 | princesse | princese |
| J584448 | der/das Level | B2 | niveau | līmenis |
| J623859 | die Melodie | B2 | mélodie | melodija |
| J357160 | hinweg | B2 | par-dessus | pāri |
| J766827 | die Suche | B2 | recherche | meklēšana |
| J204815 | diesmal | B2 | cette fois | šoreiz |
| J293371 | zukommen | B2 | s'approcher • tuvoties | tuvoties |
| J709034 | der Gewinner | B2 | gagnant | uzvarētājs |
| J505426 | immerhin | B2 | tout de même | tomēr |
| J148187 | der Marsch | B2 | marche | maršs |
| J907360 | taugen | B2 | valere | derēt |
| J635805 | hinfahren | B2 | y aller | aizbraukt turp |
| J811117 | der Deal | B2 | marché | darījums |
| J939298 | winzig | B2 | minuscule | sīks |
| J902267 | das Motel | B2 | motel • motelis | motelis |
| J625083 | herumlaufen | B2 | se promener | staigāt apkārt |
| J362893 | vorwerfen | B2 | reprocher | pārmest |
| J370414 | der Senator | B2 | sénateur | senators |
| J174701 | zehn | B2 | dix | desmit |
| J921872 | klauen | B2 | piquer | zagt |
| J712965 | hinsehen | B2 | regarder | paskatīties |
| J832350 | der Stopp | B2 | arrêt | stop |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J375475 | die Magd | B2 | servante | kalpone |
| J844755 | hierherkommen | B2 | venir ici | atnākt šurp |
| J816129 | beeindruckend | B2 | impressionnant | iespaidīgs |
| J315272 | wegtreten | B2 | rompre les rangs | atkāpties |
| J707014 | irgendwer | B2 | quelqu'un | kāds |
| J224018 | der Kardinal | B2 | cardinal | kardināls |
| J786770 | der Terrorist | B2 | terroriste | terorists |
| J655499 | sicherstellen | B2 | garantir | nodrošināt |
| J318633 | heulen | B2 | pleurer | raudāt |
| J506421 | offenbaren | B2 | rivelare | atklāt |
| J822912 | albern | B2 | idiot | muļķīgs |
| J447343 | die Villa | B2 | mission | villa |
| J568821 | der Check | B2 | contrôle | pārbaude |
| J762727 | auffliegen | B2 | être démasqué | tikt atklātam |
| J820147 | der Kommissar | B2 | commissaire | komisārs |
| J402487 | der Bischof | B2 | évêque | bīskaps |
| J191107 | weitermachen | B2 | continuer | turpināt |
| J122458 | das Argument | B2 | argument | arguments |
| J402886 | vertreiben | B2 | chasser | padzīt |
| J824355 | herrje | B2 | mon Dieu | ak vai |
| J451588 | die Lektion | B2 | leçon | mācība |
| J455796 | der Abdruck | B2 | empreinte | nospiedums |
| J946075 | herausfinden | B2 | découvrir | noskaidrot |
| J234912 | abwischen | B2 | essuyer | noslaucīt |
| J990068 | der Ausbruch | B2 | évasion | izlaušanās |
| J599871 | der Sektor | B2 | secteur | sektors |
| J776833 | der Clown | B2 | clown | klauns |
| J107067 | auftreiben | B2 | dénicher | sadabūt |
| J868194 | davonlaufen | B2 | s'enfuir | aizbēgt |
| J286950 | simpel | B2 | simple | vienkāršs |
| J880479 | liebevoll | B2 | affectueux | mīlošs |
| J497422 | woran | B2 | à quoi | pie kā |
| J558114 | weglaufen | B2 | s'enfuir | aizbēgt |
| J512135 | der Graf | B2 | comte | grāfs |
| J323637 | kassieren | B2 | encaisser | iekasēt |
| J903131 | das Meeting | B2 | réunion | sanāksme |
| J827652 | wegnehmen | B2 | enlever | atņemt |
| J930209 | jedermann | B2 | tout le monde | ikviens |
| J695668 | igitt | B2 | beurk | fui |
| J690338 | soweit | B2 | dans la mesure où | ciktāl |
| J370207 | die Parade | B2 | défilé | parāde |
| J952670 | beeindrucken | B2 | impressionner | atstāt iespaidu |
| J464428 | vornehm | B2 | distingué | cēls |
| J751814 | verwunden | B2 | blesser | ievainot |
| J187944 | das Zeug | B2 | trucs | lietas |
| J171969 | das Nickerchen | B2 | pisolino | snauda |
| J711173 | bedauerlich | B2 | regrettable | nožēlojams |
| J709224 | fernhalten | B2 | tenir à l'écart | turēt pa gabalu |
| J612153 | erstechen | B2 | poignarder | nodurt |
| J718248 | der Roboter | B2 | robot | robots |
| J456342 | der Prinz | B2 | prince | princis |
| J474811 | der Kurier | B2 | coursier | kurjers |
| J112440 | die Witwe | B2 | veuve | atraitne |
| J750067 | wund | B2 | écorché | ievainots |
| J137468 | der Charme | B2 | charme • šarms | šarms |
| J608847 | mittlerweile | B2 | entre-temps | pa to laiku |
| J983305 | der Amerikaner | B2 | Américain | amerikānis |
| J257268 | selbe | B2 | même | tas pats |
| J960137 | zueinander | B2 | l'un envers l'autre | vienam pret otru |
| J841540 | mitbekommen | B2 | remarquer | uztvert |
| J813248 | die Legende | B2 | légende | leģenda |
| J735212 | hierbei | B2 | à cette occasion | pie tam |
| J227963 | nirgendwohin | B2 | nulle part | nekur |
| J369595 | die Ehrlichkeit | B2 | honnêteté | godīgums |
| J370312 | das Dynamit | B2 | dynamite | dinamīts |
| J419182 | die Funktion | B2 | fonction | funkcija |
| J162742 | die Schublade | B2 | tiroir | atvilktne |
| J649847 | wozu | B2 | pourquoi | kam |
| J832132 | auffinden | B2 | retrouver | atrast |
| J495210 | der Ermittler | B2 | enquêteur | izmeklētājs |
| J861012 | schnappen | B2 | attraper | sagrābt |
| J841252 | verschonen | B2 | épargner | saudzēt |
| J753875 | der Priester | B2 | prêtre | priesteris |
| J671557 | das Schwert | B2 | épée | zobens |
| J196626 | quasi | B2 | quasiment | tā teikt |
| J589327 | besorgt | B2 | inquiet | norūpējies |
| J312595 | stattdessen | B2 | à la place | tā vietā |
| J882618 | die Medaille | B2 | médaille | medaļa |
| J118125 | der Chauffeur | B2 | chauffeur | šoferis |
| J865293 | wovor | B2 | de quoi | no kā |
| J354572 | das Set | B2 | ensemble | komplekts |
| J797305 | bestens | B2 | parfaitement | vislabāk |
| J681434 | sexuell | B2 | sexuel | seksuāls |
| J664925 | weitergeben | B2 | transmettre | nodot tālāk |
| J250339 | dastehen | B2 | être là | stāvēt |
| J782691 | der Chinese | B2 | Chinois | ķīnietis |
| J607809 | zerrissen | B2 | ressource | saplēsts |
| J640927 | einjagen | B2 | inspirer | iedvest (bailes) |
| J297621 | anderthalb | B2 | un et demi | pusotra |
| J344173 | die Bande | B2 | bande | banda |
| J532624 | futtern | B2 | bouffer | ēst (sarunvalodā) |
| J958979 | der Baron | B2 | baron | barons |
| J996546 | der Trip | B2 | voyage | brauciens |
| J873414 | das Dinner | B2 | dîner | vakariņas |
| J434626 | der Fluch | B2 | malédiction | lāsts |
| J805704 | pennen | B2 | roupiller | gulēt (sarunvalodā) |
| J199489 | der/das Radar | B2 | radar | radars |
| J428817 | die Dankbarkeit | B2 | gratitude | pateicība |
| J456851 | klappern | B2 | cliqueter | klabēt |
| J878271 | ergehen | B2 | arriver | klāties |
| J932668 | der Baseball | B2 | base-ball | beisbols |
| J625912 | christlich | B2 | chrétien | kristīgs |
| J574153 | der Champion | B2 | champion | čempions |
| J238574 | definitiv | B2 | définitivement | noteikti |
| J647283 | aufwachsen | B2 | grandir | uzaugt |
| J435297 | professionell | B2 | professionnel | profesionāls |
| J271924 | nachsehen | B2 | controllare | pārbaudīt |
| J674588 | die Formel | B2 | formule | formula |
| J715410 | hinterlassen | B2 | laisser | atstāt |
| J673583 | benennen | B2 | nommer | nosaukt |
| J435437 | irgend | B2 | quelconque | kaut |
| J353696 | vorfahren | B2 | s'arrêter devant | piebraukt |
| J104425 | die Chemikalie | B2 | produit chimique | ķīmiska viela |
| J129077 | hingehen | B2 | y aller | aiziet turp |
| J655035 | bunkern | B2 | stocker | uzkrāt |
| J921509 | vorsprechen | B2 | auditionner | noklausīties (aktierim) |
| J618654 | der Inspektor | B2 | inspecteur | inspektors |
| J836393 | der Knall | B2 | détonation | blīkšķis |
| J227790 | einfangen | B2 | capturer | noķert |
| J109620 | durchdrehen | B2 | péter les plombs | zaudēt savaldību |
| J905316 | der Kommandant | B2 | commandant | komandieris |
| J328346 | registrieren | B2 | enregistrer | reģistrēt |
| J130130 | zuschlagen | B2 | frapper | iesist |
| J698102 | losgehen | B2 | commencer | sākties |
| J467682 | reinkommen | B2 | entrer | ienākt |
| J493065 | infizieren | B2 | infecter | inficēt |
| J150849 | erstatten | B2 | rembourser | atlīdzināt |
| J590527 | der Farmer | B2 | fermier | fermeris |
| J285681 | unterliegen | B2 | être vaincu | zaudēt |
| J111404 | mexikanisch | B2 | mexicain | meksikāņu |
| J128496 | der Applaus | B2 | applaudissements | aplausi |
| J632491 | das Pfund | B2 | livre | mārciņa |
| J711594 | der Prophet | B2 | prophète | pravietis |
| J946048 | programmieren | B2 | programmer | programmēt |
| J686927 | der Wurm | B2 | ver | tārps |
| J817965 | der Pfeil | B2 | flèche | bulta |
| J780546 | die Mutti | B2 | mamma | mammīte |
| J527298 | schwedisch | B2 | suédois | zviedru |
| J777230 | kichern | B2 | ricaner | ķiķināt |
| J354598 | irgendjemand | B2 | quelqu'un | kāds |
| J387513 | die Reichweite | B2 | portée | sniedzamība |
| J862041 | das Archiv | B2 | archives | arhīvs |
| J789395 | naiv | B2 | naïf | naivs |
| J425519 | die Heirat | B2 | mariage | laulības |
| J844837 | amerikanisch | B2 | américain | amerikāņu |
| J904449 | die Pasta | B2 | pâtes | pasta (makaroni) |
| J596267 | der/das Shuttle | B2 | navette | maršruta transports |
| J501723 | hinlegen | B2 | poser | nolikt |
| J635367 | vorbeikommen | B2 | passer | iegriezties |
| J900507 | identisch | B2 | identique | identisks |
| J591853 | hochgehen | B2 | exploser | uzsprāgt |
| J462336 | absehen | B2 | prévoir | paredzēt |
| J588890 | anschreien | B2 | crier sur | uzkliegt |
| J506631 | die Website | B2 | site web • tīmekļa vietne | tīmekļa vietne |
| J858832 | wegwerfen | B2 | jeter | izmest |
| J189165 | misstrauisch | B2 | méfiant | neuzticīgs |
| J687725 | das Experiment | B2 | expérience | eksperiments |
| J851542 | die Geisel | B2 | otage | ķīlnieks |
| J182916 | auflegen | B2 | raccrocher | nolikt klausuli |
| J137146 | die Allianz | B2 | alliance | alianse |
| J641157 | der Berliner | B2 | Berlinois | berlīnietis |
| J781104 | antun | B2 | faire | nodarīt |
| J360427 | verschaffen | B2 | procurer | sagādāt |
| J217855 | durchstehen | B2 | surmonter | izturēt |
| J938841 | der Herrscher | B2 | souverain | valdnieks |
| J169294 | infrage | B2 | en question | apšaubāms |
| J130804 | der Nachtisch | B2 | dessert | deserts |
| J587702 | recherchieren | B2 | faire des recherches | pētīt |
| J983188 | davonkommen | B2 | s'en tirer | izsprukt |
| J861607 | abgefahren | B2 | dingue | traks (sarunvalodā) |
| J445595 | charmant | B2 | charmant | burvīgs |
| J183188 | mitfahren | B2 | accompagner | braukt līdzi |
| J872978 | beeindruckt | B2 | impressionné | iespaidots |
| J603877 | die Kombination | B2 | combinaison | kombinācija |
| J316517 | der General | B2 | général | ģenerālis |
| J449788 | armselig | B2 | misérable • nožēlojams | nožēlojams |
| J437371 | der Angreifer | B2 | attaquant | uzbrucējs |
| J825790 | der Informant | B2 | informateur | informators |
| J326582 | fesseln | B2 | ligoter | sasiet |
| J318497 | aufbewahren | B2 | conserver | glabāt |
| J857632 | spanisch | B2 | espagnol | spāņu |
| J512565 | der Teddy | B2 | ours en peluche | rotaļu lācītis |
| J454730 | der Tower | B2 | tour de contrôle | vadības tornis |
| J778248 | das Monster | B2 | monstre | briesmonis |
| J823196 | der Look | B2 | look | izskats |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J557066 | spendieren | B2 | offrir | izmaksāt |
| J807109 | die Halluzination | B2 | hallucination | halucinācija |
| J844661 | die Mama | B2 | maman | mamma |
| J234885 | ducken | B2 | se baisser | pieliekties |
| J201787 | wundervoll | B2 | merveilleux | brīnišķīgs |
| J833874 | zerrissen | B2 | déchiré | saplēsts |
| J503647 | beschneiden | B2 | tailler | apgriezt |
| J530560 | genetisch | B2 | génétique | ģenētisks |
| J691291 | aufsteigen | B2 | monter | pacelties |
| J675260 | der Diener | B2 | serviteur | kalps |
| J132857 | entspannen | B2 | se détendre | atslābināties |
| J252980 | schiefgehen | B2 | mal tourner | neizdoties |
| J396778 | gigantisch | B2 | gigantesque | gigantisks |
| J993971 | die Folter | B2 | torture | spīdzināšana |
| J790072 | verflucht | B2 | maudit | nolādēts |
| J178212 | untergehen | B2 | couler | nogrimt |
| J841577 | aufteilen | B2 | partager | sadalīt |
| J820875 | italienisch | B2 | italien | itāļu |
| J473743 | das Schicksal | B2 | destin | liktenis |
| J786142 | zufolge | B2 | selon | saskaņā ar |
| J286920 | der Krach | B2 | vacarme | troksnis |
| J980748 | der Gouverneur | B2 | gouverneur | gubernators |
| J529189 | der Jet | B2 | jet | reaktīvā lidmašīna |
| J149694 | anspannen | B2 | tendre | sasprindzināt |
| J199721 | beeindruckt | B2 | même | iespaidots |
| J303284 | der/das Alien | B2 | extraterrestre | citplanētietis |
| J177188 | bemerkenswert | B2 | remarquable | ievērojams |
| J245381 | der Eindringling | B2 | intrus | iebrucējs |
| J446847 | der Generator | B2 | générateur | ģenerators |
| J714398 | ausdenken | B2 | imaginer | izdomāt |
| J455840 | das Motto | B2 | devise | devīze |
| J464713 | aufbringen | B2 | réunir | sagādāt |
| J809417 | der Tempel | B2 | temple | templis |
| J262913 | nee | B2 | non | nē |
| J835468 | schubsen | B2 | bousculer | pagrūst |
| J743078 | weggehen | B2 | s'en aller | aiziet |
| J728429 | die Episode | B2 | épisode | sērija |
| J413563 | der Master | B2 | master | maģistra grāds |
| J699054 | das Anwesen | B2 | propriété | muiža |
| J259951 | der Diamant | B2 | diamant | dimants |
| J253244 | die Kompanie | B2 | compagnie | rota |
| J985916 | der Schurke | B2 | scélérat | nelietis |
| J870087 | die Bestie | B2 | bête | zvērs |
| J116706 | die Kutsche | B2 | carrosse | kariete |
| J946107 | der Krieger | B2 | guerrier | karotājs |
| J682922 | der Verlass | B2 | confiance | paļaušanās |
| J817077 | ansetzen | B2 | fixer | noteikt (laiku) |
| J709824 | der Besitz | B2 | possession | īpašums |
| J841285 | das Outfit | B2 | tenue | tērps |
| J654211 | das Tausend | B2 | millier | tūkstotis |
| J639098 | profitieren | B2 | profiter | gūt labumu |
| J280695 | der Hintern | B2 | derrière | dibens |
| J632966 | flirten | B2 | flirter | flirtēt |
| J426937 | inspirieren | B2 | inspirer | iedvesmot |
| J451706 | egoistisch | B2 | égoïste | egoistisks |
| J249660 | der Thron | B2 | trône | tronis |
| J557079 | die Klippe | B2 | falaise | klints |
| J554210 | ansonsten | B2 | sinon | citādi |
