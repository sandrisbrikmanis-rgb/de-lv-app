# UZDEVUMS: čehu (CS) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/cs.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — ČEHU (CS).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Pirmais burts lielais (Kočka, Dobrý, Koupit). Darbības vārds — nenoteiksme. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J852792 | der Geburtsort | A1 | Místo narození | dzimšanas vieta |
| J428604 | buchstabieren | A1 | Hláskovat | nosaukt pa burtiem |
| J133105 | hallo | A1 | Ahoj | sveiki |
| J215667 | mitkommen | A1 | Jít s | nākt līdzi |
| J765439 | daneben | A1 | Vedle | blakus |
| J744032 | der Hausmann | A1 | Muž v domácnosti | mājsaimnieks |
| J548538 | der Mexikaner | A1 | Mexičan | meksikānis |
| J136644 | die Ehefrau | A1 | Manželka | sieva |
| J907405 | das Geburtsjahr | A1 | Rok narození | dzimšanas gads |
| J452797 | geschlossen | A1 | Zavřeno | slēgts |
| J319544 | die Wohnung | A1 | Byt | dzīvoklis |
| J539094 | wohnen | A1 | Bydlet | dzīvot |
| J351819 | die Finnin | A1 | Finka | soma |
| J770300 | die Ansage | A1 | Hlášení | paziņojums |
| J214284 | ankreuzen | A1 | Zaškrtnout | atzīmēt ar krustiņu |
| J856579 | die Fahrkarte | A1 | Jízdenka | braukšanas biļete |
| J852149 | geöffnet | A1 | Otevřeno | atvērts |
| J445609 | die Durchsage | A1 | Hlášení z reproduktoru | paziņojums pa skaļruni |
| J645343 | das Ausland | A1 | Zahraničí | ārzemes |
| J309368 | der Ausländer | A1 | Cizinec | ārzemnieks |
| J365658 | der/die Deutsche | A1 | Němec | vācietis |
| J894764 | später | A1 | Později | vēlāk |
| J131768 | die Freizeit | A1 | Volný čas | brīvais laiks |
| J209741 | möchten | A1 | Chtít | vēlēties |
| J876687 | die Hausaufgabe | A1 | Domácí úkol | mājasdarbs |
| J472972 | das Fahrrad | A1 | Jízdní kolo | velosipēds |
| J705941 | ausfüllen | A1 | Vyplnit | aizpildīt |
| J697329 | plus | A1 | Plus | plus |
| J246227 | ausmachen | A1 | Vypnout | izslēgt |
| J201471 | der Arbeitsplatz | A1 | Pracoviště | darbavieta |
| J222427 | der Ausflug | A1 | wycieczka | ekskursija |
| J492641 | kriegen | A1 | Dostat | dabūt |
| J672675 | man | A1 | Člověk | (vispārīgs teikuma priekšmets) |
| J208959 | die Entschuldigung | A1 | Omluva | atvainošanās |
| J208571 | der/die Deutsche | A1 | Němec • vācietis | vācietis |
| J994620 | das Frühjahr | A1 | Jaro | pavasaris |
| J886569 | einkaufen | A1 | Nakupovat | iepirkties |
| J744987 | wohin | A1 | Kam | uz kurieni |
| J803947 | mitbringen | A1 | Přinést | atnest līdzi |
| J358267 | das Hobby | A1 | Koníček • hobijs | hobijs |
| J652196 | das Baby | A1 | Miminko | zīdainis |
| J105416 | die Praxis | A1 | Ordinace • ārsta prakse | ārsta prakse |
| J634811 | die Auskunft | A1 | Informace | uzziņa |
| J383888 | zahlen | A1 | Platit | maksāt |
| J974370 | minus | A1 | Minus | mīnus |
| J108770 | duschen | A1 | Sprchovat se | iet dušā |
| J866574 | überweisen | A1 | Převést | pārskaitīt |
| J733658 | der Verkäufer | A1 | Prodavač | pārdevējs |
| J917639 | die Aussage | A1 | Výpověď | apgalvojums |
| J320478 | der Ausgang | A1 | Východ | izeja |
| J489588 | der Finne | A1 | Fin | soms |
| J221738 | das Einzelzimmer | A1 | Jednolůžkový pokoj | vienvietīgs numurs |
| J100579 | das Praktikum | A1 | Praxe | prakse |
| J224017 | das Wort | A1 | Slovo | vārds |
| J299797 | danke | A1 | Děkuji | paldies |
| J424486 | das Studium | A1 | Studium | studijas |
| J890787 | der Ehemann | A1 | Manžel | vīrs |
| J863760 | die Woche | A1 | Týden | nedēļa |
| J546003 | der Vermieter | A1 | Pronajímatel | izīrētājs |
| J987091 | der Opa | A1 | Dědeček | vectētiņš |
| J825362 | die Disco | A1 | Diskotéka | diskotēka |
| J563839 | Deutschland | A1 | Německo | Vācija |
| J547977 | Mexiko | A1 | Mexiko | Meksika |
| J399395 | abfliegen | A1 | Odletět | izlidot |
| J254906 | die Papiere | A1 | Doklady | dokumenti |
| J403803 | woher | A1 | Odkud | no kurienes |
| J211177 | das Doppelzimmer | A1 | Dvoulůžkový pokoj | divvietīgs numurs |
| J882383 | die Praxis | A1 | Ordinace | ārsta prakse |
| J802931 | wir | A1 | My | mēs |
| J347657 | circa | A1 | Asi | apmēram |
| J586554 | der Familienname | A1 | Příjmení | uzvārds |
| J755882 | Finnland | A1 | Finsko | Somija |
| J217559 | der Türke | A1 | Turek | turks |
| J819433 | die Oma | A1 | Babička | vecmāmiņa |
| J355865 | die Zeitung | A1 | Noviny | avīze |
| J667934 | das Hobby | A1 | Koníček | hobijs |
| J907052 | wunderbar | A1 | Nádherný | brīnišķīgs |
| J348478 | tschüss | A1 | Ahoj | atā |
| J345943 | der Ausflug | A1 | Výlet | ekskursija |
| J343585 | der Test | A1 | Test | tests |
| J695419 | das Apartment | A1 | Apartmán | apartaments |
| J730425 | der/die Erwachsene | A1 | Dospělý | pieaugušais |
| J716773 | aussehen | A1 | Vypadat | izskatīties |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J200020 | der Umzug | A2 | Stěhování | pārcelšanās |
| J127610 | der Sportplatz | A2 | Hřiště | sporta laukums |
| J522490 | der Witz | A2 | Vtip | joks |
| J862743 | blöd | A2 | Hloupý | stulbs |
| J858560 | vorher | A2 | Předtím | iepriekš |
| J248830 | der Arbeitstag | A2 | Pracovní den | darbdiena |
| J786710 | der/das Blog | A2 | Blog | blogs |
| J803555 | das Produkt | A2 | Výrobek | produkts |
| J733443 | sympathisch | A2 | Sympatický | simpātisks |
| J439328 | der Supermarkt | A2 | Supermarket | lielveikals |
| J520212 | die Gabel | A2 | Vidlička | dakša |
| J779609 | der Zettel | A2 | Lístek | zīmīte |
| J266169 | diskutieren | A2 | Diskutovat | diskutēt |
| J433758 | Österreich | A2 | Rakousko | Austrija |
| J612473 | das Tablet | A2 | Detektivka | planšetdators |
| J745634 | die Süßigkeiten | A2 | Sladkosti | saldumi |
| J682529 | der Techniker | A2 | Technik | tehniķis |
| J833039 | die Fundsachen | A2 | Ztráty a nálezy | atrastās mantas |
| J237010 | super | A2 | Super | lielisks |
| J431151 | basteln | A2 | Kutit | meistarot |
| J622398 | wenigstens | A2 | Alespoň | vismaz |
| J623171 | zeigen | A2 | Ukázat | rādīt |
| J169034 | surfen | A2 | Surfovat | sērfot |
| J853881 | die Reinigung | A2 | Čistírna | ķīmiskā tīrītava |
| J724772 | montags | A2 | V pondělí | pirmdienās |
| J901143 | planen | A2 | Plánovat | plānot |
| J478354 | der Tipp | A2 | Tip | padoms |
| J862833 | raus | A2 | Ven | ārā |
| J852020 | preiswert | A2 | Levný | izdevīgs |
| J553595 | das Zelt | A2 | Stan | telts |
| J302638 | der Rundgang | A2 | Prohlídka | apskates gājiens |
| J626300 | außer | A2 | Kromě | izņemot |
| J498671 | als | A2 | Jako | kā |
| J146466 | der Auszubildender | A2 | Učeň | māceklis |
| J100382 | fotografieren | A2 | Fotografovat | fotografēt |
| J360754 | der/das Link | A2 | Odkaz | saite |
| J696718 | beantworten | A2 | Odpovědět | atbildēt |
| J143386 | der Mechaniker | A2 | Příští | mehāniķis |
| J234493 | typisch | A2 | Typický | tipisks |
| J497840 | die Baustelle | A2 | Staveniště | būvlaukums |
| J796130 | das Rezept | A2 | Recept | recepte |
| J333903 | das Team | A2 | Tým | komanda |
| J482704 | die Verspätung | A2 | Zpoždění | kavēšanās |
| J803202 | leidtun | A2 | ľutovať | būt žēl |
| J402343 | ausruhen | A2 | Odpočinout si | atpūsties |
| J741307 | der Winter | A2 | Zima • ziema | ziema |
| J101356 | die Ermäßigung | A2 | Sleva | atlaide |
| J895690 | ausgeben | A2 | Utratit | tērēt |
| J808346 | der Österreicher | A2 | Rakušan | austrietis |
| J606433 | dienstags | A2 | V úterý | otrdienās |
| J121282 | der Winter | A2 | Zima | ziema |
| J238091 | die Zahl | A2 | Číslo | skaitlis |
| J459099 | die Ausbildung | A2 | Vzdělání | izglītība |
| J715339 | der Mechaniker | A2 | Mechanik | mehāniķis |
| J479674 | der Name | A2 | Jméno | vārds (personas) |
| J414261 | außer | A2 | okrem | izņemot |
| J352162 | die Kenntnisse | A2 | Znalosti | zināšanas |
| J571812 | wirklich | A2 | Opravdu | tiešām |
| J274881 | der Stadtplan | A2 | Plán města | pilsētas plāns |
| J791544 | vorn | A2 | Vpředu | priekšā |
| J765602 | freitags | A2 | V pátek | piektdienās |
| J176421 | witzig | A2 | Vtipný | asprātīgs |
| J124522 | online | A2 | Online | tiešsaistē |
| J269267 | mittwochs | A2 | Ve středu | trešdienās |
| J213447 | auspacken | A2 | Vybalit | izsaiņot |
| J479336 | das Radio | A2 | Rádio | radio |
| J416786 | der Polizist | A2 | Policista | policists |
| J326830 | sonntags | A2 | V neděli | svētdienās |
| J504330 | romantisch | A2 | Romantický | romantisks |
| J155180 | das Quiz | A2 | Kvíz | viktorīna |
| J358306 | der Wunsch | A2 | Přání | vēlēšanās |
| J757586 | das Poster | A2 | Plakát | plakāts |
| J274321 | die Ahnung | A2 | Tušení | nojauta |
| J510476 | viermal | A2 | Čtyřikrát | četras reizes |
| J448471 | das Schlafzimmer | A2 | Ložnice | guļamistaba |
| J470239 | der Motorroller | A2 | Skútr | motorollers |
| J317328 | sportlich | A2 | Sportovní | sportisks |
| J227369 | Europa | A2 | Evropa | Eiropa |
| J331631 | die Grippe | A2 | Chřipka | gripa |
| J920043 | die Zeitschrift | A2 | Časopis | žurnāls |
| J306381 | ausgehen | A2 | Jít ven | iziet (izklaidēties) |
| J875318 | die Wurst | A2 | Klobása | desa |
| J401267 | luxemburgisch | A2 | Lucemburský | luksemburgiešu |
| J854039 | der Luxemburger | A2 | Lucemburčan | luksemburgietis |
| J559620 | leidtun | A2 | Litovat | būt žēl |
| J281384 | die Wolke | A2 | Mrak | mākonis |
| J464286 | der Hamburger | A2 | Hamburger | hamburgers |
| J369863 | der Angestellter | A2 | Zaměstnanec | darbinieks |
| J566020 | buchen | A2 | Rezervovat | rezervēt |
| J173371 | das Taschengeld | A2 | Kapesné | kabatas nauda |
| J466592 | nächste | A2 | Příští | nākamais |
| J282745 | die Nudel | A2 | Nudle | nūdele |
| J360153 | beenden | A2 | Ukončit | pabeigt |
| J721346 | das Wohnzimmer | A2 | Obývací pokoj • dzīvojamā istaba | dzīvojamā istaba |
| J250772 | aufregend | A2 | Vzrušující | aizraujošs |
| J895479 | hoffentlich | A2 | Snad | cerams |
| J248618 | stressig | A2 | Stresující | saspringts |
| J456885 | der Babysitter | A2 | Chůva | aukle |
| J900851 | das Festival | A2 | Festival | festivāls |
| J585402 | das Projekt | A2 | Projekt | projekts |
| J329998 | der Fahrplan | A2 | Jízdní řád | kustības saraksts |
| J806824 | wünschen | A2 | Přát | vēlēt |
| J554720 | das Tablet | A2 | Tablet | planšetdators |
| J930494 | der/das Laptop | A2 | Notebook | klēpjdators |
| J996877 | die Geldbörse | A2 | Peněženka | maks |
| J976207 | das Konzert | A2 | Koncert | koncerts |
| J681732 | fantastisch | A2 | Fantastický | fantastisks |
| J215892 | kontrollieren | A2 | Kontrolovat | pārbaudīt |
| J426964 | der Fotoapparat | A2 | Fotoaparát | fotoaparāts |
| J173216 | komisch | A2 | Divný | dīvains |
| J425324 | österreichisch | A2 | Rakouský | austriešu |
| J631354 | das Zentrum | A2 | Centrum | centrs |
| J405939 | der Krankenpfleger | A2 | Zdravotní bratr | medbrālis |
| J816102 | samstags | A2 | V sobotu | sestdienās |
| J299760 | der Zahn | A2 | Zub | zobs |
| J616429 | der Handwerker | A2 | Řemeslník | amatnieks |
| J577004 | der Star | A2 | Hvězda | zvaigzne |
| J575374 | der Krimi | A2 | Detektivka | detektīvfilma |
| J183682 | nebenan | A2 | Vedle | blakus |
| J337900 | Luxemburg | A2 | Lucembursko | Luksemburga |
| J300422 | der Schweizer | A2 | Švýcar | šveicietis |
| J823086 | der Ehepartner | A2 | Manžel | laulātais draugs |
| J750176 | das Stockwerk | A2 | Patro | stāvs |
| J954600 | das Wohnzimmer | A2 | Obývací pokoj | dzīvojamā istaba |
| J836144 | donnerstags | A2 | Ve čtvrtek | ceturtdienās |
| J559901 | schweizerisch | A2 | Švýcarský | šveiciešu |
| J890477 | die Suppe | A2 | Polévka | zupa |
| J185551 | der Workshop | A2 | Workshop | darbnīca |
| J543103 | die Ampel | A2 | Semafor | luksofors |
| J722103 | renovieren | A2 | Renovovat | remontēt |
| J220343 | chatten | A2 | Chatovat | čatot |
| J392138 | der Club | A2 | Klub | klubs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J951862 | der Faktor | B1 | Faktor | faktors |
| J420331 | anschaffen | B1 | Pořídit | iegādāties |
| J926238 | inklusive | B1 | Včetně | ieskaitot |
| J366354 | die Unterstützung | B1 | Podpora | atbalsts |
| J646900 | nützen | B1 | Být k užitku | noderēt |
| J463981 | das Girokonto | B1 | Běžný účet | norēķinu konts |
| J661357 | die Broschüre | B1 | Brožura | brošūra |
| J750213 | die Fachfrau | B1 | Odbornice | speciāliste |
| J975753 | statistisch | B1 | Statistický | statistisks |
| J101116 | der Metzger | B1 | Řezník | miesnieks |
| J715017 | die Fantasie | B1 | Fantazie | fantāzija |
| J920922 | das Suchtmittel | B1 | Návyková látka | atkarību izraisoša viela |
| J588247 | minimal | B1 | Minimální | minimāls |
| J939824 | interkulturell | B1 | Interkulturní | starpkultūru |
| J104694 | garantieren | B1 | Zaručit | garantēt |
| J288342 | die Wissenschaft | B1 | Věda | zinātne |
| J493807 | der Snack | B1 | Svačina | uzkoda |
| J720957 | die Software | B1 | Software | programmatūra |
| J357617 | der Minister | B1 | Ministr | ministrs |
| J155586 | der Moderator | B1 | Moderátor | vadītājs (raidījuma) |
| J779268 | der Hausmeister | B1 | Domovník | apsaimniekotājs |
| J564208 | der Ausdruck | B1 | Výraz | izteiciens |
| J673535 | Wunder | B1 | Zázrak | brīnums |
| J435623 | die Umfrage | B1 | Průzkum • aptauja | aptauja |
| J633281 | der/das Terminal | B1 | Terminál | terminālis |
| J906356 | selber | B1 | Sám | pats |
| J152681 | die Couch | B1 | Gauč | dīvāns |
| J880694 | hinterher | B1 | Potom | pēc tam |
| J515177 | schminken | B1 | Líčit se | grimēties |
| J700935 | die Zutaten | B1 | Přísady | sastāvdaļas |
| J363995 | viertens | B1 | Za čtvrté | ceturtkārt |
| J238141 | die Verabredung | B1 | Schůzka | tikšanās |
| J405853 | ansprechen | B1 | Oslovit | uzrunāt |
| J825616 | betreuen | B1 | Pečovat | aprūpēt |
| J354213 | die Besprechung | B1 | Porada | apspriede |
| J439188 | das Kraftfahrzeug | B1 | Motorové vozidlo | mehāniskais transportlīdzeklis |
| J409579 | der Kopierer | B1 | Kopírka | kopētājs |
| J831092 | die Überzeugung | B1 | Přesvědčení | pārliecība |
| J946660 | das Kraftfahrzeug | B1 | pojazd mechaniczny | mehāniskais transportlīdzeklis |
| J430622 | zentral | B1 | Centrální | centrāls |
| J773747 | die Unterhaltung | B1 | Rozhovor | saruna |
| J102987 | gucken | B1 | Koukat | skatīties |
| J490268 | maximal | B1 | Maximálně | maksimāli |
| J840117 | das Taschentuch | B1 | Kapesník | kabatlakats |
| J691122 | der Kunststoff | B1 | Plast | plastmasa |
| J596667 | zelten | B1 | Stanovat | dzīvot teltī |
| J561616 | der Pfleger | B1 | Ošetřovatel | kopējs |
| J821841 | strafbar | B1 | Trestný | sodāms |
| J285611 | normalerweise | B1 | Obvykle | parasti |
| J990486 | hochladen | B1 | Nahrát | augšupielādēt |
| J675258 | anhaben | B1 | Mít na sobě | būt mugurā |
| J795663 | der Akku | B1 | Baterie | akumulators |
| J111916 | zählen | B1 | Počítat | skaitīt |
| J659127 | konsumieren | B1 | Konzumovat | patērēt |
| J306297 | die Planung | B1 | Plánování | plānošana |
| J263841 | violett | B1 | Rozvedený | violets |
| J959170 | korrigieren | B1 | Opravit | labot |
| J807446 | das Lexikon | B1 | Encyklopedie | enciklopēdija |
| J873376 | entsorgen | B1 | Zlikvidovat | utilizēt |
| J596081 | wohl | B1 | Asi | laikam |
| J153753 | der Bundespräsident | B1 | prezydent federalny | federālais prezidents |
| J301890 | die Distanz | B1 | Vzdálenost | attālums |
| J801240 | salzig | B1 | Slaný | sāļš |
| J214614 | zukünftig | B1 | Budoucí | nākotnes |
| J746068 | absolut | B1 | Absolutně | absolūti |
| J766792 | der Lift | B1 | výťah | lifts |
| J378452 | die Teilzeit | B1 | Částečný úvazek | nepilna slodze |
| J550265 | der Antwortbogen | B1 | Záznamový arch | atbilžu lapa |
| J859208 | die Vermittlung | B1 | Zprostředkování | starpniecība |
| J344748 | der Hersteller | B1 | Student | ražotājs |
| J647959 | der Tourismus | B1 | Cestovní ruch | tūrisms |
| J637462 | der Zeuge | B1 | Svědek | liecinieks |
| J877663 | finanziell | B1 | Finanční | finansiāls |
| J812186 | das Tennis | B1 | Tenis | teniss |
| J470721 | die Klassenarbeit | B1 | Písemka | kontroldarbs |
| J187488 | zugehen | B1 | Dít se | notikt |
| J234442 | der Bundespräsident | B1 | Spolkový prezident | federālais prezidents |
| J656815 | ausdrucken | B1 | Vytisknout | izdrukāt |
| J535375 | vormittags | B1 | Dopoledne | priekšpusdienā |
| J285669 | spüren | B1 | Cítit | sajust |
| J192888 | der/die Studierende | B1 | Student | students |
| J418341 | die Schulden | B1 | Dluhy | parādi |
| J967230 | das Modul | B1 | Modul | modulis |
| J163394 | feststehen | B1 | Být jistý | būt noteiktam |
| J580222 | außen | B1 | Venku | ārpusē |
| J601781 | die Rufnummer | B1 | Telefonní číslo | tālruņa numurs |
| J691702 | der Sozialarbeiter | B1 | Sociální pracovník | sociālais darbinieks |
| J732939 | der Bürgermeister | B1 | Starosta | mērs |
| J347140 | kaputtmachen | B1 | Rozbít | salauzt |
| J941692 | das Jahrtausend | B1 | Tisíciletí | gadu tūkstotis |
| J200078 | die Metropole | B1 | Metropole | metropole |
| J621188 | die Zweitsprache | B1 | Druhý jazyk | otrā valoda |
| J476400 | das Waschmittel | B1 | Prací prášek | mazgāšanas līdzeklis |
| J357295 | theoretisch | B1 | Teoretický | teorētisks |
| J507137 | auseinander | B1 | Od sebe | šķirti |
| J990174 | die Sauce | B1 | Omáčka | mērce |
| J298192 | der Schreck | B1 | Úlek | izbīlis |
| J503325 | anerkennen | B1 | Uznat | atzīt |
| J413668 | der Wissenschaftler | B1 | Vědec | zinātnieks |
| J488377 | die Zahnbürste | B1 | zubná kefka | zobu birste |
| J957256 | genehmigen | B1 | Schválit | atļaut |
| J936715 | ausrichten | B1 | Vyřídit | nodot (ziņu) |
| J980616 | die Steckdose | B1 | Tradice | kontaktligzda |
| J999443 | die Unterlagen | B1 | Podklady | dokumenti |
| J474798 | die Milliarde | B1 | Miliarda | miljards |
| J446707 | der Wohnort | B1 | Bydliště | dzīvesvieta |
| J975990 | live | B1 | Živě | tiešraidē |
| J657963 | die Reportage | B1 | Reportáž | reportāža |
| J359410 | worüber | B1 | O čem | par ko |
| J833249 | das Dessert | B1 | Dezert | deserts |
| J838898 | das Haustier | B1 | Domácí zvíře | mājdzīvnieks |
| J149000 | gewöhnt | B1 | Hostinský | pieradis |
| J536858 | das Forum | B1 | Fórum | forums |
| J270231 | der Einfall | B1 | Nápad | ideja |
| J957097 | das Amt | B1 | Úřad | iestāde |
| J884806 | die Qualifikation | B1 | Kvalifikace | kvalifikācija |
| J214301 | die Präsentation | B1 | Prezentace | prezentācija |
| J973352 | der Übersetzer | B1 | Překladatel | tulkotājs |
| J940843 | der Einbruch | B1 | Vloupání | ielaušanās |
| J922379 | die Versichertenkarte | B1 | Kartička pojištěnce | apdrošināšanas karte |
| J713921 | die Zange | B1 | Kleště | knaibles |
| J604769 | hinweisen | B1 | upozorniť | norādīt |
| J800029 | die Badewanne | B1 | Vana | vanna |
| J258990 | die Halbpension | B1 | Polopenze | pusiepansija |
| J372936 | voraussichtlich | B1 | Předpokládaný | paredzams |
| J535299 | twittern | B1 | Tweetovat | tvītot |
| J141633 | türkisch | B1 | Turecký | turku |
| J492441 | das Mobiltelefon | B1 | Mobilní telefon | mobilais tālrunis |
| J734999 | die Grafik | B1 | Grafika | grafika |
| J889203 | die Biologie | B1 | Biologie | bioloģija |
| J213541 | das Verständnis | B1 | Porozumění | sapratne |
| J411683 | abonnieren | B1 | Předplatit si | abonēt |
| J507631 | das Hühnchen | B1 | Kuře | cālis |
| J675492 | bloggen | B1 | Blogovat | rakstīt blogu |
| J566294 | zuständig | B1 | Příslušný | atbildīgs |
| J933458 | der Umweltschutz | B1 | Ochrana životního prostředí | vides aizsardzība |
| J744662 | das Abo | B1 | Předplatné | abonements |
| J783690 | flexibel | B1 | Flexibilní | elastīgs |
| J505551 | virtuell | B1 | Virtuální | virtuāls |
| J996666 | kopieren | B1 | Kopírovat | kopēt |
| J703399 | der Fachmann | B1 | Odborník | speciālists |
| J410480 | ukrainisch | B1 | Ukrajinský | ukraiņu |
| J718783 | die Rückmeldung | B1 | Zpětná vazba | atgriezeniskā saite |
| J135300 | einzahlen | B1 | Vložit | iemaksāt |
| J386258 | sinnvoll | B1 | Smysluplný | jēgpilns |
| J741447 | operieren | B1 | Statistický | operēt |
| J191913 | der Betreuer | B1 | Pečovatel | aprūpētājs |
| J199378 | die Gitarre | B1 | Kytara | ģitāra |
| J836648 | der Song | B1 | Píseň | dziesma |
| J177887 | die Arbeitsstelle | B1 | Pracovní místo | darbavieta |
| J641241 | der Kursleiter | B1 | Lektor | kursa vadītājs |
| J683563 | fair | B1 | Férový | godīgs |
| J672381 | verschmutzen | B1 | Znečistit | piesārņot |
| J518549 | der Verbrecher | B1 | Zločinec | noziedznieks |
| J496903 | das Prost | B1 | Na zdraví | prieka! |
| J119374 | hochladen | B1 | nahrať | augšupielādēt |
| J378917 | die Wunde | B1 | Rána | brūce |
| J355780 | die Zustimmung | B1 | Souhlas | piekrišana |
| J699045 | aufwachen | B1 | Probudit se • pamosties | pamosties |
| J804623 | die Begründung | B1 | Zdůvodnění | pamatojums |
| J103286 | die Überweisung | B1 | Převod | pārskaitījums |
| J829511 | die DVD | B1 | DVD | DVD |
| J785584 | die Zutaten | B1 | Odpadnout | sastāvdaļas |
| J868811 | jeweils | B1 | Vždy | katrreiz |
| J676056 | die Umfrage | B1 | Průzkum | aptauja |
| J169633 | der Tagesablauf | B1 | Denní program | dienas kārtība |
| J950210 | der Lift | B1 | Výtah | lifts |
| J813589 | der Geldautomat | B1 | Bankomat | bankomāts |
| J880092 | wirken | B1 | Působit | iedarboties |
| J537798 | Tierpark | B1 | Zoologická zahrada | zooloģiskais dārzs |
| J301719 | die Fußgängerzone | B1 | Pěší zóna | gājēju zona |
| J887262 | chic | B1 | Elegantní | elegants |
| J897024 | die Kommunikation | B1 | Komunikace | saziņa |
| J993085 | die Diskothek | B1 | Diskotéka | diskotēka |
| J355088 | die Akademie | B1 | Akademie | akadēmija |
| J454009 | worum | B1 | O co | par ko |
| J498646 | die Erholung | B1 | Zotavení | atpūta |
| J767021 | präsentieren | B1 | Prezentovat | prezentēt |
| J142201 | der Pinguin | B1 | Tučňák | pingvīns |
| J738997 | die Entlassung | B1 | Propuštění | atlaišana |
| J399779 | die Erhöhung | B1 | Zvýšení | paaugstinājums |
| J150501 | die Forschung | B1 | Výzkum | pētniecība |
| J881555 | die Tastatur | B1 | Klávesnice | tastatūra |
| J593100 | vorhin | B1 | Před chvílí | nupat |
| J849216 | der Protest | B1 | Protest | protests |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J638112 | pauschal | B1 | Paušální | kopumā |
| J745462 | die Mobilität | B1 | Mobilita | mobilitāte |
| J186957 | der Nationalfeiertag | B1 | Státní svátek | valsts svētki |
| J716520 | der Nationalfeiertag | B1 | Státní svátek • valsts svētki | valsts svētki |
| J942711 | der Ingenieur | B1 | Inženýr | inženieris |
| J152789 | zerstören | B1 | Zničit | iznīcināt |
| J689464 | die Zahnbürste | B1 | Zubní kartáček | zobu birste |
| J539477 | national | B1 | Národní | nacionāls |
| J149079 | wahnsinnig | B1 | Šílený | traks |
| J401396 | anzeigen | B1 | Udat | ziņot (policijai) |
| J464916 | die Aushilfe | B1 | Výpomoc | palīgstrādnieks |
| J623048 | die Infektion | B1 | Infekce | infekcija |
| J945370 | ausschließen | B1 | Vyloučit | izslēgt |
| J754993 | das Alphabet | B1 | Abeceda | alfabēts |
| J156140 | die Zeichnung | B1 | Kresba | zīmējums |
| J959325 | das Cola | B1 | Kola | kola |
| J968440 | das Golfspiel | B1 | Hra golfu | golfa spēle |
| J928197 | die Wirkung | B1 | Účinek | iedarbība |
| J212352 | bloggen | B1 | blogovať | rakstīt blogu |
| J427592 | die Einzahlung | B1 | Vklad | iemaksa |
| J718598 | zuschauen | B1 | Přihlížet | skatīties |
| J327214 | vergnügt | B1 | Veselý | jautrs |
| J411989 | verpflegen | B1 | Stravovat | ēdināt |
| J663436 | das Verkehrszeichen | B1 | Dopravní značka | ceļa zīme |
| J519402 | ernsthaft | B1 | Vážný | nopietns |
| J141254 | hupen | B1 | Troubit | taurēt |
| J810200 | einschließlich | B1 | Včetně | ieskaitot |
| J856178 | Ukraine | B1 | Ukrajina | Ukraina |
| J947423 | die Tradition | B1 | Tradice | tradīcija |
| J527313 | dekorieren | B1 | Dekorovat | dekorēt |
| J669344 | ausreichend | B1 | Dostatečný | pietiekams |
| J194266 | die Bestätigung | B1 | Potvrzení | apstiprinājums |
| J494886 | der Elefant | B1 | Slon | zilonis |
| J887146 | die Nachhilfe | B1 | Doučování | privātstundas |
| J896419 | der Friede | B1 | Mír | miers |
| J924619 | die Berufsschule | B1 | Odborná škola | arodskola |
| J439241 | die Wanderung | B1 | Túra | pārgājiens |
| J339530 | die Zahlung | B1 | Platba | maksājums |
| J843149 | die Betriebsrätin | B1 | Členka podnikové rady | uzņēmuma padomes locekle |
| J415722 | umso | B1 | O to | jo |
| J269836 | staubsaugen | B1 | Vysávat | sūkt putekļus |
| J172205 | das Mineralwasser | B1 | Minerálka | minerālūdens |
| J944656 | der Steward | B1 | Steward | stjuarts |
| J250363 | die Mathe | B1 | Matika | matemātika |
| J180732 | Daten | B1 | Data | dati |
| J605877 | Reform | B1 | Reforma | reforma |
| J443275 | der Trend | B1 | Trend | tendence |
| J832167 | der Kloß | B1 | Knedlík | klimpa |
| J618516 | die Wolle | B1 | Vlna | vilna |
| J710563 | das Buffet | B1 | Bufet | bufete |
| J359412 | das Tram | B1 | Tramvaj | tramvajs |
| J926918 | die Überstunde | B1 | Přesčas | virsstunda |
| J178092 | die Lehrstelle | B1 | Učňovské místo | mācekļa vieta |
| J713610 | die Rückmeldung | B1 | Vážný | atgriezeniskā saite |
| J681443 | die Fortsetzung | B1 | Pokračování | turpinājums |
| J192152 | der Bundesrat | B1 | Spolková rada | Bundesrāts |
| J342132 | die Reklame | B1 | Reklama | reklāma |
| J625544 | die Vermietung | B1 | Pronájem | izīrēšana |
| J122934 | das Erlebnis | B1 | Zážitek | piedzīvojums |
| J691013 | die Uniform | B1 | Uniforma | uniforma |
| J334680 | der Bikini | B1 | Bikiny | bikini |
| J681059 | mittags | B1 | V poledne | pusdienlaikā |
| J286429 | fällig | B1 | Splatný | maksājams |
| J406981 | gleichfalls | B1 | Rovněž | tāpat arī jums |
| J490950 | der Zeitpunkt | B1 | Okamžik | brīdis |
| J727376 | dauernd | B1 | Neustále | nepārtraukti |
| J745092 | die Zeile | B1 | Řádek | rinda |
| J635106 | hinweisen | B1 | Upozornit | norādīt |
| J216793 | ausländisch | B1 | Zahraniční | ārzemju |
| J592821 | die Kneipe | B1 | Hospoda | krogs |
| J837833 | der Radfahrer | B1 | Cyklista | velosipēdists |
| J263858 | operieren | B1 | Operovat | operēt |
| J777528 | lila | B1 | Fialový | violets |
| J191751 | begrenzt | B1 | Omezený | ierobežots |
| J991871 | die Zeugin | B1 | Svědkyně | lieciniece |
| J409434 | der Wirt | B1 | Hostinský | krodzinieks |
| J986670 | städtisch | B1 | Městský | pilsētas |
| J773423 | die Bedienungsanleitung | B1 | Návod k obsluze | lietošanas instrukcija |
| J661987 | der Strafzettel | B1 | Pokuta | soda kvīts |
| J898403 | der Profi | B1 | Profesionál | profesionālis |
| J864994 | beruflich | B1 | Profesní • profesionāls | profesionāls |
| J488089 | das Zeichen | B1 | Znamení | zīme |
| J120091 | vorhaben | B1 | Mít v úmyslu | plānot |
| J876263 | abmachen | B1 | Domluvit se | vienoties |
| J340826 | aufwachen | B1 | Probudit se | pamosties |
| J610878 | der Gehsteig | B1 | Chodník | ietve |
| J510361 | die Migration | B1 | Migrace | migrācija |
| J966998 | vermissen | B1 | Postrádat | ilgoties |
| J764192 | die Türkei | B1 | Turecko | Turcija |
| J765217 | die Steckdose | B1 | Zásuvka | kontaktligzda |
| J624621 | rauf | B1 | Nahoru | augšā |
| J338080 | abbiegen | B1 | Odbočit | nogriezties |
| J640096 | die Forderung | B1 | Požadavek | prasība |
| J588308 | der Beleg | B1 | Účtenka | čeks |
| J875890 | der Einbrecher | B1 | Lupič | kramplauzis |
| J490824 | geschieden | B1 | Rozvedený | šķīries |
| J315447 | okay | B1 | Dobře | labi |
| J160971 | Medien | B1 | Média | plašsaziņas līdzekļi |
| J302931 | runterwerfen | B1 | Shodit dolů | nomest lejā |
| J957580 | farbig | B1 | Barevný | krāsains |
| J790566 | die Betreuung | B1 | Péče | aprūpe |
| J341575 | überprüfen | B1 | Prověřit | pārbaudīt |
| J663342 | passiv | B1 | Pasivní | pasīvs |
| J249381 | die Konkurrenz | B1 | Konkurence | konkurence |
| J256930 | nirgendwo | B1 | Nikde | nekur |
| J184937 | die Biologie | B1 | Fialový | bioloģija |
| J868470 | ungewöhnlich | B1 | Neobvyklý | neparasts |
| J426758 | der Bundeskanzler | B1 | Spolkový kancléř | federālais kanclers |
| J851627 | Ostsee | B1 | Baltské moře | Baltijas jūra |
| J161680 | der Architekt | B1 | Architekt | arhitekts |
| J941911 | die Theorie | B1 | Teorie | teorija |
| J307688 | der Alltag | B1 | Všední den | ikdiena |
| J268183 | spätestens | B1 | Nejpozději | vēlākais |
| J247306 | realistisch | B1 | Realistický | reālistisks |
| J901241 | die Ausfahrt | B1 | Výjezd | izbrauktuve |
| J168565 | der Profisportler | B1 | Profesionální sportovec | profesionāls sportists |
| J866997 | sodass | B1 | Takže | tā ka |
| J767965 | waagerecht | B1 | Vodorovný | horizontāls |
| J909308 | ängstlich | B1 | Bojácný | bailīgs |
| J430441 | beruflich | B1 | Profesní | profesionāls |
| J883012 | der Ketschup | B1 | Kečup | kečups |
| J250477 | voneinander | B1 | Od sebe navzájem | vienam no otra |
| J316511 | die Ausgabe | B1 | Vydání | izdevums |
| J972586 | die Fitness | B1 | Fitness | fitness |
| J681412 | das Souvenir | B1 | Suvenýr | suvenīrs |
| J424340 | das Kennzeichen | B1 | Poznávací značka | numura zīme |
| J991373 | der Mieter | B1 | Nájemník | īrnieks |
| J217041 | regional | B1 | Regionální | reģionāls |
| J952821 | installieren | B1 | Instalovat | instalēt |
| J658563 | aufschreiben | B1 | Zapsat | pierakstīt |
| J589872 | feucht | B1 | Vlhký | mitrs |
| J911572 | das Steak | B1 | Steak | steiks |
| J211929 | tippen | B1 | Psát na klávesnici | rakstīt (uz tastatūras) |
| J672879 | siezen | B1 | Vykat | uzrunāt ar „Sie” |
| J137788 | die Förderung | B1 | Podpora | atbalsts |
| J120875 | googeln | B1 | Googlovat | meklēt Google |
| J554804 | abwärts | B1 | Dolů | lejup |
| J713998 | gewöhnt | B1 | Zvyklý | pieradis |
| J623430 | das Zertifikat | B1 | Certifikát | sertifikāts |
| J968022 | zusagen | B1 | Přislíbit | piekrist |
| J393674 | neulich | B1 | Nedávno | nesen |
| J615587 | unheimlich | B1 | Strašidelný | baismīgs |
| J803035 | die Therapie | B1 | Terapie | terapija |
| J102059 | die Anwältin | B1 | Advokátka | advokāte |
| J462211 | verliebt | B1 | Zamilovaný | iemīlējies |
| J592965 | abheben | B1 | Vybrat | izņemt (naudu) |
| J453606 | ausfallen | B1 | Odpadnout | nenotikt |
| J570184 | der Transport | B1 | Doprava | transports |
| J943366 | die Mittelschule | B1 | Střední škola | vidusskola |
| J961312 | die Überraschung | B1 | Překvapení | pārsteigums |
| J788642 | die Müllabfuhr | B1 | Odvoz odpadu | atkritumu izvešana |
| J120004 | die Personalien | B1 | Osobní údaje | personas dati |
| J811997 | die Übernachtung | B1 | Přenocování | nakšņošana |
| J109161 | der Lerner | B1 | Student | apguvējs |
| J676223 | die Enttäuschung | B1 | Zklamání | vilšanās |
| J354276 | der/die Tote | B1 | Mrtvý | mirušais |
| J197077 | vorne | B1 | Vepředu | priekšā |
| J271573 | stilistisch | B1 | Stylistický | stilistisks |
| J763253 | die Vollzeit | B1 | Plný úvazek | pilna slodze |
| J607322 | ausschließlich | B1 | Výhradně | tikai |
| J759130 | der Umtausch | B1 | Výměna | apmaiņa |
| J459095 | erkältet | B1 | Nachlazený | saaukstējies |
| J461146 | das Abonnement | B1 | Předplatné | abonements |
| J147750 | traditionell | B1 | Tradiční | tradicionāls |
| J574296 | der Anbieter | B1 | Poskytovatel | pakalpojumu sniedzējs |
| J479950 | soviel | B1 | Pokud vím | cik |
| J588261 | rechtlich | B1 | Právní | juridisks |
| J343869 | die Trennung | B1 | Rozchod | šķiršanās |
| J832877 | mailen | B1 | Poslat e-mail | sūtīt e-pastu |
| J503754 | öfter | B1 | Častěji | biežāk |
| J456490 | das Müsli | B1 | Müsli | musli |
| J191832 | Schweiz | B1 | Švýcarsko | Šveice |
| J663849 | schick | B1 | Elegantní | elegants |
| J604365 | kritisch | B1 | Kritický | kritisks |
| J654192 | das Netzwerk | B1 | Síť | tīkls |
| J983602 | die Zahncreme | B1 | Zubní pasta | zobu pasta |
| J761650 | das Wörterbuch | B1 | Slovník | vārdnīca |
| J827750 | die Personalien | B1 | Uznat | personas dati |
| J781423 | das Studio | B1 | Studio | studija |
| J697124 | die Recherche | B1 | Rešerše | izpēte |
| J922656 | der Wohnsitz | B1 | Trvalé bydliště | dzīvesvieta (deklarētā) |
| J321299 | der Swimmingpool | B1 | Bazén | peldbaseins |
| J400986 | zahlreich | B1 | Početný | daudzi |
| J779170 | der Unternehmer | B1 | Podnikatel | uzņēmējs |
| J877559 | begeistert | B1 | Nadšený | sajūsmināts |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J468294 | der Kontinent | B1 | Kontinent | kontinents |
| J653941 | die Statistik | B1 | Statistika | statistika |
| J855210 | anschließen | B1 | Připojit | pieslēgt |
| J951497 | die Kindertagesstätte | B1 | Školka | bērnudārzs |
| J162299 | alternativ | B1 | Alternativní | alternatīvs |
| J772320 | der Azubi | B1 | Učeň | māceklis |
| J927033 | das Mountainbike | B1 | Horské kolo | kalnu velosipēds |
| J382050 | abwaschen | B1 | Umýt nádobí | mazgāt traukus |
| J323809 | die Plattform | B1 | Platforma | platforma |
| J394628 | der Knödel | B1 | Knedlík | klimpa |
| J692227 | der Krankenwagen | B1 | Sanitka | ātrā palīdzība |
| J372340 | reduzieren | B1 | Snížit | samazināt |
| J592202 | betrunken | B1 | Opilý | piedzēries |
| J138723 | genauso | B1 | Stejně tak | tieši tāpat |
| J991314 | die Feuerwehr | B1 | Hasiči | ugunsdzēsēji |
| J232680 | zumindest | B1 | Alespoň | vismaz |
| J588461 | der Respekt | B1 | Respekt | cieņa |
| J288054 | die Veranstaltung | B1 | Akce | pasākums |
| J235325 | ausreichen | B1 | Stačit | pietikt |
| J817503 | anschnallen | B1 | Připoutat se | piesprādzēties |
| J966686 | die Methode | B1 | Metoda | metode |
| J232197 | befriedigend | B1 | Uspokojivý | apmierinošs |
| J863687 | das Golf | B1 | Golf | golfs |
| J324074 | die Wiederholung | B1 | Opakování | atkārtojums |
| J580252 | die Terrasse | B1 | Terasa | terase |
| J794509 | die Realität | B1 | Realita | realitāte |
| J882636 | der Migrant | B1 | Migrant | migrants |
| J912558 | die Mahnung | B1 | Upomínka | atgādinājums (par parādu) |
| J138070 | unterschiedlich | B1 | Různý | atšķirīgs |
| J462666 | der Bundestag | B1 | Spolkový sněm | Bundestāgs |
| J549980 | speziell | B1 | Speciální | īpašs |
| J325953 | der Klick | B1 | Kliknutí | klikšķis |
| J363352 | der Intensivkurs | B1 | Intenzivní kurz | intensīvais kurss |
| J257790 | die Wirtschaft | B1 | Hospodářství | saimniecība |
| J879195 | die City | B1 | Centrum města | pilsētas centrs |
| J753654 | die Fortbildung | B1 | Další vzdělávání | kvalifikācijas celšana |
| J426458 | wütend | B1 | Rozzuřený | nikns |
| J695636 | der Praktikant | B1 | Praktikant | praktikants |
| J412159 | ankündigen | B1 | Oznámit | paziņot |
| J516477 | taub | B1 | Hluchý | kurls |
| J147213 | die Entscheidung | B1 | Rozhodnutí | lēmums |
| J608531 | der Anspruch | B1 | Nárok | prasība |
| J476077 | die Ausnahme | B1 | Výjimka | izņēmums |
| J668718 | der Ukrainer | B1 | Ukrajinec | ukrainis |
| J313965 | das Sandwich | B1 | Sendvič | sviestmaize |
| J535825 | die Reservierung | B1 | Rezervace | rezervācija |
| J218986 | zusätzlich | B1 | Dodatečný | papildu |
| J302014 | die Show | B1 | Show | šovs |
| J537053 | jederzeit | B1 | Kdykoli | jebkurā laikā |
| J453921 | der Notruf | B1 | Tísňové volání | ārkārtas izsaukums |
| J476495 | das Hilfsmittel | B1 | Pomůcka | palīglīdzeklis |
| J491878 | der Rabatt | B1 | Sleva | atlaide |
| J927579 | konservativ | B1 | Konzervativní | konservatīvs |
| J860460 | wiederholt | B1 | Opakovaně | atkārtoti |
| J151310 | zugänglich | B1 | Přístupný | pieejams |
| J720267 | die Annonce | B1 | Inzerát | sludinājums |
| J695698 | die Struktur | B1 | Struktura | struktūra |
| J626393 | digital | B1 | Digitální | digitāls |
| J604897 | spazieren | B1 | Procházet se | pastaigāties |
| J184967 | der/das Plastik | B1 | Plast | plastmasa |
| J612165 | die Diskothek | B1 | dyskoteka | diskotēka |
| J237925 | die Technologie | B1 | Technologie | tehnoloģija |
| J345355 | der Hersteller | B1 | Výrobce | ražotājs |
| J305024 | tanken | B1 | Tankovat | uzpildīt degvielu |
| J611970 | der Anrufbeantworter | B1 | Záznamník | automātiskais atbildētājs |
| J555279 | tagsüber | B1 | Přes den | dienā |
| J665518 | irgendwann | B1 | Někdy | kādreiz |
| J156328 | beantragen | B1 | Požádat o | pieprasīt |
| J987392 | sämtliche | B1 | Veškerý | visi |
| J165273 | das Trinkgeld | B1 | Spropitné | dzeramnauda |
| J230841 | der Rechner | B1 | Počítač | dators |
| J607682 | der Verlierer | B1 | Poražený | zaudētājs |
| J895913 | der Manager | B1 | Manažer | menedžeris |
| J536371 | das Smartphone | B1 | Chytrý telefon | viedtālrunis |
| J544401 | der Killer | B1 | Zabiják | slepkava |
| J658059 | die Mülltonne | B1 | Popelnice | atkritumu konteiners |
| J216939 | der/die Kranke | B1 | Nemocný | slimnieks |
| J491811 | speziell | B1 | Speciální • īpašs | īpašs |
| J789974 | der Laster | B1 | Náklaďák | kravas automašīna |
| J973643 | zuordnen | B1 | Přiřadit | piekārtot |
| J635615 | zurechtkommen | B1 | Poradit si | tikt galā |
| J799386 | der Bauernhof | B1 | Statek | lauku sēta |
| J426007 | violett | B1 | Fialový | violets |
| J665783 | die Jugendherberge | B1 | Mládežnická ubytovna | jauniešu viesnīca |
| J725278 | die Integration | B1 | Integrace | integrācija |
| J188284 | der Abfalleimer | B1 | Odpadkový koš | atkritumu tvertne |
| J276118 | der Spot | B1 | Reklamní spot | reklāmas klips |
| J401758 | die Übersetzung | B1 | Překlad | tulkojums |
| J411279 | cool | B1 | Super | forši |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J316959 | der Yankee | B2 | Yankee | jenkijs |
| J421880 | ernennen | B2 | Jmenovat | iecelt |
| J371420 | riskant | B2 | Riskantní | riskants |
| J403513 | die Ehrlichkeit | B2 | Poctivost | godīgums |
| J848574 | engagieren | B2 | Angažovat | angažēt |
| J929075 | vertreiben | B2 | Vyhnat | padzīt |
| J726728 | infizieren | B2 | Nakazit | inficēt |
| J918287 | bestens | B2 | Výborně | vislabāk |
| J997959 | der Sumpf | B2 | Bažina | purvs |
| J464331 | der/das Level | B2 | Úroveň | līmenis |
| J446145 | der Rebell | B2 | Rebel | dumpinieks |
| J142075 | der Check | B2 | Kontrola | pārbaude |
| J550517 | der Pfeil | B2 | Šíp | bulta |
| J703789 | lesbisch | B2 | Lesbický | lesbisks |
| J317684 | hingehen | B2 | Jít tam • aiziet turp | aiziet turp |
| J240144 | eiskalt | B2 | Ledový | ledusauksts |
| J124408 | benennen | B2 | Pojmenovat | nosaukt |
| J960299 | der Zauber | B2 | Kouzlo | burvība |
| J131695 | der Kurier | B2 | Kurýr | kurjers |
| J336408 | der Klient | B2 | Klient | klients |
| J351836 | ticken | B2 | Tikat | tikšķēt |
| J692283 | der Psychopath | B2 | Psychopat | psihopāts |
| J988800 | exzellent | B2 | Vynikající | izcils |
| J389677 | der Status | B2 | Status | statuss |
| J856223 | vermasseln | B2 | Zpackat • sabojāt | sabojāt |
| J903735 | die Folter | B2 | Mučení | spīdzināšana |
| J232471 | der/das Kilo | B2 | Kilo | kilograms |
| J279170 | die Liga | B2 | Liga | līga |
| J355603 | herrje | B2 | Ježíšmarjá | ak vai |
| J530491 | sicherstellen | B2 | Zajistit | nodrošināt |
| J199085 | jedermann | B2 | Každý | ikviens |
| J422822 | ausfindig | B2 | Vypátrat | atrodams (ausfindig machen) |
| J270493 | der Impuls | B2 | Podnět | impulss |
| J937628 | albern | B2 | Pošetilý | muļķīgs |
| J630560 | woran | B2 | Na čem | pie kā |
| J231156 | die Klippe | B2 | Útes | klints |
| J852043 | der Generator | B2 | Generátor | ģenerators |
| J823006 | die Geisel | B2 | Rukojmí | ķīlnieks |
| J195617 | eingreifen | B2 | Zasáhnout | iejaukties |
| J113103 | keineswegs | B2 | Nikoli | nekādā ziņā |
| J674548 | der Gestank | B2 | Smrad | smirdoņa |
| J574228 | vereinen | B2 | Sjednotit | apvienot |
| J249973 | der Dollar | B2 | Dolar | dolārs |
| J909140 | das Experiment | B2 | Experiment | eksperiments |
| J675083 | die Wanze | B2 | Štěnice | blakts |
| J964528 | die Chemikalie | B2 | Chemikálie | ķīmiska viela |
| J713325 | die Logik | B2 | Logika | loģika |
| J741737 | mittlerweile | B2 | Mezitím | pa to laiku |
| J981967 | der Drink | B2 | Drink | dzēriens |
| J111792 | krachen | B2 | Prásknout | brīkšķēt |
| J316497 | der Prophet | B2 | Prorok | pravietis |
| J616193 | die Autopsie | B2 | Pitva | autopsija |
| J189999 | aufbewahren | B2 | Uschovat | glabāt |
| J717015 | weltweit | B2 | Celosvětově | pasaulē |
| J437452 | definitiv | B2 | Definitivně | noteikti |
| J643892 | klassisch | B2 | Klasický | klasisks |
| J754600 | die Invasion | B2 | Invaze | iebrukums |
| J428538 | heulen | B2 | Brečet | raudāt |
| J906100 | armselig | B2 | Ubohý | nožēlojams |
| J293457 | hegen | B2 | Chovat | lolot |
| J970131 | der Zugriff | B2 | Přístup | piekļuve |
| J893477 | heikel | B2 | Choulostivý | delikāts |
| J308950 | erneut | B2 | Znovu | atkal |
| J759745 | hierbei | B2 | Přitom | pie tam |
| J716580 | das Nickerchen | B2 | Zdřímnutí | snauda |
| J752627 | heimkommen | B2 | Přijít domů | pārnākt mājās |
| J856807 | loswerden | B2 | Zbavit se | tikt vaļā |
| J275288 | simpel | B2 | Jednoduchý | vienkāršs |
| J799467 | die Nachbarschaft | B2 | Sousedství | apkaime |
| J147936 | abschneiden | B2 | Odříznout | nogriezt |
| J248224 | das Anwesen | B2 | Sídlo | muiža |
| J902231 | die Strategie | B2 | Strategie | stratēģija |
| J615367 | der Whisky | B2 | Whisky | viskijs |
| J800281 | spanisch | B2 | Španělský | spāņu |
| J610606 | infrage | B2 | V úvahu | apšaubāms |
| J794951 | vorsprechen | B2 | Jít na konkurz | noklausīties (aktierim) |
| J514761 | die Prinzessin | B2 | Princezna | princese |
| J844537 | nachsehen | B2 | Podívat se | pārbaudīt |
| J984365 | die Episode | B2 | Epizoda | sērija |
| J658134 | das Archiv | B2 | Archiv | arhīvs |
| J268001 | andermal | B2 | Jindy | citreiz |
| J372375 | der Baseball | B2 | Baseball | beisbols |
| J632847 | bedrohlich | B2 | Hrozivý | draudīgs |
| J708379 | die Formel | B2 | Vzorec | formula |
| J854289 | das Timing | B2 | Načasování | laika izvēle |
| J667589 | aufsuchen | B2 | Vyhledat | apmeklēt |
| J934958 | der Knall | B2 | Rána | blīkšķis |
| J965522 | egoistisch | B2 | Sobecký | egoistisks |
| J895852 | zukommen | B2 | Přicházet | tuvoties |
| J615087 | die Einsamkeit | B2 | Samota | vientulība |
| J620815 | der/das Safe | B2 | Trezor | seifs |
| J918957 | verleihen | B2 | Půjčit | aizdot |
| J392381 | das Klo | B2 | Záchod | tualete |
| J774605 | unterliegen | B2 | Podlehnout | zaudēt |
| J371215 | bedauerlich | B2 | Nastoupit | nožēlojams |
| J700542 | der Zwerg | B2 | Trpaslík | rūķis |
| J662093 | der Zwerg | B2 | Rozbít se | rūķis |
| J647142 | anstatt | B2 | Místo | tā vietā |
| J182899 | pur | B2 | Čistý | tīrs |
| J168624 | der Bursche | B2 | Mládenec | puisis |
| J219587 | der Araber | B2 | Arab | arābs |
| J106975 | amerikanisch | B2 | Americký | amerikāņu |
| J429292 | homosexuell | B2 | Homosexuální | homoseksuāls |
| J412157 | aufdecken | B2 | Odhalit | atklāt |
| J121928 | entgehen | B2 | Uniknout | izvairīties |
| J446881 | das Finale | B2 | Finále | fināls |
| J761287 | mexikanisch | B2 | Mexický • meksikāņu | meksikāņu |
| J776731 | das Visier | B2 | Hledí | tēmeklis |
| J673670 | hinkriegen | B2 | Zvládnout | padarīt |
| J764797 | das Dynamit | B2 | Dynamit | dinamīts |
| J513588 | rummachen | B2 | Muchlovat se | skūpstīties |
| J967818 | einbringen | B2 | Vynést | ienest |
| J134066 | der Anfall | B2 | Záchvat | lēkme |
| J533539 | offenbaren | B2 | Odhalit | atklāt |
| J458171 | die Depression | B2 | Deprese | depresija |
| J954911 | davonlaufen | B2 | Utéct | aizbēgt |
| J843269 | der Senator | B2 | Senátor | senators |
| J195061 | wollen | B2 | Chtít | gribēt |
| J813864 | die Drohne | B2 | Dron | drons |
| J918853 | beichten | B2 | Zpovídat se | izsūdzēt grēkus |
| J231189 | die Statue | B2 | Socha | statuja |
| J615168 | verhungern | B2 | Umřít hlady | nomirt badā |
| J633345 | der Trip | B2 | Výlet | brauciens |
| J694229 | freigeben | B2 | Uvolnit | atbrīvot |
| J527235 | lutschen | B2 | Cucat | sūkāt |
| J918143 | der Revolver | B2 | Revolver | revolveris |
| J207047 | der Nachtisch | B2 | Moučník | deserts |
| J713546 | der Deal | B2 | Dohoda • darījums | darījums |
| J746186 | ohnehin | B2 | Stejně | tā kā tā |
| J981247 | durchsuchen | B2 | Prohledat | pārmeklēt |
| J326517 | der Anhang | B2 | Příloha | pielikums |
| J418845 | ausbrechen | B2 | Uprchnout | izbēgt |
| J919968 | biologisch | B2 | Biologický | bioloģisks |
| J892788 | anschreien | B2 | Křičet na | uzkliegt |
| J219632 | wozu | B2 | K čemu | kam |
| J317018 | kreischen | B2 | Ječet | spiegt |
| J779125 | der Bock | B2 | Kozel | āzis |
| J527509 | der Abdruck | B2 | Otisk | nospiedums |
| J719275 | der Produzent | B2 | Producent | producents |
| J366972 | staatlich | B2 | Státní | valsts |
| J374871 | anfassen | B2 | Sáhnout na | pieskarties |
| J319276 | der Kumpel | B2 | Kamarád | draugs |
| J784852 | griechisch | B2 | Řecký | grieķu |
| J110081 | vorfahren | B2 | Přijet | piebraukt |
| J375382 | ruinieren | B2 | Zruinovat • sabojāt | sabojāt |
| J799351 | hierherkommen | B2 | Přijít sem | atnākt šurp |
| J793031 | involvieren | B2 | Zapojit | iesaistīt |
| J541962 | dreckig | B2 | Špinavý | netīrs |
| J275089 | der Stopp | B2 | Stop | stop |
| J974444 | der Verlass | B2 | Spolehnutí | paļaušanās |
| J594420 | vergraben | B2 | Zakopat | aprakt |
| J885794 | hinterlassen | B2 | Zanechat | atstāt |
| J640408 | der Baron | B2 | Baron | barons |
| J716757 | quasi | B2 | Prakticky | tā teikt |
| J277904 | wissenschaftlich | B2 | Vědecký | zinātnisks |
| J562128 | der Zwang | B2 | Nátlak | piespiešana |
| J936937 | beim | B2 | U | pie (bei + dem) |
| J347577 | die Website | B2 | Webová stránka | tīmekļa vietne |
| J726040 | herbringen | B2 | Přinést sem | atnest šurp |
| J224874 | die Magd | B2 | Děvečka | kalpone |
| J961637 | neidisch | B2 | Závistivý | skaudīgs |
| J983033 | der Italiener | B2 | Ital | itālis |
| J620318 | der/das Shuttle | B2 | Kyvadlová doprava | maršruta transports |
| J153213 | zerbrechen | B2 | Rozbít se | saplīst |
| J453638 | die Abreise | B2 | Odjezd | aizbraukšana |
| J739528 | der Abgeordneter | B2 | Poslanec | deputāts |
| J261498 | das Dinner | B2 | Večeře | vakariņas |
| J765942 | der Sektor | B2 | Sektor | sektors |
| J644959 | der Charme | B2 | Šarm | šarms |
| J310309 | das Echo | B2 | Ozvěna | atbalss |
| J687989 | aufgrund | B2 | Kvůli | sakarā ar |
| J118059 | bedauerlich | B2 | Politováníhodný | nožēlojams |
| J122145 | das Attentat | B2 | Atentát | atentāts |
| J635447 | krass | B2 | Drsný | krass |
| J765493 | reinlegen | B2 | Napálit | piemānīt |
| J168369 | anfahren | B2 | Srazit | uzbraukt |
| J783325 | recherchieren | B2 | Pátrat | pētīt |
| J669804 | absehen | B2 | Předvídat | paredzēt |
| J979863 | stundenlang | B2 | Hodiny | stundām ilgi |
| J367068 | die Heirat | B2 | Sňatek | laulības |
| J975664 | vermasseln | B2 | Zpackat | sabojāt |
| J696118 | sichergehen | B2 | Zakopat | pārliecināties |
| J153983 | weiterleben | B2 | Žít dál | dzīvot tālāk |
| J429487 | rauskommen | B2 | Vyjít | iznākt ārā |
| J811906 | hopp | B2 | Hop | hop |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J536810 | der Highway | B2 | Dálnice | šoseja |
| J400837 | herumlaufen | B2 | pobehovať | staigāt apkārt |
| J942511 | das Halloween | B2 | Halloween | Helovīns |
| J554632 | hoffnungslos | B2 | Beznadějný | bezcerīgs |
| J206734 | zuschlagen | B2 | Udeřit | iesist |
| J237276 | das Kokain | B2 | Kokain | kokaīns |
| J529029 | fertigmachen | B2 | Dokončit | pabeigt |
| J779991 | stattdessen | B2 | Místo toho | tā vietā |
| J687213 | die Phase | B2 | Fáze | fāze |
| J594807 | der Farmer | B2 | Farmář | fermeris |
| J332643 | der Tumor | B2 | Nádor | audzējs |
| J146246 | mexikanisch | B2 | Mexický | meksikāņu |
| J300888 | der Feigling | B2 | Zbabělec | gļēvulis |
| J521074 | der Schuft | B2 | Darebák | nelietis |
| J863905 | der Zaun | B2 | Plot | žogs |
| J385776 | hingehen | B2 | Jít tam | aiziet turp |
| J993961 | der Dolch | B2 | Dýka | duncis |
| J213547 | anonym | B2 | Anonymní | anonīms |
| J938063 | der Premierminister | B2 | Premiér | premjerministrs |
| J911605 | deaktivieren | B2 | Deaktivovat | deaktivizēt |
| J400552 | die Parade | B2 | Přehlídka | parāde |
| J172161 | der Zentimeter | B2 | Centimetr | centimetrs |
| J989176 | psychologisch | B2 | Psychologický | psiholoģisks |
| J632024 | die Staffel | B2 | Řada | sezona (seriāla) |
| J537607 | der Assistent | B2 | Asistent | asistents |
| J945827 | reingehen | B2 | Jít dovnitř | ieiet iekšā |
| J447048 | wegschicken | B2 | Poslat pryč | aizsūtīt prom |
| J178338 | der Aufstand | B2 | Povstání | sacelšanās |
| J990737 | fesseln | B2 | Spoutat | sasiet |
| J817795 | der Schwachkopf | B2 | Hlupák | muļķis |
| J833091 | hiermit | B2 | Tímto | ar šo |
| J949588 | rausgehen | B2 | Jít ven | iziet ārā |
| J470005 | dran | B2 | Na řadě | klāt |
| J127994 | der Ausbruch | B2 | Útěk | izlaušanās |
| J233005 | anstarren | B2 | Zírat na | blenzt |
| J890944 | der Deal | B2 | Dohoda | darījums |
| J227265 | der Butler | B2 | Komorník | sulainis |
| J775654 | auffinden | B2 | Nalézt | atrast |
| J524534 | die Kommode | B2 | Komoda | kumode |
| J301879 | erstechen | B2 | Ubodat | nodurt |
| J229560 | der Mythos | B2 | Mýtus | mīts |
| J873066 | anderthalb | B2 | Jeden a půl | pusotra |
| J649231 | derzeit | B2 | V současnosti | pašlaik |
| J815620 | der Teufel | B2 | Ďábel | velns |
| J933274 | die Wut | B2 | Vztek | niknums |
| J823886 | das Motiv | B2 | Motiv | motīvs |
| J836880 | vorerst | B2 | Prozatím | pagaidām |
| J752595 | West | B2 | Západ | rietumi |
| J843853 | logisch | B2 | Logický | loģisks |
| J392240 | der Sensor | B2 | Senzor | sensors |
| J999350 | quitt | B2 | Kvit | kvit |
| J879834 | der Prinz | B2 | Princ | princis |
| J510245 | zurecht | B2 | Právem | pareizi |
| J811833 | schwedisch | B2 | Švédský | zviedru |
| J689860 | inspirieren | B2 | Inspirovat | iedvesmot |
| J946246 | die Auszeit | B2 | Přestávka | pārtraukums |
| J347572 | ausnutzen | B2 | Využít | izmantot |
| J302219 | identisch | B2 | Totožný | identisks |
| J664272 | abgefahren | B2 | Ujetý | traks (sarunvalodā) |
| J759769 | auslassen | B2 | Vynechat | izlaist |
| J253817 | vormachen | B2 | Předvést | parādīt priekšā |
| J618904 | flehen | B2 | Prosit | lūgties |
| J656634 | woraus | B2 | Z čeho | no kā |
| J579669 | weitergeben | B2 | Předat dál | nodot tālāk |
| J435329 | wegnehmen | B2 | Vzít | atņemt |
| J144773 | schnappen | B2 | Chňapnout | sagrābt |
| J463755 | vorbeikommen | B2 | Zastavit se | iegriezties |
| J857645 | mies | B2 | Mizerný | slikts |
| J466515 | der Anblick | B2 | Pohled | skats |
| J933098 | der Henker | B2 | Kat | bende |
| J519740 | ansetzen | B2 | Stanovit | noteikt (laiku) |
| J265846 | die Version | B2 | Verze | versija |
| J724196 | rausholen | B2 | Vytáhnout | izvilkt ārā |
| J643613 | die Mafia | B2 | Mafie | mafija |
| J473622 | der Zivilist | B2 | Civilista | civiliedzīvotājs |
| J907061 | der Vetter | B2 | Bratranec | brālēns |
| J200862 | eklig | B2 | Nechutný | pretīgs |
| J580997 | klappern | B2 | Klapat | klabēt |
| J681311 | der Chauffeur | B2 | Šofér | šoferis |
| J660967 | chinesisch | B2 | Čínský | ķīniešu |
| J716827 | tragisch | B2 | Tragický | traģisks |
| J799566 | nee | B2 | Ne | nē |
| J834440 | der Cowboy | B2 | Kovboj | kovbojs |
| J524926 | zuliebe | B2 | Kvůli | kāda labad |
| J485677 | wiedergutmachen | B2 | napraviť | izlabot |
| J220868 | entspannen | B2 | Uvolnit se | atslābināties |
| J837555 | auffangen | B2 | Zachytit | noķert |
| J374002 | unsichtbar | B2 | Neviditelný | neredzams |
| J705141 | hochgehen | B2 | Vybuchnout | uzsprāgt |
| J396844 | bunkern | B2 | Hromadit | uzkrāt |
| J414274 | ausleihen | B2 | Půjčit si | aizņemties |
| J893493 | der Mythos | B2 | Mýtus • mīts | mīts |
| J490807 | durchziehen | B2 | Dotáhnout | novest līdz galam |
| J132481 | das Pfund | B2 | Libra | mārciņa |
| J982961 | medizinisch | B2 | Lékařský | medicīnisks |
| J795076 | die Ausschau | B2 | Vyhlížení | raudzīšanās |
| J521738 | britisch | B2 | Britský | britu |
| J672024 | irgendwer | B2 | Někdo | kāds |
| J980701 | der Tempel | B2 | Chrám | templis |
| J738457 | das Anzeichen | B2 | Známka | pazīme |
| J784763 | bewirken | B2 | Způsobit | panākt |
| J389472 | der/das Dschungel | B2 | Džungle | džungļi |
| J214653 | vergeben | B2 | Odpustit | piedot |
| J271639 | der Spinner | B2 | Blázen | trakulis |
| J201764 | einzigartig | B2 | Jedinečný | unikāls |
| J311524 | der Tower | B2 | riadiaca veža | vadības tornis |
| J948535 | besoffen | B2 | Ožralý | piedzēries |
| J570522 | registrieren | B2 | Registrovat | reģistrēt |
| J694270 | sehnen | B2 | Toužit | ilgoties |
| J988301 | italienisch | B2 | Italský | itāļu |
| J754572 | der Wal | B2 | Velryba | valis |
| J665033 | das Turnier | B2 | Turnaj | turnīrs |
| J220822 | spendieren | B2 | Zaplatit | izmaksāt |
| J370212 | das Outfit | B2 | Žehnat | tērps |
| J538304 | irisch | B2 | Irský | īru |
| J871425 | die Vision | B2 | Vize | vīzija |
| J965618 | das Komitee | B2 | Výbor | komiteja |
| J645070 | irgendetwas | B2 | Něco | kaut kas |
| J615186 | der Pirat | B2 | Pirát | pirāts |
| J838695 | der Alkoholiker | B2 | Alkoholik | alkoholiķis |
| J779652 | naiv | B2 | Naivní | naivs |
| J768371 | zart | B2 | Křehký | maigs |
| J469624 | stellvertretend | B2 | Zástupný | vietnieka |
| J874044 | heutzutage | B2 | V dnešní době | mūsdienās |
| J234949 | drauf | B2 | Navrchu | virsū |
| J133936 | moralisch | B2 | Morální | morāls |
| J264733 | hinrichten | B2 | Popravit | sodīt ar nāvi |
| J811630 | der Brite | B2 | Brit | brits |
| J636898 | misstrauisch | B2 | Nedůvěřivý | neuzticīgs |
| J876784 | mitbekommen | B2 | Postřehnout | uztvert |
| J190832 | das Quartier | B2 | Ubytování | mītne |
| J323356 | widerfahren | B2 | Přihodit se | notikt (ar kādu) |
| J835657 | einmalig | B2 | Jedinečný | vienreizējs |
| J512030 | die Ewigkeit | B2 | Věčnost | mūžība |
| J166408 | zusammenbrechen | B2 | Zhroutit se | sabrukt |
| J482859 | der Informant | B2 | Informátor | informators |
| J384117 | der Engel | B2 | Anděl | eņģelis |
| J644110 | die Reichweite | B2 | Dosah | sniedzamība |
| J779891 | das Schicksal | B2 | Osud | liktenis |
| J855369 | pennen | B2 | Spát | gulēt (sarunvalodā) |
| J242435 | christlich | B2 | Křesťanský | kristīgs |
| J796834 | die Ranch | B2 | Ranč | rančo |
| J719878 | der Kaiser | B2 | Císař | ķeizars |
| J544254 | zusammenarbeiten | B2 | Spolupracovat | sadarboties |
| J991229 | abhauen | B2 | Zmizet | aizlaisties |
| J637776 | das Casino | B2 | Kasino | kazino |
| J809164 | genetisch | B2 | Genetický | ģenētisks |
| J551308 | zerrissen | B2 | Roztrhaný | saplēsts |
| J779440 | der Kram | B2 | Krámy | krāmi |
| J731095 | erstaunlich | B2 | Úžasný | pārsteidzošs |
| J237485 | herumlaufen | B2 | Pobíhat | staigāt apkārt |
| J336900 | arabisch | B2 | Arabský | arābu |
| J544823 | verloren | B2 | Ztracený | pazudis |
| J292070 | beeindruckend | B2 | Působivý | iespaidīgs |
| J157701 | entfernt | B2 | Vzdálený | attāls |
| J533881 | soweit | B2 | Pokud | ciktāl |
| J447594 | kichern | B2 | Chichotat se | ķiķināt |
| J486263 | ermorden | B2 | Zavraždit | noslepkavot |
| J211625 | verdecken | B2 | Zakrýt | aizsegt |
| J571664 | das Universum | B2 | Vesmír | Visums |
| J850986 | einjagen | B2 | Nahnat | iedvest (bailes) |
| J772022 | wehren | B2 | Bránit se | aizstāvēties |
| J111347 | die Wende | B2 | Obrat | pagrieziens |
| J872914 | rauskriegen | B2 | Vypátrat | izdibināt |
| J325772 | der Jude | B2 | Žid | ebrejs |
| J643513 | sicherlich | B2 | Jistě | noteikti |
| J582670 | wiehern | B2 | Řehtat | zviegt |
| J985789 | die Ausschau | B2 | Míle | raudzīšanās |
| J921815 | ablaufen | B2 | Probíhat | noritēt |
| J159904 | benommen | B2 | Omámený | apdullis |
| J470083 | ausstehen | B2 | Vystát | ciest |
| J586096 | das Exemplar | B2 | Exemplář | eksemplārs |
| J824998 | die Info | B2 | Info | informācija |
| J662471 | reinziehen | B2 | Vtáhnout | ievilkt |
| J295422 | die Heiligkeit | B2 | Svatost | svētums |
| J593360 | verfehlen | B2 | Minout | netrāpīt |
| J255118 | das Visier | B2 | Špion | tēmeklis |
| J705479 | ergehen | B2 | Vést se | klāties |
| J574547 | wimmern | B2 | Kňučet | vaidēt |
| J670513 | der Fang | B2 | Úlovek | loms |
| J524684 | die Schublade | B2 | Zásuvka | atvilktne |
| J477520 | verstorben | B2 | Zesnulý | miris |
| J918137 | der/das Alien | B2 | Mimozemšťan | citplanētietis |
| J390348 | die Frequenz | B2 | Frekvence | frekvence |
| J882814 | die Suche | B2 | Hledání | meklēšana |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J782310 | der Admiral | B2 | Admirál | admirālis |
| J619799 | das Koma | B2 | Kóma | koma |
| J586147 | weggehen | B2 | Odejít | aiziet |
| J204152 | bewusstlos | B2 | V bezvědomí | bezsamaņā |
| J609250 | soweit | B2 | pokiaľ | ciktāl |
| J214875 | vorgeben | B2 | Předstírat | izlikties |
| J572798 | die Schenke | B2 | Krčma | krogs |
| J164997 | der Teufel | B2 | Diamant | velns |
| J184997 | die Substanz | B2 | Látka | viela |
| J783900 | der Graf | B2 | Hrabě | grāfs |
| J800715 | der Knecht | B2 | Čeledín | kalps |
| J946564 | der Japaner | B2 | Japonec | japānis |
| J826464 | der Clown | B2 | Klaun | klauns |
| J112636 | aufwachsen | B2 | Vyrůstat | uzaugt |
| J599736 | das Motel | B2 | Motel | motelis |
| J320760 | das Wrack | B2 | Vrak | vraks |
| J927057 | der Geier | B2 | Sup | grifs |
| J278398 | die Uhrzeit | B2 | Čas | pulksteņa laiks |
| J927989 | losgehen | B2 | Začít | sākties |
| J931721 | der Look | B2 | Pošetilý | izskats |
| J288664 | auflegen | B2 | Zavěsit | nolikt klausuli |
| J812891 | ansonsten | B2 | Jinak | citādi |
| J110563 | der Jet | B2 | Tryskáč | reaktīvā lidmašīna |
| J877873 | die Wirklichkeit | B2 | Skutečnost | īstenība |
| J827666 | ahnen | B2 | Tušit | nojaust |
| J961643 | der Tower | B2 | Řídicí věž | vadības tornis |
| J272382 | reinkommen | B2 | Vejít | ienākt |
| J847695 | das Budget | B2 | Rozpočet | budžets |
| J325354 | antik | B2 | Antický | antīks |
| J623514 | kassieren | B2 | Inkasovat | iekasēt |
| J325030 | die Story | B2 | Příběh | stāsts |
| J445943 | die Veranda | B2 | Veranda | veranda |
| J474643 | klammern | B2 | Držet se | pieķerties |
| J665264 | klarmachen | B2 | Objasnit | izskaidrot |
| J146106 | hilfreich | B2 | Užitečný | noderīgs |
| J640731 | keinerlei | B2 | Žádný | nekāds |
| J513402 | diesmal | B2 | Tentokrát | šoreiz |
| J636241 | wegtreten | B2 | Rozchod | atkāpties |
| J985988 | der Wahnsinn | B2 | Šílenství | neprāts |
| J317865 | enorm | B2 | Obrovský | milzīgs |
| J299291 | der Samurai | B2 | Samuraj | samurajs |
| J564673 | wund | B2 | Odřený | ievainots |
| J121234 | sehnen | B2 | Atentát | ilgoties |
| J869215 | die Allianz | B2 | Aliance | alianse |
| J771930 | der Hit | B2 | Hit | hits |
| J774869 | bluffen | B2 | Blafovat | blefot |
| J864918 | abwischen | B2 | Utřít | noslaucīt |
| J987210 | der Herzog | B2 | Vévoda | hercogs |
| J433080 | der Kardinal | B2 | Kardinál | kardināls |
| J548041 | auftauchen | B2 | Objevit se | parādīties |
| J576429 | der/das Radar | B2 | Radar | radars |
| J965659 | vornehm | B2 | Vznešený | cēls |
| J844035 | der Astronaut | B2 | Astronaut • astronauts | astronauts |
| J414881 | erstatten | B2 | Proplatit | atlīdzināt |
| J892480 | hinkommen | B2 | Dostat se tam | nokļūt |
| J719355 | schmuggeln | B2 | Pašovat | kontrabandēt |
| J154951 | loslegen | B2 | Pustit se do toho | ķerties klāt |
| J487584 | weglaufen | B2 | Utéct | aizbēgt |
| J861784 | das Tausend | B2 | Tisíc | tūkstotis |
| J203504 | evakuieren | B2 | Evakuovat | evakuēt |
| J324886 | die Munition | B2 | Munice | munīcija |
| J770622 | die Zauberei | B2 | Čarodějnictví | burvestība |
| J825837 | hinsetzen | B2 | Posadit se | apsēsties |
| J256171 | adoptieren | B2 | Adoptovat | adoptēt |
| J836430 | selbe | B2 | Tentýž | tas pats |
| J128637 | magisch | B2 | Magický | maģisks |
| J603476 | ausflippen | B2 | Vyšilovat | zaudēt savaldību |
| J309439 | anheuern | B2 | Najmout | nolīgt |
| J631680 | elektronisch | B2 | Elektronický | elektronisks |
| J529227 | der Gewinner | B2 | Vítěz | uzvarētājs |
| J911999 | der Reiz | B2 | Půvab | pievilcība |
| J481290 | hinweg | B2 | Přes | pāri |
| J763505 | ausprobieren | B2 | Vyzkoušet | izmēģināt |
| J191968 | die Division | B2 | Divize | divīzija |
| J187158 | hierhin | B2 | Sem | šurp |
| J848867 | das Segel | B2 | Plachta | bura |
| J303864 | die Crew | B2 | Posádka | apkalpe |
| J868581 | das Ego | B2 | Věci | ego |
| J543935 | die Rakete | B2 | Raketa | raķete |
| J309338 | der Schurke | B2 | Padouch | nelietis |
| J199441 | das Komitee | B2 | komitet | komiteja |
| J614069 | die Perle | B2 | Perla | pērle |
| J655790 | wiederkommen | B2 | Vrátit se | atnākt atpakaļ |
| J108003 | der Wurm | B2 | Červ | tārps |
| J533669 | die Kompanie | B2 | Rota | rota |
| J194670 | das Pony | B2 | Poník | ponijs |
| J386507 | ihretwegen | B2 | Kvůli ní | viņas dēļ |
| J734745 | der Scherz | B2 | Žert | joks |
| J502867 | der Herrgott | B2 | Pánbůh | Dievs Kungs |
| J405099 | das Motto | B2 | Heslo | devīze |
| J595261 | erschaffen | B2 | Stvořit | radīt |
| J940928 | die Mama | B2 | Máma | mamma |
| J762657 | der Knabe | B2 | Chlapec | zēns |
| J236695 | obdachlos | B2 | Bez domova | bezpajumtnieks |
| J222676 | profitieren | B2 | Profitovat | gūt labumu |
| J339834 | das Universum | B2 | wszechświat | Visums |
| J893856 | der Boss | B2 | Šéf | boss |
| J554035 | die Kutsche | B2 | Kočár | kariete |
| J316549 | eigenartig | B2 | Zvláštní | savāds |
| J679945 | hinfahren | B2 | Jet tam | aizbraukt turp |
| J669479 | nachkommen | B2 | Přijít později | nākt pakaļ |
| J899275 | ausrauben | B2 | Vyloupit | aplaupīt |
| J701748 | die Sicht | B2 | Viditelnost | redzamība |
| J250711 | der Krieger | B2 | Bojovník | karotājs |
| J966160 | die Villa | B2 | Vila | villa |
| J871278 | basieren | B2 | Zakládat se | balstīties |
| J573051 | zusammenhalten | B2 | Držet spolu | turēties kopā |
| J587396 | ruinieren | B2 | Zruinovat | sabojāt |
| J767698 | plagen | B2 | Trápit | mocīt |
| J212801 | der Spion | B2 | Špion | spiegs |
| J398156 | erstklassig | B2 | Prvotřídní | pirmklasīgs |
| J146943 | nochmal | B2 | Ještě jednou | vēlreiz |
| J771674 | die Zigarre | B2 | Doutník | cigārs |
| J520972 | der Gouverneur | B2 | Guvernér | gubernators |
| J596291 | ausrechnen | B2 | Vypočítat | aprēķināt |
| J420022 | die Zeremonie | B2 | Obřad | ceremonija |
| J463654 | der Riese | B2 | Obr | milzis |
| J256423 | durchdrehen | B2 | Zbláznit se | zaudēt savaldību |
| J108140 | anspannen | B2 | Napnout | sasprindzināt |
| J689363 | der Astronaut | B2 | Astronaut | astronauts |
| J426495 | drunter | B2 | Dole | apakšā |
| J467399 | das Argument | B2 | Argument | arguments |
| J671547 | einbauen | B2 | Zabudovat | iebūvēt |
| J923851 | kontaktieren | B2 | Kontaktovat | sazināties |
| J972211 | der Diamant | B2 | Diamant | dimants |
| J818085 | doof | B2 | Hloupý | stulbs |
| J725174 | der Wolf | B2 | Vlk | vilks |
| J158328 | der Single | B2 | Svobodný | neprecēts cilvēks |
| J402689 | liebevoll | B2 | Láskyplný | mīlošs |
| J161367 | durchstehen | B2 | Přečkat | izturēt |
| J365180 | aktivieren | B2 | Aktivovat | aktivizēt |
| J441565 | wovor | B2 | Čeho | no kā |
| J444485 | zur | B2 | K | uz (zu + der) |
| J497219 | die Legende | B2 | Legenda | leģenda |
| J773637 | womit | B2 | Čím | ar ko |
| J542742 | unfassbar | B2 | Neuvěřitelný | neaptverams |
| J410234 | physisch | B2 | Fyzický | fizisks |
| J941383 | fies | B2 | Zlý | nejauks |
| J744363 | die Wurzel | B2 | Kořen | sakne |
| J825457 | japanisch | B2 | Japonský | japāņu |
| J671027 | igitt | B2 | Fuj | fui |
| J727624 | wovon | B2 | Z čeho | no kā |
| J691224 | der Kater | B2 | Kocour | runcis |
| J520335 | erstellen | B2 | Vytvořit | izveidot |
| J217496 | voreilig | B2 | Ukvapený | pārsteidzīgs |
| J809668 | der Zauberer | B2 | Kouzelník | burvis |
| J866071 | himmlisch | B2 | Nebeský | debešķīgs |
| J856577 | sexuell | B2 | Sexuální | seksuāls |
| J655877 | beinhalten | B2 | Obsahovat | ietvert |
| J516528 | der Coach | B2 | Trenér | treneris |
| J305765 | schnallen | B2 | Pochopit | saprast (sarunvalodā) |
| J618412 | der Junior | B2 | Junior | juniors |
| J336608 | kommunizieren | B2 | Komunikovat | sazināties |
| J924008 | dahinter | B2 | Za tím | aiz tā |
| J818986 | letztendlich | B2 | Nakonec | galu galā |
| J260854 | runterkommen | B2 | Drsný | nokāpt lejā |
| J648179 | das Monster | B2 | Monstrum | briesmonis |
| J925784 | auftreiben | B2 | Sehnat | sadabūt |
| J768118 | weiterhin | B2 | Nadále | arī turpmāk |
| J296163 | der Inspektor | B2 | Inspektor | inspektors |
| J358476 | der Sultan | B2 | Sultán | sultāns |
| J785401 | die Dankbarkeit | B2 | Vděčnost | pateicība |
| J894313 | der Segen | B2 | Požehnání | svētība |
| J214928 | weswegen | B2 | Proč | kāpēc |
| J267856 | die Pest | B2 | Mor | mēris |
| J629754 | hinsehen | B2 | Podívat se | paskatīties |
| J931436 | antreten | B2 | Nastoupit | stāties (amatā) |
| J994049 | der Jude | B2 | Žid • ebrejs | ebrejs |
| J595228 | gigantisch | B2 | Gigantický | gigantisks |
| J778944 | das Privileg | B2 | Výsada | privilēģija |
| J238281 | der Leutnant | B2 | Poručík | leitnants |
| J154514 | die Mission | B2 | Mise | misija |
| J966429 | anvertrauen | B2 | Svěřit | uzticēt |
| J116257 | der Angreifer | B2 | Útočník | uzbrucējs |
| J690439 | einfangen | B2 | Chytit | noķert |
| J112268 | hierbleiben | B2 | Zůstat tady | palikt šeit |
| J160211 | irgendjemand | B2 | Někdo | kāds |
| J363033 | weswegen | B2 | Proč • kāpēc | kāpēc |
| J679986 | apropos | B2 | Mimochodem | starp citu |
| J360370 | vorbeischauen | B2 | Zastavit se | ienākt ciemos |
| J543304 | russisch | B2 | Ruský | krievu |
| J949826 | der Hintern | B2 | Zadek | dibens |
| J348875 | offensichtlich | B2 | Zjevně | acīmredzami |
| J403779 | der Ritter | B2 | Rytíř | bruņinieks |
| J353209 | beeindruckt | B2 | Ohromený | iespaidots |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J426273 | der Teenager | B2 | Puberťák | pusaudzis |
| J575808 | die Medaille | B2 | Medaile | medaļa |
| J815877 | beeindrucken | B2 | Zapůsobit | atstāt iespaidu |
| J975253 | der Jeep | B2 | Džíp | džips |
| J476031 | die Unschuld | B2 | Nevinnost | nevainība |
| J756551 | das Angesicht | B2 | Tvář | seja |
| J322054 | besorgt | B2 | Ustaraný | norūpējies |
| J784864 | ausreden | B2 | Domluvit | izrunāties |
| J865414 | der Bandit | B2 | Bandita | bandīts |
| J899409 | der Eindringling | B2 | Vetřelec | iebrucējs |
| J991060 | das Geschrei | B2 | Křik | kliegšana |
| J257033 | durchgeknallt | B2 | Cvok | sajucis |
| J756689 | die Melodie | B2 | Melodie | melodija |
| J408853 | festnehmen | B2 | Zatknout | aizturēt |
| J316838 | aufsetzen | B2 | Nasadit | uzlikt |
| J777239 | antun | B2 | Udělat | nodarīt |
| J955977 | dramatisch | B2 | Dramatický | dramatisks |
| J589381 | flehen | B2 | prosiť | lūgties |
| J591822 | der Champion | B2 | Šampion | čempions |
| J470312 | das Ego | B2 | Ego | ego |
| J987267 | schwindlig | B2 | Závratný | reibonīgs |
| J493390 | der Raub | B2 | Loupež • laupīšana | laupīšana |
| J459962 | der Liebhaber | B2 | Milenec | mīlētājs |
| J960356 | die Sirene | B2 | Siréna | sirēna |
| J610265 | wegwerfen | B2 | Vyhodit | izmest |
| J883846 | weitermachen | B2 | Pokračovat | turpināt |
| J813648 | psychisch | B2 | Psychický | psihisks |
| J512043 | der Kommunist | B2 | Komunista | komunists |
| J166038 | der Priester | B2 | Kněz | priesteris |
| J710007 | aua | B2 | Au | ai |
| J817645 | fernhalten | B2 | Držet stranou | turēt pa gabalu |
| J327640 | die Flagge | B2 | Vlajka | karogs |
| J553526 | ausdenken | B2 | Vymyslet | izdomāt |
| J275804 | aufbauen | B2 | Vybudovat | uzbūvēt |
| J641056 | dastehen | B2 | Stát tam | stāvēt |
| J259036 | aufsteigen | B2 | Stoupat | pacelties |
| J997077 | entschieden | B2 | Rozhodný | apņēmīgs |
| J356994 | wobei | B2 | Přičemž | pie kam |
| J158468 | der Cent | B2 | Cent | cents |
| J692716 | provozieren | B2 | Provokovat | provocēt |
| J957963 | verziehen | B2 | Zkřivit | saviebt (seju) |
| J656951 | verdorben | B2 | Zkažený | sabojāts |
| J630507 | das Autogramm | B2 | autograf | autogrāfs |
| J101580 | der Amerikaner | B2 | Američan | amerikānis |
| J456177 | bereithalten | B2 | Mít připravené | turēt gatavībā |
| J104323 | der Teddy | B2 | Plyšový medvídek | rotaļu lācītis |
| J691355 | taugen | B2 | Hodit se | derēt |
| J424055 | die Perspektive | B2 | Perspektiva | perspektīva |
| J837461 | technisch | B2 | Technický | tehnisks |
| J672415 | hinlegen | B2 | Položit | nolikt |
| J902742 | verfluchen | B2 | Proklínat | nolādēt |
| J442738 | wiederhaben | B2 | Dostat zpět | dabūt atpakaļ |
| J430019 | bemerkenswert | B2 | Pozoruhodný | ievērojams |
| J154953 | der Hai | B2 | Žralok | haizivs |
| J432790 | reichlich | B2 | Hojný | bagātīgs |
| J524019 | reinlassen | B2 | Pustit dovnitř | ielaist |
| J998840 | erstmal | B2 | Nejdřív | vispirms |
| J893223 | vorwerfen | B2 | Vyčítat | pārmest |
| J599489 | hiermit | B2 | Tímto • ar šo | ar šo |
| J870525 | der Applaus | B2 | Potlesk | aplausi |
| J837228 | der Herzinfarkt | B2 | Infarkt | infarkts |
| J167730 | die Zivilisation | B2 | Civilizace | civilizācija |
| J928330 | die Zelle | B2 | Cela | kamera |
| J232913 | der Ranger | B2 | Strážce | mežsargs |
| J125022 | der Helikopter | B2 | Vrtulník | helikopters |
| J723529 | irgend | B2 | Nějaký | kaut |
| J714768 | das Schwert | B2 | Meč | zobens |
| J135877 | der Karton | B2 | Krabice | kartona kaste |
| J382403 | sichergehen | B2 | Ujistit se | pārliecināties |
| J393185 | der Fluch | B2 | Kletba | lāsts |
| J327901 | angucken | B2 | Prohlédnout si | apskatīt |
| J745728 | die Konzentration | B2 | Soustředění | koncentrēšanās |
| J914606 | die Trompete | B2 | Trubka | trompete |
| J781591 | die Enge | B2 | Těsnost | šaurība |
| J277931 | klauen | B2 | Ukrást | zagt |
| J966356 | bewaffnen | B2 | Ozbrojit | apbruņot |
| J784993 | die Option | B2 | Možnost | iespēja |
| J884090 | verwunden | B2 | Zranit | ievainot |
| J300203 | die Predigt | B2 | kázeň | sprediķis |
| J345934 | segnen | B2 | Žehnat | svētīt |
| J134568 | das Mail | B2 | E-mail | e-pasts |
| J283574 | wehren | B2 | brániť sa | aizstāvēties |
| J499593 | das Gebiss | B2 | Chrup | zobi |
| J123043 | der Albtraum | B2 | Noční můra | murgs |
| J424509 | die Emotion | B2 | Emoce | emocija |
| J997147 | der Berliner | B2 | Berlíňan | berlīnietis |
| J185695 | die Mutti | B2 | Maminka | mammīte |
| J932107 | mitfahren | B2 | Jet s | braukt līdzi |
| J590568 | englisch | B2 | Anglický | angļu |
| J943378 | wundervoll | B2 | Nádherný | brīnišķīgs |
| J997171 | der Abschaum | B2 | Spodina | padibenes |
| J886415 | die Predigt | B2 | Kázání | sprediķis |
| J700391 | ausliefern | B2 | Vydat | izdot |
| J549283 | vorgehen | B2 | Postupovat | rīkoties |
| J966957 | der Orden | B2 | Řád | ordenis |
| J524360 | zufolge | B2 | Podle | saskaņā ar |
| J854537 | hiervon | B2 | Z toho | no šī |
| J818875 | futtern | B2 | Baštit | ēst (sarunvalodā) |
| J330362 | umbringen | B2 | Zabít | nogalināt |
| J244546 | worauf | B2 | Na co | uz ko |
| J833001 | der Pirat | B2 | Pirát • pirāts | pirāts |
| J265438 | charmant | B2 | Okouzlující | burvīgs |
| J966101 | wiedererkennen | B2 | Poznat | atpazīt |
| J323267 | der Ermittler | B2 | Vyšetřovatel | izmeklētājs |
| J764494 | der Therapeut | B2 | Terapeut | terapeits |
| J886341 | der Papa | B2 | Táta | tētis |
| J871714 | die Dimension | B2 | Rozměr | dimensija |
| J165901 | primitiv | B2 | Primitivní | primitīvs |
| J877134 | runterkommen | B2 | Sejít dolů | nokāpt lejā |
| J135564 | der Freak | B2 | Podivín | dīvainis |
| J256191 | die Pasta | B2 | Těstoviny | pasta (makaroni) |
| J625529 | der Master | B2 | Magisterský titul | maģistra grāds |
| J255666 | rauslassen | B2 | Pustit ven | izlaist ārā |
| J479235 | das Ross | B2 | Oř | zirgs |
| J330754 | verbannen | B2 | Vyhostit | izraidīt |
| J625094 | winzig | B2 | Drobný | sīks |
| J306584 | definieren | B2 | Definovat | definēt |
| J655216 | zehn | B2 | Deset | desmit |
| J703129 | der Kommandant | B2 | Velitel | komandieris |
| J252512 | der Football | B2 | Americký fotbal | amerikāņu futbols |
| J503307 | kooperieren | B2 | Spolupracovat | sadarboties |
| J156271 | der Kommissar | B2 | Komisař | komisārs |
| J694956 | spirituell | B2 | Duchovní | garīgs |
| J912505 | der Altar | B2 | Oltář | altāris |
| J954712 | der Thron | B2 | Trůn | tronis |
| J548314 | der Franzose | B2 | Francouz | francūzis |
| J801672 | der Pool | B2 | Bazén | baseins |
| J651582 | das Meeting | B2 | Schůzka | sanāksme |
| J421902 | das Zeug | B2 | Věci | lietas |
| J485418 | aufbringen | B2 | Sehnat | sagādāt |
| J679411 | talentiert | B2 | Talentovaný | talantīgs |
| J562623 | medizinisch | B2 | Lékařský • medicīnisks | medicīnisks |
| J153783 | schnattern | B2 | Štěbetat | pļāpāt |
| J118391 | programmieren | B2 | Programovat | programmēt |
| J194857 | der Euro | B2 | Euro | eiro |
| J874543 | rumlaufen | B2 | Pobíhat | staigāt apkārt |
| J533251 | hinbringen | B2 | Donést | aiznest |
| J615950 | der Tiger | B2 | Tygr | tīģeris |
| J321380 | mitspielen | B2 | Hrát s | spēlēt līdzi |
| J770477 | quietschen | B2 | Vrzat | čīkstēt |
| J534560 | das Tagebuch | B2 | Deník | dienasgrāmata |
| J529410 | der Terrorist | B2 | Terorista | terorists |
| J384133 | die Meile | B2 | Míle | jūdze |
| J879953 | schubsen | B2 | Strčit | pagrūst |
| J245608 | der Pudel | B2 | Pudl | pūdelis |
| J902657 | das Autogramm | B2 | Autogram | autogrāfs |
| J924535 | nervig | B2 | Otravný | kaitinošs |
| J929710 | beschneiden | B2 | Prořezat | apgriezt |
| J926834 | sacht | B2 | Jemně | viegli |
| J493371 | der General | B2 | Generál | ģenerālis |
| J494423 | verschaffen | B2 | Opatřit | sagādāt |
| J527034 | der Donut | B2 | Kobliha | virtulis |
| J620704 | widerstehen | B2 | Odolat | pretoties |
| J407185 | der Flecken | B2 | Skvrna | traips |
| J233663 | betreten | B2 | Vstoupit | ieiet |
| J728140 | der Flieger | B2 | Letadlo | lidmašīna |
| J357564 | der Psychiater | B2 | Psychiatr | psihiatrs |
| J437989 | der Diener | B2 | Sluha | kalps |
| J119407 | die Witwe | B2 | Vdova | atraitne |
| J842995 | das Set | B2 | Sada | komplekts |
| J344664 | das Kompliment | B2 | Kompliment | kompliments |
| J868277 | betteln | B2 | Žebrat | ubagot |
| J640416 | die Suite | B2 | Apartmá | luksusnumurs |
| J289593 | flippen | B2 | Hodit si mincí | uzsist (monētu) |
| J763105 | auffliegen | B2 | Prasknout | tikt atklātam |
| J269111 | der Komplize | B2 | Spolupachatel | līdzdalībnieks |
| J771215 | das Ross | B2 | Oř • zirgs | zirgs |
| J436927 | die Ressource | B2 | Zdroj | resurss |
| J823550 | der Raub | B2 | Loupež | laupīšana |
| J626943 | rammen | B2 | Narazit | ietriekties |
| J506947 | davonkommen | B2 | Vyváznout | izsprukt |
| J387326 | die Fee | B2 | Víla | feja |
| J417972 | katholisch | B2 | Katolický | katolisks |
| J396479 | die Kombination | B2 | Kombinace | kombinācija |
| J398173 | leidenschaftlich | B2 | Vášnivý | kaislīgs |
| J588839 | die Bestie | B2 | Bestie | zvērs |
| J277280 | aushalten | B2 | Vydržet | izturēt |
| J949439 | die Karre | B2 | Rachotina | vecs auto |
| J313933 | piepen | B2 | Pípat | pīkstēt |
| J996590 | die Galaxie | B2 | Galaxie | galaktika |
| J727307 | der Schwachsinn | B2 | Nesmysl | muļķības |
| J533403 | wiedergutmachen | B2 | Napravit | izlabot |
| J208805 | wegkommen | B2 | Dostat se pryč | tikt prom |
| J387783 | der Abzug | B2 | Srážka | atvilkšana |
| J480144 | hurra | B2 | Hurá | urā |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J560875 | untergehen | B2 | Potopit se | nogrimt |
| J970129 | pusten | B2 | Foukat | pūst |
| J264127 | besagen | B2 | Znamenat | nozīmēt |
| J215744 | pinkeln | B2 | Čůrat | čurāt |
| J223525 | komplex | B2 | Složitý | komplekss |
| J703716 | weitergehen | B2 | Pokračovat | iet tālāk |
| J833514 | professionell | B2 | Profesionální | profesionāls |
| J220243 | der Trank | B2 | Lektvar | dzēriens |
| J530054 | der Bischof | B2 | Biskup | bīskaps |
| J878792 | der Krach | B2 | Hluk | troksnis |
| J582216 | flirten | B2 | Flirtovat | flirtēt |
| J331969 | der Transporter | B2 | Dodávka | furgons |
| J458458 | auffinden | B2 | Nalézt • atrast | atrast |
| J428971 | immerhin | B2 | Přece jen | tomēr |
| J739945 | zueinander | B2 | K sobě | vienam pret otru |
| J709443 | der Look | B2 | Vzhled | izskats |
| J125017 | scannen | B2 | Skenovat | skenēt |
| J791424 | geheimnisvoll | B2 | Tajemný | noslēpumains |
| J964912 | die Bande | B2 | Banda | banda |
| J187187 | vielmals | B2 | Mnohokrát | daudzkārt |
| J225346 | der Chinese | B2 | Číňan | ķīnietis |
| J492744 | nirgendwohin | B2 | Nikam | nekur |
| J768624 | lausig | B2 | Mizerný | nožēlojams |
| J926293 | die Patrouille | B2 | Hlídka | patruļa |
| J852515 | verflucht | B2 | Prokletý | nolādēts |
| J881568 | aufwecken | B2 | Vzbudit | pamodināt |
| J165482 | wund | B2 | odretý | ievainots |
| J879637 | verschonen | B2 | Ušetřit | saudzēt |
| J720262 | die Kreatur | B2 | Stvoření | radījums |
| J534819 | ausrasten | B2 | Vyletět | zaudēt savaldību |
| J722682 | ausleihen | B2 | Vyčítat | aizņemties |
| J200295 | massiv | B2 | Masivní | masīvs |
| J427694 | der Mandant | B2 | Klient | klients (advokāta) |
| J646214 | die Lektion | B2 | Lekce | mācība |
| J478208 | der/das Tattoo | B2 | Tetování | tetovējums |
| J283332 | der Herrscher | B2 | Vládce | valdnieks |
| J209669 | umlegen | B2 | Přeložit | nolikt (citādi) |
| J905600 | die Funktion | B2 | Funkce | funkcija |
| J387020 | herausfinden | B2 | Zjistit | noskaidrot |
| J640990 | die Halluzination | B2 | Halucinace | halucinācija |
| J481644 | wonach | B2 | Po čem | pēc kā |
| J997628 | das Medium | B2 | Médium | medijs |
| J762210 | der Marsch | B2 | Pochod | maršs |
| J227812 | ducken | B2 | Přikrčit se | pieliekties |
| J165552 | der Knast | B2 | Basa | cietums |
| J364614 | woanders | B2 | Jinde | kaut kur citur |
| J442214 | das Profil | B2 | Profil | profils |
| J695245 | pervers | B2 | Perverzní | perverss |
| J828511 | aufteilen | B2 | Rozdělit | sadalīt |
| J907075 | ungern | B2 | Nerad | negribīgi |
| J716610 | schiefgehen | B2 | Nevyjít | neizdoties |
| J255524 | der Besitz | B2 | Majetek | īpašums |
| J416191 | der Roboter | B2 | Robot | robots |
| J394933 | das Biest | B2 | Bestie | zvērs |
| J711356 | der Standort | B2 | Umístění | atrašanās vieta |
| J141834 | das Outfit | B2 | Oblečení | tērps |
| J458853 | runter | B2 | Dolů | lejā |
| J181154 | die Korrektur | B2 | Oprava | labojums |
