# UZDEVUMS366 — Spāņu kurss: skaidrojošo kartīšu tulkojums čehiski (CS), k-01 … k-27 + krāsu akcenti

**Izpildītājs:** Claude (tulkošanas pavediens). Pārbaudi dara **cits Claude pavediens**, kas tulkošanā nav piedalījies (sk. beigās). Izmēģinājums sākts ar `k-01` (2026-12-12).

Formāts, lauki, akcentu struktūra un vispārīgie noteikumi — **tieši kā `UZDEVUMS365.md` (PL)**; zemāk visi čehu valodas noteikumi. Kur 365 saka „poļu”, šeit — „čehu”.

## Ievade
- `courses/es/cards/lv/k-NN.json` — LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/`, `cards/en/` — apstiprināti; drīkst skatīt nozīmei un akcentu paraugam. `cards/pl/` drīkst skatīt kā formāta paraugu (tā pati struktūra, apstiprināts), **bet netulko no poļu valodas** (kalku risks). `cards/ru/`, `cards/uk/` neizmanto.
- `data/cs/a1.js` … (repo saknē) — vācu kursa čehu kartītes (`study`): **paraugs čehu stilam, uzrunai un terminiem** („Hlavní myšlenka: …”, „Tvary: …”, „Pamatuj …”, „Nepleť si …”).
- `courses/es/lang/cs/vardi.tsv` — apstiprinātās CS glosas (`id level de es glosa avots`) `translation` laukam.
- `courses/es/cards/RULES-kartites.md`, `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` (čehu valoda pievienota).

## Izvade
`courses/es/cards/cs/k-NN.json` — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**. Piemēru atslēgas paliek `es`/`lv` (`lv` = čehu teksts).

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Spāņu vārdi un teikumi skaidrojumos, padomos, salīdzinājumos paliek tieši kā LV (arī `inglés` u. tml.).

**Izņēmums — 4 `comparison[].word` ar LV daļu (tulko čehiski):** a1:701 `volver a + infinitiv`; b2:1650 `siempre que (pokaždé, když)`; b2:1962 `extrañar (v Latinské Americe)`; b2:2837 `pasarse (přehánět)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko čehiski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļa pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Spisovná čeština** (pareizrakstība pēc ÚJČ — prirucka.ujc.cas.cz, SSJČ/SSČ), dabiski un īsi, ne vārds vārdā. Saglabā visu LV saturu — neko neizlaid, nepievieno. Bez kalkiem no latviešu, poļu, krievu, angļu.
2. **Uzruna „ty”** (kā `data/cs`): „Pamatuj …”, „Nepleť si …”, „Používej …”, „Když chceš říct …”, „Můžeš …”. Nekad „vy/Vy” kā pieklājības forma skaidrojumos. Piemēru teikumos uzruna tieši kā spāņu teikumā (tú → ty, vosotros → vy, usted → vy (zdvořile), ustedes → vy).
3. **Čehu burti** á č ď é ě í ň ó ř š ť ú ů ý ž — pareizi (ů ≠ ú: dům, ale úkol). Poļu/slovāku/franču burti (ą ę ł ś ź ż ń ć ľ ĺ ŕ ô ä à è ç …) un kirilica → E. LV burti ā ē ī ū ģ ķ ļ ņ → E.
4. **Spāņu vārdi tekstā paliek nemainīti** un **netiek locīti** (pareizi: „slovo agua”, „se slovesem ser”, „po estar”; nepareizi: „se serem”, „aguou”). Ja vajag locījumu — pirms spāņu vārda čehu vārds: „sloveso”, „slovo”, „tvar”, „výraz”.
5. `explanation[0]` sākas ar **`Hlavní myšlenka:`**, pēc kola **mazais burts** (`Hlavní myšlenka: agua znamená …`). LV „Formas: …” (12 kartītēs b1) → **„Tvary: …”**.
6. **Pēdiņas „…“** (U+201E „ un U+201C “), pēdiņas pēdiņās ‚…‘. Nelieto ” (U+201D), "…", «…» (skripts → W). Salīdzinājuma piemērā `Spāņu teikums. – Český překlad.` ir **tieši viena ` – `**; čehu daļā citu ` – ` neliec.
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski, nelocīti, pirms tiem čehu vārds: „v čase indefinido”, „způsob subjuntivo”, „tvar gerundio”, „participio”. Pārējie čehiski: podstatné jméno, sloveso, přídavné jméno, příslovce, zájmeno, předložka, spojka, člen (určitý/neurčitý), rod (mužský/ženský), číslo (jednotné/množné), infinitiv, zvratné sloveso, přízvuk, rozkazovací způsob, **časování** (darbības vārda formas pa personām), předmět přímý/nepřímý (lo/le), vid dokonavý/nedokonavý. Spāņu lietvārdiem nav locījumu — „shoduje se s podstatným jménem v rodě a čísle”.
8. **`translation`** = kartītes vārda nozīme čehiski, **galvenā nozīme pirmā, mazais burts** (glosas `lang/cs/vardi.tsv` sākas ar lielo — pārveido uz mazo, izņemot īpašvārdus), alternatīvas `; ` (glosas ` • ` → `; `), darb. v. nenoteiksmē (ar `se`/`si`, ja vajag). Glosu ņem pēc `id` (ja nav — pēc `es`); ja LV `translation` satur vēl nozīmi, ko glosa nesedz, pievieno beigās. ≤ 4 daļas.
9. **Latviešu valodai specifiskas piezīmes pielāgo čehu lasītājam** (~47 kartītes; skripts W „LV oriģināls piemin…”). „latviski …” → par čehu valodu; ja čehiski slazda nav — neitrāls skaidrojums par spāņu vārdu. Nekad „lotyšsky”, „v lotyštině”. Čehu valodā nav artikulu — LV piezīmes par artikuliem parasti der, pārraksti par čehu valodu. Drīkst **esošā punktā** pieminēt čehu analoģiju (vid: indefinido ≈ často dokonavý, imperfecto ≈ nedokonavý) vai **viltus draugu čehu lasītājam** (`la cena` = večeře, ne „cena”; `el pan` = chléb, ne „pán”; `la ropa` = oblečení, ne „ropa”; `el pero`/`pero` = ale, ne „pero”; `la hora` = hodina, ne „hora”; `la carta` = dopis, ne „karta”; `la bota` = vysoká bota), **bet jaunus punktus nepievieno**. Katru pielāgoto kartīti pieraksti atskaitē (id + kas mainīts).
10. **Lielais burts:** ja spāņu vārds čehiski vairs nav teikuma sākumā — mazais burts (`Slovo concluido se píše bez přízvuku.`). Lielais — tikai citēta spāņu teikuma sākumā un īpašvārdiem.
11. `el letón` piemērā → „lotyština” (precīzi); skaidrojumos piemēri čehu lasītājam („třeba španělština nebo čeština”).
12. Vietvārdi pēc čehu tradīcijas (Madrid, Sevilla, Valencie, Mexiko, Londýn, Paříž); personvārdi (Juan, María) nemainās.
13. Neitrāla, cieņpilna valoda (osoba se zdravotním postižením u. tml.).

