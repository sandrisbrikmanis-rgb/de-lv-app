# UZDEVUMS: norvēģu bukmols (NB) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/nb.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — NORVĒĢU BUKMOLS (NB).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Bokmål norma (Bokmålsordboka). Darbības vārds — nenoteiksme bez „å”. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J272462 | Finnland | A1 | Finland | Somija |
| J138322 | später | A1 | senere | vēlāk |
| J767447 | der Test | A1 | test | tests |
| J472424 | der Türke | A1 | tyrker | turks |
| J909997 | duschen | A1 | dusje | iet dušā |
| J856738 | das Wort | A1 | ord | vārds |
| J816840 | daneben | A1 | ved siden av | blakus |
| J916160 | Deutschland | A1 | Tyskland | Vācija |
| J870286 | der Ausflug | A1 | utflukt | ekskursija |
| J600477 | das Studium | A1 | studium | studijas |
| J547478 | zahlen | A1 | betale | maksāt |
| J721059 | Mexiko | A1 | Mexiko | Meksika |
| J307154 | die Disco | A1 | diskotek | diskotēka |
| J589397 | ausfüllen | A1 | fylle ut | aizpildīt |
| J542033 | buchstabieren | A1 | stave | nosaukt pa burtiem |
| J386897 | möchten | A1 | ville gjerne | vēlēties |
| J478821 | das Baby | A1 | baby | zīdainis |
| J663823 | wohnen | A1 | bo | dzīvot |
| J625212 | der/die Erwachsene | A1 | voksen | pieaugušais |
| J825675 | das Apartment | A1 | leilighet | apartaments |
| J367255 | der Hausmann | A1 | hjemmeværende mann | mājsaimnieks |
| J232635 | die Oma | A1 | bestemor | vecmāmiņa |
| J770002 | der Ausländer | A1 | utlending | ārzemnieks |
| J705850 | der Familienname | A1 | etternavn | uzvārds |
| J230350 | der Vermieter | A1 | utleier | izīrētājs |
| J588438 | der Geburtsort | A1 | fødested | dzimšanas vieta |
| J898211 | mitkommen | A1 | bli med | nākt līdzi |
| J566080 | die Zeitung | A1 | avis | avīze |
| J363175 | hallo | A1 | hei | sveiki |
| J207956 | kriegen | A1 | få | dabūt |
| J183769 | der/die Deutsche | A1 | tysker | vācietis |
| J407904 | der Finne | A1 | finne | soms |
| J101741 | der Ausgang | A1 | utgang | izeja |
| J553075 | die Freizeit | A1 | fritid • brīvais laiks | brīvais laiks |
| J837806 | das Hobby | A1 | hobby | hobijs |
| J723437 | mitbringen | A1 | ta med | atnest līdzi |
| J658668 | die Freizeit | A1 | fritid | brīvais laiks |
| J136132 | die Wohnung | A1 | leilighet | dzīvoklis |
| J399167 | minus | A1 | minus | mīnus |
| J513224 | wohin | A1 | hvor | uz kurieni |
| J462900 | die Woche | A1 | uke | nedēļa |
| J211493 | der Ehemann | A1 | ektemann | vīrs |
| J203400 | der Opa | A1 | bestefar | vectētiņš |
| J208105 | danke | A1 | takk | paldies |
| J388630 | überweisen | A1 | overføre | pārskaitīt |
| J152757 | Mexiko | A1 | Mexico | Meksika |
| J298372 | die Fahrkarte | A1 | billett | braukšanas biļete |
| J348939 | tschüss | A1 | ha det | atā |
| J865550 | die Ehefrau | A1 | kone | sieva |
| J751945 | das Geburtsjahr | A1 | fødselsår | dzimšanas gads |
| J373808 | die Entschuldigung | A1 | unnskyldning | atvainošanās |
| J115890 | geöffnet | A1 | åpen | atvērts |
| J473055 | die Ansage | A1 | kunngjøring | paziņojums |
| J132201 | abfliegen | A1 | fly av gårde | izlidot |
| J412244 | wir | A1 | vi | mēs |
| J528967 | wunderbar | A1 | vidunderlig | brīnišķīgs |
| J850138 | die Praxis | A1 | legekontor | ārsta prakse |
| J152951 | circa | A1 | cirka | apmēram |
| J145484 | das Einzelzimmer | A1 | enkeltrom | vienvietīgs numurs |
| J362280 | ausmachen | A1 | slå av | izslēgt |
| J354707 | ankreuzen | A1 | krysse av | atzīmēt ar krustiņu |
| J596004 | die Papiere | A1 | papirer | dokumenti |
| J352769 | der Arbeitsplatz | A1 | arbeidsplass | darbavieta |
| J495515 | plus | A1 | pluss | plus |
| J275983 | das Praktikum | A1 | praksis | prakse |
| J344391 | einkaufen | A1 | handle | iepirkties |
| J399454 | die Durchsage | A1 | høyttalermelding | paziņojums pa skaļruni |
| J709179 | geschlossen | A1 | stengt | slēgts |
| J267043 | die Zeitung | A1 | avis • avīze | avīze |
| J466097 | man | A1 | man | (vispārīgs teikuma priekšmets) |
| J672493 | die Hausaufgabe | A1 | lekse | mājasdarbs |
| J411641 | die Finnin | A1 | finsk kvinne | soma |
| J500450 | die Aussage | A1 | utsagn | apgalvojums |
| J431714 | das Doppelzimmer | A1 | dobbeltrom | divvietīgs numurs |
| J411104 | aussehen | A1 | se ut | izskatīties |
| J601597 | die Entschuldigung | A1 | ord | atvainošanās |
| J153805 | das Fahrrad | A1 | sykkel | velosipēds |
| J614569 | das Ausland | A1 | utlandet | ārzemes |
| J477808 | der Mexikaner | A1 | meksikaner | meksikānis |
| J927377 | der Verkäufer | A1 | selger | pārdevējs |
| J630554 | woher | A1 | hvorfra | no kurienes |
| J525463 | die Auskunft | A1 | opplysning | uzziņa |
| J356212 | das Frühjahr | A1 | vår | pavasaris |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J527595 | die Ampel | A2 | trafikklys | luksofors |
| J675364 | blöd | A2 | dum | stulbs |
| J213865 | fotografieren | A2 | fotografere | fotografēt |
| J758379 | fantastisch | A2 | fantastisk | fantastisks |
| J339475 | renovieren | A2 | pusse opp | remontēt |
| J448359 | der Mechaniker | A2 | mekaniker | mehāniķis |
| J611660 | die Fundsachen | A2 | hittegods | atrastās mantas |
| J506844 | der Motorroller | A2 | scooter | motorollers |
| J288683 | typisch | A2 | typisk | tipisks |
| J360581 | das Festival | A2 | festival | festivāls |
| J756274 | das Schlafzimmer | A2 | soverom | guļamistaba |
| J117979 | die Verspätung | A2 | forsinkelse | kavēšanās |
| J123328 | der Krimi | A2 | krim | detektīvfilma |
| J820089 | beenden | A2 | avslutte | pabeigt |
| J824163 | die Gabel | A2 | gaffel | dakša |
| J678744 | die Süßigkeiten | A2 | godteri | saldumi |
| J928011 | ausgeben | A2 | bruke | tērēt |
| J748562 | beantworten | A2 | besvare | atbildēt |
| J960134 | der Arbeitstag | A2 | arbeidsdag | darbdiena |
| J868849 | samstags | A2 | på lørdager | sestdienās |
| J963540 | die Suppe | A2 | suppe | zupa |
| J502854 | wünschen | A2 | ønske | vēlēt |
| J905607 | vorn | A2 | foran | priekšā |
| J645584 | der Supermarkt | A2 | supermarked | lielveikals |
| J360645 | der Krankenpfleger | A2 | sykepleier | medbrālis |
| J868789 | das Poster | A2 | plakat | plakāts |
| J705517 | die Zahl | A2 | tall | skaitlis |
| J646724 | der Club | A2 | klubb | klubs |
| J953812 | witzig | A2 | morsom | asprātīgs |
| J270440 | der Witz | A2 | vits | joks |
| J629657 | das Rezept | A2 | oppskrift | recepte |
| J250095 | der Workshop | A2 | verksted | darbnīca |
| J587519 | die Wolke | A2 | sky | mākonis |
| J378596 | luxemburgisch | A2 | luxembourgsk | luksemburgiešu |
| J993714 | der/das Laptop | A2 | bærbar datamaskin | klēpjdators |
| J437777 | der Tipp | A2 | tips | padoms |
| J329592 | nebenan | A2 | ved siden av | blakus |
| J186454 | die Nudel | A2 | nudel | nūdele |
| J468808 | der Polizist | A2 | mekaniker | policists |
| J790273 | die Wurst | A2 | pølse | desa |
| J291866 | die Zahl | A2 | tall • skaitlis | skaitlis |
| J459450 | sportlich | A2 | sporty | sportisks |
| J892475 | montags | A2 | på mandager | pirmdienās |
| J986765 | der Wunsch | A2 | ønske | vēlēšanās |
| J873957 | vorher | A2 | før | iepriekš |
| J265872 | buchen | A2 | bestille | rezervēt |
| J924979 | chatten | A2 | chatte | čatot |
| J752781 | Luxemburg | A2 | Luxembourg | Luksemburga |
| J934399 | raus | A2 | ut | ārā |
| J845923 | das Quiz | A2 | quiz | viktorīna |
| J643355 | der Luxemburger | A2 | luxembourger | luksemburgietis |
| J229866 | mittwochs | A2 | på søndager | trešdienās |
| J203447 | der Umzug | A2 | flytting | pārcelšanās |
| J412623 | online | A2 | på nett | tiešsaistē |
| J449746 | sympathisch | A2 | sympatisk | simpātisks |
| J650183 | der Techniker | A2 | teknikar | tehniķis |
| J512854 | außer | A2 | unntatt | izņemot |
| J123743 | super | A2 | supert | lielisks |
| J235252 | der Name | A2 | navn | vārds (personas) |
| J200554 | der Österreicher | A2 | østerriker | austrietis |
| J213201 | die Zeitschrift | A2 | tidsskrift | žurnāls |
| J581484 | dienstags | A2 | på tirsdager | otrdienās |
| J260644 | das Team | A2 | lag | komanda |
| J292680 | ausgehen | A2 | gå ut | iziet (izklaidēties) |
| J940145 | der/das Link | A2 | lenke | saite |
| J271601 | viermal | A2 | fire ganger | četras reizes |
| J420751 | Europa | A2 | Europa | Eiropa |
| J620611 | als | A2 | som | kā |
| J622794 | das Schlafzimmer | A2 | soverom • guļamistaba | guļamistaba |
| J138501 | das Projekt | A2 | prosjekt | projekts |
| J328213 | der Babysitter | A2 | barnevakt | aukle |
| J360205 | die Baustelle | A2 | byggeplass | būvlaukums |
| J126783 | wenigstens | A2 | i det minste | vismaz |
| J491957 | der Rundgang | A2 | omvisning | apskates gājiens |
| J665881 | das Zentrum | A2 | sentrum | centrs |
| J533298 | basteln | A2 | snekre | meistarot |
| J953252 | das Zelt | A2 | telt | telts |
| J991317 | stressig | A2 | stressende | saspringts |
| J378310 | das Stockwerk | A2 | etasje | stāvs |
| J687543 | der Angestellter | A2 | ansatt | darbinieks |
| J870733 | sonntags | A2 | på søndager | svētdienās |
| J152764 | der Fahrplan | A2 | rutetabell | kustības saraksts |
| J688174 | der Stadtplan | A2 | bykart | pilsētas plāns |
| J388235 | leidtun | A2 | beklage | būt žēl |
| J355136 | das Taschengeld | A2 | lommepenger | kabatas nauda |
| J943677 | das Tablet | A2 | nettbrett | planšetdators |
| J568496 | der Winter | A2 | vinter | ziema |
| J561225 | der Techniker | A2 | tekniker | tehniķis |
| J979816 | auspacken | A2 | pakke ut | izsaiņot |
| J922064 | der Polizist | A2 | politimann | policists |
| J632416 | hoffentlich | A2 | forhåpentligvis | cerams |
| J317391 | donnerstags | A2 | på torsdager | ceturtdienās |
| J566608 | romantisch | A2 | romantisk | romantisks |
| J733660 | die Ausbildung | A2 | utdanning | izglītība |
| J166071 | wirklich | A2 | virkelig | tiešām |
| J752036 | die Ahnung | A2 | anelse | nojauta |
| J846010 | die Kenntnisse | A2 | kunnskaper | zināšanas |
| J924280 | der Schweizer | A2 | sveitser | šveicietis |
| J847879 | nächste | A2 | neste | nākamais |
| J979244 | der/das Blog | A2 | blogg | blogs |
| J866354 | der Star | A2 | stjerne | zvaigzne |
| J302494 | preiswert | A2 | rimelig | izdevīgs |
| J788413 | österreichisch | A2 | østerriksk | austriešu |
| J997777 | der Zahn | A2 | tann | zobs |
| J106965 | aufregend | A2 | spennende | aizraujošs |
| J947430 | der Ehepartner | A2 | ektefelle | laulātais draugs |
| J756226 | das Wohnzimmer | A2 | stue | dzīvojamā istaba |
| J940480 | freitags | A2 | på fredager | piektdienās |
| J138863 | die Grippe | A2 | godteri | gripa |
| J739229 | der Fotoapparat | A2 | kamera | fotoaparāts |
| J321433 | planen | A2 | planlegge | plānot |
| J620753 | die Ermäßigung | A2 | rabatt | atlaide |
| J767545 | der Sportplatz | A2 | idrettsplass | sporta laukums |
| J675884 | mittwochs | A2 | på onsdager | trešdienās |
| J724984 | diskutieren | A2 | diskutere | diskutēt |
| J877292 | schweizerisch | A2 | sveitsisk | šveiciešu |
| J887104 | der Zettel | A2 | lapp | zīmīte |
| J287865 | der Auszubildender | A2 | lærling | māceklis |
| J920805 | komisch | A2 | rar | dīvains |
| J850713 | die Grippe | A2 | influensa | gripa |
| J913634 | ausruhen | A2 | hvile seg | atpūsties |
| J216817 | das Produkt | A2 | produkt | produkts |
| J758756 | die Reinigung | A2 | renseri | ķīmiskā tīrītava |
| J884996 | surfen | A2 | surfe | sērfot |
| J740512 | der Handwerker | A2 | håndverker | amatnieks |
| J539598 | Österreich | A2 | Østerrike | Austrija |
| J956615 | kontrollieren | A2 | kontrollere | pārbaudīt |
| J352727 | die Geldbörse | A2 | lommebok | maks |
| J283985 | der Hamburger | A2 | hamburger | hamburgers |
| J715172 | zeigen | A2 | vise | rādīt |
| J753560 | das Konzert | A2 | konsert | koncerts |
| J396917 | das Radio | A2 | radio | radio |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J270622 | die Konkurrenz | B1 | konkurranse | konkurence |
| J652179 | tagsüber | B1 | om dagen | dienā |
| J810944 | das Trinkgeld | B1 | tips | dzeramnauda |
| J866162 | das Tram | B1 | trikk | tramvajs |
| J224099 | passiv | B1 | passiv | pasīvs |
| J413026 | der Ingenieur | B1 | ingeniør | inženieris |
| J763176 | die Feuerwehr | B1 | brannvesen | ugunsdzēsēji |
| J763050 | hinweisen | B1 | henvise | norādīt |
| J357012 | einschließlich | B1 | inkludert | ieskaitot |
| J698829 | zerstören | B1 | ødelegge | iznīcināt |
| J841907 | die Begründung | B1 | begrunnelse • pamatojums | pamatojums |
| J676504 | das Steak | B1 | biff | steiks |
| J481127 | die Metropole | B1 | metropol | metropole |
| J467832 | der Nationalfeiertag | B1 | nasjonaldag | valsts svētki |
| J702137 | das Suchtmittel | B1 | rusmiddel • atkarību izraisoša viela | atkarību izraisoša viela |
| J673339 | die Forschung | B1 | forskning | pētniecība |
| J359642 | die Terrasse | B1 | terrasse • terase | terase |
| J794264 | jederzeit | B1 | når som helst | jebkurā laikā |
| J207817 | zukünftig | B1 | fremtidig | nākotnes |
| J311577 | salzig | B1 | salt • sāļš | sāļš |
| J751556 | rechtlich | B1 | juridisk | juridisks |
| J453017 | die Fantasie | B1 | fantasi | fantāzija |
| J482952 | der Betreuer | B1 | veileder | aprūpētājs |
| J396368 | zentral | B1 | sentral | centrāls |
| J625861 | soviel | B1 | så vidt | cik |
| J345349 | die Wissenschaft | B1 | vitenskap | zinātne |
| J478066 | die Theorie | B1 | teori | teorija |
| J759310 | traditionell | B1 | tradisjonell | tradicionāls |
| J121680 | gleichfalls | B1 | i like måte | tāpat arī jums |
| J522710 | ausschließlich | B1 | utelukkende | tikai |
| J814298 | die Kommunikation | B1 | kommunikasjon | saziņa |
| J885956 | die Mahnung | B1 | purring | atgādinājums (par parādu) |
| J201287 | das Abo | B1 | abonnement | abonements |
| J203188 | speziell | B1 | spesiell | īpašs |
| J231725 | das Smartphone | B1 | smarttelefon | viedtālrunis |
| J806222 | worum | B1 | hva ... om | par ko |
| J887638 | abwärts | B1 | nedover | lejup |
| J586864 | korrigieren | B1 | rette | labot |
| J693884 | einzahlen | B1 | sette inn | iemaksāt |
| J970659 | installieren | B1 | installere | instalēt |
| J216402 | pauschal | B1 | samlet | kopumā |
| J460609 | die Uniform | B1 | uniform | uniforma |
| J923729 | zuständig | B1 | ansvarlig | atbildīgs |
| J269104 | betreuen | B1 | ta seg av | aprūpēt |
| J230532 | schminken | B1 | sminke seg | grimēties |
| J381543 | spüren | B1 | merke • sajust | sajust |
| J291787 | die Ausfahrt | B1 | avkjørsel | izbrauktuve |
| J402465 | zählen | B1 | telle | skaitīt |
| J161389 | die Ausgabe | B1 | utgave | izdevums |
| J388512 | das Mineralwasser | B1 | mineralvann | minerālūdens |
| J305866 | vorne | B1 | foran | priekšā |
| J395341 | maximal | B1 | maksimalt | maksimāli |
| J762907 | die Zahnbürste | B1 | tannbørste | zobu birste |
| J520019 | beruflich | B1 | yrkesmessig | profesionāls |
| J361327 | live | B1 | beslutning | tiešraidē |
| J848732 | zurechtkommen | B1 | klare seg | tikt galā |
| J803090 | die Wirtschaft | B1 | økonomi | saimniecība |
| J708756 | die Wunde | B1 | sår | brūce |
| J476338 | die Erhöhung | B1 | økning | paaugstinājums |
| J565865 | der Ausdruck | B1 | uttrykk | izteiciens |
| J223255 | vorhaben | B1 | ha til hensikt | plānot |
| J440051 | abwaschen | B1 | At vaske op | mazgāt traukus |
| J660309 | anhaben | B1 | ha på seg | būt mugurā |
| J920608 | ausrichten | B1 | overbringe | nodot (ziņu) |
| J768350 | Daten | B1 | data • dati | dati |
| J599861 | die Halbpension | B1 | halvpensjon | pusiepansija |
| J117755 | vergnügt | B1 | fornøyd | jautrs |
| J723373 | das Alphabet | B1 | alfabet | alfabēts |
| J506598 | ankündigen | B1 | kunngjøre | paziņot |
| J450451 | die Versichertenkarte | B1 | helsekort | apdrošināšanas karte |
| J655302 | normalerweise | B1 | vanligvis | parasti |
| J638396 | worüber | B1 | hva ... om | par ko |
| J856899 | der Bikini | B1 | bikini | bikini |
| J543289 | die Umfrage | B1 | spørreundersøkelse | aptauja |
| J134794 | hinterher | B1 | etterpå | pēc tam |
| J584676 | das Verständnis | B1 | forståelse | sapratne |
| J216079 | der Minister | B1 | minister | ministrs |
| J633929 | das Verkehrszeichen | B1 | trafikkskilt | ceļa zīme |
| J500769 | der Bauernhof | B1 | gård | lauku sēta |
| J531155 | national | B1 | nasjonal | nacionāls |
| J898154 | der Pfleger | B1 | pleier | kopējs |
| J718654 | die Fußgängerzone | B1 | gågate | gājēju zona |
| J292038 | die Rückmeldung | B1 | tilbakemelding | atgriezeniskā saite |
| J254312 | die Fachfrau | B1 | fagperson | speciāliste |
| J939754 | entsorgen | B1 | kaste | utilizēt |
| J453405 | die DVD | B1 | dvd | DVD |
| J482028 | Medien | B1 | medier | plašsaziņas līdzekļi |
| J440590 | die Teilzeit | B1 | deltid | nepilna slodze |
| J197825 | abheben | B1 | ta ut | izņemt (naudu) |
| J763626 | der/das Terminal | B1 | terminal | terminālis |
| J867341 | der Wohnort | B1 | bosted | dzīvesvieta |
| J808996 | siezen | B1 | si De til | uzrunāt ar „Sie” |
| J556341 | der Abfalleimer | B1 | søppelbøtte | atkritumu tvertne |
| J177571 | der Profi | B1 | proff | profesionālis |
| J793614 | wiederholt | B1 | gjentatte ganger | atkārtoti |
| J975407 | die Türkei | B1 | Tyrkia | Turcija |
| J385408 | voraussichtlich | B1 | antagelig | paredzams |
| J613706 | vorhin | B1 | nettopp | nupat |
| J271610 | der Bundeskanzler | B1 | forbundskansler | federālais kanclers |
| J724864 | die Müllabfuhr | B1 | søppeltømming | atkritumu izvešana |
| J551374 | zuschauen | B1 | se på | skatīties |
| J402317 | der Steward | B1 | flyvert | stjuarts |
| J274265 | das Mobiltelefon | B1 | mobiltelefon | mobilais tālrunis |
| J882464 | spüren | B1 | merke | sajust |
| J493386 | das Sandwich | B1 | smörgås | sviestmaize |
| J374992 | die Förderung | B1 | støtte | atbalsts |
| J559153 | der Verbrecher | B1 | forbryter | noziedznieks |
| J766337 | selber | B1 | selv | pats |
| J476923 | die Lehrstelle | B1 | læreplass | mācekļa vieta |
| J682919 | die City | B1 | sentrum | pilsētas centrs |
| J238937 | das Modul | B1 | modul | modulis |
| J717825 | minimal | B1 | minimal | minimāls |
| J684860 | der Intensivkurs | B1 | intensivkurs | intensīvais kurss |
| J502473 | die Personalien | B1 | personopplysninger | personas dati |
| J273567 | der Krankenwagen | B1 | ambulanse | ātrā palīdzība |
| J956744 | der Strafzettel | B1 | bot | soda kvīts |
| J659485 | der Transport | B1 | transport | transports |
| J419979 | das Golfspiel | B1 | golfspill | golfa spēle |
| J317718 | überprüfen | B1 | kontrollere | pārbaudīt |
| J724777 | finanziell | B1 | finansiell | finansiāls |
| J204948 | fällig | B1 | forfalt | maksājams |
| J998059 | die Begründung | B1 | begrunnelse | pamatojums |
| J485861 | der Fachmann | B1 | fagmann | speciālists |
| J753821 | das Dessert | B1 | dessert | deserts |
| J950786 | betrunken | B1 | full | piedzēries |
| J267545 | zuschauen | B1 | se på • skatīties | skatīties |
| J414539 | der Tourismus | B1 | turisme | tūrisms |
| J562662 | spätestens | B1 | senest | vēlākais |
| J866102 | dekorieren | B1 | dekorere | dekorēt |
| J289393 | sinnvoll | B1 | meningsfull | jēgpilns |
| J973428 | mittags | B1 | ved lunsjtid | pusdienlaikā |
| J718108 | Reform | B1 | reform | reforma |
| J352749 | der Hersteller | B1 | produsent | ražotājs |
| J295904 | nützen | B1 | nytte | noderēt |
| J726691 | der Azubi | B1 | lærling | māceklis |
| J192646 | inklusive | B1 | inklusive | ieskaitot |
| J280738 | verschmutzen | B1 | forurense | piesārņot |
| J298141 | die Zustimmung | B1 | samtykke | piekrišana |
| J208623 | der Ukrainer | B1 | ukrainer | ukrainis |
| J805655 | der Wirt | B1 | vert | krodzinieks |
| J156747 | die Schulden | B1 | gjeld | parādi |
| J476128 | der Moderator | B1 | programleder | vadītājs (raidījuma) |
| J907786 | die Couch | B1 | sofa | dīvāns |
| J893445 | der Umweltschutz | B1 | miljøvern | vides aizsardzība |
| J588900 | das Lexikon | B1 | leksikon | enciklopēdija |
| J271940 | garantieren | B1 | garantere | garantēt |
| J780547 | die Tradition | B1 | tradisjon | tradīcija |
| J401914 | die Show | B1 | show | šovs |
| J598021 | mailen | B1 | sende e-post | sūtīt e-pastu |
| J332818 | der/die Kranke | B1 | syk | slimnieks |
| J199817 | operieren | B1 | operere | operēt |
| J464330 | sodass | B1 | slik at | tā ka |
| J700092 | außen | B1 | utenfor | ārpusē |
| J656336 | das Wörterbuch | B1 | ordbok | vārdnīca |
| J606776 | das Erlebnis | B1 | opplevelse | piedzīvojums |
| J297669 | der Anspruch | B1 | krav | prasība |
| J773155 | die Qualifikation | B1 | kvalifikasjon | kvalifikācija |
| J328672 | virtuell | B1 | virtuell | virtuāls |
| J697798 | googeln | B1 | google | meklēt Google |
| J782292 | ausländisch | B1 | utenlandsk | ārzemju |
| J259405 | dauernd | B1 | stadig | nepārtraukti |
| J609198 | waagerecht | B1 | vannrett | horizontāls |
| J568384 | feststehen | B1 | stå fast | būt noteiktam |
| J807421 | die Steckdose | B1 | stikkontakt | kontaktligzda |
| J179099 | das Suchtmittel | B1 | rusmiddel | atkarību izraisoša viela |
| J385838 | regional | B1 | regional | reģionāls |
| J370232 | der Metzger | B1 | slakter | miesnieks |
| J212942 | abwaschen | B1 | vaske opp | mazgāt traukus |
| J555646 | die Diskothek | B1 | diskotek | diskotēka |
| J590292 | die Plattform | B1 | plattform | platforma |
| J776334 | der Zeuge | B1 | vitne | liecinieks |
| J706112 | die Gitarre | B1 | gitar | ģitāra |
| J473275 | die Bedienungsanleitung | B1 | bruksanvisning | lietošanas instrukcija |
| J764294 | die Software | B1 | programvare | programmatūra |
| J158993 | farbig | B1 | fargerik | krāsains |
| J669346 | wohl | B1 | nok | laikam |
| J897126 | die Betreuung | B1 | omsorg | aprūpe |
| J824623 | der Verlierer | B1 | taper | zaudētājs |
| J175167 | die Mülltonne | B1 | søppeldunk | atkritumu konteiners |
| J521882 | öfter | B1 | oftere | biežāk |
| J847469 | der Lift | B1 | heis | lifts |
| J681636 | die Klassenarbeit | B1 | prøve | kontroldarbs |
| J844855 | hochladen | B1 | laste opp | augšupielādēt |
| J178758 | die Distanz | B1 | avstand | attālums |
| J913064 | die Reservierung | B1 | reservasjon | rezervācija |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J526337 | feucht | B1 | fuktig | mitrs |
| J448224 | die Zange | B1 | tang | knaibles |
| J666470 | das Amt | B1 | kontor | iestāde |
| J758367 | die Arbeitsstelle | B1 | arbeidsplass | darbavieta |
| J525163 | stilistisch | B1 | stilistisk | stilistisks |
| J773296 | abonnieren | B1 | antagelig | abonēt |
| J672742 | das Haustier | B1 | kjæledyr | mājdzīvnieks |
| J444077 | zumindest | B1 | i det minste | vismaz |
| J271418 | die Zeugin | B1 | vitne | lieciniece |
| J149309 | die Fitness | B1 | trening | fitness |
| J448954 | spazieren | B1 | spasere | pastaigāties |
| J136941 | gucken | B1 | kikke | skatīties |
| J561448 | ukrainisch | B1 | ukrainsk | ukraiņu |
| J528993 | der Rabatt | B1 | rabatt | atlaide |
| J476724 | die Trennung | B1 | separasjon | šķiršanās |
| J725437 | viertens | B1 | for det fjerde | ceturtkārt |
| J833060 | die Ausnahme | B1 | unntak | izņēmums |
| J565813 | die Unterhaltung | B1 | samtale | saruna |
| J493249 | begrenzt | B1 | begrenset | ierobežots |
| J725150 | Ukraine | B1 | Ukraina | Ukraina |
| J647729 | der Unternehmer | B1 | gründer | uzņēmējs |
| J482774 | die Entlassung | B1 | Østersjøen | atlaišana |
| J516267 | die Akademie | B1 | akademi | akadēmija |
| J617616 | Daten | B1 | data | dati |
| J467960 | der Schreck | B1 | skrekk | izbīlis |
| J888121 | die Grafik | B1 | grafikk | grafika |
| J632680 | die Reklame | B1 | reklame | reklāma |
| J628303 | der Geldautomat | B1 | minibank | bankomāts |
| J887639 | unterschiedlich | B1 | forskjellig | atšķirīgs |
| J585679 | der Protest | B1 | protest | protests |
| J347926 | die Jugendherberge | B1 | vandrerhjem | jauniešu viesnīca |
| J586696 | das Hühnchen | B1 | kylling | cālis |
| J802970 | das Prost | B1 | skål | prieka! |
| J240815 | der Manager | B1 | leder | menedžeris |
| J997399 | die Anwältin | B1 | advokat | advokāte |
| J726195 | der Gehsteig | B1 | fortau | ietve |
| J472467 | das Kennzeichen | B1 | registreringsskilt | numura zīme |
| J143763 | geschieden | B1 | skilt | šķīries |
| J830691 | die Unterstützung | B1 | støtte | atbalsts |
| J490937 | ängstlich | B1 | engstelig | bailīgs |
| J100825 | zugehen | B1 | gå for seg | notikt |
| J881994 | staubsaugen | B1 | støvsuge | sūkt putekļus |
| J359929 | das Sandwich | B1 | sandwich | sviestmaize |
| J165050 | der Bundestag | B1 | forbundsdag | Bundestāgs |
| J286181 | interkulturell | B1 | interkulturell | starpkultūru |
| J808510 | der Lerner | B1 | elev | apguvējs |
| J990275 | das Lexikon | B1 | leksikon • enciklopēdija | enciklopēdija |
| J897219 | die Zeichnung | B1 | tegning | zīmējums |
| J471366 | das Jahrtausend | B1 | årtusen | gadu tūkstotis |
| J706110 | die Fortbildung | B1 | etterutdanning | kvalifikācijas celšana |
| J405492 | der/die Studierende | B1 | student | students |
| J295470 | alternativ | B1 | alternativ | alternatīvs |
| J820097 | die Infektion | B1 | infeksjon | infekcija |
| J213004 | salzig | B1 | salt | sāļš |
| J626608 | anschließen | B1 | koble til | pieslēgt |
| J132707 | aufschreiben | B1 | skrive ned | pierakstīt |
| J240757 | begeistert | B1 | begeistret | sajūsmināts |
| J600003 | konsumieren | B1 | konsumere | patērēt |
| J258282 | die Badewanne | B1 | badekar | vanna |
| J256663 | die Fortbildung | B1 | Efteruddannelse | kvalifikācijas celšana |
| J603387 | sämtliche | B1 | samtlige | visi |
| J795928 | vermissen | B1 | savne | ilgoties |
| J998792 | der Anrufbeantworter | B1 | telefonsvarer | automātiskais atbildētājs |
| J723844 | die Berufsschule | B1 | yrkesskole | arodskola |
| J447828 | die Zeile | B1 | linje | rinda |
| J989189 | die Bestätigung | B1 | bekreftelse | apstiprinājums |
| J636572 | lila | B1 | lilla | violets |
| J599908 | die Einzahlung | B1 | innskudd | iemaksa |
| J846133 | die Besprechung | B1 | møte | apspriede |
| J489244 | die Annonce | B1 | annonse | sludinājums |
| J615610 | zelten | B1 | telte | dzīvot teltī |
| J825257 | das Taschentuch | B1 | lommetørkle | kabatlakats |
| J493773 | statistisch | B1 | statistisk | statistisks |
| J382642 | der Knödel | B1 | klubb | klimpa |
| J505195 | ausfallen | B1 | bli avlyst | nenotikt |
| J383996 | der Pinguin | B1 | pingvin | pingvīns |
| J970787 | das Cola | B1 | cola | kola |
| J979663 | beantragen | B1 | søke om | pieprasīt |
| J707780 | die Fortsetzung | B1 | fortsettelse | turpinājums |
| J246446 | die Tastatur | B1 | tastatur | tastatūra |
| J617020 | fair | B1 | rettferdig | godīgs |
| J706156 | anschnallen | B1 | spenne seg fast | piesprādzēties |
| J910581 | theoretisch | B1 | teoretisk | teorētisks |
| J756510 | die Sauce | B1 | saus | mērce |
| J226811 | die Zahlung | B1 | betalning | maksājums |
| J745311 | städtisch | B1 | kommunal | pilsētas |
| J838948 | wahnsinnig | B1 | vanvittig | traks |
| J605653 | das Hilfsmittel | B1 | hjelpemiddel | palīglīdzeklis |
| J144150 | der Mieter | B1 | leietaker | īrnieks |
| J204638 | schick | B1 | elegant | elegants |
| J669756 | verpflegen | B1 | forpleie | ēdināt |
| J455020 | das Souvenir | B1 | suvenir | suvenīrs |
| J941073 | der Profisportler | B1 | profesjonell idrettsutøver | profesionāls sportists |
| J910333 | das Forum | B1 | forum | forums |
| J255035 | bloggen | B1 | blogge | rakstīt blogu |
| J560383 | voneinander | B1 | fra hverandre | vienam no otra |
| J945583 | präsentieren | B1 | presentere | prezentēt |
| J618797 | die Vermietung | B1 | utleie | izīrēšana |
| J275902 | der Wohnsitz | B1 | bostedsadresse | dzīvesvieta (deklarētā) |
| J564596 | der Kloß | B1 | klubb | klimpa |
| J213844 | Wunder | B1 | mirakel | brīnums |
| J644473 | zuordnen | B1 | tilordne | piekārtot |
| J534184 | anschaffen | B1 | anskaffe | iegādāties |
| J779363 | das Waschmittel | B1 | vaskemiddel | mazgāšanas līdzeklis |
| J747632 | der Friede | B1 | fred | miers |
| J164079 | unheimlich | B1 | uhyggelig | baismīgs |
| J559670 | der Ketschup | B1 | ketchup | kečups |
| J372560 | der Sozialarbeiter | B1 | sosialarbeider | sociālais darbinieks |
| J913271 | konservativ | B1 | konservativ | konservatīvs |
| J308338 | der Umtausch | B1 | bytte | apmaiņa |
| J730651 | vormittags | B1 | om formiddagen | priekšpusdienā |
| J718880 | das Mountainbike | B1 | terrengsykkel | kalnu velosipēds |
| J529001 | flexibel | B1 | fleksibel | elastīgs |
| J654074 | okay | B1 | ok | labi |
| J380295 | erkältet | B1 | forkjølet | saaukstējies |
| J842427 | der Einbrecher | B1 | innbruddstyv | kramplauzis |
| J693327 | die Reportage | B1 | reportasje | reportāža |
| J379860 | die Erholung | B1 | hvile | atpūta |
| J387875 | der Klick | B1 | klikk | klikšķis |
| J740408 | die Milliarde | B1 | milliard | miljards |
| J836914 | jederzeit | B1 | när som helst | jebkurā laikā |
| J626618 | das Netzwerk | B1 | nettverk | tīkls |
| J937800 | Schweiz | B1 | Sveits | Šveice |
| J295657 | hupen | B1 | tute | taurēt |
| J406249 | der Song | B1 | sang | dziesma |
| J378735 | der/das Plastik | B1 | plast | plastmasa |
| J476698 | die Planung | B1 | planlegging | plānošana |
| J326468 | die Recherche | B1 | undersøkelse | izpēte |
| J818078 | der Tagesablauf | B1 | dagsrytme | dienas kārtība |
| J331327 | die Integration | B1 | integrering | integrācija |
| J541057 | der Bundespräsident | B1 | forbundspresident | federālais prezidents |
| J307974 | der Einbruch | B1 | innbrudd | ielaušanās |
| J927431 | die Zahncreme | B1 | tannkrem | zobu pasta |
| J916212 | gewöhnt | B1 | vant | pieradis |
| J800525 | der Anbieter | B1 | leverandør | pakalpojumu sniedzējs |
| J844511 | der Laster | B1 | lastebil | kravas automašīna |
| J847782 | twittern | B1 | tvitre | tvītot |
| J545994 | das Müsli | B1 | müsli | musli |
| J867323 | zugänglich | B1 | tilgjengelig | pieejams |
| J204663 | genauso | B1 | like | tieši tāpat |
| J557762 | ernsthaft | B1 | seriøs | nopietns |
| J781242 | die Betriebsrätin | B1 | medlem av bedriftsrådet | uzņēmuma padomes locekle |
| J314223 | ausreichend | B1 | tilstrekkelig | pietiekams |
| J467161 | das Tennis | B1 | tennis | teniss |
| J580336 | die Struktur | B1 | struktur • struktūra | struktūra |
| J374532 | der Kursleiter | B1 | kursleder | kursa vadītājs |
| J678132 | die Überzeugung | B1 | overbevisning | pārliecība |
| J523801 | die Aushilfe | B1 | vikar | palīgstrādnieks |
| J560420 | der Rechner | B1 | datamaskin | dators |
| J115854 | ungewöhnlich | B1 | uvanlig | neparasts |
| J856875 | der Killer | B1 | morder | slepkava |
| J187392 | die Statistik | B1 | statistikk | statistika |
| J575765 | violett | B1 | fiolett | violets |
| J555286 | türkisch | B1 | tyrkisk | turku |
| J418758 | die Überraschung | B1 | overraskelse | pārsteigums |
| J916923 | Ostsee | B1 | Østersjøen | Baltijas jūra |
| J162838 | cool | B1 | kul | forši |
| J104982 | die Unterlagen | B1 | dokumenter | dokumenti |
| J811167 | irgendwann | B1 | en gang | kādreiz |
| J620553 | der Akku | B1 | batteri | akumulators |
| J212303 | vergnügt | B1 | vaskemiddel | jautrs |
| J293541 | umso | B1 | desto | jo |
| J663953 | tippen | B1 | taste | rakstīt (uz tastatūras) |
| J144485 | der Kunststoff | B1 | plast | plastmasa |
| J436051 | genehmigen | B1 | godkjenne | atļaut |
| J413333 | die Broschüre | B1 | brosjyre | brošūra |
| J620925 | die Technologie | B1 | teknologi | tehnoloģija |
| J978076 | der Snack | B1 | snacks | uzkoda |
| J415069 | ansprechen | B1 | henvende seg til | uzrunāt |
| J711184 | der Kopierer | B1 | kopimaskin | kopētājs |
| J267788 | die Überweisung | B1 | overføring | pārskaitījums |
| J913266 | die Zahlung | B1 | betaling | maksājums |
| J883307 | abonnieren | B1 | abonnere | abonēt |
| J417121 | das Girokonto | B1 | brukskonto | norēķinu konts |
| J839168 | das Golf | B1 | golf | golfs |
| J572602 | der Architekt | B1 | arkitekt | arhitekts |
| J634140 | die Forderung | B1 | krav | prasība |
| J835228 | ausschließen | B1 | utelukke | izslēgt |
| J712841 | reduzieren | B1 | redusere | samazināt |
| J966621 | die Übernachtung | B1 | overnatting | nakšņošana |
| J765830 | worüber | B1 | Hvad ... om | par ko |
| J544672 | die Überstunde | B1 | overtidstime | virsstunda |
| J987598 | der Wissenschaftler | B1 | forsker | zinātnieks |
| J412388 | digital | B1 | digital | digitāls |
| J419754 | der Einfall | B1 | innfall | ideja |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J766170 | realistisch | B1 | realistisk | reālistisks |
| J744283 | der Trend | B1 | trend | tendence |
| J742983 | der Migrant | B1 | migrant | migrants |
| J481180 | der Radfahrer | B1 | syklist | velosipēdists |
| J867650 | die Nachhilfe | B1 | leksehjelp | privātstundas |
| J432174 | der Alltag | B1 | hverdag | ikdiena |
| J774823 | verliebt | B1 | forelsket | iemīlējies |
| J886204 | die Präsentation | B1 | presentasjon | prezentācija |
| J467115 | die Mittelschule | B1 | ungdomsskole | vidusskola |
| J582849 | der Zeitpunkt | B1 | tidspunkt | brīdis |
| J451378 | kopieren | B1 | kopiere | kopēt |
| J916853 | die Zweitsprache | B1 | andrespråk | otrā valoda |
| J779355 | rauf | B1 | opp | augšā |
| J766304 | die Migration | B1 | migrasjon | migrācija |
| J698577 | das Zeichen | B1 | tegn | zīme |
| J724145 | der/die Tote | B1 | død | mirušais |
| J125865 | ausreichen | B1 | strekke til | pietikt |
| J809444 | die Wanderung | B1 | fottur | pārgājiens |
| J724932 | die Kneipe | B1 | kneipe | krogs |
| J884625 | ausdrucken | B1 | skrive ut | izdrukāt |
| J987638 | die Terrasse | B1 | terrasse | terase |
| J191357 | die Wiederholung | B1 | gjentakelse | atkārtojums |
| J231866 | runterwerfen | B1 | kaste ned | nomest lejā |
| J998199 | kritisch | B1 | kritisk | kritisks |
| J562092 | der Swimmingpool | B1 | svømmebasseng | peldbaseins |
| J872557 | das Kraftfahrzeug | B1 | motorvogn | mehāniskais transportlīdzeklis |
| J665764 | die Rufnummer | B1 | telefonnummer | tālruņa numurs |
| J479969 | die Entlassung | B1 | oppsigelse | atlaišana |
| J132388 | der Beleg | B1 | kvittering | čeks |
| J930292 | neulich | B1 | nylig | nesen |
| J670821 | kaputtmachen | B1 | ødelegge | salauzt |
| J896370 | der Praktikant | B1 | praktikant | praktikants |
| J272454 | das Abonnement | B1 | abonnement | abonements |
| J239875 | der Spot | B1 | reklameinnslag | reklāmas klips |
| J611435 | live | B1 | direkte | tiešraidē |
| J504029 | die Biologie | B1 | biologi | bioloģija |
| J968299 | der Hausmeister | B1 | vaktmester | apsaimniekotājs |
| J401741 | die Vermittlung | B1 | formidling | starpniecība |
| J996680 | Ostsee | B1 | kylling | Baltijas jūra |
| J996125 | die Enttäuschung | B1 | skuffelse | vilšanās |
| J729740 | zusätzlich | B1 | ekstra | papildu |
| J516479 | nirgendwo | B1 | ingensteds | nekur |
| J599649 | zahlreich | B1 | tallrik | daudzi |
| J708778 | der Elefant | B1 | elefant | zilonis |
| J897742 | Tierpark | B1 | dyrepark | zooloģiskais dārzs |
| J505903 | chic | B1 | elegant | elegants |
| J218505 | die Realität | B1 | virkelighet | realitāte |
| J351758 | das Buffet | B1 | buffet | bufete |
| J626315 | auseinander | B1 | fra hverandre | šķirti |
| J159205 | wütend | B1 | rasende | nikns |
| J423219 | zusagen | B1 | takke ja | piekrist |
| J925567 | die Mobilität | B1 | mobilitet | mobilitāte |
| J954508 | die Veranstaltung | B1 | arrangement | pasākums |
| J972115 | absolut | B1 | absolutt | absolūti |
| J598002 | das Studio | B1 | studio | studija |
| J326029 | die Wolle | B1 | ull | vilna |
| J833474 | die Therapie | B1 | terapi | terapija |
| J600594 | der Respekt | B1 | respekt | cieņa |
| J582845 | der Antwortbogen | B1 | svarark | atbilžu lapa |
| J939317 | die Mathe | B1 | matte | matemātika |
| J665919 | wirken | B1 | virke | iedarboties |
| J692833 | das Girokonto | B1 | halvpensjon | norēķinu konts |
| J889511 | die Entscheidung | B1 | beslutning | lēmums |
| J763462 | der Übersetzer | B1 | oversetter | tulkotājs |
| J426710 | die Struktur | B1 | struktur | struktūra |
| J809526 | der Bürgermeister | B1 | ordfører | mērs |
| J220422 | der Bundesrat | B1 | forbundsråd | Bundesrāts |
| J403295 | die Methode | B1 | fagperson | metode |
| J601997 | anzeigen | B1 | anmelde | ziņot (policijai) |
| J515891 | befriedigend | B1 | tilfredsstillende | apmierinošs |
| J715119 | die Wirkung | B1 | virkning | iedarbība |
| J278045 | strafbar | B1 | straffbar | sodāms |
| J638083 | die Vollzeit | B1 | heltid | pilna slodze |
| J609496 | tanken | B1 | fylle bensin | uzpildīt degvielu |
| J179232 | aufwachen | B1 | våkne | pamosties |
| J164143 | die Übersetzung | B1 | oversettelse | tulkojums |
| J666288 | der Kontinent | B1 | kontinent | kontinents |
| J273963 | das Zertifikat | B1 | sertifikat | sertifikāts |
| J755667 | die Kindertagesstätte | B1 | barnehage | bērnudārzs |
| J386875 | die Zutaten | B1 | ingredienser | sastāvdaļas |
| J151595 | jeweils | B1 | hver gang | katrreiz |
| J323539 | der Faktor | B1 | faktor | faktors |
| J639818 | der Notruf | B1 | nødanrop | ārkārtas izsaukums |
| J300758 | taub | B1 | døv | kurls |
| J466933 | die Methode | B1 | metode | metode |
| J533395 | anerkennen | B1 | anerkjenne | atzīt |
| J811267 | abmachen | B1 | avtale | vienoties |
| J355948 | abbiegen | B1 | svinge | nogriezties |
| J838118 | die Verabredung | B1 | avtale | tikšanās |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J862263 | ausstehen | B2 | tåle | ciest |
| J591671 | der Sumpf | B2 | sump | purvs |
| J908827 | die Option | B2 | alternativ | iespēja |
| J440049 | die Logik | B2 | logikk | loģika |
| J443495 | der Altar | B2 | alter | altāris |
| J924766 | die Zivilisation | B2 | sivilisasjon | civilizācija |
| J332213 | die Mama | B2 | ødelegge | mamma |
| J529279 | das Medium | B2 | medium | medijs |
| J900804 | runter | B2 | ned | lejā |
| J673457 | die Halluzination | B2 | hallusinasjon | halucinācija |
| J128397 | der Bandit | B2 | banditt | bandīts |
| J327281 | der Karton | B2 | pappeske | kartona kaste |
| J806136 | irgendjemand | B2 | noen | kāds |
| J347377 | der Junior | B2 | junior | juniors |
| J748452 | primitiv | B2 | primitiv | primitīvs |
| J193568 | die Geisel | B2 | gissel | ķīlnieks |
| J410466 | der Kommissar | B2 | politiinspektør | komisārs |
| J722933 | durchdrehen | B2 | flippe ut | zaudēt savaldību |
| J747360 | neidisch | B2 | misunnelig | skaudīgs |
| J401313 | sichergehen | B2 | forsikre seg | pārliecināties |
| J149588 | verschaffen | B2 | skaffe | sagādāt |
| J350283 | profitieren | B2 | tjene på | gūt labumu |
| J220478 | hinrichten | B2 | henrette | sodīt ar nāvi |
| J945414 | heutzutage | B2 | nå for tiden | mūsdienās |
| J808484 | der Cent | B2 | cent | cents |
| J460521 | der Herrscher | B2 | hersker | valdnieks |
| J635241 | durchziehen | B2 | gjennomføre | novest līdz galam |
| J696052 | benennen | B2 | benevne | nosaukt |
| J399806 | vorfahren | B2 | kjøre fram | piebraukt |
| J124134 | aufdecken | B2 | avsløre | atklāt |
| J263264 | talentiert | B2 | talentfull | talantīgs |
| J350738 | die Legende | B2 | legende | leģenda |
| J693663 | kooperieren | B2 | samarbeide | sadarboties |
| J135968 | der Diener | B2 | tjener | kalps |
| J956890 | entspannen | B2 | slappe av | atslābināties |
| J256241 | der Whisky | B2 | whisky | viskijs |
| J286690 | scannen | B2 | skanne | skenēt |
| J173591 | der General | B2 | general | ģenerālis |
| J520878 | wollen | B2 | ville | gribēt |
| J271378 | der Zauberer | B2 | trollmann | burvis |
| J152266 | auffangen | B2 | fange opp | noķert |
| J514983 | erstmal | B2 | først • vispirms | vispirms |
| J309945 | zerrissen | B2 | revet i stykker | saplēsts |
| J442669 | der Zugriff | B2 | tilgang | piekļuve |
| J119933 | wiederkommen | B2 | komme tilbake | atnākt atpakaļ |
| J404900 | die Phase | B2 | fase | fāze |
| J925924 | die Veranda | B2 | veranda | veranda |
| J525887 | egoistisch | B2 | egoistisk | egoistisks |
| J512320 | woanders | B2 | et annet sted | kaut kur citur |
| J521715 | der Hit | B2 | hit | hits |
| J512602 | angucken | B2 | se på | apskatīt |
| J151258 | der Astronaut | B2 | astronaut | astronauts |
| J563800 | drunter | B2 | under | apakšā |
| J942601 | magisch | B2 | magisk | maģisks |
| J163467 | das Angesicht | B2 | ansikt | seja |
| J842507 | wegschicken | B2 | sende bort | aizsūtīt prom |
| J854196 | ausliefern | B2 | utlevere | izdot |
| J983093 | verbannen | B2 | forvise | izraidīt |
| J804327 | antun | B2 | gjøre mot | nodarīt |
| J952570 | die Website | B2 | nettsted | tīmekļa vietne |
| J848948 | einzigartig | B2 | enestående | unikāls |
| J466792 | der Schurke | B2 | skurk | nelietis |
| J708779 | taugen | B2 | duge | derēt |
| J345729 | nee | B2 | nei | nē |
| J354789 | das Profil | B2 | profil | profils |
| J745444 | das Geschrei | B2 | skrik | kliegšana |
| J809898 | der Chauffeur | B2 | sjåfør | šoferis |
| J576145 | die Konzentration | B2 | konsentrasjon | koncentrēšanās |
| J299538 | der Cowboy | B2 | cowboy | kovbojs |
| J923676 | die Meile | B2 | mil | jūdze |
| J117770 | hopp | B2 | hopp | hop |
| J182647 | komplex | B2 | kompleks | komplekss |
| J707290 | der Gewinner | B2 | vinner | uzvarētājs |
| J958262 | der Yankee | B2 | yankee | jenkijs |
| J235942 | klarmachen | B2 | gjøre klart | izskaidrot |
| J184493 | staatlich | B2 | statlig | valsts |
| J740334 | der Dollar | B2 | dollar | dolārs |
| J201087 | tragisch | B2 | tragisk | traģisks |
| J377763 | das Mail | B2 | e-post | e-pasts |
| J937023 | das Pfund | B2 | pund | mārciņa |
| J680913 | der Applaus | B2 | applaus | aplausi |
| J166099 | runterkommen | B2 | komme ned | nokāpt lejā |
| J214637 | irgendetwas | B2 | noe | kaut kas |
| J634213 | rauskriegen | B2 | finne ut | izdibināt |
| J167079 | spanisch | B2 | spansk | spāņu |
| J838818 | der Herzog | B2 | hertug | hercogs |
| J625373 | flirten | B2 | flørte | flirtēt |
| J365310 | durchsuchen | B2 | gjennomsøke | pārmeklēt |
| J710692 | aufsuchen | B2 | oppsøke | apmeklēt |
| J879970 | die Zauberei | B2 | trolldom | burvestība |
| J358427 | hinlegen | B2 | legge fra seg | nolikt |
| J624555 | vorgeben | B2 | late som | izlikties |
| J242958 | voreilig | B2 | forhastet | pārsteidzīgs |
| J693352 | die Chemikalie | B2 | kjemikalie | ķīmiska viela |
| J877415 | reinziehen | B2 | trekke inn | ievilkt |
| J980621 | ermorden | B2 | myrde | noslepkavot |
| J262005 | eklig | B2 | ekkel | pretīgs |
| J892309 | der Scherz | B2 | spøk | joks |
| J276153 | der Diener | B2 | tilgang | kalps |
| J914482 | heulen | B2 | grine | raudāt |
| J333206 | der Klient | B2 | klient | klients |
| J167025 | programmieren | B2 | programmere | programmēt |
| J246948 | einbauen | B2 | bygge inn | iebūvēt |
| J716985 | wegwerfen | B2 | kaste | izmest |
| J913522 | bewaffnen | B2 | bevæpne | apbruņot |
| J522591 | verleihen | B2 | låne ut | aizdot |
| J276328 | der Single | B2 | singel | neprecēts cilvēks |
| J900169 | der Deal | B2 | avtale | darījums |
| J229854 | die Pasta | B2 | pasta | pasta (makaroni) |
| J727451 | der Impuls | B2 | impuls | impulss |
| J644974 | letztendlich | B2 | til syvende og sist | galu galā |
| J962492 | der Abdruck | B2 | avtrykk | nospiedums |
| J129716 | erstatten | B2 | refundere | atlīdzināt |
| J680590 | vorbeischauen | B2 | stikke innom | ienākt ciemos |
| J973728 | das Motto | B2 | motto | devīze |
| J443375 | infizieren | B2 | smitte | inficēt |
| J369649 | fesseln | B2 | binde | sasiet |
| J141730 | aktivieren | B2 | aktivere | aktivizēt |
| J485552 | zueinander | B2 | til hverandre | vienam pret otru |
| J927114 | der Kaiser | B2 | keiser | ķeizars |
| J193270 | die Info | B2 | info | informācija |
| J516140 | der Kurier | B2 | kurer • kurjers | kurjers |
| J755991 | der Baseball | B2 | baseball | beisbols |
| J431470 | hingehen | B2 | gå dit | aiziet turp |
| J182377 | loslegen | B2 | sette i gang | ķerties klāt |
| J696476 | der Transporter | B2 | varebil | furgons |
| J539752 | die Medaille | B2 | medalje | medaļa |
| J324041 | psychologisch | B2 | psykologisk | psiholoģisks |
| J813322 | die Strategie | B2 | strategi | stratēģija |
| J474008 | der/das Tattoo | B2 | tatovering | tetovējums |
| J387460 | der Brite | B2 | brite | brits |
| J219207 | der Schwachkopf | B2 | idiot | muļķis |
| J291019 | die Schublade | B2 | skuff | atvilktne |
| J436524 | der Zaun | B2 | gjerde | žogs |
| J918339 | unterliegen | B2 | tape | zaudēt |
| J247859 | aufwecken | B2 | vekke | pamodināt |
| J681148 | der/das Radar | B2 | radar | radars |
| J659640 | vereinen | B2 | forene | apvienot |
| J154332 | die Klippe | B2 | klippe | klints |
| J614148 | der Hai | B2 | hai | haizivs |
| J880115 | besagen | B2 | bety | nozīmēt |
| J972655 | das Motiv | B2 | motiv | motīvs |
| J589198 | schubsen | B2 | dytte | pagrūst |
| J387148 | identisch | B2 | identisk | identisks |
| J106763 | wiederhaben | B2 | få tilbake | dabūt atpakaļ |
| J314006 | anschreien | B2 | skrike til | uzkliegt |
| J807142 | einmalig | B2 | enestående | vienreizējs |
| J737999 | kichern | B2 | fnise | ķiķināt |
| J523121 | erstellen | B2 | utarbeide | izveidot |
| J410639 | der Riese | B2 | kjempe | milzis |
| J201866 | die Lektion | B2 | lekse | mācība |
| J433671 | recherchieren | B2 | undersøke | pētīt |
| J696988 | vergeben | B2 | tilgi | piedot |
| J188075 | der/das Dschungel | B2 | jungel | džungļi |
| J710585 | beeindruckend | B2 | imponerende | iespaidīgs |
| J666322 | vorwerfen | B2 | bebreide | pārmest |
| J940541 | quasi | B2 | så godt som | tā teikt |
| J527368 | der Coach | B2 | trener | treneris |
| J811033 | der Alkoholiker | B2 | alkoholiker | alkoholiķis |
| J517170 | der/das Level | B2 | nivå | līmenis |
| J541955 | der Drink | B2 | komme tilbake | dzēriens |
| J950982 | wiedergutmachen | B2 | gjøre godt igjen | izlabot |
| J105447 | der Papa | B2 | pappa | tētis |
| J687397 | verfluchen | B2 | forbanne | nolādēt |
| J440413 | der/das Shuttle | B2 | skyttelbuss | maršruta transports |
| J736790 | das Dynamit | B2 | dynamitt | dinamīts |
| J101104 | wissenschaftlich | B2 | vitenskapelig | zinātnisks |
| J725781 | der Franzose | B2 | franskmann | francūzis |
| J425934 | ausrechnen | B2 | regne ut | aprēķināt |
| J779325 | elektronisch | B2 | elektronisk | elektronisks |
| J360025 | die Drohne | B2 | drone | drons |
| J651793 | der Japaner | B2 | japaner | japānis |
| J452002 | reichlich | B2 | rikelig | bagātīgs |
| J636508 | eiskalt | B2 | iskald | ledusauksts |
| J526836 | ruinieren | B2 | ruinere | sabojāt |
| J926588 | rauslassen | B2 | slippe ut | izlaist ārā |
| J173900 | offensichtlich | B2 | åpenbart | acīmredzami |
| J523000 | wiedererkennen | B2 | gjenkjenne | atpazīt |
| J500953 | mitspielen | B2 | spille med | spēlēt līdzi |
| J473379 | der/das Kilo | B2 | kilo | kilograms |
| J781646 | der Terrorist | B2 | terrorist | terorists |
| J349597 | lesbisch | B2 | lesbisk | lesbisks |
| J692276 | reinkommen | B2 | komme inn | ienākt |
| J376927 | davonkommen | B2 | slippe unna | izsprukt |
| J513740 | bedrohlich | B2 | truende | draudīgs |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J152702 | die Dimension | B2 | dimensjon | dimensija |
| J389450 | ausreden | B2 | snakke ferdig | izrunāties |
| J118735 | der Bischof | B2 | biskop | bīskaps |
| J496282 | auftauchen | B2 | dukke opp | parādīties |
| J666948 | der Samurai | B2 | samurai | samurajs |
| J209453 | aufsteigen | B2 | stige opp | pacelties |
| J480394 | die Trompete | B2 | trompet | trompete |
| J413151 | die Division | B2 | divisjon | divīzija |
| J443272 | vertreiben | B2 | fordrive | padzīt |
| J349396 | abwischen | B2 | tørke av | noslaucīt |
| J793683 | der Premierminister | B2 | statsminister | premjerministrs |
| J610344 | der Henker | B2 | bøddel | bende |
| J937729 | armselig | B2 | ynkelig | nožēlojams |
| J432604 | der Jude | B2 | jøde | ebrejs |
| J988821 | der Pfeil | B2 | pil | bulta |
| J465165 | der Marsch | B2 | marsj | maršs |
| J153593 | der Verlass | B2 | pålitelighet | paļaušanās |
| J164378 | englisch | B2 | engelsk | angļu |
| J370828 | der Gouverneur | B2 | guvernør | gubernators |
| J119410 | die Crew | B2 | mannskap | apkalpe |
| J652428 | mitbekommen | B2 | få med seg | uztvert |
| J663114 | die Wurzel | B2 | rot | sakne |
| J891629 | italienisch | B2 | italiensk | itāļu |
| J490262 | der Raub | B2 | ran | laupīšana |
| J285429 | auslassen | B2 | utelate | izlaist |
| J323288 | reinlassen | B2 | slippe inn | ielaist |
| J807846 | freigeben | B2 | frigi | atbrīvot |
| J581715 | ausprobieren | B2 | prøve ut | izmēģināt |
| J522064 | einfangen | B2 | fange inn | noķert |
| J702933 | spirituell | B2 | åndelig | garīgs |
| J478397 | der Abzug | B2 | fradrag | atvilkšana |
| J408237 | das Turnier | B2 | turnering | turnīrs |
| J510579 | einjagen | B2 | jage | iedvest (bailes) |
| J843874 | dastehen | B2 | stå der | stāvēt |
| J306362 | keinerlei | B2 | ingen som helst | nekāds |
| J637497 | rausholen | B2 | få ut | izvilkt ārā |
| J185365 | wobei | B2 | hvorved | pie kam |
| J117066 | wovor | B2 | evighet | no kā |
| J243846 | logisch | B2 | logisk | loģisks |
| J814598 | die Heiligkeit | B2 | hellighet | svētums |
| J283575 | die Witwe | B2 | enke | atraitne |
| J862516 | biologisch | B2 | biologisk | bioloģisks |
| J737272 | der Zwerg | B2 | dverg | rūķis |
| J968323 | worauf | B2 | hvorpå | uz ko |
| J927844 | das Tagebuch | B2 | dagbok | dienasgrāmata |
| J729858 | weiterleben | B2 | leve videre | dzīvot tālāk |
| J549603 | nachsehen | B2 | sjekke | pārbaudīt |
| J233827 | absehen | B2 | forutse | paredzēt |
| J115329 | vorbeikommen | B2 | stikke innom | iegriezties |
| J940630 | der Gestank | B2 | stank | smirdoņa |
| J504560 | einbringen | B2 | innbringe | ienest |
| J297530 | die Enge | B2 | trangt | šaurība |
| J826213 | losgehen | B2 | begynne | sākties |
| J288322 | provozieren | B2 | provosere | provocēt |
| J832526 | widerfahren | B2 | hende | notikt (ar kādu) |
| J613450 | der Italiener | B2 | italiener | itālis |
| J913672 | die Veranda | B2 | kilo | veranda |
| J140123 | das Attentat | B2 | attentat | atentāts |
| J541489 | erstaunlich | B2 | forbløffende | pārsteidzošs |
| J229314 | der Kumpel | B2 | kompis | draugs |
| J644613 | das Privileg | B2 | privilegium | privilēģija |
| J688524 | der Jeep | B2 | jeep | džips |
| J349019 | der Rebell | B2 | opprører | dumpinieks |
| J272929 | auffliegen | B2 | bli avslørt | tikt atklātam |
| J655729 | der Assistent | B2 | assistent | asistents |
| J718733 | fernhalten | B2 | holde unna | turēt pa gabalu |
| J404940 | erstklassig | B2 | førsteklasses | pirmklasīgs |
| J762139 | der Flieger | B2 | fly | lidmašīna |
| J524452 | gigantisch | B2 | gigantisk | gigantisks |
| J515883 | charmant | B2 | sjarmerende | burvīgs |
| J279460 | entfernt | B2 | fjern | attāls |
| J500792 | definitiv | B2 | definitivt | noteikti |
| J590985 | die Zelle | B2 | celle | kamera |
| J511115 | aufgrund | B2 | på grunn av | sakarā ar |
| J488582 | der Freak | B2 | raring | dīvainis |
| J514290 | krachen | B2 | brake | brīkšķēt |
| J638058 | griechisch | B2 | gresk | grieķu |
| J508050 | aufbringen | B2 | skaffe | sagādāt |
| J331451 | vornehm | B2 | fornem | cēls |
| J455469 | der Abgeordneter | B2 | stortingsrepresentant | deputāts |
| J144423 | der Berliner | B2 | berliner | berlīnietis |
| J969119 | der Ermittler | B2 | etterforsker | izmeklētājs |
| J187405 | der Tower | B2 | kontrolltårn | vadības tornis |
| J160165 | der Segen | B2 | velsignelse | svētība |
| J630647 | bunkern | B2 | hamstre | uzkrāt |
| J393024 | heimkommen | B2 | arrestere | pārnākt mājās |
| J801302 | der Baron | B2 | baron | barons |
| J507558 | die Prinzessin | B2 | prinsesse | princese |
| J186788 | hinweg | B2 | over | pāri |
| J974417 | pur | B2 | ren | tīrs |
| J738266 | der Herrgott | B2 | Herregud | Dievs Kungs |
| J790831 | antik | B2 | antikk | antīks |
| J713228 | hinterlassen | B2 | etterlate | atstāt |
| J232499 | der Ranger | B2 | oppsynsmann | mežsargs |
| J937099 | durchgeknallt | B2 | sprø | sajucis |
| J383122 | rausgehen | B2 | gå ut | iziet ārā |
| J414622 | herbringen | B2 | ta hit | atnest šurp |
| J732808 | der Mythos | B2 | myte | mīts |
| J165204 | dramatisch | B2 | dramatisk | dramatisks |
| J945662 | vorsprechen | B2 | gå på audition | noklausīties (aktierim) |
| J998759 | loswerden | B2 | bli kvitt | tikt vaļā |
| J527207 | verdecken | B2 | dekke til | aizsegt |
| J206881 | schnappen | B2 | snappe | sagrābt |
| J653260 | hierherkommen | B2 | komme hit | atnākt šurp |
| J664846 | die Rakete | B2 | rakett | raķete |
| J970757 | das Kokain | B2 | kokain | kokaīns |
| J379299 | lutschen | B2 | suge | sūkāt |
| J446687 | der Prophet | B2 | profet | pravietis |
| J441001 | registrieren | B2 | registrere • reģistrēt | reģistrēt |
| J584378 | das Motel | B2 | motell | motelis |
| J243610 | die Nachbarschaft | B2 | nabolag | apkaime |
| J410105 | die Mission | B2 | oppdrag | misija |
| J498064 | himmlisch | B2 | himmelsk | debešķīgs |
| J155656 | verhungern | B2 | sulte i hjel | nomirt badā |
| J644720 | kommunizieren | B2 | kommunisere | sazināties |
| J449959 | benommen | B2 | omtåket | apdullis |
| J327735 | ausfindig | B2 | spore opp | atrodams (ausfindig machen) |
| J620631 | entschieden | B2 | bestemt | apņēmīgs |
| J437262 | inspirieren | B2 | inspirere | iedvesmot |
| J855763 | die Melodie | B2 | melodi | melodija |
| J578941 | der Vetter | B2 | fetter | brālēns |
| J333005 | aufbewahren | B2 | oppbevare | glabāt |
| J318625 | zuschlagen | B2 | slå til | iesist |
| J652325 | derzeit | B2 | dukke seg | pašlaik |
| J424594 | die Bande | B2 | bande | banda |
| J535051 | ausrasten | B2 | klikke | zaudēt savaldību |
| J616702 | woran | B2 | hvorpå | pie kā |
| J907948 | die Mutti | B2 | mamma | mammīte |
| J371565 | rumlaufen | B2 | gå rundt | staigāt apkārt |
| J984334 | aufwachsen | B2 | teknisk | uzaugt |
| J321128 | weitermachen | B2 | fortsette | turpināt |
| J329355 | keineswegs | B2 | på ingen måte | nekādā ziņā |
| J904562 | der Drink | B2 | drink | dzēriens |
| J489408 | quitt | B2 | kvitt | kvit |
| J968825 | registrieren | B2 | registrere | reģistrēt |
| J486551 | naiv | B2 | naiv | naivs |
| J104574 | aushalten | B2 | holde ut | izturēt |
| J615819 | weitergehen | B2 | gå videre | iet tālāk |
| J190486 | untergehen | B2 | synke | nogrimt |
| J450556 | das Halloween | B2 | halloween | Helovīns |
| J650660 | klassisch | B2 | klassisk | klasisks |
| J183480 | der Liebhaber | B2 | elsker | mīlētājs |
| J700084 | kreischen | B2 | skrike | spiegt |
| J305720 | pennen | B2 | sove | gulēt (sarunvalodā) |
| J390058 | herausfinden | B2 | finne ut | noskaidrot |
| J560262 | klauen | B2 | stjele | zagt |
| J577946 | der Donut | B2 | smultring | virtulis |
| J425422 | anspannen | B2 | spenne | sasprindzināt |
| J685104 | die Mafia | B2 | mafia | mafija |
| J599612 | die Story | B2 | historie | stāsts |
| J871654 | anonym | B2 | anonym • anonīms | anonīms |
| J529954 | die Flagge | B2 | flagg | karogs |
| J450052 | das Gebiss | B2 | tenner | zobi |
| J422638 | der Tumor | B2 | svulst | audzējs |
| J773258 | das Dinner | B2 | middag | vakariņas |
| J698592 | die Reichweite | B2 | rekkevidde | sniedzamība |
| J425014 | die Korrektur | B2 | retting | labojums |
| J625675 | bestens | B2 | utmerket | vislabāk |
| J908059 | dahinter | B2 | bak | aiz tā |
| J712672 | die Kreatur | B2 | skapning | radījums |
| J214807 | das Segel | B2 | seil | bura |
| J900025 | plagen | B2 | plage | mocīt |
| J433830 | ablaufen | B2 | forløpe | noritēt |
| J180184 | abhauen | B2 | stikke av | aizlaisties |
| J159712 | der Teufel | B2 | djevel | velns |
| J289176 | misstrauisch | B2 | mistenksom | neuzticīgs |
| J671315 | der Teddy | B2 | teddybjørn | rotaļu lācītis |
| J251459 | die Wirklichkeit | B2 | virkelighet | īstenība |
| J213550 | die Zeremonie | B2 | seremoni | ceremonija |
| J573536 | arabisch | B2 | arabisk | arābu |
| J672747 | albern | B2 | fjollete | muļķīgs |
| J548841 | das Monster | B2 | monster | briesmonis |
| J606818 | der Tempel | B2 | tempel | templis |
| J549180 | der Teenager | B2 | tenåring | pusaudzis |
| J960914 | der/das Alien | B2 | romvesen | citplanētietis |
| J483817 | winzig | B2 | bitte liten | sīks |
| J839984 | der Flecken | B2 | flekk | traips |
| J315040 | die Substanz | B2 | substans | viela |
| J122760 | die Sicht | B2 | sikt | redzamība |
| J748805 | der Tiger | B2 | tiger | tīģeris |
| J726821 | die Patrouille | B2 | patrulje | patruļa |
| J437458 | der Thron | B2 | trone | tronis |
| J877349 | zufolge | B2 | ifølge | saskaņā ar |
| J409048 | lausig | B2 | elendig | nožēlojams |
| J986285 | das Meeting | B2 | møte | sanāksme |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J326097 | spanisch | B2 | spansk • spāņu | spāņu |
| J117220 | der Inspektor | B2 | inspektør | inspektors |
| J109074 | sicherstellen | B2 | sikre | nodrošināt |
| J468262 | pusten | B2 | puste | pūst |
| J847212 | der Abschaum | B2 | avskum | padibenes |
| J791179 | schwedisch | B2 | svensk | zviedru |
| J875691 | die Ausschau | B2 | utkikk | raudzīšanās |
| J294269 | irgendwer | B2 | noen | kāds |
| J956415 | hinsetzen | B2 | sette seg | apsēsties |
| J441915 | unsichtbar | B2 | usynlig | neredzams |
| J647970 | ausflippen | B2 | flippe ut | zaudēt savaldību |
| J269596 | der Krach | B2 | bråk | troksnis |
| J129893 | beeindrucken | B2 | imponere | atstāt iespaidu |
| J313467 | der Senator | B2 | senator | senators |
| J648287 | die Wanze | B2 | veggedyr | blakts |
| J674362 | die Staffel | B2 | sesong | sezona (seriāla) |
| J989058 | das Visier | B2 | sikte | tēmeklis |
| J381183 | infrage | B2 | tvilsom | apšaubāms |
| J378944 | der Reiz | B2 | tiltrekning | pievilcība |
| J568210 | bewirken | B2 | bevirke | panākt |
| J957893 | wozu | B2 | hvorfor | kam |
| J523620 | das Quartier | B2 | losji | mītne |
| J221173 | engagieren | B2 | At hyre | angažēt |
| J443980 | durchstehen | B2 | komme gjennom | izturēt |
| J884654 | ergehen | B2 | gå | klāties |
| J453916 | die Ewigkeit | B2 | evighet | mūžība |
| J480721 | der Zauber | B2 | trolldom | burvība |
| J263612 | die Emotion | B2 | følelse | emocija |
| J132470 | erschaffen | B2 | skape | radīt |
| J906327 | der Farmer | B2 | bonde | fermeris |
| J894134 | der Orden | B2 | orden | ordenis |
| J756998 | wegkommen | B2 | komme seg bort | tikt prom |
| J941151 | deaktivieren | B2 | deaktivere | deaktivizēt |
| J857974 | erstechen | B2 | stikke i hjel | nodurt |
| J841062 | das Anzeichen | B2 | tegn | pazīme |
| J568526 | der Psychopath | B2 | psykopat | psihopāts |
| J385732 | ducken | B2 | dukke seg | pieliekties |
| J312997 | zerbrechen | B2 | gå i stykker | saplīst |
| J583601 | anvertrauen | B2 | betro | uzticēt |
| J288265 | der Boss | B2 | sjef | boss |
| J691044 | der Produzent | B2 | produsent | producents |
| J435198 | der Psychiater | B2 | psykiater | psihiatrs |
| J773831 | wovon | B2 | hvorav | no kā |
| J724042 | anstatt | B2 | i stedet for | tā vietā |
| J584187 | erneut | B2 | på nytt | atkal |
| J150982 | doof | B2 | dum | stulbs |
| J414789 | zur | B2 | til | uz (zu + der) |
| J761229 | der Diamant | B2 | diamant | dimants |
| J101780 | hinfahren | B2 | kjøre dit | aizbraukt turp |
| J774196 | schnattern | B2 | skravle | pļāpāt |
| J272892 | der Feigling | B2 | feiging | gļēvulis |
| J682693 | aufteilen | B2 | fordele | sadalīt |
| J130461 | geheimnisvoll | B2 | mystisk | noslēpumains |
| J191994 | der Butler | B2 | butler | sulainis |
| J617865 | zusammenbrechen | B2 | bryte sammen | sabrukt |
| J122716 | der Check | B2 | sjekk | pārbaude |
| J367697 | der Komplize | B2 | medskyldig | līdzdalībnieks |
| J138533 | sacht | B2 | forsiktig | viegli |
| J969226 | nachsehen | B2 | At efterse | pārbaudīt |
| J904920 | nirgendwohin | B2 | Ingen steder | nekur |
| J604600 | besorgt | B2 | bekymret | norūpējies |
| J203521 | flehen | B2 | trygle | lūgties |
| J133284 | das Segel | B2 | fange inn | bura |
| J702543 | die Einsamkeit | B2 | ensomhet | vientulība |
| J107104 | womit | B2 | hvormed | ar ko |
| J558486 | das Biest | B2 | beist | zvērs |
| J181718 | der Wurm | B2 | mark | tārps |
| J375167 | kassieren | B2 | innkassere | iekasēt |
| J631322 | die Crew | B2 | Besætning | apkalpe |
| J798189 | amerikanisch | B2 | amerikansk | amerikāņu |
| J635926 | der Anfall | B2 | anfall | lēkme |
| J148859 | die Allianz | B2 | allianse | alianse |
| J494843 | der Charme | B2 | sjarm | šarms |
| J499246 | das Echo | B2 | ekko | atbalss |
| J416650 | die Karre | B2 | kjerre | vecs auto |
| J578370 | hiervon | B2 | herav | no šī |
| J364594 | der Spion | B2 | spion | spiegs |
| J978240 | beim | B2 | hos | pie (bei + dem) |
| J643563 | die Zigarre | B2 | sigar | cigārs |
| J277799 | die Frequenz | B2 | frekvens | frekvence |
| J574955 | genetisch | B2 | genetisk | ģenētisks |
| J567788 | das Wrack | B2 | vrak | vraks |
| J795038 | zusammenarbeiten | B2 | samarbeide | sadarboties |
| J183300 | heimkommen | B2 | komme hjem | pārnākt mājās |
| J940523 | sexuell | B2 | seksuell | seksuāls |
| J216801 | die Episode | B2 | episode | sērija |
| J626760 | schiefgehen | B2 | gå galt | neizdoties |
| J211921 | der Pirat | B2 | pirat | pirāts |
| J474731 | bedauerlich | B2 | beklagelig | nožēlojams |
| J268344 | zukommen | B2 | komme mot | tuvoties |
| J167771 | der Angreifer | B2 | angriper | uzbrucējs |
| J250551 | der/das Safe | B2 | safe | seifs |
| J725396 | psychisch | B2 | psykisk | psihisks |
| J305460 | die Vision | B2 | visjon | vīzija |
| J474662 | der Admiral | B2 | admiral | admirālis |
| J864038 | der Anhang | B2 | vedlegg | pielikums |
| J257943 | der Graf | B2 | greve | grāfs |
| J751531 | der Sektor | B2 | sektor | sektors |
| J780767 | heikel | B2 | ømtålig | delikāts |
| J582817 | mies | B2 | elendig | slikts |
| J430253 | britisch | B2 | britisk | britu |
| J236311 | der Aufstand | B2 | opprør | sacelšanās |
| J777516 | piepen | B2 | pipe | pīkstēt |
| J140202 | vormachen | B2 | vise | parādīt priekšā |
| J805175 | ohnehin | B2 | uansett | tā kā tā |
| J411635 | die Kommode | B2 | kommode | kumode |
| J571001 | adoptieren | B2 | adoptere | adoptēt |
| J978209 | vorerst | B2 | foreløpig | pagaidām |
| J591401 | weggehen | B2 | gå bort | aiziet |
| J732908 | betteln | B2 | tigge | ubagot |
| J749235 | der Nachtisch | B2 | dessert | deserts |
| J941890 | quietschen | B2 | knirke | čīkstēt |
| J203882 | der Jet | B2 | jetfly | reaktīvā lidmašīna |
| J759849 | mittlerweile | B2 | etter hvert | pa to laiku |
| J853781 | moralisch | B2 | moralsk | morāls |
| J621953 | hegen | B2 | nære | lolot |
| J216521 | irisch | B2 | irsk | īru |
| J882222 | hochgehen | B2 | eksplodere | uzsprāgt |
| J221181 | leidenschaftlich | B2 | lidenskapelig | kaislīgs |
| J457832 | segnen | B2 | velsigne | svētīt |
| J557263 | umbringen | B2 | drepe | nogalināt |
| J988397 | das Klo | B2 | do | tualete |
| J867828 | das Nickerchen | B2 | lur | snauda |
| J939120 | physisch | B2 | fysisk | fizisks |
| J992127 | der Prinz | B2 | prins | princis |
| J922513 | der Champion | B2 | mester | čempions |
| J562792 | selbe | B2 | samme | tas pats |
| J906715 | beinhalten | B2 | inneholde | ietvert |
| J379717 | der Stopp | B2 | stopp | stop |
| J614637 | hierbleiben | B2 | bli her | palikt šeit |
| J831979 | das Ego | B2 | ego | ego |
| J670135 | der Trank | B2 | trylledrikk | dzēriens |
| J594264 | sicherlich | B2 | sikkert | noteikti |
| J273381 | eigenartig | B2 | eiendommelig | savāds |
| J398710 | flippen | B2 | kaste mynt | uzsist (monētu) |
| J179427 | die Folter | B2 | tortur | spīdzināšana |
| J927567 | das Outfit | B2 | antrekk | tērps |
| J305438 | eingreifen | B2 | gripe inn | iejaukties |
| J599122 | die Kombination | B2 | kombinasjon | kombinācija |
| J821818 | mexikanisch | B2 | meksikansk | meksikāņu |
| J768191 | schmuggeln | B2 | smugle | kontrabandēt |
| J399949 | schwindlig | B2 | svimmel | reibonīgs |
| J988128 | das Set | B2 | sett | komplekts |
| J142818 | reingehen | B2 | gå inn | ieiet iekšā |
| J692072 | bluffen | B2 | bløffe | blefot |
| J957248 | hinbringen | B2 | bringe dit | aiznest |
| J371981 | die Liga | B2 | liga | līga |
| J850117 | woraus | B2 | hvorav | no kā |
| J505142 | der Spinner | B2 | tulling | trakulis |
| J720083 | die Korrektur | B2 | retting • labojums | labojums |
| J525345 | das Koma | B2 | koma | koma |
| J252700 | festnehmen | B2 | arrestere | aizturēt |
| J183600 | umlegen | B2 | flytte | nolikt (citādi) |
| J364426 | angucken | B2 | At kigge på | apskatīt |
| J919208 | dreckig | B2 | skitten • netīrs | netīrs |
| J769005 | ausrauben | B2 | rane | aplaupīt |
| J515156 | das Casino | B2 | kasino | kazino |
| J380035 | unfassbar | B2 | ufattelig | neaptverams |
| J261616 | die Suite | B2 | suite | luksusnumurs |
| J198697 | das Timing | B2 | timing | laika izvēle |
| J480070 | der Kardinal | B2 | kardinal | kardināls |
| J451686 | der Ausbruch | B2 | rømning | izlaušanās |
| J820836 | der Therapeut | B2 | terapeut | terapeits |
| J372445 | entgehen | B2 | unngå | izvairīties |
| J416144 | drauf | B2 | oppå | virsū |
| J538224 | das Schicksal | B2 | skjebne | liktenis |
| J217504 | der Besitz | B2 | eiendom | īpašums |
| J145019 | die Perspektive | B2 | perspektiv | perspektīva |
| J640204 | der Sultan | B2 | sultan | sultāns |
| J288175 | bereithalten | B2 | hålla redo | turēt gatavībā |
| J497572 | das Archiv | B2 | arkiv | arhīvs |
| J614341 | irgend | B2 | noen | kaut |
| J850921 | igitt | B2 | æsj | fui |
| J277877 | der Priester | B2 | prest | priesteris |
| J193002 | russisch | B2 | russisk | krievu |
| J921751 | das Exemplar | B2 | eksemplar | eksemplārs |
| J632869 | davonlaufen | B2 | At løbe sin vej | aizbēgt |
| J688571 | vermasseln | B2 | ødelegge | sabojāt |
| J837972 | der Ritter | B2 | ridder | bruņinieks |
| J334284 | offenbaren | B2 | åpenbare | atklāt |
| J341695 | die Galaxie | B2 | galakse | galaktika |
| J849707 | der Chinese | B2 | kineser | ķīnietis |
| J136527 | der Football | B2 | amerikansk fotball | amerikāņu futbols |
| J916341 | die Suche | B2 | søk | meklēšana |
| J339001 | das Universum | B2 | univers | Visums |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J178763 | der Fang | B2 | fangst | loms |
| J325561 | homosexuell | B2 | homofil | homoseksuāls |
| J341145 | der Highway | B2 | motorvei | šoseja |
| J849467 | die Bestie | B2 | beist | zvērs |
| J191025 | japanisch | B2 | japansk | japāņu |
| J128986 | der Schuft | B2 | skurk | nelietis |
| J999477 | der Leutnant | B2 | løytnant | leitnants |
| J179692 | der Bursche | B2 | kar | puisis |
| J663714 | verstorben | B2 | avdød | miris |
| J403382 | bewusstlos | B2 | bevisstløs | bezsamaņā |
| J403201 | hoffnungslos | B2 | håpløs | bezcerīgs |
| J365508 | ausdenken | B2 | finne på | izdomāt |
| J852921 | der Standort | B2 | plassering | atrašanās vieta |
| J293760 | zerbrechen | B2 | fordrive | saplīst |
| J800313 | das Komitee | B2 | komité | komiteja |
| J921614 | zur | B2 | beklagelig | uz (zu + der) |
| J622898 | verwunden | B2 | såre | ievainot |
| J745885 | spendieren | B2 | spandere | izmaksāt |
| J523090 | diesmal | B2 | denne gangen | šoreiz |
| J513933 | abschneiden | B2 | skjære av | nogriezt |
| J110444 | der Status | B2 | status | statuss |
| J111754 | die Wut | B2 | raseri | niknums |
| J820076 | hierhin | B2 | hit | šurp |
| J410912 | ticken | B2 | tikke | tikšķēt |
| J944547 | der Zentimeter | B2 | centimeter | centimetrs |
| J595116 | ansonsten | B2 | ellers | citādi |
| J720790 | ausleihen | B2 | låne | aizņemties |
| J321410 | das Archiv | B2 | tjener | arhīvs |
| J785556 | der Helikopter | B2 | helikopter | helikopters |
| J551073 | der Zivilist | B2 | sivilist | civiliedzīvotājs |
| J394645 | hinkriegen | B2 | få til | padarīt |
| J544186 | massiv | B2 | massiv | masīvs |
| J797569 | verziehen | B2 | fortrekke | saviebt (seju) |
| J508267 | evakuieren | B2 | evakuere | evakuēt |
| J269677 | verloren | B2 | tapt | pazudis |
| J677063 | antreten | B2 | tiltre | stāties (amatā) |
| J487283 | der Fluch | B2 | forbannelse | lāsts |
| J948976 | das Kompliment | B2 | kompliment | kompliments |
| J441437 | anfassen | B2 | ta på | pieskarties |
| J371293 | herumlaufen | B2 | løpe rundt | staigāt apkārt |
| J525254 | bemerkenswert | B2 | bemerkelsesverdig | ievērojams |
| J154866 | der Roboter | B2 | robot | robots |
| J829087 | der Sensor | B2 | sensor | sensors |
| J779417 | medizinisch | B2 | medisinsk | medicīnisks |
| J792179 | stattdessen | B2 | i stedet | tā vietā |
| J584137 | auflegen | B2 | legge på | nolikt klausuli |
| J113859 | zurecht | B2 | med rette | pareizi |
| J371257 | die Depression | B2 | depresjon | depresija |
| J877581 | die Nachbarschaft | B2 | nabolag • apkaime | apkaime |
| J721336 | die Parade | B2 | parade | parāde |
| J358232 | der Samurai | B2 | sikre | samurajs |
| J759582 | bereithalten | B2 | holde klar | turēt gatavībā |
| J617890 | der Clown | B2 | klovn | klauns |
| J678698 | der Euro | B2 | euro | eiro |
| J976534 | der Schwachsinn | B2 | tull | muļķības |
| J614422 | apropos | B2 | apropos | starp citu |
| J641460 | abwischen | B2 | formel | noslaucīt |
| J816094 | der Generator | B2 | generator | ģenerators |
| J469184 | der Knall | B2 | smell | blīkšķis |
| J353439 | hinkommen | B2 | komme dit | nokļūt |
| J176577 | engagieren | B2 | engasjere | angažēt |
| J353502 | wegnehmen | B2 | ta bort | atņemt |
| J260946 | die Abreise | B2 | avreise | aizbraukšana |
| J963648 | betreten | B2 | tre inn i | ieiet |
| J123386 | sehnen | B2 | lengte | ilgoties |
| J763987 | beichten | B2 | skrifte | izsūdzēt grēkus |
| J478994 | das Tausend | B2 | tusen | tūkstotis |
| J292749 | die Sirene | B2 | sirene | sirēna |
| J192972 | die Schenke | B2 | kro | krogs |
| J969993 | vergraben | B2 | grave ned | aprakt |
| J753224 | basieren | B2 | basere seg | balstīties |
| J794838 | wonach | B2 | hvoretter | pēc kā |
| J336778 | der Anblick | B2 | syn | skats |
| J891567 | die Mama | B2 | mamma | mamma |
| J129182 | der Knecht | B2 | dreng | kalps |
| J347734 | zart | B2 | mør | maigs |
| J377717 | ansetzen | B2 | fastsette | noteikt (laiku) |
| J973208 | die Villa | B2 | villa | villa |
| J492939 | weswegen | B2 | hvorfor | kāpēc |
| J141991 | nochmal | B2 | en gang til | vēlreiz |
| J930562 | der Engel | B2 | engel | eņģelis |
| J454361 | hurra | B2 | hurra | urā |
| J232653 | aktivieren | B2 | aktivera | aktivizēt |
| J439092 | das Budget | B2 | budsjett | budžets |
| J253831 | wegtreten | B2 | tre av | atkāpties |
| J384097 | der Revolver | B2 | revolver | revolveris |
| J169018 | durchdrehen | B2 | flippe ut • zaudēt savaldību | zaudēt savaldību |
| J256165 | abgefahren | B2 | sprø | traks (sarunvalodā) |
| J651296 | enorm | B2 | enorm | milzīgs |
| J504269 | die Kutsche | B2 | vogn | kariete |
| J191463 | der Amerikaner | B2 | amerikaner | amerikānis |
| J247971 | widerstehen | B2 | motstå | pretoties |
| J211166 | vorgehen | B2 | gå fram | rīkoties |
| J877479 | die Magd | B2 | tjenestepike | kalpone |
| J314878 | der Wolf | B2 | ulv | vilks |
| J373129 | besoffen | B2 | full | piedzēries |
| J556488 | auffinden | B2 | finne | atrast |
| J428845 | der Dolch | B2 | dolk | duncis |
| J486405 | die Auszeit | B2 | pause | pārtraukums |
| J177521 | wehren | B2 | forsvare seg | aizstāvēties |
| J765517 | der Eindringling | B2 | inntrenger | iebrucējs |
| J164487 | verflucht | B2 | forbannet | nolādēts |
| J637961 | dran | B2 | på | klāt |
| J823599 | die Perle | B2 | perle | pērle |
| J707465 | der Look | B2 | stil | izskats |
| J855807 | technisch | B2 | teknisk | tehnisks |
| J291078 | der Kram | B2 | skrot | krāmi |
| J135732 | fertigmachen | B2 | gjøre ferdig | pabeigt |
| J841177 | vielmals | B2 | mange ganger | daudzkārt |
| J934442 | der Hintern | B2 | rumpe | dibens |
| J347076 | hiermit | B2 | herved | ar šo |
| J630313 | andermal | B2 | en annen gang | citreiz |
| J722823 | das Argument | B2 | argument | arguments |
| J320218 | der Wal | B2 | hval | valis |
| J703583 | davonlaufen | B2 | løpe sin vei | aizbēgt |
| J764369 | weitergeben | B2 | gi videre | nodot tālāk |
| J772325 | obdachlos | B2 | hjemløs | bezpajumtnieks |
| J138220 | aua | B2 | au | ai |
| J538528 | rauskommen | B2 | komme ut | iznākt ārā |
| J313377 | die Uhrzeit | B2 | klokkeslett | pulksteņa laiks |
| J722970 | der Kater | B2 | hannkatt | runcis |
| J137468 | weiterhin | B2 | fortsatt | arī turpmāk |
| J787298 | klammern | B2 | klamre seg | pieķerties |
| J697442 | zusammenhalten | B2 | holde sammen | turēties kopā |
| J884464 | anfahren | B2 | kjøre på | uzbraukt |
| J129622 | anstarren | B2 | stirre på | blenzt |
| J527290 | professionell | B2 | profesjonell | profesionāls |
| J288558 | die Version | B2 | versjon | versija |
| J948370 | ausbrechen | B2 | rømme | izbēgt |
| J415188 | jedermann | B2 | enhver | ikviens |
| J487690 | die Unschuld | B2 | uskyld | nevainība |
| J376931 | rummachen | B2 | kline | skūpstīties |
| J687407 | weltweit | B2 | verden over | pasaulē |
| J911205 | beeindruckt | B2 | imponert | iespaidots |
| J927085 | exzellent | B2 | utmerket | izcils |
| J556452 | zuliebe | B2 | for ... skyld | kāda labad |
| J567395 | die Munition | B2 | ammunisjon | munīcija |
| J578051 | der Kurier | B2 | kurer | kurjers |
| J354265 | aufsetzen | B2 | ta på | uzlikt |
| J842558 | die Fee | B2 | fe | feja |
| J141644 | hinsehen | B2 | se etter | paskatīties |
| J524895 | der Bock | B2 | bukk | āzis |
| J178171 | das Schwert | B2 | sverd | zobens |
| J340395 | verdorben | B2 | bedervet | sabojāts |
| J758531 | riskant | B2 | risikabel | riskants |
| J414315 | der Pool | B2 | basseng | baseins |
| J634784 | wimmern | B2 | klynke | vaidēt |
| J686752 | das Ross | B2 | ganger | zirgs |
| J364326 | beschneiden | B2 | beskjære | apgriezt |
| J769360 | zehn | B2 | ti | desmit |
| J664454 | fies | B2 | slem | nejauks |
| J473697 | der Kommunist | B2 | kommunist | komunists |
| J306809 | das Biest | B2 | beist • zvērs | zvērs |
| J176525 | der Geier | B2 | gribb | grifs |
| J889039 | wiehern | B2 | knegge | zviegt |
| J342633 | rammen | B2 | ramme | ietriekties |
| J706232 | hierbei | B2 | herved | pie tam |
| J911617 | verschaffen | B2 | skaffe • sagādāt | sagādāt |
| J368434 | definieren | B2 | definere | definēt |
| J675910 | pervers | B2 | pervers | perverss |
| J342427 | der Herzinfarkt | B2 | hjerteinfarkt | infarkts |
| J781786 | die Ranch | B2 | ranch | rančo |
| J549939 | katholisch | B2 | katolsk | katolisks |
| J293191 | der Master | B2 | mastergrad | maģistra grāds |
| J693741 | die Wende | B2 | vending | pagrieziens |
| J978176 | stundenlang | B2 | i timevis | stundām ilgi |
| J530964 | stellvertretend | B2 | fungerende | vietnieka |
| J437438 | kontaktieren | B2 | kontakte | sazināties |
| J671066 | derzeit | B2 | for tiden | pašlaik |
| J133054 | der Krieger | B2 | kriger | karotājs |
| J341261 | dreckig | B2 | skitten | netīrs |
| J901502 | pinkeln | B2 | tisse | čurāt |
| J591066 | das Pony | B2 | ponni | ponijs |
| J965355 | dastehen | B2 | stå der • stāvēt | stāvēt |
| J701877 | das Anwesen | B2 | eiendom | muiža |
| J686090 | klappern | B2 | klapre | klabēt |
| J841909 | krass | B2 | heftig | krass |
| J714375 | mitfahren | B2 | sitte på | braukt līdzi |
| J323547 | schnallen | B2 | fatte | saprast (sarunvalodā) |
| J558214 | auftreiben | B2 | oppdrive | sadabūt |
| J930134 | der Knabe | B2 | gutt | zēns |
| J125781 | anstatt | B2 | i stället för | tā vietā |
| J989429 | futtern | B2 | spise | ēst (sarunvalodā) |
| J465366 | der Informant | B2 | informant | informators |
| J148855 | die Pest | B2 | pest | mēris |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J858684 | die Statue | B2 | statue | statuja |
| J697338 | weglaufen | B2 | løpe bort | aizbēgt |
| J532366 | christlich | B2 | kristen | kristīgs |
| J347554 | anonym | B2 | anonym | anonīms |
| J939589 | anheuern | B2 | hyre | nolīgt |
| J885346 | die Ressource | B2 | ressurs | resurss |
| J712019 | simpel | B2 | enkel | vienkāršs |
| J796341 | verfehlen | B2 | bomme | netrāpīt |
| J250457 | involvieren | B2 | involvere | iesaistīt |
| J372490 | der Mandant | B2 | klient | klients (advokāta) |
| J430181 | die Funktion | B2 | funksjon | funkcija |
| J245362 | die Kompanie | B2 | kompani | rota |
| J323022 | die Heirat | B2 | giftermål | laulības |
| J973273 | aufwachsen | B2 | vokse opp | uzaugt |
| J161867 | aufbauen | B2 | bygge opp | uzbūvēt |
| J726371 | die Formel | B2 | formel | formula |
| J280609 | die Predigt | B2 | preken | sprediķis |
| J649330 | herrje | B2 | du store | ak vai |
| J667003 | das Autogramm | B2 | autograf | autogrāfs |
| J118248 | der Knast | B2 | fengsel | cietums |
| J939516 | nervig | B2 | irriterende | kaitinošs |
| J674231 | ernennen | B2 | utnevne | iecelt |
| J374243 | verschonen | B2 | skåne | saudzēt |
| J894381 | ahnen | B2 | ane | nojaust |
| J175283 | anderthalb | B2 | halvannen | pusotra |
| J852359 | erstmal | B2 | først | vispirms |
| J118244 | West | B2 | vest | rietumi |
| J804894 | ihretwegen | B2 | for hennes skyld | viņas dēļ |
| J528754 | der Pudel | B2 | puddel | pūdelis |
| J293135 | der Wahnsinn | B2 | galskap | neprāts |
| J202123 | wundervoll | B2 | vidunderlig | brīnišķīgs |
| J278597 | nirgendwohin | B2 | ingensteds | nekur |
| J286290 | liebevoll | B2 | kjærlig | mīlošs |
| J490528 | der Trip | B2 | tur | brauciens |
| J584487 | ungern | B2 | nødig | negribīgi |
| J882018 | der Albtraum | B2 | mareritt | murgs |
| J527411 | immerhin | B2 | i det minste | tomēr |
| J394762 | der Zwang | B2 | tvang | piespiešana |
| J894688 | die Invasion | B2 | invasjon | iebrukums |
| J296647 | der Araber | B2 | araber | arābs |
| J731738 | der Kommandant | B2 | kommandant | komandieris |
| J182790 | nachkommen | B2 | komme etter | nākt pakaļ |
| J602716 | chinesisch | B2 | kinesisk | ķīniešu |
| J497257 | soweit | B2 | så vidt | ciktāl |
| J707591 | wund | B2 | sår | ievainots |
| J287435 | ausnutzen | B2 | utnytte | izmantot |
| J578207 | das Finale | B2 | finale | fināls |
| J173194 | wovor | B2 | hva ... for | no kā |
| J524792 | das Zeug | B2 | greier | lietas |
| J404556 | das Experiment | B2 | eksperiment | eksperiments |
| J933804 | das Experiment | B2 | eksperiment • eksperiments | eksperiments |
| J697164 | die Autopsie | B2 | obduksjon | autopsija |
| J696127 | rauskriegen | B2 | vrak | izdibināt |
| J416628 | hilfreich | B2 | hjelpsom | noderīgs |
| J985368 | die Ehrlichkeit | B2 | ærlighet | godīgums |
| J628756 | reinlegen | B2 | lure | piemānīt |
| J644401 | die Formel | B2 | formel • formula | formula |
| J415340 | die Dankbarkeit | B2 | takknemlighet | pateicība |
