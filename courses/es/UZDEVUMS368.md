# UZDEVUMS368 — Spāņu kurss: skaidrojošo kartīšu tulkojums horvātiski (HR), k-01 … k-27 + krāsu akcenti

**Izpildītājs:** Claude (tulkošanas pavedieni). Pārbaudi dara **cits Claude pavediens**, kas tulkošanā nav piedalījies (sk. beigās). Sākts 2026-12-12. Šablons — `UZDEVUMS367.md` (SK) ar visām CS/SK mācībām, pārrakstītām horvātu valodai.

Formāts, lauki, akcentu struktūra un vispārīgie noteikumi — **tieši kā `UZDEVUMS365.md` (PL)**; zemāk visi horvātu valodas noteikumi. Kur 365 saka „poļu”, šeit — „horvātu”.

## Ievade
- `courses/es/cards/lv/k-NN.json` — LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/`, `cards/en/` — apstiprināti; drīkst skatīt nozīmei. `cards/sk/` un `cards/cs/` (apstiprināti, tā pati struktūra) drīkst skatīt kā **formāta un akcentu paraugu**, bet netulko no tiem (kalku risks). `cards/pl/`, `cards/ru/`, `cards/uk/` neizmanto.
- `data/hr/a1.js` … (repo saknē) — vācu kursa horvātu kartītes (`study`): **paraugs horvātu stilam, uzrunai un terminiem** („Glavna ideja: …”, „Oblici: …”, „Zapamti: …”, „Ne miješaj …”, „Pazi: …”).
- `courses/es/lang/hr/vardi.tsv` — apstiprinātās HR glosas (`id level de es glosa avots`) `translation` laukam.
- `courses/es/cards/RULES-kartites.md`, `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` (horvātu valoda pievienota: `hr`), `courses/es/tools/claude_threads/copy_es_blue.py`.

## Izvade
`courses/es/cards/hr/k-NN.json` — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**. Piemēru atslēgas paliek `es`/`lv` (`lv` = horvātu teksts).

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Spāņu vārdi un teikumi skaidrojumos, padomos, salīdzinājumos paliek tieši kā LV (arī `inglés` u. tml.).

**Izņēmums — 4 `comparison[].word` ar LV daļu (tulko horvātiski):** a1:701 `volver a + infinitiv`; b2:1650 `siempre que (svaki put kad)`; b2:1962 `extrañar (u Latinskoj Americi)`; b2:2837 `pasarse (pretjerati)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko horvātiski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļa pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Standardni hrvatski jezik** (Hrvatski pravopis IHJJ — pravopis.hr; Hrvatski jezični portal — hjp.znanje.hr), **ijekavica**, dabiski un īsi, ne vārds vārdā. Saglabā visu LV saturu — neko neizlaid, nepievieno. Bez kalkiem no latviešu, serbu, slovēņu, krievu, angļu.
2. **Uzruna „ti”** (kā `data/hr`): „Zapamti …”, „Ne miješaj …”, „Upotrebljavaj …”, „Kad želiš reći …”, „Možeš …”. Nekad „Vi” skaidrojumos. Piemēru teikumos uzruna tieši kā spāņu teikumā: tú → ti, vosotros → vi, **usted → Vi (ar lielo burtu, iz poštovanja)**, ustedes → vi (pieklājīgi daudzskaitlī var arī „Vi”, ja uzrunā grupu formāli — vienādi visā kartītē).
3. **Horvātu burti** č ć đ š ž — pareizi (č ≠ ć: `čovjek`, `kuća`, `noć`, `čitati`, `već`). Čehu ě ř ů, slovāku ä ô ľ ĺ ŕ ť ď ň, poļu ą ę ł ś ź ż ń, franču à è ç … un kirilica → E. LV burti ā ē ī ū ģ ķ ļ ņ → E.
4. **Spāņu vārdi tekstā paliek nemainīti** un **netiek locīti** (pareizi: „riječ agua”, „s glagolom ser”, „nakon estar”; nepareizi: „sa serom”, „aguu”). Ja vajag locījumu — pirms spāņu vārda horvātu vārds: „glagol”, „riječ”, „oblik”, „izraz”.
5. `explanation[0]` sākas ar **`Glavna ideja:`**, pēc kola **mazais burts** (`Glavna ideja: agua znači …`). LV „Formas: …” (12 kartītēs b1) → **„Oblici: …”**.
6. **Pēdiņas „…”** (U+201E „ un U+201D ” — kā `data/hr` un Hrvatski pravopis), pēdiņas pēdiņās ‚…’. Nelieto “ (U+201C), "…", «…» (skripts → W). Salīdzinājuma piemērā `Spāņu teikums. – Hrvatski prijevod.` ir **tieši viena ` – `**; horvātu daļā citu ` – ` neliec.
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski, nelocīti, pirms tiem horvātu vārds: „u vremenu indefinido”, „u načinu subjuntivo”, „oblik gerundio”, „particip participio” vai vienkārši „participio”. Pārējie horvātiski (kā `data/hr`): imenica, glagol, pridjev, prilog, zamjenica, prijedlog, veznik, **član** (određeni/neodređeni), rod (muški/ženski/srednji), broj (jednina/množina), infinitiv, povratni glagol, **naglasak** (= uzsvars), imperativ, **sprezanje / konjugacija** (darbības vārda formas pa personām; `glagol se spreže`, ne „mijenja se”), izravni/neizravni objekt (lo/le), **glagolski vid: svršeni/nesvršeni**. Spāņu lietvārdiem nav locījumu — „slaže se s imenicom u rodu i broju”.
8. **`translation`** = kartītes vārda nozīme horvātiski, **galvenā nozīme pirmā, mazais burts** (izņemot īpašvārdus un „Vi”), alternatīvas `; ` (glosas ` • ` → `; `), darb. v. infinitīvā (ar `se`, ja vajag: `smijati se`). Glosu ņem pēc `id` (ja nav — pēc `es`); ja LV `translation` satur vēl nozīmi, ko glosa nesedz, pievieno beigās. ≤ 4 daļas.
9. **Latviešu valodai specifiskas piezīmes pielāgo horvātu lasītājam** (~47 kartītes; skripts W „LV oriģināls piemin…”). „latviski …” → par horvātu valodu; ja horvātiski slazda nav — neitrāls skaidrojums par spāņu vārdu. Nekad „latvijski”, „na latvijskom”. Horvātu valodā nav artikulu — LV piezīmes par artikuliem parasti der, pārraksti par horvātu valodu. Drīkst **esošā punktā** pieminēt horvātu analoģiju (vid: indefinido ≈ često svršeni glagol, imperfecto ≈ nesvršeni) vai **viltus draugu horvātu lasītājam** (`la cena` = večera, ne „cijena”; `pero` = ali, ne „pero”; `la boca` = usta, ne „boca”; `malo` = loš, ne „malo”; `nada` = ništa, ne „nada”; `el sol` = sunce, ne „sol”; `sin` = bez, ne „sin”; `la red` = mreža, ne „red”; `el tren` = vlak, ne „tren”; `la rana` = žaba, ne „rana”; `la pila` = baterija, ne „pila”; `la carta` = pismo, ne „karta”; `el vaso` = čaša, ne „vaza”; `la rata` = štakor, ne „rata”; `la ropa` = odjeća, ne „roba”), **bet jaunus punktus nepievieno**. Katru pielāgoto kartīti pieraksti atskaitē (id + kas mainīts).
10. **Lielais burts:** ja spāņu vārds horvātiski vairs nav teikuma sākumā — mazais burts (`Riječ concluido piše se bez naglasnog znaka.`). Lielais — tikai citēta spāņu teikuma sākumā un īpašvārdiem.
11. `el letón` piemērā → „latvijski” (precīzi); skaidrojumos piemēri horvātu lasītājam („na primjer španjolski ili hrvatski”).
12. Vietvārdi pēc horvātu tradīcijas (Madrid, Sevilla, Valencia, Meksiko, London, Pariz); personvārdi (Juan, María) nemainās.
13. Neitrāla, cieņpilna valoda (osoba s invaliditetom u. tml.).

