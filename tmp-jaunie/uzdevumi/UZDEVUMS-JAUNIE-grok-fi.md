# UZDEVUMS: somu (FI) — jauno vārdu tulkojumu pārbaude

Tu esi Grok Cursor vidē. Izpildi pārbaudi pats (bez skriptiem, kas tulko). Rezultātu ieraksti repozitorijā failā
`tmp-jaunie/grok/fi.csv` (kolonnas id,verdikts,kategorija,piezime; viena rinda katram id; UTF-8, bez BOM),
izveido zaru un atver PR ar šo vienu failu. NEMAINI nevienu citu failu. PR netiks apvienots — tas ir tikai rezultātu nodošanai.

Tu palīdzi pārbaudīt vācu valodas mācību lietotnes datus: vācu vārda tulkojumu — SOMU (FI).
Katrā rindā: id, vācu vārds (ar artikulu), līmenis, tulkojums (ko lietotne rādīs) un latviešu nozīme (nozīmes orientieris: vācu vārdam var būt vairākas nozīmes; lietotne sākotnēji ir vācu–latviešu, tāpēc tulkojums seko TIEŠI latviešu nozīmei).
Nosaki, vai tulkojums ir PAREIZS, dabisks šīs valodas vārds šim vācu vārdam tieši tajā nozīmē, kādu norāda latviešu nozīme.
Lietotnes konvencija (NAV kļūda): Darbības vārds — 1. nenoteiksme (-a/-ä). Alternatīvas atdala „•”. Cita pareiza vācu vārda nozīme papildus latviešu nozīmei NAV kļūda. Tulkojums var būt arī sinonīms vai īsa frāze, ja vienvārda atbilsmes nav.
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
| J602306 | die Ehefrau | A1 | vaimo | sieva |
| J319462 | woher | A1 | mistä | no kurienes |
| J413139 | der/die Erwachsene | A1 | aikuinen | pieaugušais |
| J764557 | die Hausaufgabe | A1 | kotitehtävä | mājasdarbs |
| J274863 | die Durchsage | A1 | kuulutus kaiuttimista | paziņojums pa skaļruni |
| J373648 | wunderbar | A1 | ihana | brīnišķīgs |
| J459110 | die Freizeit | A1 | vapaa-aika | brīvais laiks |
| J417880 | geschlossen | A1 | suljettu | slēgts |
| J252661 | buchstabieren | A1 | tavata | nosaukt pa burtiem |
| J548051 | plus | A1 | plus | plus |
| J732536 | das Praktikum | A1 | harjoittelu | prakse |
| J874197 | aussehen | A1 | näyttää | izskatīties |
| J172682 | abfliegen | A1 | lentää pois | izlidot |
| J243494 | das Hobby | A1 | harrastus | hobijs |
| J302917 | das Wort | A1 | sõna | vārds |
| J241940 | der Hausmann | A1 | kotimies | mājsaimnieks |
| J604036 | kriegen | A1 | saada | dabūt |
| J966782 | das Ausland | A1 | ulkomaat | ārzemes |
| J843827 | überweisen | A1 | siirtää | pārskaitīt |
| J281165 | mitbringen | A1 | tuoda mukanaan | atnest līdzi |
| J550396 | der Ehemann | A1 | aviomies | vīrs |
| J958176 | ausfüllen | A1 | täyttää | aizpildīt |
| J172007 | die Fahrkarte | A1 | matkalippu | braukšanas biļete |
| J577060 | der Mexikaner | A1 | meksikolainen | meksikānis |
| J373169 | tschüss | A1 | moi | atā |
| J530591 | die Disco | A1 | disko | diskotēka |
| J397359 | die Entschuldigung | A1 | anteeksipyyntö | atvainošanās |
| J828678 | circa | A1 | noin | apmēram |
| J931925 | die Wohnung | A1 | asunto | dzīvoklis |
| J477506 | daneben | A1 | vieressä | blakus |
| J607620 | ausmachen | A1 | sammuttaa | izslēgt |
| J694391 | der Ausgang | A1 | uloskäynti | izeja |
| J273491 | der Opa | A1 | isoisä | vectētiņš |
| J315869 | die Papiere | A1 | paperit | dokumenti |
| J157164 | wohnen | A1 | asua | dzīvot |
| J381448 | später | A1 | myöhemmin | vēlāk |
| J760375 | möchten | A1 | haluta | vēlēties |
| J962506 | die Ansage | A1 | kuulutus | paziņojums |
| J770922 | die Durchsage | A1 | asunto | paziņojums pa skaļruni |
| J691139 | der Verkäufer | A1 | myyjä | pārdevējs |
| J249119 | wir | A1 | sukunimi | mēs |
| J184381 | minus | A1 | miinus | mīnus |
| J576359 | der Arbeitsplatz | A1 | työpaikka | darbavieta |
| J630609 | das Apartment | A1 | huoneisto | apartaments |
| J834972 | wir | A1 | me | mēs |
| J608966 | das Baby | A1 | vauva | zīdainis |
| J880813 | das Geburtsjahr | A1 | syntymävuosi | dzimšanas gads |
| J979350 | der Ausländer | A1 | ulkomaalainen | ārzemnieks |
| J750517 | man | A1 | ihminen | (vispārīgs teikuma priekšmets) |
| J871052 | geöffnet | A1 | avoinna | atvērts |
| J419317 | Deutschland | A1 | Saksa | Vācija |
| J708750 | wohin | A1 | minne | uz kurieni |
| J799780 | das Studium | A1 | opinnot | studijas |
| J167874 | das Wort | A1 | sana | vārds |
| J132602 | das Einzelzimmer | A1 | yhden hengen huone | vienvietīgs numurs |
| J870378 | der Finne | A1 | suomalainen | soms |
| J159316 | der Vermieter | A1 | vuokranantaja | izīrētājs |
| J782687 | Mexiko | A1 | Meksiko | Meksika |
| J139348 | danke | A1 | kiitos | paldies |
| J485830 | der Familienname | A1 | sukunimi | uzvārds |
| J875337 | das Doppelzimmer | A1 | kahden hengen huone | divvietīgs numurs |
| J264564 | zahlen | A1 | maksaa | maksāt |
| J290501 | der Geburtsort | A1 | syntymäpaikka | dzimšanas vieta |
| J102780 | die Woche | A1 | viikko | nedēļa |
| J446335 | der Ausflug | A1 | retki | ekskursija |
| J667747 | der/die Deutsche | A1 | saksalainen | vācietis |
| J431803 | später | A1 | hiljem | vēlāk |
| J745419 | die Zeitung | A1 | sanomalehti | avīze |
| J307009 | die Aussage | A1 | lausunto | apgalvojums |
| J965798 | ankreuzen | A1 | rastittaa | atzīmēt ar krustiņu |
| J517606 | der Türke | A1 | turkkilainen | turks |
| J421018 | der Test | A1 | testi | tests |
| J753560 | Finnland | A1 | Suomi | Somija |
| J641812 | hallo | A1 | hei | sveiki |
| J982520 | die Finnin | A1 | suomalainen nainen | soma |
| J306561 | die Praxis | A1 | vastaanotto | ārsta prakse |
| J622707 | einkaufen | A1 | käydä ostoksilla | iepirkties |
| J316522 | mitkommen | A1 | tulla mukaan | nākt līdzi |
| J631720 | das Frühjahr | A1 | kevät | pavasaris |
| J518048 | die Auskunft | A1 | tieto | uzziņa |
| J886204 | die Oma | A1 | isoäiti | vecmāmiņa |
| J505106 | das Fahrrad | A1 | polkupyörä | velosipēds |
| J310751 | duschen | A1 | käydä suihkussa | iet dušā |

## A2 — partija 01/01

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J169625 | surfen | A2 | surffata | sērfot |
| J126589 | ausruhen | A2 | levätä | atpūsties |
| J874273 | der Name | A2 | nimi | vārds (personas) |
| J532958 | die Verspätung | A2 | myöhästyminen | kavēšanās |
| J846729 | der Umzug | A2 | muutto | pārcelšanās |
| J883981 | der Hamburger | A2 | hampurilainen | hamburgers |
| J394368 | dienstags | A2 | tiistaisin | otrdienās |
| J848841 | luxemburgisch | A2 | luxemburgilainen | luksemburgiešu |
| J211210 | die Fundsachen | A2 | löytötavarat | atrastās mantas |
| J635709 | beantworten | A2 | luxemburgilainen | atbildēt |
| J781964 | Luxemburg | A2 | Luxemburg | Luksemburga |
| J173313 | der Angestellter | A2 | työntekijä | darbinieks |
| J913951 | mittwochs | A2 | keskiviikkoisin | trešdienās |
| J632441 | das Zentrum | A2 | keskusta | centrs |
| J323625 | der Club | A2 | kerho | klubs |
| J971634 | außer | A2 | paitsi | izņemot |
| J567423 | diskutieren | A2 | keskustella | diskutēt |
| J846310 | das Rezept | A2 | resepti | recepte |
| J586301 | die Kenntnisse | A2 | tiedot | zināšanas |
| J519829 | fantastisch | A2 | fantastinen | fantastisks |
| J817784 | die Süßigkeiten | A2 | makeiset | saldumi |
| J208106 | raus | A2 | ulos | ārā |
| J853647 | Österreich | A2 | Itävalta | Austrija |
| J719993 | vorher | A2 | aiemmin | iepriekš |
| J931564 | der Auszubildender | A2 | oppisopimusopiskelija | māceklis |
| J702061 | der Arbeitstag | A2 | työpäivä | darbdiena |
| J126892 | das Radio | A2 | radio | radio |
| J779399 | das Team | A2 | tiimi | komanda |
| J554328 | die Ahnung | A2 | aavistus | nojauta |
| J356065 | der Motorroller | A2 | skootteri | motorollers |
| J950354 | die Grippe | A2 | flunssa | gripa |
| J425849 | die Suppe | A2 | keitto | zupa |
| J501523 | die Geldbörse | A2 | lompakko | maks |
| J133758 | montags | A2 | maanantaisin | pirmdienās |
| J699442 | die Gabel | A2 | haarukka | dakša |
| J545264 | renovieren | A2 | remontoida | remontēt |
| J423439 | komisch | A2 | outo | dīvains |
| J636948 | ausgehen | A2 | lähteä ulos | iziet (izklaidēties) |
| J977202 | zeigen | A2 | näyttää | rādīt |
| J704990 | das Taschengeld | A2 | taskuraha | kabatas nauda |
| J853643 | viermal | A2 | neljä kertaa | četras reizes |
| J250101 | der/das Link | A2 | linkki | saite |
| J518311 | der Österreicher | A2 | itävaltalainen | austrietis |
| J349543 | der Zahn | A2 | hammas | zobs |
| J278289 | die Ermäßigung | A2 | alennus | atlaide |
| J443323 | das Quiz | A2 | tietovisa | viktorīna |
| J361715 | fotografieren | A2 | valokuvata | fotografēt |
| J574241 | der Polizist | A2 | poliisi | policists |
| J827332 | planen | A2 | suunnitella | plānot |
| J947280 | romantisch | A2 | romanttinen | romantisks |
| J535618 | der Mechaniker | A2 | mekaanikko | mehāniķis |
| J296910 | das Schlafzimmer | A2 | makuuhuone | guļamistaba |
| J975865 | nächste | A2 | seuraava | nākamais |
| J551719 | leidtun | A2 | olla pahoillaan | būt žēl |
| J545170 | als | A2 | kuin | kā |
| J819192 | der Wunsch | A2 | toive | vēlēšanās |
| J800518 | wirklich | A2 | todella | tiešām |
| J587575 | der Schweizer | A2 | sveitsiläinen | šveicietis |
| J826854 | die Zahl | A2 | luku | skaitlis |
| J412156 | kontrollieren | A2 | tarkistaa | pārbaudīt |
| J561328 | die Reinigung | A2 | pesula | ķīmiskā tīrītava |
| J243440 | schweizerisch | A2 | sveitsiläinen | šveiciešu |
| J695759 | der Fotoapparat | A2 | kamera | fotoaparāts |
| J557555 | sympathisch | A2 | sympaattinen | simpātisks |
| J217944 | preiswert | A2 | edullinen | izdevīgs |
| J289024 | der Krimi | A2 | dekkari | detektīvfilma |
| J320510 | das Projekt | A2 | projekti | projekts |
| J944264 | der Babysitter | A2 | lapsenvahti | aukle |
| J588594 | der Fahrplan | A2 | aikataulu | kustības saraksts |
| J206300 | online | A2 | verkossa | tiešsaistē |
| J283494 | aufregend | A2 | jännittävä | aizraujošs |
| J890249 | der Workshop | A2 | työpaja | darbnīca |
| J438872 | der Ehepartner | A2 | puoliso | laulātais draugs |
| J944867 | der Techniker | A2 | teknikko | tehniķis |
| J153441 | der Witz | A2 | vitsi | joks |
| J128951 | basteln | A2 | askarrella | meistarot |
| J565684 | super | A2 | mahtava | lielisks |
| J951513 | das Poster | A2 | juliste | plakāts |
| J933659 | die Nudel | A2 | nuudeli | nūdele |
| J178464 | die Ausbildung | A2 | koulutus | izglītība |
| J633605 | chatten | A2 | chattailla | čatot |
| J508050 | das Produkt | A2 | tuote | produkts |
| J598051 | die Baustelle | A2 | rakennustyömaa | būvlaukums |
| J610093 | witzig | A2 | hauska | asprātīgs |
| J287844 | der Zahn | A2 | hammas • zobs | zobs |
| J601272 | das Wohnzimmer | A2 | olohuone | dzīvojamā istaba |
| J721956 | der Wunsch | A2 | soov | vēlēšanās |
| J181982 | der Stadtplan | A2 | kaupungin kartta | pilsētas plāns |
| J328432 | nebenan | A2 | naapurissa | blakus |
| J244343 | das Zelt | A2 | teltta | telts |
| J123624 | der Zettel | A2 | lappu | zīmīte |
| J215053 | der Rundgang | A2 | kierros | apskates gājiens |
| J779350 | buchen | A2 | varata | rezervēt |
| J849500 | ausgeben | A2 | kuluttaa | tērēt |
| J218584 | Europa | A2 | Eurooppa | Eiropa |
| J452371 | wünschen | A2 | toivottaa | vēlēt |
| J220993 | die Wolke | A2 | pilvi | mākonis |
| J951776 | der Tipp | A2 | vinkki | padoms |
| J721647 | der Luxemburger | A2 | luxemburgilainen | luksemburgietis |
| J384236 | das Stockwerk | A2 | kerros | stāvs |
| J657353 | freitags | A2 | perjantaisin | piektdienās |
| J965613 | die Wurst | A2 | makkara | desa |
| J982944 | das Tablet | A2 | tabletti | planšetdators |
| J760787 | der Star | A2 | tähti | zvaigzne |
| J330869 | blöd | A2 | tyhmä | stulbs |
| J936514 | die Ampel | A2 | tiedot | luksofors |
| J208969 | hoffentlich | A2 | toivottavasti | cerams |
| J447143 | sportlich | A2 | urheilullinen | sportisks |
| J118133 | österreichisch | A2 | austria | austriešu |
| J719918 | vorn | A2 | edessä | priekšā |
| J404462 | der Supermarkt | A2 | supermarket | lielveikals |
| J335126 | die Ampel | A2 | liikennevalot | luksofors |
| J203393 | das Festival | A2 | festivaali | festivāls |
| J486381 | auspacken | A2 | purkaa | izsaiņot |
| J743877 | der/das Laptop | A2 | kannettava tietokone | klēpjdators |
| J721233 | typisch | A2 | tyypillinen | tipisks |
| J216874 | wenigstens | A2 | ainakin | vismaz |
| J348455 | der Handwerker | A2 | käsityöläinen | amatnieks |
| J212568 | donnerstags | A2 | torstaisin | ceturtdienās |
| J998244 | österreichisch | A2 | itävaltalainen | austriešu |
| J423477 | stressig | A2 | stressaava | saspringts |
| J956365 | der Sportplatz | A2 | urheilukenttä | sporta laukums |
| J503759 | das Konzert | A2 | konsertti | koncerts |
| J564546 | samstags | A2 | lauantaisin | sestdienās |
| J739038 | der Krankenpfleger | A2 | sairaanhoitaja | medbrālis |
| J301221 | beantworten | A2 | vastata | atbildēt |
| J757033 | der Winter | A2 | talvi | ziema |
| J291313 | der/das Blog | A2 | blogi | blogs |
| J656699 | beenden | A2 | lopettaa | pabeigt |
| J927609 | die Zeitschrift | A2 | aikakauslehti | žurnāls |
| J794816 | sonntags | A2 | sunnuntaisin | svētdienās |
| J933786 | der/das Laptop | A2 | kannettava tietokone • klēpjdators | klēpjdators |

