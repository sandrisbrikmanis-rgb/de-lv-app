# UZDEVUMS367 — Spāņu kurss: skaidrojošo kartīšu tulkojums slovāciski (SK), k-01 … k-27 + krāsu akcenti

**Izpildītājs:** Claude (tulkošanas pavedieni). Pārbaudi dara **cits Claude pavediens**, kas tulkošanā nav piedalījies (sk. beigās). Sākts 2026-12-12. Šablons — `UZDEVUMS366.md` (CS) ar visām CS mācībām, pārrakstītām slovāku valodai.

Formāts, lauki, akcentu struktūra un vispārīgie noteikumi — **tieši kā `UZDEVUMS365.md` (PL)**; zemāk visi slovāku valodas noteikumi. Kur 365 saka „poļu”, šeit — „slovāku”.

## Ievade
- `courses/es/cards/lv/k-NN.json` — LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/`, `cards/en/` — apstiprināti; drīkst skatīt nozīmei un akcentu paraugam. `cards/cs/` (apstiprināts, tā pati struktūra) drīkst skatīt kā formāta un akcentu paraugu, **bet netulko no čehu valodas** — bohemismu risks (sk. 32). `cards/pl/`, `cards/ru/`, `cards/uk/` neizmanto.
- `data/sk/a1.js` … (repo saknē) — vācu kursa slovāku kartītes (`study`): **paraugs slovāku stilam, uzrunai un terminiem** („Hlavná myšlienka: …”, „Tvary: …”, „Zapamätaj si: …”, „Nezamieňaj …”, „Pozor: …”).
- `courses/es/lang/sk/vardi.tsv` — apstiprinātās SK glosas (`id level de es glosa avots`) `translation` laukam.
- `courses/es/cards/RULES-kartites.md`, `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` (slovāku valoda pievienota: `sk`).

## Izvade
`courses/es/cards/sk/k-NN.json` — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**. Piemēru atslēgas paliek `es`/`lv` (`lv` = slovāku teksts).

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Spāņu vārdi un teikumi skaidrojumos, padomos, salīdzinājumos paliek tieši kā LV (arī `inglés` u. tml.).

**Izņēmums — 4 `comparison[].word` ar LV daļu (tulko slovāciski):** a1:701 `volver a + infinitív`; b2:1650 `siempre que (zakaždým, keď)`; b2:1962 `extrañar (v Latinskej Amerike)`; b2:2837 `pasarse (preháňať)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko slovāciski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļa pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Spisovná slovenčina** (pareizrakstība pēc JÚĽŠ — Pravidlá slovenského pravopisu, KSSJ, slovnik.juls.savba.sk), dabiski un īsi, ne vārds vārdā. Saglabā visu LV saturu — neko neizlaid, nepievieno. Bez kalkiem no latviešu, čehu, krievu, angļu.
2. **Uzruna „ty”** (kā `data/sk`): „Zapamätaj si …”, „Nezamieňaj …”, „Používaj …”, „Keď chceš povedať …”, „Môžeš …”. Nekad „vy/Vy” kā pieklājības forma skaidrojumos. Piemēru teikumos uzruna tieši kā spāņu teikumā (tú → ty, vosotros → vy, usted → vy (zdvorilo), ustedes → vy).
3. **Slovāku burti** á ä č ď é í ĺ ľ ň ó ô ŕ š ť ú ý ž — pareizi. **Ritmiskais likums** (rytmické krátenie): divas garas zilbes pēc kārtas parasti nav (`krásny`, ne „krásný”; `píšu`, `chválim` — izņēmumi pēc Pravidiel). Čehu burti ě ř ů, poļu ą ę ł ś ź ż ń ć, franču à è ç … un kirilica → E. LV burti ā ē ī ū ģ ķ ļ ņ → E.
4. **Spāņu vārdi tekstā paliek nemainīti** un **netiek locīti** (pareizi: „slovo agua”, „so slovesom ser”, „po estar”; nepareizi: „so serom”, „aguy”). Ja vajag locījumu — pirms spāņu vārda slovāku vārds: „sloveso”, „slovo”, „tvar”, „výraz”.
5. `explanation[0]` sākas ar **`Hlavná myšlienka:`**, pēc kola **mazais burts** (`Hlavná myšlienka: agua znamená …`). LV „Formas: …” (12 kartītēs b1) → **„Tvary: …”**.
6. **Pēdiņas „…“** (U+201E „ un U+201C “), pēdiņas pēdiņās ‚…‘. Nelieto ” (U+201D), "…", «…» (skripts → W). Salīdzinājuma piemērā `Spāņu teikums. – Slovenský preklad.` ir **tieši viena ` – `**; slovāku daļā citu ` – ` neliec.
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski, nelocīti, pirms tiem slovāku vārds: „v čase indefinido”, „spôsob subjuntivo”, „tvar gerundio”, „participio”. Pārējie slovāciski: podstatné meno, sloveso, prídavné meno, príslovka, zámeno, predložka, spojka, člen (určitý/neurčitý), rod (mužský/ženský), číslo (jednotné/množné), infinitív (neurčitok), zvratné sloveso, prízvuk, rozkazovací spôsob, **časovanie** (darbības vārda formas pa personām), predmet priamy/nepriamy (lo/le), vid dokonavý/nedokonavý. Spāņu lietvārdiem nav locījumu — „zhoduje sa s podstatným menom v rode a čísle”.
8. **`translation`** = kartītes vārda nozīme slovāciski, **galvenā nozīme pirmā, mazais burts** (izņemot īpašvārdus), alternatīvas `; ` (glosas ` • ` → `; `), darb. v. nenoteiksmē (ar `sa`/`si`, ja vajag). Glosu ņem pēc `id` (ja nav — pēc `es`); ja LV `translation` satur vēl nozīmi, ko glosa nesedz, pievieno beigās. ≤ 4 daļas.
9. **Latviešu valodai specifiskas piezīmes pielāgo slovāku lasītājam** (~47 kartītes; skripts W „LV oriģināls piemin…”). „latviski …” → par slovāku valodu; ja slovāciski slazda nav — neitrāls skaidrojums par spāņu vārdu. Nekad „lotyšsky”, „v lotyštine”. Slovāku valodā nav artikulu — LV piezīmes par artikuliem parasti der, pārraksti par slovāku valodu. Drīkst **esošā punktā** pieminēt slovāku analoģiju (vid: indefinido ≈ často dokonavý, imperfecto ≈ nedokonavý) vai **viltus draugu slovāku lasītājam** (`la cena` = večera, ne „cena”; `el pan` = chlieb, ne „pán”; `la ropa` = oblečenie, ne „ropa”; `pero` = ale, ne „pero”; `la hora` = hodina, ne „hora”; `la carta` = list, ne „karta”; `la bota` = čižma; `el vaso` = pohár, ne „váza”), **bet jaunus punktus nepievieno**. Katru pielāgoto kartīti pieraksti atskaitē (id + kas mainīts).
10. **Lielais burts:** ja spāņu vārds slovāciski vairs nav teikuma sākumā — mazais burts (`Slovo concluido sa píše bez dĺžňa.`). Lielais — tikai citēta spāņu teikuma sākumā un īpašvārdiem.
11. `el letón` piemērā → „lotyština” (precīzi); skaidrojumos piemēri slovāku lasītājam („napríklad španielčina alebo slovenčina”).
12. Vietvārdi pēc slovāku tradīcijas (Madrid, Sevilla, Valencia, Mexiko, Londýn, Paríž); personvārdi (Juan, María) nemainās.
13. Neitrāla, cieņpilna valoda (osoba so zdravotným postihnutím u. tml.).