### Mācības no CS/SK (UZDEVUMS366–367), pārrakstītas horvātu valodai
14. **Spāņu ortogrāfiskā akcenta zīme ´ = „naglasni znak”** (`piše se s naglasnim znakom`, `bez naglasnog znaka`; drīkst „akut (´)”). **„naglasak” = tikai uzsvars** (izgovor, naglašeni slog). Nekad „piši naglasak”. Ja vajag, vienreiz paskaidro: u španjolskom znak ´ ne označava duljinu, nego naglasak.
15. **„znači” / „ne znači” + akuzatīvs** — sieviešu dzimtes un dzīvajiem vīriešu dzimtes lietvārdiem: `znači molbu, ženu, zemlju, rižu, muža, oca, proroka, partnera, strica, roditelje` (ne „molba”, „žena”, „muž”). Pēc locījuma maiņas pārliec arī violeto.
16. **Enklītiķi otrajā vietā** (se, si, mi, ti, ga, je, sam, ću …): `…, da se radnja odnosi …` (ne „da radnja se”); enklītiķu secība: `Jučer sam ga vidio` (ne „Jučer ga sam vidio”), `Ne sviđa mi se`, `Dao sam joj ga`. Izvairies no „zamjenica se …” → „povratna zamjenica pokazuje da …”.
17. Nav horvātu termina „srednji član” → „član srednjeg roda”, „srednji rod”; `translation` vārdus ņem no glosas.
18. **Izrunas norādes [ … ] pārraksti horvātam**, nekopē no LV: hielo [jelo] (horvātu „ie” lasa kā divus patskaņus — tāpēc [jelo], ne [ielo]); horvātu lasītājam ll/y ≈ [j], ñ ≈ [nj], ch ≈ [č], j ≈ [h], z/ce/ci (Spānijā) ≈ angļu th.
19. **Piemēra tulkojumā neizlaid nevienu spāņu teikuma daļu** (arī `por favor` → `molim`), pat ja LV to izlaidusi.
20. Aizgūtiem vārdiem pārbaudi horvātu nozīmi (`vizita` = ārstu apgaita → `posjet`); `claras` (ūdens) = `bistre`, ne „čiste”.
21. Termins darbības vārda formām: `spreže se` / `ima oblike` (ne „mijenja se”).
22. `translation`: ja glosa satur viena vārda dzimtes formas (`nijedan • nijedna • nijedno`), liec tikai pamatformu; ja glosas nozīme nāk no vācu vārda un kartītei neder (a1:351 `el país` — DE „Land” → „selo” = el campo), to nelikt. Galvenā nozīme vienmēr pirmā.
23. **Laiks un vids piemēros pēc spāņu teikuma:** `El sábado … vamos` = `idemo` (vienreiz), ne „obično idemo” (regulāri = los sábados → `subotom`). **Spāņu presente tulko ar nesvršeni prezent**; svršeni prezent horvātiski neatkarīgā teikumā nav ne tagadne, ne nākotne (`odmori se` ir imperatīvs!) — to lieto tikai palīgteikumā (`kad dođem`, `ako uspiješ`). Nākotne — futur I: **`pisat ću`, `čitat ćeš`** (bez -i pirms ću; ne „pisaću”), `ići ću`, `doći ćemo`. Attiecas arī uz `comparison[].example`.
25. `translation`: glosu, kas atrasta pēc `es` (cita kartīte, cits DE vārds), neliek, ja tā neatbilst LV `translation`; DE daudznozīmju artefakti (stimmen → „glasovati” pie cuadrar) — izņemt. Glosas precizējumus iekavās nemet ārā. `translation` nedrīkst būt pretrunā ar kartītes piezīmēm (b1:951: „gutati; žderati”, ne „žderati” pirmais). Glosu, ko kartīte pati pretstata citam spāņu vārdam, nelikt.
26. Nepievieno jaunu saturu (b1:1312 „ili el aula magna”) un neizlaid LV ierobežotājus („ikdienā”, „parasti”).
27. Pārbaudi, vai horvātu darbības vārds tiešām ir atgriezenisks un kāda ir tā rekcija (`sjetiti se` + ģen., `bojati se` + ģen., `primijetiti` + ak., `gledati vijesti`, `slušati glazbu`); `muka mi je`, `loše mi je`; `nakon što` / `pošto`; pluralia tantum ar zbirni brojevi: `dvoje hlače`, `troje škare` vai `dva para hlača`.
28. Pirms locījuma vai vārda maiņas pārbaudi, vai jaunais horvātu vārds nesakrīt ar zilo (mapa, nota, forma, tema); violetais nedrīkst būt tas pats vārds, kas zilajā.
29. Horvātu noliegums: `ne` pie darbības vārda + dubultais noliegums (`nitko ništa ne zna`, `niti jede niti pije`) — piezīmēm jābūt patiesām.
30. Reālijas: alus `stupnjevi` = alkohols tikai, ja tā rakstīts (`Koliko posto alkohola ima…`); `la frutería` = voćarna / prodavaonica voća; LV „jo” = jer / budući da (ne „što… to”).
31. Ja spāņu vārds sakrīt ar horvātu (para, a, no, da), raksti „riječ para”, „veznik a”, ne „s para”. Cilmei: „dolazi od”, „izvedeno je od”. `upravo sada` = tieši tagad (ne „tikko” = `upravo`/`maloprije`); „Prije sat vremena” = pirms stundas.

