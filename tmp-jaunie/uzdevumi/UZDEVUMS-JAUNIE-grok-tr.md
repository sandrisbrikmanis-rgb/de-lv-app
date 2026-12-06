# UZDEVUMS: turku (TR) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/tr.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — TURKU (TR).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — nenoteiksme (-mak/-mek). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J417046 | Deutschland | A1 | Almanya | Vācija |
| J658212 | die Oma | A1 | nine | vecmāmiņa |
| J861545 | daneben | A1 | yanında | blakus |
| J975825 | geöffnet | A1 | açık | atvērts |
| J634944 | der Ehemann | A1 | koca | vīrs |
| J609947 | minus | A1 | eksi | mīnus |
| J106822 | der/die Deutsche | A1 | Alman | vācietis |
| J189935 | wunderbar | A1 | harika | brīnišķīgs |
| J533920 | das Praktikum | A1 | staj | prakse |
| J432347 | die Finnin | A1 | Fin kadın | soma |
| J156341 | überweisen | A1 | havale etmek | pārskaitīt |
| J241919 | die Fahrkarte | A1 | bilet | braukšanas biļete |
| J174847 | das Einzelzimmer | A1 | tek kişilik oda | vienvietīgs numurs |
| J983521 | minus | A1 | minus | mīnus |
| J539663 | die Entschuldigung | A1 | özür | atvainošanās |
| J475879 | das Hobby | A1 | hobi | hobijs |
| J431862 | der Vermieter | A1 | ev sahibi | izīrētājs |
| J461316 | einkaufen | A1 | alışveriş yapmak | iepirkties |
| J194597 | der Opa | A1 | dede | vectētiņš |
| J699060 | der Geburtsort | A1 | doğum yeri | dzimšanas vieta |
| J647089 | das Fahrrad | A1 | bisiklet | velosipēds |
| J394323 | das Studium | A1 | üniversite eğitimi | studijas |
| J263424 | der Türke | A1 | Türk | turks |
| J506945 | die Praxis | A1 | muayenehane | ārsta prakse |
| J944035 | abfliegen | A1 | uçakla kalkmak | izlidot |
| J491972 | Finnland | A1 | Finlandiya | Somija |
| J729790 | die Disco | A1 | disko | diskotēka |
| J844322 | die Wohnung | A1 | Wohnung | dzīvoklis |
| J888163 | zahlen | A1 | ödemek | maksāt |
| J828288 | circa | A1 | yaklaşık | apmēram |
| J671430 | die Wohnung | A1 | daire | dzīvoklis |
| J413963 | der Ausländer | A1 | yabancı | ārzemnieks |
| J759985 | plus | A1 | artı | plus |
| J804117 | die Ansage | A1 | anons | paziņojums |
| J268969 | wir | A1 | biz | mēs |
| J736271 | der Verkäufer | A1 | satıcı | pārdevējs |
| J615520 | wohnen | A1 | oturmak | dzīvot |
| J685553 | die Papiere | A1 | belgeler | dokumenti |
| J720138 | der Hausmann | A1 | ev erkeği | mājsaimnieks |
| J122005 | die Woche | A1 | hafta | nedēļa |
| J277144 | Mexiko | A1 | Meksika | Meksika |
| J497082 | duschen | A1 | duş almak | iet dušā |
| J716472 | die Freizeit | A1 | bebek | brīvais laiks |
| J528844 | die Auskunft | A1 | bilgi | uzziņa |
| J589390 | das Wort | A1 | kelime | vārds |
| J200903 | die Durchsage | A1 | hoparlör anonsu | paziņojums pa skaļruni |
| J257461 | die Freizeit | A1 | boş zaman | brīvais laiks |
| J937037 | der/die Erwachsene | A1 | yetişkin | pieaugušais |
| J342340 | später | A1 | sonra | vēlāk |
| J889353 | der Arbeitsplatz | A1 | iş yeri | darbavieta |
| J531097 | das Ausland | A1 | yurt dışı | ārzemes |
| J917369 | mitbringen | A1 | yanında getirmek | atnest līdzi |
| J131321 | das Apartment | A1 | daire | apartaments |
| J228502 | der Finne | A1 | Fin | soms |
| J245564 | der Ausgang | A1 | çıkış | izeja |
| J223924 | ankreuzen | A1 | çarpı ile işaretlemek | atzīmēt ar krustiņu |
| J234787 | der Familienname | A1 | soyadı | uzvārds |
| J241999 | danke | A1 | teşekkürler | paldies |
| J666706 | das Geburtsjahr | A1 | doğum yılı | dzimšanas gads |
| J385121 | das Frühjahr | A1 | ilkbahar | pavasaris |
| J791158 | hallo | A1 | merhaba | sveiki |
| J824542 | woher | A1 | nereden | no kurienes |
| J107030 | circa | A1 | circa | apmēram |
| J851550 | der Mexikaner | A1 | Meksikalı | meksikānis |
| J600448 | das Baby | A1 | bebek | zīdainis |
| J287779 | aussehen | A1 | görünmek | izskatīties |
| J578197 | mitkommen | A1 | birlikte gelmek | nākt līdzi |
| J812239 | die Zeitung | A1 | gazete | avīze |
| J366960 | ausmachen | A1 | kapatmak | izslēgt |
| J402742 | geschlossen | A1 | kapalı | slēgts |
| J291315 | das Doppelzimmer | A1 | çift kişilik oda | divvietīgs numurs |
| J922088 | die Hausaufgabe | A1 | ev ödevi | mājasdarbs |
| J665098 | kriegen | A1 | almak | dabūt |
| J753687 | die Ehefrau | A1 | eş | sieva |
| J913816 | wohin | A1 | nereye | uz kurieni |
| J213962 | möchten | A1 | istemek | vēlēties |
| J120127 | tschüss | A1 | hoşça kal | atā |
| J578034 | buchstabieren | A1 | harflerini söylemek | nosaukt pa burtiem |
| J241407 | man | A1 | insan | (vispārīgs teikuma priekšmets) |
| J434475 | der Ausflug | A1 | gezi | ekskursija |
| J846715 | der Test | A1 | test | tests |
| J920557 | die Aussage | A1 | ifade | apgalvojums |
| J813811 | ausfüllen | A1 | doldurmak | aizpildīt |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J863198 | super | A2 | süper | lielisks |
| J210770 | der Tipp | A2 | ipucu | padoms |
| J377940 | das Festival | A2 | festival | festivāls |
| J593388 | romantisch | A2 | romantik | romantisks |
| J739512 | hoffentlich | A2 | umarım | cerams |
| J771495 | vorher | A2 | önceden | iepriekš |
| J342119 | planen | A2 | planlamak | plānot |
| J100297 | der Auszubildender | A2 | çırak | māceklis |
| J532567 | surfen | A2 | internette gezinmek | sērfot |
| J504684 | der Name | A2 | isim | vārds (personas) |
| J313227 | zeigen | A2 | göstermek | rādīt |
| J164650 | die Zahl | A2 | sayı | skaitlis |
| J680470 | die Reinigung | A2 | kuru temizleme | ķīmiskā tīrītava |
| J623299 | das Konzert | A2 | konser | koncerts |
| J679712 | das Quiz | A2 | cuma günleri | viktorīna |
| J317923 | die Kenntnisse | A2 | bilgi | zināšanas |
| J971719 | das Taschengeld | A2 | harçlık | kabatas nauda |
| J864561 | der Zahn | A2 | diş | zobs |
| J299389 | der Sportplatz | A2 | spor sahası | sporta laukums |
| J719811 | preiswert | A2 | ucuz | izdevīgs |
| J635272 | die Wurst | A2 | sucuk | desa |
| J484250 | kontrollieren | A2 | kontrol etmek | pārbaudīt |
| J798950 | die Suppe | A2 | çorba | zupa |
| J352428 | stressig | A2 | stresli | saspringts |
| J810454 | der Polizist | A2 | polis | policists |
| J929706 | blöd | A2 | aptal | stulbs |
| J374966 | renovieren | A2 | yenilemek | remontēt |
| J381515 | basteln | A2 | Lüksemburg | meistarot |
| J226254 | fotografieren | A2 | fotoğraf çekmek | fotografēt |
| J338451 | die Grippe | A2 | grip | gripa |
| J935827 | der/das Laptop | A2 | dizüstü bilgisayar | klēpjdators |
| J820822 | wünschen | A2 | dilemek | vēlēt |
| J248174 | das Wohnzimmer | A2 | oturma odası | dzīvojamā istaba |
| J407401 | auspacken | A2 | paketi açmak | izsaiņot |
| J354388 | donnerstags | A2 | perşembe günleri | ceturtdienās |
| J408456 | das Zelt | A2 | çadır | telts |
| J639673 | der Techniker | A2 | teknisyen | tehniķis |
| J726158 | basteln | A2 | el işi yapmak | meistarot |
| J185051 | die Geldbörse | A2 | cüzdan | maks |
| J638861 | der Mechaniker | A2 | grip | mehāniķis |
| J403615 | das Schlafzimmer | A2 | yatak odası | guļamistaba |
| J501886 | das Stockwerk | A2 | kat | stāvs |
| J527295 | beantworten | A2 | cevaplamak | atbildēt |
| J587966 | das Team | A2 | takım | komanda |
| J188734 | nächste | A2 | bir sonraki | nākamais |
| J314262 | luxemburgisch | A2 | Lüksemburg | luksemburgiešu |
| J850979 | Europa | A2 | Avrupa | Eiropa |
| J848846 | die Nudel | A2 | erişte | nūdele |
| J626236 | Österreich | A2 | Avusturya | Austrija |
| J780059 | außer | A2 | hariç | izņemot |
| J438652 | das Projekt | A2 | proje | projekts |
| J914502 | der Babysitter | A2 | bebek bakıcısı | aukle |
| J288643 | beenden | A2 | bitirmek | pabeigt |
| J923887 | das Quiz | A2 | bilgi yarışması | viktorīna |
| J936771 | nächste | A2 | bir sonraki • nākamais | nākamais |
| J513430 | der Krimi | A2 | polisiye | detektīvfilma |
| J513950 | der Star | A2 | yıldız | zvaigzne |
| J659748 | die Ahnung | A2 | sezgi | nojauta |
| J757906 | nebenan | A2 | yan tarafta | blakus |
| J910531 | der Handwerker | A2 | zanaatkâr | amatnieks |
| J383637 | als | A2 | olarak | kā |
| J786696 | chatten | A2 | sohbet etmek | čatot |
| J434489 | der Winter | A2 | kış | ziema |
| J550580 | sportlich | A2 | sportif | sportisks |
| J297199 | freitags | A2 | cuma günleri | piektdienās |
| J203136 | fantastisch | A2 | fantastik | fantastisks |
| J309340 | der Fahrplan | A2 | sefer tarifesi | kustības saraksts |
| J203758 | diskutieren | A2 | tartışmak | diskutēt |
| J520683 | der Workshop | A2 | atölye | darbnīca |
| J443938 | der Umzug | A2 | taşınma | pārcelšanās |
| J605692 | montags | A2 | pazartesi günleri | pirmdienās |
| J423315 | wenigstens | A2 | en azından | vismaz |
| J841640 | die Baustelle | A2 | şantiye | būvlaukums |
| J142655 | der Hamburger | A2 | hamburger | hamburgers |
| J786284 | typisch | A2 | tipik | tipisks |
| J211972 | die Ampel | A2 | trafik lambası | luksofors |
| J779936 | sonntags | A2 | pazar günleri | svētdienās |
| J492074 | der Supermarkt | A2 | süpermarket | lielveikals |
| J394388 | die Wolke | A2 | bulut | mākonis |
| J174297 | der Wunsch | A2 | dilek | vēlēšanās |
| J463389 | das Rezept | A2 | yemek tarifi | recepte |
| J822169 | vorher | A2 | vorher | iepriekš |
| J214983 | die Zeitschrift | A2 | dergi | žurnāls |
| J910097 | der/das Link | A2 | bağlantı | saite |
| J203795 | das Poster | A2 | poster | plakāts |
| J118408 | der Motorroller | A2 | skuter | motorollers |
| J556295 | der Schweizer | A2 | İsviçreli | šveicietis |
| J452155 | ausruhen | A2 | dinlenmek | atpūsties |
| J705283 | österreichisch | A2 | Avusturya | austriešu |
| J514649 | ausgeben | A2 | harcamak | tērēt |
| J863006 | witzig | A2 | esprili | asprātīgs |
| J684963 | die Verspätung | A2 | gecikme | kavēšanās |
| J235992 | der Witz | A2 | fıkra | joks |
| J149265 | dienstags | A2 | salı günleri | otrdienās |
| J867296 | sympathisch | A2 | sempatik | simpātisks |
| J861497 | der Angestellter | A2 | çalışan | darbinieks |
| J473495 | online | A2 | çevrimiçi | tiešsaistē |
| J795372 | komisch | A2 | tuhaf | dīvains |
| J723518 | schweizerisch | A2 | İsviçre | šveiciešu |
| J956825 | das Tablet | A2 | tablet | planšetdators |
| J996080 | der Luxemburger | A2 | Lüksemburglu | luksemburgietis |
| J370707 | ausgeben | A2 | gerçekten | tērēt |
| J909854 | das Produkt | A2 | ürün | produkts |
| J125510 | der Österreicher | A2 | Avusturyalı | austrietis |
| J727544 | die Gabel | A2 | çatal | dakša |
| J978202 | die Fundsachen | A2 | kayıp eşyalar | atrastās mantas |
| J176942 | der Club | A2 | kulüp | klubs |
| J991324 | leidtun | A2 | üzülmek | būt žēl |
| J908267 | der Arbeitstag | A2 | iş günü | darbdiena |
| J832701 | der Zettel | A2 | not kâğıdı | zīmīte |
| J927201 | buchen | A2 | rezervasyon yapmak | rezervēt |
| J533121 | der Krankenpfleger | A2 | erkek hemşire | medbrālis |
| J679093 | viermal | A2 | dört kez | četras reizes |
| J947025 | die Ermäßigung | A2 | indirim | atlaide |
| J836029 | die Ausbildung | A2 | meslek eğitimi | izglītība |
| J577410 | der/das Blog | A2 | blog | blogs |
| J727837 | Luxemburg | A2 | Lüksemburg | Luksemburga |
| J339417 | der Rundgang | A2 | tur | apskates gājiens |
| J707030 | der Ehepartner | A2 | eş | laulātais draugs |
| J150743 | mittwochs | A2 | çarşamba günleri | trešdienās |
| J829751 | wirklich | A2 | gerçekten | tiešām |
| J213469 | samstags | A2 | cumartesi günleri | sestdienās |
| J468685 | ausgehen | A2 | dışarı çıkmak | iziet (izklaidēties) |
| J759875 | der Fotoapparat | A2 | fotoğraf makinesi | fotoaparāts |
| J576927 | der Mechaniker | A2 | tamirci | mehāniķis |
| J746177 | die Süßigkeiten | A2 | tatlılar | saldumi |
| J767735 | aufregend | A2 | heyecan verici | aizraujošs |
| J260834 | vorn | A2 | önde | priekšā |
| J406037 | das Radio | A2 | radyo | radio |
| J994129 | raus | A2 | dışarı | ārā |
| J989769 | der Stadtplan | A2 | şehir haritası | pilsētas plāns |
| J808557 | das Zentrum | A2 | merkez | centrs |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J641292 | der Betreuer | B1 | bakıcı | aprūpētājs |
| J777601 | der Hersteller | B1 | üretici | ražotājs |
| J109863 | die Fortsetzung | B1 | devam | turpinājums |
| J901112 | jederzeit | B1 | her zaman | jebkurā laikā |
| J447592 | abmachen | B1 | kararlaştırmak | vienoties |
| J308171 | zuschauen | B1 | izlemek | skatīties |
| J646205 | kopieren | B1 | kopyalamak | kopēt |
| J209832 | ausreichend | B1 | yeterli | pietiekams |
| J132962 | die Fußgängerzone | B1 | yaya bölgesi | gājēju zona |
| J104617 | die Diskothek | B1 | diskotek | diskotēka |
| J608704 | anschließen | B1 | bağlamak | pieslēgt |
| J224306 | das Trinkgeld | B1 | bahşiş | dzeramnauda |
| J538993 | der Respekt | B1 | saygı | cieņa |
| J296051 | der Einfall | B1 | fikir | ideja |
| J339838 | abwärts | B1 | aşağıya | lejup |
| J725609 | der Zeitpunkt | B1 | an • brīdis | brīdis |
| J559591 | die Übersetzung | B1 | çeviri | tulkojums |
| J862902 | die Recherche | B1 | araştırma | izpēte |
| J705260 | flexibel | B1 | bildiğim kadarıyla | elastīgs |
| J313560 | das Verständnis | B1 | anlayış | sapratne |
| J615156 | gucken | B1 | bakmak | skatīties |
| J669432 | kritisch | B1 | eleştirel | kritisks |
| J422149 | der Wirt | B1 | Wirt | krodzinieks |
| J917868 | die Verabredung | B1 | randevu | tikšanās |
| J290598 | der Profi | B1 | profesyonel | profesionālis |
| J248402 | der Ausdruck | B1 | ifade | izteiciens |
| J169886 | spüren | B1 | hissetmek | sajust |
| J919014 | der Laster | B1 | kamyon | kravas automašīna |
| J683779 | zugänglich | B1 | erişilebilir | pieejams |
| J630985 | maximal | B1 | en fazla | maksimāli |
| J706496 | das Jahrtausend | B1 | binyıl | gadu tūkstotis |
| J827331 | das Mineralwasser | B1 | maden suyu | minerālūdens |
| J469698 | der Beleg | B1 | fiş | čeks |
| J394783 | die Arbeitsstelle | B1 | iş yeri | darbavieta |
| J672177 | ausreichen | B1 | yetmek | pietikt |
| J805711 | der Minister | B1 | bakan | ministrs |
| J607811 | der Antwortbogen | B1 | cevap kâğıdı | atbilžu lapa |
| J532467 | die Entscheidung | B1 | karar | lēmums |
| J914420 | der Kunststoff | B1 | plastik | plastmasa |
| J440382 | die Überstunde | B1 | fazla mesai saati | virsstunda |
| J237002 | die Gitarre | B1 | gitar | ģitāra |
| J996737 | flexibel | B1 | esnek | elastīgs |
| J623767 | worum | B1 | ne hakkında | par ko |
| J486755 | strafbar | B1 | cezai | sodāms |
| J649201 | gleichfalls | B1 | size de | tāpat arī jums |
| J596738 | die Wolle | B1 | yün | vilna |
| J687963 | mailen | B1 | e-posta göndermek | sūtīt e-pastu |
| J202522 | inklusive | B1 | dahil | ieskaitot |
| J642432 | die Zeile | B1 | satır | rinda |
| J426103 | stilistisch | B1 | üslupsal | stilistisks |
| J201261 | das Waschmittel | B1 | deterjan | mazgāšanas līdzeklis |
| J782812 | tanken | B1 | yakıt almak | uzpildīt degvielu |
| J276664 | die Ausnahme | B1 | istisna | izņēmums |
| J417767 | sämtliche | B1 | tüm | visi |
| J899382 | die Rückmeldung | B1 | geri bildirim | atgriezeniskā saite |
| J792538 | zentral | B1 | merkezi | centrāls |
| J805365 | abonnieren | B1 | abone olmak • abonēt | abonēt |
| J110699 | die Reservierung | B1 | rezervasyon | rezervācija |
| J603127 | die Rufnummer | B1 | telefon numarası | tālruņa numurs |
| J395477 | der Kloß | B1 | köfte | klimpa |
| J215991 | der Ukrainer | B1 | Ukraynalı | ukrainis |
| J489523 | das Suchtmittel | B1 | bağımlılık yapıcı madde | atkarību izraisoša viela |
| J810845 | das Wörterbuch | B1 | sözlük | vārdnīca |
| J690003 | die Klassenarbeit | B1 | yazılı sınav | kontroldarbs |
| J781648 | der Verbrecher | B1 | suçlu | noziedznieks |
| J869422 | verpflegen | B1 | beslemek | ēdināt |
| J554598 | viertens | B1 | dördüncüsü | ceturtkārt |
| J848304 | abbiegen | B1 | sapmak | nogriezties |
| J464559 | wiederholt | B1 | defalarca | atkārtoti |
| J247780 | der Rabatt | B1 | indirim | atlaide |
| J900219 | die Show | B1 | gösteri • šovs | šovs |
| J979959 | der Bundestag | B1 | Federal Meclis | Bundestāgs |
| J666669 | twittern | B1 | tweet atmak | tvītot |
| J769745 | der Fachmann | B1 | uzman | speciālists |
| J683011 | das Tram | B1 | tramvay | tramvajs |
| J720133 | schminken | B1 | makyaj yapmak | grimēties |
| J961465 | die Versichertenkarte | B1 | sağlık sigortası kartı | apdrošināšanas karte |
| J316735 | der Anbieter | B1 | sağlayıcı | pakalpojumu sniedzējs |
| J621452 | der Moderator | B1 | sunucu | vadītājs (raidījuma) |
| J381167 | digital | B1 | dijital | digitāls |
| J330888 | das Smartphone | B1 | akıllı telefon | viedtālrunis |
| J781258 | der Profisportler | B1 | profesyonel sporcu | profesionāls sportists |
| J840344 | der Lift | B1 | asansör | lifts |
| J601596 | der Nationalfeiertag | B1 | ulusal bayram | valsts svētki |
| J121085 | farbig | B1 | renkli | krāsains |
| J367167 | hinweisen | B1 | dikkat çekmek | norādīt |
| J305564 | das Zeichen | B1 | işaret | zīme |
| J364159 | der Transport | B1 | taşımacılık | transports |
| J807070 | der Kopierer | B1 | fotokopi makinesi | kopētājs |
| J542022 | die Therapie | B1 | tedavi | terapija |
| J797144 | die Grafik | B1 | grafik | grafika |
| J635350 | der Wissenschaftler | B1 | bilim insanı | zinātnieks |
| J322084 | die Fantasie | B1 | hayal gücü | fantāzija |
| J215662 | statistisch | B1 | istatistiksel | statistisks |
| J438590 | der Einbrecher | B1 | hırsız | kramplauzis |
| J796313 | die Qualifikation | B1 | Qualifikation | kvalifikācija |
| J743727 | die Enttäuschung | B1 | hayal kırıklığı | vilšanās |
| J729659 | die Mobilität | B1 | hareketlilik | mobilitāte |
| J373274 | die Show | B1 | gösteri | šovs |
| J892728 | die Personalien | B1 | kişisel bilgiler | personas dati |
| J534659 | vergnügt | B1 | neşeli | jautrs |
| J398200 | der Kontinent | B1 | kıta | kontinents |
| J122969 | theoretisch | B1 | teorik | teorētisks |
| J224011 | die Zeugin | B1 | kadın tanık | lieciniece |
| J581937 | der Bundesrat | B1 | Federal Konsey | Bundesrāts |
| J210072 | rauf | B1 | yukarı | augšā |
| J342094 | das Netzwerk | B1 | ağ | tīkls |
| J249033 | die Zustimmung | B1 | onay | piekrišana |
| J205743 | vermissen | B1 | özlemek | ilgoties |
| J241910 | installieren | B1 | kurmak | instalēt |
| J474005 | aufschreiben | B1 | not etmek • pierakstīt | pierakstīt |
| J276216 | der Knödel | B1 | köfte • klimpa | klimpa |
| J487872 | der Strafzettel | B1 | ceza makbuzu | soda kvīts |
| J197328 | das Modul | B1 | modül | modulis |
| J821512 | Tierpark | B1 | hayvanat bahçesi | zooloģiskais dārzs |
| J236641 | realistisch | B1 | gerçekçi | reālistisks |
| J309214 | die Bestätigung | B1 | onay | apstiprinājums |
| J576280 | begrenzt | B1 | sınırlı | ierobežots |
| J643154 | der Migrant | B1 | göçmen | migrants |
| J270813 | passiv | B1 | pasif | pasīvs |
| J269663 | die Müllabfuhr | B1 | çöp toplama | atkritumu izvešana |
| J637807 | das Tennis | B1 | tenis | teniss |
| J184856 | die Einzahlung | B1 | para yatırma | iemaksa |
| J768743 | die Wirkung | B1 | etki | iedarbība |
| J359966 | die Theorie | B1 | teori | teorija |
| J511721 | die Realität | B1 | gerçeklik | realitāte |
| J904733 | der Ketschup | B1 | ketçap | kečups |
| J651704 | jeweils | B1 | her seferinde | katrreiz |
| J539097 | Ostsee | B1 | Baltık Denizi | Baltijas jūra |
| J360985 | anschnallen | B1 | emniyet kemerini takmak | piesprādzēties |
| J253861 | die Wissenschaft | B1 | bilim | zinātne |
| J956091 | googeln | B1 | Google'da aramak | meklēt Google |
| J189197 | die Ausgabe | B1 | baskı | izdevums |
| J350281 | der Praktikant | B1 | stajyer | praktikants |
| J119764 | wütend | B1 | öfkeli | nikns |
| J518961 | die Wiederholung | B1 | tekrar | atkārtojums |
| J642354 | öfter | B1 | daha sık | biežāk |
| J824774 | unheimlich | B1 | ürkütücü | baismīgs |
| J235172 | fällig | B1 | vadesi gelmiş | maksājams |
| J710980 | irgendwann | B1 | bir gün | kādreiz |
| J431379 | der Swimmingpool | B1 | Swimmingpool | peldbaseins |
| J475003 | staubsaugen | B1 | elektrik süpürgesi çekmek | sūkt putekļus |
| J558237 | die Unterstützung | B1 | destek | atbalsts |
| J310278 | die Nachhilfe | B1 | özel ders | privātstundas |
| J773968 | die Akademie | B1 | akademi | akadēmija |
| J450345 | die Erhöhung | B1 | artış | paaugstinājums |
| J315189 | der Metzger | B1 | kasap | miesnieks |
| J449980 | betreuen | B1 | ilgilenmek | aprūpēt |
| J211236 | die Vermietung | B1 | kiraya verme | izīrēšana |
| J297981 | das Wörterbuch | B1 | Wörterbuch | vārdnīca |
| J671873 | zahlreich | B1 | çok sayıda | daudzi |
| J868815 | türkisch | B1 | Türk | turku |
| J161895 | der Geldautomat | B1 | bankamatik | bankomāts |
| J887403 | der Anspruch | B1 | hak | prasība |
| J970317 | schick | B1 | şık | elegants |
| J229765 | feucht | B1 | nemli | mitrs |
| J891612 | salzig | B1 | tuzlu | sāļš |
| J528008 | dauernd | B1 | sürekli | nepārtraukti |
| J600623 | außen | B1 | dışarıda | ārpusē |
| J731788 | der Zeuge | B1 | tanık | liecinieks |
| J747567 | Reform | B1 | reform | reforma |
| J469260 | neulich | B1 | geçenlerde | nesen |
| J836908 | reduzieren | B1 | azaltmak | samazināt |
| J945786 | die Halbpension | B1 | yarım pansiyon | pusiepansija |
| J465071 | ausfallen | B1 | iptal olmak | nenotikt |
| J312291 | die Statistik | B1 | istatistik | statistika |
| J865436 | der Unternehmer | B1 | girişimci | uzņēmējs |
| J657292 | operieren | B1 | ameliyat etmek | operēt |
| J308393 | der Krankenwagen | B1 | ambulans | ātrā palīdzība |
| J776319 | das Girokonto | B1 | vadesiz hesap | norēķinu konts |
| J189003 | die Metropole | B1 | metropol • metropole | metropole |
| J270061 | alternativ | B1 | alternatif | alternatīvs |
| J204407 | cool | B1 | havalı | forši |
| J942503 | die Software | B1 | yazılım | programmatūra |
| J528983 | die Wirtschaft | B1 | ekonomi | saimniecība |
| J146190 | der Manager | B1 | yönetici | menedžeris |
| J468451 | der Gehsteig | B1 | kaldırım | ietve |
| J924679 | gewöhnt | B1 | alışkın | pieradis |
| J559595 | die Unterlagen | B1 | belgeler | dokumenti |
| J458141 | präsentieren | B1 | sunmak | prezentēt |
| J428112 | garantieren | B1 | garanti etmek | garantēt |
| J959195 | verschmutzen | B1 | kirletmek | piesārņot |
| J932082 | die Bedienungsanleitung | B1 | kullanım kılavuzu | lietošanas instrukcija |
| J659561 | das Steak | B1 | biftek | steiks |
| J430486 | die Terrasse | B1 | teras | terase |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J263005 | dekorieren | B1 | süslemek | dekorēt |
| J158200 | tagsüber | B1 | gündüz | dienā |
| J173196 | zerstören | B1 | yok etmek | iznīcināt |
| J315064 | das Buffet | B1 | açık büfe | bufete |
| J809533 | der Einbruch | B1 | hırsızlık | ielaušanās |
| J527439 | einschließlich | B1 | dahil | ieskaitot |
| J252069 | der/das Plastik | B1 | plastik • plastmasa | plastmasa |
| J699605 | hupen | B1 | korna çalmak | taurēt |
| J381159 | die Mülltonne | B1 | çöp bidonu | atkritumu konteiners |
| J967376 | die Annonce | B1 | ilan | sludinājums |
| J338291 | pauschal | B1 | toplu | kopumā |
| J584145 | das Sandwich | B1 | sandviç | sviestmaize |
| J531117 | die Erholung | B1 | dinlenme | atpūta |
| J720297 | die Distanz | B1 | mesafe | attālums |
| J332949 | die Entlassung | B1 | işten çıkarma | atlaišana |
| J523486 | das Mobiltelefon | B1 | cep telefonu | mobilais tālrunis |
| J261979 | der/das Terminal | B1 | terminal | terminālis |
| J633304 | zelten | B1 | kamp yapmak | dzīvot teltī |
| J554892 | absolut | B1 | kesinlikle | absolūti |
| J123647 | die Zutaten | B1 | malzemeler | sastāvdaļas |
| J845118 | der/die Tote | B1 | ölü | mirušais |
| J213565 | rechtlich | B1 | hukuki | juridisks |
| J430742 | die Zahnbürste | B1 | diş fırçası | zobu birste |
| J975387 | das Taschentuch | B1 | mendil • kabatlakats | kabatlakats |
| J870932 | vorne | B1 | önde | priekšā |
| J782166 | einzahlen | B1 | para yatırmak | iemaksāt |
| J673333 | ankündigen | B1 | duyurmak | paziņot |
| J538035 | der Praktikant | B1 | Praktikant | praktikants |
| J752368 | zuordnen | B1 | eşleştirmek | piekārtot |
| J918169 | die Uniform | B1 | üniforma | uniforma |
| J258493 | national | B1 | ulusal | nacionāls |
| J148820 | die Türkei | B1 | Türkiye | Turcija |
| J286643 | der Killer | B1 | katil | slepkava |
| J436131 | der Radfahrer | B1 | bisikletçi | velosipēdists |
| J537096 | die Technologie | B1 | teknoloji | tehnoloģija |
| J410650 | nirgendwo | B1 | hiçbir yerde | nekur |
| J882609 | der Bürgermeister | B1 | belediye başkanı | mērs |
| J504217 | die Couch | B1 | kanepe | dīvāns |
| J849803 | das Abonnement | B1 | abonelik | abonements |
| J856358 | wirken | B1 | etki etmek | iedarboties |
| J202065 | der Bundeskanzler | B1 | federal başbakan | federālais kanclers |
| J999725 | der Protest | B1 | protesto | protests |
| J912313 | das Girokonto | B1 | Girokonto | norēķinu konts |
| J415847 | der Friede | B1 | barış | miers |
| J718223 | die Überraschung | B1 | sürpriz | pārsteigums |
| J546881 | das Haustier | B1 | evcil hayvan | mājdzīvnieks |
| J317594 | auseinander | B1 | ayrı | šķirti |
| J556447 | bloggen | B1 | blog yazmak | rakstīt blogu |
| J857994 | die Infektion | B1 | enfeksiyon | infekcija |
| J226496 | die Migration | B1 | göç | migrācija |
| J944911 | die Qualifikation | B1 | nitelik | kvalifikācija |
| J693680 | Wunder | B1 | mucize | brīnums |
| J213597 | überprüfen | B1 | kontrol etmek | pārbaudīt |
| J114107 | der/das Plastik | B1 | plastik | plastmasa |
| J369343 | live | B1 | canlı | tiešraidē |
| J722201 | der Lerner | B1 | öğrenen | apguvējs |
| J412349 | vorhin | B1 | biraz önce | nupat |
| J616054 | die Jugendherberge | B1 | gençlik hosteli | jauniešu viesnīca |
| J795519 | die Mahnung | B1 | ihtar | atgādinājums (par parādu) |
| J389927 | die Zeichnung | B1 | çizim | zīmējums |
| J701660 | die Broschüre | B1 | broşür | brošūra |
| J400355 | die Steckdose | B1 | priz | kontaktligzda |
| J782000 | ausrichten | B1 | iletmek | nodot (ziņu) |
| J633648 | das Golfspiel | B1 | golf oyunu | golfa spēle |
| J118684 | ansprechen | B1 | hitap etmek | uzrunāt |
| J220708 | ausschließlich | B1 | yalnızca | tikai |
| J974980 | der Pfleger | B1 | bakıcı | kopējs |
| J368452 | runterwerfen | B1 | aşağı atmak | nomest lejā |
| J988526 | ungewöhnlich | B1 | olağandışı | neparasts |
| J680193 | die Vollzeit | B1 | tam zamanlı | pilna slodze |
| J903029 | sodass | B1 | böylece | tā ka |
| J792204 | chic | B1 | şık | elegants |
| J943790 | national | B1 | an | nacionāls |
| J355856 | die Betreuung | B1 | bakım | aprūpe |
| J711286 | mittags | B1 | öğlen | pusdienlaikā |
| J922977 | die Mittelschule | B1 | ortaokul | vidusskola |
| J851038 | die Distanz | B1 | Distanz | attālums |
| J747953 | der Abfalleimer | B1 | çöp kutusu | atkritumu tvertne |
| J379354 | die Tradition | B1 | gelenek | tradīcija |
| J336589 | anschaffen | B1 | satın almak | iegādāties |
| J126613 | die Trennung | B1 | ayrılık | šķiršanās |
| J459695 | ausdrucken | B1 | yazdırmak | izdrukāt |
| J207536 | die Zahlung | B1 | ödeme | maksājums |
| J480965 | die Struktur | B1 | yapı | struktūra |
| J522296 | die Planung | B1 | planlama | plānošana |
| J880211 | Medien | B1 | medya | plašsaziņas līdzekļi |
| J923600 | das Abo | B1 | abonelik | abonements |
| J471580 | der Trend | B1 | eğilim | tendence |
| J572362 | das Amt | B1 | daire | iestāde |
| J798490 | die Überweisung | B1 | havale | pārskaitījums |
| J178225 | das Alphabet | B1 | alfabe | alfabēts |
| J341280 | zurechtkommen | B1 | başa çıkmak | tikt galā |
| J843204 | aufschreiben | B1 | not etmek | pierakstīt |
| J666799 | der Ingenieur | B1 | mühendis | inženieris |
| J157930 | die Veranstaltung | B1 | etkinlik | pasākums |
| J275693 | die Umfrage | B1 | anket | aptauja |
| J962601 | die Berufsschule | B1 | meslek okulu | arodskola |
| J795242 | der Pinguin | B1 | penguen | pingvīns |
| J752822 | der Tagesablauf | B1 | günlük program | dienas kārtība |
| J957715 | ukrainisch | B1 | Ukrayna | ukraiņu |
| J266203 | wahnsinnig | B1 | çılgın | traks |
| J523392 | die Reklame | B1 | reklam | reklāma |
| J201796 | der Knödel | B1 | köfte | klimpa |
| J618110 | waagerecht | B1 | yatay | horizontāls |
| J275748 | anerkennen | B1 | tanımak | atzīt |
| J730228 | soviel | B1 | bildiğim kadarıyla | cik |
| J133876 | die Tastatur | B1 | klavye | tastatūra |
| J638297 | der Sozialarbeiter | B1 | sosyal hizmet uzmanı | sociālais darbinieks |
| J792935 | das Taschentuch | B1 | mendil | kabatlakats |
| J594993 | verliebt | B1 | âşık | iemīlējies |
| J778352 | der Elefant | B1 | fil | zilonis |
| J501489 | feststehen | B1 | kesinleşmek | būt noteiktam |
| J470552 | das Souvenir | B1 | hediyelik eşya | suvenīrs |
| J632307 | die Zange | B1 | pense | knaibles |
| J657149 | der Notruf | B1 | acil çağrı | ārkārtas izsaukums |
| J741301 | der/die Kranke | B1 | hasta | slimnieks |
| J852430 | zugehen | B1 | olmak | notikt |
| J319329 | der Swimmingpool | B1 | yüzme havuzu | peldbaseins |
| J805161 | umso | B1 | o kadar | jo |
| J568607 | der/die Studierende | B1 | öğrenci | students |
| J431980 | beruflich | B1 | mesleki | profesionāls |
| J140675 | die Überzeugung | B1 | inanç | pārliecība |
| J420371 | der Architekt | B1 | mimar | arhitekts |
| J786334 | die Mathe | B1 | matematik | matemātika |
| J259022 | die Biologie | B1 | biyoloji | bioloģija |
| J447031 | das Müsli | B1 | müsli | musli |
| J918781 | normalerweise | B1 | normalde | parasti |
| J757115 | selber | B1 | kendisi | pats |
| J630944 | die Schulden | B1 | borçlar | parādi |
| J771194 | der Verlierer | B1 | kaybeden | zaudētājs |
| J815725 | das Erlebnis | B1 | deneyim | piedzīvojums |
| J279117 | der Snack | B1 | atıştırmalık | uzkoda |
| J272181 | städtisch | B1 | kentsel | pilsētas |
| J927510 | die Vermittlung | B1 | aracılık | starpniecība |
| J698543 | der Song | B1 | şarkı | dziesma |
| J627296 | der Wohnort | B1 | ikamet yeri | dzīvesvieta |
| J364836 | der Tourismus | B1 | turizm | tūrisms |
| J511124 | sinnvoll | B1 | anlamlı | jēgpilns |
| J709116 | die Ausfahrt | B1 | sohbet | izbrauktuve |
| J348632 | der Alltag | B1 | gündelik hayat | ikdiena |
| J404312 | korrigieren | B1 | düzeltmek | labot |
| J880321 | geschieden | B1 | boşanmış | šķīries |
| J172690 | das Golf | B1 | golf | golfs |
| J812878 | der Intensivkurs | B1 | yoğun kurs | intensīvais kurss |
| J617842 | hinterher | B1 | sonradan | pēc tam |
| J822769 | Schweiz | B1 | İsviçre | Šveice |
| J368437 | die Ausfahrt | B1 | çıkış | izbrauktuve |
| J527930 | zumindest | B1 | en azından | vismaz |
| J861232 | zusätzlich | B1 | ek | papildu |
| J590080 | die Methode | B1 | yöntem | metode |
| J909045 | das Hilfsmittel | B1 | yardımcı araç | palīglīdzeklis |
| J132279 | zukünftig | B1 | gelecekteki | nākotnes |
| J801013 | Daten | B1 | veriler | dati |
| J143852 | unterschiedlich | B1 | farklı | atšķirīgs |
| J910349 | die City | B1 | şehir merkezi | pilsētas centrs |
| J299697 | abonnieren | B1 | abone olmak | abonēt |
| J779887 | das Mountainbike | B1 | dağ bisikleti | kalnu velosipēds |
| J229260 | zuständig | B1 | yetkili | atbildīgs |
| J613340 | die Wunde | B1 | yara | brūce |
| J842607 | der Bikini | B1 | bikini | bikini |
| J374242 | die Reportage | B1 | röportaj | reportāža |
| J820804 | die Forderung | B1 | talep | prasība |
| J353733 | ängstlich | B1 | korkak | bailīgs |
| J341355 | violett | B1 | mor | violets |
| J498543 | ernsthaft | B1 | ciddi | nopietns |
| J266944 | die Zweitsprache | B1 | ikinci dil | otrā valoda |
| J835517 | die Betriebsrätin | B1 | işyeri temsilcisi | uzņēmuma padomes locekle |
| J993227 | genehmigen | B1 | onaylamak | atļaut |
| J780395 | spazieren | B1 | yürüyüşe çıkmak | pastaigāties |
| J231535 | die Aushilfe | B1 | geçici çalışan | palīgstrādnieks |
| J886237 | die Lehrstelle | B1 | çıraklık yeri | mācekļa vieta |
| J283359 | siezen | B1 | siz diye hitap etmek | uzrunāt ar „Sie” |
| J742962 | die Fortbildung | B1 | mesleki gelişim | kvalifikācijas celšana |
| J316449 | der Faktor | B1 | etken | faktors |
| J389355 | die Fachfrau | B1 | uzman | speciāliste |
| J793499 | das Lexikon | B1 | ansiklopedi | enciklopēdija |
| J424961 | finanziell | B1 | mali | finansiāls |
| J137414 | entsorgen | B1 | atmak | utilizēt |
| J955144 | taub | B1 | sağır | kurls |
| J160572 | das Prost | B1 | şerefe | prieka! |
| J812106 | hochladen | B1 | yüklemek | augšupielādēt |
| J771452 | der Klick | B1 | tık | klikšķis |
| J818999 | interkulturell | B1 | kültürlerarası | starpkultūru |
| J150238 | das Kennzeichen | B1 | plaka | numura zīme |
| J320099 | traditionell | B1 | geleneksel | tradicionāls |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J821670 | die DVD | B1 | DVD | DVD |
| J565632 | minimal | B1 | asgari | minimāls |
| J347743 | der Anrufbeantworter | B1 | telesekreter | automātiskais atbildētājs |
| J914231 | die Anwältin | B1 | kadın avukat | advokāte |
| J245651 | spätestens | B1 | en geç | vēlākais |
| J575681 | der Übersetzer | B1 | çevirmen | tulkotājs |
| J447323 | tippen | B1 | yazmak | rakstīt (uz tastatūras) |
| J731968 | genauso | B1 | aynı şekilde | tieši tāpat |
| J862773 | fair | B1 | adil | godīgs |
| J219789 | befriedigend | B1 | tatmin edici | apmierinošs |
| J794269 | der Bundespräsident | B1 | federal cumhurbaşkanı | federālais prezidents |
| J309265 | die Übernachtung | B1 | konaklama | nakšņošana |
| J505296 | die Badewanne | B1 | küvet | vanna |
| J445319 | die Wanderung | B1 | yürüyüş | pārgājiens |
| J720943 | der Azubi | B1 | çırak | māceklis |
| J486948 | die Begründung | B1 | gerekçe | pamatojums |
| J324543 | die Kommunikation | B1 | iletişim | saziņa |
| J406807 | ausländisch | B1 | yabancı | ārzemju |
| J511909 | das Zertifikat | B1 | sertifika | sertifikāts |
| J119937 | der Umweltschutz | B1 | çevre koruma | vides aizsardzība |
| J775601 | zusagen | B1 | kabul etmek | piekrist |
| J491925 | die Integration | B1 | entegrasyon | integrācija |
| J741118 | anhaben | B1 | giymiş olmak | būt mugurā |
| J403896 | der Umtausch | B1 | değişim | apmaiņa |
| J513573 | virtuell | B1 | sanal | virtuāls |
| J787359 | das Kraftfahrzeug | B1 | motorlu taşıt | mehāniskais transportlīdzeklis |
| J790885 | die Forschung | B1 | araştırma | pētniecība |
| J970997 | die Präsentation | B1 | sunum | prezentācija |
| J131911 | konsumieren | B1 | tüketmek | patērēt |
| J949486 | die Plattform | B1 | platform | platforma |
| J745434 | der Schreck | B1 | korku | izbīlis |
| J317030 | erkältet | B1 | nezle olmuş | saaukstējies |
| J255061 | worüber | B1 | ne hakkında | par ko |
| J741053 | die Zahncreme | B1 | diş macunu | zobu pasta |
| J596065 | die Teilzeit | B1 | yarı zamanlı | nepilna slodze |
| J240578 | regional | B1 | bölgesel | reģionāls |
| J508541 | das Cola | B1 | kola | kola |
| J294483 | lila | B1 | mor | violets |
| J649429 | vormittags | B1 | öğleden önce | priekšpusdienā |
| J686920 | nützen | B1 | yararlı olmak | noderēt |
| J694715 | die Besprechung | B1 | toplantı | apspriede |
| J705184 | der Akku | B1 | batarya | akumulators |
| J305165 | die Sauce | B1 | sos | mērce |
| J733646 | voneinander | B1 | birbirinden | vienam no otra |
| J174069 | der Rechner | B1 | bilgisayar | dators |
| J191401 | der Kursleiter | B1 | kurs öğretmeni | kursa vadītājs |
| J682215 | abwaschen | B1 | bulaşık yıkamak | mazgāt traukus |
| J537366 | der Wohnsitz | B1 | ikametgâh | dzīvesvieta (deklarētā) |
| J547981 | wirken | B1 | tatlı | iedarboties |
| J329514 | konservativ | B1 | muhafazakâr | konservatīvs |
| J459598 | die Feuerwehr | B1 | hediyelik eşya | ugunsdzēsēji |
| J806954 | beantragen | B1 | başvurmak | pieprasīt |
| J469281 | abheben | B1 | para çekmek | izņemt (naudu) |
| J466853 | kaputtmachen | B1 | bozmak | salauzt |
| J702632 | die Fitness | B1 | fitnes | fitness |
| J856868 | der Bauernhof | B1 | çiftlik | lauku sēta |
| J363462 | der Zeitpunkt | B1 | an | brīdis |
| J487056 | betrunken | B1 | sarhoş | piedzēries |
| J758664 | ausschließen | B1 | hariç tutmak | izslēgt |
| J737009 | das Studio | B1 | stüdyo | studija |
| J425411 | die Unterhaltung | B1 | sohbet | saruna |
| J207262 | der Steward | B1 | kabin memuru | stjuarts |
| J536631 | vorhaben | B1 | niyet etmek | plānot |
| J405767 | das Forum | B1 | forum | forums |
| J983873 | voraussichtlich | B1 | muhtemelen | paredzams |
| J621622 | die Milliarde | B1 | milyar | miljards |
| J310602 | der Spot | B1 | reklam filmi | reklāmas klips |
| J720372 | das Dessert | B1 | tatlı | deserts |
| J780934 | der Beleg | B1 | Beleg | čeks |
| J391001 | das Hühnchen | B1 | tavuk | cālis |
| J230282 | die Kindertagesstätte | B1 | kreş | bērnudārzs |
| J391003 | nützen | B1 | mucize | noderēt |
| J447015 | speziell | B1 | özel | īpašs |
| J218259 | wohl | B1 | muhtemelen | laikam |
| J319811 | aufwachen | B1 | uyanmak | pamosties |
| J770289 | die Metropole | B1 | metropol | metropole |
| J522243 | die Förderung | B1 | destek | atbalsts |
| J286598 | zählen | B1 | saymak | skaitīt |
| J242608 | Ukraine | B1 | Ukrayna | Ukraina |
| J230411 | anzeigen | B1 | şikâyet etmek | ziņot (policijai) |
| J944772 | die Feuerwehr | B1 | itfaiye | ugunsdzēsēji |
| J707607 | okay | B1 | tamam | labi |
| J351441 | das Verkehrszeichen | B1 | trafik işareti | ceļa zīme |
| J882102 | der Mieter | B1 | kiracı | īrnieks |
| J384335 | der Hausmeister | B1 | kapıcı | apsaimniekotājs |
| J488449 | die Konkurrenz | B1 | rekabet | konkurence |
| J221382 | begeistert | B1 | coşkulu | sajūsmināts |
| J964359 | der Wirt | B1 | meyhaneci | krodzinieks |
| J388045 | die Kneipe | B1 | birahane | krogs |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J146153 | die Patrouille | B2 | devriye | patruļa |
| J557516 | besorgt | B2 | endişeli | norūpējies |
| J150650 | ausreden | B2 | sözünü bitirmek | izrunāties |
| J149296 | erstaunlich | B2 | şaşırtıcı | pārsteidzošs |
| J616800 | ansonsten | B2 | telefonu kapatmak | citādi |
| J301107 | benennen | B2 | adlandırmak | nosaukt |
| J642057 | zusammenhalten | B2 | birbirine destek olmak | turēties kopā |
| J728017 | aufbauen | B2 | kurmak | uzbūvēt |
| J298537 | der Hit | B2 | hit | hits |
| J298628 | hegen | B2 | beslemek | lolot |
| J680972 | vorgehen | B2 | davranmak | rīkoties |
| J435517 | das Kokain | B2 | kokain | kokaīns |
| J403350 | der/das Tattoo | B2 | dövme | tetovējums |
| J988400 | sicherstellen | B2 | sağlamak | nodrošināt |
| J940279 | der Single | B2 | bekâr | neprecēts cilvēks |
| J341732 | die Phase | B2 | aşama | fāze |
| J861487 | einzigartig | B2 | eşsiz • unikāls | unikāls |
| J393961 | hurra | B2 | yaşasın | urā |
| J188726 | engagieren | B2 | tutmak | angažēt |
| J667645 | das Set | B2 | set | komplekts |
| J857559 | simpel | B2 | basit | vienkāršs |
| J913655 | irisch | B2 | İrlanda | īru |
| J783559 | erstmal | B2 | önce | vispirms |
| J294001 | stellvertretend | B2 | vekil | vietnieka |
| J777313 | der Berliner | B2 | Berlinli | berlīnietis |
| J564878 | hiermit | B2 | işbu | ar šo |
| J179134 | anvertrauen | B2 | emanet etmek | uzticēt |
| J202662 | verstorben | B2 | verstorben | miris |
| J807326 | die Witwe | B2 | dul | atraitne |
| J163802 | der Butler | B2 | uşak | sulainis |
| J794735 | soweit | B2 | olduğu kadarıyla | ciktāl |
| J891143 | der Gouverneur | B2 | vali | gubernators |
| J400361 | das Komitee | B2 | komite | komiteja |
| J197635 | der Teenager | B2 | genç | pusaudzis |
| J598866 | der Scherz | B2 | şaka | joks |
| J966349 | die Rakete | B2 | roket | raķete |
| J696436 | voreilig | B2 | aceleci | pārsteidzīgs |
| J895557 | die Sirene | B2 | siren | sirēna |
| J484615 | das Nickerchen | B2 | şekerleme | snauda |
| J596625 | der Ausbruch | B2 | firar • izlaušanās | izlaušanās |
| J205595 | der Raub | B2 | soygun | laupīšana |
| J218742 | anspannen | B2 | germek | sasprindzināt |
| J802874 | der Verlass | B2 | güvenilirlik | paļaušanās |
| J247064 | ausstehen | B2 | katlanmak | ciest |
| J709563 | verschonen | B2 | esirgemek | saudzēt |
| J514527 | ausbrechen | B2 | firar etmek | izbēgt |
| J513853 | katholisch | B2 | Katolik | katolisks |
| J310439 | die Villa | B2 | villa | villa |
| J295064 | irgendjemand | B2 | herhangi biri | kāds |
| J258688 | einbringen | B2 | getirmek | ienest |
| J483700 | mitbekommen | B2 | fark etmek | uztvert |
| J182109 | zurecht | B2 | haklı olarak | pareizi |
| J715224 | zufolge | B2 | göre | saskaņā ar |
| J480672 | entgehen | B2 | kaçmak | izvairīties |
| J551854 | obdachlos | B2 | evsiz | bezpajumtnieks |
| J922017 | der Farmer | B2 | çiftçi | fermeris |
| J864740 | sicherlich | B2 | elbette | noteikti |
| J981993 | hiervon | B2 | bundan | no šī |
| J523438 | aushalten | B2 | dayanmak | izturēt |
| J700417 | der Coach | B2 | antrenör | treneris |
| J496239 | das Geschrei | B2 | bağırış | kliegšana |
| J946125 | stattdessen | B2 | bunun yerine | tā vietā |
| J850051 | das Segel | B2 | yelken | bura |
| J904569 | der Bischof | B2 | piskopos | bīskaps |
| J699657 | krass | B2 | müthiş | krass |
| J484060 | klassisch | B2 | klasik | klasisks |
| J607317 | freigeben | B2 | serbest bırakmak | atbrīvot |
| J802320 | die Schublade | B2 | çekmece | atvilktne |
| J684081 | bluffen | B2 | blöf yapmak | blefot |
| J894930 | nachkommen | B2 | sonradan gelmek | nākt pakaļ |
| J973051 | eiskalt | B2 | buz gibi | ledusauksts |
| J981836 | bemerkenswert | B2 | dikkate değer | ievērojams |
| J270401 | der Applaus | B2 | alkış | aplausi |
| J692164 | die Predigt | B2 | vaaz | sprediķis |
| J903967 | der Eindringling | B2 | davetsiz misafir | iebrucējs |
| J738486 | das Tausend | B2 | bin | tūkstotis |
| J442275 | die Statue | B2 | heykel | statuja |
| J358455 | verbannen | B2 | sürgün etmek | izraidīt |
| J324246 | die Reichweite | B2 | menzil | sniedzamība |
| J786140 | der Bandit | B2 | haydut | bandīts |
| J111754 | auslassen | B2 | atlamak | izlaist |
| J651341 | hinlegen | B2 | yere koymak | nolikt |
| J699142 | beeindruckt | B2 | etkilenmiş | iespaidots |
| J334583 | auflegen | B2 | auflegen | nolikt klausuli |
| J692505 | die Flagge | B2 | bayrak | karogs |
| J822562 | wozu | B2 | ne için | kam |
| J710620 | der Baron | B2 | baron | barons |
| J455440 | der Ritter | B2 | şövalye | bruņinieks |
| J992068 | die Vision | B2 | vizyon | vīzija |
| J839338 | das Privileg | B2 | ayrıcalık | privilēģija |
| J994082 | die Fee | B2 | peri | feja |
| J181307 | aufwecken | B2 | uyandırmak | pamodināt |
| J285579 | griechisch | B2 | Yunan | grieķu |
| J229635 | ausrasten | B2 | kontrolünü kaybetmek | zaudēt savaldību |
| J118159 | heulen | B2 | ağlamak | raudāt |
| J144744 | das Kompliment | B2 | iltifat | kompliments |
| J407469 | das Biest | B2 | canavar | zvērs |
| J746711 | immerhin | B2 | yine de | tomēr |
| J938481 | spendieren | B2 | ısmarlamak | izmaksāt |
| J428981 | die Dankbarkeit | B2 | minnettarlık | pateicība |
| J946916 | der Krach | B2 | Krach | troksnis |
| J415435 | bewusstlos | B2 | baygın | bezsamaņā |
| J709550 | riskant | B2 | riskli | riskants |
| J324895 | bedauerlich | B2 | üzücü | nožēlojams |
| J544518 | der Klient | B2 | müşteri | klients |
| J623334 | die Legende | B2 | efsane | leģenda |
| J415554 | der Knecht | B2 | uşak | kalps |
| J627681 | weitergeben | B2 | aktarmak | nodot tālāk |
| J682487 | womit | B2 | neyle | ar ko |
| J379108 | andermal | B2 | andermal | citreiz |
| J186346 | verfehlen | B2 | ıskalamak | netrāpīt |
| J278042 | die Liga | B2 | lig | līga |
| J222571 | der Stopp | B2 | dur | stop |
| J373401 | logisch | B2 | mantıklı | loģisks |
| J508888 | piepen | B2 | bip sesi çıkarmak | pīkstēt |
| J342208 | der Kater | B2 | erkek kedi | runcis |
| J218010 | bunkern | B2 | stoklamak | uzkrāt |
| J537403 | der/das Safe | B2 | kasa | seifs |
| J645160 | der Samurai | B2 | samuray | samurajs |
| J802104 | das Klo | B2 | tuvalet | tualete |
| J537370 | der Kommissar | B2 | komiser | komisārs |
| J817843 | ausliefern | B2 | teslim etmek | izdot |
| J820058 | die Kutsche | B2 | fayton | kariete |
| J601238 | das Casino | B2 | kumarhane | kazino |
| J892475 | der Ermittler | B2 | müfettiş | izmeklētājs |
| J330849 | das Outfit | B2 | kıyafet | tērps |
| J561933 | hinbringen | B2 | götürmek | aiznest |
| J433458 | heutzutage | B2 | günümüzde | mūsdienās |
| J300160 | bestens | B2 | çok iyi | vislabāk |
| J472922 | die Suche | B2 | arama | meklēšana |
| J428457 | der Herzinfarkt | B2 | kalp krizi | infarkts |
| J339042 | entspannen | B2 | rahatlamak | atslābināties |
| J609700 | der Besitz | B2 | mülk | īpašums |
| J598637 | die Sicht | B2 | görüş | redzamība |
| J659746 | hinfahren | B2 | oraya gitmek | aizbraukt turp |
| J399180 | kreischen | B2 | çığlık atmak | spiegt |
| J526357 | der Psychopath | B2 | psikopat | psihopāts |
| J991133 | die Staffel | B2 | sezon | sezona (seriāla) |
| J740549 | plagen | B2 | eziyet etmek | mocīt |
| J744429 | der Reiz | B2 | çekicilik | pievilcība |
| J472400 | sichergehen | B2 | emin olmak | pārliecināties |
| J312463 | das Schwert | B2 | kılıç | zobens |
| J752168 | der Impuls | B2 | dürtü | impulss |
| J414030 | der Standort | B2 | konum | atrašanās vieta |
| J682362 | der Tempel | B2 | tapınak | templis |
| J137407 | definieren | B2 | tanımlamak | definēt |
| J994283 | der Zwang | B2 | zorlama | piespiešana |
| J851732 | vielmals | B2 | çok | daudzkārt |
| J200879 | der Look | B2 | görünüm | izskats |
| J115145 | das Angesicht | B2 | yüz | seja |
| J961520 | absehen | B2 | öngörmek | paredzēt |
| J781053 | infrage | B2 | söz konusu | apšaubāms |
| J403665 | englisch | B2 | İngiliz | angļu |
| J712103 | der Wal | B2 | balina | valis |
| J387584 | der Deal | B2 | anlaşma | darījums |
| J334048 | der Scherz | B2 | Scherz | joks |
| J718729 | West | B2 | batı | rietumi |
| J193337 | psychisch | B2 | ruhsal | psihisks |
| J121870 | anfahren | B2 | çarpmak | uzbraukt |
| J206592 | der/das Kilo | B2 | kilo | kilograms |
| J789020 | zur | B2 | -e doğru | uz (zu + der) |
| J524842 | elektronisch | B2 | elektronik | elektronisks |
| J325355 | das Timing | B2 | zamanlama | laika izvēle |
| J404863 | das Experiment | B2 | deney | eksperiments |
| J794264 | involvieren | B2 | dahil etmek | iesaistīt |
| J196477 | der Zivilist | B2 | sivil | civiliedzīvotājs |
| J545556 | der/das Alien | B2 | uzaylı | citplanētietis |
| J945913 | die Prinzessin | B2 | prenses | princese |
| J862405 | die Nachbarschaft | B2 | komşuluk | apkaime |
| J960399 | vorgeben | B2 | numara yapmak | izlikties |
| J251391 | dahinter | B2 | arkasında | aiz tā |
| J939321 | ausdenken | B2 | uydurmak | izdomāt |
| J702450 | betteln | B2 | dilenmek | ubagot |
| J577467 | der Abzug | B2 | kesinti | atvilkšana |
| J590042 | wiehern | B2 | kişnemek | zviegt |
| J630567 | die Munition | B2 | cephane | munīcija |
| J917272 | erstklassig | B2 | birinci sınıf | pirmklasīgs |
| J711466 | ticken | B2 | salmak | tikšķēt |
| J554911 | der Football | B2 | Football | amerikāņu futbols |
| J213313 | schnallen | B2 | kavramak | saprast (sarunvalodā) |
| J704032 | die Wut | B2 | öfke | niknums |
| J342882 | worauf | B2 | neye | uz ko |
| J696790 | weggehen | B2 | gitmek | aiziet |
| J763724 | verfluchen | B2 | lanetlemek | nolādēt |
| J671794 | dran | B2 | sırası gelmiş | klāt |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J668713 | der Flecken | B2 | leke | traips |
| J712868 | infizieren | B2 | enfekte etmek | inficēt |
| J863982 | wimmern | B2 | inlemek | vaidēt |
| J208502 | die Enge | B2 | darlık | šaurība |
| J435762 | das Motiv | B2 | güdü | motīvs |
| J822028 | der Charme | B2 | çekicilik | šarms |
| J536568 | der Teufel | B2 | şeytan | velns |
| J824344 | die Korrektur | B2 | düzeltme | labojums |
| J702059 | die Suite | B2 | süit | luksusnumurs |
| J173124 | weitermachen | B2 | devam etmek | turpināt |
| J519846 | beschneiden | B2 | budamak | apgriezt |
| J299859 | britisch | B2 | İngiliz | britu |
| J279175 | der Komplize | B2 | suç ortağı | līdzdalībnieks |
| J670412 | die Emotion | B2 | duygu | emocija |
| J265228 | der Schuft | B2 | alçak | nelietis |
| J984183 | reinlassen | B2 | içeri almak | ielaist |
| J681419 | beichten | B2 | günah çıkarmak | izsūdzēt grēkus |
| J563020 | arabisch | B2 | arabisch | arābu |
| J897131 | abhauen | B2 | kaçmak | aizlaisties |
| J591741 | der Thron | B2 | taht | tronis |
| J743527 | verstorben | B2 | vefat etmiş | miris |
| J957501 | schwindlig | B2 | başı dönen | reibonīgs |
| J479543 | mies | B2 | berbat | slikts |
| J996346 | der Jeep | B2 | cip | džips |
| J604042 | die Abreise | B2 | hareket | aizbraukšana |
| J205441 | arabisch | B2 | Arap | arābu |
| J342527 | mexikanisch | B2 | Meksika | meksikāņu |
| J612278 | quietschen | B2 | gıcırdamak | čīkstēt |
| J455365 | der Junior | B2 | genç | juniors |
| J129562 | massiv | B2 | masif | masīvs |
| J323476 | hierbleiben | B2 | burada kalmak | palikt šeit |
| J899455 | hierbei | B2 | bu durumda | pie tam |
| J579934 | kichern | B2 | kıkırdamak | ķiķināt |
| J133727 | die Geisel | B2 | rehine | ķīlnieks |
| J865459 | durchgeknallt | B2 | kafayı yemiş | sajucis |
| J612763 | definitiv | B2 | kesinlikle | noteikti |
| J276509 | das Archiv | B2 | arşiv | arhīvs |
| J510258 | der Zentimeter | B2 | santimetre | centimetrs |
| J665899 | nirgendwohin | B2 | hiçbir yere | nekur |
| J511163 | hingehen | B2 | oraya gitmek | aiziet turp |
| J343512 | exzellent | B2 | mükemmel | izcils |
| J672300 | vertreiben | B2 | kovmak | padzīt |
| J208112 | pur | B2 | saf | tīrs |
| J220747 | die Meile | B2 | mil | jūdze |
| J267852 | woraus | B2 | neden | no kā |
| J890674 | der Wolf | B2 | kurt | vilks |
| J519076 | der Liebhaber | B2 | sevgili | mīlētājs |
| J246719 | die Halluzination | B2 | halüsinasyon | halucinācija |
| J874936 | die Wanze | B2 | tahtakurusu | blakts |
| J315131 | die Ranch | B2 | çiftlik | rančo |
| J612627 | vermasseln | B2 | berbat etmek | sabojāt |
| J321701 | die Pasta | B2 | Pasta | pasta (makaroni) |
| J232529 | verhungern | B2 | açlıktan ölmek | nomirt badā |
| J998275 | die Uhrzeit | B2 | saat | pulksteņa laiks |
| J209779 | die Lektion | B2 | ders | mācība |
| J447360 | die Substanz | B2 | madde | viela |
| J573292 | untergehen | B2 | batmak | nogrimt |
| J796769 | hierhin | B2 | buraya | šurp |
| J677655 | die Folter | B2 | Folter | spīdzināšana |
| J426946 | pennen | B2 | uyumak | gulēt (sarunvalodā) |
| J667140 | der Therapeut | B2 | terapist | terapeits |
| J840476 | irgend | B2 | herhangi | kaut |
| J396922 | unfassbar | B2 | inanılmaz | neaptverams |
| J573277 | vorsprechen | B2 | seçmelere katılmak | noklausīties (aktierim) |
| J870100 | flirten | B2 | flört etmek | flirtēt |
| J627721 | der Sektor | B2 | sektör | sektors |
| J695963 | andermal | B2 | başka zaman | citreiz |
| J934284 | igitt | B2 | iğrenç | fui |
| J826803 | durchsuchen | B2 | aramak | pārmeklēt |
| J335750 | wiederhaben | B2 | geri almak | dabūt atpakaļ |
| J138327 | stundenlang | B2 | saatlerce | stundām ilgi |
| J983029 | der Jude | B2 | Yahudi | ebrejs |
| J406795 | die Kommode | B2 | şifonyer | kumode |
| J415539 | moralisch | B2 | ahlaki | morāls |
| J715992 | fernhalten | B2 | uzak tutmak | turēt pa gabalu |
| J886284 | abwischen | B2 | silmek | noslaucīt |
| J407482 | die Zivilisation | B2 | medeniyet | civilizācija |
| J553792 | der Drink | B2 | içki | dzēriens |
| J574879 | der Henker | B2 | cellat | bende |
| J394062 | die Galaxie | B2 | galaksi | galaktika |
| J984538 | bewusstlos | B2 | baygın • bezsamaņā | bezsamaņā |
| J980986 | die Logik | B2 | mantık | loģika |
| J682918 | der Produzent | B2 | yapımcı | producents |
| J650557 | die Mutti | B2 | anneciğim | mammīte |
| J168086 | deaktivieren | B2 | frekans | deaktivizēt |
| J609758 | der Chauffeur | B2 | şoför | šoferis |
| J674800 | der Herzog | B2 | dük | hercogs |
| J309277 | drunter | B2 | altında | apakšā |
| J391453 | anonym | B2 | anonim | anonīms |
| J917267 | die Info | B2 | bilgi | informācija |
| J256909 | anschreien | B2 | bağırmak | uzkliegt |
| J558542 | der Papa | B2 | baba | tētis |
| J306921 | offensichtlich | B2 | belli ki | acīmredzami |
| J512980 | der Anfall | B2 | depresyon | lēkme |
| J432760 | zukommen | B2 | yaklaşmak | tuvoties |
| J996624 | der Gewinner | B2 | kazanan | uzvarētājs |
| J220960 | taugen | B2 | işe yaramak | derēt |
| J332068 | das Pony | B2 | midilli | ponijs |
| J331660 | vorerst | B2 | şimdilik | pagaidām |
| J809972 | der Football | B2 | Amerikan futbolu | amerikāņu futbols |
| J142954 | profitieren | B2 | yararlanmak | gūt labumu |
| J376962 | rauskommen | B2 | dışarı çıkmak | iznākt ārā |
| J257633 | der Sultan | B2 | sultan | sultāns |
| J837977 | aktivieren | B2 | etkinleştirmek | aktivizēt |
| J534197 | technisch | B2 | teknik | tehnisks |
| J911812 | der Schurke | B2 | kötü adam | nelietis |
| J163738 | der Kaiser | B2 | imparator | ķeizars |
| J108193 | das Turnier | B2 | turnuva | turnīrs |
| J536403 | die Option | B2 | seçenek | iespēja |
| J290817 | der Freak | B2 | ucube | dīvainis |
| J499669 | ausrauben | B2 | soymak | aplaupīt |
| J566034 | das Medium | B2 | medyum | medijs |
| J674395 | die Mama | B2 | anne | mamma |
| J241855 | der Kram | B2 | ıvır zıvır | krāmi |
| J504029 | die Frequenz | B2 | frekans | frekvence |
| J990558 | der Yankee | B2 | Yanki | jenkijs |
| J665274 | der Herrscher | B2 | hükümdar | valdnieks |
| J592538 | der Master | B2 | yüksek lisans | maģistra grāds |
| J660518 | die Wende | B2 | dönüm noktası | pagrieziens |
| J650566 | vorwerfen | B2 | suçlamak | pārmest |
| J445759 | das Quartier | B2 | konaklama yeri | mītne |
| J578406 | das Zeug | B2 | şey | lietas |
| J812940 | wegkommen | B2 | kurtulmak | tikt prom |
| J533292 | runterkommen | B2 | aşağı inmek | nokāpt lejā |
| J338500 | spirituell | B2 | manevi | garīgs |
| J398955 | die Perle | B2 | inci • pērle | pērle |
| J227849 | neidisch | B2 | kıskanç | skaudīgs |
| J152379 | klarmachen | B2 | açıklamak | izskaidrot |
| J489374 | ducken | B2 | eğilmek | pieliekties |
| J110027 | anheuern | B2 | işe almak | nolīgt |
| J570183 | recherchieren | B2 | araştırmak | pētīt |
| J721585 | medizinisch | B2 | tıbbi | medicīnisks |
| J575527 | diesmal | B2 | bu sefer | šoreiz |
| J953912 | der Whisky | B2 | viski | viskijs |
| J922832 | beinhalten | B2 | içermek | ietvert |
| J284004 | charmant | B2 | çekici | burvīgs |
| J649038 | rauslassen | B2 | dışarı salmak | izlaist ārā |
| J475244 | der Feigling | B2 | korkak | gļēvulis |
| J659340 | primitiv | B2 | ilkel | primitīvs |
| J744478 | die Bande | B2 | çete | banda |
| J306239 | lesbisch | B2 | lezbiyen | lesbisks |
| J811428 | rammen | B2 | çarpmak | ietriekties |
| J795431 | widerstehen | B2 | direnmek | pretoties |
| J139056 | rummachen | B2 | sevişmek | skūpstīties |
| J657390 | der Tower | B2 | kontrol kulesi | vadības tornis |
| J123487 | losgehen | B2 | başlamak | sākties |
| J799111 | schnappen | B2 | kapmak | sagrābt |
| J868497 | albern | B2 | saçma | muļķīgs |
| J826046 | wollen | B2 | istemek | gribēt |
| J718466 | der Anblick | B2 | manzara | skats |
| J278856 | das Exemplar | B2 | nüsha | eksemplārs |
| J620508 | durchdrehen | B2 | çıldırmak | zaudēt savaldību |
| J793398 | der Hintern | B2 | popo | dibens |
| J393965 | hoffnungslos | B2 | umutsuz | bezcerīgs |
| J296016 | der Krieger | B2 | savaşçı | karotājs |
| J301779 | der Knabe | B2 | oğlan | zēns |
| J130667 | der Nachtisch | B2 | tatlı | deserts |
| J749704 | bewaffnen | B2 | silahlandırmak | apbruņot |
| J629271 | christlich | B2 | Hristiyan | kristīgs |
| J463949 | verleihen | B2 | ödünç vermek | aizdot |
| J682970 | nachsehen | B2 | kontrol etmek | pārbaudīt |
| J955279 | der Prinz | B2 | prens | princis |
| J451818 | anfassen | B2 | dokunmak | pieskarties |
| J326567 | der Mythos | B2 | mit | mīts |
| J146551 | der Orden | B2 | nişan | ordenis |
| J568667 | der Geier | B2 | akbaba | grifs |
| J673272 | der Abdruck | B2 | iz | nospiedums |
| J890344 | der Status | B2 | statü | statuss |
| J500484 | lutschen | B2 | emmek | sūkāt |
| J212176 | das Profil | B2 | profil | profils |
| J963532 | ansetzen | B2 | belirlemek | noteikt (laiku) |
| J989731 | vorfahren | B2 | önüne yanaşmak | piebraukt |
| J702605 | der Spion | B2 | casus | spiegs |
| J180312 | wegschicken | B2 | göndermek | aizsūtīt prom |
| J361990 | die Dimension | B2 | boyut | dimensija |
| J533355 | der Trank | B2 | iksir | dzēriens |
| J683374 | schnattern | B2 | gevezelik etmek | pļāpāt |
| J906438 | die Klippe | B2 | uçurum | klints |
| J284371 | quasi | B2 | adeta | tā teikt |
| J762690 | mitfahren | B2 | birlikte gitmek | braukt līdzi |
| J316231 | keineswegs | B2 | asla | nekādā ziņā |
| J212517 | runter | B2 | aşağı | lejā |
| J653051 | erschaffen | B2 | yaratmak | radīt |
| J397783 | der Senator | B2 | senatör | senators |
| J806317 | die Perspektive | B2 | perspektif | perspektīva |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J384715 | der Abgeordneter | B2 | milletvekili | deputāts |
| J527825 | mitspielen | B2 | oyuna katılmak | spēlēt līdzi |
| J698593 | selbe | B2 | aynı | tas pats |
| J683516 | identisch | B2 | özdeş | identisks |
| J709075 | irgendwer | B2 | birisi | kāds |
| J213197 | der Euro | B2 | uyumak | eiro |
| J934012 | kontaktieren | B2 | iletişime geçmek | sazināties |
| J940866 | das Mail | B2 | e-posta | e-pasts |
| J231118 | schubsen | B2 | itmek | pagrūst |
| J861076 | der Leutnant | B2 | teğmen | leitnants |
| J908819 | der Mandant | B2 | müvekkil | klients (advokāta) |
| J886496 | die Drohne | B2 | insansız hava aracı | drons |
| J796345 | herausfinden | B2 | öğrenmek | noskaidrot |
| J976177 | aufdecken | B2 | ortaya çıkarmak | atklāt |
| J452133 | beim | B2 | -in yanında | pie (bei + dem) |
| J235445 | der Japaner | B2 | Japon | japānis |
| J217630 | professionell | B2 | profesyonel | profesionāls |
| J818507 | der Angreifer | B2 | saldırgan | uzbrucējs |
| J664599 | der Assistent | B2 | asistan | asistents |
| J451204 | weiterleben | B2 | weiterleben | dzīvot tālāk |
| J135961 | zusammenbrechen | B2 | çökmek | sabrukt |
| J802900 | hinterlassen | B2 | bırakmak | atstāt |
| J237781 | flehen | B2 | yalvarmak | lūgties |
| J799873 | schmuggeln | B2 | kaçakçılık yapmak | kontrabandēt |
| J584333 | die Mission | B2 | görev | misija |
| J488016 | die Heiligkeit | B2 | kutsallık | svētums |
| J600534 | adoptieren | B2 | evlat edinmek | adoptēt |
| J918525 | die Magd | B2 | hizmetçi kadın | kalpone |
| J668875 | dreckig | B2 | kirli | netīrs |
| J154543 | der Wahnsinn | B2 | delilik | neprāts |
| J739711 | weiterleben | B2 | yaşamaya devam etmek | dzīvot tālāk |
| J425371 | krachen | B2 | çatırdamak | brīkšķēt |
| J461412 | loswerden | B2 | kurtulmak | tikt vaļā |
| J307262 | einzigartig | B2 | eşsiz | unikāls |
| J913953 | ergehen | B2 | başına gelmek | klāties |
| J718537 | der/das Level | B2 | seviye | līmenis |
| J767378 | auftreiben | B2 | bulmak | sadabūt |
| J455828 | magisch | B2 | büyülü | maģisks |
| J532033 | sacht | B2 | yavaşça | viegli |
| J668059 | evakuieren | B2 | tahliye etmek | evakuēt |
| J423029 | schmuggeln | B2 | kaçakçılık yapmak • kontrabandēt | kontrabandēt |
| J923083 | keinerlei | B2 | hiçbir | nekāds |
| J320232 | vergraben | B2 | gömmek | aprakt |
| J908336 | angucken | B2 | bakmak | apskatīt |
| J920283 | wegwerfen | B2 | atmak | izmest |
| J714691 | physisch | B2 | fiziksel | fizisks |
| J300658 | der Amerikaner | B2 | Amerikalı | amerikānis |
| J992556 | einmalig | B2 | tek seferlik | vienreizējs |
| J895004 | der Clown | B2 | palyaço | klauns |
| J928485 | auffliegen | B2 | ortaya çıkmak | tikt atklātam |
| J319078 | durchstehen | B2 | atlatmak | izturēt |
| J580937 | der Teddy | B2 | oyuncak ayı | rotaļu lācītis |
| J511384 | die Kompanie | B2 | bölük | rota |
| J424938 | der Revolver | B2 | tabanca | revolveris |
| J986970 | der Zugriff | B2 | erişim | piekļuve |
| J832395 | hinkommen | B2 | oraya varmak | nokļūt |
| J648933 | schiefgehen | B2 | ters gitmek | neizdoties |
| J687124 | aufbringen | B2 | toplamak | sagādāt |
| J699443 | die Autopsie | B2 | otopsi | autopsija |
| J551557 | mittlerweile | B2 | bu arada | pa to laiku |
| J220341 | armselig | B2 | acınası | nožēlojams |
| J338780 | das Pfund | B2 | sterlin | mārciņa |
| J132499 | vorbeikommen | B2 | uğramak | iegriezties |
| J541136 | verloren | B2 | kayıp | pazudis |
| J902194 | das Schicksal | B2 | kader | liktenis |
| J960722 | die Ehrlichkeit | B2 | dürüstlük | godīgums |
| J909970 | ausrasten | B2 | kontrolünü kaybetmek • zaudēt savaldību | zaudēt savaldību |
| J128209 | weiterhin | B2 | hâlâ | arī turpmāk |
| J107330 | die Unschuld | B2 | masumiyet | nevainība |
| J900070 | drauf | B2 | üstünde | virsū |
| J709392 | vorbeischauen | B2 | uğramak | ienākt ciemos |
| J564299 | programmieren | B2 | programlamak | programmēt |
| J614140 | dramatisch | B2 | dramatik | dramatisks |
| J160331 | die Wurzel | B2 | kök | sakne |
| J155604 | das Gebiss | B2 | dişler | zobi |
| J497980 | der Pirat | B2 | korsan | pirāts |
| J408419 | betreten | B2 | girmek | ieiet |
| J333658 | kooperieren | B2 | işbirliği yapmak | sadarboties |
| J439606 | der Tiger | B2 | kaplan | tīģeris |
| J873773 | das Motel | B2 | motel | motelis |
| J323765 | erstechen | B2 | bıçaklayarak öldürmek | nodurt |
| J902341 | jedermann | B2 | herkes | ikviens |
| J621925 | hilfreich | B2 | yararlı | noderīgs |
| J843659 | der Zauberer | B2 | büyücü | burvis |
| J857921 | herumlaufen | B2 | dolaşmak | staigāt apkārt |
| J355126 | der Bock | B2 | teke | āzis |
| J350886 | unterliegen | B2 | yenilmek • zaudēt | zaudēt |
| J349342 | die Wirklichkeit | B2 | gerçeklik | īstenība |
| J633597 | aufsuchen | B2 | ziyaret etmek | apmeklēt |
| J953350 | das Meeting | B2 | toplantı | sanāksme |
| J887704 | die Story | B2 | hikâye | stāsts |
| J922194 | ausrechnen | B2 | hesaplamak | aprēķināt |
| J690655 | der Fang | B2 | av | loms |
| J541701 | das Wrack | B2 | enkaz | vraks |
| J607027 | das Anzeichen | B2 | belirti | pazīme |
| J897078 | reinziehen | B2 | içeri çekmek | ievilkt |
| J795820 | ausleihen | B2 | ödünç almak | aizņemties |
| J741708 | wiedererkennen | B2 | tanımak | atpazīt |
| J883977 | auftauchen | B2 | ortaya çıkmak | parādīties |
| J727095 | japanisch | B2 | Japon | japāņu |
| J922234 | hinkriegen | B2 | becermek | padarīt |
| J647506 | irgendetwas | B2 | herhangi bir şey | kaut kas |
| J211717 | der Cent | B2 | sent | cents |
| J130390 | gigantisch | B2 | devasa | gigantisks |
| J385584 | das Tagebuch | B2 | günlük | dienasgrāmata |
| J348364 | das Visier | B2 | nişangâh | tēmeklis |
| J282062 | hinweg | B2 | üzerinden | pāri |
| J107942 | die Zauberei | B2 | büyücülük | burvestība |
| J366826 | kommunizieren | B2 | iletişim kurmak | sazināties |
| J784832 | die Crew | B2 | mürettebat | apkalpe |
| J634048 | der Aufstand | B2 | ayaklanma | sacelšanās |
| J664612 | der Franzose | B2 | Fransız | francūzis |
| J159867 | misstrauisch | B2 | kuşkulu | neuzticīgs |
| J676515 | winzig | B2 | minicik | sīks |
| J900088 | der Alkoholiker | B2 | alkolik | alkoholiķis |
| J486790 | ermorden | B2 | öldürmek | noslepkavot |
| J152354 | nervig | B2 | sinir bozucu | kaitinošs |
| J878579 | derzeit | B2 | şu anda | pašlaik |
| J284394 | der Pool | B2 | havuz | baseins |
| J278990 | das Finale | B2 | final | fināls |
| J849318 | amerikanisch | B2 | Amerikan | amerikāņu |
| J386501 | das Monster | B2 | canavar | briesmonis |
| J811122 | nochmal | B2 | bir kez daha | vēlreiz |
| J344457 | der Herrgott | B2 | Tanrı | Dievs Kungs |
| J655238 | der Helikopter | B2 | helikopter | helikopters |
| J238642 | der Karton | B2 | karton kutu | kartona kaste |
| J873086 | kassieren | B2 | tahsil etmek | iekasēt |
| J116798 | zerbrechen | B2 | kırılmak | saplīst |
| J985657 | klauen | B2 | çalmak | zagt |
| J274444 | psychologisch | B2 | psikolojik | psiholoģisks |
| J301517 | rauskriegen | B2 | ortaya çıkarmak | izdibināt |
| J120460 | letztendlich | B2 | nihayetinde | galu galā |
| J140977 | ausflippen | B2 | çıldırmak | zaudēt savaldību |
| J851102 | naiv | B2 | saf | naivs |
| J369878 | einfangen | B2 | yakalamak | noķert |
| J246355 | antun | B2 | yapmak | nodarīt |
| J365949 | heikel | B2 | nazik | delikāts |
| J800192 | geheimnisvoll | B2 | gizemli | noslēpumains |
| J392553 | biologisch | B2 | biyolojik | bioloģisks |
| J841105 | die Melodie | B2 | melodi | melodija |
| J416224 | der Italiener | B2 | İtalyan | itālis |
| J230544 | auffangen | B2 | yakalamak | noķert |
| J545415 | zerrissen | B2 | yırtık | saplēsts |
| J513256 | hochgehen | B2 | patlamak | uzsprāgt |
| J345831 | der Bursche | B2 | delikanlı | puisis |
| J780617 | vormachen | B2 | göstermek | parādīt priekšā |
| J621724 | aufteilen | B2 | paylaştırmak | sadalīt |
| J153729 | zusammenarbeiten | B2 | işbirliği yapmak | sadarboties |
| J690501 | die Allianz | B2 | ittifak | alianse |
| J562752 | klappern | B2 | takırdamak | klabēt |
| J903036 | verdorben | B2 | bozulmuş | sabojāts |
| J579601 | der Informant | B2 | muhbir | informators |
| J435535 | hinrichten | B2 | idam etmek | sodīt ar nāvi |
| J543347 | der Zaun | B2 | çit | žogs |
| J553685 | beeindrucken | B2 | etkilemek | atstāt iespaidu |
| J743342 | unterliegen | B2 | yenilmek | zaudēt |
| J619499 | verflucht | B2 | lanetli | nolādēts |
| J117871 | der Knall | B2 | patlama | blīkšķis |
| J210388 | der Baseball | B2 | beyzbol | beisbols |
| J827874 | doof | B2 | salak | stulbs |
| J635516 | die Episode | B2 | bölüm | sērija |
| J300044 | die Formel | B2 | formül | formula |
| J956117 | der Astronaut | B2 | astronot | astronauts |
| J729648 | rumlaufen | B2 | dolaşmak | staigāt apkārt |
| J760730 | vergeben | B2 | affetmek | piedot |
| J553679 | herrje | B2 | aman Tanrım | ak vai |
| J347828 | der Euro | B2 | avro | eiro |
| J709228 | der Kommunist | B2 | komünist | komunists |
| J580233 | weitergehen | B2 | devam etmek | iet tālāk |
| J786280 | irgendjemand | B2 | irgendjemand | kāds |
| J498563 | ohnehin | B2 | zaten | tā kā tā |
| J957926 | widerfahren | B2 | başına gelmek | notikt (ar kādu) |
| J388789 | ausfindig | B2 | bulmak | atrodams (ausfindig machen) |
| J208982 | die Heirat | B2 | evlilik | laulības |
| J446923 | wovor | B2 | neyden | no kā |
| J364610 | unsichtbar | B2 | görünmez | neredzams |
| J792198 | fertigmachen | B2 | bitirmek | pabeigt |
| J620333 | der Riese | B2 | dev | milzis |
| J382598 | der Rebell | B2 | isyancı | dumpinieks |
| J932358 | der Spinner | B2 | kaçık | trakulis |
| J432793 | die Zeremonie | B2 | tören | ceremonija |
| J696101 | der Check | B2 | kontrol | pārbaude |
| J166803 | scannen | B2 | taramak | skenēt |
| J694766 | hierherkommen | B2 | buraya gelmek | atnākt šurp |
| J977013 | basieren | B2 | dayanmak | balstīties |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J857762 | der Altar | B2 | sunak | altāris |
| J802450 | verwunden | B2 | yaralamak | ievainot |
| J445512 | reichlich | B2 | bol | bagātīgs |
| J499115 | der Albtraum | B2 | kâbus | murgs |
| J223906 | ablaufen | B2 | geçmek | noritēt |
| J378166 | flippen | B2 | yazı tura atmak | uzsist (monētu) |
| J937942 | komplex | B2 | karmaşık | komplekss |
| J200564 | der Kardinal | B2 | kardinal | kardināls |
| J901977 | aufsteigen | B2 | yükselmek | pacelties |
| J942425 | ungern | B2 | isteksizce | negribīgi |
| J374338 | entschieden | B2 | kararlı | apņēmīgs |
| J865170 | der/das Dschungel | B2 | orman | džungļi |
| J277475 | davonlaufen | B2 | kaçmak | aizbēgt |
| J833841 | umlegen | B2 | yerini değiştirmek | nolikt (citādi) |
| J656847 | wovon | B2 | neyden | no kā |
| J468069 | die Karre | B2 | külüstür | vecs auto |
| J821503 | apropos | B2 | bu arada | starp citu |
| J121469 | der Hai | B2 | köpekbalığı | haizivs |
| J599248 | die Veranda | B2 | veranda | veranda |
| J747491 | die Website | B2 | web sitesi | tīmekļa vietne |
| J196781 | aufwachsen | B2 | büyümek | uzaugt |
| J379948 | provozieren | B2 | kışkırtmak | provocēt |
| J809882 | die Depression | B2 | depresyon | depresija |
| J618939 | das Ross | B2 | at | zirgs |
| J263213 | der Prophet | B2 | peygamber | pravietis |
| J831133 | die Ewigkeit | B2 | sonsuzluk | mūžība |
| J749223 | ticken | B2 | tik tak etmek | tikšķēt |
| J411857 | leidenschaftlich | B2 | tutkulu | kaislīgs |
| J640528 | weltweit | B2 | dünya çapında | pasaulē |
| J433452 | besagen | B2 | anlamına gelmek | nozīmēt |
| J457786 | der Inspektor | B2 | müfettiş | inspektors |
| J384105 | reingehen | B2 | içeri girmek | ieiet iekšā |
| J664031 | wissenschaftlich | B2 | bilimsel | zinātnisks |
| J553509 | erstellen | B2 | oluşturmak | izveidot |
| J821679 | beeindruckend | B2 | etkileyici | iespaidīgs |
| J717509 | heimkommen | B2 | eve gelmek | pārnākt mājās |
| J475054 | ausprobieren | B2 | denemek | izmēģināt |
| J701091 | der/das Radar | B2 | radar | radars |
| J968285 | der Diamant | B2 | elmas | dimants |
| J498516 | die Einsamkeit | B2 | yalnızlık | vientulība |
| J724049 | wovor | B2 | wovor | no kā |
| J926513 | der Cowboy | B2 | kovboy | kovbojs |
| J634834 | der Premierminister | B2 | başbakan | premjerministrs |
| J478801 | wehren | B2 | kendini savunmak | aizstāvēties |
| J290813 | der Anhang | B2 | ek | pielikums |
| J979082 | die Strategie | B2 | strateji | stratēģija |
| J911385 | wundervoll | B2 | harika | brīnišķīgs |
| J469612 | der Papa | B2 | muhbir | tētis |
| J188062 | davonkommen | B2 | paçayı kurtarmak | izsprukt |
| J874895 | ansonsten | B2 | aksi halde | citādi |
| J765864 | die Chemikalie | B2 | kimyasal | ķīmiska viela |
| J225011 | die Bestie | B2 | canavar | zvērs |
| J793703 | liebevoll | B2 | sevecen | mīlošs |
| J978744 | der Psychiater | B2 | psikiyatrist | psihiatrs |
| J963780 | die Kombination | B2 | kombinasyon | kombinācija |
| J156432 | weswegen | B2 | neden | kāpēc |
| J729485 | offenbaren | B2 | açığa vurmak | atklāt |
| J674829 | reinlegen | B2 | kandırmak | piemānīt |
| J967810 | russisch | B2 | Rus | krievu |
| J294244 | weglaufen | B2 | kaçmak | aizbēgt |
| J339867 | die Ressource | B2 | kaynak | resurss |
| J467862 | antreten | B2 | başlamak | stāties (amatā) |
| J847829 | benommen | B2 | sersemlemiş | apdullis |
| J239255 | wund | B2 | yara bere içinde | ievainots |
| J457153 | der Brite | B2 | İngiliz | brits |
| J480858 | der/das Shuttle | B2 | servis aracı | maršruta transports |
| J104497 | die Zigarre | B2 | puro | cigārs |
| J391653 | schwedisch | B2 | İsveç | zviedru |
| J749844 | der Ausbruch | B2 | firar | izlaušanās |
| J803460 | sehnen | B2 | özlem duymak | ilgoties |
| J913584 | woran | B2 | neye | pie kā |
| J341867 | ahnen | B2 | sezmek | nojaust |
| J601288 | besoffen | B2 | sarhoş | piedzēries |
| J363421 | fies | B2 | kötü | nejauks |
| J809433 | der Flieger | B2 | uçak | lidmašīna |
| J229528 | futtern | B2 | tıkınmak | ēst (sarunvalodā) |
| J983637 | verdecken | B2 | örtmek | aizsegt |
| J862229 | umbringen | B2 | öldürmek | nogalināt |
| J190293 | wegtreten | B2 | dağılmak | atkāpties |
| J708466 | die Pest | B2 | veba | mēris |
| J438378 | antik | B2 | antik | antīks |
| J293323 | der Wurm | B2 | solucan | tārps |
| J497086 | staatlich | B2 | devlet | valsts |
| J657486 | der Kommandant | B2 | komutan | komandieris |
| J905798 | herbringen | B2 | buraya getirmek | atnest šurp |
| J871277 | deaktivieren | B2 | devre dışı bırakmak | deaktivizēt |
| J296698 | der Priester | B2 | rahip | priesteris |
| J129162 | die Schenke | B2 | meyhane | krogs |
| J131330 | der Admiral | B2 | amiral | admirālis |
| J615872 | die Division | B2 | tümen | divīzija |
| J194724 | der Jet | B2 | jet | reaktīvā lidmašīna |
| J587790 | rausholen | B2 | çıkarmak | izvilkt ārā |
| J846515 | ihretwegen | B2 | onun yüzünden • viņas dēļ | viņas dēļ |
| J782243 | vornehm | B2 | kibar | cēls |
| J548774 | lausig | B2 | berbat | nožēlojams |
| J337242 | abgefahren | B2 | çılgın | traks (sarunvalodā) |
| J170004 | der Kumpel | B2 | kanka | draugs |
| J645499 | vereinen | B2 | birleştirmek | apvienot |
| J882692 | tragisch | B2 | trajik | traģisks |
| J509064 | woanders | B2 | başka yerde | kaut kur citur |
| J639939 | erneut | B2 | yeniden | atkal |
| J830852 | der Highway | B2 | otoyol | šoseja |
| J903488 | pervers | B2 | sapık | perverss |
| J507757 | der Pudel | B2 | kaniş | pūdelis |
| J205370 | das Budget | B2 | bütçe | budžets |
| J429844 | der Produzent | B2 | yapımcı • producents | producents |
| J347479 | klammern | B2 | sarılmak | pieķerties |
| J678054 | der Engel | B2 | melek | eņģelis |
| J125708 | die Pasta | B2 | makarna | pasta (makaroni) |
| J884561 | der Generator | B2 | jeneratör | ģenerators |
| J427315 | zehn | B2 | on | desmit |
| J821265 | die Kreatur | B2 | yaratık | radījums |
| J541514 | der Sensor | B2 | sensör | sensors |
| J533089 | auffinden | B2 | kimyasal | atrast |
| J516863 | der Anfall | B2 | nöbet | lēkme |
| J269636 | der Dollar | B2 | dolar | dolārs |
| J313749 | der Gestank | B2 | pis koku | smirdoņa |
| J425009 | loslegen | B2 | işe koyulmak | ķerties klāt |
| J242257 | pusten | B2 | üflemek | pūst |
| J832966 | einbauen | B2 | yerleştirmek | iebūvēt |
| J272559 | reinkommen | B2 | içeri girmek | ienākt |
| J289030 | beeindruckt | B2 | firar | iespaidots |
| J972243 | wiederkommen | B2 | geri gelmek | atnākt atpakaļ |
| J690183 | der Tumor | B2 | tümör | audzējs |
| J668302 | der Araber | B2 | Arap | arābs |
| J802952 | der Zwerg | B2 | cüce | rūķis |
| J500811 | verschaffen | B2 | sağlamak | sagādāt |
| J674359 | erstatten | B2 | geri ödemek | atlīdzināt |
| J191201 | talentiert | B2 | yetenekli | talantīgs |
| J539621 | das Motto | B2 | slogan | devīze |
| J313517 | der Abschaum | B2 | ayaktakımı | padibenes |
| J421481 | fesseln | B2 | bağlamak | sasiet |
| J513294 | bewirken | B2 | neden olmak | panākt |
| J574380 | das Attentat | B2 | suikast | atentāts |
| J414800 | bedrohlich | B2 | bedrohlich | draudīgs |
| J845750 | wiedergutmachen | B2 | telafi etmek | izlabot |
| J488114 | der Kurier | B2 | kurye | kurjers |
| J425290 | inspirieren | B2 | ilham vermek | iedvesmot |
| J775942 | das Anwesen | B2 | malikâne | muiža |
| J527060 | ruinieren | B2 | mahvetmek | sabojāt |
| J327807 | der Fluch | B2 | lanet | lāsts |
| J646929 | die Ausschau | B2 | gözetleme | raudzīšanās |
| J747548 | himmlisch | B2 | cennet gibi | debešķīgs |
| J380380 | hinsetzen | B2 | oturmak | apsēsties |
| J927831 | die Folter | B2 | işkence | spīdzināšana |
| J221328 | bereithalten | B2 | hazır tutmak | turēt gatavībā |
| J895935 | sexuell | B2 | cinsel | seksuāls |
| J415093 | besagen | B2 | fark etmek | nozīmēt |
| J882151 | ausnutzen | B2 | istismar etmek | izmantot |
| J829609 | der Trip | B2 | gezi | brauciens |
| J886751 | aufsetzen | B2 | takmak | uzlikt |
| J795309 | antun | B2 | antun | nodarīt |
| J771147 | die Mafia | B2 | mafya | mafija |
| J100039 | das Dynamit | B2 | dinamit | dinamīts |
| J451984 | der Chinese | B2 | Çinli | ķīnietis |
| J820531 | der Schwachsinn | B2 | saçmalık | muļķības |
| J639229 | die Auszeit | B2 | mola | pārtraukums |
| J357057 | zart | B2 | yumuşak | maigs |
| J796658 | das Dinner | B2 | akşam yemeği | vakariņas |
| J560896 | der Ranger | B2 | korucu | mežsargs |
| J967468 | der Segen | B2 | nimet | svētība |
| J808071 | der Sumpf | B2 | bataklık | purvs |
| J225739 | zuliebe | B2 | hatırı için | kāda labad |
| J811499 | der Graf | B2 | kont | grāfs |
| J419696 | der Dolch | B2 | hançer | duncis |
| J790295 | zuschlagen | B2 | vurmak | iesist |
| J424748 | der Champion | B2 | şampiyon | čempions |
| J375023 | eklig | B2 | iğrenç | pretīgs |
| J362073 | einjagen | B2 | salmak | iedvest (bailes) |
| J953514 | die Funktion | B2 | işlev | funkcija |
| J559062 | gigantisch | B2 | devasa • gigantisks | gigantisks |
| J741425 | anstatt | B2 | yerine | tā vietā |
| J613375 | das Universum | B2 | evren | Visums |
| J946572 | die Medaille | B2 | madalya | medaļa |
| J857969 | die Frequenz | B2 | nedeniyle | frekvence |
| J327256 | das Argument | B2 | argüman | arguments |
| J640621 | italienisch | B2 | İtalyan | itāļu |
| J460108 | der Knast | B2 | hapis | cietums |
| J178999 | hinsehen | B2 | bakmak | paskatīties |
| J468148 | verziehen | B2 | buruşturmak | saviebt (seju) |
| J698602 | wobei | B2 | bu sırada | pie kam |
| J740870 | der Diener | B2 | hizmetçi | kalps |
| J537242 | festnehmen | B2 | tutuklamak | aizturēt |
| J147073 | quitt | B2 | quitt | kvit |
| J120336 | das Echo | B2 | yankı | atbalss |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J339805 | die Version | B2 | sürüm | versija |
| J185214 | das Koma | B2 | koma | koma |
| J618666 | der Schwachkopf | B2 | ahmak | muļķis |
| J853520 | der Roboter | B2 | robot | robots |
| J508843 | der Vetter | B2 | kuzen | brālēns |
| J787034 | ihretwegen | B2 | onun yüzünden | viņas dēļ |
| J947991 | egoistisch | B2 | bencil | egoistisks |
| J886393 | registrieren | B2 | kaydetmek | reģistrēt |
| J117083 | das Zeug | B2 | Zeug | lietas |
| J457271 | die Trompete | B2 | trompet | trompete |
| J161486 | quitt | B2 | ödeşmiş | kvit |
| J712469 | das Halloween | B2 | Cadılar Bayramı | Helovīns |
| J244405 | der Boss | B2 | patron | boss |
| J941673 | auffinden | B2 | bulmak | atrast |
| J577798 | der Pfeil | B2 | ok | bulta |
| J313945 | segnen | B2 | kutsamak | svētīt |
| J313187 | geheimnisvoll | B2 | geheimnisvoll | noslēpumains |
| J655684 | das Ego | B2 | ego | ego |
| J386632 | homosexuell | B2 | eşcinsel | homoseksuāls |
| J635734 | genetisch | B2 | genetik | ģenētisks |
| J386527 | der Transporter | B2 | minibüs | furgons |
| J584127 | der Donut | B2 | donut | virtulis |
| J620263 | bedrohlich | B2 | tehditkâr | draudīgs |
| J935727 | rausgehen | B2 | dışarı çıkmak | iziet ārā |
| J228098 | wegnehmen | B2 | almak | atņemt |
| J260262 | anstarren | B2 | dik dik bakmak | blenzt |
| J887876 | die Perle | B2 | inci | pērle |
| J438868 | die Konzentration | B2 | konsantrasyon | koncentrēšanās |
| J201318 | pinkeln | B2 | çiş yapmak | čurāt |
| J219034 | der General | B2 | general | ģenerālis |
| J981205 | spanisch | B2 | İspanyol | spāņu |
| J259889 | auflegen | B2 | telefonu kapatmak | nolikt klausuli |
| J722200 | zueinander | B2 | birbirine | vienam pret otru |
| J637055 | durchziehen | B2 | sonuna kadar götürmek | novest līdz galam |
| J666371 | das Autogramm | B2 | imza | autogrāfs |
| J782634 | der Zauber | B2 | büyü | burvība |
| J251280 | aufgrund | B2 | nedeniyle | sakarā ar |
| J334119 | die Parade | B2 | geçit töreni | parāde |
| J175614 | abschneiden | B2 | kesmek | nogriezt |
| J324716 | aufbewahren | B2 | saklamak | glabāt |
| J540749 | anderthalb | B2 | bir buçuk | pusotra |
| J348257 | die Invasion | B2 | istila | iebrukums |
| J579994 | der Schwachsinn | B2 | Schwachsinn | muļķības |
| J836172 | aua | B2 | ay | ai |
| J675618 | chinesisch | B2 | Çin | ķīniešu |
| J542992 | nee | B2 | yok | nē |
| J160665 | der Marsch | B2 | yürüyüş | maršs |
| J279696 | ernennen | B2 | atamak | iecelt |
| J644822 | enorm | B2 | muazzam | milzīgs |
| J713008 | entfernt | B2 | uzak | attāls |
| J244793 | der Terrorist | B2 | terörist | terorists |
| J481119 | wonach | B2 | neye göre | pēc kā |
| J285415 | die Zelle | B2 | hücre | kamera |
| J774412 | eigenartig | B2 | tuhaf | savāds |
| J410723 | der Krach | B2 | gürültü | troksnis |
| J529960 | dastehen | B2 | orada durmak | stāvēt |
| J320296 | eingreifen | B2 | müdahale etmek | iejaukties |
| J469850 | hopp | B2 | hop | hop |