### Mācības no CS (UZDEVUMS366 14–31), pārrakstītas slovāku valodai
14. **Spāņu ortogrāfiskā akcenta zīme ´ = „dĺžeň”** (slovāku nosaukums zīmei: `píše sa s dĺžňom`, `bez dĺžňa`; drīkst „znamienko prízvuku (´)”). **„prízvuk” = tikai uzsvars** (výslovnosť, prízvučná slabika). Nekad „píš prízvuk”. Ja vajag, vienreiz paskaidro: v španielčine dĺžeň neoznačuje dĺžku, ale prízvuk.
15. **„znamená” / „neznamená” + akuzatīvs** — visiem sieviešu dzimtes un dzīvajiem vīriešu dzimtes lietvārdiem: `znamená prosbu, ženu, zem, ryžu, muža, otca, proroka, partnera, strýka` (ne „prosba”, „žena”, „muž”). Pēc locījuma maiņas pārliec arī violeto.
16. **Enklītiķi sa/si otrajā vietā:** `…, že sa dej týka …` (ne „že dej sa”). Izvairies no „zámeno sa …” → „zvratné zámeno ukazuje, že …”.
17. Nav slovāku termina „stredný člen” → „člen stredného rodu”, „stredný rod”; `translation` vārdus ņem no glosas.
18. **Izrunas norādes [ … ] pārraksti slovākam**, nekopē no LV: hielo [jelo] (LV „ie” ir divskanis; slovāku „ie” arī ir divskanis — tāpēc [jelo], ne [ielo]).
19. **Piemēra tulkojumā neizlaid nevienu spāņu teikuma daļu** (arī `por favor` → `prosím`), pat ja LV to izlaidusi.
20. Aizgūtiem vārdiem pārbaudi slovāku nozīmi (`vizita` = ārstu apgaita, ne vizīte → `návšteva`); `claras` (ūdens) = `priezračné`, ne „čisté”.
21. Termins darbības vārda formām: `časujú sa` (ne „menia sa”).
22. `translation`: ja glosa satur viena vārda dzimtes formas (`žiadny • žiadna • žiadne`), liec tikai pamatformu; ja glosas nozīme nāk no vācu vārda un kartītei neder (a1:351 `el país` — DE „Land” → „vidiek” = el campo), to nelikt. Galvenā nozīme vienmēr pirmā.
23. Laika nozīme piemēros pēc spāņu teikuma: `El sábado … vamos` = `ideme` (vienreiz), ne „chodievame” (regulāri = los sábados). Slovāku dokonavá prítomná forma (`odpočinie si`, `zaspieva`) = nākotne — spāņu presente tulko ar nedokonavý.
25. `translation`: glosu, kas atrasta pēc `es` (cita kartīte, cits DE vārds), neliek, ja tā neatbilst LV `translation`; DE daudznozīmju artefakti arī LV `translation` (stimmen → „hlasovať” pie cuadrar) — izņemt. Glosas precizējumus iekavās nemet ārā. `translation` nedrīkst būt pretrunā ar kartītes piezīmēm (b1:951: „hltať; žrať”, ne „žrať” pirmais). Glosu, ko kartīte pati pretstata citam spāņu vārdam, nelikt (vystupovať = actuar).
26. Nepievieno jaunu saturu (b1:1312 „alebo el aula magna”) un neizlaid LV ierobežotājus („ikdienā”, „parasti”).
27. Pārbaudi, vai slovāku darbības vārds tiešām ir atgriezenisks (`zbrojiť`, `unášať` — bez sa); **`všimnúť si` + akuzatīvs** (`všimol si zelené svetlo` — atšķirībā no čehu ģenitīva); `pozerať správy`; `je mi zle`; `potom, čo` ar komatu; pomnožné podstatné mená ar druhové číslovky (`dvoje šaty`, `troje nožnice`).
28. Pirms locījuma vai vārda maiņas pārbaudi, vai jaunais slovāku vārds nesakrīt ar zilo (mapa, planéta, nota, gen); violetais nedrīkst būt tas pats vārds, kas zilajā.
29. Slovāku noliegums: ne- pie darbības vārda + dubultais noliegums (`ani neje, ani nepije`), nevis atsevišķs „no” — piezīmēm jābūt patiesām.
30. Reālijas: alus `stupne` slovākam = ekstrakts, ne alkohols (`Koľko percent alkoholu má…`); `la frutería` = obchod s ovocím; LV „jo” = lebo/pretože (ne „čím… tým”).
31. Ja spāņu vārds sakrīt ar slovāku (hora, a), raksti „slovom hora”, ne „s hora”. Cilmei: „je odvodené od”, ne „pochádza od”. `práve teraz` = tieši tagad (ne „tikko”); „Pred hodinou” = pirms stundas.