## B1 — partija 01/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J144779 | ausreichen | B1 | riittää | pietikt |
| J888253 | der Elefant | B1 | norsu | zilonis |
| J594502 | der Pinguin | B1 | pingviini | pingvīns |
| J964679 | die Fitness | B1 | kuntoilu | fitness |
| J782486 | das Golfspiel | B1 | golfpeli | golfa spēle |
| J567393 | das Cola | B1 | kola | kola |
| J926835 | der Kunststoff | B1 | muovi | plastmasa |
| J486740 | der Rabatt | B1 | alennus | atlaide |
| J565882 | die Besprechung | B1 | palaveri | apspriede |
| J825398 | der Ukrainer | B1 | ukrainalainen | ukrainis |
| J877459 | die Überzeugung | B1 | vakaumus | pārliecība |
| J475778 | das Kraftfahrzeug | B1 | moottoriajoneuvo | mehāniskais transportlīdzeklis |
| J326029 | sämtliche | B1 | kaikki | visi |
| J694527 | die Übersetzung | B1 | käännös | tulkojums |
| J515528 | zahlreich | B1 | lukuisa | daudzi |
| J732609 | die Statistik | B1 | tilasto | statistika |
| J256810 | die Türkei | B1 | Turkki | Turcija |
| J697503 | die Mülltonne | B1 | roskasäiliö | atkritumu konteiners |
| J599437 | die Wanderung | B1 | vaellus | pārgājiens |
| J380370 | ausreichend | B1 | riittävä | pietiekams |
| J878910 | der Strafzettel | B1 | sakkolappu | soda kvīts |
| J267542 | voraussichtlich | B1 | todennäköisesti | paredzams |
| J381505 | der Nationalfeiertag | B1 | kansallinen juhlapäivä | valsts svētki |
| J961878 | die Infektion | B1 | tulehdus | infekcija |
| J613654 | der Trend | B1 | trendi | tendence |
| J468362 | begeistert | B1 | innostunut | sajūsmināts |
| J379156 | die Erholung | B1 | lepo | atpūta |
| J538977 | die Show | B1 | show | šovs |
| J433373 | das Wörterbuch | B1 | sanakirja | vārdnīca |
| J954124 | das Girokonto | B1 | käyttötili | norēķinu konts |
| J786221 | googeln | B1 | googlata | meklēt Google |
| J554094 | die Fachfrau | B1 | asiantuntija | speciāliste |
| J682189 | die Nachhilfe | B1 | tukiopetus | privātstundas |
| J931782 | runterwerfen | B1 | heittää alas | nomest lejā |
| J139944 | die Theorie | B1 | teoria | teorija |
| J894087 | das Hühnchen | B1 | kana | cālis |
| J425908 | die Klassenarbeit | B1 | koe | kontroldarbs |
| J349753 | die Zahnbürste | B1 | hammasharja | zobu birste |
| J820299 | minimal | B1 | vähäinen | minimāls |
| J482177 | der Akku | B1 | akku | akumulators |
| J679988 | farbig | B1 | värikäs | krāsains |
| J634286 | die Akademie | B1 | akatemia | akadēmija |
| J849360 | einzahlen | B1 | tallettaa | iemaksāt |
| J838770 | kopieren | B1 | kopioida | kopēt |
| J348390 | die Ausfahrt | B1 | liittymä | izbrauktuve |
| J262414 | das Buffet | B1 | noutopöytä | bufete |
| J866118 | ausdrucken | B1 | tulostaa | izdrukāt |
| J829144 | anschaffen | B1 | hankkia | iegādāties |
| J481451 | spazieren | B1 | kävellä | pastaigāties |
| J422928 | die Ausgabe | B1 | painos | izdevums |
| J287848 | die Betreuung | B1 | oppija | aprūpe |
| J247265 | das Hilfsmittel | B1 | apuväline | palīglīdzeklis |
| J434379 | die Wunde | B1 | haava | brūce |
| J715180 | die Überstunde | B1 | ylityötunti | virsstunda |
| J222003 | live | B1 | suorana | tiešraidē |
| J776564 | der Kursleiter | B1 | kurssinvetäjä | kursa vadītājs |
| J636661 | der Antwortbogen | B1 | vastauslomake | atbilžu lapa |
| J808412 | passiv | B1 | passiivinen | pasīvs |
| J889238 | zelten | B1 | telttailla | dzīvot teltī |
| J794711 | mailen | B1 | lähettää sähköpostia | sūtīt e-pastu |
| J773331 | schick | B1 | tyylikäs | elegants |
| J956460 | die Verabredung | B1 | tapaaminen | tikšanās |
| J811362 | die Jugendherberge | B1 | retkeilymaja | jauniešu viesnīca |
| J877504 | der Knödel | B1 | myky | klimpa |
| J183055 | betreuen | B1 | huolehtia | aprūpēt |
| J745001 | der/das Plastik | B1 | muovi | plastmasa |
| J183717 | das Kennzeichen | B1 | rekisterikilpi | numura zīme |
| J735939 | spätestens | B1 | viimeistään | vēlākais |
| J513428 | der Alltag | B1 | arki | ikdiena |
| J307665 | schminken | B1 | meikata | grimēties |
| J560945 | geschieden | B1 | eronnut | šķīries |
| J379914 | feststehen | B1 | olla varmaa | būt noteiktam |
| J150514 | die Lehrstelle | B1 | oppisopimuspaikka | mācekļa vieta |
| J821484 | das Forum | B1 | foorumi | forums |
| J152488 | der Abfalleimer | B1 | roskakori | atkritumu tvertne |
| J503446 | die Recherche | B1 | selvitys | izpēte |
| J116572 | fällig | B1 | erääntynyt | maksājams |
| J437649 | Wunder | B1 | ihme | brīnums |
| J659712 | der Schreck | B1 | säikähdys | izbīlis |
| J972571 | operieren | B1 | leikata | operēt |
| J424366 | die Entlassung | B1 | vallandamine | atlaišana |
| J653073 | städtisch | B1 | kaupungin | pilsētas |
| J916792 | stilistisch | B1 | tyylillinen | stilistisks |
| J517736 | die Präsentation | B1 | esitys | prezentācija |
| J949618 | hinweisen | B1 | huomauttaa | norādīt |
| J236534 | der Song | B1 | laulu | dziesma |
| J162038 | wohl | B1 | luultavasti | laikam |
| J788482 | die Zutaten | B1 | ainekset | sastāvdaļas |
| J651767 | zugänglich | B1 | saavutettava | pieejams |
| J429955 | der Beleg | B1 | kuitti | čeks |
| J449995 | die Zweitsprache | B1 | toinen kieli | otrā valoda |
| J923481 | der Ausdruck | B1 | ilmaus | izteiciens |
| J294620 | der Protest | B1 | mielenosoitus | protests |
| J557259 | der Anspruch | B1 | oikeus | prasība |
| J754416 | worum | B1 | mistä | par ko |
| J369886 | genauso | B1 | yhtä lailla | tieši tāpat |
| J350017 | die Ausnahme | B1 | poikkeus | izņēmums |
| J698623 | neulich | B1 | äskettäin | nesen |
| J674220 | die Couch | B1 | sohva | dīvāns |
| J480903 | befriedigend | B1 | rahuldav | apmierinošs |
| J978684 | absolut | B1 | ehdottomasti • absolūti | absolūti |
| J694417 | das Lexikon | B1 | tietosanakirja | enciklopēdija |
| J333154 | ausländisch | B1 | ulkomainen | ārzemju |
| J122530 | zentral | B1 | keskeinen | centrāls |
| J995480 | Daten | B1 | tiedot | dati |
| J456959 | unheimlich | B1 | kammottava | baismīgs |
| J896311 | die Wirkung | B1 | vaikutus | iedarbība |
| J143720 | abbiegen | B1 | kääntyä | nogriezties |
| J639433 | der Umtausch | B1 | vaihto | apmaiņa |
| J570818 | die Sauce | B1 | kastike | mērce |
| J499076 | das Sandwich | B1 | voileipä | sviestmaize |
| J152249 | abwärts | B1 | alaspäin | lejup |
| J693585 | realistisch | B1 | realistinen | reālistisks |
| J191779 | die Kommunikation | B1 | viestintä | saziņa |
| J136387 | konsumieren | B1 | kuluttaa | patērēt |
| J102820 | der Bikini | B1 | bikinit | bikini |
| J627042 | die Realität | B1 | todellisuus | realitāte |
| J716573 | cool | B1 | siisti | forši |
| J913377 | die Forschung | B1 | tutkimus | pētniecība |
| J484719 | der Tagesablauf | B1 | päivärytmi | dienas kārtība |
| J632215 | garantieren | B1 | taata | garantēt |
| J589549 | der Wohnort | B1 | asuinpaikka | dzīvesvieta |
| J386294 | alternativ | B1 | vaihtoehtoinen | alternatīvs |
| J527848 | wahnsinnig | B1 | hullu | traks |
| J778867 | ausfallen | B1 | peruuntua | nenotikt |
| J689338 | regional | B1 | alueellinen | reģionāls |
| J706942 | die Wirkung | B1 | mõju | iedarbība |
| J411062 | genauso | B1 | täpselt samuti | tieši tāpat |
| J909443 | der Architekt | B1 | arkkitehti | arhitekts |
| J492655 | vormittags | B1 | aamupäivällä | priekšpusdienā |
| J112436 | der Steward | B1 | stuertti | stjuarts |
| J217817 | der Azubi | B1 | oppisopimusopiskelija | māceklis |
| J320360 | die Wissenschaft | B1 | tiede | zinātne |
| J583318 | ukrainisch | B1 | ukrainalainen | ukraiņu |
| J338932 | der Transport | B1 | kuljetus | transports |
| J187603 | der Gehsteig | B1 | jalkakäytävä | ietve |
| J772626 | gucken | B1 | katsoa | skatīties |
| J922742 | irgendwann | B1 | joskus | kādreiz |
| J193883 | der Einbrecher | B1 | murtovaras | kramplauzis |
| J246294 | das Mineralwasser | B1 | kivennäisvesi | minerālūdens |
| J696333 | jederzeit | B1 | milloin tahansa | jebkurā laikā |
| J239979 | taub | B1 | kuuro | kurls |
| J876349 | die Therapie | B1 | terapia | terapija |
| J153345 | die DVD | B1 | DVD | DVD |
| J154861 | vorhaben | B1 | aikoa | plānot |
| J422464 | entsorgen | B1 | hävittää | utilizēt |
| J984708 | aufschreiben | B1 | kirjoittaa muistiin | pierakstīt |
| J333115 | die Fortsetzung | B1 | jatko | turpinājums |
| J743414 | der Einfall | B1 | idea | ideja |
| J963720 | der Einbruch | B1 | murto | ielaušanās |
| J713890 | die Bestätigung | B1 | vahvistus | apstiprinājums |
| J464037 | der Wissenschaftler | B1 | tiedemies | zinātnieks |
| J999184 | zerstören | B1 | tuhota | iznīcināt |
| J418106 | anzeigen | B1 | tehdä rikosilmoitus | ziņot (policijai) |
| J426846 | traditionell | B1 | perinteinen | tradicionāls |
| J520336 | anschließen | B1 | kaupungin | pieslēgt |
| J924612 | pauschal | B1 | kokonais- | kopumā |
| J547909 | die Terrasse | B1 | terassi | terase |
| J502628 | die Integration | B1 | kotoutuminen | integrācija |
| J941293 | die Annonce | B1 | ilmoitus | sludinājums |
| J125085 | rechtlich | B1 | oikeudellinen | juridisks |
| J141941 | Tierpark | B1 | eläintarha | zooloģiskais dārzs |
| J767560 | die Mathe | B1 | matikka | matemātika |
| J227596 | das Haustier | B1 | lemmikki | mājdzīvnieks |
| J515095 | Schweiz | B1 | Sveitsi | Šveice |
| J205621 | salzig | B1 | suolainen | sāļš |
| J456438 | der/die Tote | B1 | kuollut | mirušais |
| J152709 | die Zeugin | B1 | todistaja | lieciniece |
| J271419 | abonnieren | B1 | tilata | abonēt |
| J185083 | das Amt | B1 | virasto | iestāde |
| J969940 | die Aushilfe | B1 | tilapäistyöntekijä | palīgstrādnieks |
| J572809 | der Einbrecher | B1 | tehokurssi | kramplauzis |
| J705336 | spüren | B1 | tuntea | sajust |
| J124647 | zählen | B1 | laskea | skaitīt |
| J322384 | die Vollzeit | B1 | kokoaika | pilna slodze |
| J970623 | hinterher | B1 | jälkeenpäin | pēc tam |
| J331255 | der Mieter | B1 | vuokralainen | īrnieks |
| J165997 | betrunken | B1 | humalassa | piedzēries |
| J827801 | flexibel | B1 | joustava | elastīgs |
| J246344 | der/das Terminal | B1 | terminaali | terminālis |
| J843246 | zurechtkommen | B1 | pärjätä | tikt galā |
| J389759 | kaputtmachen | B1 | rikkoa | salauzt |
| J429689 | Medien | B1 | media | plašsaziņas līdzekļi |
| J817424 | vorhin | B1 | äsken | nupat |
| J588157 | das Zeichen | B1 | merkki | zīme |