### Horvātu specifiski
32. **Bez srbizmiem / bosnismiem / ekavicas** (skripts: ekavicu un daļu srbizmu ķer Hunspell, daļu — W „nevēlami vārdi”; pārējos pārbaudītājs): nepareizi → pareizi: `lep, videti, mleko, dete` → `lijep, vidjeti, mlijeko, dijete`; `hiljada` → `tisuća`; `voz` → `vlak`; `hleb/hljeb` → `kruh`; `šta` → `što`; `ko, neko` → `tko, netko`; `tačka, tačno` → `točka, točno`; `uopšte` → `uopće`; `kafa` → `kava`; `istorija` → `povijest`; `nauka` → `znanost`; `hemija, Evropa` → `kemija, Europa`; `porodica` → `obitelj`; `sedmica` → `tjedan`; `uslov` → `uvjet`; `saobraćaj` → `promet`; `vazduh` → `zrak`; `lekar` → `liječnik`; `apoteka` → `ljekarna`; `bioskop` → `kino`; `pozorište` → `kazalište`; `opština` → `općina`; `čas` (stunda skolā) → `sat`; `uveče` → `navečer`; `sto` (galds) → `stol`; `krompir` → `krumpir`; `paradajz` → `rajčica`; `organizovati, definisati` → `organizirati, definirati`; `izvinite` → `oprostite / ispričavam se`; `spanski` → `španjolski`; mēneši — `siječanj, veljača, …`. **Infinitīvs, ne „da + prezent”**: `moram ići`, `želim spavati`, `mogu doći` (ne „moram da idem”); jautājums ar `li`: `Govoriš li…?`, `Je li to…?` (ne „Da li govoriš…?”).
33. Perfekts: `napisao sam`, `počela si`, `došli smo` (palīgverbs otrajā vietā: `Jučer sam počeo…`); 3. personā ar `je`/`su` (`počeo je`, `Počeo je…`). Vīriešu -o: `vidio, htio, mogao, rekao` (ne „video, hteo”).
34. **Komati pēc Hrvatski pravopis:** palīgteikums **pēc** galvenā ar `da`, `jer`, `kad`, `ako`, `što`, `dok` parasti **bez komata** (`Mislim da je to dobro.`, `Ne dolazim jer sam bolestan.`); palīgteikums **pirms** galvenā (inversija) — ar komatu (`Kad dođeš, nazovi me.`); komats pirms `a`, `ali`, `nego`, `već` (pretstats); paskaidrojošais `koji` — ar komatiem, ierobežojošais — bez.

