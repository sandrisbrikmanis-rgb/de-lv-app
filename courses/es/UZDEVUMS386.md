# UZDEVUMS386 — Spāņu kurss: skaidrojošo kartīšu tulkojums rumāniski (RO), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums386-ro-<daļa>` (piem. `codex/uzdevums386-ro-a`).

**Atļauja (repo īpašnieks sandrisbrikmanis-rgb, repo `de-lv-app`):** šim uzdevumam ir atļauts izveidot savu zaru `codex/uzdevums386-ro-<daļa>`, tajā commit un push **tikai savas daļas** failus `courses/es/cards/ro/k-NN.json` un atvērt PR uz `spanu-valoda`. Nekas cits (citi faili, citi zari, merge) nav atļauts. Atkārtoti atļauju neprasi — tā ir dota šeit. Valodas jautājumus lietotājam neuzdod — izlem pats pēc avotiem un šaubas ieraksti PR aprakstā.

**Katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/`, 1 300 kartīšu). Kartīte skaidro **spāņu** vārdu **rumāņu** lasītājam. Šis fails satur visus noteikumus — citus UZDEVUMS failus lasīt nevajag.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- **`courses/es/cards/paraugs-ro.json` — 4 gatavas rumāņu kartītes ar akcentiem (a1:21, a1:78, a1:542, a1:547): stila, formāta un akcentu paraugs. Izlasi pirms darba.** Šīs kartītes savos failos drīkst pārņemt tieši (a1:21, a1:78 — k-01; a1:542, a1:547 — k-04); `gen_accents.py` pārraksta to akcentus, tāpēc pēc akcentu 1.–3. soļa ieliec `sectionAccents` no parauga atpakaļ.
- `courses/es/cards/en/`, `cards/de/` — apstiprināti tulkojumi; drīkst skatīt nozīmei un tam, kurus vārdus iekrāsot. Tulko no LV, ne no EN/DE.
- `data/ro/a1.js`, `data/ro/b1.js` (repo saknē) — vācu kursa rumāņu kartītes (`study`): stils, uzruna, termini.
- `courses/es/lang/ro/vardi.tsv` — apstiprinātās RO glosas (`id level de es glosa avots`) laukam `translation`; `lang/ro/teikumi.tsv`, `lang/ro/verbi.tsv` — apstiprināti teikumi un darbības vārdu formas.
- Šaubu gadījumos — dexonline.ro (DEX, DOOM 3), ja vide to atļauj.

## Izvade
`courses/es/cards/ro/k-NN.json` katram savas daļas failam — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē ar skriptu no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Atslēgas paliek **`es` un `lv`** (`lv` laukā tagad ir rumāņu teksts). Spāņu vārdi un teikumi skaidrojumos, padomos un salīdzinājumos paliek tieši kā LV (`Me defiendo en inglés.` paliek `inglés`).

**Izņēmums — 4 `comparison[].word` ar latviešu daļu (to tulko):** a1:701 `volver a + infinitiv`; b2:1650 `siempre que (ori de câte ori)`; b2:1962 `extrañar (în America Latină)`; b2:2837 `pasarse (a exagera)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko rumāniski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Literārā rumāņu valoda (DOOM 3, DEX)**, dabiski un īsi — tā, kā to rakstītu rumānis, ne vārds vārdā. Saglabā visu LV saturu: neko neizlaid un nepievieno. Bez kalkiem no latviešu/angļu valodas, bez slenga (`mișto, fain, nasol, job`).
2. **Uzruna „tu”:** `Reține …`, `Nu uita …`, `Nu confunda X cu Y`, `Folosește …`, `Nu spune …; corect: …`, `Dacă vrei să spui …`. Nekad `Rețineți / Nu confundați / Folosiți`. Piemēros pēc spāņu teikuma: tú → tu, vosotros → voi, **usted un ustedes → dumneavoastră** (2. pers. daudzsk., mazais burts; pašu vietniekvārdu liec tikai, kur dabiski: `¿Qué quiere usted?` → `Ce doriți?`).
3. **Burti ă â î ș ț — ar KOMATU (ș U+0219, ț U+021B), nekad ar cediļu (ş ţ → E).** `î` vārda sākumā/beigās un aiz priedēkļa (`neînțeles, reîncepe`), `â` vidū; `sunt` (ne `sînt`).
4. **Spāņu vārdi tekstā paliek nemainīti — rumāņu artikulu, galotni vai locījumu tiem NEKAD nepievieno, arī ne ar defisi** (`ser-ul`, `subjuntivoului`, `agua-ei` → E). Rumāņu vārds nes galotni, spāņu vārds stāv aiz tā: `verbul ser`, `formele verbului ser`, `cuvântul agua`, `expresia por eso`, `terminația -ción`, `după prepoziția de`, `la timpul indefinido`.
   - **Galvenais slazds: ļoti daudzi īsi spāņu vārdi rakstās kā rumāņu vārdi.** Spāņu `de, la, a, se, un, o, al, el, te, me, mi, tu, le, da, sus, cine, mai, vino, vine, pierde, forma, nota` u. c. skaidrojumā bez termina lasās kā rumāņu vārds. Vienmēr ar terminu: `prepoziția a`, `prepoziția de`, `articolul la`, `articolul el`, `pronumele se`, `pronumele te`, `conjuncția o`, `forma da`, `cuvântul sus`. Skripts daļu noķer (W), pārējos uzmani pats.