## B1 — partija 02/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J961003 | die Einzahlung | B1 | talletus | iemaksa |
| J314604 | die Enttäuschung | B1 | pettymys | vilšanās |
| J289393 | der Faktor | B1 | tekijä | faktors |
| J176111 | digital | B1 | digitaalinen | digitāls |
| J425387 | verschmutzen | B1 | saastuttaa | piesārņot |
| J256869 | die Uniform | B1 | univormu | uniforma |
| J533854 | das Souvenir | B1 | matkamuisto | suvenīrs |
| J983448 | chic | B1 | tyylikäs | elegants |
| J508387 | die Fortbildung | B1 | täydennyskoulutus | kvalifikācijas celšana |
| J625275 | der Zeitpunkt | B1 | ajankohta | brīdis |
| J793575 | waagerecht | B1 | vaakasuora | horizontāls |
| J619668 | die Technologie | B1 | teknologia | tehnoloģija |
| J966811 | kritisch | B1 | kriittinen | kritisks |
| J455687 | die Umfrage | B1 | kysely | aptauja |
| J784382 | das Studio | B1 | studio | studija |
| J688038 | der Ketschup | B1 | ketsuppi | kečups |
| J570801 | der Anbieter | B1 | palveluntarjoaja | pakalpojumu sniedzējs |
| J213813 | zusagen | B1 | suostua | piekrist |
| J696370 | beruflich | B1 | ammatillinen | profesionāls |
| J827910 | tagsüber | B1 | päivisin | dienā |
| J619932 | der Bundesrat | B1 | liittoneuvosto | Bundesrāts |
| J470593 | der/die Kranke | B1 | sairas | slimnieks |
| J817981 | der Kloß | B1 | myky | klimpa |
| J547075 | die Gitarre | B1 | kitara | ģitāra |
| J402262 | die Personalien | B1 | henkilötiedot | personas dati |
| J927531 | violett | B1 | violetne | violets |
| J216156 | sinnvoll | B1 | järkevä | jēgpilns |
| J152929 | dauernd | B1 | jatkuvasti | nepārtraukti |
| J260943 | selber | B1 | itse | pats |
| J474587 | die Struktur | B1 | rakenne | struktūra |
| J749394 | feucht | B1 | kostea | mitrs |
| J697607 | normalerweise | B1 | virasto | parasti |
| J633145 | die Schulden | B1 | velat | parādi |
| J942774 | das Verkehrszeichen | B1 | liikennemerkki | ceļa zīme |
| J916632 | die Trennung | B1 | ero | šķiršanās |
| J918822 | verliebt | B1 | rakastunut | iemīlējies |
| J414255 | finanziell | B1 | taloudellinen | finansiāls |
| J162349 | die Tradition | B1 | perinne | tradīcija |
| J717383 | der Bauernhof | B1 | maatila | lauku sēta |
| J397307 | der Notruf | B1 | hätäpuhelu | ārkārtas izsaukums |
| J901478 | das Girokonto | B1 | päihde | norēķinu konts |
| J398149 | ausschließlich | B1 | yksinomaan | tikai |
| J916161 | der Minister | B1 | ministeri | ministrs |
| J742313 | die Badewanne | B1 | kylpyamme | vanna |
| J851127 | zurechtkommen | B1 | univormu | tikt galā |
| J323134 | die Entscheidung | B1 | päätös | lēmums |
| J415910 | national | B1 | kansallinen | nacionāls |
| J828062 | die Steckdose | B1 | pistorasia | kontaktligzda |
| J883007 | der Pfleger | B1 | hoitaja | kopējs |
| J809054 | abheben | B1 | nostaa | izņemt (naudu) |
| J869680 | öfter | B1 | useammin | biežāk |
| J672315 | der Übersetzer | B1 | kääntäjä | tulkotājs |
| J403055 | die Rufnummer | B1 | puhelinnumero | tālruņa numurs |
| J457934 | ausschließen | B1 | sulkea pois | izslēgt |
| J525733 | das Abonnement | B1 | tilaus | abonements |
| J439979 | neulich | B1 | hiljuti | nesen |
| J957247 | die Entlassung | B1 | irtisanominen | atlaišana |
| J659955 | das Tennis | B1 | tennis | teniss |
| J508173 | das Mountainbike | B1 | maastopyörä | kalnu velosipēds |
| J836206 | der Spot | B1 | mainos | reklāmas klips |
| J762932 | die Vermittlung | B1 | välitys | starpniecība |
| J570021 | das Alphabet | B1 | aakkoset | alfabēts |
| J708733 | die Unterstützung | B1 | tuki | atbalsts |
| J603185 | zukünftig | B1 | tuleva | nākotnes |
| J803058 | der Lerner | B1 | oppija | apguvējs |
| J882325 | die Mittelschule | B1 | yläkoulu | vidusskola |
| J752492 | aufwachen | B1 | herätä | pamosties |
| J565377 | die Veranstaltung | B1 | tapahtuma | pasākums |
| J257973 | der Wirt | B1 | kõrtsmik | krodzinieks |
| J747830 | hinweisen | B1 | ylös | norādīt |
| J148524 | der Bundeskanzler | B1 | liittokansleri | federālais kanclers |
| J528690 | der/die Studierende | B1 | opiskelija | students |
| J314861 | der Zeuge | B1 | todistaja | liecinieks |
| J499042 | okay | B1 | okei | labi |
| J539331 | bloggen | B1 | bloggata | rakstīt blogu |
| J928991 | vermissen | B1 | kaivata | ilgoties |
| J529268 | abmachen | B1 | sopia | vienoties |
| J365061 | überprüfen | B1 | tarkistaa | pārbaudīt |
| J104509 | der Killer | B1 | tappaja | slepkava |
| J523127 | die Plattform | B1 | alusta | platforma |
| J202988 | inklusive | B1 | sisältäen | ieskaitot |
| J655845 | die Biologie | B1 | biologia | bioloģija |
| J202319 | der Bundestag | B1 | liittopäivät | Bundestāgs |
| J629358 | die Fußgängerzone | B1 | kävelykatu | gājēju zona |
| J796440 | anhaben | B1 | olla yllä | būt mugurā |
| J708597 | gleichfalls | B1 | samoin | tāpat arī jums |
| J455900 | der Radfahrer | B1 | pyöräilijä | velosipēdists |
| J640191 | das Müsli | B1 | mysli | musli |
| J845795 | die Berufsschule | B1 | ammattikoulu | arodskola |
| J874026 | die Betreuung | B1 | hoito | aprūpe |
| J327157 | das Prost | B1 | kippis | prieka! |
| J728705 | tanken | B1 | tankata | uzpildīt degvielu |
| J791462 | der Verlierer | B1 | häviäjä | zaudētājs |
| J183381 | violett | B1 | violetti | violets |
| J242897 | die Mahnung | B1 | maksumuistutus | atgādinājums (par parādu) |
| J304969 | genehmigen | B1 | hyväksyä | atļaut |
| J738851 | zumindest | B1 | ainakin | vismaz |
| J785926 | die Zustimmung | B1 | suostumus | piekrišana |
| J856792 | anerkennen | B1 | tunnustaa | atzīt |
| J734558 | der Anrufbeantworter | B1 | puhelinvastaaja | automātiskais atbildētājs |
| J444892 | die Unterlagen | B1 | asiakirjat | dokumenti |
| J811706 | die Zeile | B1 | rivi | rinda |
| J958374 | vergnügt | B1 | iloinen | jautrs |
| J123857 | beantragen | B1 | hakea | pieprasīt |
| J988149 | das Modul | B1 | moduuli | modulis |
| J118903 | das Waschmittel | B1 | pesuaine | mazgāšanas līdzeklis |
| J772967 | befriedigend | B1 | tyydyttävä | apmierinošs |
| J590799 | der Migrant | B1 | maahanmuuttaja | migrants |
| J801086 | die Erhöhung | B1 | korotus | paaugstinājums |
| J824316 | die Zange | B1 | pihdit | knaibles |
| J828919 | die Zeichnung | B1 | piirustus | zīmējums |
| J730779 | die Milliarde | B1 | miljardi | miljards |
| J567996 | Ostsee | B1 | Itämeri | Baltijas jūra |
| J847076 | die Fantasie | B1 | mielikuvitus | fantāzija |
| J591109 | das Trinkgeld | B1 | juomaraha | dzeramnauda |
| J545385 | verpflegen | B1 | ruokkia | ēdināt |
| J306020 | das Dessert | B1 | jälkiruoka | deserts |
| J136018 | die Reportage | B1 | reportaasi | reportāža |
| J404976 | die Feuerwehr | B1 | palokunta | ugunsdzēsēji |
| J817956 | die Kindertagesstätte | B1 | päiväkoti | bērnudārzs |
| J396735 | tippen | B1 | näppäillä • rakstīt | rakstīt (uz tastatūras) |
| J850082 | umso | B1 | sitä enemmän | jo |
| J652801 | die Planung | B1 | suunnittelu | plānošana |
| J717255 | vorne | B1 | edessä | priekšā |
| J478439 | das Golf | B1 | golf | golfs |
| J275086 | der Friede | B1 | rauha | miers |
| J350989 | das Tram | B1 | raitiovaunu | tramvajs |
| J436366 | anschließen | B1 | liittää | pieslēgt |
| J742085 | der Klick | B1 | klikkaus | klikšķis |
| J338928 | ungewöhnlich | B1 | epätavallinen | neparasts |
| J609154 | reduzieren | B1 | vähentää | samazināt |
| J419204 | speziell | B1 | erityinen | īpašs |
| J873718 | hochladen | B1 | ladata | augšupielādēt |
| J519290 | mittags | B1 | keskipäivällä | pusdienlaikā |
| J580150 | lila | B1 | violetti | violets |
| J909265 | viertens | B1 | neljänneksi | ceturtkārt |
| J937239 | siezen | B1 | teititellä | uzrunāt ar „Sie” |
| J998995 | das Erlebnis | B1 | elämys | piedzīvojums |
| J422252 | die Qualifikation | B1 | pätevyys | kvalifikācija |
| J791587 | das Netzwerk | B1 | verkosto | tīkls |
| J250581 | der Laster | B1 | kuorma-auto | kravas automašīna |
| J407999 | der Hersteller | B1 | valmistaja | ražotājs |
| J182484 | der Hausmeister | B1 | talonmies | apsaimniekotājs |
| J530435 | der/das Terminal | B1 | terminaali • terminālis | terminālis |
| J884009 | anschnallen | B1 | kiinnittää turvavyö | piesprādzēties |
| J161605 | der Betreuer | B1 | ohjaaja | aprūpētājs |
| J393426 | das Suchtmittel | B1 | päihde | atkarību izraisoša viela |
| J499925 | das Mobiltelefon | B1 | matkapuhelin | mobilais tālrunis |
| J637079 | der Swimmingpool | B1 | uima-allas | peldbaseins |
| J960908 | die Zahncreme | B1 | hammastahna | zobu pasta |
| J288749 | der Profi | B1 | ammattilainen | profesionālis |
| J801518 | der Sozialarbeiter | B1 | tutkimus | sociālais darbinieks |
| J662477 | der Umweltschutz | B1 | ympäristönsuojelu | vides aizsardzība |
| J165796 | jeweils | B1 | kulloinkin | katrreiz |
| J626292 | die Arbeitsstelle | B1 | työpaikka | darbavieta |
| J301303 | wirken | B1 | vaikuttaa | iedarboties |
| J562539 | die Wirtschaft | B1 | talous | saimniecība |
| J964373 | ängstlich | B1 | pelokas | bailīgs |
| J835346 | nirgendwo | B1 | ei missään | nekur |
| J884930 | ausrichten | B1 | välittää | nodot (ziņu) |
| J396632 | zusätzlich | B1 | lisä- | papildu |
| J732412 | öfter | B1 | useammin • biežāk | biežāk |
| J101011 | der Kontinent | B1 | maanosa | kontinents |
| J193036 | die Diskothek | B1 | diskoteekki | diskotēka |
| J508868 | statistisch | B1 | tilastollinen | statistisks |
| J451399 | die Wiederholung | B1 | toisto | atkārtojums |
| J764015 | nützen | B1 | hyödyttää | noderēt |
| J551170 | der Verbrecher | B1 | rikollinen | noziedznieks |
| J259308 | dekorieren | B1 | koristella | dekorēt |
| J848385 | absolut | B1 | ehdottomasti | absolūti |
| J457861 | der Intensivkurs | B1 | tehokurssi | intensīvais kurss |
| J638201 | auseinander | B1 | erilleen | šķirti |
| J645211 | die Bedienungsanleitung | B1 | käyttöohje | lietošanas instrukcija |
| J514845 | das Zertifikat | B1 | todistus | sertifikāts |
| J738878 | die Tastatur | B1 | näppäimistö | tastatūra |
| J437335 | die Anwältin | B1 | asianajaja | advokāte |
| J273221 | der Rechner | B1 | tietokone | dators |
| J703441 | hupen | B1 | tööttää | taurēt |
| J451495 | Ukraine | B1 | Ukraina | Ukraina |
| J434518 | das Taschentuch | B1 | nenäliina | kabatlakats |
| J945509 | die Überraschung | B1 | yllätys | pārsteigums |
| J849081 | zugehen | B1 | tapahtua | notikt |
| J800796 | der Tourismus | B1 | matkailu | tūrisms |
| J958029 | die Begründung | B1 | perustelu | pamatojums |
| J222439 | der Lift | B1 | hissi | lifts |