### Pārņemtās SK mācības (k-01…k-27)
35. `translation`: glosas vārdu, kas tajā pašā kartītē ir **cita salīdzinājuma vārda nozīme** (a1:413 „voljeti” = amar, a1:435 „uhvatiti” = agarrar, a1:358 „glasan” = alto), neliek.
36. `učiti španjolski` (ne „učiti na španjolskom”); `čini mi se da je to dobra ideja`; `znači roditelje` (akuzatīvs arī daudzskaitlī).
37. Neliec blakus horvātu `se` un spāņu `se`/`si`/`a`/`no` („se se”, „se a”) — pirms spāņu vārda raksti „zamjenica se”, „riječ si”, „prijedlog a”, „negacija no”.
38. **Violetajā darbības vārdam vienmēr ar `se`/`si`, ja tas ir blakus** (`učim se`, `smije se`, `sviđa mi se` → violetais `sviđa … se` nav apakšvirkne → iekrāso `sviđa`; ja `se` stāv tieši blakus — `bojim se`). SK tulkotāji to izlaida simtiem reižu (explanation/tip/important arī: `opeći se`).
39. Imperatīvu tulko tieši pēc spāņu personas (`Pesa` → `Izvažite, molim…` usted; `Pesa` tú → `Izvaži`), bez liekiem „mi”, „vi”.
41. Ja horvātu vārds rakstās tāpat kā spāņu forma (`pacijent` ≠ paciente — der; bet `tema`, `forma`), violetajā to neliek, ja tas ir tas pats vārds, kas zilajā.
42. **Piemēros salīdzinājuma vārdiem (comparison[].word formas examples[].es) zilais + violetais obligāti.** gen_accents tos neatrod konjugētās formās → **pēc gen_accents palaid `python3 tools/claude_threads/copy_es_blue.py hr sk k-NN`** (pārnes examples[].es zilos no apstiprinātās SK; spāņu teksts vienāds), tad check rāda E katram piemēram bez violetā — pievieno violetos ar roku.
43. `cjenkati se` (ne „pregovarati o cijeni” sadzīvē), `praviti se da` / `pretvarati se da`, `do skorog viđenja`, `prijaviti (na carini)`. `po zanimanju` = pēc profesijas; por vocación = `iz uvjerenja / iz poziva`.
44. Rekcija: `pomagati razvoju` (dat.), komats pirms salīdzinājuma „kao” tikai, ja seko teikums ar darbības vārdu; `koji` (ne „takav, tko”).
45. Zilā slazda dēļ nepārveido teikumu negramatiski — labāk izņem vārdu no zilā.
46. Neraksti „Bez se znači X <infinitiv>” → „Glagol X bez se znači …”; neraksti „peče se s asar” (= kopā ar) → „… kaže se asar, ne tostar”.
47. `za tjedan dana` / `u roku od tjedna` (en una semana, termiņš) ≠ `tijekom` (= kamēr, laikā).
49. Vispārīgu/ierastu presente — nesvršeni (`ne dopušta`, `odmaram se`, `razvija`). Nepievieno „uvijek/odmah/još”, ja spāņu teikumā to nav.
50. Horvātu prievārds tieši pirms spāņu vārda — `sa zamjenicom se`, `s prijedlogom a`, `s glagolom estar` (ne „sa se”, „s a”, „s estar”). `drago mi je` / `veseo sam` — pēc konteksta. Ja horvātu vārds aptver abas spāņu nozīmes (strana, jezik), LV pretstatu nekopē mehāniski.