5. `explanation[0]` sākas ar **`Ideea principală:`**, pēc kola **mazais burts** (`Ideea principală: agua înseamnă apă …`); lielais tikai īpašvārdam vai citētam spāņu teikumam. LV „Formas: …” (12 kartītēs) → **`Forme: …`** (latviešu „Formas” skripts var nepamanīt, jo tas ir arī spāņu vārds).
6. **Pēdiņas „…”** (U+201E, U+201D), iekšējās «…». Nelieto “…”, "…", ‘…’. Pēdiņas liec tur, kur LV; **īsos palīgvārdus kā nozīmi liec pēdiņās** (`pero înseamnă „dar”`, `„la”`, `„ci”`, `„de”`), pārējiem var bez (`largo înseamnă lung`).
   **Domuzīme** skaidrojumos „ — ” (kā LV). Salīdzinājuma piemērā `Spāņu teikums. – Propoziție în română.` ir **tieši viena ` – `**; rumāņu daļā citu ` – ` neliec.
7. **Termini** (vienā kartītē vienādi): verb, substantiv, adjectiv, adverb, pronume (personal, reflexiv, posesiv, relativ, demonstrativ), prepoziție, conjuncție, articol hotărât / nehotărât, masculin / feminin, singular / plural, persoana a 3-a singular, infinitiv, imperativ, complement direct / indirect, propoziție subordonată, silabă, vocală, consoană, terminație, rădăcină, `se conjugă ca tener`, `verb neregulat`, `e se schimbă în ie`. Spāņu laiku/izteiksmju nosaukumi, kas LV tekstā ir spāniski, paliek spāniski un bez galotnēm (presente, indefinido, imperfecto, futuro, condicional, subjuntivo, participio, gerundio): `la indefinido`, `după cuando urmează subjuntivo`. Spāņu `subjuntivo` nekad „subjonctiv”; `conjunctiv` — tikai par rumāņu izteiksmi. LV „īstenības izteiksme” → `indicativ`.
   - Spāņu zīme ´ = **`accent grafic`** (`se scrie cu / fără accent grafic`); uzsvars = `accentul cade pe silaba …`, `silabă accentuată`.
   - LV „sarunā / sarunvalodā” = **`în limba vorbită`** (nekad „în conversație”); „ikdienā” = `în limbajul de zi cu zi`; „parasti” = `de obicei`.