### Mācības no k-01 izmēģinājuma (neatkarīgā pārbaude, 2026-12-12)
14. **Spāņu ortogrāfiskā akcenta zīme = „čárka”** (`píše se s čárkou`, `bez čárky`, kā `data/cs`). **„přízvuk” = tikai uzsvars** (výslovnost, přízvučná slabika). Nekad „piš přízvuk”.
15. **„znamená” / „neznamená” + akuzatīvs** — visiem sieviešu dzimtes un dzīvajiem vīriešu dzimtes lietvārdiem: `znamená prosbu, ženu, zemi, rýži, muže` (ne „prosba”, „žena”, „země”, „muž”). (k-02/03: atkārtojās 8×.) Pēc locījuma maiņas pārliec arī violeto.
16. **Enklītiķi se/si otrajā vietā:** `…, že se děj týká …` (ne „že děj se”). Izvairies no „zájmeno se …” (lasās kā „vietniekvārds parādās”) → „zvratné zájmeno ukazuje, že …”.
17. Nav čehu termina „střední člen” → „člen středního rodu”, „střední rod”; `translation` vārdus ņem no glosas.
18. **Izrunas norādes [ … ] pārraksti čeham**, nekopē no LV: hielo [jelo] (LV „ie” ir divskanis, čehu nav).
19. **Piemēra tulkojumā neizlaid nevienu spāņu teikuma daļu** (arī `por favor` → `prosím`), pat ja LV to izlaidusi.
20. Aizgūtiem vārdiem pārbaudi čehu nozīmi (`vizita` = ārstu apgaita, ne vizīte → `návštěva`); `claras` (ūdens) = `průzračné`, ne „čisté”.
21. Termins darbības vārda formām: `časují se` (ne „mění se”).
22. `translation`: ja glosa satur viena vārda dzimtes formas (`žádný • žádná • žádné`), liec tikai pamatformu; ja glosas nozīme nāk no vācu vārda un kartītei neder (a1:351 `el país` — DE „Land” → „venkov” = el campo), to nelikt. Galvenā nozīme vienmēr pirmā.
23. Laika nozīme piemēros pēc spāņu teikuma: `El sábado … vamos` = `jdeme` (vienreiz), ne „chodíme” (regulāri = los sábados). Čehu dokonavá tagadne (`odpočine`, `zazpívá`) = nākotne — spāņu presente tulko ar nedokonavý.