## B1 — partija 03/03

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J971033 | die Müllabfuhr | B1 | jätehuolto | atkritumu izvešana |
| J413904 | der Ingenieur | B1 | insinööri | inženieris |
| J503626 | die Teilzeit | B1 | osa-aika | nepilna slodze |
| J890467 | türkisch | B1 | turkkilainen | turku |
| J250157 | der Snack | B1 | välipala | uzkoda |
| J727087 | der Kopierer | B1 | kopiokone | kopētājs |
| J927713 | einschließlich | B1 | mukaan lukien | ieskaitot |
| J808355 | der Unternehmer | B1 | yrittäjä | uzņēmējs |
| J732064 | die Wolle | B1 | villa | vilna |
| J949712 | der Metzger | B1 | teurastaja | miesnieks |
| J802944 | der Manager | B1 | johtaja | menedžeris |
| J480659 | fair | B1 | reilu | godīgs |
| J876812 | maximal | B1 | enintään | maksimāli |
| J974597 | twittern | B1 | twiitata | tvītot |
| J882382 | der Bundespräsident | B1 | liittopresidentti | federālais prezidents |
| J400973 | begrenzt | B1 | rajoitettu | ierobežots |
| J114963 | abwaschen | B1 | tiskata | mazgāt traukus |
| J652373 | soviel | B1 | sikäli kuin | cik |
| J772786 | die Reservierung | B1 | varaus | rezervācija |
| J103894 | der Profisportler | B1 | ammattiurheilija | profesionāls sportists |
| J405151 | die Förderung | B1 | tuki | atbalsts |
| J884308 | der Tagesablauf | B1 | päevakava | dienas kārtība |
| J180389 | der Fachmann | B1 | asiantuntija | speciālists |
| J695672 | die City | B1 | keskusta | pilsētas centrs |
| J154903 | gewöhnt | B1 | tottunut | pieradis |
| J230717 | die Software | B1 | ohjelmisto | programmatūra |
| J213334 | das Jahrtausend | B1 | vuosituhat | gadu tūkstotis |
| J787783 | unterschiedlich | B1 | erilainen | atšķirīgs |
| J537885 | das Smartphone | B1 | älypuhelin | viedtālrunis |
| J883381 | die Zahlung | B1 | maksu | maksājums |
| J858044 | die Kneipe | B1 | kapakka | krogs |
| J128205 | staubsaugen | B1 | imuroida | sūkt putekļus |
| J331767 | zuständig | B1 | vastuussa | atbildīgs |
| J621059 | die Metropole | B1 | suurkaupunki | metropole |
| J823289 | die Rückmeldung | B1 | palaute | atgriezeniskā saite |
| J337384 | das Steak | B1 | pihvi | steiks |
| J737908 | entsorgen | B1 | hullu | utilizēt |
| J449786 | die Broschüre | B1 | esite | brošūra |
| J259614 | installieren | B1 | asentaa | instalēt |
| J124559 | die Übernachtung | B1 | yöpyminen | nakšņošana |
| J661478 | außen | B1 | ulkona | ārpusē |
| J268649 | wiederholt | B1 | toistuvasti | atkārtoti |
| J938314 | die Forderung | B1 | vaatimus | prasība |
| J475930 | der Wirt | B1 | kapakoitsija | krodzinieks |
| J369851 | theoretisch | B1 | teoreettinen | teorētisks |
| J835377 | strafbar | B1 | rangaistava | sodāms |
| J631078 | die Reklame | B1 | mainos | reklāma |
| J773424 | die Migration | B1 | muuttoliike | migrācija |
| J365121 | rauf | B1 | ylös | augšā |
| J284870 | der Respekt | B1 | kunnioitus | cieņa |
| J498449 | die Mobilität | B1 | liikkuvuus | mobilitāte |
| J330278 | wütend | B1 | raivoissaan | nikns |
| J820036 | der Kursleiter | B1 | asuinpaikka | kursa vadītājs |
| J151299 | virtuell | B1 | virtuaalinen | virtuāls |
| J572575 | die Konkurrenz | B1 | kilpailu | konkurence |
| J727920 | ansprechen | B1 | puhutella | uzrunāt |
| J165837 | normalerweise | B1 | tavallisesti | parasti |
| J519107 | tippen | B1 | näppäillä | rakstīt (uz tastatūras) |
| J538792 | die Unterhaltung | B1 | keskustelu | saruna |
| J228471 | voneinander | B1 | toisistaan | vienam no otra |
| J890608 | präsentieren | B1 | esitellä | prezentēt |
| J102685 | zuschauen | B1 | katsella | skatīties |
| J641461 | die Grafik | B1 | grafiikka | grafika |
| J389857 | die Vermietung | B1 | vuokraus | izīrēšana |
| J523994 | die Betriebsrätin | B1 | yritysneuvoston jäsen | uzņēmuma padomes locekle |
| J827825 | ernsthaft | B1 | vakava | nopietns |
| J804578 | erkältet | B1 | vilustunut | saaukstējies |
| J908588 | die Methode | B1 | menetelmä | metode |
| J519831 | zuordnen | B1 | yhdistää | piekārtot |
| J968495 | Reform | B1 | uudistus | reforma |
| J955612 | der Krankenwagen | B1 | ambulanssi | ātrā palīdzība |
| J256477 | der Moderator | B1 | juontaja | vadītājs (raidījuma) |
| J382285 | ankündigen | B1 | ilmoittaa | paziņot |
| J402536 | die Distanz | B1 | etäisyys | attālums |
| J334851 | worüber | B1 | mistä | par ko |
| J294341 | sodass | B1 | niin että | tā ka |
| J154183 | der Geldautomat | B1 | pankkiautomaatti | bankomāts |
| J851239 | korrigieren | B1 | korjata | labot |
| J111913 | die Halbpension | B1 | puolihoito | pusiepansija |
| J438515 | das Verständnis | B1 | ymmärrys | sapratne |
| J792718 | das Abo | B1 | tilaus | abonements |
| J662563 | konservativ | B1 | konservatiivinen | konservatīvs |
| J689441 | interkulturell | B1 | kulttuurienvälinen | starpkultūru |
| J950117 | der Sozialarbeiter | B1 | sosiaalityöntekijä | sociālais darbinieks |
| J490228 | die Überweisung | B1 | tilisiirto | pārskaitījums |
| J373495 | der Bürgermeister | B1 | pormestari | mērs |
| J975423 | der Praktikant | B1 | harjoittelija | praktikants |
| J754442 | die Versichertenkarte | B1 | sairausvakuutuskortti | apdrošināšanas karte |
| J172948 | der Wohnsitz | B1 | kotipaikka | dzīvesvieta (deklarētā) |