8. **`translation`** = kartītes vārda nozīme, galvenā pirmā, mazais burts; darb. v. `a + infinitiv` (`a scrie`, `a se spăla`, `a-și aminti`), lietvārds bez artikula. Ņem **glosu no `lang/ro/vardi.tsv`** pēc `id` (ja nav — pēc `es`); ` • ` → `; `. Ja LV `translation` satur nozīmi, ko glosa nesedz, pievieno beigās (nepazaudē LV nozīmi!). ≤ 4 daļas. Glosas nozīmi, ko kartīte pati piešķir citam salīdzinājuma vārdam, neliec pirmo.
9. **Latviešu valodai specifiskas piezīmes pielāgo rumāņu lasītājam** (~47 kartītes, skripts W „LV oriģināls piemin…”): `în română …`, ja tas ir patiesi; ja ne — neitrāls skaidrojums par spāņu vārdu. Nekad „în letonă” skaidrojumos. Jaunus punktus nepievieno. Katru pielāgoto kartīti uzskaiti PR.
   - **LV „nav artikulu” un dzimtes piezīmes nepārnes mehāniski:** rumāņu valodā IR noteiktais artikuls (pielikts beigās: `casa, omul`) un nenoteiktais (`un, o`), un trīs dzimtes. Patiesie slazdi: spāņu artikuls stāv PIRMS vārda; spāņu valodā aiz prievārda artikuls paliek (`en la mesa` — `pe masă`, `a la estación` — `la gară`); dzimte atšķiras (`el problema, el tema, el idioma` — vīr. dz., rumāniski `problemă, temă` siev. dz.); `el agua` ir siev. dz.
   - **Der (patiesi līdzīgi):** `îmi place` = me gusta, `îmi plac` = me gustan; `mă doare capul` = me duele la cabeza; `am 20 de ani` = tengo 20 años; `o văd pe Ana` ≈ prievārds a pirms personas (Veo a Ana); `se spală` = se lava (bet spāniski aiz infinitīva/pavēles kopā: lavarse); teikuma priekšmetu izlaiž abās valodās (`Plouă` = Llueve, `E important` = Es importante); `a ști să înoți` = saber nadar; `nu X, ci Y` = no X, sino Y; `acasă la Ana` = en casa de Ana; `primul etaj` = primer piso, `parter` = planta baja.
   - **Atšķiras:** `Nimeni nu știe` — Nadie sabe (bez `no`, ja nadie stāv pirms darb. v.); `Vreau să merg` — Quiero ir (infinitīvs); `Dacă aș avea …, aș cumpăra …` — Si tuviera …, compraría …; `mi-e foame / frig / somn / sete` — tengo hambre / frío / sueño / sed; a1:93 `te rog` (lūdzot), `cu plăcere` (atbildot), `poftim` (pasniedzot).
   - **Rumāņu vārds aptver divus spāņu vārdus** (īsts slazds — drīkst pieminēt esošā punktā): `a fi` (ser/estar), `pește` (pez/pescado), `colț` (esquina/rincón), `picior` (pie/pierna), `nepot` (nieto/sobrino), `a împrumuta` (prestar/pedir prestado), `a învăța` (aprender/enseñar), `pentru` (para/por), `limbă` (lengua/idioma), `bilet` (billete/entrada), `lume` (mundo/gente), `timp, vreme` ≈ tiempo.
   - **Viltus draugi rumāņu lasītājam (patiesi):** `largo` = lung ≠ larg (ancho) — a1:352 angļu „large” vietā; `la carta` = scrisoare ≠ carte (el libro); `el vaso` = pahar ≠ vas, vază; `el gimnasio` = sală de sport ≠ gimnaziu; `la firma` = semnătură ≠ firmă (la empresa); `constipado` = răcit ≠ constipat; `embarazada` = însărcinată ≠ jenată; `el suceso` = întâmplare ≠ succes (el éxito); `exprimir` = a stoarce ≠ a exprima (expresar); `contestar` = a răspunde ≠ a contesta (impugnar); `pretender` = a intenționa ≠ a pretinde; `molestar` = a deranja ≠ a molesta; `la carpeta` = dosar ≠ carpetă (la alfombra); `el mapa` = hartă ≠ mapă (la carpeta); `la novela` = roman ≠ nuvelă; `la plata` = argint ≠ plată (el pago); `el timbre` = sonerie ≠ timbru (el sello); `el balón` = minge ≠ balon (el globo); `el pato` = rață ≠ pat (la cama); `la rana` = broască ≠ rană (la herida); `la rata` = șobolan ≠ rată, rață; `el cine` = cinema ≠ cine (quién); `da` = dă ≠ da (sí); `o` = sau ≠ o (una); `el` artikuls ≠ el (él); `la` artikuls ≠ la (a, en); `sus` = săi ≠ sus (arriba); `el vino` = vin, `vino` = a venit ≠ vino! (¡ven!); `vine` = am venit ≠ vine (viene). **Nav viltus draugi** (neraksti, ka ir): `la librería` = librărie, `la nota` = notă, `actual` = actual, `asistir a` = a asista la, `el banco` = bancă (abas nozīmes).
   - **Izruna rumānim:** `z`, `ce/ci` Spānijā ≈ engl. „th”, Latīņamerikā `s` (NE rumāņu `ce/ci`!); `ge/gi`, `j` ≈ `h` aspru (NE rumāņu `ge/gi`); `que/qui` = `che/chi`; `gue/gui` = `ghe/ghi`; `ch` ≈ `ci` din „ciocolată”; `ñ` ≈ `ni` moale; `ll/y` ≈ `i` din „iarbă”; `h` nu se pronunță; `v` = `b`. Izrunas norādes [ … ] pārraksti rumānim (hielo [ielo], bez LV ā ī).