### Slovāku specifiski
32. **Bez bohemismiem** (čehu vārdi/formas slovāku tekstā): nepareizi „děkovat, jo, tvar sloves se mění, dívat se, kterým, aby jsi, poprvé, zajímavý, přízvuk, čárka” → pareizi `ďakovať, áno, mení sa, pozerať sa, ktorým, aby si, prvýkrát, zaujímavý, prízvuk, dĺžeň`. Arī `byť` formas: `bol som`, `by si`, `sme`. Skripts čehu burtus ě ř ů atzīmē E, bet bohemismus bez tiem neredz — tos pārbauda pārbaudītājs.
33. Saliktā pagātne: `urobil som`, `začala si`, `prišli sme` (palīgverbs pēc pirmā akcentētā vārda: `Včera som začal…`); 3. personā bez palīgverba (`začal`).
34. Ievadvārdus un palīgteikumus atdala ar komatiem (`že`, `ktorý`, `keď`, `ak`, `aby`, `lebo`; pirms `a` komatu neliek, izņemot pretstatu/secību pēc Pravidiel).

### Mācības no SK k-01…k-03 pārbaudes (2026-12-12)
35. `translation`: glosas vārdu, kas tajā pašā kartītē ir **cita salīdzinājuma vārda nozīme** (a1:413 „milovať” = amar, a1:435 „chytiť” = agarrar, a1:358 „hlasný” = alto), neliek.
36. `učiť sa španielčinu` (ne „učiť sa po španielsky”); `zdá sa mi, že je to dobrý nápad` (ne „zdá sa mi to dobrý nápad”); `znamená rodičov` (akuzatīvs arī daudzskaitlī dzīvajiem).
37. Neliec blakus slovāku `sa` un spāņu `si`/`a`/`no` („sa si”, „sa a”) — pirms spāņu vārda raksti „slovo”, „zápor”, „spojka”.
38. Violetajā darbības vārdam vienmēr ar `sa`/`si`, ja tas ir blakus (`učím sa`, `páči sa`) — k-01…03 izlaists ~18×.