## B2 — partija 01/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J619958 | der Graf | B2 | kreivi | grāfs |
| J915575 | bewaffnen | B2 | aseistaa | apbruņot |
| J822971 | der Henker | B2 | pyöveli | bende |
| J375569 | der Abzug | B2 | vähennys | atvilkšana |
| J717384 | ausfindig | B2 | jäljittää | atrodams (ausfindig machen) |
| J711659 | magisch | B2 | maaginen | maģisks |
| J136148 | programmieren | B2 | ohjelmoida | programmēt |
| J245950 | die Frequenz | B2 | taajuus | frekvence |
| J755487 | das Exemplar | B2 | hai | eksemplārs |
| J684785 | die Division | B2 | divisioona | divīzija |
| J715185 | der/das Safe | B2 | kassakaappi | seifs |
| J202489 | hierbleiben | B2 | jäädä tänne | palikt šeit |
| J693245 | besoffen | B2 | kännissä | piedzēries |
| J132848 | winzig | B2 | pikkuruinen | sīks |
| J789331 | die Perle | B2 | helmi | pērle |
| J337854 | der Kram | B2 | roina | krāmi |
| J531703 | der/das Alien | B2 | avaruusolio | citplanētietis |
| J602986 | dreckig | B2 | likainen | netīrs |
| J607162 | die Lektion | B2 | oppitunti | mācība |
| J156263 | die Trompete | B2 | trumpetti | trompete |
| J471621 | der Donut | B2 | donitsi | virtulis |
| J225420 | biologisch | B2 | biologinen | bioloģisks |
| J638474 | der Flieger | B2 | lentokone | lidmašīna |
| J918976 | heikel | B2 | arkaluonteinen | delikāts |
| J127699 | recherchieren | B2 | tutkia | pētīt |
| J782024 | ohnehin | B2 | joka tapauksessa | tā kā tā |
| J587707 | der Fang | B2 | saalis | loms |
| J513322 | igitt | B2 | yäk | fui |
| J554678 | antun | B2 | tehdä | nodarīt |
| J193361 | der Eindringling | B2 | tunkeilija | iebrucējs |
| J492283 | anheuern | B2 | palkata | nolīgt |
| J735428 | das Ego | B2 | ego | ego |
| J279917 | das Motel | B2 | motelli | motelis |
| J883249 | die Flagge | B2 | lippu | karogs |
| J684655 | der Astronaut | B2 | astronautti | astronauts |
| J468815 | der Revolver | B2 | revolveri | revolveris |
| J896021 | der Hai | B2 | hai | haizivs |
| J834842 | ticken | B2 | tikittää | tikšķēt |
| J179580 | rauskriegen | B2 | saada selville | izdibināt |
| J804664 | die Option | B2 | vaihtoehto | iespēja |
| J266160 | der Wolf | B2 | susi | vilks |
| J656884 | christlich | B2 | kristillinen | kristīgs |
| J275181 | die Strategie | B2 | strategia | stratēģija |
| J856576 | das Budget | B2 | budjetti | budžets |
| J920649 | kreischen | B2 | kirkua | spiegt |
| J803769 | wiedererkennen | B2 | tunnistaa | atpazīt |
| J955896 | der Anblick | B2 | näky | skats |
| J817595 | der Senator | B2 | senaattori | senators |
| J923390 | betteln | B2 | kerjätä | ubagot |
| J873898 | der/das Dschungel | B2 | viidakko | džungļi |
| J380374 | der Tiger | B2 | tiikeri | tīģeris |
| J364882 | die Kombination | B2 | yhdistelmä | kombinācija |
| J940337 | das Wrack | B2 | hylky | vraks |
| J857266 | die Konzentration | B2 | keskittyminen | koncentrēšanās |
| J771042 | anonym | B2 | nimetön | anonīms |
| J613736 | segnen | B2 | siunata | svētīt |
| J501197 | weiterleben | B2 | elää edelleen | dzīvot tālāk |
| J557417 | die Heiligkeit | B2 | pyhyys | svētums |
| J932009 | englisch | B2 | englantilainen | angļu |
| J392694 | irgendwer | B2 | joku | kāds |
| J720291 | der Schwachsinn | B2 | hölynpöly | muļķības |
| J464315 | der Schwachkopf | B2 | ääliö | muļķis |
| J855669 | der Priester | B2 | pappi | priesteris |
| J462839 | der Cent | B2 | sentti | cents |
| J493033 | auftauchen | B2 | ilmestyä • parādīties | parādīties |
| J755595 | die Karre | B2 | romu | vecs auto |
| J115980 | rauskommen | B2 | tulla ulos | iznākt ārā |
| J314211 | die Medaille | B2 | mitali | medaļa |
| J417750 | der Flecken | B2 | plekk | traips |
| J785226 | durchsuchen | B2 | tutkia | pārmeklēt |
| J717635 | exzellent | B2 | suurepärane | izcils |
| J591710 | hiervon | B2 | tästä | no šī |
| J875627 | britisch | B2 | brittiläinen | britu |
| J677038 | infrage | B2 | kyseenalainen | apšaubāms |
| J638008 | die Sirene | B2 | sireeni | sirēna |
| J554529 | vergraben | B2 | haudata | aprakt |
| J218224 | das Universum | B2 | maailmankaikkeus | Visums |
| J132493 | wozu | B2 | mihin | kam |
| J990085 | ansonsten | B2 | muuten | citādi |
| J206554 | provozieren | B2 | provosoida | provocēt |
| J478778 | der Kaiser | B2 | keisari | ķeizars |
| J230175 | die Wurzel | B2 | juuri | sakne |
| J597463 | gigantisch | B2 | jättimäinen | gigantisks |
| J292632 | dastehen | B2 | seistä siellä | stāvēt |
| J394468 | die Chemikalie | B2 | kemikaali | ķīmiska viela |
| J708835 | mexikanisch | B2 | meksikolainen | meksikāņu |
| J850503 | der Hintern | B2 | takapuoli | dibens |
| J379430 | das Timing | B2 | ajoitus | laika izvēle |
| J147946 | das Kompliment | B2 | kohteliaisuus | kompliments |
| J984109 | woanders | B2 | muualla | kaut kur citur |
| J555400 | die Bestie | B2 | peto | zvērs |
| J552713 | die Bande | B2 | jengi | banda |
| J415602 | klammern | B2 | takertua | pieķerties |
| J539177 | klassisch | B2 | klassinen | klasisks |
| J418555 | flehen | B2 | anoa | lūgties |
| J381639 | kommunizieren | B2 | viestiä | sazināties |
| J472553 | das Komitee | B2 | komitea | komiteja |
| J429279 | der Terrorist | B2 | terroristi | terorists |
| J241073 | der Abschaum | B2 | roskaväki | padibenes |
| J459288 | fertigmachen | B2 | saada valmiiksi | pabeigt |
| J921916 | der Knall | B2 | pamaus | blīkšķis |
| J681455 | die Wirklichkeit | B2 | todellisuus | īstenība |
| J395652 | katholisch | B2 | katolinen | katolisks |
| J651342 | die Liga | B2 | liiga | līga |
| J325402 | fies | B2 | ilkeä | nejauks |
| J744076 | der Charme | B2 | viehätysvoima | šarms |
| J950401 | der Abdruck | B2 | jälki | nospiedums |
| J120835 | der Baseball | B2 | baseball | beisbols |
| J768661 | beichten | B2 | tunnustaa | izsūdzēt grēkus |
| J982737 | ausrechnen | B2 | laskea | aprēķināt |
| J309524 | der Hit | B2 | hitti | hits |
| J444274 | moralisch | B2 | moraalinen | morāls |
| J215687 | griechisch | B2 | kreikkalainen | grieķu |
| J713863 | ausflippen | B2 | raivostua | zaudēt savaldību |
| J312020 | krass | B2 | rankka | krass |
| J403717 | heutzutage | B2 | nykyään | mūsdienās |
| J590764 | unfassbar | B2 | uskomaton | neaptverams |
| J169235 | ducken | B2 | kyyristyä | pieliekties |
| J818096 | aushalten | B2 | kestää | izturēt |
| J580706 | ausnutzen | B2 | käyttää hyväksi | izmantot |
| J523566 | weggehen | B2 | lähteä pois | aiziet |
| J611277 | hilfreich | B2 | hyödyllinen | noderīgs |
| J326313 | der Standort | B2 | sijainti | atrašanās vieta |
| J572068 | der Orden | B2 | kunniamerkki | ordenis |
| J345605 | ungern | B2 | vastahakoisesti | negribīgi |
| J287045 | rauslassen | B2 | päästää ulos | izlaist ārā |
| J612922 | aufgrund | B2 | vuoksi | sakarā ar |
| J357049 | der Mythos | B2 | myytti | mīts |
| J315375 | psychisch | B2 | psyykkinen | psihisks |
| J397015 | der Abgeordneter | B2 | kansanedustaja | deputāts |
| J661042 | der Gestank | B2 | löyhkä | smirdoņa |
| J583267 | die Reichweite | B2 | ulottuvuus | sniedzamība |
| J653407 | das Halloween | B2 | halloween | Helovīns |
| J323058 | der Alkoholiker | B2 | alkoholisti | alkoholiķis |
| J739423 | die Parade | B2 | paraati | parāde |
| J185646 | hurra | B2 | hurraa | urā |
| J213502 | vielmals | B2 | paljon | daudzkārt |
| J994212 | der Zaun | B2 | aita | žogs |
| J194645 | der Zauberer | B2 | velho | burvis |
| J670033 | aufsetzen | B2 | panna päähän | uzlikt |
| J840280 | das Profil | B2 | profiili | profils |
| J104164 | entgehen | B2 | välttyä | izvairīties |
| J823810 | pinkeln | B2 | pissata | čurāt |
| J103772 | der Jeep | B2 | jeeppi | džips |
| J187846 | benennen | B2 | nimetä | nosaukt |
| J336468 | der Bock | B2 | pukki • āzis | āzis |
| J679688 | logisch | B2 | looginen | loģisks |
| J140809 | vertreiben | B2 | ajaa pois | padzīt |
| J555714 | verflucht | B2 | kirottu | nolādēts |
| J151202 | das Schwert | B2 | miekka | zobens |
| J493207 | der Butler | B2 | hovimestari | sulainis |
| J843849 | weitermachen | B2 | jatkaa | turpināt |
| J387439 | der Teenager | B2 | teini | pusaudzis |
| J533079 | das Nickerchen | B2 | nokoset | snauda |
| J725339 | der Prinz | B2 | prinssi | princis |
| J986341 | plagen | B2 | vaivata | mocīt |
| J907438 | nochmal | B2 | vielä kerran | vēlreiz |
| J853053 | irgendetwas | B2 | jotakin | kaut kas |
| J653019 | der Zauber | B2 | taika | burvība |
| J642164 | die Sicht | B2 | näkyvyys | redzamība |
| J563779 | ausreden | B2 | puhua loppuun | izrunāties |
| J450055 | die Korrektur | B2 | korjaus | labojums |
| J256803 | worauf | B2 | mihin | uz ko |
| J765704 | der Kumpel | B2 | kaveri | draugs |
| J371952 | der Flecken | B2 | tahra | traips |
| J116878 | die Story | B2 | tarina | stāsts |
| J268708 | der Verlass | B2 | luotettavuus | paļaušanās |
| J909853 | abgefahren | B2 | sairas | traks (sarunvalodā) |
| J459521 | reingehen | B2 | mennä sisään | ieiet iekšā |
| J608814 | das Klo | B2 | vessa | tualete |
| J830712 | absehen | B2 | ennakoida | paredzēt |
| J183280 | weitergeben | B2 | välittää eteenpäin | nodot tālāk |
| J812725 | die Staffel | B2 | tuotantokausi | sezona (seriāla) |
| J695411 | die Phase | B2 | vaihe | fāze |
| J696395 | schwedisch | B2 | ruotsalainen | zviedru |
| J671214 | offenbaren | B2 | paljastaa | atklāt |
| J869454 | der Therapeut | B2 | terapeutti | terapeits |
| J699233 | vorfahren | B2 | ajaa eteen | piebraukt |
| J435484 | das Ross | B2 | ratsu | zirgs |
| J216277 | das Schicksal | B2 | kohtalo | liktenis |
| J339869 | das Monster | B2 | hirviö | briesmonis |
| J843103 | klarmachen | B2 | tehdä selväksi | izskaidrot |
| J615218 | reichlich | B2 | runsas | bagātīgs |
| J223585 | jedermann | B2 | jokainen | ikviens |
| J966858 | der Japaner | B2 | japanilainen | japānis |