10. **Mazais burts:** valodas, tautības, dienas, mēneši (`spaniol, spaniolă, un spaniol, luni, ianuarie`); lielais — vietvārdi un svētki (`Spania, Crăciun, Paște`). LV teikumi bieži sākas ar spāņu vārdu (`Deber bez infinitīva…`); ja rumāniski tas nav teikuma sākumā, raksti ar mazo.
11. **Īpašvārdi:** personvārdi spāņu rakstībā (Juan, María, Pedro); ģenitīvs/datīvs — vīr. `lui Juan`, siev. uz -a ar galotni (`Anei`, `Martei`; ne „lui Ana”), citi siev. `lui Carmen`. `señora García` → `doamna García`, `señor López` → `domnul López`. Vietvārdi rumāniski: `Spania, Andaluzia, Catalonia, Țara Bascilor, Insulele Canare, Londra, Roma, Mexic, Columbia, America Latină, Marea Mediterană, Letonia, Riga`; `Madrid, Barcelona, Sevilla, Valencia` nemainīti (`la Madrid`, `din Madrid`, `Madridul`). Guardia Civil paliek spāniski.
12. Neitrāla, cieņpilna valoda (`persoană cu dizabilități` — kā RO glosās).

### Rumāņu gramatika — biežākie slazdi (pārbaudi katrā kartītē)
13. **Laiki:** indefinido UN he hablado → **perfect compus** (`a scris`; perfect simplu nelieto); imperfecto → **imperfect** (`scria, era, mergea`); pluscuamperfecto → **mai-mult-ca-perfect** (`plecase`); presente un estar + gerundio → prezent; futuro → `voi scrie`; ir a + infinitivo → `o să scriu` / `urmează să`; condicional → `aș scrie`; compuesto → `aș fi scris`; subjuntivo pēc gribas/nolūka → `să + conjunctiv` (`Vreau să vii`, `ca să …`); pēc cuando nākotnē → `când vei veni / când vii`; `me alegro de que` → `mă bucur că`; `hace dos años` → `acum doi ani`; `desde hace / llevar` → `de doi ani` + prezent; `dentro de` → `peste`; `acabar de` → `tocmai`.
14. **`pe` + vietniekvārda dublēšana** (obligāta personām/noteiktam papildinātājam ar `pe`): `O cunosc pe Ana`, `L-am văzut pe Juan`; datīvā `Îi dau Anei cartea`; relatīvais **`pe care`** + vietniekvārds: `cartea pe care o citesc` (✗ `cartea care citesc`).
15. **Artikuls aiz prievārda:** `la gară, pe masă, în casă` (bez artikula), bet ar apzīmētāju `în casa mea, la gara din Madrid`; `cu` ar artikulu (`cu trenul, cu mașina`). Profesija bez artikula (`Este medic`). `al / a / ai / ale` saskaņa (`o prietenă a Anei`).
16. **Skaitļi:** no 20 (un ja pēdējie divi cipari 00 vai 20–99) — **`de`**: `20 de ani, 100 de euro`, bet `19 ani, 115 ani`; `doi/două`, `doisprezece/douăsprezece` pēc dzimtes; `ora unu, ora două, ora douăsprezece`; `trei și jumătate`, `patru fără un sfert`. `el lunes` → `luni`, `los lunes` → `lunea`.
17. **Saskaņa** dzimtē/skaitlī (īpaši neitrālā: `un scaun nou — scaune noi`), `îmi place filmul / îmi plac filmele`, `trebuie să` nelokāms, `să fii` (tu) ≠ `să fi` (+ participiu), nolieg. pavēle tu: `nu face, nu fi, nu veni, nu te duce` (✗ `nu fă, nu fii`).
18. **Pareizrakstība:** `niciun, nicio` kopā; `odată` (reiz) / `o dată` (vienreiz); `de asemenea`; `voiam` (✗ `vroiam`); `mi-ar plăcea` (✗ `place`); `serviciu`; `decât` tikai ar noliegumu vai salīdzinot (`nu am decât`), citādi `doar, numai`; `din cauza` (slikts) / `datorită` (labs); `mai … decât`, `la fel de … ca`.
19. **Komati:** pirms `dar, însă, ci, iar, deci`; pirms paskaidrojoša relatīvā; aiz palīgteikuma teikuma sākumā. **NAV** pirms `că / să` papildinātāja palīgteikumā (`înseamnă că`, `vreau să`), ne pirms `și / sau` uzskaitījumā. Izvairies no kakofonijas (`că ca…`, `ca că…`), ja var viegli pārfrāzēt.