## Krāsu akcenti (`sectionAccents`) — kā UZDEVUMS365/366/367
- `python3 courses/es/tools/gen_accents.py cards/hr/k-NN.json cards/hr/k-NN.json` ieliek zilos un daļu violeto; tad `python3 courses/es/tools/claude_threads/copy_es_blue.py hr sk k-NN …`; **violetos pārskati katrai kartītei ar roku**.
- **blue** = spāņu vārds/formas; **purple** = horvātu atbilsme tieši tādā formā, kā tekstā (`malom`, `mlađi`, `napisao`); **green** = `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds, bez dublikātiem, tukšas krāsas neraksta.
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un pieraksti atskaitē.
- Darbības vārdiem iekrāso formu ar `se`/`si`, ja tieši blakus (`kupit ću`, `vraćam se`); izteicienam — izteicienu (`tener prisa` → `žurim se`). Vienus palīgvārdus (`u`, `na`, `s`, `sa`, `iz`, `do`, `k`, `ne`, `se`, `si`, `bi`, `sam`, `je`, `ću`) neiekrāso.
- **Zilo slazdi** (horvātu vārdi, kas raksta tāpat kā spāņu): `a`, `o`, `u`, `e`, `da`, `dan`, `ti`, `tu`, `te`, `se`, `si`, `mi`, `me`, `ne`, `no`, `ni`, `sin`, `sol`, `red`, `nada`, `malo`, `mala`, `boca`, `rana`, `tren`, `rata`, `para`, `dar`, `pero`, `pila`, `forma`, `nota`, `mapa`, `foto`, `kilo`, `plan`, `tema`, `masa`, `vino`, `solo`, `lista`, `mama`, `papa`. Ja zilais termins tekstā ir **horvātu** vārds (skripts W „ir arī hr vārds”) — izņem to no zilā vai pārfrāzē horvātu teikumu, lai horvātu vārds neatkārtotos („a” → „i/dok”, „forma” → „oblik”, „tu” → „ovdje”, „da” → „kako/neka”, „se” → pārveido).

## Pārbaude (obligāti)
```
cd courses/es
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py hr cards/hr/k-NN.json …
```
- **E = 0.** Spāņu tekstu nekad nemaini, lai apietu skriptu.
- **W** — izskati katru; izlabo kļūdas; pareizos atstāj un uzskaiti atskaitē (grupās). W „nevēlami vārdi” (srbizmi) — gandrīz vienmēr labo.

## Neatkarīgā pārbaude (otrs pavediens)
Pārbaudes pavediens tulkošanā nepiedalās un tulkotāja atskaiti neredz. Tas palaiž skriptu, salīdzina **katru** kartīti ar LV oriģinālu (nozīme, nekas nav izlaists, dabiska standarta horvātu valoda bez srbizmiem un ekavicas, uzruna, termini, vids/laiks, violeto pareizība, zilo slazdi) un raksta labojumus `id<TAB>lauks<TAB>vecais<TAB>jaunais<TAB>iemesls` + akcentu labojumus. Labojumus ievieš `tools/claude_threads/apply_review.py hr TAG k-NN …`.

### Mācības no HR k-01…k-03 pārbaudes (2026-12-12)
51. Emfāze = `isticanje` (`Tú dolazi za isticanje`), ne „naglasak” (noteikums 14). `obvezan` (ne „obavezan”).
52. Enklītiķis otrajā vietā arī pēc garas pirmās frāzes: `Nedjeljom poslijepodne se odmaram`, `Poslije ručka se malo odmaram`; `Koliko te je stajao auto?` (palīgverbs neizkrīt). Horvātu `se`/`u`/`mi` nestāv tieši blakus tādam pašam spāņu vārdam („o prelazi u u” → pārfrāzē).
53. Ierastu darbību — nesvršeni (`Zaspivam gledajući televiziju`, ne „Zaspim”); presente ar skaidru nākotnes nozīmi (`Te lo digo luego`, `Te escribo cuando llegue`) drīkst tulkot ar futur I (`Reći ću ti`, `Napisat ću ti`). Violetais uz `je`/`su` saliktā formā pieļaujams (kā SK/CS).
54. Pēc noliegta `imati` — ģenitīvs (`Nemam nikakve ideje`).
55. (k-24…k-27) `dojmiti se`, `sviđati se` + datīvs (`mi se dojmila`, ne „me se”); enklītiķis pēc sākuma apstākļa (`U jesen su jeleni…`, `Na tržnici se uvijek cjenkam`). Noteikums 50 arī iekavās (`sa zamjenicom se`, `s prijedlogom de`, `s članom el`). `flertati` (ne „flertovati”). `vratiti istom mjerom` = atriebties — pateicībai `uzvratiti uslugu`.
56. (k-20…k-23) Pēc tulkošanas pārbaudi, ka katra `comparison[i]` nozīme un piemērs atbilst tā paša `i` vārdam (b1:3305 visi trīs bija nobīdīti). Spontānai darbībai `samo od sebe` (ne „X se samo”). `osjećati se poniženim` (instr.), `zadovoljiti se čime`; standarta vārdi (`lim za pečenje`, ne „pleh”). Formulā „Glavna ideja: X znači …” vārds „znači” nav violets. `O vienes o te quedas` = `Ili dolaziš ili ostaješ` (ne pavēle).
57. (k-16…k-19) Noteikums 50 — šablons: `Sa zamjenicom se — …; bez nje — …`, `s članom el`, `s prijedlogom con`, `s glagolom estar`, `rečenica s veznikom que` (tulkotājs „sa se” lietoja ~45×). Perfekta 3. personā enklītiķis neizkrīt: `Pas me je ugrizao`, `Mama me je izgrdila` (`je` izkrīt tikai pēc `se`). `u tijeku` (ne „u toku”). `toliko … koliko` (ne „toliko kao”). Ieradumi — nesvršeni (`Za doručak tostiram`, ne „prepečem”). `u dobi od devedeset godina` (ne „u devedesetoj godini” = 89 g.).
58. (k-12…k-15) Violetajā futūru raksta kopā ar `ću/će`, ja tieši blakus (`Tražit ću`). Noteikums 35 precizēts: glosas vārdu atstāj, ja jau LV `translation` satur nozīmi, kas sakrīt ar LV salīdzinājuma nozīmi. `Prije je nizak nego visok` (ne „Prije je nizak” — lasās „agrāk”).
59. (k-08…k-11) „znači” + akuzatīvs arī dzīvajiem vīr. dz. uz -ac/-ar/-ef (`blizanca`, `pedijatra`, `šefa`, `boga`, `strica`) — k-08…11 kļūda 20×. `me/te/ga je` — palīgverbu neizkrīt (`Tata me je naučio`, `Bilo me je sram`). Spāņu presente kā apsolījums/nākotne (`te ayudo`, `te llamo`) → futur I. Violetais nedrīkst sakrist ar citu vārdu tajā pašā tekstā (`na` → `u španjolskom`).
60. (k-04…k-07) Violetais ar `se` arī explanation/tip/important laukos. `veznik` tikai saikļiem; que/quien/el cual relatīvā nozīmē → „povezuje rečenice”, „odnosna zamjenica”. Arī `indicativo` paliek spāniski, nelocīts (ne „indikativ”, „indefinidu”, „subjuntivu”). Solījums / vienreizēja nākotne pēc „kad dođem” → futur I.
61. **Pēc visām pārbaudēm ar skriptu (HR, 2026-12-12):** `s/sa` + spāņu vārds → `s prijedlogom de`, `s članom el`, `s veznikom que`, `s glagolom estar`, `s oblikom hay`, `sa zamjenicom se` (59× visos failos; „Ne miješaj X s Y” → `s izrazom por eso`). Salīdzinājumu nobīde (kā b1:3305) pārbaudīta ar trigrammu salīdzinājumu pret cards/sk — citu nobīžu nav.