## B2 — partija 02/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J420924 | die Mafia | B2 | mafia | mafija |
| J465310 | der Transporter | B2 | pakettiauto | furgons |
| J187837 | der Samurai | B2 | samurai | samurajs |
| J281900 | der Knecht | B2 | renki | kalps |
| J397883 | flirten | B2 | flirttailla | flirtēt |
| J707767 | reinziehen | B2 | vetää sisään | ievilkt |
| J497461 | die Dimension | B2 | ulottuvuus | dimensija |
| J700338 | auslassen | B2 | jättää pois | izlaist |
| J647400 | definitiv | B2 | ehdottomasti | noteikti |
| J478220 | die Meile | B2 | maili | jūdze |
| J345351 | der Wurm | B2 | mato | tārps |
| J785356 | vornehm | B2 | ylhäinen | cēls |
| J471321 | aktivieren | B2 | aktivoida | aktivizēt |
| J879948 | rausgehen | B2 | mennä ulos | iziet ārā |
| J402723 | klauen | B2 | varastaa | zagt |
| J367481 | engagieren | B2 | palkata | angažēt |
| J294490 | herrje | B2 | voi ei | ak vai |
| J851853 | verschaffen | B2 | hankkia | sagādāt |
| J696942 | hegen | B2 | nimetä | lolot |
| J290256 | wund | B2 | hiertynyt | ievainots |
| J577144 | die Ewigkeit | B2 | ikuisuus | mūžība |
| J523831 | der Wahnsinn | B2 | hulluus | neprāts |
| J550970 | amerikanisch | B2 | amerikkalainen | amerikāņu |
| J363340 | registrieren | B2 | rekisteröidä | reģistrēt |
| J521742 | primitiv | B2 | alkukantainen | primitīvs |
| J483506 | dramatisch | B2 | dramaattinen | dramatisks |
| J879150 | lutschen | B2 | imeskellä | sūkāt |
| J916769 | verdecken | B2 | peittää | aizsegt |
| J787053 | massiv | B2 | massiivinen | masīvs |
| J986601 | der Reiz | B2 | viehätys | pievilcība |
| J864874 | der Premierminister | B2 | pääministeri | premjerministrs |
| J777965 | verwunden | B2 | haavoittaa | ievainot |
| J880648 | hinfahren | B2 | ajaa sinne | aizbraukt turp |
| J637829 | der Ritter | B2 | ritari | bruņinieks |
| J130507 | spirituell | B2 | hengellinen | garīgs |
| J214774 | vereinen | B2 | yhdistää | apvienot |
| J574874 | die Substanz | B2 | aine | viela |
| J199240 | wiehern | B2 | hirnua | zviegt |
| J210258 | aufsuchen | B2 | käydä | apmeklēt |
| J845821 | das Klo | B2 | vets | tualete |
| J294626 | der Champion | B2 | mestari | čempions |
| J683126 | der Status | B2 | asema | statuss |
| J628006 | albern | B2 | typerä | muļķīgs |
| J455764 | wiedergutmachen | B2 | hyvittää | izlabot |
| J879775 | verschonen | B2 | säästää | saudzēt |
| J409246 | inspirieren | B2 | inspireerima | iedvesmot |
| J408771 | die Geisel | B2 | panttivanki | ķīlnieks |
| J780162 | die Halluzination | B2 | hallusinaatio | halucinācija |
| J419882 | das Turnier | B2 | turnaus | turnīrs |
| J111297 | sehnen | B2 | kaivata | ilgoties |
| J841488 | einzigartig | B2 | ainutlaatuinen | unikāls |
| J270956 | voreilig | B2 | hätiköity | pārsteidzīgs |
| J380364 | der Kommunist | B2 | kommunisti | komunists |
| J971158 | das Pony | B2 | poni | ponijs |
| J369684 | der Helikopter | B2 | helikopteri | helikopters |
| J357608 | diesmal | B2 | tällä kertaa | šoreiz |
| J796242 | der Amerikaner | B2 | amerikkalainen | amerikānis |
| J558047 | soweit | B2 | sikäli kuin | ciktāl |
| J209347 | die Vision | B2 | visio | vīzija |
| J258167 | der Jude | B2 | juutalainen | ebrejs |
| J873484 | abschneiden | B2 | leikata pois | nogriezt |
| J729438 | kassieren | B2 | periä | iekasēt |
| J851956 | der Scherz | B2 | pila | joks |
| J712574 | sicherstellen | B2 | varmistaa | nodrošināt |
| J264662 | das Casino | B2 | kasino | kazino |
| J754118 | schnappen | B2 | napata | sagrābt |
| J813853 | der Coach | B2 | valmentaja | treneris |
| J633784 | wovon | B2 | mistä | no kā |
| J986876 | wiederhaben | B2 | saada takaisin | dabūt atpakaļ |
| J501784 | der/das Tattoo | B2 | tatuointi | tetovējums |
| J758930 | der Nachtisch | B2 | jälkiruoka | deserts |
| J704653 | der Herrgott | B2 | Herra Jumala | Dievs Kungs |
| J310643 | die Logik | B2 | logiikka | loģika |
| J271380 | immerhin | B2 | sentään | tomēr |
| J132412 | das Finale | B2 | finaali | fināls |
| J982401 | der Feigling | B2 | pelkuri | gļēvulis |
| J498722 | hoffnungslos | B2 | toivoton | bezcerīgs |
| J662776 | pervers | B2 | perverssi | perverss |
| J295775 | der Freak | B2 | friikki | dīvainis |
| J931399 | vorsprechen | B2 | käydä koe-esiintymisessä | noklausīties (aktierim) |
| J345278 | einfangen | B2 | vangita | noķert |
| J859984 | hierbei | B2 | tässä | pie tam |
| J818024 | der Highway | B2 | moottoritie | šoseja |
| J515035 | der Altar | B2 | alttari | altāris |
| J398800 | die Autopsie | B2 | ruumiinavaus | autopsija |
| J518882 | der Stopp | B2 | seis | stop |
| J186374 | verfluchen | B2 | lahjakas | nolādēt |
| J567288 | quasi | B2 | tavallaan | tā teikt |
| J719023 | abgefahren | B2 | sairas • traks | traks (sarunvalodā) |
| J834168 | die Schublade | B2 | laatikko | atvilktne |
| J294004 | ermorden | B2 | murhata | noslepkavot |
| J848952 | futtern | B2 | mässäillä | ēst (sarunvalodā) |
| J729407 | verhungern | B2 | kuolla nälkään | nomirt badā |
| J646266 | der Kommissar | B2 | komisario | komisārs |
| J262990 | das Privileg | B2 | etuoikeus | privilēģija |
| J206805 | der Knabe | B2 | poika | zēns |
| J934821 | das Experiment | B2 | koe | eksperiments |
| J531172 | erstechen | B2 | puukottaa kuoliaaksi | nodurt |
| J535665 | der Sektor | B2 | sektori | sektors |
| J430627 | anfahren | B2 | ajaa päälle | uzbraukt |
| J233451 | zukommen | B2 | lähestyä | tuvoties |
| J341740 | der Herzog | B2 | herttua | hercogs |
| J108798 | anderthalb | B2 | puolitoista | pusotra |
| J254628 | der Kardinal | B2 | kardinaali | kardināls |
| J827059 | besorgt | B2 | huolestunut | norūpējies |
| J431560 | durchgeknallt | B2 | sekaisin | sajucis |
| J464092 | der Teddy | B2 | nalle | rotaļu lācītis |
| J790267 | der Teufel | B2 | paholainen | velns |
| J846804 | bunkern | B2 | hamstrata | uzkrāt |
| J977777 | sexuell | B2 | seksuaalinen | seksuāls |
| J237457 | ausrasten | B2 | raivostua | zaudēt savaldību |
| J416996 | sichergehen | B2 | varmistua | pārliecināties |
| J869698 | wegschicken | B2 | lähettää pois | aizsūtīt prom |
| J802157 | ruinieren | B2 | pilata | sabojāt |
| J623706 | betreten | B2 | astua sisään | ieiet |
| J937121 | runterkommen | B2 | tulla alas | nokāpt lejā |
| J653974 | involvieren | B2 | sotkea | iesaistīt |
| J763201 | das Archiv | B2 | arkisto | arhīvs |
| J539540 | die Prinzessin | B2 | prinsessa | princese |
| J858972 | aufsteigen | B2 | nousta | pacelties |
| J117759 | professionell | B2 | ammattimainen | profesionāls |
| J819504 | der Segen | B2 | siunaus | svētība |
| J887828 | losgehen | B2 | alkaa | sākties |
| J366748 | dran | B2 | vuorossa | klāt |
| J437908 | der Araber | B2 | arabi | arābs |
| J254085 | der Chinese | B2 | kiinalainen | ķīnietis |
| J406634 | der Gouverneur | B2 | kuvernööri | gubernators |
| J402580 | ernennen | B2 | nimittää | iecelt |
| J918234 | das Koma | B2 | kooma | koma |
| J178827 | zehn | B2 | kymmenen | desmit |
| J954700 | umlegen | B2 | siirtää | nolikt (citādi) |
| J846866 | die Kompanie | B2 | komppania | rota |
| J933247 | zerrissen | B2 | revitty | saplēsts |
| J703920 | der Single | B2 | sinkku | neprecēts cilvēks |
| J570743 | aufwachsen | B2 | kasvaa aikuiseksi | uzaugt |
| J469319 | drauf | B2 | päällä | virsū |
| J500426 | keineswegs | B2 | ei suinkaan | nekādā ziņā |
| J650335 | sacht | B2 | hellästi | viegli |
| J240388 | die Ressource | B2 | resurssi | resurss |
| J393305 | die Formel | B2 | kaava | formula |
| J107114 | bereithalten | B2 | pitää valmiina | turēt gatavībā |
| J848423 | vorgehen | B2 | toimia | rīkoties |
| J471144 | die Funktion | B2 | toiminto | funkcija |
| J371131 | spendieren | B2 | tarjota | izmaksāt |
| J861966 | beeindrucken | B2 | tehdä vaikutus | atstāt iespaidu |
| J807187 | ausrauben | B2 | ryöstää | aplaupīt |
| J266858 | profitieren | B2 | hyötyä | gūt labumu |
| J409833 | der Thron | B2 | valtaistuin | tronis |
| J905356 | der Tumor | B2 | kasvain | audzējs |
| J836226 | das Set | B2 | sarja | komplekts |
| J865765 | zur | B2 | -lle | uz (zu + der) |
| J510145 | pennen | B2 | nukkua | gulēt (sarunvalodā) |
| J790575 | doof | B2 | tyhmä | stulbs |
| J813947 | egoistisch | B2 | itsekäs | egoistisks |
| J952900 | hiermit | B2 | täten | ar šo |
| J426722 | der Assistent | B2 | avustaja | asistents |
| J229547 | apropos | B2 | muuten | starp citu |
| J839814 | die Dankbarkeit | B2 | kiitollisuus | pateicība |
| J252786 | leidenschaftlich | B2 | intohimoinen | kaislīgs |
| J395862 | der Schwachsinn | B2 | jama | muļķības |
| J964109 | sicherlich | B2 | varmasti | noteikti |
| J996507 | zart | B2 | hento | maigs |
| J709495 | der Kater | B2 | kollikissa | runcis |
| J724572 | die Kutsche | B2 | vaunut | kariete |
| J585784 | anvertrauen | B2 | uskoa | uzticēt |
| J806569 | woraus | B2 | mistä | no kā |
| J699251 | die Enge | B2 | ahtaus | šaurība |
| J216421 | der Leutnant | B2 | luutnantti | leitnants |
| J212365 | weiterhin | B2 | edelleen | arī turpmāk |
| J404589 | der Spinner | B2 | hörhö | trakulis |
| J244620 | staatlich | B2 | valtion | valsts |
| J223945 | irgendjemand | B2 | joku | kāds |
| J407069 | die Veranda | B2 | kuisti | veranda |
| J156413 | kichern | B2 | kikattaa | ķiķināt |
| J824640 | auftauchen | B2 | ilmestyä | parādīties |
| J267024 | die Klippe | B2 | kallio | klints |
| J392171 | hochgehen | B2 | räjähtää | uzsprāgt |
| J134000 | medizinisch | B2 | lääketieteellinen | medicīnisks |
| J998721 | verdorben | B2 | pilaantunut | sabojāts |
| J526386 | der Applaus | B2 | aplodit | aplausi |
| J777904 | einmalig | B2 | ainutkertainen | vienreizējs |
| J728851 | anstatt | B2 | sen sijaan että | tā vietā |
| J926032 | der Astronaut | B2 | astronautti • astronauts | astronauts |
| J964087 | das Visier | B2 | tähtäin | tēmeklis |
| J455445 | der Roboter | B2 | robotti | robots |