### Mācības no 25 iepriekšējām valodām (nepieļauj no sākuma)
20. **Neizlaid nevienu spāņu teikuma daļu piemērā:** `por favor` → `te rog / vă rog`, `ya` → `deja / acum`, `ya no` → `nu mai`, `en avión`, `a pie` → `pe jos`, `te presento a` → `ți-o prezint pe`, `ojalá` → `sper că / de-ar …`, `gran`, `todo`, `mismo` — pat ja LV to izlaidusi. Laiks, skaitlis un uzruna pēc spāņu teikuma, arī `comparison[].example`.
21. **Aprauti LV teikumi → pilni rumāņu teikumi:** „Ar ko — con” → `Persoana sau lucrul cu care facem ceva se exprimă prin prepoziția con`; „Ļoti neregulārs: …” → `Verbul este foarte neregulat: …`; „Ikdienā X — Y” → `În limbajul de zi cu zi, X înseamnă Y`. Ne divi koli pēc kārtas. (Īsie `tip` formātā „nozīme — spāņu vārds” drīkst palikt.)
22. LV „X izsaka ar <spāņu vārdu>” → `se exprimă cu / pentru … se folosește verbul …`; ne vārdiski „prin verbul X deschidem”.
23. `comparison[].meaning` — īsta nozīme pamatformā, ne izdomāts pseidosinonīms; ja sakrīt ar `translation`, tas pats vārds + precizējums iekavās. Katra `comparison[i]` nozīme un piemērs pieder tā paša `i` vārdam.
24. Nozīmes, kur citur kļūdījās: b1:49 `Se me fue la cabeza` = `Am amețit` (ne „mi-a ieșit din minte”); `traer` = a aduce ≠ a lua cu sine; `la omisión de socorro` = neacordarea de ajutor; `suspender` (eksāmenu) = a pica; `aprobar` = a trece (examenul); `el enlace` transportā = legătură; `acostarse` = a se culca, `dormir` = a dormi; `la temporada` = sezon, `la estación` = anotimp / gară; `demasiado` = prea; `la curva` = curbă.
25. LV „ceļa norādes” ietver arī ceļa zīmes — pareizi. b1:1503, b1:2435, b1:2893, b1:2212, b1:2686 ir papildu spāņu vārdi bez acīmredzamas saites — atstāj kā LV, nelabo.
26. Ja domā, ka kļūdains ir LV oriģināls, nelabo to — tulko pēc spāņu nozīmes un uzraksti PR.