### Mācības no SK k-08…k-11 pārbaudes
39. Imperatīvu tulko tieši pēc spāņu personas (`Pesa` → `Odváž, prosím, …`), bez liekiem „mi”, „vy”.
40. Bohemismi/kalki: `v zdravom tele` (ne „vo zdravom”), `zobúdzať sa na budík` (ne „s budíkom”); enklītiķis `zatiaľ čo sa brat hrá`.
41. Ja slovāku vārds rakstās tāpat kā spāņu forma (`pacienta`), violetajā to neliek.
42. **Piemēros salīdzinājuma vārdiem (comparison[].word formas examples[].es) zilais + violetais obligāti, kā CS** — k-08…11, k-16…19 tulkotāji tos izlaida (~150 piemēru); labots ar skriptu (zilie no cards/cs) + violetie ar roku.

### Mācības no SK k-24…k-27 pārbaudes
43. Bohemismi: `zjednávať cenu` (ne „jednať o cene”), `tváriť sa, akoby` (ne „robiť, akoby”), `do skorého videnia`, `deklarovať` (ne „precleniť”). `z povolania` = pēc profesijas; por vocación = `z presvedčenia`.
44. Rekcija: `napomáhať rozvoju` (datīvs), `povahy — pováh`; komats pirms salīdzinājuma „ako” tikai, ja seko teikums ar darbības vārdu; `ktorý` (ne „taký, kto”).
46. (k-16…19) Neraksti „Bez se znamená X <slovāku infinitīvs>” → „Sloveso X bez se znamená …”; neraksti „sa pečie s asar” (= kopā ar) → „… sa povie asar, nie tostar”.
47. Bohemismi: `nápoveď` (ne „nápoveda”), `štuchnúť` (ne „šťuchnúť”); `počas` = tā laikā, kamēr (ne termiņš „do týždňa”/en una semana); `dvojimi šatami`.
48. (k-12…15) Noteikums 23 attiecas arī uz `comparison[].example`: spāņu presente ≠ slovāku dokonavá forma (`nedovoľuje`, ne „nedovolí”). Nepievieno „vždy/hneď/ešte”, ja spāņu teikumā to nav. Noteikums 38 (sa/si violetajā) — k-12…15 izlaists ~55×.
49. (k-20…23) Bohemismi: `v poslednom čase` (ne „poslednú dobu”), `ostávať/byť navyše` (ne „prebývať”), `bez ostychu` (ne „bez hanby” = nekaunīgi), `neodvratná` (ne „nevyhnutná” = nepieciešama), seansa = spiritisma seanss. Vispārīgu/ierastu presente — nedokonavý (`nedovoľuje`, `oddychujem`, `rozvíja`). sa/si violetajā arī explanation/tip/important (`spáliť sa`) — k-20…23 izlaists 113×.
50. (k-04…07) Slovāku prievārds tieši pirms spāņu vārda — `so zámenom se`, `s predložkou a`, `so slovesom estar` (ne „so se”, „s a”, „s estar”); „so se” → „so zámenom se” visos SK failos aizstāts ar skriptu (191×). `rád/rada` bez papildinātāja ≠ „priecīgs” → `mám radosť`. Ja slovāku vārds aptver abas spāņu nozīmes (strana, jazyk), LV pretstatu nekopē mehāniski.
45. Zilā slazda dēļ nepārveido teikumu negramatiski (b2:1745) — labāk izņem vārdu no zilā.