## B2 — partija 03/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J646711 | das Pfund | B2 | punta | mārciņa |
| J410999 | nachkommen | B2 | tulla perässä | nākt pakaļ |
| J385647 | der Pirat | B2 | merirosvo | pirāts |
| J560089 | der Chauffeur | B2 | autonkuljettaja | šoferis |
| J676312 | der Kommandant | B2 | komentaja | komandieris |
| J459409 | das Echo | B2 | kaiku | atbalss |
| J988214 | das Anwesen | B2 | kartano | muiža |
| J765302 | das Biest | B2 | peto | zvērs |
| J919086 | talentiert | B2 | lahjakas • talantīgs | talantīgs |
| J662239 | der Krach | B2 | meteli | troksnis |
| J588821 | hinweg | B2 | yli | pāri |
| J783602 | der Kurier | B2 | kuriiri | kurjers |
| J756871 | derzeit | B2 | tällä hetkellä | pašlaik |
| J127295 | der Albtraum | B2 | painajainen | murgs |
| J504949 | enorm | B2 | valtava | milzīgs |
| J952082 | die Kommode | B2 | lipasto | kumode |
| J783889 | entfernt | B2 | kaukainen | attāls |
| J687888 | verfehlen | B2 | ohittaa | netrāpīt |
| J110171 | das Motto | B2 | tunnuslause | devīze |
| J587841 | auffangen | B2 | ottaa kiinni | noķert |
| J951634 | der Sumpf | B2 | suo | purvs |
| J604236 | ergehen | B2 | käydä | klāties |
| J202423 | beschneiden | B2 | leikata | apgriezt |
| J553944 | der Impuls | B2 | impulssi | impulss |
| J897803 | die Pest | B2 | rutto | mēris |
| J912941 | bedrohlich | B2 | uhkaava | draudīgs |
| J624758 | vorbeikommen | B2 | poiketa | iegriezties |
| J790629 | der Franzose | B2 | ranskalainen | francūzis |
| J398972 | der Pudel | B2 | villakoira | pūdelis |
| J797346 | das Segel | B2 | purje | bura |
| J460176 | weswegen | B2 | miksi | kāpēc |
| J809090 | die Perspektive | B2 | näkökulma | perspektīva |
| J511033 | der Gewinner | B2 | voittaja | uzvarētājs |
| J397154 | der Schuft | B2 | roisto | nelietis |
| J869768 | wundervoll | B2 | ihana | brīnišķīgs |
| J143957 | widerfahren | B2 | tapahtua | notikt (ar kādu) |
| J293674 | das Exemplar | B2 | kappale | eksemplārs |
| J326769 | rumlaufen | B2 | kuljeskella | staigāt apkārt |
| J844551 | der Zwang | B2 | pakko | piespiešana |
| J739406 | der Engel | B2 | enkeli | eņģelis |
| J680915 | bluffen | B2 | bluffata | blefot |
| J350535 | der Berliner | B2 | berliiniläinen | berlīnietis |
| J414488 | wehren | B2 | puolustautua | aizstāvēties |
| J211565 | der Geier | B2 | korppikotka | grifs |
| J518648 | vorwerfen | B2 | moittia | pārmest |
| J995857 | nee | B2 | ei | nē |
| J358742 | beeindruckt | B2 | vaikuttunut | iespaidots |
| J446800 | angucken | B2 | katsoa | apskatīt |
| J188801 | wegschicken | B2 | näkymätön | aizsūtīt prom |
| J500587 | der Karton | B2 | pahvilaatikko | kartona kaste |
| J649606 | exzellent | B2 | erinomainen | izcils |
| J281901 | zerbrechen | B2 | rikkoutua | saplīst |
| J907574 | reingehen | B2 | mennä sisään • ieiet iekšā | ieiet iekšā |
| J230402 | das Tausend | B2 | tuhat | tūkstotis |
| J434662 | der Junior | B2 | nuorempi | juniors |
| J890996 | der Mandant | B2 | päämies | klients (advokāta) |
| J731820 | liebevoll | B2 | rakastava | mīlošs |
| J434093 | die Statue | B2 | patsas | statuja |
| J545528 | der Ranger | B2 | metsänvartija | mežsargs |
| J717947 | mitbekommen | B2 | huomata | uztvert |
| J416082 | wonach | B2 | mitä | pēc kā |
| J568780 | verloren | B2 | kadonnut | pazudis |
| J907664 | die Drohne | B2 | drooni | drons |
| J440704 | das Medium | B2 | meedio | medijs |
| J345986 | lesbisch | B2 | lesbo | lesbisks |
| J781974 | freigeben | B2 | vapauttaa | atbrīvot |
| J453408 | piepen | B2 | piipata | pīkstēt |
| J924289 | erschaffen | B2 | luoda | radīt |
| J309286 | der Sensor | B2 | anturi | sensors |
| J926175 | lausig | B2 | surkea | nožēlojams |
| J279383 | japanisch | B2 | japanilainen | japāņu |
| J989932 | drunter | B2 | alla | apakšā |
| J960787 | der Spion | B2 | vakooja | spiegs |
| J749286 | amerikanisch | B2 | ameerika | amerikāņu |
| J701608 | mitfahren | B2 | tulla kyytiin | braukt līdzi |
| J402841 | ahnen | B2 | aavistaa | nojaust |
| J332486 | die Rakete | B2 | raketti | raķete |
| J276671 | die Galaxie | B2 | galaksi | galaktika |
| J621955 | nachsehen | B2 | tarkistaa | pārbaudīt |
| J787993 | der Boss | B2 | pomo | boss |
| J182406 | abhauen | B2 | häipyä | aizlaisties |
| J496167 | wegkommen | B2 | päästä pois | tikt prom |
| J496477 | der Whisky | B2 | viski | viskijs |
| J201232 | der Tempel | B2 | temppeli | templis |
| J395167 | wobei | B2 | kusjuures | pie kam |
| J199766 | flippen | B2 | heittää kolikkoa | uzsist (monētu) |
| J467929 | bewusstlos | B2 | tajuton | bezsamaņā |
| J554515 | klappern | B2 | kolista | klabēt |
| J112219 | weglaufen | B2 | juosta pois | aizbēgt |
| J885193 | die Kreatur | B2 | olento • radījums | radījums |
| J148966 | scannen | B2 | skannata | skenēt |
| J804188 | bedauerlich | B2 | valitettava | nožēlojams |
| J795770 | die Folter | B2 | kidutus | spīdzināšana |
| J723642 | der Pirat | B2 | arkisto | pirāts |
| J766383 | wollen | B2 | haluta | gribēt |
| J356730 | die Version | B2 | versio | versija |
| J677611 | hinterlassen | B2 | jättää jälkeensä | atstāt |
| J748692 | erneut | B2 | jälleen | atkal |
| J735460 | die Info | B2 | tieto | informācija |
| J543177 | hinkriegen | B2 | onnistua | padarīt |
| J122306 | wissenschaftlich | B2 | tieteellinen | zinātnisks |
| J859824 | wiederkommen | B2 | tulla takaisin | atnākt atpakaļ |
| J693198 | der Besitz | B2 | omistus | īpašums |
| J359068 | reinlegen | B2 | huijata | piemānīt |
| J341604 | adoptieren | B2 | adoptoida | adoptēt |
| J163239 | der Sultan | B2 | sulttaani | sultāns |
| J209137 | evakuieren | B2 | evakuoida | evakuēt |
| J775375 | der Generator | B2 | generaattori | ģenerators |
| J550591 | der Italiener | B2 | italialainen | itālis |
| J768184 | fernhalten | B2 | pitää loitolla | turēt pa gabalu |
| J263669 | weltweit | B2 | maailmanlaajuisesti | pasaulē |
| J351358 | bestens | B2 | erinomaisesti | vislabāk |
| J294974 | hinrichten | B2 | teloittaa | sodīt ar nāvi |
| J130282 | aufteilen | B2 | jakaa | sadalīt |
| J777531 | der Ermittler | B2 | tutkija | izmeklētājs |
| J105099 | naiv | B2 | naiivi | naivs |
| J299017 | auftreiben | B2 | hankkia | sadabūt |
| J803094 | wobei | B2 | jolloin | pie kam |
| J527029 | der Komplize | B2 | rikoskumppani | līdzdalībnieks |
| J811380 | durchstehen | B2 | kestää | izturēt |
| J482822 | das Angesicht | B2 | kasvot | seja |
| J818169 | die Wurzel | B2 | italialainen | sakne |
| J430561 | riskant | B2 | riskialtis | riskants |
| J523038 | talentiert | B2 | lahjakas | talantīgs |
| J158738 | nervig | B2 | ärsyttävä | kaitinošs |
| J976717 | italienisch | B2 | italialainen | itāļu |
| J316309 | der Drink | B2 | drinkki | dzēriens |
| J191269 | selbe | B2 | sama | tas pats |
| J926345 | kooperieren | B2 | tehdä yhteistyötä | sadarboties |
| J891338 | die Unschuld | B2 | viattomuus | nevainība |
| J344324 | der Trip | B2 | matka | brauciens |
| J644358 | der General | B2 | kenraali | ģenerālis |
| J475092 | auflegen | B2 | lopettaa puhelu | nolikt klausuli |
| J546541 | verbannen | B2 | karkottaa | izraidīt |
| J529118 | quitt | B2 | sujut | kvit |
| J852805 | erstklassig | B2 | ensiluokkainen | pirmklasīgs |
| J170916 | der Angreifer | B2 | hyökkääjä | uzbrucējs |
| J407849 | festnehmen | B2 | pidättää | aizturēt |
| J324364 | verstorben | B2 | edesmennyt | miris |
| J665058 | taugen | B2 | kelvata | derēt |
| J158801 | davonlaufen | B2 | hätiköity | aizbēgt |
| J902378 | zusammenbrechen | B2 | romahtaa | sabrukt |
| J155175 | anstarren | B2 | tuijottaa | blenzt |
| J218600 | homosexuell | B2 | homoseksuaalinen | homoseksuāls |
| J167785 | der Marsch | B2 | marssi | maršs |
| J743202 | auffinden | B2 | löytää | atrast |
| J399758 | nirgendwohin | B2 | ei mihinkään | nekur |
| J808060 | rausholen | B2 | saada ulos | izvilkt ārā |
| J211126 | die Schenke | B2 | krouvi | krogs |
| J461694 | antik | B2 | antiikkinen | antīks |
| J878647 | hierhin | B2 | tänne | šurp |
| J678076 | wegtreten | B2 | poistua rivistä | atkāpties |
| J286528 | der Euro | B2 | euro | eiro |
| J980638 | der Inspektor | B2 | tarkastaja | inspektors |
| J630622 | beinhalten | B2 | sisältää | ietvert |
| J648309 | stundenlang | B2 | tuntikausia | stundām ilgi |
| J770705 | bewirken | B2 | saada aikaan | panākt |
| J102611 | der Klient | B2 | asiakas | klients |
| J552236 | die Wut | B2 | raivo | niknums |
| J672690 | wegnehmen | B2 | ottaa pois | atņemt |
| J191480 | antreten | B2 | aloittaa | stāties (amatā) |
| J136848 | aufdecken | B2 | paljastaa | atklāt |
| J374345 | der Pfeil | B2 | nuoli | bulta |
| J939749 | der Look | B2 | tyyli | izskats |
| J420716 | schmuggeln | B2 | salakuljettaa | kontrabandēt |
| J117615 | die Wanze | B2 | lude | blakts |
| J984339 | das Meeting | B2 | kokous | sanāksme |
| J325049 | schiefgehen | B2 | mennä pieleen | neizdoties |
| J602578 | kontaktieren | B2 | ottaa yhteyttä | sazināties |
| J254881 | die Episode | B2 | jakso | sērija |
| J771000 | woran | B2 | mihin | pie kā |
| J443448 | der/das Level | B2 | taso | līmenis |
| J375383 | die Depression | B2 | masennus | depresija |
| J110234 | der Donut | B2 | kestää | virtulis |
| J405147 | das Tagebuch | B2 | päiväkirja | dienasgrāmata |
| J619520 | die Allianz | B2 | liittouma | alianse |
| J369727 | technisch | B2 | tekninen | tehnisks |
| J737831 | der/das Radar | B2 | tutka | radars |
| J750330 | der Admiral | B2 | amiraali | admirālis |
| J391210 | irisch | B2 | irlantilainen | īru |
| J993779 | die Zauberei | B2 | taikuus | burvestība |
| J758223 | pusten | B2 | puhaltaa | pūst |
| J183658 | hingehen | B2 | mennä sinne | aiziet turp |
| J968144 | erstatten | B2 | korvata | atlīdzināt |
| J733194 | durchdrehen | B2 | seota | zaudēt savaldību |