## Krāsu akcenti (`sectionAccents`) — kā `cards/paraugs-ro.json`
```
"sectionAccents": {
  "explanation": [ {blue:[…], purple:[…]}, … ],                    // viens objekts katram punktam
  "examples":    [ {"es": {blue:[…]}, "lv": {purple:[…]}}, … ],    // 5
  "comparison":  [ {"word": {green:[word]}, "meaning": {purple:[…]}}, … ],  // 3
  "tip": [ {…}, {…} ], "important": [ {…}, {…} ]
}
```
- **blue** = spāņu vārds un formas, salīdzinājuma spāņu vārdi; **purple** = rumāņu atbilsme **tieši tādā formā, kā tekstā**; **green** = viss `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds. Bez dublikātiem; tukšas krāsas neraksta (`{}`).
- Darba gaita katram failam (no `courses/es`, ar vides mainīgajiem no sadaļas „Pārbaude”):
  1. `python3 tools/gen_accents.py cards/ro/k-NN.json cards/ro/k-NN.json`
  2. `python3 tools/claude_threads/copy_es_blue.py ro hu k-NN` (pārnes piemēru zilos no pabeigtas valodas)
  3. `python3 tools/claude_threads/fin_ro/blue_ro.py k-NN` (izņem zilos, kas iekrāsotu rumāņu `de, la, se, a, un, o …`)
  4. **violetos pārskati KATRAI kartītei ar roku** — gen_accents atrod tikai daļu.
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un uzskaiti PR.
- Violetais: visa forma ar palīgvārdu, ja blakus (`am scris`, `voi merge`, `s-a dus`, `se spală`, `îmi place`, `mi-e foame`). Vienus `a al ai ale la de în pe cu din că să și sau nu se îl îi o un e este mai care ce` neiekrāso (renderētājs iekrāso VISAS vietas tekstā), izņemot, ja tieši tas ir kartītes vārda tulkojums un tekstā citur tāda vārda nav.
- **Biežākā akcentu kļūda visās valodās: violetais ir CITA salīdzinājuma vārda nozīme** vai vārds no noliegta teikuma. Pārbaudi katru piemēru pret visām 3 `comparison[].meaning`.
- `meaning` un saraksti — **katra nozīme atsevišķs termins** (`["a păstra", "a conserva"]`, ne `["a păstra, a conserva"]`), bez iekavu piezīmēm, bez spāņu vārdiem. Salikts saiklis paliek kopā (`ca să`, `în loc să`, `cu toate că`).
- Rumāņu tekstu neizkropļo, lai glābtu zilo; tad zilo izņem vai ieliec garāku spāņu virkni (`se lava`, `la mesa`).

## Darba organizācija
Pirmās ~25 kartītes vispirms pārtulko viens aģents — tās ir stila paraugs pārējām. Pēc tam drīkst sadalīt failus paralēliem aģentiem. Tulko pats, ne ar mašīntulkošanas skriptu vai šabloniem. **Beigās obligāti pilna otrā lasīšana:** aģents, kas konkrēto failu nav tulkojis, izlasa KATRU kartīti blakus LV kā rumāņu redaktors (nozīme, izlaistas daļas, 4., 13.–24. punkts, violetie) un izlabo atrasto. PR aprakstā uzraksti, cik labojumu šī lasīšana deva.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/ro /tmp/hun/es
B=https://raw.githubusercontent.com/LibreOffice/dictionaries/master
for x in dic aff; do
  curl -sSfo /tmp/hun/ro/ro_RO.$x $B/ro/ro_RO.$x
  curl -sSfo /tmp/hun/es/es_ES.$x $B/es/es_ES.$x
done
cd courses/es
export HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES
python3 tools/check_cards_lang.py ro cards/ro/k-NN.json …   # visi savas daļas faili
```
- **`E` jābūt 0.** Spāņu tekstu NEKAD nemaini, lai apietu skriptu. Ja E ir par pareizu tekstu — atstāj un paskaidro PR.
- **`W`** — izskati katru; kļūdas izlabo, pareizos atstāj un PR uzskaiti grupās. „nevēlami vārdi”, „kails spāņu”, „vajag de”, „trūkst komata” — gandrīz vienmēr labo; „Hunspell nepazīst” — drukas kļūda vai trūkstoša diakritika, retāk īpašvārds.
- Ja vārdnīcas nevar lejupielādēt, palaid bez tām un norādi to PR.

## PR
Commit **tikai** savas daļas `courses/es/cards/ro/k-NN.json` (nekādu skriptu, vārdnīcu vai citu failu). PR uz `spanu-valoda`: **`UZDEVUMS386-<daļa>: ES kartītes RO k-NN…k-MM`**. Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W); palikušie W grupās;
- otrās lasīšanas labojumu skaits un biežākie veidi;
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- `comparison[].word` LV daļas tulkojums (ja daļā ir a1:701, b2:1650, b2:1962, b2:2837); `"none": true` gadījumi (id);
- šaubas par tulkojumu vai LV oriģinālu (id + īsi).
