# UZDEVUMS: ukraiņu (UK) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/uk.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — UKRAIŅU (UK).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Literārā ukraiņu valoda (Правопис 2019). Darbības vārds — nenoteiksmes aspektu pāris „недок. • док.”; apostrofs ’ (U+2019). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J348247 | Deutschland | A1 | Німеччина | Vācija |
| J408795 | die Finnin | A1 | фінка | soma |
| J774985 | die Disco | A1 | дискотека | diskotēka |
| J948449 | duschen | A1 | приймати душ • прийняти душ | iet dušā |
| J552549 | circa | A1 | приблизно | apmēram |
| J106298 | abfliegen | A1 | вилітати • вилетіти | izlidot |
| J633809 | das Studium | A1 | навчання | studijas |
| J708658 | ausfüllen | A1 | заповнювати • заповнити | aizpildīt |
| J197637 | der/die Deutsche | A1 | німець | vācietis |
| J123592 | daneben | A1 | поруч | blakus |
| J885915 | später | A1 | пізніше | vēlāk |
| J766458 | die Durchsage | A1 | оголошення через гучномовець | paziņojums pa skaļruni |
| J746828 | das Praktikum | A1 | практика | prakse |
| J171485 | das Frühjahr | A1 | весна • pavasaris | pavasaris |
| J890774 | wunderbar | A1 | чудовий | brīnišķīgs |
| J601168 | die Finnin | A1 | фінка • soma | soma |
| J334373 | wir | A1 | ми | mēs |
| J150140 | aussehen | A1 | виглядати | izskatīties |
| J830952 | die Zeitung | A1 | газета | avīze |
| J694528 | die Auskunft | A1 | довідка | uzziņa |
| J581540 | die Hausaufgabe | A1 | домашнє завдання | mājasdarbs |
| J853508 | der/die Erwachsene | A1 | дорослий | pieaugušais |
| J110795 | die Entschuldigung | A1 | вибачення | atvainošanās |
| J887969 | die Freizeit | A1 | вільний час | brīvais laiks |
| J233785 | die Ansage | A1 | оголошення | paziņojums |
| J600263 | der Ausflug | A1 | екскурсія | ekskursija |
| J505445 | woher | A1 | звідки | no kurienes |
| J432288 | mitbringen | A1 | приносити з собою • принести з собою | atnest līdzi |
| J311387 | einkaufen | A1 | робити покупки • зробити покупки | iepirkties |
| J817144 | danke | A1 | дякую | paldies |
| J586208 | das Geburtsjahr | A1 | рік народження | dzimšanas gads |
| J880423 | das Einzelzimmer | A1 | одномісний номер | vienvietīgs numurs |
| J118361 | man | A1 | людина | (vispārīgs teikuma priekšmets) |
| J830314 | das Ausland | A1 | закордон | ārzemes |
| J108735 | der Ausländer | A1 | іноземець | ārzemnieks |
| J906852 | der Ehemann | A1 | чоловік | vīrs |
| J175400 | das Wort | A1 | слово | vārds |
| J367656 | wohnen | A1 | жити | dzīvot |
| J553676 | überweisen | A1 | переказувати • переказати | pārskaitīt |
| J614066 | möchten | A1 | хотіти | vēlēties |
| J309684 | Mexiko | A1 | Мексика | Meksika |
| J695307 | wohin | A1 | куди | uz kurieni |
| J713395 | der Finne | A1 | фін | soms |
| J668719 | der Vermieter | A1 | орендодавець | izīrētājs |
| J645152 | ankreuzen | A1 | позначати хрестиком • позначити хрестиком | atzīmēt ar krustiņu |
| J483821 | die Ehefrau | A1 | дружина | sieva |
| J980024 | das Apartment | A1 | апартаменти | apartaments |
| J991513 | die Wohnung | A1 | квартира | dzīvoklis |
| J910202 | der Test | A1 | тест | tests |
| J872884 | die Praxis | A1 | лікарський кабінет | ārsta prakse |
| J406164 | kriegen | A1 | отримувати • отримати | dabūt |
| J601527 | plus | A1 | плюс | plus |
| J715471 | der Hausmann | A1 | домогосподар | mājsaimnieks |
| J404537 | der Ausgang | A1 | вихід | izeja |
| J136844 | wunderbar | A1 | чудовий • brīnišķīgs | brīnišķīgs |
| J889021 | der Opa | A1 | дідусь | vectētiņš |
| J457775 | der Verkäufer | A1 | продавець | pārdevējs |
| J588617 | hallo | A1 | привіт | sveiki |
| J949470 | geöffnet | A1 | відчинено | atvērts |
| J371607 | ausmachen | A1 | вимикати • вимкнути | izslēgt |
| J289698 | der Hausmann | A1 | хотіти | mājsaimnieks |
| J906498 | das Doppelzimmer | A1 | двомісний номер | divvietīgs numurs |
| J121648 | der Mexikaner | A1 | мексиканець | meksikānis |
| J269050 | das Baby | A1 | немовля | zīdainis |
| J823304 | die Fahrkarte | A1 | квиток | braukšanas biļete |
| J497390 | das Fahrrad | A1 | велосипед | velosipēds |
| J322795 | zahlen | A1 | платити • заплатити | maksāt |
| J520522 | geschlossen | A1 | зачинено | slēgts |
| J167074 | der Arbeitsplatz | A1 | робоче місце | darbavieta |
| J320086 | tschüss | A1 | бувай | atā |
| J835268 | Finnland | A1 | Фінляндія | Somija |
| J556614 | der Geburtsort | A1 | місце народження | dzimšanas vieta |
| J325414 | die Oma | A1 | бабуся | vecmāmiņa |
| J592022 | minus | A1 | мінус | mīnus |
| J532408 | das Hobby | A1 | хобі | hobijs |
| J576773 | der Familienname | A1 | прізвище | uzvārds |
| J428179 | das Frühjahr | A1 | весна | pavasaris |
| J966369 | die Woche | A1 | тиждень | nedēļa |
| J168190 | buchstabieren | A1 | називати по літерах • назвати по літерах | nosaukt pa burtiem |
| J298259 | der Türke | A1 | турок | turks |
| J703970 | die Aussage | A1 | висловлювання | apgalvojums |
| J493644 | mitkommen | A1 | іти разом • піти разом | nākt līdzi |
| J605950 | die Papiere | A1 | документи | dokumenti |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J657246 | Europa | A2 | Європа | Eiropa |
| J240978 | das Rezept | A2 | рецепт | recepte |
| J833397 | wünschen | A2 | бажати • побажати | vēlēt |
| J568135 | der Arbeitstag | A2 | робочий день | darbdiena |
| J785988 | die Zahl | A2 | число | skaitlis |
| J550501 | zeigen | A2 | показувати • показати | rādīt |
| J253114 | als | A2 | як | kā |
| J919033 | der Supermarkt | A2 | супермаркет • lielveikals | lielveikals |
| J572228 | ausruhen | A2 | відпочивати • відпочити | atpūsties |
| J895906 | der Mechaniker | A2 | механік | mehāniķis |
| J401543 | vorher | A2 | заздалегідь | iepriekš |
| J208021 | das Produkt | A2 | продукт | produkts |
| J576322 | stressig | A2 | напружений | saspringts |
| J594907 | beenden | A2 | закінчувати • закінчити | pabeigt |
| J214701 | diskutieren | A2 | обговорювати • обговорити | diskutēt |
| J740052 | der Fahrplan | A2 | розклад руху | kustības saraksts |
| J833072 | der Motorroller | A2 | моторолер | motorollers |
| J930577 | der Wunsch | A2 | бажання | vēlēšanās |
| J897250 | der/das Blog | A2 | блог | blogs |
| J290711 | die Ausbildung | A2 | освіта | izglītība |
| J622376 | das Team | A2 | команда | komanda |
| J266674 | donnerstags | A2 | по четвергах | ceturtdienās |
| J554120 | die Ahnung | A2 | передчуття | nojauta |
| J692917 | die Ermäßigung | A2 | скидка | atlaide |
| J366971 | die Zeitschrift | A2 | журнал | žurnāls |
| J522887 | das Radio | A2 | радіо | radio |
| J987130 | der Name | A2 | ім’я | vārds (personas) |
| J687993 | der Witz | A2 | анекдот | joks |
| J253526 | der Star | A2 | зірка | zvaigzne |
| J546101 | der Polizist | A2 | поліцейський | policists |
| J621516 | der Schweizer | A2 | швейцарець | šveicietis |
| J458273 | sonntags | A2 | по неділях | svētdienās |
| J668671 | wirklich | A2 | справді | tiešām |
| J594271 | wenigstens | A2 | принаймні | vismaz |
| J639682 | die Gabel | A2 | виделка | dakša |
| J591943 | blöd | A2 | дурний | stulbs |
| J188185 | das Schlafzimmer | A2 | спальня | guļamistaba |
| J491741 | das Projekt | A2 | проєкт | projekts |
| J333280 | das Konzert | A2 | супермаркет | koncerts |
| J428283 | außer | A2 | крім | izņemot |
| J135432 | die Verspätung | A2 | запізнення | kavēšanās |
| J792357 | das Poster | A2 | плакат | plakāts |
| J465546 | der Krimi | A2 | детектив | detektīvfilma |
| J916286 | samstags | A2 | по суботах | sestdienās |
| J310350 | das Stockwerk | A2 | поверх | stāvs |
| J448725 | freitags | A2 | по п’ятницях | piektdienās |
| J297606 | das Tablet | A2 | планшет | planšetdators |
| J316192 | hoffentlich | A2 | сподіваюся | cerams |
| J633632 | der Techniker | A2 | технік | tehniķis |
| J287454 | nebenan | A2 | по сусідству | blakus |
| J989691 | ausgeben | A2 | витрачати • витратити | tērēt |
| J221004 | surfen | A2 | сидіти в інтернеті | sērfot |
| J219210 | die Kenntnisse | A2 | знання | zināšanas |
| J763664 | der Winter | A2 | зима | ziema |
| J931702 | nächste | A2 | наступний | nākamais |
| J254315 | raus | A2 | назовні | ārā |
| J973845 | online | A2 | онлайн | tiešsaistē |
| J133525 | der Club | A2 | клуб | klubs |
| J526600 | Luxemburg | A2 | Люксембург | Luksemburga |
| J522121 | der Angestellter | A2 | службовець | darbinieks |
| J758797 | typisch | A2 | типовий | tipisks |
| J339853 | das Festival | A2 | фестиваль | festivāls |
| J742460 | der Krankenpfleger | A2 | медбрат | medbrālis |
| J356509 | die Suppe | A2 | суп | zupa |
| J882437 | luxemburgisch | A2 | люксембурзький | luksemburgiešu |
| J565867 | der Umzug | A2 | переїзд | pārcelšanās |
| J393244 | der Stadtplan | A2 | план міста | pilsētas plāns |
| J731436 | fotografieren | A2 | фотографувати • сфотографувати | fotografēt |
| J442374 | basteln | A2 | майструвати • змайструвати | meistarot |
| J657640 | sympathisch | A2 | симпатичний | simpātisks |
| J265208 | witzig | A2 | дотепний | asprātīgs |
| J885846 | komisch | A2 | дивний | dīvains |
| J768202 | kontrollieren | A2 | контролювати • проконтролювати | pārbaudīt |
| J478747 | der Auszubildender | A2 | учень | māceklis |
| J328942 | fantastisch | A2 | фантастичний | fantastisks |
| J284377 | chatten | A2 | листуватися в чаті | čatot |
| J534037 | online | A2 | відповідати на • відповісти на | tiešsaistē |
| J458589 | auspacken | A2 | розпаковувати • розпакувати | izsaiņot |
| J217463 | romantisch | A2 | романтичний | romantisks |
| J519142 | vorn | A2 | попереду | priekšā |
| J425241 | planen | A2 | планувати • запланувати | plānot |
| J708643 | der Hamburger | A2 | гамбургер | hamburgers |
| J388419 | die Baustelle | A2 | будівництво | būvlaukums |
| J415413 | schweizerisch | A2 | швейцарський | šveiciešu |
| J918395 | der Handwerker | A2 | ремісник | amatnieks |
| J315157 | die Reinigung | A2 | хімчистка | ķīmiskā tīrītava |
| J113998 | das Quiz | A2 | вікторина | viktorīna |
| J446242 | super | A2 | супер | lielisks |
| J271173 | beantworten | A2 | відповідати на • відповісти на | atbildēt |
| J728216 | das Taschengeld | A2 | кишенькові гроші | kabatas nauda |
| J866260 | das Konzert | A2 | концерт | koncerts |
| J393837 | ausgehen | A2 | виходити • вийти | iziet (izklaidēties) |
| J245205 | die Fundsachen | A2 | знахідки | atrastās mantas |
| J603816 | der Techniker | A2 | передчуття | tehniķis |
| J753041 | der Luxemburger | A2 | люксембуржець | luksemburgietis |
| J652704 | der/das Laptop | A2 | ноутбук | klēpjdators |
| J847138 | die Geldbörse | A2 | гаманець | maks |
| J843392 | der Workshop | A2 | майстер-клас | darbnīca |
| J339587 | der Rundgang | A2 | обхід | apskates gājiens |
| J722584 | der Österreicher | A2 | австрієць | austrietis |
| J181499 | der Babysitter | A2 | няня | aukle |
| J513198 | die Wolke | A2 | хмара | mākonis |
| J842780 | aufregend | A2 | хвилюючий | aizraujošs |
| J681545 | die Wurst | A2 | ковбаса | desa |
| J434625 | die Grippe | A2 | грип | gripa |
| J731705 | dienstags | A2 | по вівторках | otrdienās |
| J918935 | leidtun | A2 | шкодувати • пошкодувати | būt žēl |
| J266483 | Österreich | A2 | Австрія | Austrija |
| J116504 | der Supermarkt | A2 | супермаркет | lielveikals |
| J390242 | renovieren | A2 | ремонтувати • відремонтувати | remontēt |
| J399726 | der Fotoapparat | A2 | фотоапарат | fotoaparāts |
| J619121 | mittwochs | A2 | по середах | trešdienās |
| J673048 | der Ehepartner | A2 | подружжя | laulātais draugs |
| J942726 | montags | A2 | по понеділках | pirmdienās |
| J741572 | viermal | A2 | чотири рази | četras reizes |
| J152591 | buchen | A2 | бронювати | rezervēt |
| J418671 | die Süßigkeiten | A2 | солодощі | saldumi |
| J239209 | wenigstens | A2 | няня | vismaz |
| J849434 | sportlich | A2 | спортивний | sportisks |
| J142113 | der Tipp | A2 | порада | padoms |
| J673128 | die Ampel | A2 | світлофор | luksofors |
| J988679 | österreichisch | A2 | австрійський | austriešu |
| J449737 | das Wohnzimmer | A2 | вітальня | dzīvojamā istaba |
| J687283 | der Zahn | A2 | зуб | zobs |
| J365890 | die Nudel | A2 | локшина | nūdele |
| J836432 | der Zettel | A2 | записка | zīmīte |
| J674644 | die Ermäßigung | A2 | знижка | atlaide |
| J647031 | das Zentrum | A2 | центр | centrs |
| J195047 | der/das Link | A2 | посилання | saite |
| J191883 | der Sportplatz | A2 | спортивний майданчик | sporta laukums |
| J781601 | preiswert | A2 | недорогий | izdevīgs |
| J976201 | das Zelt | A2 | намет | telts |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J275171 | der Protest | B1 | протест | protests |
| J766961 | der Swimmingpool | B1 | басейн | peldbaseins |
| J936894 | die Übersetzung | B1 | переклад | tulkojums |
| J221909 | die Förderung | B1 | підтримка | atbalsts |
| J416693 | der Rechner | B1 | комп’ютер | dators |
| J785471 | ausreichen | B1 | вистачати • вистачити | pietikt |
| J771786 | die Aushilfe | B1 | тимчасовий працівник | palīgstrādnieks |
| J173553 | die Kindertagesstätte | B1 | дитячий садок | bērnudārzs |
| J186490 | Wunder | B1 | диво | brīnums |
| J557703 | googeln | B1 | гуглити • загуглити | meklēt Google |
| J117015 | schminken | B1 | фарбуватися • нафарбуватися | grimēties |
| J275852 | Medien | B1 | ЗМІ | plašsaziņas līdzekļi |
| J693863 | das Trinkgeld | B1 | чайові | dzeramnauda |
| J468344 | nützen | B1 | бути корисним • noderēt | noderēt |
| J922117 | installieren | B1 | сигналити • посигналити | instalēt |
| J524631 | der Geldautomat | B1 | банкомат | bankomāts |
| J285242 | tippen | B1 | друкувати • надрукувати | rakstīt (uz tastatūras) |
| J838920 | der Antwortbogen | B1 | бланк відповідей | atbilžu lapa |
| J832275 | die Biologie | B1 | біологія | bioloģija |
| J175525 | soviel | B1 | наскільки | cik |
| J630444 | hupen | B1 | сигналити • посигналити | taurēt |
| J966669 | aufwachen | B1 | прокидатися • прокинутися | pamosties |
| J201532 | die Zeile | B1 | рядок | rinda |
| J122483 | der Bundesrat | B1 | бундесрат | Bundesrāts |
| J826472 | gewöhnt | B1 | звиклий | pieradis |
| J327860 | statistisch | B1 | статистичний | statistisks |
| J567254 | der Unternehmer | B1 | підприємець | uzņēmējs |
| J414523 | die Theorie | B1 | теорія | teorija |
| J608570 | maximal | B1 | максимально | maksimāli |
| J777124 | das Hühnchen | B1 | курка | cālis |
| J760494 | das Zertifikat | B1 | сертифікат | sertifikāts |
| J644397 | zuordnen | B1 | зіставляти • зіставити | piekārtot |
| J427707 | das Lexikon | B1 | енциклопедія | enciklopēdija |
| J222789 | gleichfalls | B1 | взаємно | tāpat arī jums |
| J390740 | abheben | B1 | знімати • зняти | izņemt (naudu) |
| J640210 | türkisch | B1 | турецький | turku |
| J221225 | der Bürgermeister | B1 | мер | mērs |
| J696193 | unheimlich | B1 | моторошний | baismīgs |
| J995723 | ernsthaft | B1 | серйозний | nopietns |
| J561498 | das Kennzeichen | B1 | номерний знак | numura zīme |
| J813163 | ausrichten | B1 | переказувати • переказати | nodot (ziņu) |
| J528330 | das Zertifikat | B1 | розлучений | sertifikāts |
| J372947 | runterwerfen | B1 | скидати вниз • скинути вниз | nomest lejā |
| J199353 | kopieren | B1 | копіювати • скопіювати | kopēt |
| J171185 | der Fachmann | B1 | фахівець | speciālists |
| J160950 | regional | B1 | регіональний | reģionāls |
| J399655 | twittern | B1 | писати в твіттері | tvītot |
| J957788 | betreuen | B1 | опікуватися | aprūpēt |
| J104727 | das Studio | B1 | студія | studija |
| J958760 | gucken | B1 | дивитися • подивитися | skatīties |
| J396660 | einzahlen | B1 | вносити • внести | iemaksāt |
| J979048 | die Rufnummer | B1 | претензія | tālruņa numurs |
| J105870 | der Einbruch | B1 | крадіжка зі зломом | ielaušanās |
| J884447 | der Notruf | B1 | екстрений виклик | ārkārtas izsaukums |
| J801390 | fair | B1 | чесний | godīgs |
| J459107 | sinnvoll | B1 | доцільний | jēgpilns |
| J845155 | voneinander | B1 | одне від одного | vienam no otra |
| J752913 | die Überweisung | B1 | грошовий переказ | pārskaitījums |
| J730777 | zuordnen | B1 | реальність | piekārtot |
| J830114 | nützen | B1 | бути корисним | noderēt |
| J187267 | der Hersteller | B1 | виробник | ražotājs |
| J192775 | aufschreiben | B1 | записувати • записати | pierakstīt |
| J183603 | erkältet | B1 | застуджений | saaukstējies |
| J344621 | farbig | B1 | кольоровий | krāsains |
| J934300 | der Übersetzer | B1 | перекладач | tulkotājs |
| J352508 | die Milliarde | B1 | мільярд | miljards |
| J882319 | hinterher | B1 | потім | pēc tam |
| J506394 | die Klassenarbeit | B1 | контрольна робота | kontroldarbs |
| J429766 | der Profi | B1 | профі | profesionālis |
| J971143 | der Kunststoff | B1 | пластмаса | plastmasa |
| J345993 | die Versichertenkarte | B1 | картка медичного страхування | apdrošināšanas karte |
| J913140 | der Respekt | B1 | повага | cieņa |
| J485092 | der Gehsteig | B1 | тротуар | ietve |
| J906918 | tagsüber | B1 | удень | dienā |
| J523949 | chic | B1 | шикарний | elegants |
| J444521 | der Azubi | B1 | учень | māceklis |
| J102138 | zukünftig | B1 | майбутній | nākotnes |
| J253019 | dauernd | B1 | постійно | nepārtraukti |
| J603119 | zahlreich | B1 | численний | daudzi |
| J199294 | der Metzger | B1 | м’ясник • miesnieks | miesnieks |
| J232841 | speziell | B1 | спеціальний | īpašs |
| J193136 | Ostsee | B1 | Балтійське море | Baltijas jūra |
| J164817 | die Ausfahrt | B1 | з’їзд | izbrauktuve |
| J266720 | die Zahnbürste | B1 | зубна щітка | zobu birste |
| J466503 | vormittags | B1 | до обіду | priekšpusdienā |
| J433400 | rauf | B1 | нагору | augšā |
| J212240 | der Ausdruck | B1 | вираз | izteiciens |
| J466312 | spazieren | B1 | гуляти | pastaigāties |
| J999959 | der Steward | B1 | стюард | stjuarts |
| J157805 | ängstlich | B1 | боязкий | bailīgs |
| J723649 | das Buffet | B1 | шведський стіл | bufete |
| J299045 | die Umfrage | B1 | опитування | aptauja |
| J324719 | virtuell | B1 | віртуальний | virtuāls |
| J881003 | feststehen | B1 | бути вирішеним | būt noteiktam |
| J983930 | die City | B1 | центр міста | pilsētas centrs |
| J317264 | unterschiedlich | B1 | різний | atšķirīgs |
| J495831 | der Ukrainer | B1 | українець | ukrainis |
| J520076 | die Migration | B1 | міграція | migrācija |
| J671920 | der Intensivkurs | B1 | інтенсивний курс | intensīvais kurss |
| J406976 | das Suchtmittel | B1 | засіб, що викликає залежність | atkarību izraisoša viela |
| J661829 | die Wolle | B1 | вовна | vilna |
| J728626 | der Tourismus | B1 | туризм | tūrisms |
| J174372 | die Übernachtung | B1 | ночівля | nakšņošana |
| J596037 | der Pinguin | B1 | пінгвін | pingvīns |
| J973699 | traditionell | B1 | традиційний | tradicionāls |
| J503795 | das Smartphone | B1 | смартфон | viedtālrunis |
| J755047 | die Distanz | B1 | відстань | attālums |
| J474662 | alternativ | B1 | альтернативний | alternatīvs |
| J150982 | der/das Plastik | B1 | пластик | plastmasa |
| J267212 | die Plattform | B1 | платформа | platforma |
| J570759 | das Mobiltelefon | B1 | мобільний телефон | mobilais tālrunis |
| J690102 | der Trend | B1 | тенденція | tendence |
| J588112 | beantragen | B1 | подавати заяву • подати заяву | pieprasīt |
| J675899 | die Akademie | B1 | академія | akadēmija |
| J642075 | der Anbieter | B1 | постачальник послуг | pakalpojumu sniedzējs |
| J812095 | das Golfspiel | B1 | гра в гольф | golfa spēle |
| J519581 | das Jahrtausend | B1 | тисячоліття | gadu tūkstotis |
| J127046 | umso | B1 | двірник | jo |
| J536565 | der Snack | B1 | перекуска | uzkoda |
| J131882 | flexibel | B1 | гнучкий | elastīgs |
| J998249 | zusätzlich | B1 | додатковий | papildu |
| J582195 | der Beleg | B1 | чек | čeks |
| J852398 | rechtlich | B1 | правовий | juridisks |
| J481702 | spüren | B1 | відчувати • відчути | sajust |
| J531449 | der Rabatt | B1 | знижка | atlaide |
| J876038 | die Software | B1 | програмне забезпечення | programmatūra |
| J361023 | die Präsentation | B1 | презентація | prezentācija |
| J503939 | national | B1 | національний | nacionāls |
| J844541 | die Kommunikation | B1 | спілкування | saziņa |
| J631417 | jederzeit | B1 | будь-коли | jebkurā laikā |
| J509758 | sodass | B1 | так що | tā ka |
| J997921 | ausdrucken | B1 | роздруковувати • роздрукувати | izdrukāt |
| J244381 | begeistert | B1 | захоплений | sajūsmināts |
| J740237 | der Spot | B1 | рекламний ролик | reklāmas klips |
| J178395 | anzeigen | B1 | заявляти в поліцію • заявити в поліцію | ziņot (policijai) |
| J678043 | vorhaben | B1 | мати намір | plānot |
| J834100 | zurechtkommen | B1 | давати раду • дати раду | tikt galā |
| J309577 | das Cola | B1 | кола | kola |
| J351863 | der Elefant | B1 | слон | zilonis |
| J973717 | schick | B1 | шикарний | elegants |
| J380816 | der Wohnsitz | B1 | місце реєстрації | dzīvesvieta (deklarētā) |
| J327743 | der Manager | B1 | менеджер | menedžeris |
| J786606 | hochladen | B1 | завантажувати • завантажити | augšupielādēt |
| J472968 | die Zeugin | B1 | свідкиня | lieciniece |
| J942549 | der Metzger | B1 | м’ясник | miesnieks |
| J307160 | finanziell | B1 | фінансовий | finansiāls |
| J626157 | kritisch | B1 | критичний | kritisks |
| J239742 | dekorieren | B1 | прикрашати • прикрасити | dekorēt |
| J736744 | stilistisch | B1 | стилістичний | stilistisks |
| J152148 | die Qualifikation | B1 | кваліфікація | kvalifikācija |
| J768216 | die Fantasie | B1 | фантазія | fantāzija |
| J515536 | die Ausgabe | B1 | випуск | izdevums |
| J753354 | verliebt | B1 | закоханий | iemīlējies |
| J920695 | ungewöhnlich | B1 | незвичайний | neparasts |
| J502702 | auseinander | B1 | окремо | šķirti |
| J729599 | städtisch | B1 | міський | pilsētas |
| J165255 | live | B1 | у прямому ефірі | tiešraidē |
| J966223 | spätestens | B1 | не пізніше | vēlākais |
| J141202 | die Wissenschaft | B1 | наука | zinātne |
| J256754 | die Mülltonne | B1 | сміттєвий бак • atkritumu konteiners | atkritumu konteiners |
| J377771 | der Klick | B1 | клік | klikšķis |
| J710056 | der Wohnort | B1 | місце проживання | dzīvesvieta |
| J414243 | die Bedienungsanleitung | B1 | інструкція з експлуатації | lietošanas instrukcija |
| J222177 | das Mountainbike | B1 | гірський велосипед | kalnu velosipēds |
| J896130 | das Amt | B1 | установа | iestāde |
| J676685 | zählen | B1 | рахувати • порахувати | skaitīt |
| J205554 | die Wanderung | B1 | похід | pārgājiens |
| J971476 | der Anspruch | B1 | претензія | prasība |
| J513377 | die Mobilität | B1 | мобільність | mobilitāte |
| J108570 | die Bestätigung | B1 | підтвердження | apstiprinājums |
| J262550 | geschieden | B1 | розлучений | šķīries |
| J827584 | die Konkurrenz | B1 | конкуренція | konkurence |
| J593804 | die DVD | B1 | DVD | DVD |
| J294180 | irgendwann | B1 | колись | kādreiz |
| J371200 | zelten | B1 | жити в наметі | dzīvot teltī |
| J601772 | waagerecht | B1 | горизонтальний | horizontāls |
| J827307 | die Metropole | B1 | мегаполіс | metropole |
| J683247 | die Mathe | B1 | математика | matemātika |
| J395192 | die Vermittlung | B1 | посередництво | starpniecība |
| J630737 | die Zange | B1 | кліщі | knaibles |
| J535251 | die Zeichnung | B1 | малюнок | zīmējums |
| J374032 | operieren | B1 | оперувати | operēt |
| J235815 | das Golf | B1 | гольф | golfs |
| J944151 | das Modul | B1 | модуль | modulis |
| J830493 | die Zahncreme | B1 | зубна паста | zobu pasta |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J571763 | präsentieren | B1 | представляти • представити | prezentēt |
| J801015 | der Bauernhof | B1 | ферма | lauku sēta |
| J636108 | abmachen | B1 | домовлятися • домовитися | vienoties |
| J800285 | wütend | B1 | розлючений | nikns |
| J393997 | die Reportage | B1 | репортаж | reportāža |
| J935991 | ausreichend | B1 | достатній | pietiekams |
| J404536 | das Tennis | B1 | теніс | teniss |
| J719571 | das Alphabet | B1 | абетка | alfabēts |
| J351304 | anschaffen | B1 | придбавати • придбати | iegādāties |
| J690527 | tanken | B1 | заправлятися • заправитися | uzpildīt degvielu |
| J354154 | überprüfen | B1 | перевіряти • перевірити | pārbaudīt |
| J970891 | ukrainisch | B1 | український | ukraiņu |
| J892868 | der Verlierer | B1 | переможений | zaudētājs |
| J520485 | der Praktikant | B1 | практикант | praktikants |
| J223110 | Reform | B1 | реформа | reforma |
| J987533 | der Akku | B1 | акумулятор | akumulators |
| J861146 | worüber | B1 | про що | par ko |
| J559691 | die Erhöhung | B1 | підвищення | paaugstinājums |
| J126565 | die Berufsschule | B1 | професійне училище | arodskola |
| J511661 | der Verbrecher | B1 | злочинець | noziedznieks |
| J511934 | die Zutaten | B1 | інгредієнти | sastāvdaļas |
| J804902 | hinweisen | B1 | вказувати • вказати | norādīt |
| J609386 | wiederholt | B1 | неодноразово | atkārtoti |
| J110697 | öfter | B1 | частіше | biežāk |
| J456370 | der Migrant | B1 | мігрант | migrants |
| J100830 | genauso | B1 | так само | tieši tāpat |
| J574479 | die Anwältin | B1 | адвокатка | advokāte |
| J281108 | genehmigen | B1 | дозволяти • дозволити | atļaut |
| J311700 | das Hilfsmittel | B1 | допоміжний засіб | palīglīdzeklis |
| J663534 | der Strafzettel | B1 | штраф | soda kvīts |
| J918835 | der Kopierer | B1 | копіювальний апарат | kopētājs |
| J481250 | die Trennung | B1 | розставання | šķiršanās |
| J403228 | die Vollzeit | B1 | повний робочий день | pilna slodze |
| J363228 | violett | B1 | фіолетовий | violets |
| J535083 | die Fitness | B1 | фітнес | fitness |
| J715214 | betrunken | B1 | п’яний | piedzēries |
| J306947 | der Umtausch | B1 | обмін | apmaiņa |
| J724513 | der Kursleiter | B1 | керівник курсу | kursa vadītājs |
| J349504 | ausschließen | B1 | виключати • виключити | izslēgt |
| J524506 | die Struktur | B1 | структура | struktūra |
| J204985 | vorhin | B1 | щойно | nupat |
| J225784 | der Transport | B1 | транспорт | transports |
| J877595 | die Statistik | B1 | статистика | statistika |
| J357619 | die Enttäuschung | B1 | розчарування | vilšanās |
| J307065 | der Nationalfeiertag | B1 | національне свято | valsts svētki |
| J615060 | ausfallen | B1 | скасовуватися • скасуватися | nenotikt |
| J889790 | ankündigen | B1 | оголошувати • оголосити | paziņot |
| J529349 | zuschauen | B1 | спостерігати | skatīties |
| J525849 | der Wirt | B1 | господар корчми | krodzinieks |
| J567357 | inklusive | B1 | тераса | ieskaitot |
| J680161 | befriedigend | B1 | задовільний | apmierinošs |
| J744941 | hinterher | B1 | програмне забезпечення | pēc tam |
| J234325 | der Ingenieur | B1 | інженер | inženieris |
| J921430 | begrenzt | B1 | обмежений | ierobežots |
| J898542 | theoretisch | B1 | теоретичний | teorētisks |
| J219177 | okay | B1 | гаразд | labi |
| J155525 | der/die Tote | B1 | небіжчик | mirušais |
| J180257 | die Mahnung | B1 | нагадування про платіж | atgādinājums (par parādu) |
| J906960 | das Girokonto | B1 | поточний рахунок | norēķinu konts |
| J394748 | staubsaugen | B1 | пилососити • пропилососити | sūkt putekļus |
| J967002 | die Gitarre | B1 | гітара | ģitāra |
| J173233 | der/das Terminal | B1 | термінал | terminālis |
| J197426 | die Betreuung | B1 | догляд | aprūpe |
| J901090 | die Reklame | B1 | реклама | reklāma |
| J862092 | verschmutzen | B1 | забруднювати • забруднити | piesārņot |
| J757110 | Tierpark | B1 | зоопарк | zooloģiskais dārzs |
| J545677 | die Unterlagen | B1 | документи | dokumenti |
| J616468 | anerkennen | B1 | визнавати • визнати | atzīt |
| J642519 | die Müllabfuhr | B1 | вивезення сміття | atkritumu izvešana |
| J530332 | der Hausmeister | B1 | двірник | apsaimniekotājs |
| J909586 | anhaben | B1 | бути вдягненим у | būt mugurā |
| J527795 | das Abo | B1 | передплата | abonements |
| J565303 | die Feuerwehr | B1 | пожежна служба | ugunsdzēsēji |
| J570490 | die Halbpension | B1 | напівпансіон | pusiepansija |
| J453264 | der Schreck | B1 | переляк | izbīlis |
| J640993 | realistisch | B1 | реалістичний | reālistisks |
| J343598 | verpflegen | B1 | годувати • нагодувати | ēdināt |
| J920642 | interkulturell | B1 | межкультурный | starpkultūru |
| J892370 | der Architekt | B1 | архитектор | arhitekts |
| J282176 | das Mineralwasser | B1 | мінеральна вода | minerālūdens |
| J733466 | einschließlich | B1 | включно | ieskaitot |
| J555706 | die Show | B1 | шоу | šovs |
| J481559 | Ukraine | B1 | Україна | Ukraina |
| J392191 | der Lerner | B1 | учень | apguvējs |
| J741740 | die Teilzeit | B1 | неповний робочий день | nepilna slodze |
| J264323 | die Therapie | B1 | терапія | terapija |
| J957985 | zusagen | B1 | погоджуватися • погодитися | piekrist |
| J146506 | minimal | B1 | мінімальний | minimāls |
| J307438 | der/die Studierende | B1 | студент | students |
| J411404 | das Waschmittel | B1 | пральний порошок | mazgāšanas līdzeklis |
| J852827 | kaputtmachen | B1 | ламати • зламати | salauzt |
| J502318 | das Steak | B1 | стейк | steiks |
| J255176 | das Wörterbuch | B1 | словник | vārdnīca |
| J386716 | die Realität | B1 | реальність | realitāte |
| J506590 | selber | B1 | сам | pats |
| J398237 | die Entscheidung | B1 | рішення | lēmums |
| J950380 | die Rufnummer | B1 | номер телефону | tālruņa numurs |
| J487195 | die Erholung | B1 | відпочинок | atpūta |
| J364246 | die Mülltonne | B1 | сміттєвий бак | atkritumu konteiners |
| J478130 | die Wiederholung | B1 | повторення | atkārtojums |
| J117181 | der Lift | B1 | ліфт | lifts |
| J314717 | viertens | B1 | по-четверте | ceturtkārt |
| J677101 | abbiegen | B1 | повертати • повернути | nogriezties |
| J650145 | die Forderung | B1 | вимога | prasība |
| J561667 | die Ausnahme | B1 | виняток | izņēmums |
| J740182 | die Tradition | B1 | традиція | tradīcija |
| J841393 | das Sandwich | B1 | сендвіч | sviestmaize |
| J636778 | der Betreuer | B1 | опікун | aprūpētājs |
| J117353 | die Veranstaltung | B1 | бундесрат | pasākums |
| J635084 | das Kennzeichen | B1 | чесний | numura zīme |
| J350024 | digital | B1 | цифровий | digitāls |
| J741171 | inklusive | B1 | включно з | ieskaitot |
| J943680 | die Badewanne | B1 | ванна | vanna |
| J852388 | ausschließlich | B1 | виключно | tikai |
| J882051 | die Arbeitsstelle | B1 | місце роботи | darbavieta |
| J966868 | außen | B1 | зовні | ārpusē |
| J104431 | vermissen | B1 | сумувати | ilgoties |
| J156683 | neulich | B1 | нещодавно | nesen |
| J217539 | abonnieren | B1 | передплачувати • передплатити | abonēt |
| J484763 | zerstören | B1 | руйнувати • зруйнувати | iznīcināt |
| J169580 | der Alltag | B1 | повсякдення | ikdiena |
| J432282 | der Tagesablauf | B1 | розпорядок дня | dienas kārtība |
| J976887 | strafbar | B1 | наказуемый | sodāms |
| J510264 | der Kontinent | B1 | континент | kontinents |
| J733129 | die Technologie | B1 | технологія | tehnoloģija |
| J169494 | der/die Kranke | B1 | хворий | slimnieks |
| J711309 | der Bundespräsident | B1 | федеральний президент | federālais prezidents |
| J454218 | pauschal | B1 | загальний | kopumā |
| J710485 | die Unterstützung | B1 | підтримка | atbalsts |
| J178359 | der Friede | B1 | мир | miers |
| J955748 | die Verabredung | B1 | зустріч | tikšanās |
| J416584 | die Steckdose | B1 | розетка | kontaktligzda |
| J137324 | die Schulden | B1 | борги | parādi |
| J947894 | die Begründung | B1 | обґрунтування | pamatojums |
| J202289 | der Bundeskanzler | B1 | федеральний канцлер | federālais kanclers |
| J633118 | die Überzeugung | B1 | переконання | pārliecība |
| J601565 | vergnügt | B1 | веселий | jautrs |
| J234250 | die Zweitsprache | B1 | друга мова | otrā valoda |
| J780927 | der Mieter | B1 | орендар | īrnieks |
| J989989 | fällig | B1 | що підлягає оплаті | maksājams |
| J117760 | der Laster | B1 | вантажівка | kravas automašīna |
| J527989 | die Vermietung | B1 | здавання в оренду | izīrēšana |
| J219245 | normalerweise | B1 | зазвичай | parasti |
| J146080 | der Radfahrer | B1 | велосипедист | velosipēdists |
| J883241 | die Kneipe | B1 | пивниця | krogs |
| J758408 | das Souvenir | B1 | сувенір | suvenīrs |
| J987982 | die Fortbildung | B1 | підвищення кваліфікації | kvalifikācijas celšana |
| J796216 | der Zeuge | B1 | свідок | liecinieks |
| J237132 | das Netzwerk | B1 | мережа | tīkls |
| J293630 | der Umweltschutz | B1 | охорона довкілля | vides aizsardzība |
| J438387 | der Pfleger | B1 | доглядач | kopējs |
| J347535 | beruflich | B1 | професійний | profesionāls |
| J895833 | Schweiz | B1 | Швейцарія | Šveice |
| J481203 | die Fachfrau | B1 | фахівчиня | speciāliste |
| J822830 | die Terrasse | B1 | тераса | terase |
| J288798 | der Knödel | B1 | галушка | klimpa |
| J472868 | die Infektion | B1 | інфекція | infekcija |
| J510160 | zentral | B1 | центральний | centrāls |
| J691189 | der Krankenwagen | B1 | швидка допомога | ātrā palīdzība |
| J213998 | die Reservierung | B1 | бронювання | rezervācija |
| J840484 | wahnsinnig | B1 | божевільний | traks |
| J514962 | das Dessert | B1 | десерт | deserts |
| J458199 | die Wirkung | B1 | дія | iedarbība |
| J161384 | das Haustier | B1 | домашня тварина | mājdzīvnieks |
| J720797 | die Zustimmung | B1 | згода | piekrišana |
| J116178 | konservativ | B1 | консервативний | konservatīvs |
| J967886 | abwärts | B1 | донизу | lejup |
| J861627 | die Veranstaltung | B1 | захід | pasākums |
| J355976 | die Sauce | B1 | соус | mērce |
| J973663 | feucht | B1 | вологий | mitrs |
| J242774 | die Methode | B1 | метод | metode |
| J535351 | die Annonce | B1 | оголошення | sludinājums |
| J830907 | die Planung | B1 | планування | plānošana |
| J170802 | die Fußgängerzone | B1 | пішохідна зона | gājēju zona |
| J887281 | vorne | B1 | спереду | priekšā |
| J201364 | die Personalien | B1 | особисті дані | personas dati |
| J297328 | beruflich | B1 | альтернативний | profesionāls |
| J184196 | der Strafzettel | B1 | виправляти • виправити | soda kvīts |
| J986046 | die Forschung | B1 | дослідження | pētniecība |
| J854578 | das Abonnement | B1 | абонемент | abonements |
| J731000 | die Tastatur | B1 | клавіатура | tastatūra |
| J228467 | das Verständnis | B1 | розуміння | sapratne |
| J233576 | wirken | B1 | діяти | iedarboties |
| J233791 | das Müsli | B1 | мюслі | musli |
| J867471 | der Sozialarbeiter | B1 | соціальний працівник | sociālais darbinieks |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J459994 | cool | B1 | класний | forši |
| J235140 | der Bundestag | B1 | бундестаг | Bundestāgs |
| J696553 | die Wunde | B1 | рана | brūce |
| J314645 | Daten | B1 | дані | dati |
| J290128 | die Fortsetzung | B1 | продовження | turpinājums |
| J251095 | die Lehrstelle | B1 | місце учня | mācekļa vieta |
| J389302 | lila | B1 | фіолетовий | violets |
| J617601 | das Kraftfahrzeug | B1 | автотранспортний засіб | mehāniskais transportlīdzeklis |
| J678333 | die Diskothek | B1 | дискотека | diskotēka |
| J204241 | die Überstunde | B1 | понаднормова година | virsstunda |
| J667217 | die Rückmeldung | B1 | зворотний зв’язок | atgriezeniskā saite |
| J887495 | ausländisch | B1 | іноземний | ārzemju |
| J817440 | die Einzahlung | B1 | внесок | iemaksa |
| J917214 | garantieren | B1 | гарантувати | garantēt |
| J502151 | der Bikini | B1 | бікіні | bikini |
| J105014 | ansprechen | B1 | заговорювати • заговорити | uzrunāt |
| J829310 | die Broschüre | B1 | брошура | brošūra |
| J392000 | passiv | B1 | пасивний | pasīvs |
| J524538 | der Elefant | B1 | слон • zilonis | zilonis |
| J893342 | abwaschen | B1 | мити посуд • помити посуд | mazgāt traukus |
| J656179 | zugehen | B1 | відбуватися • відбутися | notikt |
| J562282 | der Abfalleimer | B1 | смітник | atkritumu tvertne |
| J181229 | das Prost | B1 | будьмо | prieka! |
| J594598 | nirgendwo | B1 | ніде | nekur |
| J398262 | wohl | B1 | мабуть | laikam |
| J996979 | mailen | B1 | надсилати електронною поштою • надіслати електронною поштою | sūtīt e-pastu |
| J529957 | zugänglich | B1 | доступний | pieejams |
| J137271 | die Zahlung | B1 | платіж | maksājums |
| J968604 | der Minister | B1 | міністр | ministrs |
| J283524 | die Unterhaltung | B1 | розмова | saruna |
| J582060 | absolut | B1 | абсолютно | absolūti |
| J914149 | worum | B1 | про що | par ko |
| J908087 | sämtliche | B1 | всі | visi |
| J189789 | die Uniform | B1 | уніформа | uniforma |
| J958057 | anschnallen | B1 | пристібатися • пристебнутися | piesprādzēties |
| J580995 | der Krankenwagen | B1 | скорая помощь | ātrā palīdzība |
| J689043 | strafbar | B1 | карний | sodāms |
| J832930 | der Faktor | B1 | чинник | faktors |
| J334198 | das Forum | B1 | форум | forums |
| J670263 | installieren | B1 | встановлювати • встановити | instalēt |
| J705042 | das Tram | B1 | трамвай | tramvajs |
| J387799 | salzig | B1 | солоний | sāļš |
| J890767 | die Couch | B1 | диван | dīvāns |
| J533147 | der Anrufbeantworter | B1 | автовідповідач | automātiskais atbildētājs |
| J926625 | siezen | B1 | звертатися на «ви» | uzrunāt ar „Sie” |
| J363888 | Wunder | B1 | чудо | brīnums |
| J446250 | das Golf | B1 | гольф • golfs | golfs |
| J749011 | der Architekt | B1 | архітектор | arhitekts |
| J784212 | das Verkehrszeichen | B1 | дорожній знак | ceļa zīme |
| J341795 | die Jugendherberge | B1 | молодіжний хостел | jauniešu viesnīca |
| J837157 | die Integration | B1 | інтеграція | integrācija |
| J134683 | der Song | B1 | пісня | dziesma |
| J205926 | mittags | B1 | опівдні | pusdienlaikā |
| J121440 | entsorgen | B1 | утилізувати | utilizēt |
| J377554 | die Überraschung | B1 | сюрприз | pārsteigums |
| J907514 | jeweils | B1 | щоразу | katrreiz |
| J271555 | der Zeitpunkt | B1 | момент | brīdis |
| J827807 | zumindest | B1 | принаймні | vismaz |
| J278598 | zuständig | B1 | відповідальний | atbildīgs |
| J985271 | der Moderator | B1 | ведучий | vadītājs (raidījuma) |
| J682666 | konsumieren | B1 | споживати • спожити | patērēt |
| J794736 | umso | B1 | тим більше | jo |
| J214216 | anschließen | B1 | підключати • підключити | pieslēgt |
| J482652 | die Türkei | B1 | Туреччина | Turcija |
| J202844 | der Kloß | B1 | галушка | klimpa |
| J607067 | der Verbrecher | B1 | реформа | noziedznieks |
| J296089 | voraussichtlich | B1 | імовірно | paredzams |
| J512178 | der Killer | B1 | убивця | slepkava |
| J417400 | die Nachhilfe | B1 | репетиторство | privātstundas |
| J303110 | korrigieren | B1 | виправляти • виправити | labot |
| J367639 | die Recherche | B1 | пошук інформації | izpēte |
| J702993 | das Taschentuch | B1 | носова хустинка | kabatlakats |
| J960859 | die Wirtschaft | B1 | господарство | saimniecība |
| J346531 | interkulturell | B1 | міжкультурний | starpkultūru |
| J789304 | die Grafik | B1 | графіка | grafika |
| J428011 | das Zeichen | B1 | знак | zīme |
| J495413 | die Mittelschule | B1 | середня школа | vidusskola |
| J758454 | die Besprechung | B1 | нарада | apspriede |
| J453085 | der Einbrecher | B1 | грабіжник | kramplauzis |
| J640758 | die Entlassung | B1 | звільнення | atlaišana |
| J812167 | das Erlebnis | B1 | враження | piedzīvojums |
| J418597 | taub | B1 | глухий | kurls |
| J725316 | der Wissenschaftler | B1 | науковець | zinātnieks |
| J887920 | der Einfall | B1 | ідея | ideja |
| J754347 | der Ketschup | B1 | кетчуп | kečups |
| J148991 | bloggen | B1 | вести блог | rakstīt blogu |
| J536421 | reduzieren | B1 | скорочувати • скоротити | samazināt |
| J412192 | der Profisportler | B1 | професійний спортсмен | profesionāls sportists |
| J284722 | die Betriebsrätin | B1 | членкиня виробничої ради | uzņēmuma padomes locekle |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J862710 | stattdessen | B2 | натомість | tā vietā |
| J970806 | durchgeknallt | B2 | схиблений | sajucis |
| J806072 | der Helikopter | B2 | гелікоптер | helikopters |
| J177308 | zusammenarbeiten | B2 | співпрацювати | sadarboties |
| J947105 | vorbeikommen | B2 | заходити • зайти | iegriezties |
| J857258 | dastehen | B2 | стояти там | stāvēt |
| J805651 | hierbei | B2 | при цьому | pie tam |
| J172513 | gigantisch | B2 | гігантський | gigantisks |
| J811917 | scannen | B2 | сканувати • відсканувати | skenēt |
| J754810 | das Motiv | B2 | мотив | motīvs |
| J191274 | das Attentat | B2 | замах | atentāts |
| J604706 | rammen | B2 | таранити • протаранити | ietriekties |
| J707139 | der Ausbruch | B2 | втеча | izlaušanās |
| J712280 | ausreden | B2 | договорювати • договорити | izrunāties |
| J704002 | die Ressource | B2 | ресурс | resurss |
| J142625 | die Halluzination | B2 | галюцинація | halucinācija |
| J206708 | wiehern | B2 | іржати • заіржати | zviegt |
| J565606 | sicherstellen | B2 | забезпечувати • забезпечити | nodrošināt |
| J481454 | aufwecken | B2 | будити • розбудити | pamodināt |
| J807408 | die Formel | B2 | формула | formula |
| J632233 | reichlich | B2 | рясний | bagātīgs |
| J603333 | der Zentimeter | B2 | сантиметр | centimetrs |
| J630110 | offenbaren | B2 | розкривати • розкрити | atklāt |
| J325655 | wegnehmen | B2 | відбирати • відібрати | atņemt |
| J569245 | definitiv | B2 | безумовно | noteikti |
| J851855 | antreten | B2 | вступати • вступити | stāties (amatā) |
| J291606 | der Anfall | B2 | напад | lēkme |
| J301073 | die Sirene | B2 | сирена | sirēna |
| J510235 | vormachen | B2 | показувати • показати | parādīt priekšā |
| J722384 | der Yankee | B2 | янкі | jenkijs |
| J479436 | talentiert | B2 | талановитий | talantīgs |
| J794371 | inspirieren | B2 | надихати • надихнути | iedvesmot |
| J812049 | aufdecken | B2 | викривати • викрити | atklāt |
| J703522 | die Witwe | B2 | рота | atraitne |
| J457428 | die Flagge | B2 | прапор | karogs |
| J202977 | die Abreise | B2 | від’їзд | aizbraukšana |
| J923892 | der Abzug | B2 | відрахування • atvilkšana | atvilkšana |
| J503422 | aufbauen | B2 | будувати • побудувати | uzbūvēt |
| J339257 | der Generator | B2 | генератор | ģenerators |
| J154961 | verfluchen | B2 | проклинати • проклясти | nolādēt |
| J616933 | hingehen | B2 | іти туди • піти туди | aiziet turp |
| J190535 | der Reiz | B2 | привабливість | pievilcība |
| J353248 | bewusstlos | B2 | непритомний | bezsamaņā |
| J351379 | reinlassen | B2 | впускати • впустити | ielaist |
| J744980 | vereinen | B2 | об’єднувати • об’єднати | apvienot |
| J940557 | die Parade | B2 | парад | parāde |
| J510837 | der Teenager | B2 | підліток | pusaudzis |
| J867962 | aufteilen | B2 | ділити • поділити | sadalīt |
| J863485 | der Astronaut | B2 | астронавт | astronauts |
| J240359 | voreilig | B2 | поспішний | pārsteidzīgs |
| J233547 | der Trank | B2 | зілля | dzēriens |
| J218677 | kassieren | B2 | отримувати гроші • отримати гроші | iekasēt |
| J131171 | keineswegs | B2 | у жодному разі | nekādā ziņā |
| J115897 | letztendlich | B2 | зрештою | galu galā |
| J627404 | der Deal | B2 | угода | darījums |
| J686855 | reinkommen | B2 | заходити • зайти | ienākt |
| J704692 | britisch | B2 | британський | britu |
| J329500 | der Jude | B2 | єврей | ebrejs |
| J464833 | West | B2 | захід | rietumi |
| J554938 | vielmals | B2 | щиро | daudzkārt |
| J728227 | der Therapeut | B2 | терапевт | terapeits |
| J935691 | kichern | B2 | хихикати • хихикнути | ķiķināt |
| J257846 | der Karton | B2 | картонна коробка | kartona kaste |
| J127946 | verflucht | B2 | проклятий | nolādēts |
| J172223 | eingreifen | B2 | втручатися • втрутитися | iejaukties |
| J309480 | ausliefern | B2 | прощати | izdot |
| J883684 | der Aufstand | B2 | повстання | sacelšanās |
| J263789 | der Jet | B2 | реактивний літак | reaktīvā lidmašīna |
| J708255 | die Mission | B2 | місія | misija |
| J297309 | der Wal | B2 | кит | valis |
| J568372 | die Rakete | B2 | ракета | raķete |
| J660482 | die Crew | B2 | екіпаж | apkalpe |
| J470773 | die Vision | B2 | видіння | vīzija |
| J218479 | untergehen | B2 | тонути • потонути | nogrimt |
| J713181 | der Araber | B2 | араб | arābs |
| J179421 | der Stopp | B2 | стоп | stop |
| J477485 | der Donut | B2 | пончик | virtulis |
| J834630 | schwindlig | B2 | запаморочливий | reibonīgs |
| J985295 | der Tower | B2 | диспетчерська вежа | vadības tornis |
| J504064 | verschonen | B2 | щадити • пощадити • saudzēt | saudzēt |
| J904092 | der Flecken | B2 | пляма | traips |
| J152539 | der Euro | B2 | євро | eiro |
| J199913 | eigenartig | B2 | своєрідний | savāds |
| J829696 | auffliegen | B2 | викриватися • викритися | tikt atklātam |
| J874534 | durchdrehen | B2 | з’їжджати з глузду • з’їхати з глузду | zaudēt savaldību |
| J631159 | rausgehen | B2 | виходити • вийти | iziet ārā |
| J477018 | die Zelle | B2 | камера | kamera |
| J487258 | diesmal | B2 | цього разу | šoreiz |
| J329196 | immerhin | B2 | усе-таки | tomēr |
| J433039 | die Witwe | B2 | вдова | atraitne |
| J749675 | leidenschaftlich | B2 | пристрасний | kaislīgs |
| J189927 | flippen | B2 | підкидати монету • підкинути монету | uzsist (monētu) |
| J351076 | nachsehen | B2 | перевіряти • перевірити | pārbaudīt |
| J663794 | das Universum | B2 | всесвіт | Visums |
| J961957 | der Tempel | B2 | храм | templis |
| J137639 | das Echo | B2 | луна | atbalss |
| J745524 | naiv | B2 | наївний | naivs |
| J932969 | sacht | B2 | обережно | viegli |
| J978632 | der Schwachkopf | B2 | дурень | muļķis |
| J951290 | hiermit | B2 | цим | ar šo |
| J686287 | das Segel | B2 | вітрило | bura |
| J397820 | beschneiden | B2 | обрізати | apgriezt |
| J214751 | rummachen | B2 | обійматися • пообійматися | skūpstīties |
| J535413 | unterliegen | B2 | програвати • програти | zaudēt |
| J734305 | profitieren | B2 | отримувати вигоду | gūt labumu |
| J447272 | bereithalten | B2 | тримати напоготові | turēt gatavībā |
| J239684 | ducken | B2 | пригинатися • пригнутися | pieliekties |
| J209547 | wiederkommen | B2 | повертатися • повернутися | atnākt atpakaļ |
| J802036 | armselig | B2 | жалюгідний | nožēlojams |
| J189576 | der Revolver | B2 | револьвер | revolveris |
| J223130 | der Bursche | B2 | хлопець | puisis |
| J709910 | die Trompete | B2 | труба | trompete |
| J111987 | die Lektion | B2 | урок | mācība |
| J422064 | wegschicken | B2 | відсилати • відіслати | aizsūtīt prom |
| J409293 | lutschen | B2 | смоктати | sūkāt |
| J642447 | die Geisel | B2 | заручник | ķīlnieks |
| J161503 | ausprobieren | B2 | випробовувати • випробувати | izmēģināt |
| J141238 | auffangen | B2 | ловити • зловити | noķert |
| J153069 | die Zivilisation | B2 | цивілізація | civilizācija |
| J145923 | hierherkommen | B2 | приходити сюди • прийти сюди | atnākt šurp |
| J406930 | aktivieren | B2 | активувати | aktivizēt |
| J623880 | die Perle | B2 | перлина | pērle |
| J383807 | igitt | B2 | фу | fui |
| J625435 | kooperieren | B2 | співпрацювати | sadarboties |
| J946207 | das Quartier | B2 | житло | mītne |
| J868372 | der Sumpf | B2 | болото | purvs |
| J704126 | die Strategie | B2 | стратегія | stratēģija |
| J357149 | exzellent | B2 | чудовий | izcils |
| J709186 | der Boss | B2 | бос | boss |
| J481308 | fies | B2 | підлий | nejauks |
| J346533 | das Angesicht | B2 | лик | seja |
| J345490 | die Korrektur | B2 | виправлення | labojums |
| J282125 | der Kommunist | B2 | комуніст | komunists |
| J511155 | einbauen | B2 | вбудовувати • вбудувати | iebūvēt |
| J444662 | komplex | B2 | складний | komplekss |
| J263237 | simpel | B2 | простий | vienkāršs |
| J290097 | der Riese | B2 | велетень | milzis |
| J771011 | der Charme | B2 | шарм | šarms |
| J295169 | die Funktion | B2 | функція | funkcija |
| J432390 | aufsteigen | B2 | підніматися • піднятися | pacelties |
| J436318 | der Cent | B2 | цент | cents |
| J189686 | das Zeug | B2 | речі | lietas |
| J925946 | homosexuell | B2 | гомосексуальний | homoseksuāls |
| J430375 | das Archiv | B2 | архів • arhīvs | arhīvs |
| J287198 | der Segen | B2 | благословення | svētība |
| J559666 | das Ego | B2 | его | ego |
| J557548 | das Kompliment | B2 | комплімент | kompliments |
| J937387 | anstatt | B2 | замість | tā vietā |
| J836722 | der Brite | B2 | британець | brits |
| J881398 | dahinter | B2 | за цим | aiz tā |
| J151798 | wissenschaftlich | B2 | науковий | zinātnisks |
| J244443 | die Patrouille | B2 | патруль | patruļa |
| J329928 | die Heirat | B2 | одруження | laulības |
| J154583 | der Herzinfarkt | B2 | інфаркт | infarkts |
| J318032 | das Exemplar | B2 | примірник | eksemplārs |
| J710935 | das Mail | B2 | електронний лист | e-pasts |
| J486062 | umbringen | B2 | убивати • убити | nogalināt |
| J932072 | der Altar | B2 | вівтар | altāris |
| J366223 | die Magd | B2 | служниця | kalpone |
| J795164 | der Hit | B2 | хіт | hits |
| J962426 | die Kompanie | B2 | рота | rota |
| J671940 | antik | B2 | античний | antīks |
| J666214 | der Jeep | B2 | джип | džips |
| J614606 | ausbrechen | B2 | тікати • втекти | izbēgt |
| J806799 | infizieren | B2 | заражати • заразити | inficēt |
| J739734 | benommen | B2 | приголомшений | apdullis |
| J180295 | vergeben | B2 | прощати | piedot |
| J288781 | hinkommen | B2 | діставатися • дістатися | nokļūt |
| J363443 | die Veranda | B2 | веранда | veranda |
| J309355 | zurecht | B2 | справедливо | pareizi |
| J747206 | der/das Kilo | B2 | кілограм | kilograms |
| J689655 | psychisch | B2 | психічний | psihisks |
| J566781 | die Konzentration | B2 | зосередженість | koncentrēšanās |
| J748002 | der Italiener | B2 | італієць | itālis |
| J322880 | hinsetzen | B2 | сідати • сісти | apsēsties |
| J412038 | die Ehrlichkeit | B2 | чесність | godīgums |
| J887417 | das Dinner | B2 | вечеря | vakariņas |
| J389999 | vorwerfen | B2 | дорікати • дорікнути | pārmest |
| J341082 | der/das Tattoo | B2 | татуювання | tetovējums |
| J896532 | der Check | B2 | перевірка | pārbaude |
| J730807 | der Anhang | B2 | додаток | pielikums |
| J303260 | die Phase | B2 | фаза | fāze |
| J218314 | betreten | B2 | входити в | ieiet |
| J144479 | die Wanze | B2 | клоп | blakts |
| J430144 | fesseln | B2 | зв’язувати • зв’язати | sasiet |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J402373 | die Autopsie | B2 | розтин | autopsija |
| J300128 | der Status | B2 | статус | statuss |
| J272330 | der Senator | B2 | сенатор | senators |
| J216210 | das Biest | B2 | тварюка | zvērs |
| J109794 | besoffen | B2 | п’яний | piedzēries |
| J142353 | klarmachen | B2 | пояснювати • пояснити | izskaidrot |
| J627820 | weltweit | B2 | у всьому світі | pasaulē |
| J173368 | abwischen | B2 | витирати • витерти | noslaucīt |
| J206329 | wegwerfen | B2 | викидати • викинути | izmest |
| J721234 | taugen | B2 | годитися | derēt |
| J153488 | bewirken | B2 | спричиняти • спричинити | panākt |
| J942594 | magisch | B2 | чарівний | maģisks |
| J205371 | die Emotion | B2 | емоція | emocija |
| J953166 | festnehmen | B2 | затримувати • затримати | aizturēt |
| J488766 | winzig | B2 | крихітний | sīks |
| J994683 | heikel | B2 | делікатний | delikāts |
| J814506 | der Komplize | B2 | спільник | līdzdalībnieks |
| J693053 | der Premierminister | B2 | прем’єр-міністр | premjerministrs |
| J712492 | ausflippen | B2 | шаленіти • ошаленіти | zaudēt savaldību |
| J459340 | beeindrucken | B2 | вражати • вразити | atstāt iespaidu |
| J861543 | entfernt | B2 | віддалений | attāls |
| J667141 | klammern | B2 | чіплятися • вчепитися | pieķerties |
| J829104 | betteln | B2 | жебракувати | ubagot |
| J930943 | dreckig | B2 | брудний | netīrs |
| J600931 | der Zwang | B2 | примус | piespiešana |
| J224471 | der Henker | B2 | кат | bende |
| J957811 | der Spion | B2 | шпигун | spiegs |
| J999607 | das Pfund | B2 | фунт | mārciņa |
| J553092 | vergraben | B2 | закопувати • закопати | aprakt |
| J823426 | wegkommen | B2 | іти геть • піти геть | tikt prom |
| J880401 | pusten | B2 | дмухати | pūst |
| J907764 | das Argument | B2 | аргумент | arguments |
| J701796 | dramatisch | B2 | драматичний | dramatisks |
| J693101 | vornehm | B2 | шляхетний | cēls |
| J202459 | die Perspektive | B2 | перспектива | perspektīva |
| J729279 | widerfahren | B2 | траплятися • трапитися | notikt (ar kādu) |
| J909056 | anheuern | B2 | наймати • найняти | nolīgt |
| J677304 | aufbringen | B2 | роздобувати • роздобути | sagādāt |
| J965455 | futtern | B2 | наминати | ēst (sarunvalodā) |
| J818841 | bemerkenswert | B2 | примітний | ievērojams |
| J570182 | das Timing | B2 | вибір часу | laika izvēle |
| J322266 | das Klo | B2 | туалет | tualete |
| J367386 | die Substanz | B2 | речовина | viela |
| J208233 | der Krieger | B2 | воїн | karotājs |
| J720245 | die Pasta | B2 | паста | pasta (makaroni) |
| J865240 | enorm | B2 | величезний | milzīgs |
| J318942 | drunter | B2 | под этим | apakšā |
| J482798 | das Meeting | B2 | зустріч | sanāksme |
| J355852 | das Kokain | B2 | кокаїн | kokaīns |
| J687467 | reinlegen | B2 | обдурювати • обдурити | piemānīt |
| J358600 | die Wirklichkeit | B2 | дійсність | īstenība |
| J376173 | absehen | B2 | передбачати • передбачити | paredzēt |
| J958155 | mies | B2 | паскудний | slikts |
| J590956 | hierhin | B2 | сюди | šurp |
| J329712 | umlegen | B2 | перекладати • перекласти | nolikt (citādi) |
| J317067 | die Info | B2 | інформація | informācija |
| J740049 | der Amerikaner | B2 | американець | amerikānis |
| J894486 | irgend | B2 | якийсь | kaut |
| J306071 | der/das Level | B2 | рівень | līmenis |
| J583756 | ohnehin | B2 | і так | tā kā tā |
| J213840 | der Flieger | B2 | літак | lidmašīna |
| J321779 | einbringen | B2 | приносити • принести | ienest |
| J234258 | der Samurai | B2 | самурай | samurajs |
| J299406 | das Komitee | B2 | комітет | komiteja |
| J935396 | wovon | B2 | від чого | no kā |
| J633742 | sicherlich | B2 | напевно | noteikti |
| J674117 | der Herrgott | B2 | Господь Бог | Dievs Kungs |
| J681894 | ausdenken | B2 | вигадувати • вигадати | izdomāt |
| J196392 | das Schicksal | B2 | доля | liktenis |
| J304140 | die Kombination | B2 | поєднання | kombinācija |
| J864725 | der Produzent | B2 | продюсер | producents |
| J955302 | schnappen | B2 | хапати • схопити | sagrābt |
| J965202 | ahnen | B2 | передчувати | nojaust |
| J152559 | der Graf | B2 | граф | grāfs |
| J568943 | ansonsten | B2 | в іншому | citādi |
| J995626 | jedermann | B2 | кожен | ikviens |
| J508502 | englisch | B2 | англійський | angļu |
| J170586 | zur | B2 | до | uz (zu + der) |
| J366363 | der Knast | B2 | буцегарня | cietums |
| J377179 | die Schenke | B2 | корчма | krogs |
| J787981 | verleihen | B2 | позичати • позичити | aizdot |
| J428374 | die Wut | B2 | лють | niknums |
| J353393 | der Schuft | B2 | негідник | nelietis |
| J399192 | der Spinner | B2 | дивак | trakulis |
| J253222 | hinbringen | B2 | відносити • віднести | aiznest |
| J409906 | weitermachen | B2 | продовжувати • продовжити | turpināt |
| J996486 | der/das Alien | B2 | прибулець | citplanētietis |
| J243264 | heutzutage | B2 | нині | mūsdienās |
| J905655 | auslassen | B2 | пропускати • пропустити | izlaist |
| J813457 | verloren | B2 | загублений | pazudis |
| J588936 | das Anwesen | B2 | садиба | muiža |
| J761122 | ausrasten | B2 | виходити з себе • вийти з себе | zaudēt savaldību |
| J550660 | die Heiligkeit | B2 | святість | svētums |
| J379938 | mittlerweile | B2 | тим часом | pa to laiku |
| J813749 | krachen | B2 | гуркотіти • гуркнути | brīkšķēt |
| J800321 | davonlaufen | B2 | тікати • втекти | aizbēgt |
| J905504 | pervers | B2 | збочений | perverss |
| J432993 | das Medium | B2 | медіум | medijs |
| J274811 | das Visier | B2 | приціл | tēmeklis |
| J456950 | der Liebhaber | B2 | коханець | mīlētājs |
| J266719 | besagen | B2 | означать | nozīmēt |
| J797127 | der Cowboy | B2 | у жодному разі | kovbojs |
| J370127 | albern | B2 | дурнуватий | muļķīgs |
| J810304 | basieren | B2 | ґрунтуватися | balstīties |
| J143318 | die Mafia | B2 | мафія | mafija |
| J619416 | weiterhin | B2 | і надалі | arī turpmāk |
| J264465 | bluffen | B2 | блефувати | blefot |
| J360451 | der Football | B2 | американський футбол | amerikāņu futbols |
| J852084 | die Munition | B2 | боєприпаси | munīcija |
| J574548 | offenbaren | B2 | открывать • открыть | atklāt |
| J286867 | der Informant | B2 | інформатор | informators |
| J815767 | der Herrscher | B2 | правитель | valdnieks |
| J295107 | die Mutti | B2 | матуся | mammīte |
| J197518 | ablaufen | B2 | відбуватися • відбутися | noritēt |
| J544286 | der Abdruck | B2 | відбиток | nospiedums |
| J904554 | verbannen | B2 | виганяти • вигнати | izraidīt |
| J723466 | einfangen | B2 | ловити • зловити | noķert |
| J712230 | der Leutnant | B2 | лейтенант | leitnants |
| J816171 | der Clown | B2 | клоун | klauns |
| J306254 | russisch | B2 | російський | krievu |
| J161230 | die Pest | B2 | чума | mēris |
| J576681 | ermorden | B2 | убивати • убити | noslepkavot |
| J117992 | der Zwerg | B2 | гном | rūķis |
| J886768 | der Kardinal | B2 | кардинал | kardināls |
| J110085 | der Single | B2 | неодружений | neprecēts cilvēks |
| J142487 | der Vetter | B2 | двоюрідний брат | brālēns |
| J965232 | zusammenbrechen | B2 | завалюватися • завалитися | sabrukt |
| J335370 | herbringen | B2 | приносити сюди • принести сюди | atnest šurp |
| J533585 | biologisch | B2 | біологічний | bioloģisks |
| J181057 | derzeit | B2 | нині | pašlaik |
| J876049 | die Enge | B2 | тіснота | šaurība |
| J219521 | vergeben | B2 | прощать | piedot |
| J221662 | runter | B2 | вниз | lejā |
| J670887 | zerbrechen | B2 | розбиватися • розбитися | saplīst |
| J494957 | pinkeln | B2 | пісяти • попісяти | čurāt |
| J776114 | soweit | B2 | наскільки | ciktāl |
| J207971 | zart | B2 | ніжний | maigs |
| J694082 | der Knecht | B2 | наймит | kalps |
| J995470 | das Outfit | B2 | вбрання | tērps |
| J982820 | quietschen | B2 | скрипіти • скрипнути | čīkstēt |
| J342120 | ausstehen | B2 | терпіти | ciest |
| J669491 | das Halloween | B2 | Гелловін | Helovīns |
| J688558 | auftreiben | B2 | роздобувати • роздобути | sadabūt |
| J438673 | wonach | B2 | про що | pēc kā |
| J402083 | beichten | B2 | сповідатися • висповідатися | izsūdzēt grēkus |
| J198065 | herumlaufen | B2 | ходити довкола | staigāt apkārt |
| J317408 | der Junior | B2 | молодший | juniors |
| J891062 | der Zauberer | B2 | чарівник | burvis |
| J953748 | auffinden | B2 | знаходити • знайти | atrast |
| J667804 | der Chauffeur | B2 | шофер | šoferis |
| J941570 | die Bestie | B2 | звір | zvērs |
| J223060 | hierbleiben | B2 | залишатися тут • залишитися тут | palikt šeit |
| J847332 | der Schwachsinn | B2 | маячня | muļķības |
| J506004 | der Schurke | B2 | лиходій | nelietis |
| J222440 | der Inspektor | B2 | інспектор | inspektors |
| J198393 | der Anblick | B2 | вигляд | skats |
| J115138 | der Kram | B2 | мотлох | krāmi |
| J571520 | durchziehen | B2 | доводити до кінця • довести до кінця | novest līdz galam |
| J967009 | drunter | B2 | під цим | apakšā |
| J995707 | katholisch | B2 | католицький | katolisks |
| J454521 | ihretwegen | B2 | через неї | viņas dēļ |
| J391612 | piepen | B2 | пищати • пискнути | pīkstēt |
| J708854 | der Pool | B2 | басейн | baseins |
| J442436 | wiedererkennen | B2 | впізнавати • впізнати | atpazīt |
| J404324 | der Applaus | B2 | оплески | aplausi |
| J999280 | der Gewinner | B2 | победитель | uzvarētājs |
| J144126 | zuschlagen | B2 | ударяти • ударити | iesist |
| J199789 | der/das Radar | B2 | радар | radars |
| J579775 | die Reichweite | B2 | досяжність | sniedzamība |
| J297516 | eiskalt | B2 | крижаний | ledusauksts |
| J971916 | das Nickerchen | B2 | дрімота | snauda |
| J688303 | die Allianz | B2 | альянс | alianse |
| J361876 | die Mama | B2 | берлінець | mamma |
| J849756 | anspannen | B2 | напружувати • напружити | sasprindzināt |
| J724962 | wovor | B2 | чого | no kā |
| J891066 | der Pfeil | B2 | стріла | bulta |
| J476536 | sichergehen | B2 | переконуватися • переконатися | pārliecināties |
| J306623 | die Zigarre | B2 | сигара | cigārs |
| J186663 | das Pony | B2 | поні | ponijs |
| J945691 | vorfahren | B2 | під’їжджати • під’їхати | piebraukt |
| J831552 | pennen | B2 | дрихнути | gulēt (sarunvalodā) |
| J496310 | der Highway | B2 | шосе | šoseja |
| J697132 | der Trip | B2 | поїздка | brauciens |
| J994385 | keinerlei | B2 | жодний | nekāds |
| J904518 | christlich | B2 | християнський | kristīgs |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J585617 | beim | B2 | у | pie (bei + dem) |
| J344738 | betteln | B2 | попрошайничать | ubagot |
| J218701 | erstellen | B2 | складати • скласти | izveidot |
| J997175 | der Abzug | B2 | відрахування | atvilkšana |
| J587893 | das Geschrei | B2 | крик | kliegšana |
| J627533 | verstorben | B2 | покійний | miris |
| J580400 | rausholen | B2 | витягати • витягти | izvilkt ārā |
| J827723 | hinfahren | B2 | їхати туди • поїхати туди | aizbraukt turp |
| J778736 | die Predigt | B2 | проповідь | sprediķis |
| J487468 | offensichtlich | B2 | очевидно | acīmredzami |
| J723482 | anfassen | B2 | торкатися • торкнутися | pieskarties |
| J385789 | doof | B2 | тупий | stulbs |
| J156816 | beeindruckend | B2 | вражаючий | iespaidīgs |
| J299120 | die Kreatur | B2 | істота | radījums |
| J545348 | mitbekommen | B2 | помічати • помітити | uztvert |
| J146635 | ernennen | B2 | призначати • призначити | iecelt |
| J294114 | die Patrouille | B2 | патруль • patruļa | patruļa |
| J903106 | der Master | B2 | магістратура | maģistra grāds |
| J386567 | geheimnisvoll | B2 | таємничий | noslēpumains |
| J160789 | neidisch | B2 | уникати • уникнути | skaudīgs |
| J490042 | die Zauberei | B2 | чаклунство | burvestība |
| J730762 | identisch | B2 | ідентичний | identisks |
| J627788 | der Butler | B2 | дворецький | sulainis |
| J581529 | der Bischof | B2 | єпископ | bīskaps |
| J643472 | benennen | B2 | називати • назвати | nosaukt |
| J305554 | auftauchen | B2 | з’являтися • з’явитися | parādīties |
| J653977 | nee | B2 | не-а | nē |
| J119535 | der Zugriff | B2 | доступ | piekļuve |
| J331233 | schwedisch | B2 | шведський | zviedru |
| J340152 | aushalten | B2 | витримувати • витримати | izturēt |
| J843098 | die Bande | B2 | банда | banda |
| J788536 | abhauen | B2 | змиватися • змитися | aizlaisties |
| J637170 | der Roboter | B2 | робот | robots |
| J342853 | erstaunlich | B2 | дивовижний | pārsteidzošs |
| J891095 | der Look | B2 | образ | izskats |
| J394017 | plagen | B2 | мучити • замучити | mocīt |
| J688760 | die Ewigkeit | B2 | вічність | mūžība |
| J979781 | das Tagebuch | B2 | щоденник | dienasgrāmata |
| J679834 | mitfahren | B2 | їхати разом • поїхати разом | braukt līdzi |
| J219621 | ausliefern | B2 | видавати • видати | izdot |
| J832576 | irgendwer | B2 | хтось | kāds |
| J951342 | der Teddy | B2 | плюшевий ведмедик | rotaļu lācītis |
| J517400 | hinkriegen | B2 | давати раду • дати раду | padarīt |
| J251898 | amerikanisch | B2 | американський | amerikāņu |
| J505862 | die Melodie | B2 | мелодія | melodija |
| J561525 | das Schwert | B2 | меч | zobens |
| J291381 | davonlaufen | B2 | убегать • убежать | aizbēgt |
| J112557 | die Wende | B2 | поворот | pagrieziens |
| J800994 | tragisch | B2 | трагічний | traģisks |
| J498245 | recherchieren | B2 | досліджувати • дослідити | pētīt |
| J720259 | der Zugriff | B2 | доступ • piekļuve | piekļuve |
| J926162 | ermorden | B2 | підходити • підійти | noslepkavot |
| J422427 | der Zivilist | B2 | цивільний | civiliedzīvotājs |
| J735706 | fertigmachen | B2 | доробляти • доробити | pabeigt |
| J235392 | der Kumpel | B2 | приятель | draugs |
| J407207 | weglaufen | B2 | тікати • втекти | aizbēgt |
| J511133 | der General | B2 | генерал | ģenerālis |
| J649549 | der Hintern | B2 | зад | dibens |
| J921816 | lesbisch | B2 | лесбійський | lesbisks |
| J477026 | ergehen | B2 | ведеться | klāties |
| J685136 | verziehen | B2 | кривити • скривити | saviebt (seju) |
| J674783 | der Trank | B2 | пошук | dzēriens |
| J460497 | aufbewahren | B2 | зберігати | glabāt |
| J104596 | der Champion | B2 | чемпіон | čempions |
| J527511 | die Uhrzeit | B2 | час | pulksteņa laiks |
| J823461 | die Logik | B2 | логіка | loģika |
| J238412 | woraus | B2 | з чого | no kā |
| J673446 | antun | B2 | заподіювати • заподіяти | nodarīt |
| J666900 | medizinisch | B2 | медичний | medicīnisks |
| J949433 | der Fluch | B2 | прокляття | lāsts |
| J142962 | die Suche | B2 | пошук | meklēšana |
| J796407 | der Freak | B2 | дивак | dīvainis |
| J759999 | davonkommen | B2 | відбуватися • відбутися | izsprukt |
| J476118 | ruinieren | B2 | руйнувати • зруйнувати | sabojāt |
| J595875 | die Unschuld | B2 | невинність | nevainība |
| J195650 | die Staffel | B2 | сезон | sezona (seriāla) |
| J648424 | das Experiment | B2 | експеримент | eksperiments |
| J356267 | professionell | B2 | професійний | profesionāls |
| J569177 | hiervon | B2 | з цього | no šī |
| J763999 | ausfindig | B2 | пропускати • пропустити | atrodams (ausfindig machen) |
| J212929 | wobei | B2 | при цьому | pie kam |
| J634961 | erstmal | B2 | спершу | vispirms |
| J149756 | die Option | B2 | варіант | iespēja |
| J956140 | herausfinden | B2 | з’ясовувати • з’ясувати | noskaidrot |
| J767288 | hegen | B2 | плекати | lolot |
| J728609 | ausleihen | B2 | позичати • позичити | aizņemties |
| J269748 | wollen | B2 | хотіти | gribēt |
| J120595 | die Prinzessin | B2 | принцеса | princese |
| J785975 | entschieden | B2 | рішучий | apņēmīgs |
| J869076 | kommunizieren | B2 | спілкуватися | sazināties |
| J584957 | mies | B2 | паршивый | slikts |
| J445674 | abgefahren | B2 | відпадний | traks (sarunvalodā) |
| J425906 | einjagen | B2 | наганяти • нагнати | iedvest (bailes) |
| J966749 | hinrichten | B2 | страчувати • стратити | sodīt ar nāvi |
| J369366 | beinhalten | B2 | містити | ietvert |
| J172835 | riskant | B2 | ризикований | riskants |
| J175047 | erstklassig | B2 | першокласний | pirmklasīgs |
| J865083 | das Motel | B2 | мотель | motelis |
| J363744 | verhungern | B2 | помирати з голоду • померти з голоду | nomirt badā |
| J514722 | nachkommen | B2 | приходити пізніше • прийти пізніше | nākt pakaļ |
| J804503 | der Abschaum | B2 | покидьки | padibenes |
| J952986 | wegtreten | B2 | розходитися • розійтися | atkāpties |
| J551176 | quasi | B2 | мовби | tā teikt |
| J426950 | der Nachtisch | B2 | десерт | deserts |
| J158906 | der Eindringling | B2 | непроханий гість | iebrucējs |
| J914536 | der Teufel | B2 | античний | velns |
| J474663 | infrage | B2 | під питанням | apšaubāms |
| J994281 | weitergehen | B2 | іти далі • піти далі | iet tālāk |
| J508101 | besoffen | B2 | п’яний • piedzēries | piedzēries |
| J981948 | der Kaiser | B2 | імператор | ķeizars |
| J830815 | hopp | B2 | гоп | hop |
| J310332 | technisch | B2 | технічний | tehnisks |
| J841264 | rummachen | B2 | провозити контрабандою • провезти контрабандою | skūpstīties |
| J165615 | der Rebell | B2 | бунтар | dumpinieks |
| J134969 | rauskriegen | B2 | вивідувати • вивідати | izdibināt |
| J252514 | der Pirat | B2 | пірат | pirāts |
| J485009 | irgendetwas | B2 | щось | kaut kas |
| J176105 | wozu | B2 | навіщо | kam |
| J302766 | der Chinese | B2 | китаєць | ķīnietis |
| J657817 | das Monster | B2 | монстр | briesmonis |
| J517943 | misstrauisch | B2 | недовірливий | neuzticīgs |
| J171036 | der Standort | B2 | місцезнаходження | atrašanās vieta |
| J878342 | bedrohlich | B2 | загрозливий | draudīgs |
| J700315 | losgehen | B2 | починатися • початися | sākties |
| J328492 | das Casino | B2 | казино | kazino |
| J697447 | definieren | B2 | визначати • визначити | definēt |
| J345816 | engagieren | B2 | наймати • найняти | angažēt |
| J831005 | pervers | B2 | извращённый | perverss |
| J379518 | der Gestank | B2 | сморід | smirdoņa |
| J533558 | reinziehen | B2 | втягувати • втягти | ievilkt |
| J719450 | der Kater | B2 | кіт | runcis |
| J662782 | die Schublade | B2 | шухляда | atvilktne |
| J907958 | spanisch | B2 | іспанський | spāņu |
| J768006 | der Wahnsinn | B2 | божевілля | neprāts |
| J107565 | der Knall | B2 | тріск | blīkšķis |
| J963808 | die Episode | B2 | епізод | sērija |
| J448830 | krass | B2 | жорсткий | krass |
| J502528 | verfehlen | B2 | хибити • схибити | netrāpīt |
| J125607 | die Statue | B2 | статуя | statuja |
| J831140 | womit | B2 | чим | ar ko |
| J704450 | massiv | B2 | масивний | masīvs |
| J643959 | die Website | B2 | вебсайт | tīmekļa vietne |
| J853106 | der Zauber | B2 | чари | burvība |
| J757542 | vorerst | B2 | поки що | pagaidām |
| J444235 | wiedergutmachen | B2 | виправляти • виправити | izlabot |
| J853477 | hinterlassen | B2 | залишати • залишити | atstāt |
| J740383 | der Bandit | B2 | бандит | bandīts |
| J515555 | hoffnungslos | B2 | безнадійний | bezcerīgs |
| J311846 | der/das Dschungel | B2 | джунглі | džungļi |
| J464421 | chinesisch | B2 | китайський | ķīniešu |
| J435254 | schiefgehen | B2 | не вдаватися • не вдатися | neizdoties |
| J623714 | ausfindig | B2 | розшукати | atrodams (ausfindig machen) |
| J783140 | profitieren | B2 | извлекать выгоду | gūt labumu |
| J183373 | der Amerikaner | B2 | одноразовий | amerikānis |
| J549342 | der Prophet | B2 | пророк | pravietis |
| J488248 | die Karre | B2 | драндулет | vecs auto |
| J818815 | evakuieren | B2 | евакуювати | evakuēt |
| J511642 | staatlich | B2 | державний | valsts |
| J628831 | italienisch | B2 | італійський | itāļu |
| J940473 | die Invasion | B2 | вторгнення | iebrukums |
| J935906 | kontaktieren | B2 | зв’язуватися • зв’язатися | sazināties |
| J951848 | widerstehen | B2 | опиратися • встояти | pretoties |
| J785430 | nochmal | B2 | ще раз | vēlreiz |
| J860446 | das Autogramm | B2 | автограф | autogrāfs |
| J621625 | freigeben | B2 | звільняти • звільнити | atbrīvot |
| J205695 | woanders | B2 | деінде | kaut kur citur |
| J822908 | besagen | B2 | означати | nozīmēt |
| J968499 | kreischen | B2 | верещати • заверещати | spiegt |
| J236667 | nervig | B2 | дратівливий | kaitinošs |
| J226379 | der Klient | B2 | клієнт | klients |
| J722464 | das Echo | B2 | эхо | atbalss |
| J102472 | der Priester | B2 | священник | priesteris |
| J215163 | das Dynamit | B2 | динаміт | dinamīts |
| J239325 | das Set | B2 | набір | komplekts |
| J593755 | hinweg | B2 | через | pāri |
| J286899 | woran | B2 | про що | pie kā |
| J487995 | vorgeben | B2 | удавати • удати | izlikties |
| J363490 | die Mama | B2 | мама | mamma |
| J127215 | der Kommissar | B2 | комісар | komisārs |
| J642576 | eklig | B2 | огидний | pretīgs |
| J755794 | der Feigling | B2 | боягуз | gļēvulis |
| J623583 | erstatten | B2 | відшкодовувати • відшкодувати | atlīdzināt |
| J486229 | andermal | B2 | іншим разом | citreiz |
| J641979 | der Tiger | B2 | тигр | tīģeris |
| J431932 | schnattern | B2 | базікати | pļāpāt |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J968733 | der Kommandant | B2 | командир | komandieris |
| J488823 | involvieren | B2 | залучати • залучити | iesaistīt |
| J550704 | mexikanisch | B2 | мексиканський | meksikāņu |
| J804648 | einfangen | B2 | ревіти • заревіти | noķert |
| J240793 | das Turnier | B2 | турнір | turnīrs |
| J273010 | die Story | B2 | історія | stāsts |
| J389563 | rauslassen | B2 | випускати • випустити | izlaist ārā |
| J633233 | der Marsch | B2 | марш | maršs |
| J944124 | verwunden | B2 | поранити | ievainot |
| J976653 | egoistisch | B2 | егоїстичний | egoistisks |
| J731866 | die Wurzel | B2 | корінь | sakne |
| J671126 | bluffen | B2 | блефувати • blefot | blefot |
| J902428 | flirten | B2 | фліртувати | flirtēt |
| J216215 | die Villa | B2 | вілла | villa |
| J337780 | griechisch | B2 | грецький | grieķu |
| J346506 | der Besitz | B2 | володіння | īpašums |
| J757129 | das Tausend | B2 | тисяча | tūkstotis |
| J124085 | zukommen | B2 | підходити • підійти | tuvoties |
| J110817 | der Albtraum | B2 | кошмар | murgs |
| J559168 | der Diener | B2 | слуга | kalps |
| J893580 | wimmern | B2 | скиглити | vaidēt |
| J450950 | bunkern | B2 | ховати • сховати | uzkrāt |
| J890481 | hochgehen | B2 | вибухати • вибухнути | uzsprāgt |
| J431597 | vorgehen | B2 | діяти | rīkoties |
| J790410 | die Fee | B2 | фея | feja |
| J292590 | der Ritter | B2 | лицар | bruņinieks |
| J447998 | vorsprechen | B2 | проходити прослуховування • пройти прослуховування | noklausīties (aktierim) |
| J111053 | der Ermittler | B2 | слідчий | izmeklētājs |
| J791863 | der Psychiater | B2 | психіатр | psihiatrs |
| J283956 | ausnutzen | B2 | використовувати • використати | izmantot |
| J512559 | aufsuchen | B2 | відвідувати • відвідати | apmeklēt |
| J640974 | durchstehen | B2 | витримувати • витримати | izturēt |
| J699936 | flehen | B2 | благати | lūgties |
| J965438 | ansetzen | B2 | призначати • призначити | noteikt (laiku) |
| J260675 | einzigartig | B2 | унікальний | unikāls |
| J530258 | anonym | B2 | анонімний | anonīms |
| J300337 | verschaffen | B2 | діставати • дістати | sagādāt |
| J383763 | der Hai | B2 | акула | haizivs |
| J564786 | quitt | B2 | квити | kvit |
| J653947 | vertreiben | B2 | проганяти • прогнати | padzīt |
| J838612 | himmlisch | B2 | небесний | debešķīgs |
| J484139 | der Abgeordneter | B2 | депутат | deputāts |
| J510188 | schmuggeln | B2 | провозити контрабандою • провезти контрабандою | kontrabandēt |
| J945941 | weitergeben | B2 | передавати • передати | nodot tālāk |
| J918701 | der Baseball | B2 | бейсбол | beisbols |
| J153641 | der Kurier | B2 | кур’єр | kurjers |
| J797536 | die Legende | B2 | легенда | leģenda |
| J951637 | die Einsamkeit | B2 | самотність | vientulība |
| J738284 | der Knabe | B2 | хлопчик | zēns |
| J271886 | zuliebe | B2 | заради | kāda labad |
| J670285 | ausrauben | B2 | грабувати • пограбувати | aplaupīt |
| J390077 | hurra | B2 | ура | urā |
| J911202 | der Samurai | B2 | самурай • samurajs | samurajs |
| J650395 | der Dolch | B2 | кинджал | duncis |
| J128559 | neidisch | B2 | заздрісний | skaudīgs |
| J290411 | das Ross | B2 | кінь | zirgs |
| J149449 | der Mythos | B2 | міф | mīts |
| J738167 | der Drink | B2 | напій | dzēriens |
| J962193 | das Wrack | B2 | уламки | vraks |
| J434999 | das Budget | B2 | бюджет | budžets |
| J286272 | weiterleben | B2 | жити далі | dzīvot tālāk |
| J825297 | programmieren | B2 | програмувати • запрограмувати | programmēt |
| J298425 | das Motto | B2 | девіз | devīze |
| J795726 | die Folter | B2 | катування | spīdzināšana |
| J218476 | wiederhaben | B2 | отримувати назад • отримати назад | dabūt atpakaļ |
| J274628 | die Kutsche | B2 | карета | kariete |
| J571106 | der Papa | B2 | тато | tētis |
| J282786 | beeindruckt | B2 | вражений | iespaidots |
| J558112 | der Transporter | B2 | фургон | furgons |
| J496608 | loswerden | B2 | позбуватися • позбутися | tikt vaļā |
| J231351 | die Ranch | B2 | ранчо | rančo |
| J589649 | bestens | B2 | чудово | vislabāk |
| J939199 | heimkommen | B2 | приходити додому • прийти додому | pārnākt mājās |
| J679485 | der Zaun | B2 | паркан | žogs |
| J675172 | das Experiment | B2 | дрихнути | eksperiments |
| J997912 | der Bock | B2 | цап | āzis |
| J104578 | loslegen | B2 | братися до діла • взятися до діла | ķerties klāt |
| J725248 | der Angreifer | B2 | нападник | uzbrucējs |
| J928223 | der Wolf | B2 | вовк | vilks |
| J145232 | der Fang | B2 | улов | loms |
| J423992 | bewaffnen | B2 | озброювати • озброїти | apbruņot |
| J899304 | wehren | B2 | захищатися • захиститися | aizstāvēties |
| J107862 | weggehen | B2 | іти геть • піти геть | aiziet |
| J644543 | einmalig | B2 | одноразовий | vienreizējs |
| J478545 | der Ranger | B2 | лісник | mežsargs |
| J738983 | drauf | B2 | зверху | virsū |
| J904119 | der Baron | B2 | барон | barons |
| J592391 | das Profil | B2 | профіль | profils |
| J302578 | die Ausschau | B2 | виглядання | raudzīšanās |
| J980766 | das Gebiss | B2 | зуби | zobi |
| J939317 | die Galaxie | B2 | галактика | galaktika |
| J796791 | physisch | B2 | фізичний | fizisks |
| J836975 | adoptieren | B2 | усиновлювати • усиновити | adoptēt |
| J772346 | stundenlang | B2 | годинами | stundām ilgi |
| J347471 | hinsehen | B2 | дивитися • подивитися | paskatīties |
| J211230 | klauen | B2 | красти • вкрасти | zagt |
| J911295 | aufgrund | B2 | через | sakarā ar |
| J474414 | der Berliner | B2 | берлінець | berlīnietis |
| J788571 | der/das Shuttle | B2 | шатл | maršruta transports |
| J964973 | die Division | B2 | дивізія | divīzija |
| J401645 | der Raub | B2 | грабіж | laupīšana |
| J517370 | klappern | B2 | торохтіти | klabēt |
| J604522 | elektronisch | B2 | електронний | elektronisks |
| J911167 | rumlaufen | B2 | тинятися | staigāt apkārt |
| J647955 | apropos | B2 | до речі | starp citu |
| J918803 | wund | B2 | натертий | ievainots |
| J794676 | der Coach | B2 | тренер | treneris |
| J398463 | irgendjemand | B2 | хтось | kāds |
| J264370 | psychologisch | B2 | психологічний | psiholoģisks |
| J260427 | der Sultan | B2 | султан | sultāns |
| J360211 | die Chemikalie | B2 | хімікат | ķīmiska viela |
| J281137 | die Version | B2 | версія | versija |
| J656885 | die Sicht | B2 | видимість | redzamība |
| J603896 | der Farmer | B2 | фермер | fermeris |
| J151743 | segnen | B2 | благословляти • благословити | svētīt |
| J950817 | mitspielen | B2 | підігравати • підіграти | spēlēt līdzi |
| J279834 | verdecken | B2 | закривати • закрити | aizsegt |
| J847097 | zart | B2 | нежный | maigs |
| J404525 | zehn | B2 | десять | desmit |
| J915699 | das Geschrei | B2 | крик • kliegšana | kliegšana |
| J258082 | der Japaner | B2 | японець | japānis |
| J665623 | die Liga | B2 | ліга | līga |
| J755743 | die Klippe | B2 | скеля | klints |
| J218820 | vermasseln | B2 | псувати • зіпсувати | sabojāt |
| J676951 | die Nachbarschaft | B2 | сусідство | apkaime |
| J768772 | verdecken | B2 | імпульс | aizsegt |
| J979729 | pur | B2 | чистий | tīrs |
| J551063 | die Veranda | B2 | доводити до кінця • довести до кінця | veranda |
| J726062 | die Dankbarkeit | B2 | вдячність | pateicība |
| J606731 | schubsen | B2 | штовхати • штовхнути | pagrūst |
| J176824 | durchsuchen | B2 | обшукувати • обшукати | pārmeklēt |
| J702037 | nirgendwohin | B2 | нікуди | nekur |
| J797974 | der Psychopath | B2 | психопат | psihopāts |
| J332587 | provozieren | B2 | провокувати • спровокувати | provocēt |
| J843467 | der Terrorist | B2 | терорист | terorists |
| J143308 | verdorben | B2 | зіпсований | sabojāts |
| J592289 | entgehen | B2 | уникати • уникнути | izvairīties |
| J826337 | der Admiral | B2 | адмірал | admirālis |
| J610232 | bedauerlich | B2 | прикрий | nožēlojams |
| J316759 | der Sektor | B2 | сектор | sektors |
| J635164 | genetisch | B2 | генетичний | ģenētisks |
| J749612 | moralisch | B2 | моральний | morāls |
| J719992 | der Geier | B2 | гриф | grifs |
| J489391 | ausrechnen | B2 | обчислювати • обчислити | aprēķināt |
| J727981 | sexuell | B2 | сексуальний | seksuāls |
| J365801 | zerrissen | B2 | розірваний | saplēsts |
| J528474 | das Anzeichen | B2 | ознака | pazīme |
| J552440 | anstarren | B2 | витріщатися • витріщитися | blenzt |
| J812919 | das Privileg | B2 | привілей | privilēģija |
| J441053 | die Zeremonie | B2 | церемонія | ceremonija |
| J610257 | spendieren | B2 | пригощати • пригостити | izmaksāt |
| J939673 | der Krach | B2 | шум | troksnis |
| J107036 | angucken | B2 | роздивлятися • роздивитися | apskatīt |
| J623381 | der Sensor | B2 | датчик | sensors |
| J639131 | ohnehin | B2 | и так | tā kā tā |
| J497017 | registrieren | B2 | реєструвати • зареєструвати | reģistrēt |
| J759092 | verschonen | B2 | щадити • пощадити | saudzēt |
| J580517 | der Thron | B2 | трон | tronis |
| J168968 | anschreien | B2 | кричати на • накричати на | uzkliegt |
| J208323 | der Teufel | B2 | чорт | velns |
| J963465 | schnallen | B2 | кумекати • покумекати | saprast (sarunvalodā) |
| J271429 | anderthalb | B2 | півтора | pusotra |
| J925005 | der Whisky | B2 | віскі | viskijs |
| J880432 | lausig | B2 | паскудний | nožēlojams |
| J514436 | der Franzose | B2 | француз | francūzis |
| J385207 | heulen | B2 | ревіти • заревіти | raudāt |
| J607408 | der Assistent | B2 | асистент | asistents |
| J333363 | logisch | B2 | логічний | loģisks |
| J207265 | der Gouverneur | B2 | губернатор | gubernators |
| J416389 | hinlegen | B2 | класти • покласти | nolikt |
| J706927 | anvertrauen | B2 | довіряти • довірити | uzticēt |
| J537990 | japanisch | B2 | японський | japāņu |
| J238829 | erneut | B2 | знову | atkal |
| J239834 | die Depression | B2 | депресія | depresija |
| J186623 | der Cowboy | B2 | ковбой | kovbojs |
| J679579 | das Archiv | B2 | архів | arhīvs |
| J802732 | selbe | B2 | той самий | tas pats |
| J321370 | dran | B2 | на черзі | klāt |
| J382217 | spirituell | B2 | духовний | garīgs |
| J335253 | zufolge | B2 | згідно з | saskaņā ar |
| J930457 | aua | B2 | ой | ai |
| J167946 | der Engel | B2 | ангел | eņģelis |
| J320886 | die Drohne | B2 | дрон | drons |
| J551179 | der Orden | B2 | орден | ordenis |
| J385652 | vorbeischauen | B2 | заглядати • заглянути | ienākt ciemos |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J835672 | der Wurm | B2 | хробак | tārps |
| J598993 | bunkern | B2 | припрятывать • припрятать | uzkrāt |
| J589023 | die Dimension | B2 | вимір | dimensija |
| J842181 | stellvertretend | B2 | заступник | vietnieka |
| J295928 | aufwachsen | B2 | виростати • вирости | uzaugt |
| J486524 | der Scherz | B2 | жарт | joks |
| J253896 | herrje | B2 | ой леле | ak vai |
| J430288 | die Kommode | B2 | комод | kumode |
| J724625 | der Gewinner | B2 | переможець | uzvarētājs |
| J375605 | der Tumor | B2 | пухлина | audzējs |
| J948210 | auflegen | B2 | класти слухавку • покласти слухавку | nolikt klausuli |
| J432219 | erstechen | B2 | заколювати • заколоти | nodurt |
| J208808 | der Dollar | B2 | долар | dolārs |
| J411984 | runterkommen | B2 | спускатися • спуститися | nokāpt lejā |
| J155455 | das Finale | B2 | фінал | fināls |
| J958770 | reingehen | B2 | заходити • зайти | ieiet iekšā |
| J128775 | der Alkoholiker | B2 | алкоголік | alkoholiķis |
| J722586 | ungern | B2 | неохоче | negribīgi |
| J455499 | entspannen | B2 | розслаблятися • розслабитися | atslābināties |
| J735358 | fernhalten | B2 | тримати подалі | turēt pa gabalu |
| J278468 | besorgt | B2 | стурбований | norūpējies |
| J402840 | abschneiden | B2 | відрізати | nogriezt |
| J974081 | der Verlass | B2 | надійність | paļaušanās |
| J761254 | der Impuls | B2 | імпульс | impulss |
| J120941 | aufsetzen | B2 | надягати • надягти | uzlikt |
| J663782 | wundervoll | B2 | чудовий | brīnišķīgs |
| J769631 | die Auszeit | B2 | перерва | pārtraukums |
| J845546 | die Suite | B2 | люкс | luksusnumurs |
| J420745 | rauskommen | B2 | виходити • вийти | iznākt ārā |
| J846613 | der Prinz | B2 | принц | princis |
| J977776 | charmant | B2 | чарівний | burvīgs |
| J729135 | hilfreich | B2 | корисний | noderīgs |
| J205714 | der Herzog | B2 | герцог | hercogs |
| J283371 | die Medaille | B2 | медаль | medaļa |
| J321396 | der Diamant | B2 | діамант | dimants |
| J971286 | unfassbar | B2 | неймовірний | neaptverams |
| J837625 | liebevoll | B2 | люблячий | mīlošs |
| J961280 | unsichtbar | B2 | невидимий | neredzams |
| J351352 | der/das Safe | B2 | сейф | seifs |
| J532863 | die Frequenz | B2 | частота | frekvence |
| J476117 | deaktivieren | B2 | вимикати • вимкнути | deaktivizēt |
| J668653 | der Pudel | B2 | пудель | pūdelis |
| J379381 | worauf | B2 | на що | uz ko |
| J880685 | zusammenhalten | B2 | триматися разом | turēties kopā |
| J683149 | obdachlos | B2 | безпритульний | bezpajumtnieks |
| J970786 | sehnen | B2 | тужити | ilgoties |
| J953341 | anfahren | B2 | збивати • збити | uzbraukt |
| J487742 | erschaffen | B2 | створювати | radīt |
| J577221 | ticken | B2 | цокати | tikšķēt |
| J392137 | klassisch | B2 | класичний | klasisks |
| J200304 | zueinander | B2 | одне до одного | vienam pret otru |
| J397199 | der Mandant | B2 | клієнт | klients (advokāta) |
| J372418 | das Koma | B2 | кома | koma |
| J487455 | primitiv | B2 | примітивний | primitīvs |
| J175856 | irisch | B2 | ірландський | īru |
| J207417 | arabisch | B2 | арабський | arābu |
| J228388 | die Meile | B2 | миля | jūdze |
| J479024 | weswegen | B2 | чому | kāpēc |
