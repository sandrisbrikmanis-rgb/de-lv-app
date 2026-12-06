# UZDEVUMS: portugāļu (PT) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/pt.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — PORTUGĀĻU (PT).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Eiropas portugāļu norma (Portugāle, ne Brazīlija); mazais burts; lietvārds bez artikla; darbības vārds — nenoteiksme. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J999611 | das Apartment | A1 | apartamento | apartaments |
| J814119 | später | A1 | mais tarde | vēlāk |
| J947374 | die Entschuldigung | A1 | desculpa | atvainošanās |
| J340571 | die Wohnung | A1 | apartamento | dzīvoklis |
| J345291 | ausmachen | A1 | apagar | izslēgt |
| J812664 | kriegen | A1 | receber | dabūt |
| J684995 | der Ehemann | A1 | marido | vīrs |
| J329234 | der Test | A1 | teste | tests |
| J185790 | die Praxis | A1 | consultório | ārsta prakse |
| J360116 | der Vermieter | A1 | senhorio | izīrētājs |
| J192218 | möchten | A1 | querer | vēlēties |
| J846343 | der Finne | A1 | finlandês | soms |
| J129608 | die Durchsage | A1 | aviso pelo altifalante | paziņojums pa skaļruni |
| J813382 | der Hausmann | A1 | dono de casa | mājsaimnieks |
| J750941 | duschen | A1 | tomar duche | iet dušā |
| J784071 | wohin | A1 | adónde | uz kurieni |
| J281722 | die Ehefrau | A1 | esposa | sieva |
| J249323 | wohnen | A1 | morar | dzīvot |
| J936354 | das Frühjahr | A1 | primavera | pavasaris |
| J396017 | der Geburtsort | A1 | local de nascimento | dzimšanas vieta |
| J421638 | die Aussage | A1 | declaração | apgalvojums |
| J430129 | die Hausaufgabe | A1 | trabalho de casa | mājasdarbs |
| J671977 | plus | A1 | mais | plus |
| J539639 | möchten | A1 | marido | vēlēties |
| J637339 | die Ansage | A1 | anúncio | paziņojums |
| J647300 | ausmachen | A1 | desligar | izslēgt |
| J554552 | buchstabieren | A1 | soletrar | nosaukt pa burtiem |
| J973058 | circa | A1 | cerca de | apmēram |
| J878513 | wunderbar | A1 | maravilhoso | brīnišķīgs |
| J318602 | aussehen | A1 | parecer | izskatīties |
| J374208 | der/die Erwachsene | A1 | adulto | pieaugušais |
| J349681 | die Auskunft | A1 | informação | uzziņa |
| J254207 | woher | A1 | de onde | no kurienes |
| J779799 | danke | A1 | obrigado | paldies |
| J922220 | der Ausgang | A1 | saída | izeja |
| J814307 | Finnland | A1 | Finlândia | Somija |
| J668339 | die Disco | A1 | discoteca | diskotēka |
| J639043 | der Ausflug | A1 | excursão | ekskursija |
| J499921 | die Finnin | A1 | finlandesa | soma |
| J372560 | das Geburtsjahr | A1 | ano de nascimento | dzimšanas gads |
| J307834 | das Praktikum | A1 | estágio | prakse |
| J873581 | das Einzelzimmer | A1 | quarto individual | vienvietīgs numurs |
| J626813 | der Ausländer | A1 | estrangeiro | ārzemnieks |
| J215592 | mitkommen | A1 | vir junto | nākt līdzi |
| J229295 | die Oma | A1 | avó | vecmāmiņa |
| J984792 | der Familienname | A1 | apelido | uzvārds |
| J769896 | das Studium | A1 | estudos | studijas |
| J569412 | das Hobby | A1 | passatempo | hobijs |
| J523229 | mitbringen | A1 | trazer | atnest līdzi |
| J437253 | der Türke | A1 | turco | turks |
| J309642 | Deutschland | A1 | Alemanha | Vācija |
| J541806 | die Papiere | A1 | documentos | dokumenti |
| J615658 | Mexiko | A1 | México | Meksika |
| J169065 | der Arbeitsplatz | A1 | local de trabalho | darbavieta |
| J655419 | wir | A1 | nós | mēs |
| J713964 | das Ausland | A1 | estrangeiro | ārzemes |
| J760175 | das Fahrrad | A1 | bicicleta | velosipēds |
| J550973 | einkaufen | A1 | finlandês | iepirkties |
| J897656 | einkaufen | A1 | fazer compras | iepirkties |
| J239682 | wohin | A1 | para onde | uz kurieni |
| J254679 | das Baby | A1 | bebé | zīdainis |
| J357720 | der/die Deutsche | A1 | alemão | vācietis |
| J373961 | der Verkäufer | A1 | vendedor | pārdevējs |
| J439500 | ankreuzen | A1 | assinalar com uma cruz | atzīmēt ar krustiņu |
| J352392 | der Mexikaner | A1 | mexicano | meksikānis |
| J215458 | die Freizeit | A1 | tempo livre | brīvais laiks |
| J437741 | hallo | A1 | olá | sveiki |
| J450919 | man | A1 | se | (vispārīgs teikuma priekšmets) |
| J259258 | der Opa | A1 | avô | vectētiņš |
| J256385 | das Wort | A1 | palavra | vārds |
| J767224 | die Zeitung | A1 | jornal | avīze |
| J105071 | zahlen | A1 | pagar | maksāt |
| J513776 | daneben | A1 | ao lado | blakus |
| J205516 | das Doppelzimmer | A1 | quarto duplo | divvietīgs numurs |
| J861091 | geschlossen | A1 | fechado | slēgts |
| J768945 | überweisen | A1 | transferir | pārskaitīt |
| J920270 | ausfüllen | A1 | preencher | aizpildīt |
| J818809 | tschüss | A1 | adeus | atā |
| J816175 | abfliegen | A1 | descolar | izlidot |
| J777820 | die Fahrkarte | A1 | bilhete | braukšanas biļete |
| J411810 | geöffnet | A1 | aberto | atvērts |
| J982790 | die Woche | A1 | semana | nedēļa |
| J504782 | minus | A1 | menos | mīnus |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J134669 | donnerstags | A2 | às quintas-feiras | ceturtdienās |
| J773930 | raus | A2 | fora | ārā |
| J252979 | diskutieren | A2 | discutir | diskutēt |
| J116234 | das Stockwerk | A2 | salsicha | stāvs |
| J756398 | vorn | A2 | à frente | priekšā |
| J344083 | beenden | A2 | terminar | pabeigt |
| J918512 | romantisch | A2 | romântico | romantisks |
| J577591 | das Stockwerk | A2 | andar | stāvs |
| J597270 | chatten | A2 | conversar online | čatot |
| J683240 | die Baustelle | A2 | obras | būvlaukums |
| J443878 | die Ahnung | A2 | pressentimento | nojauta |
| J901290 | die Zahl | A2 | número | skaitlis |
| J281834 | der Workshop | A2 | oficina | darbnīca |
| J584328 | der Luxemburger | A2 | luxemburguês | luksemburgietis |
| J181759 | komisch | A2 | estranho | dīvains |
| J779657 | schweizerisch | A2 | suíço | šveiciešu |
| J889586 | das Produkt | A2 | técnico | produkts |
| J588382 | das Team | A2 | equipa | komanda |
| J844053 | der/das Link | A2 | ligação | saite |
| J304887 | auspacken | A2 | desembrulhar | izsaiņot |
| J124212 | der Wunsch | A2 | desejo | vēlēšanās |
| J558229 | der Star | A2 | estrela | zvaigzne |
| J654203 | sportlich | A2 | desportivo | sportisks |
| J267708 | das Taschengeld | A2 | semanada | kabatas nauda |
| J569573 | der Umzug | A2 | mudança | pārcelšanās |
| J770430 | freitags | A2 | às sextas-feiras | piektdienās |
| J367468 | sympathisch | A2 | simpático | simpātisks |
| J518172 | der Polizist | A2 | polícia | policists |
| J509695 | der Tipp | A2 | dica | padoms |
| J346607 | der Ehepartner | A2 | cônjuge | laulātais draugs |
| J454766 | wünschen | A2 | desejar | vēlēt |
| J665751 | der Winter | A2 | inverno | ziema |
| J682930 | montags | A2 | às segundas-feiras | pirmdienās |
| J799600 | die Zeitschrift | A2 | revista | žurnāls |
| J293591 | die Nudel | A2 | massa | nūdele |
| J672194 | der Stadtplan | A2 | mapa da cidade | pilsētas plāns |
| J835342 | aufregend | A2 | emocionante | aizraujošs |
| J209453 | viermal | A2 | quatro vezes | četras reizes |
| J533327 | basteln | A2 | fazer trabalhos manuais | meistarot |
| J860157 | blöd | A2 | estúpido | stulbs |
| J571256 | das Festival | A2 | festival | festivāls |
| J958354 | das Rezept | A2 | receita | recepte |
| J659333 | der Supermarkt | A2 | supermercado | lielveikals |
| J271056 | der Zettel | A2 | papelinho | zīmīte |
| J121184 | die Wolke | A2 | nuvem | mākonis |
| J615121 | super | A2 | ótimo | lielisks |
| J322762 | als | A2 | como | kā |
| J245315 | preiswert | A2 | barato | izdevīgs |
| J879975 | fotografieren | A2 | fotografar | fotografēt |
| J974151 | die Suppe | A2 | sopa | zupa |
| J217718 | nächste | A2 | próximo | nākamais |
| J307877 | das Zentrum | A2 | centro | centrs |
| J301632 | stressig | A2 | stressante | saspringts |
| J259352 | der Club | A2 | clube | klubs |
| J264133 | der Krankenpfleger | A2 | enfermeiro | medbrālis |
| J918643 | die Geldbörse | A2 | porta-moedas | maks |
| J101237 | hoffentlich | A2 | oxalá | cerams |
| J462928 | die Grippe | A2 | gripe | gripa |
| J958366 | das Konzert | A2 | concerto | koncerts |
| J680391 | wenigstens | A2 | pelo menos | vismaz |
| J127544 | vorher | A2 | antes | iepriekš |
| J547197 | das Produkt | A2 | produto | produkts |
| J698780 | der Österreicher | A2 | austríaco | austrietis |
| J923545 | der Angestellter | A2 | empregado | darbinieks |
| J197932 | wirklich | A2 | realmente | tiešām |
| J208039 | der Techniker | A2 | técnico | tehniķis |
| J643038 | die Ampel | A2 | semáforo | luksofors |
| J358734 | der Hamburger | A2 | hambúrguer | hamburgers |
| J663981 | außer | A2 | exceto | izņemot |
| J719879 | Europa | A2 | Europa | Eiropa |
| J409508 | renovieren | A2 | renovar | remontēt |
| J288407 | das Tablet | A2 | tablet | planšetdators |
| J535981 | planen | A2 | planear | plānot |
| J156914 | das Zelt | A2 | tenda | telts |
| J770731 | leidtun | A2 | lamentar | būt žēl |
| J186644 | buchen | A2 | reservar | rezervēt |
| J107226 | surfen | A2 | navegar | sērfot |
| J600639 | der Babysitter | A2 | ama | aukle |
| J440023 | die Kenntnisse | A2 | conhecimentos | zināšanas |
| J623302 | mittwochs | A2 | às quartas-feiras | trešdienās |
| J474011 | das Radio | A2 | rádio | radio |
| J110865 | die Reinigung | A2 | lavandaria | ķīmiskā tīrītava |
| J721756 | der/das Blog | A2 | blogue | blogs |
| J470269 | der Auszubildender | A2 | aprendiz | māceklis |
| J263398 | ausgehen | A2 | sair | iziet (izklaidēties) |
| J510527 | der/das Laptop | A2 | portátil | klēpjdators |
| J261163 | der Handwerker | A2 | artesão | amatnieks |
| J770607 | die Verspätung | A2 | atraso | kavēšanās |
| J557342 | online | A2 | online | tiešsaistē |
| J372180 | der Rundgang | A2 | volta | apskates gājiens |
| J930150 | der/das Laptop | A2 | portátil • klēpjdators | klēpjdators |
| J985902 | der Arbeitstag | A2 | dia de trabalho | darbdiena |
| J622534 | der Krimi | A2 | policial | detektīvfilma |
| J920771 | die Fundsachen | A2 | perdidos e achados | atrastās mantas |
| J221691 | der Name | A2 | nome | vārds (personas) |
| J589411 | die Wurst | A2 | salsicha | desa |
| J683104 | fantastisch | A2 | fantástico | fantastisks |
| J361212 | witzig | A2 | engraçado | asprātīgs |
| J596116 | Österreich | A2 | Áustria | Austrija |
| J450694 | der Zahn | A2 | dente | zobs |
| J641780 | kontrollieren | A2 | controlar | pārbaudīt |
| J818441 | der Sportplatz | A2 | campo de jogos | sporta laukums |
| J715059 | der Mechaniker | A2 | mecânico | mehāniķis |
| J312603 | ausgeben | A2 | gastar | tērēt |
| J476449 | zeigen | A2 | mostrar | rādīt |
| J696304 | die Gabel | A2 | garfo | dakša |
| J281337 | die Süßigkeiten | A2 | doces | saldumi |
| J202138 | der Schweizer | A2 | suíço | šveicietis |
| J240568 | das Quiz | A2 | concurso | viktorīna |
| J209876 | dienstags | A2 | los martes | otrdienās |
| J135558 | die Ahnung | A2 | rádio | nojauta |
| J546374 | der Fotoapparat | A2 | máquina fotográfica | fotoaparāts |
| J695257 | dienstags | A2 | às terças-feiras | otrdienās |
| J638652 | luxemburgisch | A2 | luxemburguês | luksemburgiešu |
| J638249 | ausruhen | A2 | descansar | atpūsties |
| J163274 | die Ermäßigung | A2 | desconto | atlaide |
| J549392 | Luxemburg | A2 | Luxemburgo | Luksemburga |
| J717680 | das Schlafzimmer | A2 | quarto | guļamistaba |
| J496644 | der Fahrplan | A2 | horário | kustības saraksts |
| J802211 | beantworten | A2 | responder | atbildēt |
| J609379 | die Ausbildung | A2 | formação | izglītība |
| J940288 | das Poster | A2 | póster | plakāts |
| J612349 | das Wohnzimmer | A2 | sala de estar | dzīvojamā istaba |
| J749439 | der Witz | A2 | piada | joks |
| J302469 | der Motorroller | A2 | scooter | motorollers |
| J467138 | typisch | A2 | típico | tipisks |
| J834024 | schweizerisch | A2 | suíço • šveiciešu | šveiciešu |
| J917451 | nebenan | A2 | ao lado | blakus |
| J519327 | österreichisch | A2 | austríaco | austriešu |
| J762030 | das Projekt | A2 | projeto | projekts |
| J568444 | samstags | A2 | aos sábados | sestdienās |
| J343253 | sonntags | A2 | aos domingos | svētdienās |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J637488 | der Krankenwagen | B1 | ambulância | ātrā palīdzība |
| J322456 | spüren | B1 | sentir | sajust |
| J682185 | der Ausdruck | B1 | expressão | izteiciens |
| J618564 | der Kopierer | B1 | fotocopiadora | kopētājs |
| J449440 | der Elefant | B1 | elefante | zilonis |
| J878654 | ausfallen | B1 | ser cancelado | nenotikt |
| J348076 | gleichfalls | B1 | igualmente | tāpat arī jums |
| J134881 | geschieden | B1 | divorciado | šķīries |
| J241366 | die Therapie | B1 | terapia | terapija |
| J958043 | worüber | B1 | sobre o quê | par ko |
| J713802 | hupen | B1 | buzinar | taurēt |
| J165671 | das Dessert | B1 | sobremesa | deserts |
| J229636 | der Steward | B1 | comissário de bordo | stjuarts |
| J908807 | tanken | B1 | abastecer | uzpildīt degvielu |
| J167190 | das Zertifikat | B1 | certificado | sertifikāts |
| J337286 | der Laster | B1 | camião | kravas automašīna |
| J174155 | das Müsli | B1 | muesli | musli |
| J148465 | der/die Studierende | B1 | estudiante | students |
| J742260 | interkulturell | B1 | intercultural | starpkultūru |
| J581993 | vermissen | B1 | ter saudades de | ilgoties |
| J423143 | die Methode | B1 | método | metode |
| J774926 | inklusive | B1 | incluído | ieskaitot |
| J565114 | kaputtmachen | B1 | partir | salauzt |
| J796746 | das Smartphone | B1 | smartphone | viedtālrunis |
| J807574 | die Wirkung | B1 | efeito | iedarbība |
| J269602 | hochladen | B1 | carregar | augšupielādēt |
| J915284 | die Grafik | B1 | gráfico | grafika |
| J124021 | finanziell | B1 | financeiro | finansiāls |
| J391140 | der Transport | B1 | transporte | transports |
| J330510 | der Hausmeister | B1 | porteiro | apsaimniekotājs |
| J367531 | wahnsinnig | B1 | louco | traks |
| J325044 | das Buffet | B1 | bufete | bufete |
| J243432 | die Übernachtung | B1 | dormida | nakšņošana |
| J268353 | worum | B1 | de que | par ko |
| J171298 | das Abo | B1 | assinatura | abonements |
| J456291 | das Wörterbuch | B1 | dicionário | vārdnīca |
| J302920 | korrigieren | B1 | corrigir | labot |
| J545914 | der Kloß | B1 | almôndega | klimpa |
| J512328 | der Wissenschaftler | B1 | cientista | zinātnieks |
| J654576 | zurechtkommen | B1 | arranjar-se | tikt galā |
| J246693 | zukünftig | B1 | futuro | nākotnes |
| J731362 | die Überzeugung | B1 | convicção | pārliecība |
| J108839 | virtuell | B1 | virtual | virtuāls |
| J373046 | spätestens | B1 | o mais tardar | vēlākais |
| J719087 | wohl | B1 | provavelmente | laikam |
| J904033 | die Annonce | B1 | anúncio | sludinājums |
| J707918 | der Knödel | B1 | almôndega | klimpa |
| J605542 | die Unterlagen | B1 | documentos | dokumenti |
| J916190 | das Mobiltelefon | B1 | telemóvel | mobilais tālrunis |
| J909095 | vergnügt | B1 | alegre | jautrs |
| J469341 | das Verkehrszeichen | B1 | sinal de trânsito | ceļa zīme |
| J856654 | beruflich | B1 | profissional | profesionāls |
| J677194 | umso | B1 | tanto mais | jo |
| J240290 | strafbar | B1 | punível | sodāms |
| J921854 | der Swimmingpool | B1 | piscina | peldbaseins |
| J815011 | die Reportage | B1 | reportagem | reportāža |
| J538905 | vorne | B1 | à frente | priekšā |
| J562649 | runterwerfen | B1 | atirar para baixo | nomest lejā |
| J880430 | vormittags | B1 | de manhã | priekšpusdienā |
| J946185 | die Integration | B1 | integração | integrācija |
| J310264 | das Golfspiel | B1 | partida de golfe | golfa spēle |
| J963792 | das Zeichen | B1 | sinal | zīme |
| J406086 | der Gehsteig | B1 | passeio | ietve |
| J748631 | die Mahnung | B1 | aviso de pagamento | atgādinājums (par parādu) |
| J397804 | die Theorie | B1 | teoria | teorija |
| J841629 | der Hersteller | B1 | fabricante | ražotājs |
| J824466 | die Recherche | B1 | pesquisa | izpēte |
| J772851 | begrenzt | B1 | limitado | ierobežots |
| J111602 | der Mieter | B1 | inquilino | īrnieks |
| J803609 | die Fußgängerzone | B1 | zona pedonal | gājēju zona |
| J833354 | die Bestätigung | B1 | confirmação | apstiprinājums |
| J308571 | live | B1 | em direto | tiešraidē |
| J198164 | gewöhnt | B1 | habituado | pieradis |
| J242169 | Wunder | B1 | milagre | brīnums |
| J221414 | das Steak | B1 | bife | steiks |
| J917174 | der Nationalfeiertag | B1 | feriado nacional | valsts svētki |
| J106029 | der Ingenieur | B1 | engenheiro | inženieris |
| J553047 | der Anbieter | B1 | fornecedor | pakalpojumu sniedzējs |
| J505916 | zusätzlich | B1 | adicional | papildu |
| J128066 | feucht | B1 | húmido | mitrs |
| J113904 | zuständig | B1 | responsável | atbildīgs |
| J832123 | der Zeitpunkt | B1 | momento • brīdis | brīdis |
| J652640 | der Architekt | B1 | arquiteto | arhitekts |
| J953245 | die Terrasse | B1 | terraço | terase |
| J468272 | verschmutzen | B1 | poluir | piesārņot |
| J908647 | soviel | B1 | tanto quanto | cik |
| J104960 | die Rückmeldung | B1 | feedback | atgriezeniskā saite |
| J452908 | die Technologie | B1 | tecnologia | tehnoloģija |
| J670539 | der Azubi | B1 | aprendiz | māceklis |
| J834928 | das Tram | B1 | elétrico | tramvajs |
| J551198 | die Entlassung | B1 | despedimento | atlaišana |
| J891503 | das Girokonto | B1 | conta à ordem | norēķinu konts |
| J245677 | die Bedienungsanleitung | B1 | manual de instruções | lietošanas instrukcija |
| J741782 | der Profisportler | B1 | desportista profissional | profesionāls sportists |
| J866797 | der Moderator | B1 | apresentador | vadītājs (raidījuma) |
| J795373 | hinterher | B1 | depois | pēc tam |
| J424012 | ukrainisch | B1 | ucraniano | ukraiņu |
| J597264 | der Bundestag | B1 | Bundestag | Bundestāgs |
| J481829 | die Anwältin | B1 | advogada | advokāte |
| J209151 | einschließlich | B1 | incluindo | ieskaitot |
| J770426 | das Sandwich | B1 | sanduíche | sviestmaize |
| J436288 | der Spot | B1 | anúncio | reklāmas klips |
| J113106 | betrunken | B1 | bêbado | piedzēries |
| J181318 | cool | B1 | fixe | forši |
| J151960 | die Planung | B1 | planeamento | plānošana |
| J561685 | der Intensivkurs | B1 | curso intensivo | intensīvais kurss |
| J620911 | die Überraschung | B1 | surpresa | pārsteigums |
| J599145 | sodass | B1 | de modo que | tā ka |
| J697442 | wiederholt | B1 | repetidamente | atkārtoti |
| J611381 | das Suchtmittel | B1 | substância aditiva | atkarību izraisoša viela |
| J881693 | das Hühnchen | B1 | frango | cālis |
| J372910 | selber | B1 | próprio | pats |
| J273718 | die Überstunde | B1 | hora extraordinária | virsstunda |
| J751678 | die Rufnummer | B1 | número de telefone | tālruņa numurs |
| J669629 | rauf | B1 | para cima | augšā |
| J551161 | konsumieren | B1 | consumir | patērēt |
| J356192 | vormittags | B1 | por la mañana | priekšpusdienā |
| J955409 | die Fitness | B1 | fitness | fitness |
| J926936 | der Unternehmer | B1 | empresário | uzņēmējs |
| J915435 | die Mülltonne | B1 | contentor do lixo | atkritumu konteiners |
| J653283 | die Wiederholung | B1 | repetição | atkārtojums |
| J527616 | die Teilzeit | B1 | tempo parcial | nepilna slodze |
| J891222 | abwärts | B1 | para baixo | lejup |
| J705231 | die Forderung | B1 | exigência | prasība |
| J744805 | der Beleg | B1 | recibo | čeks |
| J786122 | die Kindertagesstätte | B1 | regional | bērnudārzs |
| J946880 | sämtliche | B1 | todos | visi |
| J159286 | die Versichertenkarte | B1 | cartão de seguro de saúde | apdrošināšanas karte |
| J695904 | jeweils | B1 | cada vez | katrreiz |
| J766844 | der Ukrainer | B1 | ucraniano | ukrainis |
| J831570 | das Souvenir | B1 | lembrança | suvenīrs |
| J885701 | beantragen | B1 | requerer | pieprasīt |
| J895227 | anhaben | B1 | vestir | būt mugurā |
| J470113 | zumindest | B1 | pelo menos | vismaz |
| J216131 | das Mineralwasser | B1 | água mineral | minerālūdens |
| J412904 | spazieren | B1 | passear | pastaigāties |
| J937838 | der/das Plastik | B1 | plástico | plastmasa |
| J185340 | schminken | B1 | maquilhar-se | grimēties |
| J946990 | zentral | B1 | central | centrāls |
| J363764 | zuschauen | B1 | assistir | skatīties |
| J450123 | okay | B1 | está bem | labi |
| J593236 | vorhaben | B1 | tencionar | plānot |
| J195309 | die Schulden | B1 | dívidas | parādi |
| J524404 | passiv | B1 | passivo | pasīvs |
| J483545 | twittern | B1 | tuitar | tvītot |
| J181054 | die Akademie | B1 | academia | akadēmija |
| J702101 | der Radfahrer | B1 | ciclista | velosipēdists |
| J939447 | die Wanderung | B1 | caminhada | pārgājiens |
| J650435 | die Türkei | B1 | Turquia | Turcija |
| J658315 | ausländisch | B1 | estrangeiro | ārzemju |
| J908094 | die Kommunikation | B1 | comunicação | saziņa |
| J532037 | der Ketschup | B1 | ketchup | kečups |
| J882514 | die Aushilfe | B1 | trabalhador temporário | palīgstrādnieks |
| J739055 | Ukraine | B1 | Ucrânia | Ukraina |
| J550780 | Daten | B1 | dados | dati |
| J405693 | die Struktur | B1 | estrutura | struktūra |
| J306028 | fair | B1 | justo | godīgs |
| J689355 | der Wohnsitz | B1 | domicílio | dzīvesvieta (deklarētā) |
| J796836 | die Unterstützung | B1 | apoio | atbalsts |
| J529373 | die Zahnbürste | B1 | escova de dentes | zobu birste |
| J580458 | entsorgen | B1 | eliminar | utilizēt |
| J889491 | der Umweltschutz | B1 | proteção do ambiente | vides aizsardzība |
| J511138 | anzeigen | B1 | denunciar | ziņot (policijai) |
| J638069 | die Halbpension | B1 | meia pensão | pusiepansija |
| J427345 | erkältet | B1 | constipado | saaukstējies |
| J353371 | die Nachhilfe | B1 | explicações | privātstundas |
| J435168 | hinweisen | B1 | indicar | norādīt |
| J911249 | anerkennen | B1 | reconhecer | atzīt |
| J905038 | der Song | B1 | canção | dziesma |
| J152656 | speziell | B1 | especial | īpašs |
| J301442 | die Müllabfuhr | B1 | recolha do lixo | atkritumu izvešana |
| J454991 | die Vermittlung | B1 | mediação | starpniecība |
| J553691 | die Zahlung | B1 | pagamento | maksājums |
| J906103 | normalerweise | B1 | normalmente | parasti |
| J487680 | voraussichtlich | B1 | previsivelmente | paredzams |
| J610804 | aufwachen | B1 | acordar | pamosties |
| J977563 | der Minister | B1 | ministro | ministrs |
| J175727 | die Qualifikation | B1 | qualificação | kvalifikācija |
| J251500 | zusagen | B1 | aceitar | piekrist |
| J698963 | bloggen | B1 | escrever num blogue | rakstīt blogu |
| J932113 | befriedigend | B1 | satisfatório | apmierinošs |
| J965427 | der Rabatt | B1 | desconto | atlaide |
| J637625 | das Tennis | B1 | ténis | teniss |
| J643012 | ankündigen | B1 | anunciar • paziņot | paziņot |
| J113997 | die Zustimmung | B1 | consentimento | piekrišana |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J628859 | der/die Kranke | B1 | doente | slimnieks |
| J157848 | die Zutaten | B1 | ingredientes | sastāvdaļas |
| J763796 | der Manager | B1 | gestor | menedžeris |
| J578146 | die Fachfrau | B1 | especialista | speciāliste |
| J270874 | zugehen | B1 | acontecer | notikt |
| J390785 | der Alltag | B1 | quotidiano | ikdiena |
| J100718 | traditionell | B1 | tradicional | tradicionāls |
| J331552 | die Mobilität | B1 | mobilidade | mobilitāte |
| J759649 | abbiegen | B1 | virar | nogriezties |
| J817382 | der Pfleger | B1 | cuidador | kopējs |
| J699080 | der Bundeskanzler | B1 | chanceler federal | federālais kanclers |
| J297806 | die Couch | B1 | sofá | dīvāns |
| J851937 | der Antwortbogen | B1 | folha de respostas | atbilžu lapa |
| J109738 | irgendwann | B1 | um dia | kādreiz |
| J604148 | der Zeitpunkt | B1 | momento | brīdis |
| J634548 | der Abfalleimer | B1 | caixote do lixo | atkritumu tvertne |
| J852243 | unterschiedlich | B1 | diferente | atšķirīgs |
| J654134 | die Steckdose | B1 | tomada | kontaktligzda |
| J577208 | überprüfen | B1 | verificar | pārbaudīt |
| J326570 | dekorieren | B1 | decorar | dekorēt |
| J833723 | mittags | B1 | ao meio-dia | pusdienlaikā |
| J515052 | der Kunststoff | B1 | plástico | plastmasa |
| J710438 | die Wissenschaft | B1 | ciência | zinātne |
| J893000 | garantieren | B1 | garantir | garantēt |
| J359190 | der Übersetzer | B1 | tradutor | tulkotājs |
| J721948 | die Kindertagesstätte | B1 | creche | bērnudārzs |
| J390847 | die Übersetzung | B1 | tradução | tulkojums |
| J504299 | die Metropole | B1 | metrópole | metropole |
| J409897 | die Milliarde | B1 | contar | miljards |
| J396518 | konservativ | B1 | conservador | konservatīvs |
| J625910 | ausschließlich | B1 | exclusivamente | tikai |
| J565914 | die Klassenarbeit | B1 | teste | kontroldarbs |
| J625670 | pauschal | B1 | global | kopumā |
| J800011 | tagsüber | B1 | durante o dia | dienā |
| J231711 | ausdrucken | B1 | imprimir | izdrukāt |
| J928902 | die Umfrage | B1 | inquérito | aptauja |
| J872485 | die Verabredung | B1 | encontro | tikšanās |
| J734660 | die Mathe | B1 | matemática | matemātika |
| J235665 | städtisch | B1 | municipal | pilsētas |
| J800541 | der Umtausch | B1 | troca | apmaiņa |
| J940917 | abonnieren | B1 | assinar | abonēt |
| J355590 | waagerecht | B1 | horizontal | horizontāls |
| J667997 | stilistisch | B1 | estilístico | stilistisks |
| J583498 | das Lexikon | B1 | enciclopédia | enciklopēdija |
| J349824 | zuständig | B1 | gestor | atbildīgs |
| J384865 | die Besprechung | B1 | reunião | apspriede |
| J816901 | nützen | B1 | servir | noderēt |
| J122024 | der Strafzettel | B1 | multa | soda kvīts |
| J400620 | die Berufsschule | B1 | escola profissional | arodskola |
| J653249 | die Unterhaltung | B1 | conversa | saruna |
| J816594 | die Fortsetzung | B1 | continuação | turpinājums |
| J488291 | die Distanz | B1 | distância | attālums |
| J117122 | reduzieren | B1 | reduzir | samazināt |
| J720512 | chic | B1 | elegante | elegants |
| J775961 | zugänglich | B1 | acessível | pieejams |
| J918882 | der Wohnort | B1 | local de residência | dzīvesvieta |
| J749856 | die Berufsschule | B1 | escuela de formación profesional | arodskola |
| J706922 | ausreichend | B1 | suficiente | pietiekams |
| J145760 | googeln | B1 | pesquisar no Google | meklēt Google |
| J650192 | der Zeuge | B1 | testemunha | liecinieks |
| J868034 | der Migrant | B1 | migrante | migrants |
| J935615 | der Killer | B1 | assassino | slepkava |
| J941654 | der Einbrecher | B1 | assaltante | kramplauzis |
| J354951 | die Tradition | B1 | tradição | tradīcija |
| J194886 | das Studio | B1 | estúdio | studija |
| J467469 | wahnsinnig | B1 | transporte | traks |
| J252038 | der/das Terminal | B1 | terminal | terminālis |
| J506565 | die Mittelschule | B1 | escola secundária | vidusskola |
| J371760 | türkisch | B1 | turco | turku |
| J383147 | der Snack | B1 | lanche | uzkoda |
| J394558 | die Milliarde | B1 | mil milhões | miljards |
| J724693 | der Bundespräsident | B1 | presidente federal | federālais prezidents |
| J636832 | der Pinguin | B1 | pinguim | pingvīns |
| J439350 | die Präsentation | B1 | apresentação | prezentācija |
| J126325 | voneinander | B1 | um do outro | vienam no otra |
| J745468 | operieren | B1 | operar | operēt |
| J499107 | die Zange | B1 | alicate | knaibles |
| J360222 | der Ukrainer | B1 | compreensão | ukrainis |
| J671112 | anschnallen | B1 | pôr o cinto | piesprādzēties |
| J311522 | der Kursleiter | B1 | formador | kursa vadītājs |
| J498762 | die Zeugin | B1 | testemunha | lieciniece |
| J315559 | die Vermietung | B1 | arrendamento | izīrēšana |
| J580895 | der Verbrecher | B1 | criminoso | noziedznieks |
| J936350 | abheben | B1 | levantar | izņemt (naudu) |
| J655608 | flexibel | B1 | flexível | elastīgs |
| J263215 | das Kennzeichen | B1 | matrícula | numura zīme |
| J636431 | das Taschentuch | B1 | lenço | kabatlakats |
| J972298 | betreuen | B1 | acompanhar | aprūpēt |
| J273116 | der Anrufbeantworter | B1 | atendedor de chamadas | automātiskais atbildētājs |
| J251193 | der Geldautomat | B1 | multibanco | bankomāts |
| J491137 | die Sauce | B1 | molho | mērce |
| J814541 | der Wirt | B1 | taberneiro | krodzinieks |
| J414121 | die Statistik | B1 | estatística | statistika |
| J384570 | die Begründung | B1 | fundamentação | pamatojums |
| J475338 | die Zeichnung | B1 | desenho | zīmējums |
| J236197 | das Waschmittel | B1 | detergente | mazgāšanas līdzeklis |
| J220559 | die Personalien | B1 | dados pessoais | personas dati |
| J128852 | Tierpark | B1 | jardim zoológico | zooloģiskais dārzs |
| J704327 | die Ausfahrt | B1 | saída | izbrauktuve |
| J739676 | verliebt | B1 | apaixonado | iemīlējies |
| J336636 | der Einfall | B1 | ideia | ideja |
| J985134 | das Cola | B1 | cola | kola |
| J551486 | staubsaugen | B1 | aspirar | sūkt putekļus |
| J194457 | die Förderung | B1 | apoio | atbalsts |
| J101651 | der Bikini | B1 | biquíni | bikini |
| J693232 | die Feuerwehr | B1 | bombeiros | ugunsdzēsēji |
| J967059 | die Überweisung | B1 | transferência bancária | pārskaitījums |
| J876485 | der Tagesablauf | B1 | rotina diária | dienas kārtība |
| J577568 | die Wirtschaft | B1 | economia | saimniecība |
| J232667 | taub | B1 | surdo | kurls |
| J863593 | der Protest | B1 | protesto | protests |
| J478428 | installieren | B1 | instalar | instalēt |
| J386595 | statistisch | B1 | estatístico • statistisks | statistisks |
| J404332 | der Metzger | B1 | talhante | miesnieks |
| J879860 | das Amt | B1 | repartição | iestāde |
| J129542 | das Modul | B1 | módulo | modulis |
| J347869 | die Trennung | B1 | separação | šķiršanās |
| J169288 | das Abonnement | B1 | assinatura | abonements |
| J677011 | ausrichten | B1 | transmitir | nodot (ziņu) |
| J501294 | die Gitarre | B1 | guitarra | ģitāra |
| J708531 | gucken | B1 | olhar | skatīties |
| J422916 | der Praktikant | B1 | estagiário | praktikants |
| J861862 | das Trinkgeld | B1 | gorjeta | dzeramnauda |
| J208383 | die Biologie | B1 | biologia | bioloģija |
| J584418 | schick | B1 | elegante | elegants |
| J508131 | der Alltag | B1 | vida cotidiana | ikdiena |
| J230391 | das Tram | B1 | tranvía | tramvajs |
| J837746 | die Forschung | B1 | investigação | pētniecība |
| J475634 | Medien | B1 | meios de comunicação | plašsaziņas līdzekļi |
| J759218 | das Haustier | B1 | animal de estimação | mājdzīvnieks |
| J520480 | Reform | B1 | reforma | reforma |
| J798204 | alternativ | B1 | alternativo | alternatīvs |
| J727063 | wirken | B1 | fazer efeito | iedarboties |
| J372112 | das Erlebnis | B1 | experiência | piedzīvojums |
| J185700 | Ostsee | B1 | mar Báltico | Baltijas jūra |
| J176855 | ernsthaft | B1 | sério | nopietns |
| J544505 | zahlreich | B1 | numeroso | daudzi |
| J616955 | der Verlierer | B1 | perdedor | zaudētājs |
| J809503 | theoretisch | B1 | teórico | teorētisks |
| J516231 | ausrichten | B1 | transmitir • nodot | nodot (ziņu) |
| J912170 | anschaffen | B1 | adquirir | iegādāties |
| J974865 | ankündigen | B1 | anunciar | paziņot |
| J775516 | cool | B1 | ferida | forši |
| J364873 | national | B1 | nacional | nacionāls |
| J330079 | der Bürgermeister | B1 | presidente da câmara | mērs |
| J751972 | die Kneipe | B1 | tasca | krogs |
| J376728 | das Golf | B1 | golfe | golfs |
| J718210 | rechtlich | B1 | jurídico | juridisks |
| J527170 | wütend | B1 | furioso | nikns |
| J802162 | ansprechen | B1 | abordar | uzrunāt |
| J484683 | der Fachmann | B1 | especialista | speciālists |
| J149690 | die City | B1 | centro da cidade | pilsētas centrs |
| J770814 | die Zeile | B1 | linha | rinda |
| J614522 | der Bundesrat | B1 | Bundesrat | Bundesrāts |
| J373280 | dauernd | B1 | constantemente | nepārtraukti |
| J701630 | zelten | B1 | acampar | dzīvot teltī |
| J376735 | der Sozialarbeiter | B1 | assistente social | sociālais darbinieks |
| J963042 | die Entscheidung | B1 | decisão | lēmums |
| J850533 | die Tastatur | B1 | teclado | tastatūra |
| J599673 | schminken | B1 | provavelmente | grimēties |
| J388367 | der Kontinent | B1 | continente | kontinents |
| J474377 | auseinander | B1 | assinatura | šķirti |
| J405312 | die Zweitsprache | B1 | segunda língua | otrā valoda |
| J661751 | realistisch | B1 | realista | reālistisks |
| J902099 | aufschreiben | B1 | anotar | pierakstīt |
| J174267 | die Infektion | B1 | infeção | infekcija |
| J452606 | der Migrant | B1 | estatística | migrants |
| J465226 | die Fortbildung | B1 | formação contínua | kvalifikācijas celšana |
| J424298 | die Betriebsrätin | B1 | membro da comissão de trabalhadores | uzņēmuma padomes locekle |
| J173266 | das Prost | B1 | saúde | prieka! |
| J115777 | vorhin | B1 | há pouco | nupat |
| J504680 | kopieren | B1 | copiar | kopēt |
| J608679 | das Mountainbike | B1 | bicicleta de montanha | kalnu velosipēds |
| J609367 | abwaschen | B1 | lavar a loiça | mazgāt traukus |
| J806490 | viertens | B1 | em quarto lugar | ceturtkārt |
| J972900 | die Erhöhung | B1 | aumento | paaugstinājums |
| J165844 | maximal | B1 | no máximo | maksimāli |
| J650804 | die Wolle | B1 | lã | vilna |
| J573994 | der Einbruch | B1 | assalto | ielaušanās |
| J442533 | die Veranstaltung | B1 | evento | pasākums |
| J746684 | das Netzwerk | B1 | rede | tīkls |
| J848434 | absolut | B1 | absolutamente | absolūti |
| J856316 | genehmigen | B1 | autorizar | atļaut |
| J545055 | der Respekt | B1 | respeito | cieņa |
| J346954 | die Ausgabe | B1 | edição | izdevums |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J980343 | die Reklame | B1 | publicidade • reklāma | reklāma |
| J186543 | siezen | B1 | tratar por senhor | uzrunāt ar „Sie” |
| J116574 | fällig | B1 | vencido | maksājams |
| J210914 | die Uniform | B1 | uniforme | uniforma |
| J148638 | regional | B1 | regional | reģionāls |
| J503064 | digital | B1 | digital | digitāls |
| J280481 | der Betreuer | B1 | acompanhante | aprūpētājs |
| J414216 | die Software | B1 | software | programmatūra |
| J195025 | der Faktor | B1 | fator | faktors |
| J716285 | präsentieren | B1 | apresentar | prezentēt |
| J899217 | die Ausnahme | B1 | exceção | izņēmums |
| J955985 | minimal | B1 | mínimo | minimāls |
| J732970 | die Plattform | B1 | plataforma | platforma |
| J296069 | tippen | B1 | escrever no teclado | rakstīt (uz tastatūras) |
| J405238 | der Lerner | B1 | aprendente | apguvējs |
| J752857 | zerstören | B1 | destruir | iznīcināt |
| J658616 | der Bauernhof | B1 | quinta | lauku sēta |
| J683478 | die Badewanne | B1 | banheira | vanna |
| J248096 | farbig | B1 | colorido | krāsains |
| J796892 | der Schreck | B1 | susto | izbīlis |
| J569458 | das Kraftfahrzeug | B1 | veículo motorizado | mehāniskais transportlīdzeklis |
| J637531 | die DVD | B1 | DVD | DVD |
| J795810 | ängstlich | B1 | medroso | bailīgs |
| J534195 | jederzeit | B1 | a qualquer momento | jebkurā laikā |
| J291120 | der Lift | B1 | elevador | lifts |
| J118889 | die Migration | B1 | migração | migrācija |
| J321282 | der Tourismus | B1 | turismo | tūrisms |
| J759240 | die Diskothek | B1 | discoteca | diskotēka |
| J923101 | die Konkurrenz | B1 | concorrência | konkurence |
| J707338 | die Lehrstelle | B1 | lugar de aprendiz | mācekļa vieta |
| J620319 | der/die Studierende | B1 | estudante | students |
| J672085 | zuordnen | B1 | associar | piekārtot |
| J813862 | das Alphabet | B1 | alfabeto | alfabēts |
| J559158 | die Überraschung | B1 | surpresa • pārsteigums | pārsteigums |
| J402473 | zählen | B1 | contar | skaitīt |
| J797380 | der Profi | B1 | profesional | profesionālis |
| J132556 | öfter | B1 | mais vezes | biežāk |
| J200552 | die Fantasie | B1 | imaginação | fantāzija |
| J170201 | die Reservierung | B1 | reserva | rezervācija |
| J712288 | außen | B1 | fora | ārpusē |
| J906167 | die Enttäuschung | B1 | desilusão | vilšanās |
| J390586 | feststehen | B1 | estar decidido | būt noteiktam |
| J230332 | der Klick | B1 | clique | klikšķis |
| J902315 | die Broschüre | B1 | brochura | brošūra |
| J747628 | die Betreuung | B1 | acompanhamento | aprūpe |
| J692394 | statistisch | B1 | estatístico | statistisks |
| J348844 | das Jahrtausend | B1 | milénio | gadu tūkstotis |
| J373785 | violett | B1 | violeta | violets |
| J291963 | die Zahncreme | B1 | pasta de dentes | zobu pasta |
| J887359 | die Realität | B1 | realidade | realitāte |
| J124302 | die Einzahlung | B1 | depósito | iemaksa |
| J269383 | der/die Tote | B1 | morto | mirušais |
| J887006 | verpflegen | B1 | alimentar | ēdināt |
| J246493 | ausreichen | B1 | bastar | pietikt |
| J862487 | die Vollzeit | B1 | tempo inteiro | pilna slodze |
| J198327 | der Notruf | B1 | chamada de emergência | ārkārtas izsaukums |
| J637878 | begeistert | B1 | entusiasmado | sajūsmināts |
| J163926 | anschließen | B1 | ligar | pieslēgt |
| J773264 | der Anspruch | B1 | direito | prasība |
| J525030 | genauso | B1 | igualmente | tieši tāpat |
| J621867 | die Show | B1 | espetáculo | šovs |
| J159078 | die Erholung | B1 | descanso | atpūta |
| J947274 | abmachen | B1 | combinar | vienoties |
| J805142 | der Friede | B1 | paz | miers |
| J368791 | sinnvoll | B1 | sensato | jēgpilns |
| J481652 | auseinander | B1 | separados | šķirti |
| J598468 | das Forum | B1 | fórum | forums |
| J361830 | salzig | B1 | salgado | sāļš |
| J762968 | das Hilfsmittel | B1 | meio auxiliar | palīglīdzeklis |
| J448606 | lila | B1 | roxo | violets |
| J812616 | ausschließen | B1 | excluir | izslēgt |
| J425443 | der Rechner | B1 | computador | dators |
| J401491 | mailen | B1 | enviar um e-mail | sūtīt e-pastu |
| J139697 | der Profi | B1 | profissional | profesionālis |
| J879301 | unheimlich | B1 | sinistro | baismīgs |
| J388957 | neulich | B1 | recentemente | nesen |
| J885438 | einzahlen | B1 | depositar | iemaksāt |
| J861634 | der Trend | B1 | tendência | tendence |
| J789121 | die Jugendherberge | B1 | pousada da juventude | jauniešu viesnīca |
| J716737 | das Verständnis | B1 | compreensão | sapratne |
| J139969 | Schweiz | B1 | Suíça | Šveice |
| J620391 | der Akku | B1 | bateria | akumulators |
| J238631 | kritisch | B1 | crítico | kritisks |
| J604501 | die Arbeitsstelle | B1 | emprego | darbavieta |
| J462791 | die Reklame | B1 | publicidade | reklāma |
| J578410 | nirgendwo | B1 | em lado nenhum | nekur |
| J412795 | die Übernachtung | B1 | pernoctación | nakšņošana |
| J384565 | ungewöhnlich | B1 | invulgar | neparasts |
| J605932 | die Wunde | B1 | ferida | brūce |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J193866 | der Ausbruch | B2 | fuga | izlaušanās |
| J185105 | stundenlang | B2 | durante horas | stundām ilgi |
| J832513 | der Donut | B2 | dónute | virtulis |
| J217785 | hiermit | B2 | por este meio | ar šo |
| J393971 | auffinden | B2 | encontrar | atrast |
| J604528 | reinziehen | B2 | puxar para dentro | ievilkt |
| J555257 | die Abreise | B2 | partida | aizbraukšana |
| J516778 | himmlisch | B2 | celestial | debešķīgs |
| J968618 | die Pasta | B2 | massa | pasta (makaroni) |
| J165663 | der Wahnsinn | B2 | loucura | neprāts |
| J188407 | ausfindig | B2 | localizar • atrodams | atrodams (ausfindig machen) |
| J319789 | verdorben | B2 | estragado | sabojāts |
| J122101 | der Admiral | B2 | almirante | admirālis |
| J107079 | ausnutzen | B2 | aproveitar-se de | izmantot |
| J315662 | die Wende | B2 | viragem | pagrieziens |
| J212290 | der Helikopter | B2 | helicóptero | helikopters |
| J411847 | bemerkenswert | B2 | notável | ievērojams |
| J988683 | bewirken | B2 | provocar | panākt |
| J386601 | der Astronaut | B2 | astronauta | astronauts |
| J539252 | flirten | B2 | namoriscar | flirtēt |
| J566748 | die Invasion | B2 | invasão | iebrukums |
| J523587 | entschieden | B2 | decidido | apņēmīgs |
| J785260 | die Funktion | B2 | função | funkcija |
| J646959 | die Ausschau | B2 | vigia | raudzīšanās |
| J302717 | der Diener | B2 | criado | kalps |
| J966509 | der Spinner | B2 | maluco | trakulis |
| J679490 | bewusstlos | B2 | inconsciente | bezsamaņā |
| J667011 | umbringen | B2 | matar | nogalināt |
| J999431 | komplex | B2 | complexo | komplekss |
| J831546 | weltweit | B2 | em todo o mundo | pasaulē |
| J327143 | der Besitz | B2 | posse | īpašums |
| J549891 | der Kram | B2 | tralha | krāmi |
| J987242 | die Schenke | B2 | taberna | krogs |
| J225598 | enorm | B2 | enorme | milzīgs |
| J558389 | das Mail | B2 | e-mail | e-pasts |
| J228706 | der Wal | B2 | baleia | valis |
| J439301 | der Herrscher | B2 | soberano | valdnieks |
| J831324 | offensichtlich | B2 | obviamente | acīmredzami |
| J241897 | kooperieren | B2 | cooperar | sadarboties |
| J858251 | vergeben | B2 | perdoar | piedot |
| J861544 | der Trank | B2 | poção | dzēriens |
| J184705 | der Scherz | B2 | brincadeira | joks |
| J444640 | die Version | B2 | versão | versija |
| J264426 | das Tagebuch | B2 | diário | dienasgrāmata |
| J786233 | die Perle | B2 | pérola | pērle |
| J947409 | irgendjemand | B2 | alguém | kāds |
| J541619 | wegnehmen | B2 | tirar | atņemt |
| J802215 | zehn | B2 | dez | desmit |
| J788098 | durchdrehen | B2 | passar-se | zaudēt savaldību |
| J816968 | der Applaus | B2 | aplauso | aplausi |
| J991340 | talentiert | B2 | talentoso | talantīgs |
| J160718 | der Orden | B2 | condecoración | ordenis |
| J912356 | lausig | B2 | péssimo | nožēlojams |
| J552647 | drauf | B2 | em cima | virsū |
| J239372 | die Website | B2 | sítio web | tīmekļa vietne |
| J190797 | die Pest | B2 | peste | mēris |
| J899542 | der Sultan | B2 | sultão | sultāns |
| J609919 | krass | B2 | brutal | krass |
| J478213 | wimmern | B2 | choramingar | vaidēt |
| J595536 | der Zauberer | B2 | feiticeiro | burvis |
| J244421 | ausreden | B2 | acabar de falar | izrunāties |
| J394416 | der Mythos | B2 | mito | mīts |
| J314583 | homosexuell | B2 | homossexual | homoseksuāls |
| J224542 | die Mama | B2 | mamã | mamma |
| J882356 | die Zivilisation | B2 | civilização | civilizācija |
| J377481 | wund | B2 | ferido | ievainots |
| J349159 | die Unschuld | B2 | inocência | nevainība |
| J190369 | die Perspektive | B2 | perspetiva | perspektīva |
| J380935 | identisch | B2 | idêntico | identisks |
| J739016 | japanisch | B2 | japonês | japāņu |
| J874910 | der Herrgott | B2 | Senhor Deus | Dievs Kungs |
| J201226 | der Abschaum | B2 | escória | padibenes |
| J732882 | der Ranger | B2 | guarda florestal | mežsargs |
| J622781 | die Pest | B2 | peste • mēris | mēris |
| J183797 | plagen | B2 | atormentar | mocīt |
| J508306 | der Chinese | B2 | chinês | ķīnietis |
| J355097 | abwischen | B2 | limpar | noslaucīt |
| J659605 | die Ehrlichkeit | B2 | honestidade | godīgums |
| J817775 | ergehen | B2 | correr | klāties |
| J379633 | der Assistent | B2 | assistente | asistents |
| J648849 | nervig | B2 | irritante | kaitinošs |
| J320377 | der Aufstand | B2 | revolta | sacelšanās |
| J890179 | geheimnisvoll | B2 | misterioso | noslēpumains |
| J951900 | hierbleiben | B2 | ficar aqui | palikt šeit |
| J692983 | hopp | B2 | hop | hop |
| J714190 | die Emotion | B2 | emoção | emocija |
| J270711 | wegwerfen | B2 | deitar fora | izmest |
| J768800 | ermorden | B2 | assassinar | noslepkavot |
| J802869 | der Baron | B2 | barão | barons |
| J808198 | klauen | B2 | roubar | zagt |
| J132220 | der Albtraum | B2 | pesadelo | murgs |
| J148531 | profitieren | B2 | beneficiar | gūt labumu |
| J269460 | schnallen | B2 | perceber | saprast (sarunvalodā) |
| J396287 | durchgeknallt | B2 | maluco | sajucis |
| J972196 | abschneiden | B2 | cortar | nogriezt |
| J913916 | entspannen | B2 | relaxar | atslābināties |
| J472118 | unsichtbar | B2 | invisível | neredzams |
| J956413 | scannen | B2 | digitalizar | skenēt |
| J348222 | der Kommandant | B2 | comandante | komandieris |
| J688766 | das Visier | B2 | mira | tēmeklis |
| J179751 | stellvertretend | B2 | adjunto | vietnieka |
| J217888 | die Witwe | B2 | viúva | atraitne |
| J547758 | der Zwang | B2 | coação | piespiešana |
| J143445 | ausliefern | B2 | entregar | izdot |
| J518377 | der Anhang | B2 | anexo | pielikums |
| J293932 | der Kardinal | B2 | cardeal | kardināls |
| J519358 | der Zaun | B2 | vedação | žogs |
| J157438 | der Amerikaner | B2 | americano | amerikānis |
| J303127 | der Sensor | B2 | sensor | sensors |
| J415801 | das Klo | B2 | casa de banho | tualete |
| J575257 | keineswegs | B2 | de modo nenhum | nekādā ziņā |
| J298265 | russisch | B2 | russo | krievu |
| J833416 | der Freak | B2 | excêntrico | dīvainis |
| J280581 | die Drohne | B2 | drone | drons |
| J960842 | ihretwegen | B2 | por causa dela | viņas dēļ |
| J790711 | der Franzose | B2 | francês | francūzis |
| J971484 | einmalig | B2 | único | vienreizējs |
| J555465 | der Fluch | B2 | maldição | lāsts |
| J780719 | hierbei | B2 | neste caso | pie tam |
| J655447 | der Alkoholiker | B2 | alcoólico | alkoholiķis |
| J395984 | der Sumpf | B2 | pântano | purvs |
| J746884 | der Premierminister | B2 | primeiro-ministro | premjerministrs |
| J651739 | der Chauffeur | B2 | motorista | šoferis |
| J343635 | verstorben | B2 | falecido | miris |
| J562934 | hingehen | B2 | ir lá | aiziet turp |
| J194252 | physisch | B2 | físico | fizisks |
| J918942 | der General | B2 | general | ģenerālis |
| J168689 | andermal | B2 | outra vez | citreiz |
| J376155 | piepen | B2 | apitar | pīkstēt |
| J283094 | die Heiligkeit | B2 | santidade | svētums |
| J402339 | der Raub | B2 | roubo | laupīšana |
| J211136 | benommen | B2 | atordoado | apdullis |
| J827320 | eingreifen | B2 | intervir | iejaukties |
| J136636 | ausbrechen | B2 | fugir | izbēgt |
| J875031 | verziehen | B2 | torcer | saviebt (seju) |
| J271364 | bedauerlich | B2 | lamentável | nožēlojams |
| J234659 | vorbeikommen | B2 | passar por | iegriezties |
| J797369 | einjagen | B2 | incutir | iedvest (bailes) |
| J806332 | die Zauberei | B2 | magia | burvestība |
| J910955 | das Ego | B2 | ego | ego |
| J873706 | der Zivilist | B2 | civil | civiliedzīvotājs |
| J324358 | zurecht | B2 | com razão | pareizi |
| J742227 | losgehen | B2 | começar | sākties |
| J237755 | der Revolver | B2 | revólver | revolveris |
| J481599 | wonach | B2 | o quê | pēc kā |
| J704024 | der Schwachkopf | B2 | imbecil | muļķis |
| J383455 | die Rakete | B2 | foguetão | raķete |
| J337295 | vorerst | B2 | por enquanto | pagaidām |
| J146095 | entfernt | B2 | distante | attāls |
| J479706 | rumlaufen | B2 | andar por aí | staigāt apkārt |
| J100396 | wovon | B2 | de quê | no kā |
| J315690 | rauskriegen | B2 | descobrir | izdibināt |
| J591513 | der Bandit | B2 | bandido | bandīts |
| J323971 | vornehm | B2 | distinto | cēls |
| J235384 | das Tausend | B2 | milhar | tūkstotis |
| J795789 | der Eindringling | B2 | intruso | iebrucējs |
| J525625 | die Medaille | B2 | medalha | medaļa |
| J827777 | erstmal | B2 | primeiro | vispirms |
| J602674 | infrage | B2 | em causa | apšaubāms |
| J620046 | die Kreatur | B2 | criatura | radījums |
| J799840 | nee | B2 | distante | nē |
| J965564 | die Mutti | B2 | mamã | mammīte |
| J336131 | weiterhin | B2 | ainda | arī turpmāk |
| J959160 | naiv | B2 | ingénuo | naivs |
| J463906 | ruinieren | B2 | arruinar | sabojāt |
| J323130 | ausprobieren | B2 | experimentar | izmēģināt |
| J760258 | die Auszeit | B2 | pausa | pārtraukums |
| J843370 | der Clown | B2 | palhaço | klauns |
| J304686 | der Status | B2 | estatuto | statuss |
| J124531 | medizinisch | B2 | médico | medicīnisks |
| J735109 | sichergehen | B2 | certificar-se | pārliecināties |
| J167750 | der Teufel | B2 | diabo | velns |
| J354565 | einzigartig | B2 | único | unikāls |
| J343568 | hochgehen | B2 | explodir | uzsprāgt |
| J923838 | sicherlich | B2 | certamente | noteikti |
| J434188 | der Italiener | B2 | italiano | itālis |
| J123699 | armselig | B2 | miserável | nožēlojams |
| J323582 | aufwachsen | B2 | crescer | uzaugt |
| J281866 | nee | B2 | não | nē |
| J581322 | rauskommen | B2 | sair | iznākt ārā |
| J146406 | klammern | B2 | agarrar-se | pieķerties |
| J698700 | die Crew | B2 | tripulação | apkalpe |
| J629900 | das Biest | B2 | besta | zvērs |
| J253530 | biologisch | B2 | biológico | bioloģisks |
| J402189 | der/das Tattoo | B2 | tatuagem | tetovējums |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J881355 | das Gebiss | B2 | dentadura | zobi |
| J384372 | gigantisch | B2 | gigantesco | gigantisks |
| J134591 | die Fee | B2 | fada | feja |
| J934926 | britisch | B2 | britânico | britu |
| J943825 | das Archiv | B2 | arquivo | arhīvs |
| J205882 | beim | B2 | no | pie (bei + dem) |
| J952878 | voreilig | B2 | precipitado | pārsteidzīgs |
| J400684 | basieren | B2 | basear-se | balstīties |
| J612012 | der Pfeil | B2 | flecha | bulta |
| J846698 | schubsen | B2 | empurrar | pagrūst |
| J572860 | der Terrorist | B2 | terrorista | terorists |
| J589673 | soweit | B2 | en la medida en que | ciktāl |
| J610388 | der/das Kilo | B2 | quilo | kilograms |
| J926623 | der/das Level | B2 | nível | līmenis |
| J380119 | der Boss | B2 | chefe | boss |
| J314427 | die Melodie | B2 | melodia | melodija |
| J687483 | andermal | B2 | outra vez • citreiz | citreiz |
| J276003 | verschonen | B2 | poupar | saudzēt |
| J738115 | der Tower | B2 | torre de controlo | vadības tornis |
| J411388 | die Reichweite | B2 | alcance | sniedzamība |
| J810995 | die Sicht | B2 | visibilidade | redzamība |
| J460264 | der Teddy | B2 | ursinho de peluche | rotaļu lācītis |
| J428724 | einbauen | B2 | instalar | iebūvēt |
| J351506 | keinerlei | B2 | nenhum | nekāds |
| J375130 | sacht | B2 | devagar | viegli |
| J381201 | aufsteigen | B2 | subir | pacelties |
| J488329 | die Geisel | B2 | refém | ķīlnieks |
| J290420 | der Impuls | B2 | impulso | impulss |
| J159099 | der Transporter | B2 | carrinha | furgons |
| J151263 | wiederhaben | B2 | ter de volta | dabūt atpakaļ |
| J372912 | das Finale | B2 | final | fināls |
| J423976 | antreten | B2 | assumir | stāties (amatā) |
| J396450 | weitergeben | B2 | passar | nodot tālāk |
| J879582 | die Prinzessin | B2 | princesa | princese |
| J993487 | der Farmer | B2 | agricultor | fermeris |
| J445081 | magisch | B2 | mágico | maģisks |
| J375842 | kassieren | B2 | cobrar | iekasēt |
| J752483 | West | B2 | oeste | rietumi |
| J694317 | woraus | B2 | de quê | no kā |
| J355077 | der Yankee | B2 | ianque | jenkijs |
| J230798 | der Graf | B2 | conde | grāfs |
| J542279 | der Generator | B2 | gerador | ģenerators |
| J552615 | klappern | B2 | chocalhar | klabēt |
| J772694 | der Butler | B2 | mordomo | sulainis |
| J929824 | der Sensor | B2 | sensor • sensors | sensors |
| J296275 | reinkommen | B2 | entrar | ienākt |
| J882073 | heikel | B2 | delicado | delikāts |
| J744246 | irgendwer | B2 | alguém | kāds |
| J300046 | futtern | B2 | comer | ēst (sarunvalodā) |
| J938378 | umlegen | B2 | mudar de lugar | nolikt (citādi) |
| J857009 | der Zauber | B2 | magia | burvība |
| J607275 | hinsetzen | B2 | sentar-se | apsēsties |
| J925084 | hinfahren | B2 | ir lá | aizbraukt turp |
| J890109 | selbe | B2 | mesmo | tas pats |
| J499642 | apropos | B2 | a propósito | starp citu |
| J627614 | das Dynamit | B2 | dinamite | dinamīts |
| J734362 | das Zeug | B2 | coisas | lietas |
| J713935 | das Argument | B2 | argumento | arguments |
| J883756 | involvieren | B2 | envolver | iesaistīt |
| J168495 | das Medium | B2 | médium | medijs |
| J644176 | irgend | B2 | algum | kaut |
| J659217 | verfluchen | B2 | amaldiçoar | nolādēt |
| J872661 | woanders | B2 | noutro lado | kaut kur citur |
| J755884 | absehen | B2 | prever | paredzēt |
| J735618 | eklig | B2 | nojento | pretīgs |
| J726760 | erstechen | B2 | apunhalar | nodurt |
| J249305 | mitfahren | B2 | ir à boleia | braukt līdzi |
| J859558 | anheuern | B2 | contratar | nolīgt |
| J258724 | erstaunlich | B2 | espantoso | pārsteidzošs |
| J862654 | der Dolch | B2 | punhal | duncis |
| J371093 | herbringen | B2 | trazer para cá | atnest šurp |
| J806608 | diesmal | B2 | desta vez | šoreiz |
| J516159 | der Schurke | B2 | vilão | nelietis |
| J655255 | simpel | B2 | simples | vienkāršs |
| J340163 | reichlich | B2 | abundante | bagātīgs |
| J606673 | woran | B2 | em quê | pie kā |
| J262361 | der/das Alien | B2 | extraterrestre • citplanētietis | citplanētietis |
| J653807 | beschneiden | B2 | podar | apgriezt |
| J428273 | igitt | B2 | que nojo | fui |
| J231771 | vorwerfen | B2 | censurar | pārmest |
| J885716 | die Munition | B2 | munições | munīcija |
| J386825 | die Wurzel | B2 | raiz | sakne |
| J989278 | der Stopp | B2 | paragem | stop |
| J747355 | hinterlassen | B2 | deixar | atstāt |
| J141348 | der Reiz | B2 | encanto | pievilcība |
| J888701 | die Frequenz | B2 | frequência | frekvence |
| J492908 | reinlassen | B2 | deixar entrar | ielaist |
| J669706 | anfahren | B2 | atropelar | uzbraukt |
| J657745 | rammen | B2 | abalroar | ietriekties |
| J948674 | der Thron | B2 | trono | tronis |
| J471763 | der Sultan | B2 | sultán | sultāns |
| J280670 | wiehern | B2 | relinchar | zviegt |
| J381049 | die Mafia | B2 | máfia • mafija | mafija |
| J932554 | die Folter | B2 | tortura | spīdzināšana |
| J924244 | der Schwachsinn | B2 | disparate | muļķības |
| J612334 | klarmachen | B2 | deixar claro | izskaidrot |
| J744232 | antun | B2 | fazer | nodarīt |
| J644949 | vermasseln | B2 | estragar | sabojāt |
| J796776 | die Konzentration | B2 | concentração | koncentrēšanās |
| J757896 | charmant | B2 | encantador | burvīgs |
| J144690 | pervers | B2 | pervertido | perverss |
| J894492 | die Staffel | B2 | temporada | sezona (seriāla) |
| J793635 | reinlegen | B2 | enganar | piemānīt |
| J989759 | der Drink | B2 | copa | dzēriens |
| J184619 | die Strategie | B2 | estratégia | stratēģija |
| J727432 | die Wende | B2 | atropelar | pagrieziens |
| J186845 | hinlegen | B2 | pousar | nolikt |
| J884932 | aufwecken | B2 | acordar | pamodināt |
| J817387 | auftreiben | B2 | arranjar | sadabūt |
| J304395 | der Tumor | B2 | tumor | audzējs |
| J791307 | eiskalt | B2 | gelado | ledusauksts |
| J655611 | die Story | B2 | história | stāsts |
| J311678 | die Villa | B2 | vivenda | villa |
| J437556 | vorsprechen | B2 | fazer uma audição | noklausīties (aktierim) |
| J224265 | ausrechnen | B2 | calcular | aprēķināt |
| J406709 | abhauen | B2 | pirar-se | aizlaisties |
| J314635 | der Highway | B2 | autoestrada | šoseja |
| J782212 | die Patrouille | B2 | patrulha | patruļa |
| J106784 | vorgehen | B2 | proceder | rīkoties |
| J321908 | ausdenken | B2 | inventar | izdomāt |
| J541570 | der/das Shuttle | B2 | vaivém | maršruta transports |
| J952526 | der Brite | B2 | britânico | brits |
| J928841 | lutschen | B2 | chupar | sūkāt |
| J776034 | programmieren | B2 | programar | programmēt |
| J381838 | kommunizieren | B2 | comunicar | sazināties |
| J404039 | die Bande | B2 | bando | banda |
| J905122 | der Gestank | B2 | fedor | smirdoņa |
| J801939 | erstatten | B2 | reembolsar | atlīdzināt |
| J366806 | amerikanisch | B2 | americano | amerikāņu |
| J309305 | der Bock | B2 | bode | āzis |
| J882200 | der Euro | B2 | euro | eiro |
| J957855 | pennen | B2 | dormir | gulēt (sarunvalodā) |
| J872826 | der Standort | B2 | localização | atrašanās vieta |
| J720890 | das Exemplar | B2 | exemplar | eksemplārs |
| J443797 | die Einsamkeit | B2 | solidão | vientulība |
| J101347 | der Priester | B2 | padre | priesteris |
| J739192 | zusammenhalten | B2 | manter-se unidos | turēties kopā |
| J300252 | das Halloween | B2 | Halloween | Helovīns |
| J297195 | herrje | B2 | meu Deus | ak vai |
| J144085 | der Informant | B2 | informador | informators |
| J982029 | kontaktieren | B2 | contactar | sazināties |
| J553548 | ausstehen | B2 | suportar | ciest |
| J495940 | durchstehen | B2 | aguentar | izturēt |
| J965062 | das Schicksal | B2 | destino | liktenis |
| J574697 | heutzutage | B2 | hoje em dia | mūsdienās |
| J524588 | der Komplize | B2 | cúmplice | līdzdalībnieks |
| J611919 | die Mafia | B2 | máfia | mafija |
| J912719 | dramatisch | B2 | dramático | dramatisks |
| J919605 | der/das Dschungel | B2 | selva | džungļi |
| J532396 | jedermann | B2 | toda a gente | ikviens |
| J703583 | schnattern | B2 | tagarelar | pļāpāt |
| J422593 | hinkriegen | B2 | conseguir | padarīt |
| J373556 | kreischen | B2 | guinchar | spiegt |
| J419795 | die Allianz | B2 | aliança | alianse |
| J344868 | liebevoll | B2 | carinhoso | mīlošs |
| J134487 | erstellen | B2 | criar | izveidot |
| J768360 | die Wirklichkeit | B2 | realidade | īstenība |
| J865131 | aufsetzen | B2 | pôr | uzlikt |
| J537221 | entgehen | B2 | escapar | izvairīties |
| J778682 | registrieren | B2 | registar | reģistrēt |
| J424892 | der Wolf | B2 | lobo | vilks |
| J706650 | verleihen | B2 | emprestar | aizdot |
| J868373 | die Witwe | B2 | passar-se | atraitne |
| J915908 | der Berliner | B2 | berlinense | berlīnietis |
| J168537 | bestens | B2 | ótimo | vislabāk |
| J638091 | segnen | B2 | abençoar | svētīt |
| J774225 | spanisch | B2 | espanhol | spāņu |
| J623142 | der Whisky | B2 | uísque | viskijs |
| J904049 | unfassbar | B2 | inacreditável | neaptverams |
| J767933 | verwunden | B2 | ferir | ievainot |
| J536312 | der Cowboy | B2 | vaqueiro | kovbojs |
| J712145 | runterkommen | B2 | descer | nokāpt lejā |
| J661797 | dahinter | B2 | atrás | aiz tā |
| J333800 | wissenschaftlich | B2 | científico | zinātnisks |
| J756780 | der Anblick | B2 | visão | skats |
| J103435 | der Nachtisch | B2 | sobremesa | deserts |
| J426252 | erschaffen | B2 | criar | radīt |
| J429911 | auffliegen | B2 | ser descoberto | tikt atklātam |
| J909064 | verfehlen | B2 | falhar | netrāpīt |
| J941564 | psychisch | B2 | psíquico | psihisks |
| J166876 | durchsuchen | B2 | revistar | pārmeklēt |
| J993624 | die Dankbarkeit | B2 | gratidão | pateicība |
| J542031 | der Senator | B2 | senador | senators |
| J703475 | benennen | B2 | designar | nosaukt |
| J787391 | mitspielen | B2 | participar | spēlēt līdzi |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J184935 | die Invasion | B2 | invasión | iebrukums |
| J353217 | beeindruckt | B2 | impressionado | iespaidots |
| J511972 | drauf | B2 | podar | virsū |
| J779409 | die Division | B2 | divisão | divīzija |
| J302693 | der Baseball | B2 | basebol | beisbols |
| J500259 | der Karton | B2 | caixa de cartão | kartona kaste |
| J146350 | der/das Alien | B2 | extraterrestre | citplanētietis |
| J187903 | elektronisch | B2 | eletrónico | elektronisks |
| J538242 | davonlaufen | B2 | fugir | aizbēgt |
| J550174 | der Riese | B2 | gigante | milzis |
| J179654 | untergehen | B2 | afundar | nogrimt |
| J920141 | obdachlos | B2 | sem-abrigo | bezpajumtnieks |
| J354996 | rummachen | B2 | curtir | skūpstīties |
| J518865 | der Feigling | B2 | cobarde | gļēvulis |
| J513250 | der Gewinner | B2 | vencedor | uzvarētājs |
| J598967 | der Drink | B2 | bebida | dzēriens |
| J937295 | die Predigt | B2 | sermão | sprediķis |
| J692561 | erstklassig | B2 | de primeira | pirmklasīgs |
| J133659 | die Zigarre | B2 | charuto | cigārs |
| J223999 | das Schwert | B2 | espada | zobens |
| J825670 | herumlaufen | B2 | andar por aí | staigāt apkārt |
| J211644 | inspirieren | B2 | inspirar | iedvesmot |
| J496924 | hierherkommen | B2 | vir cá | atnākt šurp |
| J113672 | die Ewigkeit | B2 | eternidade | mūžība |
| J485910 | rausholen | B2 | tirar | izvilkt ārā |
| J152806 | der Hai | B2 | tubarão | haizivs |
| J325544 | ausflippen | B2 | passar-se | zaudēt savaldību |
| J872946 | herausfinden | B2 | descobrir | noskaidrot |
| J610382 | ernennen | B2 | nomear | iecelt |
| J241518 | stattdessen | B2 | em vez disso | tā vietā |
| J683784 | drunter | B2 | por baixo | apakšā |
| J977307 | die Zeremonie | B2 | cerimónia | ceremonija |
| J377456 | wegkommen | B2 | sair | tikt prom |
| J136568 | der Spion | B2 | espião | spiegs |
| J961079 | sicherstellen | B2 | assegurar | nodrošināt |
| J378005 | die Trompete | B2 | trompete | trompete |
| J548664 | der Produzent | B2 | produtor | producents |
| J580731 | der Japaner | B2 | japonês | japānis |
| J594078 | der Jet | B2 | jato | reaktīvā lidmašīna |
| J807863 | widerfahren | B2 | acontecer | notikt (ar kādu) |
| J962969 | die Nachbarschaft | B2 | vizinhança | apkaime |
| J993049 | die Logik | B2 | lógica | loģika |
| J716291 | schnappen | B2 | apanhar | sagrābt |
| J473981 | das Monster | B2 | monstro | briesmonis |
| J520135 | worauf | B2 | em quê | uz ko |
| J243230 | wundervoll | B2 | maravilhoso | brīnišķīgs |
| J601274 | davonkommen | B2 | safar-se | izsprukt |
| J174941 | arabisch | B2 | árabe | arābu |
| J972131 | das Outfit | B2 | visual | tērps |
| J513139 | der Geier | B2 | abutre | grifs |
| J346065 | quitt | B2 | quites | kvit |
| J438889 | widerstehen | B2 | resistir | pretoties |
| J178190 | schmuggeln | B2 | contrabandear | kontrabandēt |
| J978867 | evakuieren | B2 | evacuar | evakuēt |
| J869049 | das Experiment | B2 | experiência | eksperiments |
| J586385 | dreckig | B2 | sujo | netīrs |
| J370457 | der Flieger | B2 | avião | lidmašīna |
| J858553 | die Episode | B2 | episódio | sērija |
| J232969 | psychologisch | B2 | psicológico | psiholoģisks |
| J117866 | verhungern | B2 | morrer de fome | nomirt badā |
| J781378 | recherchieren | B2 | pesquisar | pētīt |
| J609531 | die Liga | B2 | liga | līga |
| J882641 | aufbringen | B2 | angariar | sagādāt |
| J361879 | der Sektor | B2 | setor | sektors |
| J786729 | primitiv | B2 | primitivo | primitīvs |
| J140869 | aufgrund | B2 | devido a | sakarā ar |
| J611497 | der Hintern | B2 | traseiro | dibens |
| J790287 | die Phase | B2 | fase | fāze |
| J628166 | der Kumpel | B2 | amigo | draugs |
| J230852 | der Knall | B2 | estrondo | blīkšķis |
| J452446 | fernhalten | B2 | manter afastado | turēt pa gabalu |
| J781427 | der Teenager | B2 | adolescente | pusaudzis |
| J828349 | ticken | B2 | fazer tiquetaque | tikšķēt |
| J357553 | betteln | B2 | mendigar | ubagot |
| J600214 | italienisch | B2 | italiano | itāļu |
| J788272 | aua | B2 | ai | ai |
| J901432 | mies | B2 | péssimo | slikts |
| J438147 | die Wanze | B2 | percevejo | blakts |
| J746737 | wollen | B2 | querer | gribēt |
| J633654 | wegschicken | B2 | mandar embora | aizsūtīt prom |
| J403507 | exzellent | B2 | excelente | izcils |
| J558936 | verloren | B2 | perdido | pazudis |
| J230870 | unfassbar | B2 | carrinha | neaptverams |
| J984031 | besagen | B2 | significar | nozīmēt |
| J685597 | wehren | B2 | defender-se | aizstāvēties |
| J499827 | aushalten | B2 | aguentar | izturēt |
| J328461 | spirituell | B2 | espiritual | garīgs |
| J139740 | das Motel | B2 | motel | motelis |
| J898122 | professionell | B2 | profissional | profesionāls |
| J971038 | weitergehen | B2 | continuar | iet tālāk |
| J160063 | zart | B2 | tenro | maigs |
| J458737 | der Inspektor | B2 | inspetor | inspektors |
| J193477 | der Cent | B2 | cêntimo | cents |
| J923936 | der Schuft | B2 | canalha | nelietis |
| J545218 | die Flagge | B2 | bandeira | karogs |
| J921696 | vorgeben | B2 | fingir | izlikties |
| J927872 | bunkern | B2 | açambarcar | uzkrāt |
| J420876 | hiervon | B2 | disto | no šī |
| J298507 | flehen | B2 | implorar | lūgties |
| J340970 | mitbekommen | B2 | aperceber-se | uztvert |
| J453202 | verbannen | B2 | banir | izraidīt |
| J697375 | das Angesicht | B2 | rosto | seja |
| J930077 | der Bischof | B2 | bispo | bīskaps |
| J847580 | das Pfund | B2 | libra | mārciņa |
| J816289 | der Flecken | B2 | mancha | traips |
| J618686 | wegtreten | B2 | destroçar | atkāpties |
| J909823 | hegen | B2 | nutrir | lolot |
| J941239 | die Kombination | B2 | combinación | kombinācija |
| J234861 | bemerkenswert | B2 | notável • ievērojams | ievērojams |
| J697601 | definieren | B2 | definir | definēt |
| J409609 | anderthalb | B2 | um e meio | pusotra |
| J443070 | pinkeln | B2 | fazer xixi | čurāt |
| J103663 | die Halluzination | B2 | alucinação | halucinācija |
| J541493 | der Coach | B2 | treinador | treneris |
| J257061 | zerrissen | B2 | rasgado | saplēsts |
| J110011 | weglaufen | B2 | fugir | aizbēgt |
| J643747 | der Anfall | B2 | ataque | lēkme |
| J187144 | das Motto | B2 | lema | devīze |
| J929528 | die Vision | B2 | visão | vīzija |
| J107424 | der Herzinfarkt | B2 | enfarte | infarkts |
| J582783 | kichern | B2 | dar risadinhas | ķiķināt |
| J366771 | der Klient | B2 | cliente | klients |
| J566849 | die Galaxie | B2 | galáxia | galaktika |
| J634063 | der Charme | B2 | charme | šarms |
| J765908 | nachsehen | B2 | verificar | pārbaudīt |
| J713622 | die Legende | B2 | lenda | leģenda |
| J107689 | irgendetwas | B2 | qualquer coisa | kaut kas |
| J378210 | die Kutsche | B2 | carruagem | kariete |
| J652389 | die Chemikalie | B2 | produto químico | ķīmiska viela |
| J877540 | die Kombination | B2 | combinação | kombinācija |
| J617441 | flippen | B2 | atirar uma moeda ao ar | uzsist (monētu) |
| J967473 | leidenschaftlich | B2 | apaixonado | kaislīgs |
| J907298 | registrieren | B2 | à | reģistrēt |
| J123244 | angucken | B2 | ver | apskatīt |
| J753603 | vielmals | B2 | muito | daudzkārt |
| J535875 | ausfindig | B2 | localizar | atrodams (ausfindig machen) |
| J431992 | der Zugriff | B2 | acesso | piekļuve |
| J413769 | genetisch | B2 | genético | ģenētisks |
| J568407 | sehnen | B2 | ansiar | ilgoties |
| J402289 | letztendlich | B2 | afinal de contas | galu galā |
| J811890 | mittlerweile | B2 | entretanto | pa to laiku |
| J861558 | der Fang | B2 | captura | loms |
| J379423 | krachen | B2 | estatelar-se | brīkšķēt |
| J482220 | das Pony | B2 | pónei | ponijs |
| J703993 | hinsehen | B2 | olhar | paskatīties |
| J783716 | der Zentimeter | B2 | centímetro | centimetrs |
| J783598 | der Roboter | B2 | robô | robots |
| J680622 | der Pool | B2 | piscina | baseins |
| J719623 | winzig | B2 | minúsculo | sīks |
| J503772 | die Karre | B2 | calhambeque | vecs auto |
| J665944 | stellvertretend | B2 | solidão | vietnieka |
| J706031 | irisch | B2 | irlandês | īru |
| J104467 | ducken | B2 | baixar-se | pieliekties |
| J980899 | soweit | B2 | na medida em que | ciktāl |
| J560711 | erneut | B2 | novamente | atkal |
| J972315 | schiefgehen | B2 | correr mal | neizdoties |
| J487242 | der Araber | B2 | árabe | arābs |
| J397560 | beeindruckend | B2 | impressionante | iespaidīgs |
| J257625 | das Ross | B2 | corcel | zirgs |
| J742487 | die Logik | B2 | lógica • loģika | loģika |
| J375434 | dran | B2 | nisso | klāt |
| J470118 | der Samurai | B2 | samurai | samurajs |
| J687754 | pur | B2 | puro | tīrs |
| J902556 | zuschlagen | B2 | bater | iesist |
| J134075 | zuliebe | B2 | por | kāda labad |
| J381752 | katholisch | B2 | católico | katolisks |
| J243095 | aufdecken | B2 | desvendar | atklāt |
| J447502 | der Mandant | B2 | cliente | klients (advokāta) |
| J346859 | hinbringen | B2 | levar | aiznest |
| J795535 | das Wrack | B2 | destroços | vraks |
| J964695 | der Master | B2 | mestrado | maģistra grāds |
| J654752 | unterliegen | B2 | perder | zaudēt |
| J509296 | der Single | B2 | solteiro | neprecēts cilvēks |
| J746402 | der Zivilist | B2 | civil • civiliedzīvotājs | civiliedzīvotājs |
| J497197 | das Privileg | B2 | privilégio | privilēģija |
| J676982 | weswegen | B2 | porquê | kāpēc |
| J130080 | schwindlig | B2 | tonto | reibonīgs |
| J633068 | das Dinner | B2 | jantar | vakariņas |
| J320358 | logisch | B2 | lógico | loģisks |
| J951792 | sexuell | B2 | sexual | seksuāls |
| J774224 | der Krach | B2 | barulho | troksnis |
| J301995 | ahnen | B2 | pressentir • nojaust | nojaust |
| J575224 | der Herzog | B2 | diário | hercogs |
| J342356 | der Verlass | B2 | confiança | paļaušanās |
| J654883 | einfangen | B2 | capturar | noķert |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J381473 | der Kaiser | B2 | imperador | ķeizars |
| J699900 | anstatt | B2 | em vez de | tā vietā |
| J925697 | riskant | B2 | arriscado | riskants |
| J504865 | der Look | B2 | visual | izskats |
| J283934 | wiederkommen | B2 | voltar | atnākt atpakaļ |
| J679732 | mexikanisch | B2 | mexicano | meksikāņu |
| J219610 | ansonsten | B2 | de resto | citādi |
| J521852 | der Check | B2 | verificação | pārbaude |
| J143566 | die Depression | B2 | depressão | depresija |
| J103715 | ausrasten | B2 | passar-se • zaudēt savaldību | zaudēt savaldību |
| J666612 | griechisch | B2 | grego | grieķu |
| J781834 | freigeben | B2 | libertar | atbrīvot |
| J203138 | ahnen | B2 | pressentir | nojaust |
| J291125 | chinesisch | B2 | chinês | ķīniešu |
| J717235 | der Tiger | B2 | tigre | tīģeris |
| J117152 | beinhalten | B2 | conter | ietvert |
| J731447 | ablaufen | B2 | decorrer | noritēt |
| J207947 | besorgt | B2 | preocupado | norūpējies |
| J674519 | der Bursche | B2 | rapaz | puisis |
| J146826 | die Korrektur | B2 | correção | labojums |
| J129333 | nachkommen | B2 | vir depois | nākt pakaļ |
| J595455 | erstechen | B2 | por cima | nodurt |
| J982419 | die Option | B2 | opção | iespēja |
| J317789 | ansetzen | B2 | marcar | noteikt (laiku) |
| J347229 | quasi | B2 | praticamente | tā teikt |
| J597808 | ausrasten | B2 | passar-se | zaudēt savaldību |
| J769417 | das Budget | B2 | orçamento | budžets |
| J128633 | neidisch | B2 | invejoso | skaudīgs |
| J558253 | der Kurier | B2 | estafeta | kurjers |
| J692335 | auslassen | B2 | omitir | izlaist |
| J584524 | der Vetter | B2 | primo | brālēns |
| J861489 | die Enge | B2 | aperto | šaurība |
| J764256 | der Tempel | B2 | templo | templis |
| J652158 | bedrohlich | B2 | ameaçador | draudīgs |
| J125944 | auffangen | B2 | apanhar | noķert |
| J352994 | der Knecht | B2 | criado de lavoura | kalps |
| J559027 | der Trip | B2 | viagem | brauciens |
| J258074 | das Nickerchen | B2 | sesta | snauda |
| J438599 | einbringen | B2 | render | ienest |
| J842273 | bereithalten | B2 | ter pronto | turēt gatavībā |
| J646589 | der Euro | B2 | euro • eiro | eiro |
| J397171 | das Segel | B2 | vela | bura |
| J393725 | beichten | B2 | confessar | izsūdzēt grēkus |
| J239069 | die Lektion | B2 | lição | mācība |
| J439787 | das Autogramm | B2 | autógrafo | autogrāfs |
| J611770 | der Marsch | B2 | marcha | maršs |
| J478797 | reingehen | B2 | entrar | ieiet iekšā |
| J879794 | hinkommen | B2 | chegar lá | nokļūt |
| J942553 | das Koma | B2 | coma | koma |
| J176164 | der Abdruck | B2 | impressão | nospiedums |
| J288405 | die Mission | B2 | missão | misija |
| J487024 | zur | B2 | à | uz (zu + der) |
| J340450 | das Geschrei | B2 | gritaria | kliegšana |
| J699562 | das Komitee | B2 | comité | komiteja |
| J920799 | das Quartier | B2 | alojamento | mītne |
| J970175 | antik | B2 | antigo | antīks |
| J809015 | auffliegen | B2 | ser descubierto | tikt atklātam |
| J873879 | vereinen | B2 | unir | apvienot |
| J854756 | pusten | B2 | soprar | pūst |
| J969978 | der Zwerg | B2 | anão | rūķis |
| J312408 | immerhin | B2 | afinal | tomēr |
| J527380 | moralisch | B2 | moral | morāls |
| J531574 | zerbrechen | B2 | partir-se | saplīst |
| J992361 | lesbisch | B2 | lesbiana | lesbisks |
| J655435 | die Ressource | B2 | recurso | resurss |
| J697455 | apropos | B2 | deixar claro | starp citu |
| J455938 | fesseln | B2 | amarrar | sasiet |
| J431641 | verschaffen | B2 | arranjar | sagādāt |
| J264536 | vorbeischauen | B2 | passar por | ienākt ciemos |
| J237211 | der Ermittler | B2 | investigador | izmeklētājs |
| J789282 | zukommen | B2 | aproximar-se | tuvoties |
| J741274 | der Segen | B2 | bênção | svētība |
| J406292 | vergraben | B2 | enterrar | aprakt |
| J976931 | der Wurm | B2 | minhoca | tārps |
| J513085 | hinweg | B2 | por cima | pāri |
| J187079 | der Psychiater | B2 | psiquiatra | psihiatrs |
| J190977 | anspannen | B2 | tensionar | sasprindzināt |
| J210622 | nirgendwohin | B2 | a lado nenhum | nekur |
| J442500 | der Leutnant | B2 | tenente | leitnants |
| J285962 | englisch | B2 | inglês | angļu |
| J290784 | die Info | B2 | informação | informācija |
| J210974 | der Look | B2 | visual • izskats | izskats |
| J558642 | das Kokain | B2 | cocaína | kokaīns |
| J769747 | der Deal | B2 | negócio | darījums |
| J352612 | der Hit | B2 | êxito | hits |
| J783396 | der Psychopath | B2 | psicopata | psihopāts |
| J707254 | wozu | B2 | para quê | kam |
| J598079 | die Dimension | B2 | dimensão | dimensija |
| J625965 | die Magd | B2 | criada | kalpone |
| J181086 | auftauchen | B2 | aparecer | parādīties |
| J572734 | der Rebell | B2 | rebelde | dumpinieks |
| J772082 | albern | B2 | tolo | muļķīgs |
| J264994 | durchziehen | B2 | levar até ao fim | novest līdz galam |
| J280615 | die Ranch | B2 | rancho | rančo |
| J489838 | aktivieren | B2 | ativar | aktivizēt |
| J135533 | das Turnier | B2 | torneio | turnīrs |
| J161051 | der Krieger | B2 | guerreiro | karotājs |
| J126249 | die Schublade | B2 | gaveta | atvilktne |
| J748053 | loslegen | B2 | começar | ķerties klāt |
| J865508 | der/das Radar | B2 | radar | radars |
| J562206 | die Substanz | B2 | substância | viela |
| J492264 | ohnehin | B2 | de qualquer modo | tā kā tā |
| J240133 | der Yankee | B2 | yanqui | jenkijs |
| J904619 | aufbauen | B2 | construir | uzbūvēt |
| J450418 | der Therapeut | B2 | terapeuta | terapeits |
| J665452 | verdecken | B2 | tapar | aizsegt |
| J408343 | christlich | B2 | cristão | kristīgs |
| J136399 | der Pirat | B2 | pirata | pirāts |
| J245775 | aufbewahren | B2 | guardar | glabāt |
| J517322 | der Jude | B2 | judeu | ebrejs |
| J254703 | der Sektor | B2 | setor • sektors | sektors |
| J650678 | anstarren | B2 | fitar | blenzt |
| J241201 | der Abzug | B2 | dedução | atvilkšana |
| J362573 | tragisch | B2 | trágico | traģisks |
| J285884 | die Kompanie | B2 | companhia | rota |
| J557071 | zufolge | B2 | segundo | saskaņā ar |
| J943625 | der Orden | B2 | condecoração | ordenis |
| J304011 | ausrauben | B2 | assaltar | aplaupīt |
| J646979 | deaktivieren | B2 | desativar | deaktivizēt |
| J625246 | der Prophet | B2 | profeta | pravietis |
| J164576 | der Abgeordneter | B2 | deputado | deputāts |
| J728277 | bluffen | B2 | fazer bluff | blefot |
| J199235 | zueinander | B2 | um ao outro | vienam pret otru |
| J781722 | wiedergutmachen | B2 | reparar | izlabot |
| J643701 | das Profil | B2 | perfil | profils |
| J413140 | der Prinz | B2 | príncipe | princis |
| J186451 | der Junior | B2 | júnior | juniors |
| J890552 | aufsuchen | B2 | visitar | apmeklēt |
| J565756 | der Champion | B2 | campeão | čempions |
| J705378 | zusammenbrechen | B2 | desmoronar-se | sabrukt |
| J282710 | die Sirene | B2 | sirene | sirēna |
| J537434 | hierhin | B2 | para aqui | šurp |
| J286035 | plagen | B2 | revistar | mocīt |
| J428915 | wiedererkennen | B2 | reconhecer | atpazīt |
| J826931 | der Angreifer | B2 | atacante | uzbrucējs |
| J837416 | doof | B2 | parvo | stulbs |
| J707386 | der Liebhaber | B2 | amante | mīlētājs |
| J897215 | das Timing | B2 | timing | laika izvēle |
| J567041 | ausleihen | B2 | pedir emprestado | aizņemties |
| J894866 | das Motiv | B2 | motivo | motīvs |
| J139134 | fies | B2 | malvado | nejauks |
| J951966 | der Altar | B2 | altar | altāris |
| J556485 | eigenartig | B2 | peculiar | savāds |
| J871989 | der Knabe | B2 | rapaz | zēns |
| J695777 | massiv | B2 | maciço | masīvs |
| J529544 | quietschen | B2 | chiar | čīkstēt |
| J643636 | auflegen | B2 | desligar | nolikt klausuli |
| J240918 | taugen | B2 | prestar | derēt |
| J103029 | engagieren | B2 | contratar | angažēt |
| J824252 | der Ritter | B2 | cavaleiro | bruņinieks |
| J885886 | nochmal | B2 | outra vez | vēlreiz |
| J307522 | der Kommissar | B2 | comissário | komisārs |
| J270566 | die Bestie | B2 | besta | zvērs |
| J317964 | das Attentat | B2 | atentado | atentāts |
| J783925 | die Formel | B2 | fórmula | formula |
| J386947 | provozieren | B2 | provocar | provocēt |
| J683638 | definitiv | B2 | definitivamente | noteikti |
| J354089 | wobei | B2 | sendo que | pie kam |
| J725076 | das Casino | B2 | casino | kazino |
| J908737 | das Anzeichen | B2 | sinal | pazīme |
| J519158 | aufteilen | B2 | dividir | sadalīt |
| J375602 | der Pudel | B2 | caniche | pūdelis |
| J578466 | betreten | B2 | entrar em | ieiet |
| J919293 | hinrichten | B2 | executar | sodīt ar nāvi |
| J869115 | anschreien | B2 | gritar com | uzkliegt |
| J409786 | weiterleben | B2 | continuar a viver | dzīvot tālāk |
| J557891 | besoffen | B2 | bêbado | piedzēries |
| J935974 | staatlich | B2 | estatal | valsts |
| J757169 | das Ego | B2 | agarrar-se | ego |
| J153131 | schwedisch | B2 | sueco | zviedru |
| J902681 | bewaffnen | B2 | armar | apbruņot |
| J415875 | vormachen | B2 | mostrar | parādīt priekšā |
| J941147 | das Set | B2 | conjunto | komplekts |
| J439626 | hilfreich | B2 | útil | noderīgs |
| J118981 | weitermachen | B2 | continuar | turpināt |
| J714780 | der Dollar | B2 | dólar | dolārs |
| J446730 | der Segen | B2 | acontecer | svētība |
| J848889 | loswerden | B2 | livrar-se de | tikt vaļā |
| J968905 | anvertrauen | B2 | confiar | uzticēt |
| J446121 | beeindrucken | B2 | impressionar | atstāt iespaidu |
| J867813 | verflucht | B2 | maldito | nolādēts |
| J308147 | rauslassen | B2 | deixar sair | izlaist ārā |
| J552751 | die Zelle | B2 | cela | kamera |
| J642130 | weggehen | B2 | ir-se embora | aiziet |
| J613519 | der Gouverneur | B2 | governador | gubernators |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J330860 | die Heirat | B2 | casamento | laulības |
| J508271 | heulen | B2 | chorar | raudāt |
| J559533 | das Anwesen | B2 | propriedade | muiža |
| J749688 | derzeit | B2 | atualmente | pašlaik |
| J406714 | infizieren | B2 | infetar | inficēt |
| J204750 | zusammenarbeiten | B2 | colaborar | sadarboties |
| J461930 | der Herzog | B2 | duque | hercogs |
| J423525 | der Jeep | B2 | jipe | džips |
| J617786 | fertigmachen | B2 | acabar | pabeigt |
| J366653 | die Parade | B2 | desfile | parāde |
| J700388 | lesbisch | B2 | lésbica | lesbisks |
| J820602 | misstrauisch | B2 | desconfiado | neuzticīgs |
| J540794 | technisch | B2 | técnico | tehnisks |
| J186417 | vorfahren | B2 | parar à frente | piebraukt |
| J101901 | der Kater | B2 | gato macho | runcis |
| J579081 | das Echo | B2 | eco | atbalss |
| J564695 | der Eindringling | B2 | astronauta | iebrucējs |
| J328773 | der Football | B2 | futebol americano | amerikāņu futbols |
| J708152 | die Klippe | B2 | falésia | klints |
| J478359 | klassisch | B2 | clássico | klasisks |
| J674625 | runter | B2 | para baixo | lejā |
| J361458 | abgefahren | B2 | espetacular | traks (sarunvalodā) |
| J415014 | heimkommen | B2 | voltar para casa | pārnākt mājās |
| J588231 | offenbaren | B2 | revelar | atklāt |
| J416079 | die Suite | B2 | suíte | luksusnumurs |
| J865363 | der Diamant | B2 | diamante | dimants |
| J852810 | hurra | B2 | viva | urā |
| J615645 | wovor | B2 | de quê | no kā |
| J626812 | egoistisch | B2 | egoísta | egoistisks |
| J357209 | das Universum | B2 | universo | Visums |
| J649870 | die Meile | B2 | milha | jūdze |
| J728749 | der Knast | B2 | choldra | cietums |
| J966567 | der Kommunist | B2 | comunista | komunists |
| J670244 | der Engel | B2 | anjo | eņģelis |
| J556983 | besorgt | B2 | preocupado • norūpējies | norūpējies |
| J767350 | das Meeting | B2 | reunião | sanāksme |
| J404816 | spendieren | B2 | pagar | izmaksāt |
| J474250 | die Wut | B2 | raiva | niknums |
| J898239 | die Suche | B2 | procura | meklēšana |
| J216390 | adoptieren | B2 | adotar | adoptēt |
| J262235 | dastehen | B2 | estar ali | stāvēt |
| J915035 | anfassen | B2 | tocar | pieskarties |
| J134851 | womit | B2 | com quê | ar ko |
| J996608 | vertreiben | B2 | expulsar | padzīt |
| J624030 | der/das Safe | B2 | cofre | seifs |
| J446021 | die Kommode | B2 | cómoda | kumode |
| J612196 | die Statue | B2 | estátua | statuja |
| J845658 | ungern | B2 | de má vontade | negribīgi |
| J813578 | das Kompliment | B2 | elogio | kompliments |
| J479544 | rausgehen | B2 | sair | iziet ārā |
| J597662 | die Veranda | B2 | varanda | veranda |
| J698006 | der Papa | B2 | papá | tētis |
| J765053 | festnehmen | B2 | prender | aizturēt |
| J671832 | anonym | B2 | anónimo | anonīms |
| J924350 | die Autopsie | B2 | autópsia | autopsija |
| J602600 | hoffnungslos | B2 | desesperado | bezcerīgs |
| J959180 | die Uhrzeit | B2 | hora | pulksteņa laiks |
| J320888 | der Henker | B2 | carrasco | bende |