## B2 — partija 04/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J784543 | heimkommen | B2 | tulla kotiin | pārnākt mājās |
| J755721 | der Bischof | B2 | piispa | bīskaps |
| J347284 | vermasseln | B2 | sössiä | sabojāt |
| J778496 | ihretwegen | B2 | hänen takiaan | viņas dēļ |
| J959150 | der Herrscher | B2 | hallitsija | valdnieks |
| J893355 | der Tower | B2 | lennonjohtotorni | vadības tornis |
| J294690 | fesseln | B2 | sitoa | sasiet |
| J171474 | eiskalt | B2 | jääkylmä | ledusauksts |
| J987988 | vormachen | B2 | näyttää mallia | parādīt priekšā |
| J690785 | die Einsamkeit | B2 | yksinäisyys | vientulība |
| J857756 | die Ehrlichkeit | B2 | rehellisyys | godīgums |
| J357762 | West | B2 | länsi | rietumi |
| J210378 | stattdessen | B2 | sen sijaan | tā vietā |
| J659447 | der/das Kilo | B2 | kilo | kilograms |
| J664364 | bemerkenswert | B2 | huomattava | ievērojams |
| J994816 | basieren | B2 | perustua | balstīties |
| J436154 | anfassen | B2 | koskea | pieskarties |
| J299108 | vergeben | B2 | antaa anteeksi | piedot |
| J403545 | die Predigt | B2 | viattomuus | sprediķis |
| J342125 | aufbauen | B2 | rakentaa | uzbūvēt |
| J978156 | unsichtbar | B2 | näkymätön | neredzams |
| J469178 | reinkommen | B2 | tulla sisään | ienākt |
| J483287 | neidisch | B2 | kateellinen | skaudīgs |
| J540636 | irgend | B2 | jokin | kaut |
| J817861 | die Suche | B2 | haku | meklēšana |
| J644531 | andermal | B2 | toisella kertaa | citreiz |
| J529284 | die Abreise | B2 | lähtö | aizbraukšana |
| J528910 | schubsen | B2 | tönäistä | pagrūst |
| J250033 | der Master | B2 | magistrikraad | maģistra grāds |
| J677861 | der Jet | B2 | suihkukone | reaktīvā lidmašīna |
| J699878 | die Kreatur | B2 | olento | radījums |
| J292629 | geheimnisvoll | B2 | salaperäinen | noslēpumains |
| J965264 | genetisch | B2 | geneettinen | ģenētisks |
| J938467 | pur | B2 | puhdas | tīrs |
| J376435 | anstatt | B2 | selle asemel et | tā vietā |
| J204292 | das Outfit | B2 | asu | tērps |
| J818260 | das Dinner | B2 | illallinen | vakariņas |
| J194352 | der Farmer | B2 | maanviljelijä | fermeris |
| J256230 | die Mama | B2 | äiti | mamma |
| J215001 | der Informant | B2 | ilmiantaja | informators |
| J854282 | mitspielen | B2 | osallistua | spēlēt līdzi |
| J173829 | hegen | B2 | vaalia | lolot |
| J831923 | hinkommen | B2 | päästä perille | nokļūt |
| J260211 | erstaunlich | B2 | hämmästyttävä | pārsteidzošs |
| J330060 | rummachen | B2 | hyväillä | skūpstīties |
| J911753 | quietschen | B2 | narista | čīkstēt |
| J815201 | weitergehen | B2 | jatkaa matkaa | iet tālāk |
| J716461 | stellvertretend | B2 | varahenkilö | vietnieka |
| J943814 | die Suite | B2 | sviitti | luksusnumurs |
| J192190 | das Kokain | B2 | kokaiini | kokaīns |
| J783424 | aua | B2 | auts | ai |
| J884836 | inspirieren | B2 | inspiroida | iedvesmot |
| J531837 | wegkommen | B2 | minema saama | tikt prom |
| J998693 | der Liebhaber | B2 | rakastaja | mīlētājs |
| J974069 | der Psychiater | B2 | psykiatri | psihiatrs |
| J214018 | spanisch | B2 | espanjalainen | spāņu |
| J343487 | der Bock | B2 | pukki | āzis |
| J861987 | benommen | B2 | pökerryksissä | apdullis |
| J279540 | offensichtlich | B2 | ilmeisesti | acīmredzami |
| J563407 | die Uhrzeit | B2 | kellonaika | pulksteņa laiks |
| J933720 | herausfinden | B2 | selvittää | noskaidrot |
| J120343 | das Geschrei | B2 | huuto | kliegšana |
| J319058 | der Knast | B2 | vankila | cietums |
| J718600 | charmant | B2 | viehättävä | burvīgs |
| J727772 | die Magd | B2 | piika | kalpone |
| J886362 | zueinander | B2 | toisiaan kohtaan | vienam pret otru |
| J527515 | die Website | B2 | verkkosivusto | tīmekļa vietne |
| J798632 | der Fluch | B2 | kirous | lāsts |
| J113954 | der Deal | B2 | diili | darījums |
| J507778 | letztendlich | B2 | loppujen lopuksi | galu galā |
| J833034 | die Zivilisation | B2 | sivilisaatio | civilizācija |
| J249372 | das Anzeichen | B2 | merkki | pazīme |
| J274763 | vorbeischauen | B2 | poiketa | ienākt ciemos |
| J959182 | herumlaufen | B2 | kävellä ympäriinsä | staigāt apkārt |
| J673781 | ausleihen | B2 | lainata | aizņemties |
| J426122 | nirgendwohin | B2 | mitte kuhugi | nekur |
| J673395 | das Dynamit | B2 | dynamiitti | dinamīts |
| J280613 | vorerst | B2 | toistaiseksi | pagaidām |
| J219805 | der Wal | B2 | valas | valis |
| J681660 | umbringen | B2 | tappaa | nogalināt |
| J216024 | davonkommen | B2 | selvitä | izsprukt |
| J947530 | der Schurke | B2 | konna | nelietis |
| J190231 | misstrauisch | B2 | epäluuloinen | neuzticīgs |
| J562914 | der Aufstand | B2 | kapina | sacelšanās |
| J400204 | die Wende | B2 | käänne | pagrieziens |
| J389814 | zurecht | B2 | syystä | pareizi |
| J312157 | die Mutti | B2 | äiti | mammīte |
| J198006 | der Dollar | B2 | dollari | dolārs |
| J126187 | das Quartier | B2 | majoitus | mītne |
| J864824 | eingreifen | B2 | puuttua | iejaukties |
| J745503 | verziehen | B2 | vääristää | saviebt (seju) |
| J794625 | der Riese | B2 | jättiläinen • milzis | milzis |
| J470784 | rammen | B2 | törmätä | ietriekties |
| J460606 | der Herzinfarkt | B2 | sydänkohtaus | infarkts |
| J142454 | davonlaufen | B2 | juosta pakoon | aizbēgt |
| J118942 | der Prophet | B2 | profeetta | pravietis |
| J509512 | die Zeremonie | B2 | seremonia | ceremonija |
| J107893 | der Check | B2 | tarkistus | pārbaude |
| J556783 | eklig | B2 | inhottava | pretīgs |
| J979939 | mies | B2 | kurja | slikts |
| J436024 | untergehen | B2 | upota | nogrimt |
| J913696 | der Anhang | B2 | liite | pielikums |
| J377711 | der Zugriff | B2 | pääsy | piekļuve |
| J120610 | der/das Shuttle | B2 | sukkula | maršruta transports |
| J162659 | der Baron | B2 | paroni | barons |
| J971831 | deaktivieren | B2 | poistaa käytöstä | deaktivizēt |
| J729634 | hinsehen | B2 | katsoa | paskatīties |
| J286423 | physisch | B2 | fyysinen | fizisks |
| J314721 | die Crew | B2 | miehistö | apkalpe |
| J486786 | das Attentat | B2 | salamurhayritys | atentāts |
| J552983 | eigenartig | B2 | omituinen | savāds |
| J556465 | die Emotion | B2 | tunne | emocija |
| J464305 | das Mail | B2 | sähköposti | e-pasts |
| J342404 | die Mission | B2 | tehtävä | misija |
| J713217 | der Diamant | B2 | timantti | dimants |
| J582034 | der Knall | B2 | taso | blīkšķis |
| J514709 | ausliefern | B2 | luovuttaa | izdot |
| J485088 | abschneiden | B2 | ära lõikama | nogriezt |
| J138532 | einbauen | B2 | asentaa | iebūvēt |
| J180492 | entspannen | B2 | rentoutua | atslābināties |
| J784313 | der Ausbruch | B2 | pako | izlaušanās |
| J369006 | vorgeben | B2 | teeskennellä | izlikties |
| J442659 | mittlerweile | B2 | sillä välin | pa to laiku |
| J923460 | verleihen | B2 | lainata | aizdot |
| J680290 | armselig | B2 | surkea | nožēlojams |
| J160781 | die Patrouille | B2 | partio | patruļa |
| J615851 | die Zigarre | B2 | sikari | cigārs |
| J536155 | verfluchen | B2 | kirota | nolādēt |
| J393064 | herbringen | B2 | tuoda tänne | atnest šurp |
| J473408 | die Melodie | B2 | melodia | melodija |
| J603569 | anspannen | B2 | jännittää | sasprindzināt |
| J851879 | der Bandit | B2 | rosvo | bandīts |
| J729997 | die Fee | B2 | keiju | feja |
| J672664 | dahinter | B2 | sen takana | aiz tā |
| J417040 | die Auszeit | B2 | tauko | pārtraukums |
| J669333 | der Brite | B2 | britti | brits |
| J856106 | auffliegen | B2 | paljastua | tikt atklātam |
| J671011 | zuschlagen | B2 | lyödä | iesist |
| J118001 | der Vetter | B2 | serkku | brālēns |
| J699729 | der Pool | B2 | uima-allas | baseins |
| J156640 | aufbringen | B2 | koota | sagādāt |
| J504173 | die Nachbarschaft | B2 | naapurusto | apkaime |
| J400937 | die Villa | B2 | huvila | villa |
| J691359 | das Zeug | B2 | tavarat | lietas |
| J647014 | schnallen | B2 | tajuta | saprast (sarunvalodā) |
| J976974 | besagen | B2 | tarkoittaa | nozīmēt |
| J193504 | die Munition | B2 | ammukset | munīcija |
| J378089 | der Yankee | B2 | jenkki | jenkijs |
| J315960 | loswerden | B2 | päästä eroon | tikt vaļā |
| J378540 | der Papa | B2 | isä | tētis |
| J881791 | arabisch | B2 | arabialainen | arābu |
| J451776 | loslegen | B2 | aloittaa | ķerties klāt |
| J465743 | womit | B2 | millä | ar ko |
| J359017 | psychologisch | B2 | psykologinen | psiholoģisks |
| J233954 | der Zentimeter | B2 | senttimetri | centimetrs |
| J871559 | die Info | B2 | hirnua | informācija |
| J897252 | der Football | B2 | amerikkalainen jalkapallo | amerikāņu futbols |
| J685454 | chinesisch | B2 | kiinalainen | ķīniešu |
| J841600 | ausprobieren | B2 | kokeilla | izmēģināt |
| J228673 | identisch | B2 | identtinen | identisks |
| J635590 | russisch | B2 | venäläinen | krievu |
| J973164 | der Anfall | B2 | kohtaus | lēkme |
| J439874 | krachen | B2 | paukkua | brīkšķēt |
| J912387 | reinlassen | B2 | päästää sisään | ielaist |
| J193400 | keinerlei | B2 | ei minkäänlainen | nekāds |
| J915246 | das Motiv | B2 | motiivi | motīvs |
| J642101 | ungern | B2 | vastumeelselt | negribīgi |
| J175681 | zusammenhalten | B2 | pitää yhtä | turēties kopā |
| J187017 | heulen | B2 | itkeä | raudāt |
| J708134 | der Rebell | B2 | kapinallinen | dumpinieks |
| J528993 | unterliegen | B2 | hävitä | zaudēt |
| J103195 | der Zivilist | B2 | siviili | civiliedzīvotājs |
| J276568 | einbringen | B2 | tuottaa | ienest |
| J507415 | ablaufen | B2 | sujua | noritēt |
| J216826 | hierherkommen | B2 | tulla tänne | atnākt šurp |
| J852130 | beeindruckend | B2 | vaikuttava | iespaidīgs |
| J773719 | ausbrechen | B2 | karata | izbēgt |
| J320916 | die Pasta | B2 | pasta | pasta (makaroni) |
| J248064 | der Clown | B2 | klovni | klauns |
| J526704 | der Produzent | B2 | tuottaja | producents |
| J167408 | der Riese | B2 | jättiläinen | milzis |
| J476298 | abwischen | B2 | pyyhkiä | noslaucīt |
| J469651 | der Raub | B2 | ryöstö | laupīšana |
| J905877 | komplex | B2 | monimutkainen | komplekss |
| J391128 | obdachlos | B2 | koditon | bezpajumtnieks |

## B2 — partija 05/05

| id | vācu vārds | līm. | tulkojums | latviešu nozīme |
|---|---|---|---|---|
| J280810 | schwindlig | B2 | istuutua | reibonīgs |
| J882236 | himmlisch | B2 | taivaallinen | debešķīgs |
| J676559 | simpel | B2 | yksinkertainen | vienkāršs |
| J390974 | runter | B2 | alas | lejā |
| J396095 | zuliebe | B2 | jonkun vuoksi | kāda labad |
| J224058 | die Heirat | B2 | avioliitto | laulības |
| J265920 | beim | B2 | luona | pie (bei + dem) |
| J701852 | aufwecken | B2 | herättää | pamodināt |
| J779509 | hopp | B2 | hop | hop |
| J411136 | der Coach | B2 | samurai | treneris |
| J350398 | heulen | B2 | itkeä • raudāt | raudāt |
| J264091 | hinsetzen | B2 | istuutua | apsēsties |
| J379785 | der Master | B2 | maisterintutkinto | maģistra grāds |
| J999825 | elektronisch | B2 | sähköinen | elektronisks |
| J623485 | wovor | B2 | mitä | no kā |
| J268963 | ansetzen | B2 | määrätä | noteikt (laiku) |
| J535982 | verbannen | B2 | kuriiri | izraidīt |
| J908184 | hinbringen | B2 | viedä | aiznest |
| J565433 | das Gebiss | B2 | hampaisto | zobi |
| J926550 | zusammenarbeiten | B2 | tehdä yhteistyötä | sadarboties |
| J417238 | das Autogramm | B2 | nimikirjoitus | autogrāfs |
| J667721 | die Zelle | B2 | selli | kamera |
| J451677 | durchziehen | B2 | viedä läpi | novest līdz galam |
| J573658 | widerstehen | B2 | vastustaa | pretoties |
| J402460 | die Witwe | B2 | leski | atraitne |
| J259560 | der Cowboy | B2 | cowboy | kovbojs |
| J895628 | erstellen | B2 | laatia | izveidot |
| J405662 | der Helikopter | B2 | suo | helikopters |
| J221180 | definieren | B2 | määritellä | definēt |
| J766089 | tragisch | B2 | traaginen | traģisks |
| J903287 | die Ausschau | B2 | tähystys | raudzīšanās |
| J834532 | die Ranch | B2 | karjatila | rančo |
| J215554 | der Zwerg | B2 | kääpiö | rūķis |
| J143033 | der Psychopath | B2 | psykopaatti | psihopāts |
| J515071 | aufbewahren | B2 | säilyttää | glabāt |
| J253863 | hinlegen | B2 | laskea | nolikt |
| J149798 | schwindlig | B2 | huimaava | reibonīgs |
| J198659 | der Bursche | B2 | nuorukainen | puisis |
| J473421 | die Legende | B2 | legenda | leģenda |
| J376099 | der Trank | B2 | juoma | dzēriens |
| J628181 | ausdenken | B2 | keksiä | izdomāt |
| J434794 | der Diener | B2 | palvelija | kalps |
| J730294 | einjagen | B2 | aiheuttaa | iedvest (bailes) |
| J125136 | schnattern | B2 | pulputa | pļāpāt |
| J963555 | anschreien | B2 | huutaa jollekulle | uzkliegt |
| J385215 | der Krieger | B2 | soturi | karotājs |
| J119396 | entschieden | B2 | päättäväinen | apņēmīgs |
| J769773 | die Predigt | B2 | saarna | sprediķis |
| J658476 | das Argument | B2 | argumentti | arguments |
| J646139 | zufolge | B2 | mukaan | saskaņā ar |
| J415345 | wegwerfen | B2 | heittää pois | izmest |
| J933337 | schnappen | B2 | keskittyminen | sagrābt |
| J904425 | infizieren | B2 | tartuttaa | inficēt |
| J819946 | wimmern | B2 | vinkua | vaidēt |
| J165590 | der Dolch | B2 | tikari | duncis |
| J635901 | die Invasion | B2 | maahanhyökkäys | iebrukums |
| J922214 | erstmal | B2 | ensin | vispirms |
| J352125 | ausstehen | B2 | sietää | ciest |
