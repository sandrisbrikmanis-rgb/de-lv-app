# UZDEVUMS: krievu (RU) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/ru.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — KRIEVU (RU).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Literārā krievu valoda; „ё” vienmēr. Darbības vārds — nenoteiksmes aspektu pāris „nepabeigtais • pabeigtais” (покупать • купить); divaspektu vai vienaspekta darbības vārdiem viena forma. Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J850806 | zahlen | A1 | платить • заплатить | maksāt |
| J362603 | ankreuzen | A1 | отмечать крестиком • отметить крестиком | atzīmēt ar krustiņu |
| J882295 | die Papiere | A1 | документы | dokumenti |
| J840974 | das Apartment | A1 | домохозяин | apartaments |
| J927760 | die Entschuldigung | A1 | извинение | atvainošanās |
| J761301 | der/die Erwachsene | A1 | взрослый | pieaugušais |
| J493078 | der Vermieter | A1 | арендодатель | izīrētājs |
| J529217 | das Studium | A1 | учёба | studijas |
| J837949 | das Ausland | A1 | заграница | ārzemes |
| J675676 | abfliegen | A1 | вылетать • вылететь | izlidot |
| J723708 | die Woche | A1 | неделя | nedēļa |
| J525443 | das Wort | A1 | слово | vārds |
| J234428 | plus | A1 | плюс | plus |
| J984498 | Finnland | A1 | Финляндия | Somija |
| J678667 | die Finnin | A1 | финка | soma |
| J509063 | geschlossen | A1 | закрыто | slēgts |
| J686618 | die Aussage | A1 | высказывание | apgalvojums |
| J856266 | das Einzelzimmer | A1 | одноместный номер | vienvietīgs numurs |
| J457678 | tschüss | A1 | пока | atā |
| J784269 | der Ehemann | A1 | муж | vīrs |
| J541388 | das Fahrrad | A1 | велосипед | velosipēds |
| J695270 | mitkommen | A1 | идти вместе • пойти вместе | nākt līdzi |
| J520486 | die Ehefrau | A1 | жена | sieva |
| J366555 | die Freizeit | A1 | свободное время | brīvais laiks |
| J324094 | wohin | A1 | куда | uz kurieni |
| J521854 | geöffnet | A1 | открыто | atvērts |
| J219791 | möchten | A1 | хотеть | vēlēties |
| J972361 | die Auskunft | A1 | справка | uzziņa |
| J220871 | der Ausflug | A1 | экскурсия | ekskursija |
| J440671 | der Mexikaner | A1 | мексиканец | meksikānis |
| J488505 | der Geburtsort | A1 | место рождения | dzimšanas vieta |
| J578697 | der Türke | A1 | турок | turks |
| J143369 | die Wohnung | A1 | квартира | dzīvoklis |
| J401340 | ausfüllen | A1 | заполнять • заполнить | aizpildīt |
| J797527 | wunderbar | A1 | чудесный | brīnišķīgs |
| J524183 | Deutschland | A1 | Германия | Vācija |
| J578116 | der Opa | A1 | дедушка | vectētiņš |
| J792775 | der Ausländer | A1 | иностранец | ārzemnieks |
| J245540 | kriegen | A1 | получать • получить | dabūt |
| J723250 | mitbringen | A1 | приносить с собой • принести с собой | atnest līdzi |
| J688832 | danke | A1 | спасибо • paldies | paldies |
| J232982 | der Test | A1 | тест | tests |
| J999463 | circa | A1 | примерно | apmēram |
| J555966 | Mexiko | A1 | Мексика | Meksika |
| J964002 | die Disco | A1 | дискотека | diskotēka |
| J224312 | das Geburtsjahr | A1 | год рождения | dzimšanas gads |
| J974785 | das Apartment | A1 | апартаменты | apartaments |
| J248009 | die Fahrkarte | A1 | билет | braukšanas biļete |
| J201161 | der Ausgang | A1 | выход | izeja |
| J885401 | das Baby | A1 | младенец | zīdainis |
| J389834 | buchstabieren | A1 | называть по буквам • назвать по буквам | nosaukt pa burtiem |
| J141539 | daneben | A1 | рядом | blakus |
| J117925 | danke | A1 | спасибо | paldies |
| J979139 | die Ansage | A1 | объявление | paziņojums |
| J316823 | das Doppelzimmer | A1 | двухместный номер | divvietīgs numurs |
| J706449 | der Familienname | A1 | фамилия | uzvārds |
| J902558 | wohnen | A1 | жить | dzīvot |
| J138350 | das Baby | A1 | немовля | zīdainis |
| J763681 | die Praxis | A1 | врачебный кабинет | ārsta prakse |
| J759909 | die Oma | A1 | бабушка | vecmāmiņa |
| J690529 | die Hausaufgabe | A1 | домашнее задание | mājasdarbs |
| J364677 | ankreuzen | A1 | отмечать крестиком • отметить крестиком • atzīmēt ar krustiņu | atzīmēt ar krustiņu |
| J419790 | wir | A1 | мы | mēs |
| J154111 | das Hobby | A1 | хобби | hobijs |
| J662647 | hallo | A1 | привет | sveiki |
| J943852 | minus | A1 | минус | mīnus |
| J950802 | die Durchsage | A1 | объявление по громкоговорителю | paziņojums pa skaļruni |
| J994932 | aussehen | A1 | выглядеть | izskatīties |
| J668077 | die Zeitung | A1 | газета | avīze |
| J253548 | der Verkäufer | A1 | продавец | pārdevējs |
| J559623 | woher | A1 | откуда | no kurienes |
| J275492 | der/die Deutsche | A1 | немец | vācietis |
| J171391 | der Hausmann | A1 | домохозяин | mājsaimnieks |
| J677712 | der Finne | A1 | финн | soms |
| J617318 | das Frühjahr | A1 | весна | pavasaris |
| J704625 | ausmachen | A1 | выключать • выключить | izslēgt |
| J716241 | man | A1 | человек | (vispārīgs teikuma priekšmets) |
| J453364 | der Arbeitsplatz | A1 | рабочее место | darbavieta |
| J450477 | das Praktikum | A1 | практика | prakse |
| J784616 | einkaufen | A1 | делать покупки • сделать покупки | iepirkties |
| J950648 | duschen | A1 | принимать душ • принять душ | iet dušā |
| J949637 | überweisen | A1 | переводить • перевести | pārskaitīt |
| J773415 | später | A1 | позже | vēlāk |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J736483 | donnerstags | A2 | по четвергам | ceturtdienās |
| J272992 | stressig | A2 | напряжённый | saspringts |
| J461428 | online | A2 | онлайн | tiešsaistē |
| J451475 | das Schlafzimmer | A2 | спальня | guļamistaba |
| J539362 | das Poster | A2 | плакат | plakāts |
| J620231 | das Wohnzimmer | A2 | гостиная | dzīvojamā istaba |
| J428706 | der Winter | A2 | зима | ziema |
| J307997 | der Mechaniker | A2 | механик | mehāniķis |
| J632153 | komisch | A2 | странный | dīvains |
| J663983 | blöd | A2 | глупый | stulbs |
| J911498 | Österreich | A2 | Австрия | Austrija |
| J605841 | als | A2 | как | kā |
| J828750 | montags | A2 | по понедельникам | pirmdienās |
| J574645 | das Tablet | A2 | планшет | planšetdators |
| J534337 | basteln | A2 | мастерить • смастерить | meistarot |
| J688302 | die Geldbörse | A2 | кошелёк | maks |
| J354100 | buchen | A2 | бронировать | rezervēt |
| J391223 | der Workshop | A2 | мастер-класс | darbnīca |
| J141935 | das Konzert | A2 | плакат | koncerts |
| J108813 | das Taschengeld | A2 | карманные деньги | kabatas nauda |
| J447473 | der Name | A2 | имя | vārds (personas) |
| J556824 | der Babysitter | A2 | няня | aukle |
| J760781 | der Polizist | A2 | полицейский | policists |
| J709771 | der Zahn | A2 | зуб | zobs |
| J532937 | der Arbeitstag | A2 | рабочий день | darbdiena |
| J653649 | sportlich | A2 | спортивный | sportisks |
| J156983 | wirklich | A2 | действительно | tiešām |
| J555308 | chatten | A2 | переписываться в чате | čatot |
| J463127 | viermal | A2 | четыре раза | četras reizes |
| J283150 | die Ermäßigung | A2 | скидка | atlaide |
| J984047 | beenden | A2 | заканчивать • закончить | pabeigt |
| J264874 | nächste | A2 | следующий | nākamais |
| J539341 | samstags | A2 | по субботам | sestdienās |
| J375763 | Luxemburg | A2 | Люксембург | Luksemburga |
| J192307 | der Schweizer | A2 | швейцарец | šveicietis |
| J130828 | fantastisch | A2 | фантастический | fantastisks |
| J870385 | freitags | A2 | по пятницам | piektdienās |
| J537236 | der Wunsch | A2 | желание | vēlēšanās |
| J786912 | ausgehen | A2 | выходить • выйти | iziet (izklaidēties) |
| J599449 | beantworten | A2 | отвечать на • ответить на | atbildēt |
| J980134 | das Zelt | A2 | палатка | telts |
| J768187 | das Rezept | A2 | рецепт | recepte |
| J181808 | die Zeitschrift | A2 | журнал | žurnāls |
| J704828 | wünschen | A2 | желать • пожелать | vēlēt |
| J576186 | leidtun | A2 | сожалеть • пожалеть | būt žēl |
| J449624 | der/das Blog | A2 | блог | blogs |
| J835864 | der Handwerker | A2 | ремесленник | amatnieks |
| J380268 | der Witz | A2 | анекдот | joks |
| J245866 | kontrollieren | A2 | контролировать • проконтролировать | pārbaudīt |
| J273298 | wenigstens | A2 | по крайней мере | vismaz |
| J541667 | vorher | A2 | заранее | iepriekš |
| J594595 | der Club | A2 | клуб | klubs |
| J238858 | das Stockwerk | A2 | этаж | stāvs |
| J307704 | die Kenntnisse | A2 | знания | zināšanas |
| J362088 | der Tipp | A2 | совет | padoms |
| J888028 | das Produkt | A2 | продукт | produkts |
| J888666 | österreichisch | A2 | австрийский | austriešu |
| J749057 | der Ehepartner | A2 | супруг | laulātais draugs |
| J376316 | romantisch | A2 | романтичный | romantisks |
| J487075 | die Süßigkeiten | A2 | сладости | saldumi |
| J766544 | vorn | A2 | впереди | priekšā |
| J591860 | die Wolke | A2 | облако | mākonis |
| J644720 | der Angestellter | A2 | служащий | darbinieks |
| J754922 | das Team | A2 | команда | komanda |
| J886765 | die Ausbildung | A2 | образование | izglītība |
| J362187 | auspacken | A2 | распаковывать • распаковать | izsaiņot |
| J142883 | surfen | A2 | сидеть в интернете | sērfot |
| J719313 | Europa | A2 | Европа | Eiropa |
| J727719 | die Verspätung | A2 | по крайней мере | kavēšanās |
| J993984 | hoffentlich | A2 | надеюсь | cerams |
| J778074 | surfen | A2 | сидіти в інтернеті | sērfot |
| J838786 | der Stadtplan | A2 | план города | pilsētas plāns |
| J219452 | die Verspätung | A2 | опоздание | kavēšanās |
| J207405 | diskutieren | A2 | обсуждать • обсудить | diskutēt |
| J363294 | als | A2 | як | kā |
| J847544 | planen | A2 | планировать • запланировать | plānot |
| J407596 | preiswert | A2 | недорогой | izdevīgs |
| J439857 | luxemburgisch | A2 | люксембургский | luksemburgiešu |
| J347985 | der Fahrplan | A2 | расписание | kustības saraksts |
| J993358 | der Österreicher | A2 | австриец | austrietis |
| J302225 | schweizerisch | A2 | швейцарский | šveiciešu |
| J750420 | sympathisch | A2 | симпатичный | simpātisks |
| J565965 | sonntags | A2 | по воскресеньям | svētdienās |
| J755908 | der Sportplatz | A2 | спортплощадка | sporta laukums |
| J377544 | ausgeben | A2 | тратить • потратить | tērēt |
| J479341 | nebenan | A2 | по соседству | blakus |
| J530314 | der Umzug | A2 | переезд | pārcelšanās |
| J483632 | der Zettel | A2 | записка | zīmīte |
| J519713 | die Fundsachen | A2 | находки | atrastās mantas |
| J583828 | der Luxemburger | A2 | по субботам | luksemburgietis |
| J942821 | das Konzert | A2 | концерт | koncerts |
| J170013 | das Produkt | A2 | продукт • produkts | produkts |
| J273068 | der Krimi | A2 | детектив | detektīvfilma |
| J494758 | der Hamburger | A2 | гамбургер | hamburgers |
| J243327 | die Ampel | A2 | светофор | luksofors |
| J884469 | das Festival | A2 | фестиваль | festivāls |
| J400917 | das Projekt | A2 | проект | projekts |
| J766063 | der Motorroller | A2 | мотороллер | motorollers |
| J277365 | mittwochs | A2 | по средам | trešdienās |
| J767373 | typisch | A2 | типичный | tipisks |
| J179023 | das Radio | A2 | радио | radio |
| J991466 | super | A2 | супер | lielisks |
| J573366 | die Suppe | A2 | суп | zupa |
| J435010 | die Zahl | A2 | число | skaitlis |
| J682416 | das Quiz | A2 | викторина | viktorīna |
| J973740 | ausruhen | A2 | отдыхать • отдохнуть | atpūsties |
| J782814 | dienstags | A2 | по вторникам | otrdienās |
| J171176 | die Wurst | A2 | колбаса | desa |
| J306770 | fotografieren | A2 | фотографировать • сфотографировать | fotografēt |
| J923243 | die Nudel | A2 | лапша | nūdele |
| J612296 | der Fotoapparat | A2 | фотоаппарат | fotoaparāts |
| J438157 | raus | A2 | наружу | ārā |
| J991924 | der Techniker | A2 | техник | tehniķis |
| J814296 | der Auszubildender | A2 | ученик | māceklis |
| J693631 | der Luxemburger | A2 | люксембуржец | luksemburgietis |
| J823297 | der/das Laptop | A2 | ноутбук | klēpjdators |
| J301680 | der Star | A2 | звезда | zvaigzne |
| J425900 | die Gabel | A2 | вилка | dakša |
| J968642 | außer | A2 | кроме | izņemot |
| J970981 | die Reinigung | A2 | химчистка | ķīmiskā tīrītava |
| J198601 | zeigen | A2 | показывать • показать | rādīt |
| J685552 | die Ahnung | A2 | предчувствие | nojauta |
| J409286 | der Rundgang | A2 | обход | apskates gājiens |
| J368185 | der Krankenpfleger | A2 | медбрат | medbrālis |
| J158955 | witzig | A2 | остроумный | asprātīgs |
| J820988 | die Grippe | A2 | грипп | gripa |
| J249392 | der/das Link | A2 | ссылка | saite |
| J984574 | renovieren | A2 | ремонтировать • отремонтировать | remontēt |
| J326312 | der Supermarkt | A2 | супермаркет | lielveikals |
| J573462 | das Zentrum | A2 | центр | centrs |
| J679446 | aufregend | A2 | волнующий | aizraujošs |
| J934900 | die Baustelle | A2 | стройка | būvlaukums |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J902172 | zahlreich | B1 | многочисленный | daudzi |
| J727455 | die Uniform | B1 | форма | uniforma |
| J425547 | okay | B1 | ладно | labi |
| J198446 | regional | B1 | региональный | reģionāls |
| J701710 | der Lift | B1 | лифт | lifts |
| J895709 | der Gehsteig | B1 | тротуар | ietve |
| J434952 | abonnieren | B1 | подписываться • подписаться | abonēt |
| J878876 | flexibel | B1 | гибкий | elastīgs |
| J337114 | irgendwann | B1 | колись | kādreiz |
| J478476 | der Killer | B1 | убийца | slepkava |
| J550066 | die Zahncreme | B1 | зубная паста | zobu pasta |
| J781280 | Tierpark | B1 | терраса | zooloģiskais dārzs |
| J908041 | kopieren | B1 | копировать • скопировать | kopēt |
| J829318 | die Statistik | B1 | статистика | statistika |
| J341171 | wirken | B1 | действовать | iedarboties |
| J622353 | cool | B1 | классный | forši |
| J782855 | Tierpark | B1 | зоопарк | zooloģiskais dārzs |
| J633001 | aufschreiben | B1 | записывать • записать | pierakstīt |
| J975366 | die Metropole | B1 | мегаполис | metropole |
| J421275 | schminken | B1 | краситься • накраситься | grimēties |
| J476633 | auseinander | B1 | врозь | šķirti |
| J987907 | die Klassenarbeit | B1 | контрольная работа • kontroldarbs | kontroldarbs |
| J852036 | der Verlierer | B1 | проигравший | zaudētājs |
| J715254 | zusagen | B1 | соглашаться • согласиться | piekrist |
| J576108 | die Personalien | B1 | личные данные | personas dati |
| J354772 | die Bedienungsanleitung | B1 | инструкция по эксплуатации | lietošanas instrukcija |
| J123126 | der Laster | B1 | грузовик | kravas automašīna |
| J882804 | der Alltag | B1 | повседневность | ikdiena |
| J939003 | der Pfleger | B1 | санитар | kopējs |
| J864140 | die Fortbildung | B1 | повышение квалификации | kvalifikācijas celšana |
| J782825 | jederzeit | B1 | в любое время | jebkurā laikā |
| J577837 | abbiegen | B1 | поворачивать • повернуть | nogriezties |
| J802514 | sämtliche | B1 | все | visi |
| J709216 | ausrichten | B1 | передавать • передать | nodot (ziņu) |
| J302675 | der/die Kranke | B1 | больной | slimnieks |
| J382380 | zurechtkommen | B1 | справляться • справиться | tikt galā |
| J127760 | das Netzwerk | B1 | сеть | tīkls |
| J694601 | präsentieren | B1 | представлять • представить | prezentēt |
| J349066 | die Fortsetzung | B1 | продолжение | turpinājums |
| J197229 | das Girokonto | B1 | текущий счёт | norēķinu konts |
| J201354 | ausrichten | B1 | увольнение | nodot (ziņu) |
| J387026 | googeln | B1 | гуглить • погуглить • meklēt Google | meklēt Google |
| J205892 | das Erlebnis | B1 | впечатление | piedzīvojums |
| J235575 | die Zeile | B1 | строка | rinda |
| J819856 | hinweisen | B1 | указывать • указать | norādīt |
| J278491 | das Verkehrszeichen | B1 | дорожный знак | ceļa zīme |
| J510421 | die Feuerwehr | B1 | пожарная команда | ugunsdzēsēji |
| J520244 | das Zeichen | B1 | знак | zīme |
| J579896 | das Souvenir | B1 | сувенир | suvenīrs |
| J217370 | die Therapie | B1 | терапия | terapija |
| J122319 | die Erholung | B1 | отдых | atpūta |
| J197398 | die Berufsschule | B1 | профессиональное училище | arodskola |
| J655940 | ukrainisch | B1 | украинский | ukraiņu |
| J585816 | die Zahlung | B1 | платёж | maksājums |
| J894083 | fair | B1 | честный | godīgs |
| J434410 | türkisch | B1 | турецкий | turku |
| J520345 | unheimlich | B1 | жуткий | baismīgs |
| J228611 | das Alphabet | B1 | алфавит | alfabēts |
| J407388 | das Hühnchen | B1 | курица | cālis |
| J844467 | das Cola | B1 | кола | kola |
| J807455 | die Fachfrau | B1 | специалистка | speciāliste |
| J633315 | der Fachmann | B1 | специалист | speciālists |
| J796673 | die Show | B1 | шоу | šovs |
| J469880 | zentral | B1 | центральный | centrāls |
| J382514 | der Einbruch | B1 | взлом | ielaušanās |
| J640581 | das Tennis | B1 | теннис | teniss |
| J360984 | gleichfalls | B1 | взаимно | tāpat arī jums |
| J870571 | das Tram | B1 | трамвай | tramvajs |
| J149237 | live | B1 | в прямом эфире | tiešraidē |
| J551263 | die Nachhilfe | B1 | репетиторство | privātstundas |
| J226589 | der Tagesablauf | B1 | распорядок дня | dienas kārtība |
| J586892 | zerstören | B1 | разрушать • разрушить | iznīcināt |
| J489877 | ausschließlich | B1 | исключительно | tikai |
| J625204 | die Steckdose | B1 | розетка | kontaktligzda |
| J152809 | ungewöhnlich | B1 | необычный | neparasts |
| J684080 | die Tradition | B1 | традиция | tradīcija |
| J184569 | der Schreck | B1 | испуг | izbīlis |
| J901349 | die Unterstützung | B1 | поддержка | atbalsts |
| J796402 | die Reservierung | B1 | бронирование | rezervācija |
| J308909 | die Zeichnung | B1 | рисунок | zīmējums |
| J573910 | betrunken | B1 | пьяный | piedzēries |
| J815805 | der Bürgermeister | B1 | мэр | mērs |
| J911656 | der Anspruch | B1 | претензия | prasība |
| J606418 | das Taschentuch | B1 | носовой платок | kabatlakats |
| J641709 | hupen | B1 | сигналить • посигналить | taurēt |
| J413605 | der Hersteller | B1 | производитель | ražotājs |
| J446477 | die Vollzeit | B1 | полный рабочий день | pilna slodze |
| J179829 | das Waschmittel | B1 | стиральный порошок | mazgāšanas līdzeklis |
| J126087 | der Minister | B1 | министр | ministrs |
| J503553 | der Ausdruck | B1 | выражение | izteiciens |
| J924347 | die Förderung | B1 | поддержка | atbalsts |
| J642088 | die Unterhaltung | B1 | разговор | saruna |
| J480391 | der Ketschup | B1 | кетчуп | kečups |
| J652007 | die Rufnummer | B1 | номер телефона | tālruņa numurs |
| J848322 | die Qualifikation | B1 | квалификация | kvalifikācija |
| J189369 | die Ausnahme | B1 | исключение | izņēmums |
| J106384 | das Steak | B1 | стейк | steiks |
| J970226 | worum | B1 | о чём | par ko |
| J741528 | entsorgen | B1 | утилизировать | utilizēt |
| J411192 | der Antwortbogen | B1 | бланк ответов | atbilžu lapa |
| J895089 | zugänglich | B1 | доступный | pieejams |
| J629780 | öfter | B1 | чаще | biežāk |
| J812281 | zuordnen | B1 | соотносить • соотнести | piekārtot |
| J644748 | die Verabredung | B1 | встреча | tikšanās |
| J128371 | hinterher | B1 | потом | pēc tam |
| J753153 | der Protest | B1 | протест | protests |
| J100958 | der Strafzettel | B1 | штраф | soda kvīts |
| J717716 | runterwerfen | B1 | сбрасывать вниз • сбросить вниз | nomest lejā |
| J953668 | die Unterlagen | B1 | документы | dokumenti |
| J577771 | viertens | B1 | в-четвёртых | ceturtkārt |
| J327848 | genehmigen | B1 | разрешать • разрешить | atļaut |
| J113166 | das Buffet | B1 | шведский стол | bufete |
| J200621 | die Halbpension | B1 | полупансион | pusiepansija |
| J732136 | die Erhöhung | B1 | повышение | paaugstinājums |
| J465764 | der Rabatt | B1 | скидка | atlaide |
| J874263 | die Steckdose | B1 | розетка • kontaktligzda | kontaktligzda |
| J241867 | der Klick | B1 | клик | klikšķis |
| J845352 | ängstlich | B1 | боязливый | bailīgs |
| J385715 | die Methode | B1 | метод | metode |
| J599840 | der Wohnort | B1 | место жительства | dzīvesvieta |
| J387246 | der Azubi | B1 | ученик | māceklis |
| J999394 | tanken | B1 | заправляться • заправиться | uzpildīt degvielu |
| J831959 | ausdrucken | B1 | распечатывать • распечатать | izdrukāt |
| J444374 | der Übersetzer | B1 | переводчик | tulkotājs |
| J224489 | feucht | B1 | влажный | mitrs |
| J413103 | die Recherche | B1 | поиск информации | izpēte |
| J968584 | das Hilfsmittel | B1 | вспомогательное средство | palīglīdzeklis |
| J800741 | abwärts | B1 | вниз | lejup |
| J449677 | Wunder | B1 | чудо | brīnums |
| J468231 | der Hausmeister | B1 | завхоз • apsaimniekotājs | apsaimniekotājs |
| J254936 | anzeigen | B1 | заявлять в полицию • заявить в полицию | ziņot (policijai) |
| J166711 | die Mathe | B1 | математика | matemātika |
| J273810 | vergnügt | B1 | весёлый | jautrs |
| J961396 | der Rechner | B1 | компьютер | dators |
| J493344 | der Mieter | B1 | арендатор | īrnieks |
| J948094 | der Anrufbeantworter | B1 | автоответчик | automātiskais atbildētājs |
| J730402 | die Reportage | B1 | репортаж | reportāža |
| J232393 | die Präsentation | B1 | презентация | prezentācija |
| J810025 | konservativ | B1 | консервативный | konservatīvs |
| J612310 | die Zweitsprache | B1 | второй язык | otrā valoda |
| J595583 | normalerweise | B1 | обычно | parasti |
| J789334 | das Abo | B1 | фиолетовый | abonements |
| J266365 | aufwachen | B1 | просыпаться • проснуться | pamosties |
| J807655 | maximal | B1 | максимально | maksimāli |
| J442282 | hochladen | B1 | загружать • загрузить | augšupielādēt |
| J448718 | der Notruf | B1 | экстренный вызов | ārkārtas izsaukums |
| J427563 | der Anbieter | B1 | поставщик услуг | pakalpojumu sniedzējs |
| J516256 | das Smartphone | B1 | смартфон • viedtālrunis | viedtālrunis |
| J450523 | sodass | B1 | так что | tā ka |
| J816706 | das Sandwich | B1 | сэндвич | sviestmaize |
| J920234 | der Bikini | B1 | бикини | bikini |
| J171060 | die Tastatur | B1 | клавиатура | tastatūra |
| J600464 | der Profisportler | B1 | профессиональный спортсмен | profesionāls sportists |
| J428369 | der Nationalfeiertag | B1 | национальный праздник | valsts svētki |
| J903330 | googeln | B1 | гуглить • погуглить | meklēt Google |
| J247133 | die Entscheidung | B1 | решение | lēmums |
| J138204 | erkältet | B1 | простуженный | saaukstējies |
| J815372 | die Plattform | B1 | платформа | platforma |
| J273887 | wohl | B1 | вероятно | laikam |
| J620603 | pauschal | B1 | общий | kopumā |
| J181008 | voraussichtlich | B1 | предположительно | paredzams |
| J568701 | finanziell | B1 | финансовый | finansiāls |
| J725697 | anschnallen | B1 | пристёгиваться • пристегнуться | piesprādzēties |
| J230565 | die Badewanne | B1 | ванна | vanna |
| J392678 | installieren | B1 | устанавливать • установить | instalēt |
| J808793 | dekorieren | B1 | украшать • украсить | dekorēt |
| J768359 | der Wohnsitz | B1 | место регистрации | dzīvesvieta (deklarētā) |
| J730035 | zuschauen | B1 | наблюдать • понаблюдать | skatīties |
| J739689 | Ukraine | B1 | Украина | Ukraina |
| J613398 | der Killer | B1 | убийца • slepkava | slepkava |
| J225691 | ausfallen | B1 | отменяться • отмениться | nenotikt |
| J229344 | soviel | B1 | насколько | cik |
| J915578 | die Überstunde | B1 | сверхурочный час | virsstunda |
| J866701 | die Enttäuschung | B1 | разочарование | vilšanās |
| J208441 | zerstören | B1 | программное обеспечение | iznīcināt |
| J152160 | vormittags | B1 | до обеда | priekšpusdienā |
| J358006 | die Biologie | B1 | биология | bioloģija |
| J622621 | die Schulden | B1 | долги | parādi |
| J839292 | der Manager | B1 | менеджер | menedžeris |
| J361100 | ausschließen | B1 | исключать • исключить | izslēgt |
| J328273 | staubsaugen | B1 | пылесосить • пропылесосить | sūkt putekļus |
| J604577 | der Einfall | B1 | идея | ideja |
| J409308 | die Teilzeit | B1 | неполный рабочий день | nepilna slodze |
| J777264 | das Mountainbike | B1 | горный велосипед | kalnu velosipēds |
| J277799 | national | B1 | национальный | nacionāls |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J641288 | zelten | B1 | жить в палатке | dzīvot teltī |
| J666355 | die Begründung | B1 | игра в гольф | pamatojums |
| J623028 | der Respekt | B1 | уважение | cieņa |
| J445305 | anerkennen | B1 | признавать • признать | atzīt |
| J510427 | das Suchtmittel | B1 | средство, вызывающее зависимость | atkarību izraisoša viela |
| J478361 | rauf | B1 | наверх | augšā |
| J969819 | der/das Plastik | B1 | пластик | plastmasa |
| J172787 | der Tourismus | B1 | туризм | tūrisms |
| J805795 | das Mineralwasser | B1 | минеральная вода | minerālūdens |
| J771205 | anschaffen | B1 | приобретать • приобрести | iegādāties |
| J207261 | das Verständnis | B1 | понимание | sapratne |
| J933183 | worüber | B1 | о чём | par ko |
| J725966 | die Aushilfe | B1 | временный работник | palīgstrādnieks |
| J845742 | der Wissenschaftler | B1 | учёный | zinātnieks |
| J361431 | nirgendwo | B1 | ніде | nekur |
| J185934 | verliebt | B1 | влюблённый | iemīlējies |
| J591743 | der Sozialarbeiter | B1 | социальный работник | sociālais darbinieks |
| J139917 | die Zustimmung | B1 | согласие | piekrišana |
| J472514 | strafbar | B1 | наказуемый | sodāms |
| J388499 | die Müllabfuhr | B1 | вывоз мусора | atkritumu izvešana |
| J443574 | die Anwältin | B1 | адвокат | advokāte |
| J704632 | der Bundesrat | B1 | бундесрат | Bundesrāts |
| J177768 | beruflich | B1 | профессиональный | profesionāls |
| J333073 | zuständig | B1 | ответственный | atbildīgs |
| J569058 | die Forschung | B1 | исследование | pētniecība |
| J649342 | nirgendwo | B1 | нигде | nekur |
| J605553 | wiederholt | B1 | неоднократно | atkārtoti |
| J442354 | die Integration | B1 | интеграция | integrācija |
| J612688 | der Faktor | B1 | фактор | faktors |
| J119154 | die Einzahlung | B1 | взнос | iemaksa |
| J456240 | der/die Studierende | B1 | студент | students |
| J943882 | die Mahnung | B1 | напоминание о платеже | atgādinājums (par parādu) |
| J518442 | absolut | B1 | абсолютно | absolūti |
| J909588 | die Entlassung | B1 | увольнение | atlaišana |
| J331758 | abmachen | B1 | договариваться • договориться | vienoties |
| J106693 | passiv | B1 | пассивный | pasīvs |
| J813044 | die Reklame | B1 | реклама | reklāma |
| J218831 | die Diskothek | B1 | дискотека | diskotēka |
| J630665 | der Elefant | B1 | слон | zilonis |
| J986538 | anhaben | B1 | быть одетым в | būt mugurā |
| J552461 | der Kloß | B1 | клёцка | klimpa |
| J889740 | die Akademie | B1 | академия | akadēmija |
| J447989 | die Wolle | B1 | шерсть | vilna |
| J395125 | der Kursleiter | B1 | руководитель курса | kursa vadītājs |
| J379212 | verpflegen | B1 | кормить • накормить | ēdināt |
| J929391 | das Studio | B1 | студия | studija |
| J984472 | die Lehrstelle | B1 | место ученика | mācekļa vieta |
| J686086 | vorhin | B1 | только что | nupat |
| J235543 | die Versichertenkarte | B1 | карта медицинского страхования | apdrošināšanas karte |
| J690234 | die Übernachtung | B1 | ночёвка • nakšņošana | nakšņošana |
| J886562 | die Übernachtung | B1 | ночёвка | nakšņošana |
| J192250 | das Müsli | B1 | мюсли | musli |
| J229837 | ernsthaft | B1 | серьёзный | nopietns |
| J741747 | begeistert | B1 | восторженный | sajūsmināts |
| J991543 | ankündigen | B1 | объявлять • объявить | paziņot |
| J649249 | die Theorie | B1 | теория | teorija |
| J976730 | zugehen | B1 | происходить • произойти | notikt |
| J960677 | twittern | B1 | писать в твиттере | tvītot |
| J991885 | der Bundestag | B1 | бундестаг | Bundestāgs |
| J827221 | salzig | B1 | солёный | sāļš |
| J650409 | dauernd | B1 | постоянно | nepārtraukti |
| J254840 | die Fitness | B1 | фитнес | fitness |
| J996300 | die Broschüre | B1 | брошюра | brošūra |
| J624959 | die Türkei | B1 | Турция | Turcija |
| J482328 | rechtlich | B1 | правовой | juridisks |
| J703343 | die Betriebsrätin | B1 | член производственного совета | uzņēmuma padomes locekle |
| J297538 | kritisch | B1 | критический | kritisks |
| J545228 | die Mülltonne | B1 | мусорный бак | atkritumu konteiners |
| J433851 | tagsüber | B1 | днём | dienā |
| J167829 | das Modul | B1 | модуль | modulis |
| J350206 | der Migrant | B1 | мигрант | migrants |
| J956604 | der Intensivkurs | B1 | интенсивный курс | intensīvais kurss |
| J455251 | der Bauernhof | B1 | крестьянский двор | lauku sēta |
| J990346 | violett | B1 | фиолетовый | violets |
| J802156 | Ostsee | B1 | Балтийское море | Baltijas jūra |
| J995657 | irgendwann | B1 | когда-нибудь | kādreiz |
| J760966 | speziell | B1 | специальный | īpašs |
| J667234 | kaputtmachen | B1 | ломать • сломать | salauzt |
| J157662 | die Überzeugung | B1 | убеждение | pārliecība |
| J995275 | einzahlen | B1 | вносить • внести | iemaksāt |
| J829856 | der Lerner | B1 | учащийся | apguvējs |
| J421507 | taub | B1 | глухой | kurls |
| J391278 | die Rückmeldung | B1 | обратная связь | atgriezeniskā saite |
| J458235 | die Realität | B1 | реальность | realitāte |
| J112837 | der Akku | B1 | аккумулятор | akumulators |
| J583204 | die Annonce | B1 | объявление | sludinājums |
| J436137 | die Kommunikation | B1 | общение | saziņa |
| J407449 | das Amt | B1 | ведомство | iestāde |
| J675106 | Reform | B1 | реформа | reforma |
| J810196 | die Bestätigung | B1 | подтверждение | apstiprinājums |
| J927037 | der Abfalleimer | B1 | мусорное ведро | atkritumu tvertne |
| J384278 | fällig | B1 | подлежащий оплате | maksājams |
| J623735 | die Ausfahrt | B1 | съезд | izbrauktuve |
| J680419 | die Wanderung | B1 | поход | pārgājiens |
| J596763 | begrenzt | B1 | ограниченный | ierobežots |
| J841829 | der Knödel | B1 | кнедлик | klimpa |
| J764884 | das Kraftfahrzeug | B1 | автотранспортное средство | mehāniskais transportlīdzeklis |
| J623572 | das Haustier | B1 | домашнее животное | mājdzīvnieks |
| J383118 | die Klassenarbeit | B1 | контрольная работа | kontroldarbs |
| J893441 | das Abonnement | B1 | абонемент | abonements |
| J105959 | der Radfahrer | B1 | велосипедист | velosipēdists |
| J412353 | das Mobiltelefon | B1 | мобильный телефон | mobilais tālrunis |
| J893624 | virtuell | B1 | виртуальный | virtuāls |
| J262356 | das Prost | B1 | за здоровье | prieka! |
| J384412 | der Bundeskanzler | B1 | федеральный канцлер | federālais kanclers |
| J749959 | die DVD | B1 | DVD | DVD |
| J160022 | der Verbrecher | B1 | преступник | noziedznieks |
| J605878 | stilistisch | B1 | стилистический | stilistisks |
| J480612 | die Überzeugung | B1 | убеждение • pārliecība | pārliecība |
| J766402 | der Zeitpunkt | B1 | момент | brīdis |
| J182292 | schick | B1 | шикарный | elegants |
| J509461 | der/das Terminal | B1 | терминал | terminālis |
| J186100 | der Unternehmer | B1 | предприниматель | uzņēmējs |
| J625014 | das Trinkgeld | B1 | чаевые | dzeramnauda |
| J565315 | die Zange | B1 | клещи | knaibles |
| J137547 | ausreichend | B1 | достаточный | pietiekams |
| J181799 | der Umweltschutz | B1 | охрана окружающей среды | vides aizsardzība |
| J937430 | das Golf | B1 | гольф | golfs |
| J882323 | die Couch | B1 | диван | dīvāns |
| J652602 | inklusive | B1 | включая | ieskaitot |
| J104082 | die Wanderung | B1 | интеграция | pārgājiens |
| J548866 | das Dessert | B1 | десерт | deserts |
| J697263 | der Zeuge | B1 | свидетель | liecinieks |
| J873042 | die Software | B1 | программное обеспечение | programmatūra |
| J678425 | das Wörterbuch | B1 | словарь | vārdnīca |
| J143508 | die City | B1 | центр города | pilsētas centrs |
| J380305 | das Smartphone | B1 | смартфон | viedtālrunis |
| J287888 | vermissen | B1 | скучать • соскучиться | ilgoties |
| J677686 | die Vermittlung | B1 | посредничество | starpniecība |
| J125884 | der Spot | B1 | рекламный ролик | reklāmas klips |
| J833958 | die Zahnbürste | B1 | зубная щётка | zobu birste |
| J233441 | die Show | B1 | шоу • šovs | šovs |
| J735552 | abwaschen | B1 | мыть посуду • помыть посуду | mazgāt traukus |
| J830720 | die Übersetzung | B1 | перевод | tulkojums |
| J792780 | zukünftig | B1 | будущий | nākotnes |
| J732802 | der Ukrainer | B1 | украинец | ukrainis |
| J688318 | voneinander | B1 | одне від одного | vienam no otra |
| J241367 | die Mittelschule | B1 | средняя школа | vidusskola |
| J622858 | der Betreuer | B1 | опекун | aprūpētājs |
| J901265 | der Metzger | B1 | мясник | miesnieks |
| J788447 | gewöhnt | B1 | привыкший | pieradis |
| J437588 | der Notruf | B1 | екстрений виклик | ārkārtas izsaukums |
| J838370 | die Terrasse | B1 | терраса | terase |
| J551803 | digital | B1 | цифровой | digitāls |
| J498062 | chic | B1 | шикарный | elegants |
| J392167 | der Ingenieur | B1 | инженер | inženieris |
| J966950 | der Einbrecher | B1 | взломщик | kramplauzis |
| J336585 | befriedigend | B1 | удовлетворительный | apmierinošs |
| J480141 | selber | B1 | сам | pats |
| J751439 | die Kneipe | B1 | пивная | krogs |
| J951982 | neulich | B1 | недавно | nesen |
| J325470 | garantieren | B1 | гарантировать | garantēt |
| J602933 | die Betreuung | B1 | уход | aprūpe |
| J260221 | spätestens | B1 | не позднее | vēlākais |
| J473507 | siezen | B1 | обращаться на «вы» | uzrunāt ar „Sie” |
| J487712 | das Golfspiel | B1 | игра в гольф | golfa spēle |
| J829613 | der Wirt | B1 | хозяин трактира | krodzinieks |
| J976489 | ansprechen | B1 | заговаривать • заговорить | uzrunāt |
| J216505 | vorne | B1 | спереди | priekšā |
| J624615 | die Mobilität | B1 | мобильность | mobilitāte |
| J302431 | der Profi | B1 | профи | profesionālis |
| J668871 | Schweiz | B1 | Швейцария | Šveice |
| J187526 | die Wunde | B1 | рана | brūce |
| J369483 | bloggen | B1 | вести блог | rakstīt blogu |
| J719857 | der Trend | B1 | тенденция | tendence |
| J898849 | die Kindertagesstätte | B1 | детский сад | bērnudārzs |
| J402225 | der Song | B1 | песня | dziesma |
| J825137 | das Kennzeichen | B1 | номерной знак | numura zīme |
| J908144 | lila | B1 | фиолетовый | violets |
| J321209 | spüren | B1 | чувствовать • почувствовать | sajust |
| J766944 | vorhaben | B1 | намереваться | plānot |
| J607856 | korrigieren | B1 | исправлять • исправить | labot |
| J498885 | beantragen | B1 | подавать заявление • подать заявление | pieprasīt |
| J395198 | die Infektion | B1 | инфекция | infekcija |
| J674210 | ausreichen | B1 | хватать • хватить | pietikt |
| J334253 | die Fußgängerzone | B1 | пешеходная зона | gājēju zona |
| J481252 | der Architekt | B1 | архитектор | arhitekts |
| J398525 | das Forum | B1 | форум | forums |
| J469377 | die Ausgabe | B1 | выпуск | izdevums |
| J863997 | alternativ | B1 | альтернативный | alternatīvs |
| J931114 | feststehen | B1 | быть решённым | būt noteiktam |
| J375564 | der Bundespräsident | B1 | федеральный президент | federālais prezidents |
| J859703 | reduzieren | B1 | сокращать • сократить | samazināt |
| J381921 | verschmutzen | B1 | загрязнять • загрязнить | piesārņot |
| J185406 | die Forderung | B1 | требование | prasība |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J517396 | überprüfen | B1 | проверять • проверить | pārbaudīt |
| J124911 | zumindest | B1 | по крайней мере | vismaz |
| J512622 | der Transport | B1 | транспорт | transports |
| J376686 | die Zeugin | B1 | свидетельница | lieciniece |
| J937254 | der Friede | B1 | мир | miers |
| J292476 | außen | B1 | снаружи | ārpusē |
| J325415 | der Kopierer | B1 | копировальный аппарат | kopētājs |
| J884076 | interkulturell | B1 | межкультурный | starpkultūru |
| J387742 | traditionell | B1 | традиционный | tradicionāls |
| J835522 | die Technologie | B1 | технология | tehnoloģija |
| J741480 | spazieren | B1 | гулять | pastaigāties |
| J490575 | das Lexikon | B1 | энциклопедия | enciklopēdija |
| J456530 | der Umtausch | B1 | обмен | apmaiņa |
| J261636 | der/die Tote | B1 | покойник | mirušais |
| J323314 | die Jugendherberge | B1 | молодёжное общежитие | jauniešu viesnīca |
| J547792 | die Wiederholung | B1 | повторение | atkārtojums |
| J540222 | farbig | B1 | цветной | krāsains |
| J926227 | der Steward | B1 | стюард | stjuarts |
| J772744 | nützen | B1 | приносить пользу | noderēt |
| J628668 | realistisch | B1 | реалистичный | reālistisks |
| J210928 | ausländisch | B1 | иностранный | ārzemju |
| J659211 | der Geldautomat | B1 | банкомат | bankomāts |
| J328023 | die Veranstaltung | B1 | мероприятие | pasākums |
| J715182 | die Sauce | B1 | соус | mērce |
| J801363 | minimal | B1 | минимальный | minimāls |
| J604282 | die Zutaten | B1 | ингредиенты | sastāvdaļas |
| J425544 | wütend | B1 | разъярённый | nikns |
| J197500 | die Migration | B1 | миграция | migrācija |
| J723055 | unterschiedlich | B1 | различный | atšķirīgs |
| J202336 | die Vermietung | B1 | сдача в аренду | izīrēšana |
| J303068 | sinnvoll | B1 | разумный | jēgpilns |
| J668714 | der Hausmeister | B1 | завхоз | apsaimniekotājs |
| J325259 | die Anwältin | B1 | разговор | advokāte |
| J955540 | die Grafik | B1 | графика | grafika |
| J580420 | die Trennung | B1 | расставание | šķiršanās |
| J147008 | die Milliarde | B1 | миллиард | miljards |
| J548944 | voneinander | B1 | друг от друга | vienam no otra |
| J501202 | umso | B1 | тем более | jo |
| J291228 | tippen | B1 | печатать • напечатать | rakstīt (uz tastatūras) |
| J255187 | der Praktikant | B1 | практикант | praktikants |
| J996446 | betreuen | B1 | опекать | aprūpēt |
| J449136 | die Konkurrenz | B1 | конкуренция | konkurence |
| J470937 | das Jahrtausend | B1 | тысячелетие | gadu tūkstotis |
| J771082 | der Snack | B1 | перекус | uzkoda |
| J520812 | die Besprechung | B1 | совещание | apspriede |
| J280971 | der Krankenwagen | B1 | скорая помощь | ātrā palīdzība |
| J195488 | der Wissenschaftler | B1 | учёный • zinātnieks | zinātnieks |
| J565048 | das Abo | B1 | подписка | abonements |
| J673714 | städtisch | B1 | городской | pilsētas |
| J929746 | der Kontinent | B1 | континент | kontinents |
| J679928 | die Planung | B1 | планирование | plānošana |
| J251969 | die Gitarre | B1 | гитара | ģitāra |
| J532841 | theoretisch | B1 | теоретический | teorētisks |
| J968631 | zusätzlich | B1 | дополнительный | papildu |
| J621956 | die Wirkung | B1 | действие | iedarbība |
| J304989 | Medien | B1 | СМИ | plašsaziņas līdzekļi |
| J797624 | abheben | B1 | снимать • снять | izņemt (naudu) |
| J111458 | die Wissenschaft | B1 | наука | zinātne |
| J224624 | der Pinguin | B1 | пингвин | pingvīns |
| J273659 | der Moderator | B1 | ведущий | vadītājs (raidījuma) |
| J786335 | geschieden | B1 | разведённый | šķīries |
| J781322 | die Distanz | B1 | расстояние | attālums |
| J389590 | die Überraschung | B1 | сюрприз | pārsteigums |
| J450216 | jeweils | B1 | каждый раз | katrreiz |
| J598573 | gucken | B1 | смотреть • посмотреть | skatīties |
| J951530 | der Beleg | B1 | чек | čeks |
| J375308 | die Kneipe | B1 | пивная • krogs | krogs |
| J363423 | die Begründung | B1 | обоснование | pamatojums |
| J845551 | anschließen | B1 | подключать • подключить | pieslēgt |
| J434081 | Daten | B1 | данные | dati |
| J957635 | statistisch | B1 | статистический | statistisks |
| J579293 | genauso | B1 | точно так же | tieši tāpat |
| J183812 | waagerecht | B1 | горизонтальный | horizontāls |
| J165006 | wahnsinnig | B1 | безумный | traks |
| J251856 | der Swimmingpool | B1 | бассейн | peldbaseins |
| J358431 | der Kunststoff | B1 | пластмасса | plastmasa |
| J111795 | einschließlich | B1 | включая | ieskaitot |
| J516786 | die Struktur | B1 | структура | struktūra |
| J750863 | das Zertifikat | B1 | сертификат | sertifikāts |
| J663330 | mailen | B1 | отправлять по электронной почте • отправить по электронной почте | sūtīt e-pastu |
| J907533 | mittags | B1 | в обед | pusdienlaikā |
| J193762 | die Arbeitsstelle | B1 | место работы | darbavieta |
| J423323 | zählen | B1 | считать • сосчитать | skaitīt |
| J289513 | operieren | B1 | оперировать | operēt |
| J850521 | die Wirtschaft | B1 | хозяйство | saimniecība |
| J718304 | die Umfrage | B1 | опрос | aptauja |
| J794517 | konsumieren | B1 | потреблять • потребить | patērēt |
| J570258 | die Überweisung | B1 | денежный перевод | pārskaitījums |
| J176654 | die Fantasie | B1 | фантазия | fantāzija |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J435068 | die Strategie | B2 | стратегия | stratēģija |
| J312495 | der Tempel | B2 | храм | templis |
| J763577 | das Schicksal | B2 | судьба | liktenis |
| J331523 | sicherlich | B2 | наверняка | noteikti |
| J424704 | vergeben | B2 | прощать | piedot |
| J467345 | die Invasion | B2 | вторжение | iebrukums |
| J772426 | umbringen | B2 | убивать • убить | nogalināt |
| J954654 | der Geier | B2 | стервятник | grifs |
| J890352 | fernhalten | B2 | держать подальше | turēt pa gabalu |
| J111801 | die Story | B2 | история | stāsts |
| J647128 | vorerst | B2 | пока | pagaidām |
| J672848 | ausreden | B2 | договаривать • договорить | izrunāties |
| J170058 | das Autogramm | B2 | автограф | autogrāfs |
| J544294 | rammen | B2 | таранить • протаранить | ietriekties |
| J856932 | die Witwe | B2 | вдова | atraitne |
| J566304 | wiederhaben | B2 | получать обратно • получить обратно | dabūt atpakaļ |
| J233398 | untergehen | B2 | тонуть • утонуть | nogrimt |
| J181935 | homosexuell | B2 | гомосексуальный | homoseksuāls |
| J563625 | schnallen | B2 | просекать • просечь | saprast (sarunvalodā) |
| J604479 | einfangen | B2 | ловить • поймать | noķert |
| J606123 | der Terrorist | B2 | террорист | terorists |
| J477524 | runterkommen | B2 | спускаться • спуститься | nokāpt lejā |
| J965894 | bereithalten | B2 | держать наготове | turēt gatavībā |
| J819877 | letztendlich | B2 | в конечном счёте | galu galā |
| J617936 | der Astronaut | B2 | астронавт | astronauts |
| J860671 | der Abgeordneter | B2 | депутат | deputāts |
| J787276 | hurra | B2 | ура | urā |
| J365869 | irisch | B2 | ирландский | īru |
| J253947 | der Reiz | B2 | привлекательность | pievilcība |
| J959011 | der Amerikaner | B2 | американец | amerikānis |
| J294291 | katholisch | B2 | католический | katolisks |
| J418229 | auflegen | B2 | вешать трубку • повесить трубку | nolikt klausuli |
| J225985 | der Kurier | B2 | курьер | kurjers |
| J147607 | flippen | B2 | подбрасывать монету • подбросить монету | uzsist (monētu) |
| J304906 | bedauerlich | B2 | прискорбный | nožēlojams |
| J649792 | der Bursche | B2 | парень | puisis |
| J379320 | kooperieren | B2 | сотрудничать | sadarboties |
| J349386 | beeindrucken | B2 | впечатлять • впечатлить | atstāt iespaidu |
| J618870 | das Experiment | B2 | эксперимент | eksperiments |
| J245626 | genetisch | B2 | генетический | ģenētisks |
| J261128 | einjagen | B2 | нагонять • нагнать | iedvest (bailes) |
| J364787 | definieren | B2 | определять • определить | definēt |
| J163416 | neidisch | B2 | завистливый | skaudīgs |
| J376506 | die Munition | B2 | боеприпасы | munīcija |
| J701788 | der Revolver | B2 | револьвер | revolveris |
| J118692 | vorwerfen | B2 | упрекать • упрекнуть | pārmest |
| J116573 | die Suche | B2 | поиск | meklēšana |
| J829118 | klassisch | B2 | классический | klasisks |
| J782761 | die Episode | B2 | эпизод | sērija |
| J989934 | gigantisch | B2 | гигантский | gigantisks |
| J814316 | das Kompliment | B2 | комплимент | kompliments |
| J272036 | der Knabe | B2 | мальчик | zēns |
| J672093 | die Zelle | B2 | камера | kamera |
| J529100 | der Junior | B2 | младший | juniors |
| J190403 | die Pest | B2 | чума | mēris |
| J684896 | vornehm | B2 | благородный | cēls |
| J149990 | die Staffel | B2 | сезон | sezona (seriāla) |
| J545497 | der Sumpf | B2 | болото | purvs |
| J511749 | bewirken | B2 | вызывать • вызвать | panākt |
| J917431 | schiefgehen | B2 | не удаваться • не удаться | neizdoties |
| J191239 | der Riese | B2 | великан | milzis |
| J545238 | irgendjemand | B2 | кто-нибудь | kāds |
| J335404 | widerstehen | B2 | сопротивляться • устоять | pretoties |
| J264038 | der Transporter | B2 | фургон | furgons |
| J289812 | krass | B2 | жёсткий | krass |
| J167711 | evakuieren | B2 | эвакуировать | evakuēt |
| J959799 | krachen | B2 | грохотать • грохнуть | brīkšķēt |
| J214787 | verstorben | B2 | покойный | miris |
| J630072 | hierbleiben | B2 | оставаться здесь • остаться здесь • palikt šeit | palikt šeit |
| J235081 | der Alkoholiker | B2 | алкоголик | alkoholiķis |
| J191727 | ausliefern | B2 | выдавать • выдать | izdot |
| J200542 | vorbeikommen | B2 | заходить • зайти | iegriezties |
| J220934 | abgefahren | B2 | отпадный | traks (sarunvalodā) |
| J930851 | aufsuchen | B2 | посещать • посетить | apmeklēt |
| J937316 | die Wut | B2 | ярость | niknums |
| J183075 | herausfinden | B2 | выяснять • выяснить | noskaidrot |
| J888918 | die Website | B2 | сайт | tīmekļa vietne |
| J698114 | hinfahren | B2 | ехать туда • поехать туда | aizbraukt turp |
| J863979 | die Wurzel | B2 | раздобывать • раздобыть | sakne |
| J804468 | sacht | B2 | осторожно | viegli |
| J533482 | das Tausend | B2 | тысяча | tūkstotis |
| J456987 | zerbrechen | B2 | разбиваться • разбиться | saplīst |
| J874146 | pur | B2 | чистый | tīrs |
| J759151 | der Vetter | B2 | двоюродный брат | brālēns |
| J275985 | albern | B2 | глупый | muļķīgs |
| J513393 | die Heiligkeit | B2 | святость | svētums |
| J702206 | japanisch | B2 | японский | japāņu |
| J782692 | der Chauffeur | B2 | шофёр | šoferis |
| J595522 | scannen | B2 | сканировать • отсканировать | skenēt |
| J664758 | die Trompete | B2 | труба | trompete |
| J742328 | die Frequenz | B2 | частота | frekvence |
| J752760 | medizinisch | B2 | медицинский | medicīnisks |
| J814539 | die Option | B2 | вариант | iespēja |
| J415449 | die Formel | B2 | формула | formula |
| J344749 | der Schurke | B2 | злодей | nelietis |
| J821608 | der Look | B2 | образ | izskats |
| J440398 | das Ego | B2 | эго | ego |
| J258636 | aufdecken | B2 | раскрывать • раскрыть | atklāt |
| J763717 | aufwecken | B2 | будить • разбудить | pamodināt |
| J193881 | zehn | B2 | десять | desmit |
| J210127 | dahinter | B2 | за этим | aiz tā |
| J381318 | diesmal | B2 | на этот раз | šoreiz |
| J689332 | der Gouverneur | B2 | губернатор | gubernators |
| J978103 | der Samurai | B2 | самурай | samurajs |
| J132715 | angucken | B2 | разглядывать • разглядеть | apskatīt |
| J451567 | bewusstlos | B2 | без сознания | bezsamaņā |
| J959480 | aufsteigen | B2 | подниматься • подняться | pacelties |
| J401938 | wobei | B2 | при этом | pie kam |
| J224317 | zueinander | B2 | друг к другу | vienam pret otru |
| J516963 | die Ehrlichkeit | B2 | честность | godīgums |
| J218029 | mitfahren | B2 | ехать вместе • поехать вместе | braukt līdzi |
| J528931 | professionell | B2 | профессиональный | profesionāls |
| J357943 | kreischen | B2 | визжать • завизжать | spiegt |
| J387138 | das Quartier | B2 | житло | mītne |
| J392294 | der Dolch | B2 | кинжал | duncis |
| J443258 | das Tagebuch | B2 | дневник | dienasgrāmata |
| J993189 | der Priester | B2 | священник | priesteris |
| J875563 | ausnutzen | B2 | использовать | izmantot |
| J585231 | der/das Alien | B2 | инопланетянин | citplanētietis |
| J704090 | der Brite | B2 | британец | brits |
| J463234 | einzigartig | B2 | уникальный | unikāls |
| J208958 | flehen | B2 | умолять • взмолиться | lūgties |
| J350681 | irgendwer | B2 | хтось | kāds |
| J665404 | der Leutnant | B2 | лейтенант | leitnants |
| J236752 | provozieren | B2 | провоцировать • спровоцировать | provocēt |
| J725624 | die Predigt | B2 | проповедь | sprediķis |
| J441977 | die Zauberei | B2 | колдовство | burvestība |
| J593614 | der Italiener | B2 | італієць | itālis |
| J544380 | verhungern | B2 | умирать с голоду • умереть с голоду | nomirt badā |
| J264699 | der Ritter | B2 | рыцарь | bruņinieks |
| J774072 | der Zaun | B2 | забор | žogs |
| J259429 | sichergehen | B2 | убеждаться • убедиться | pārliecināties |
| J129995 | vorsprechen | B2 | проходить прослушивание • пройти прослушивание | noklausīties (aktierim) |
| J120758 | der/das Level | B2 | уровень | līmenis |
| J146008 | der Wal | B2 | кит | valis |
| J349531 | die Zivilisation | B2 | цивилизация | civilizācija |
| J388532 | der Check | B2 | проверка | pārbaude |
| J332699 | der Liebhaber | B2 | любовник | mīlētājs |
| J349467 | fies | B2 | подлый | nejauks |
| J617002 | heulen | B2 | реветь • зареветь | raudāt |
| J595629 | der Master | B2 | магистратура | maģistra grāds |
| J102948 | das Echo | B2 | эхо | atbalss |
| J402388 | schnappen | B2 | хватать • схватить | sagrābt |
| J361400 | der Graf | B2 | граф | grāfs |
| J690438 | der Feigling | B2 | трус | gļēvulis |
| J592953 | keinerlei | B2 | никакой | nekāds |
| J688451 | das Motel | B2 | мотель | motelis |
| J354619 | pinkeln | B2 | писать • пописать | čurāt |
| J479611 | der Generator | B2 | генератор | ģenerators |
| J537325 | der Schwachsinn | B2 | чушь | muļķības |
| J822668 | herrje | B2 | ой-ой | ak vai |
| J877288 | der Marsch | B2 | марш | maršs |
| J910739 | unsichtbar | B2 | невидимый | neredzams |
| J833065 | zart | B2 | нежный | maigs |
| J548705 | voreilig | B2 | поспешный | pārsteidzīgs |
| J374214 | der Baseball | B2 | бейсбол | beisbols |
| J767688 | vergeben | B2 | прощать • piedot | piedot |
| J536940 | reinlassen | B2 | впускать • впустить | ielaist |
| J734616 | die Bande | B2 | банда | banda |
| J327425 | der Tiger | B2 | тигр | tīģeris |
| J728581 | aufbewahren | B2 | хранить | glabāt |
| J849440 | wonach | B2 | о чём | pēc kā |
| J960678 | logisch | B2 | логичный | loģisks |
| J234902 | aufteilen | B2 | делить • разделить | sadalīt |
| J758952 | winzig | B2 | крошечный • sīks | sīks |
| J923161 | das Casino | B2 | казино | kazino |
| J857305 | der Sektor | B2 | сектор | sektors |
| J243433 | ihretwegen | B2 | из-за неё | viņas dēļ |
| J514221 | flirten | B2 | флиртовать | flirtēt |
| J594699 | der Sultan | B2 | султан | sultāns |
| J659490 | der Wahnsinn | B2 | безумие | neprāts |
| J782146 | involvieren | B2 | вовлекать • вовлечь | iesaistīt |
| J695415 | der Trank | B2 | зелье | dzēriens |
| J656327 | kichern | B2 | хихикать • хихикнуть | ķiķināt |
| J281793 | der Sensor | B2 | датчик | sensors |
| J468998 | der Senator | B2 | сенатор | senators |
| J162924 | das Segel | B2 | парус | bura |
| J734353 | der Euro | B2 | евро | eiro |
| J236071 | zurecht | B2 | справедливо | pareizi |
| J685660 | chinesisch | B2 | китайский | ķīniešu |
| J977861 | arabisch | B2 | арабский | arābu |
| J366015 | reinziehen | B2 | втягивать • втянуть | ievilkt |
| J555004 | zuliebe | B2 | ради | kāda labad |
| J250002 | der Knast | B2 | тюряга | cietums |
| J454271 | das Universum | B2 | вселенная | Visums |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J210801 | rausgehen | B2 | выходить • выйти | iziet ārā |
| J280248 | anheuern | B2 | нанимать • нанять | nolīgt |
| J890798 | magisch | B2 | волшебный | maģisks |
| J406276 | der Pfeil | B2 | стрела | bulta |
| J522495 | hingehen | B2 | идти туда • пойти туда | aiziet turp |
| J550849 | anfassen | B2 | датчик | pieskarties |
| J651394 | bestens | B2 | отлично | vislabāk |
| J994315 | die Chemikalie | B2 | химикат | ķīmiska viela |
| J467390 | durchgeknallt | B2 | чокнутый | sajucis |
| J929343 | der Anblick | B2 | вид | skats |
| J549243 | der Admiral | B2 | адмирал | admirālis |
| J818159 | infrage | B2 | под вопросом | apšaubāms |
| J869051 | zufolge | B2 | согласно | saskaņā ar |
| J456228 | der Thron | B2 | трон | tronis |
| J642933 | nee | B2 | не-а | nē |
| J280968 | der Klient | B2 | клиент | klients |
| J147187 | der Abdruck | B2 | отпечаток | nospiedums |
| J978803 | West | B2 | запад | rietumi |
| J291601 | auftauchen | B2 | появляться • появиться | parādīties |
| J842462 | der Komplize | B2 | сообщник | līdzdalībnieks |
| J533273 | der Clown | B2 | клоун | klauns |
| J839334 | das Profil | B2 | профиль | profils |
| J884542 | offensichtlich | B2 | очевидно | acīmredzami |
| J332050 | worauf | B2 | на что • uz ko | uz ko |
| J468671 | der Knall | B2 | хлопок | blīkšķis |
| J300540 | englisch | B2 | английский | angļu |
| J994729 | beeindruckend | B2 | впечатляющий | iespaidīgs |
| J624744 | charmant | B2 | очаровательный | burvīgs |
| J140151 | verziehen | B2 | кривить • скривить | saviebt (seju) |
| J257853 | hoffnungslos | B2 | безнадёжный | bezcerīgs |
| J757653 | der Albtraum | B2 | кошмар | murgs |
| J229322 | anstatt | B2 | вместо | tā vietā |
| J764791 | ruinieren | B2 | разорять • разорить | sabojāt |
| J612905 | der Informant | B2 | осведомитель | informators |
| J990151 | quasi | B2 | как бы | tā teikt |
| J772014 | die Zigarre | B2 | сигара | cigārs |
| J193366 | der Orden | B2 | орден | ordenis |
| J629265 | hochgehen | B2 | взрываться • взорваться | uzsprāgt |
| J319579 | das Schwert | B2 | меч | zobens |
| J173880 | der Kommunist | B2 | коммунист | komunists |
| J818745 | der Therapeut | B2 | терапевт | terapeits |
| J145508 | anschreien | B2 | кричать на • накричать на | uzkliegt |
| J917983 | der Zivilist | B2 | гражданский | civiliedzīvotājs |
| J876006 | wollen | B2 | хотеть | gribēt |
| J233095 | armselig | B2 | жалкий | nožēlojams |
| J236772 | ausflippen | B2 | беситься • взбеситься | zaudēt savaldību |
| J719618 | spirituell | B2 | духовный | garīgs |
| J183734 | die Villa | B2 | вилла | villa |
| J505339 | verloren | B2 | потерянный | pazudis |
| J596438 | elektronisch | B2 | электронный | elektronisks |
| J881291 | die Sicht | B2 | видимость | redzamība |
| J542677 | der Transporter | B2 | действовать • подействовать | furgons |
| J867341 | eklig | B2 | противный • pretīgs | pretīgs |
| J936641 | die Substanz | B2 | вещество | viela |
| J854506 | piepen | B2 | пищать • пискнуть | pīkstēt |
| J307520 | eingreifen | B2 | вмешиваться • вмешаться | iejaukties |
| J645076 | die Perle | B2 | жемчужина | pērle |
| J465376 | abwischen | B2 | вытирать • вытереть | noslaucīt |
| J916133 | davonlaufen | B2 | убегать • убежать | aizbēgt |
| J803550 | elektronisch | B2 | визжать • завизжать | elektronisks |
| J931349 | stellvertretend | B2 | заместитель | vietnieka |
| J620486 | hegen | B2 | питать | lolot |
| J320200 | abschneiden | B2 | отрезать | nogriezt |
| J100475 | das Zeug | B2 | вещи | lietas |
| J875496 | spendieren | B2 | угощать • угостить | izmaksāt |
| J607584 | der/das Kilo | B2 | килограмм | kilograms |
| J393262 | weggehen | B2 | уходить • уйти | aiziet |
| J312653 | das Dinner | B2 | ужин | vakariņas |
| J160465 | der Fang | B2 | улов | loms |
| J633242 | misstrauisch | B2 | недоверчивый | neuzticīgs |
| J684649 | der Ausbruch | B2 | побег | izlaušanās |
| J869061 | beschneiden | B2 | обрезать | apgriezt |
| J669931 | das Outfit | B2 | наряд | tērps |
| J461776 | wegwerfen | B2 | выбрасывать • выбросить | izmest |
| J833592 | der Assistent | B2 | ассистент | asistents |
| J713104 | womit | B2 | чем | ar ko |
| J250016 | der Hit | B2 | хит | hits |
| J665242 | fesseln | B2 | связывать • связать | sasiet |
| J426110 | der Stopp | B2 | стоп | stop |
| J572737 | zuschlagen | B2 | ударять • ударить | iesist |
| J328578 | anvertrauen | B2 | доверять • доверить | uzticēt |
| J346203 | der Karton | B2 | обманывать • обмануть | kartona kaste |
| J100609 | die Schublade | B2 | ящик | atvilktne |
| J836568 | die Dimension | B2 | измерение | dimensija |
| J772660 | der Schwachkopf | B2 | болван | muļķis |
| J382290 | beichten | B2 | исповедоваться • исповедаться | izsūdzēt grēkus |
| J671262 | unfassbar | B2 | невероятный | neaptverams |
| J876203 | der Franzose | B2 | француз • francūzis | francūzis |
| J478171 | das Archiv | B2 | архив | arhīvs |
| J335991 | das Privileg | B2 | привилегия | privilēģija |
| J536259 | dastehen | B2 | стоять там | stāvēt |
| J726306 | die Funktion | B2 | функция | funkcija |
| J581955 | ansonsten | B2 | в остальном | citādi |
| J984512 | zusammenarbeiten | B2 | сотрудничать | sadarboties |
| J227315 | widerfahren | B2 | случаться • случиться | notikt (ar kādu) |
| J478326 | der Cowboy | B2 | ковбой | kovbojs |
| J557640 | aufgrund | B2 | из-за | sakarā ar |
| J563612 | der Abschaum | B2 | отбросы | padibenes |
| J525261 | christlich | B2 | христианский | kristīgs |
| J955687 | die Division | B2 | дивизия | divīzija |
| J908990 | die Parade | B2 | парад | parāde |
| J757364 | schwedisch | B2 | шведский | zviedru |
| J135493 | psychologisch | B2 | психологический | psiholoģisks |
| J733809 | durchziehen | B2 | доводить до конца • довести до конца | novest līdz galam |
| J840306 | die Halluzination | B2 | галлюцинация | halucinācija |
| J585228 | der Kommissar | B2 | комиссар | komisārs |
| J410529 | biologisch | B2 | биологический | bioloģisks |
| J486709 | der Bischof | B2 | епископ | bīskaps |
| J311377 | der Wurm | B2 | червь | tārps |
| J702565 | die Melodie | B2 | мелодия | melodija |
| J959311 | ohnehin | B2 | и так | tā kā tā |
| J924660 | exzellent | B2 | превосходный | izcils |
| J163322 | eigenartig | B2 | своеобразный | savāds |
| J127289 | auffangen | B2 | ловить • поймать | noķert |
| J939369 | der Krach | B2 | шум | troksnis |
| J818975 | der Trip | B2 | поездка | brauciens |
| J433277 | sexuell | B2 | сексуальный | seksuāls |
| J435160 | der Anfall | B2 | образ | lēkme |
| J556438 | die Legende | B2 | легенда | leģenda |
| J876457 | heutzutage | B2 | в наши дни | mūsdienās |
| J302785 | der Freak | B2 | чудак | dīvainis |
| J786506 | der Coach | B2 | треньор | treneris |
| J952988 | weswegen | B2 | почему | kāpēc |
| J380844 | leidenschaftlich | B2 | страстный | kaislīgs |
| J935765 | wiedererkennen | B2 | узнавать • узнать | atpazīt |
| J189294 | wiedergutmachen | B2 | исправлять • исправить | izlabot |
| J467537 | wimmern | B2 | хныкать | vaidēt |
| J166897 | lutschen | B2 | сосать | sūkāt |
| J738382 | klauen | B2 | красть • украсть | zagt |
| J269189 | der Kaiser | B2 | император | ķeizars |
| J560440 | soweit | B2 | насколько | ciktāl |
| J998418 | antun | B2 | причинять • причинить | nodarīt |
| J124210 | enorm | B2 | огромный | milzīgs |
| J820295 | der Diamant | B2 | бриллиант | dimants |
| J615867 | der Besitz | B2 | владение | īpašums |
| J103714 | identisch | B2 | идентичный | identisks |
| J130764 | ermorden | B2 | убивать • убить | noslepkavot |
| J458480 | erstmal | B2 | сначала | vispirms |
| J924122 | definitiv | B2 | определённо | noteikti |
| J853170 | anstarren | B2 | уставляться • уставиться | blenzt |
| J206542 | die Story | B2 | функция | stāsts |
| J820782 | der Drink | B2 | напиток | dzēriens |
| J436280 | hinrichten | B2 | казнить | sodīt ar nāvi |
| J448770 | der/das Safe | B2 | сейф | seifs |
| J890800 | das Exemplar | B2 | экземпляр | eksemplārs |
| J184999 | das Angesicht | B2 | лик | seja |
| J365289 | aua | B2 | ой | ai |
| J167998 | die Konzentration | B2 | концентрация | koncentrēšanās |
| J610039 | das Pony | B2 | пони | ponijs |
| J351404 | verschaffen | B2 | доставать • достать | sagādāt |
| J581377 | die Meile | B2 | миля | jūdze |
| J871553 | der Engel | B2 | ангел | eņģelis |
| J899861 | zerrissen | B2 | разорванный | saplēsts |
| J496306 | der Prinz | B2 | принц | princis |
| J166975 | antik | B2 | античный | antīks |
| J814090 | ausleihen | B2 | брать взаймы • взять взаймы | aizņemties |
| J184641 | das Nickerchen | B2 | дремота | snauda |
| J336823 | die Kompanie | B2 | рота | rota |
| J925279 | der Krieger | B2 | воин | karotājs |
| J896242 | einbauen | B2 | встраивать • встроить | iebūvēt |
| J851805 | schnattern | B2 | болтать | pļāpāt |
| J535492 | der Ranger | B2 | лесничий | mežsargs |
| J632179 | die Enge | B2 | теснота | šaurība |
| J162650 | ticken | B2 | тикать | tikšķēt |
| J914373 | die Wende | B2 | поворот | pagrieziens |
| J185228 | der Segen | B2 | благословение | svētība |
| J579259 | der Donut | B2 | пончик | virtulis |
| J498788 | derzeit | B2 | в настоящее время | pašlaik |
| J694414 | kontaktieren | B2 | связываться • связаться | sazināties |
| J461981 | wegtreten | B2 | расходиться • разойтись | atkāpties |
| J745882 | der Jet | B2 | реактивный самолёт | reaktīvā lidmašīna |
| J781637 | die Patrouille | B2 | патруль | patruļa |
| J250117 | herbringen | B2 | приносить сюда • принести сюда | atnest šurp |
| J941318 | sicherstellen | B2 | обеспечивать • обеспечить | nodrošināt |
| J268910 | die Drohne | B2 | дрон | drons |
| J900241 | erschaffen | B2 | создавать | radīt |
| J307930 | igitt | B2 | фу | fui |
| J706867 | der Premierminister | B2 | премьер-министр | premjerministrs |
| J823891 | das Medium | B2 | медиум | medijs |
| J212909 | der Bursche | B2 | и так | puisis |
| J350058 | das Finale | B2 | финал | fināls |
| J297051 | herumlaufen | B2 | ходить вокруг | staigāt apkārt |
| J205247 | der Pool | B2 | бассейн | baseins |
| J920531 | segnen | B2 | благословлять • благословить | svētīt |
| J296747 | davonkommen | B2 | отделываться • отделаться | izsprukt |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J740227 | hiermit | B2 | настоящим | ar šo |
| J729604 | ausstehen | B2 | терпеть | ciest |
| J719697 | worauf | B2 | на что | uz ko |
| J437495 | hierhin | B2 | сюда | šurp |
| J604890 | woran | B2 | о чём | pie kā |
| J725384 | der/das Dschungel | B2 | джунгли | džungļi |
| J673779 | der Pudel | B2 | пудель | pūdelis |
| J965561 | weltweit | B2 | во всём мире | pasaulē |
| J303585 | verbannen | B2 | изгонять • изгнать | izraidīt |
| J630974 | hierbleiben | B2 | оставаться здесь • остаться здесь | palikt šeit |
| J895737 | das Motto | B2 | девиз | devīze |
| J346699 | reichlich | B2 | обильный | bagātīgs |
| J581703 | heutzutage | B2 | нині | mūsdienās |
| J162527 | ausrasten | B2 | выходить из себя • выйти из себя | zaudēt savaldību |
| J100592 | die Emotion | B2 | эмоция | emocija |
| J411926 | die Auszeit | B2 | перерыв | pārtraukums |
| J216420 | das Wrack | B2 | обломки | vraks |
| J940766 | ahnen | B2 | предчувствовать | nojaust |
| J681755 | lesbisch | B2 | лесбийский | lesbisks |
| J504303 | der Teufel | B2 | чёрт | velns |
| J250254 | bewaffnen | B2 | вооружать • вооружить | apbruņot |
| J983407 | der Jude | B2 | еврей | ebrejs |
| J460970 | der/das Tattoo | B2 | татуировка | tetovējums |
| J205626 | woanders | B2 | в другом месте | kaut kur citur |
| J706920 | spanisch | B2 | испанский | spāņu |
| J820478 | rummachen | B2 | обжиматься | skūpstīties |
| J154171 | woraus | B2 | из чего | no kā |
| J800710 | liebevoll | B2 | любящий | mīlošs |
| J735612 | ausfindig | B2 | разыскать | atrodams (ausfindig machen) |
| J327560 | wissenschaftlich | B2 | научный | zinātnisks |
| J425438 | die Kommode | B2 | комод | kumode |
| J574362 | die Einsamkeit | B2 | одиночество | vientulība |
| J609891 | absehen | B2 | предвидеть | paredzēt |
| J414976 | der Football | B2 | американский футбол | amerikāņu futbols |
| J789804 | aktivieren | B2 | активировать | aktivizēt |
| J566136 | die Unschuld | B2 | невинность | nevainība |
| J757100 | die Pasta | B2 | паста | pasta (makaroni) |
| J573151 | der Deal | B2 | сделка | darījums |
| J546122 | die Heirat | B2 | женитьба | laulības |
| J489460 | der Charme | B2 | обаяние | šarms |
| J478453 | der Karton | B2 | картонная коробка | kartona kaste |
| J746261 | wovor | B2 | чего | no kā |
| J504586 | die Depression | B2 | депрессия | depresija |
| J199097 | verdecken | B2 | закрывать • закрыть | aizsegt |
| J760342 | schubsen | B2 | толкать • толкнуть | pagrūst |
| J997981 | engagieren | B2 | нанимать • нанять | angažēt |
| J387684 | der General | B2 | генерал | ģenerālis |
| J543077 | das Turnier | B2 | турнир | turnīrs |
| J595143 | quitt | B2 | квиты | kvit |
| J148251 | die Wurzel | B2 | корень | sakne |
| J177102 | der Helikopter | B2 | вертолёт | helikopters |
| J604059 | doof | B2 | тупой | stulbs |
| J532946 | aufbauen | B2 | строить • построить | uzbūvēt |
| J966764 | benommen | B2 | оглушённый | apdullis |
| J134890 | kommunizieren | B2 | общаться | sazināties |
| J549623 | der Schuft | B2 | негодяй | nelietis |
| J691375 | die Schenke | B2 | трактир | krogs |
| J503254 | vereinen | B2 | объединять • объединить | apvienot |
| J278071 | der Zwerg | B2 | гном | rūķis |
| J278683 | klappern | B2 | греметь • klabēt | klabēt |
| J516576 | entschieden | B2 | решительный | apņēmīgs |
| J667389 | erstklassig | B2 | первоклассный | pirmklasīgs |
| J199368 | loslegen | B2 | приступать • приступить | ķerties klāt |
| J928692 | rauslassen | B2 | выпускать • выпустить | izlaist ārā |
| J640419 | dreckig | B2 | грязный | netīrs |
| J426424 | das Anzeichen | B2 | признак | pazīme |
| J710044 | aufbringen | B2 | раздобывать • раздобыть | sagādāt |
| J998029 | nirgendwohin | B2 | никуда | nekur |
| J866770 | weiterhin | B2 | по-прежнему | arī turpmāk |
| J276460 | entgehen | B2 | ускользать • ускользнуть | izvairīties |
| J559362 | die Bestie | B2 | зверь | zvērs |
| J608842 | drauf | B2 | сверху | virsū |
| J822660 | der Zauberer | B2 | волшебник | burvis |
| J238308 | die Liga | B2 | лига | līga |
| J156961 | verleihen | B2 | одалживать • одолжить | aizdot |
| J616647 | besorgt | B2 | обеспокоенный | norūpējies |
| J194973 | der Mandant | B2 | клиент | klients (advokāta) |
| J148282 | die Karre | B2 | колымага | vecs auto |
| J257316 | der Zauberer | B2 | стратегия | burvis |
| J169995 | der Jeep | B2 | джип | džips |
| J246068 | vorgehen | B2 | действовать • подействовать | rīkoties |
| J380437 | die Mama | B2 | мама | mamma |
| J680688 | selbe | B2 | тот же | tas pats |
| J141463 | das Motiv | B2 | мотив | motīvs |
| J386333 | der Anhang | B2 | приложение | pielikums |
| J664937 | verflucht | B2 | проклятый | nolādēts |
| J968700 | eklig | B2 | противный | pretīgs |
| J775754 | registrieren | B2 | регистрировать • зарегистрировать | reģistrēt |
| J605466 | das Komitee | B2 | комитет | komiteja |
| J930702 | die Uhrzeit | B2 | время | pulksteņa laiks |
| J653669 | das Gebiss | B2 | зубы | zobi |
| J695965 | heimkommen | B2 | приходить домой • прийти домой | pārnākt mājās |
| J743407 | die Prinzessin | B2 | принцесса | princese |
| J692886 | erneut | B2 | снова | atkal |
| J361771 | durchdrehen | B2 | сходить с ума • сойти с ума | zaudēt savaldību |
| J669169 | schwindlig | B2 | головокружительный | reibonīgs |
| J931169 | das Geschrei | B2 | крик | kliegšana |
| J946759 | pennen | B2 | дрыхнуть | gulēt (sarunvalodā) |
| J165674 | reinkommen | B2 | входить • войти | ienākt |
| J714478 | der Baron | B2 | барон | barons |
| J331065 | nachkommen | B2 | приходить позже • прийти позже | nākt pakaļ |
| J370544 | irgendetwas | B2 | что-нибудь | kaut kas |
| J910865 | mitbekommen | B2 | замечать • заметить | uztvert |
| J841601 | vermasseln | B2 | портить • испортить | sabojāt |
| J535112 | die Statue | B2 | статуя | statuja |
| J155009 | der Coach | B2 | тренер | treneris |
| J735361 | der Angreifer | B2 | нападающий | uzbrucējs |
| J688220 | aufwachsen | B2 | вырастать • вырасти | uzaugt |
| J494268 | britisch | B2 | британский | britu |
| J831419 | hinlegen | B2 | класть • положить | nolikt |
| J147012 | der Kater | B2 | кот | runcis |
| J200034 | das Pfund | B2 | фунт | mārciņa |
| J570593 | die Fee | B2 | фея | feja |
| J776068 | entspannen | B2 | расслабляться • расслабиться | atslābināties |
| J713732 | antreten | B2 | вступать • вступить | stāties (amatā) |
| J142114 | die Mission | B2 | миссия | misija |
| J535250 | rausholen | B2 | вытаскивать • вытащить | izvilkt ārā |
| J892881 | der Standort | B2 | местоположение | atrašanās vieta |
| J825812 | der/das Radar | B2 | радар | radars |
| J212028 | wegschicken | B2 | отсылать • отослать | aizsūtīt prom |
| J252406 | die Vision | B2 | видение | vīzija |
| J713410 | andermal | B2 | в другой раз | citreiz |
| J578831 | der Champion | B2 | чемпион | čempions |
| J149234 | der Zauber | B2 | волшебство | burvība |
| J422824 | hinbringen | B2 | относить • отнести | aiznest |
| J761898 | abhauen | B2 | смываться • смыться | aizlaisties |
| J521703 | die Klippe | B2 | скала | klints |
| J981659 | die Korrektur | B2 | исправление | labojums |
| J493993 | auffinden | B2 | находить • найти | atrast |
| J186066 | naiv | B2 | наивный | naivs |
| J957191 | der Herrgott | B2 | Господь Бог | Dievs Kungs |
| J951084 | der Whisky | B2 | виски | viskijs |
| J682429 | die Reichweite | B2 | дальность | sniedzamība |
| J762143 | betreten | B2 | входить в | ieiet |
| J687784 | sehnen | B2 | тосковать | ilgoties |
| J906826 | der Herzinfarkt | B2 | інфаркт | infarkts |
| J118357 | hierbei | B2 | при этом | pie tam |
| J860343 | die Ausschau | B2 | высматривание | raudzīšanās |
| J724421 | der Papa | B2 | папа | tētis |
| J840843 | hiervon | B2 | из этого | no šī |
| J722506 | der Herzinfarkt | B2 | инфаркт | infarkts |
| J977986 | simpel | B2 | простой | vienkāršs |
| J586647 | immerhin | B2 | всё-таки | tomēr |
| J730164 | der Flecken | B2 | пятно | traips |
| J794454 | ausrauben | B2 | грабить • ограбить | aplaupīt |
| J101978 | offenbaren | B2 | открывать • открыть | atklāt |
| J776780 | verschonen | B2 | щадить • пощадить | saudzēt |
| J505085 | der Status | B2 | статус | statuss |
| J926746 | der Japaner | B2 | дуть | japānis |
| J974681 | einmalig | B2 | однократный | vienreizējs |
| J971170 | ergehen | B2 | приходиться | klāties |
| J836356 | die Allianz | B2 | альянс | alianse |
| J923277 | der Boss | B2 | босс | boss |
| J731510 | die Suite | B2 | апартамент | luksusnumurs |
| J454312 | die Kombination | B2 | сочетание | kombinācija |
| J536098 | ducken | B2 | пригибаться • пригнуться | pieliekties |
| J139216 | mexikanisch | B2 | мексиканский | meksikāņu |
| J871573 | der Applaus | B2 | аплодисменты | aplausi |
| J189874 | der Gewinner | B2 | победитель | uzvarētājs |
| J216353 | der Bandit | B2 | бандит | bandīts |
| J596769 | der Spinner | B2 | псих | trakulis |
| J820499 | besagen | B2 | означать | nozīmēt |
| J847900 | pervers | B2 | извращённый | perverss |
| J895971 | zusammenhalten | B2 | держаться вместе | turēties kopā |
| J779162 | verwunden | B2 | ранить | ievainot |
| J831168 | ansetzen | B2 | назначать • назначить | noteikt (laiku) |
| J731950 | das Attentat | B2 | покушение | atentāts |
| J398991 | der Herrscher | B2 | правитель | valdnieks |
| J123590 | wozu | B2 | зачем | kam |
| J706418 | der Henker | B2 | палач | bende |
| J893334 | das Visier | B2 | прицел | tēmeklis |
| J918771 | massiv | B2 | массивный | masīvs |
| J471671 | programmieren | B2 | программировать • запрограммировать | programmēt |
| J944773 | zueinander | B2 | уставляться • уставиться | vienam pret otru |
| J892685 | weitermachen | B2 | продолжать • продолжить | turpināt |
| J907229 | verdorben | B2 | испорченный | sabojāts |
| J580316 | der Altar | B2 | алтарь | altāris |
| J311063 | schmuggeln | B2 | провозить контрабандой • провезти контрабандой | kontrabandēt |
| J838802 | auftreiben | B2 | раздобывать • раздобыть | sadabūt |
| J268976 | profitieren | B2 | извлекать выгоду | gūt labumu |
| J975380 | loswerden | B2 | избавляться • избавиться | tikt vaļā |
| J188755 | hinkriegen | B2 | справляться • справиться | padarīt |
| J941030 | obdachlos | B2 | бездомный | bezpajumtnieks |
| J518428 | der Chinese | B2 | китаец | ķīnietis |
| J777589 | der Cent | B2 | цент | cents |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J901948 | die Ranch | B2 | ранчо | rančo |
| J224517 | die Nachbarschaft | B2 | соседство | apkaime |
| J211516 | die Flagge | B2 | флаг | karogs |
| J498898 | wovon | B2 | от чего | no kā |
| J423063 | die Lektion | B2 | урок | mācība |
| J275044 | klappern | B2 | греметь | klabēt |
| J559527 | der Produzent | B2 | продюсер | producents |
| J245005 | apropos | B2 | до речі | starp citu |
| J210912 | verfluchen | B2 | проклинать • проклясть | nolādēt |
| J417129 | hierherkommen | B2 | приходить сюда • прийти сюда | atnākt šurp |
| J995880 | das Timing | B2 | выбор времени | laika izvēle |
| J220900 | die Zeremonie | B2 | церемония | ceremonija |
| J507475 | physisch | B2 | физический | fizisks |
| J675249 | der Impuls | B2 | импульс | impulss |
| J819632 | hinweg | B2 | через | pāri |
| J148352 | infizieren | B2 | заражать • заразить | inficēt |
| J126322 | der Spion | B2 | шпион | spiegs |
| J281882 | die Sirene | B2 | сирена | sirēna |
| J875251 | der Roboter | B2 | робот | robots |
| J132202 | fertigmachen | B2 | доделывать • доделать | pabeigt |
| J736244 | der Flieger | B2 | самолёт | lidmašīna |
| J559300 | jedermann | B2 | каждый | ikviens |
| J657167 | rumlaufen | B2 | шататься | staigāt apkārt |
| J697952 | nervig | B2 | раздражающий | kaitinošs |
| J259795 | betteln | B2 | попрошайничать | ubagot |
| J512692 | die Wanze | B2 | клоп | blakts |
| J332250 | benennen | B2 | называть • назвать | nosaukt |
| J886042 | apropos | B2 | кстати | starp citu |
| J287007 | erstatten | B2 | возмещать • возместить | atlīdzināt |
| J752714 | weglaufen | B2 | убегать • убежать | aizbēgt |
| J447811 | der Farmer | B2 | фермер | fermeris |
| J836462 | die Autopsie | B2 | вскрытие | autopsija |
| J676048 | die Suite | B2 | люкс | luksusnumurs |
| J284417 | plagen | B2 | мучить • замучить | mocīt |
| J861540 | wegnehmen | B2 | отнимать • отнять | atņemt |
| J569498 | der Gestank | B2 | вонь | smirdoņa |
| J224372 | der Donut | B2 | поничка | virtulis |
| J198145 | ausrechnen | B2 | вычислять • вычислить | aprēķināt |
| J599652 | das Budget | B2 | бюджет | budžets |
| J548056 | aushalten | B2 | выдерживать • выдержать | izturēt |
| J744119 | talentiert | B2 | талантливый | talantīgs |
| J126871 | ausbrechen | B2 | сбегать • сбежать | izbēgt |
| J968585 | die Medaille | B2 | медаль | medaļa |
| J856836 | hopp | B2 | оп | hop |
| J197580 | die Ressource | B2 | ресурс | resurss |
| J790114 | der Zwang | B2 | принуждение | piespiešana |
| J598824 | das Kokain | B2 | кокаин | kokaīns |
| J624426 | festnehmen | B2 | задерживать • задержать | aizturēt |
| J742521 | der Zentimeter | B2 | сантиметр | centimetrs |
| J835224 | durchstehen | B2 | выдерживать • выдержать | izturēt |
| J729384 | die Dankbarkeit | B2 | благодарность | pateicība |
| J114994 | vergraben | B2 | закапывать • закопать | aprakt |
| J367283 | staatlich | B2 | государственный | valsts |
| J830970 | geheimnisvoll | B2 | таинственный | noslēpumains |
| J446304 | die Mutti | B2 | мамочка | mammīte |
| J836702 | der/das Shuttle | B2 | шаттл | maršruta transports |
| J982771 | weitergeben | B2 | передавать • передать | nodot tālāk |
| J455446 | der Kram | B2 | барахло | krāmi |
| J874505 | komplex | B2 | сложный | komplekss |
| J466815 | primitiv | B2 | примитивный | primitīvs |
| J252552 | die Kreatur | B2 | существо | radījums |
| J762407 | durchsuchen | B2 | обыскивать • обыскать | pārmeklēt |
| J566017 | der Butler | B2 | дворецкий | sulainis |
| J902052 | das Biest | B2 | тварь | zvērs |
| J431437 | riskant | B2 | рискованный | riskants |
| J513784 | auslassen | B2 | пропускать • пропустить | izlaist |
| J498053 | hinkommen | B2 | добираться • добраться | nokļūt |
| J632701 | dran | B2 | при деле | klāt |
| J914611 | rauskommen | B2 | выходить • выйти | iznākt ārā |
| J659862 | wehren | B2 | защищаться • защититься | aizstāvēties |
| J636999 | die Mafia | B2 | мафия | mafija |
| J526981 | die Crew | B2 | экипаж | apkalpe |
| J713154 | der Raub | B2 | грабёж | laupīšana |
| J999793 | verfehlen | B2 | промахиваться • промахнуться | netrāpīt |
| J148908 | entfernt | B2 | отдалённый | attāls |
| J126848 | stattdessen | B2 | вместо этого | tā vietā |
| J354271 | der Psychopath | B2 | психопат | psihopāts |
| J421868 | italienisch | B2 | итальянский | itāļu |
| J130150 | aufsetzen | B2 | надевать • надеть | uzlikt |
| J248687 | das Anwesen | B2 | усадьба | muiža |
| J670998 | vorgeben | B2 | притворяться • притвориться | izlikties |
| J588423 | die Ewigkeit | B2 | вечность | mūžība |
| J228027 | das Halloween | B2 | Хэллоуин | Helovīns |
| J509988 | der Verlass | B2 | надёжность | paļaušanās |
| J190147 | der Pirat | B2 | пират | pirāts |
| J648932 | das Set | B2 | набор | komplekts |
| J450359 | reingehen | B2 | заходить • зайти | ieiet iekšā |
| J997141 | der Highway | B2 | шоссе | šoseja |
| J652301 | hinterlassen | B2 | оставлять • оставить | atstāt |
| J770221 | der Inspektor | B2 | инспектор | inspektors |
| J206744 | winzig | B2 | крошечный | sīks |
| J595349 | vorbeischauen | B2 | заглядывать • заглянуть | ienākt ciemos |
| J351988 | das Monster | B2 | монстр | briesmonis |
| J256993 | drunter | B2 | под этим | apakšā |
| J539129 | der Kommandant | B2 | командир | komandieris |
| J701495 | das Meeting | B2 | встреча | sanāksme |
| J304940 | quietschen | B2 | скрипеть • скрипнуть | čīkstēt |
| J198906 | ablaufen | B2 | проходить • пройти | noritēt |
| J418043 | der Psychiater | B2 | психиатр | psihiatrs |
| J694274 | beeindruckt | B2 | впечатлённый | iespaidots |
| J995608 | wundervoll | B2 | чудесный | brīnišķīgs |
| J608832 | der Anfall | B2 | приступ | lēkme |
| J332031 | runter | B2 | вниз | lejā |
| J382248 | beinhalten | B2 | содержать | ietvert |
| J377981 | kassieren | B2 | получать деньги • получить деньги | iekasēt |
| J452162 | ungern | B2 | неохотно | negribīgi |
| J294719 | anfassen | B2 | трогать • тронуть | pieskarties |
| J494121 | der Tower | B2 | диспетчерская вышка | vadības tornis |
| J507119 | die Wut | B2 | лють | niknums |
| J396923 | die Veranda | B2 | веранда | veranda |
| J208619 | vormachen | B2 | показывать • показать | parādīt priekšā |
| J710554 | der Teenager | B2 | подросток | pusaudzis |
| J989357 | stundenlang | B2 | часами | stundām ilgi |
| J139826 | der Prophet | B2 | пророк | pravietis |
| J180820 | die Galaxie | B2 | галактика | galaktika |
| J537516 | der Scherz | B2 | шутка | joks |
| J906671 | bunkern | B2 | припрятывать • припрятать | uzkrāt |
| J960335 | klammern | B2 | цепляться • вцепиться | pieķerties |
| J828337 | weitergehen | B2 | идти дальше • пойти дальше | iet tālāk |
| J210569 | wiehern | B2 | ржать • заржать | zviegt |
| J421292 | eiskalt | B2 | ледяной | ledusauksts |
| J710322 | anfahren | B2 | сбивать • сбить | uzbraukt |
| J955819 | amerikanisch | B2 | американский | amerikāņu |
| J239494 | der Hintern | B2 | задница | dibens |
| J790129 | das Quartier | B2 | жильё | mītne |
| J711235 | adoptieren | B2 | усыновлять • усыновить | adoptēt |
| J551312 | ausprobieren | B2 | пробовать • попробовать | izmēģināt |
| J819704 | weiterleben | B2 | жить дальше | dzīvot tālāk |
| J943421 | bemerkenswert | B2 | примечательный | ievērojams |
| J556329 | der Wolf | B2 | волк | vilks |
| J200399 | der Bock | B2 | козёл | āzis |
| J942464 | der Nachtisch | B2 | десерт | deserts |
| J150067 | russisch | B2 | русский | krievu |
| J771357 | unterliegen | B2 | проигрывать • проиграть | zaudēt |
| J829867 | reingehen | B2 | шпион | ieiet iekšā |
| J908600 | der Fluch | B2 | проклятие | lāsts |
| J672673 | das Klo | B2 | туалет | tualete |
| J986898 | das Argument | B2 | аргумент | arguments |
| J793466 | die Info | B2 | информация | informācija |
| J560389 | bluffen | B2 | блефовать | blefot |
| J822308 | die Phase | B2 | фаза | fāze |
| J643225 | der Zugriff | B2 | доступ | piekļuve |
| J587608 | der Yankee | B2 | янки | jenkijs |
| J349109 | moralisch | B2 | моральный | morāls |
| J708891 | hilfreich | B2 | полезный | noderīgs |
| J366024 | nochmal | B2 | ещё раз | vēlreiz |
| J848098 | reinlegen | B2 | обманывать • обмануть | piemānīt |
| J331669 | die Logik | B2 | логика | loģika |
| J403286 | entspannen | B2 | проклинать • проклясть | atslābināties |
| J781889 | rammen | B2 | таранить • протаранить • ietriekties | ietriekties |
| J980321 | die Version | B2 | версия | versija |
| J916550 | klarmachen | B2 | разъяснять • разъяснить | izskaidrot |
| J142468 | der Franzose | B2 | француз | francūzis |
| J654318 | der Teddy | B2 | плюшевый мишка | rotaļu lācītis |
| J157000 | lausig | B2 | паршивый | nožēlojams |
| J961367 | griechisch | B2 | греческий | grieķu |
| J554503 | aufbringen | B2 | выходить • выйти | sagādāt |
| J162630 | irgend | B2 | какой-нибудь | kaut |
| J727538 | ernennen | B2 | назначать • назначить | iecelt |
| J100309 | der Diener | B2 | слуга | kalps |
| J570851 | die Geisel | B2 | заложник | ķīlnieks |
| J678263 | tragisch | B2 | трагический | traģisks |
| J813497 | beim | B2 | у | pie (bei + dem) |
| J703471 | wiederkommen | B2 | возвращаться • вернуться | atnākt atpakaļ |
| J554919 | futtern | B2 | уплетать | ēst (sarunvalodā) |
| J973062 | erstellen | B2 | составлять • составить | izveidot |
| J640460 | umlegen | B2 | перекладывать • переложить | nolikt (citādi) |
| J426612 | die Korrektur | B2 | исправление • labojums | labojums |
| J293646 | mitspielen | B2 | подыгрывать • подыграть | spēlēt līdzi |
| J239223 | basieren | B2 | основываться | balstīties |
| J628752 | der Kumpel | B2 | приятель | draugs |
| J596821 | der Abzug | B2 | вычет | atvilkšana |
| J100368 | psychisch | B2 | психический | psihisks |
| J147842 | auffliegen | B2 | раскрываться • раскрыться | tikt atklātam |
| J500866 | zukommen | B2 | подходить • подойти | tuvoties |
| J149855 | zusammenbrechen | B2 | рушиться • рухнуть | sabrukt |
| J974831 | die Wirklichkeit | B2 | действительность | īstenība |
| J307108 | einbringen | B2 | приносить • принести | ienest |
| J705079 | recherchieren | B2 | противный | pētīt |
| J502565 | der Kardinal | B2 | кардинал | kardināls |
| J330346 | die Perspektive | B2 | перспектива | perspektīva |
| J750369 | das Dynamit | B2 | динамит | dinamīts |
| J946875 | besoffen | B2 | пьяный | piedzēries |
| J854553 | der Italiener | B2 | итальянец | itālis |
| J328061 | anderthalb | B2 | полтора | pusotra |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J297601 | irgendwer | B2 | кто-то | kāds |
| J870828 | die Magd | B2 | служанка | kalpone |
| J200871 | himmlisch | B2 | небесный | debešķīgs |
| J397533 | zur | B2 | к | uz (zu + der) |
| J318447 | das Mail | B2 | электронное письмо | e-pasts |
| J123234 | der Rebell | B2 | мятежник | dumpinieks |
| J943156 | erstaunlich | B2 | удивительный | pārsteidzošs |
| J288217 | der Dollar | B2 | доллар | dolārs |
| J690793 | wund | B2 | стёртый | ievainots |
| J300709 | keineswegs | B2 | ни в коем случае | nekādā ziņā |
| J936963 | wegkommen | B2 | уходить • уйти | tikt prom |
| J746128 | hinsehen | B2 | смотреть • посмотреть | paskatīties |
| J708882 | die Rakete | B2 | ракета | raķete |
| J232837 | nachsehen | B2 | проверять • проверить | pārbaudīt |
| J701724 | der Mythos | B2 | миф | mīts |
| J898813 | egoistisch | B2 | эгоистичный | egoistisks |
| J291373 | die Abreise | B2 | отъезд | aizbraukšana |
| J401652 | das Ross | B2 | конь | zirgs |
| J571781 | hinsetzen | B2 | садиться • сесть | apsēsties |
| J574282 | mies | B2 | паршивый | slikts |
| J235212 | der Herzog | B2 | герцог | hercogs |
| J390904 | der Knecht | B2 | батрак | kalps |
| J648442 | der Aufstand | B2 | восстание | sacelšanās |
| J431250 | vielmals | B2 | большое | daudzkārt |
| J324491 | heikel | B2 | щекотливый | delikāts |
| J279831 | der Hai | B2 | акула | haizivs |
| J964068 | inspirieren | B2 | вдохновлять • вдохновить | iedvesmot |
| J619673 | losgehen | B2 | начинаться • начаться | sākties |
| J685989 | rauskriegen | B2 | выведывать • выведать | izdibināt |
| J793094 | vertreiben | B2 | прогонять • прогнать | padzīt |
| J450120 | deaktivieren | B2 | отключать • отключить | deaktivizēt |
| J396774 | erstechen | B2 | закалывать • заколоть | nodurt |
| J364938 | taugen | B2 | годиться | derēt |
| J897676 | das Koma | B2 | кома | koma |
| J511247 | pusten | B2 | дуть | pūst |
| J663115 | ausdenken | B2 | придумывать • придумать | izdomāt |
| J548678 | der Japaner | B2 | японец | japānis |
| J540129 | anonym | B2 | анонимный | anonīms |
| J594505 | der Araber | B2 | араб | arābs |
| J809175 | anspannen | B2 | напрягать • напрячь | sasprindzināt |
| J185291 | der Ermittler | B2 | следователь | izmeklētājs |
| J199296 | der Berliner | B2 | берлинец | berlīnietis |
| J460566 | technisch | B2 | технический | tehnisks |
| J786806 | die Ressource | B2 | ресурс • resurss | resurss |
| J646153 | mittlerweile | B2 | тем временем | pa to laiku |
| J805909 | recherchieren | B2 | исследовать | pētīt |
| J341915 | vornehm | B2 | клоун | cēls |
| J658938 | festnehmen | B2 | депутат | aizturēt |
| J185204 | vorfahren | B2 | подъезжать • подъехать | piebraukt |
| J507594 | die Kutsche | B2 | карета | kariete |
| J353364 | ungern | B2 | неохоче | negribīgi |
| J273831 | bedrohlich | B2 | угрожающий | draudīgs |
| J935753 | dramatisch | B2 | драматический | dramatisks |
| J235970 | die Folter | B2 | пытка | spīdzināšana |
| J649993 | der Eindringling | B2 | незваный гость | iebrucējs |
| J234699 | der Tumor | B2 | опухоль | audzējs |
| J482007 | freigeben | B2 | освобождать • освободить | atbrīvot |
| J907747 | der Single | B2 | холостяк | neprecēts cilvēks |