### Mācības no k-04…k-27 pārbaudes (6 pārbaudītāji, 2026-12-12)
24. Noteikums 15 attiecas arī uz dzīvajiem vīriešu dzimtes (`znamená tátu, proroka, partnera, strýce`) — atkārtojās katrā daļā.
25. `translation`: glosu, kas atrasta pēc `es` (cita kartīte, cits DE vārds), neliek, ja tā neatbilst LV `translation`; DE daudznozīmju artefakti arī LV `translation` (stimmen → „hlasovat” pie cuadrar) — izņemt. Glosas precizējumus iekavās nemet ārā. `translation` nedrīkst būt pretrunā ar kartītes piezīmēm (b1:951: „hltat; žrát”, ne „žrát” pirmais). Glosas „mající …” pārveido dabiski.
26. Nepievieno jaunu saturu (b1:1312 „nebo el aula magna”) un neizlaid LV ierobežotājus („ikdienā”, „parasti”).
27. Pārbaudi, vai čehu darbības vārds tiešām ir atgriezenisks (`zbrojit`, `unášet` — bez se); `všimnout si` + ģenitīvs; `dívat se na zprávy`; `je mi zle`; `poté, co` ar komatu; pomnožná jména ar druhové číslovky (`dvoje šaty`).
28. Pirms locījuma vai vārda maiņas pārbaudi, vai jaunais čehu vārds nesakrīt ar zilo (mapa, planeta, nota, gen); violetais nedrīkst būt tas pats vārds, kas zilajā.
29. Čehu noliegums: ne- pie darbības vārda + dubultais noliegums (`ani nejí, ani nepije`), nevis atsevišķs „no” — piezīmēm jābūt patiesām.
31. Glosas vārdu, ko kartīte pati pretstata citam spāņu vārdam, `translation` nelikt (vystupovat = actuar). Ja spāņu vārds sakrīt ar čehu (hora, a), raksti „slovem hora”, ne „s hora”. Cilmei: „je odvozeno od”, ne „pochází od”. `právě teď` = tieši tagad (ne „tikko”); „Před hodinou” = pirms stundas.
30. Reālijas: alus `stupně` čeham = ekstrakts, ne alkohols (`Kolik procent alkoholu má…`); `la frutería` = obchod s ovocem; LV „jo” = jo/tāpēc ka (ne „čím… tím”).

## Krāsu akcenti (`sectionAccents`) — kā UZDEVUMS365
- `python3 courses/es/tools/gen_accents.py cards/cs/k-NN.json cards/cs/k-NN.json` ieliek zilos un daļu violeto; **violetos pārskati katrai kartītei ar roku**.
- **blue** = spāņu vārds/formas; **purple** = čehu atbilsme tieši tādā formā, kā tekstā (`malém`, `mladší`, `napsal`); **green** = `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds, bez dublikātiem, tukšas krāsas neraksta.
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un pieraksti atskaitē.
- Darbības vārdiem iekrāso formu ar `se`/`si`, ja blakus (`koupu se`); izteicienam — izteicienu (`tener prisa` → `spěchám`). Vienus palīgvārdus (`v`, `na`, `s`, `z`, `do`, `k`, `ne`, `se`, `si`, `by`) neiekrāso.
- **Zilo slazdi** (čehu vārdi, kas raksta tāpat kā spāņu): `a`, `o`, `se`, `si`, `mi`, `ti`, `tu`, `ten`, `ve`, `no`, `para`, `pan`, `dar`, `pero`, `ropa`, `hora`, `bota`, `pila`, `forma`, `nota`, `mapa`, `radio`, `foto`, `drama`, `kilo`, `lista`. Ja zilais termins tekstā ir **čehu** vārds (skripts W „ir arī cs vārds”) — izņem to no zilā vai pārfrāzē čehu teikumu, lai čehu vārds neatkārtotos („a” → „i/přičemž”, „forma” → „tvar/podoba”, „se” → pārfrāzēt). Renderētājs iekrāso VISAS termina vietas tekstā.

## Pārbaude (obligāti)
```
cd courses/es
HUNSPELL_CACHE=/home/claude/cache ES_HUNSPELL=/home/claude/es/cache/es_ES python3 tools/check_cards_lang.py cs cards/cs/k-NN.json …
```
- **E = 0.** Spāņu tekstu nekad nemaini, lai apietu skriptu.
- **W** — izskati katru; izlabo kļūdas; pareizos atstāj un uzskaiti atskaitē (grupās).

## Neatkarīgā pārbaude (otrs pavediens)
Pārbaudes pavediens tulkošanā nepiedalās un tulkotāja atskaiti neredz. Tas palaiž skriptu, salīdzina **katru** kartīti ar LV oriģinālu (nozīme, nekas nav izlaists, dabiska čehu valoda, uzruna, termini, violeto pareizība, zilo slazdi) un raksta labojumus `id<TAB>lauks<TAB>vecais<TAB>jaunais<TAB>iemesls`. Labojumus ievieš ar `tools/fix_cards_text.py cs labojumi.tsv` (bez pēdējās kolonnas).