## Krāsu akcenti (`sectionAccents`) — kā UZDEVUMS365/366
- `python3 courses/es/tools/gen_accents.py cards/sk/k-NN.json cards/sk/k-NN.json` ieliek zilos un daļu violeto; **violetos pārskati katrai kartītei ar roku**.
- **blue** = spāņu vārds/formas; **purple** = slovāku atbilsme tieši tādā formā, kā tekstā (`malom`, `mladší`, `napísal`); **green** = `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds, bez dublikātiem, tukšas krāsas neraksta.
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un pieraksti atskaitē.
- Darbības vārdiem iekrāso formu ar `sa`/`si`, ja blakus (`kúpem sa`); izteicienam — izteicienu (`tener prisa` → `ponáhľam sa`). Vienus palīgvārdus (`v`, `na`, `s`, `so`, `z`, `do`, `k`, `ne`, `sa`, `si`, `by`, `som`) neiekrāso.
- **Zilo slazdi** (slovāku vārdi, kas raksta tāpat kā spāņu): `a`, `o`, `u`, `si`, `mi`, `ti`, `tu`, `ten`, `no`, `nos`, `so`, `para`, `dar`, `pero`, `ropa`, `hora`, `pila`, `forma`, `nota`, `mapa`, `foto`, `kilo`, `plan`, `sal`. Ja zilais termins tekstā ir **slovāku** vārds (skripts W „ir arī sk vārds”) — izņem to no zilā vai pārfrāzē slovāku teikumu, lai slovāku vārds neatkārtotos („a” → „i/pričom”, „forma” → „tvar/podoba”, „tu” → „sem/tam”).

## Pārbaude (obligāti)
```
cd courses/es
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py sk cards/sk/k-NN.json …
```
- **E = 0.** Spāņu tekstu nekad nemaini, lai apietu skriptu.
- **W** — izskati katru; izlabo kļūdas; pareizos atstāj un uzskaiti atskaitē (grupās).

## Neatkarīgā pārbaude (otrs pavediens)
Pārbaudes pavediens tulkošanā nepiedalās un tulkotāja atskaiti neredz. Tas palaiž skriptu, salīdzina **katru** kartīti ar LV oriģinālu (nozīme, nekas nav izlaists, dabiska slovāku valoda bez bohemismiem, uzruna, termini, violeto pareizība, zilo slazdi) un raksta labojumus `id<TAB>lauks<TAB>vecais<TAB>jaunais<TAB>iemesls` + akcentu labojumus. Labojumus ievieš `tools/claude_threads/apply_review.py sk TAG k-NN …`.
