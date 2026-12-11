# UZDEVUMS365 — Spāņu kurss: skaidrojošo kartīšu tulkojums poliski (PL), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums365-pl-<daļa>` (piem. `codex/uzdevums365-pl-a`).

**Atļauja (repo īpašnieks sandrisbrikmanis-rgb, repo `de-lv-app`):** šim uzdevumam ir atļauts izveidot savu zaru `codex/uzdevums365-pl-<daļa>`, tajā commit un push **tikai savas daļas** failus `courses/es/cards/pl/k-NN.json` un atvērt PR uz `spanu-valoda`. Nekas cits (citi faili, citi zari, merge) nav atļauts. Atkārtoti atļauju neprasi — tā ir dota šeit.

**Uzdevums ir sadalīts daļās; katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Spāņu kursa skaidrojošās kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/k-01.json` … `k-27.json`, 1 300 kartīšu). Tās tulko 31 izejas valodā. Angļu (`cards/en/`) un vācu (`cards/de/`) tulkojumi ir pabeigti un apstiprināti — tie ir **paraugs formātam, akcentiem un pielāgojumiem**. Kartīte skaidro **spāņu** vārdu poļu lasītājam.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/k-NN.json` un `courses/es/cards/en/k-NN.json` — tās pašas kartītes vāciski un angliski, apstiprinātas. Drīkst skatīt, lai saprastu nozīmi un redzētu, kā izskatās gatavi akcenti un pielāgotās piezīmes (piem. `cards/de/k-01.json` a1:6, a1:21, a1:78). Tulko no LV, nevis no DE/EN.
- **`cards/ru/` un `cards/uk/` neizmanto kā tulkojuma avotu** (kalku risks). Poļu teksts jāraksta no LV, dabiskā poļu valodā.
- `data/pl/a1.js`, `data/pl/b1.js` (repo saknē) — vācu kursa poļu skaidrojošās kartītes (`study`): **paraugs poļu stilam, uzrunai un gramatikas terminiem** („Główna myśl: …”, „Pamiętaj …”, „Nie myl …”).
- `courses/es/lang/pl/vardi.tsv` — apstiprinātās PL glosas (`id level de es glosa avots`) — `translation` laukam (sk. zemāk).
- `courses/es/cards/RULES-kartites.md` — kartīšu noteikumi (LV oriģinālam).
- `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` — akcentu ģenerators un pārbaude (poļu valoda pievienota).

## Izvade
`courses/es/cards/pl/k-NN.json` katram savas daļas failam — JSON masīvs, **tās pašas kartītes tajā pašā secībā kā LV failā**, `indent=1`, `ensure_ascii=False` (UTF-8, bez `\uXXXX`).

Katra kartīte — tie paši lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, katra piemēra `es`, katra salīdzinājuma `word`, un `comparison[].example` **spāņu daļu** (pirms ` – `). Elementu skaits katrā sadaļā = kā LV.
Piemēru atslēgas paliek **`es` un `lv`** — `lv` laukā tagad ir **poļu** teksts (tāpat kā vācu kursa `data/pl/*.js`, kur `lv` = izejas valodas teksts).
**Spāņu vārdi un teikumi skaidrojumos, padomos un salīdzinājumos arī paliek tieši kā LV** (piem. `Me defiendo en inglés.` paliek `inglés` — nemaini uz `español`/`polaco`, pat ja poļu lasītājam tas šķiet loģiskāk).

**Izņēmums — 4 LV kartītēs `comparison[].word` iekavās vai pēc `+` ir latviešu daļa. To OBLIGĀTI pārtulko poliski, spāņu daļa paliek:**
- a1:701 `volver a + infinitīvs` → `volver a + bezokolicznik`
- b2:1650 `siempre que (ikreiz)` → `siempre que (za każdym razem)`
- b2:1962 `extrañar (Latīņamerikā)` → `extrañar (w Ameryce Łacińskiej)`
- b2:2837 `pasarse (pārspīlēt)` → `pasarse (przesadzać)`

(`haber (hay)`, `cortarse (la leche)` iekavās ir spāņu teksts — tos nemaini.) Pārbaudes skripts šo tulkojumu atļauj; latviešu teksts poļu kartītē paliek kļūda.

### Tulko poliski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Literārā poļu valoda** (pareizrakstība pēc PWN — sjp.pwn.pl, WSJP), dabiski un īsi, nevis vārds vārdā. Saglabā LV jēgu un visu saturu — neko neizlaid un nepievieno. Bez kalkiem no latviešu, krievu vai angļu valodas.
2. **Uzruna „ty”** (kā vācu kursa `data/pl`): „Pamiętaj …”, „Nie myl …”, „Używaj …”, „Jeśli chcesz powiedzieć …”, „Możesz …”. Nekad „Pan/Pani/Państwo” vai bezpersoniskais „należy/proszę” skaidrojumos un padomos. Piemēru teikumos uzruna — tieši kā spāņu teikumā (tú → ty, vosotros → wy, usted → Pan/Pani, ustedes → Państwo).
3. **Poļu burti** ą ć ę ł ń ó ś ź ż — pareizi. Kirilicas burti un čehu/slovāku/franču burti (ě ř ů ť ď ň ľ ô à è ç …) poļu tekstā nav pieļaujami (skripts → E).
4. **Spāņu vārdi un teikumi tekstā paliek nemainīti** (ar akcentiem, ñ, ¿ ¡): `el agua fría`, `Cuando era pequeño…`. Netulko, nelabo, **nepolonizē** un **nelokī** spāņu vārdus — tiem poliski nepievieno galotnes (pareizi: „słowo agua”, „z czasownikiem ser”, „po estar”; nepareizi: „z serem”, „estarem”, „agui”). Ja poļu teikumā vajag locījumu, ieliec pirms spāņu vārda poļu vārdu: „czasownik”, „słowo”, „forma”, „wyrażenie”.
5. `explanation[0]` sākas ar **`Główna myśl:`** (LV „Galvenā doma:”), un **pēc kola — mazais burts** (kā `data/pl`): `Główna myśl: agua znaczy …`, `Główna myśl: to słowo …`. Lielais burts pēc kola tikai īpašvārdam (skripts citādi → W).
6. **Pēdiņas „…”** (atverošās U+201E „, aizverošās U+201D ”), pēdiņas pēdiņās «…» (LV „…” → „…”). Nelieto “…” (vācu/angļu aizverošās “), "…" vai ‚…‘ (skripts → W).
   **Domuzīme:** skaidrojumos poļu domuzīme ir „ – ” vai „ — ”. Bet salīdzinājuma piemērā `Spāņu teikums. – Polskie zdanie.` ir **tieši viena ` – `** (domuzīme ar atstarpēm) kā atdalītājs — poļu daļā citu ` – ` neliec (ja vajag, lieto „—” vai pārfrāzē; skripts → E).
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski un netiek locīti; pirms tiem — poļu vārds: „w czasie indefinido”, „tryb subjuntivo”, „forma gerundio”, „imiesłów participio” vai vienkārši „participio” (presente, indefinido, imperfecto, futuro, condicional, subjuntivo, participio, gerundio, infinitivo). Pārējie — poliski, kā `data/pl`: rzeczownik, czasownik, przymiotnik, przysłówek, zaimek, przyimek, spójnik, rodzajnik (określony/nieokreślony), rodzaj (męski/żeński), liczba (pojedyncza/mnoga), bezokolicznik, czasownik zwrotny, akcent, tryb rozkazujący, **koniugacja / odmiana czasownika przez osoby** (darbības vārdu formas). Spāņu lietvārdiem un īpašības vārdiem locījumu nav — raksti „zgadza się z rzeczownikiem w rodzaju i liczbie”, nevis „odmienia się przez przypadki”; „dopełnienie bliższe/dalsze” vietniekvārdiem lo/le; poļu veids — „aspekt dokonany/niedokonany”.
8. **`translation`** = kartītes spāņu vārda nozīme poliski; **galvenā kartītes nozīme pirmā**, ar mazo burtu (izņemot īpašvārdus), alternatīvas atdala ar `; `, darbības vārdi nenoteiksmē (ar `się`, ja vajag). Ņem **PL glosu no `lang/pl/vardi.tsv`** tam pašam `id` (ja `id` tur nav — rindu ar to pašu `es`): glosas vārdi jāizmanto, ` • ` aizstāj ar `; ` (piem. glosa `brać ślub • pobierać się` → `brać ślub; pobierać się`). Precizējums iekavās paliek kā glosā. Ja LV kartītes `translation` satur vēl kādu nozīmi, ko glosa nesedz, pievieno to poliski beigās. Ne vairāk par 4 daļām.
9. **Latviešu valodai specifiskas piezīmes pielāgo poļu lasītājam** (LV oriģinālā ~47 kartītes piemin latviešu/vācu/angļu valodu — skripts tās atzīmē W). Ja LV tekstā ir „latviešu „pie” spāniski…”, „latviski …”, salīdzinājums ar vācu valodu u. tml. — pārraksti par poļu valodu (piem. „latviešu „būt” spāniski ir divi darbības vārdi” → „polskiemu «być» w hiszpańskim odpowiadają dwa czasowniki”). Ja LV piezīme poliski nav vajadzīga vai nav patiesa (poļu valodā nav tā paša slazda), pārveido to par neitrālu skaidrojumu par spāņu vārdu. Poļu tekstā nekad nerakstīt „po łotewsku”, „w języku łotewskim”. **Katru tā pielāgoto kartīti uzskaiti PR aprakstā** (id + īsi, kas mainīts).
   - Poļu valodā, tāpat kā latviešu, nav artikulu — LV piezīmes par artikuliem parasti der, tikai pārraksti tās par poļu valodu.
   - Ja tas palīdz, **esošā punktā** drīkst pieminēt poļu valodas analoģiju (aspekts: indefinido bieži ≈ aspekt dokonany, imperfecto ≈ aspekt niedokonany) vai **viltus draugu poļu lasītājam** (piem. `la cena` = vakariņas, ne „cena”; `el pan` = maize, ne „pan”; `la rata` = žurka, ne „rata”; `la rana` = varde, ne „rana”; `largo` = garš), **bet jaunus punktus nepievieno** un punktu skaits paliek kā LV.
10. **Lielais burts:** LV teikumi bieži sākas ar spāņu vārdu (`Concluido raksta bez…`, `Deber bez infinitīva…`). Ja poliski šis vārds vairs nav teikuma sākumā, raksti to **ar mazo burtu**: `Słowo concluido pisze się bez akcentu graficznego.`, `Bez bezokolicznika deber znaczy …`, `Używaj cuando + subjuntivo.` Lielais burts paliek tikai citētā spāņu teikuma sākumā (`Powiedz: Estoy cansado.`) un īpašvārdiem.
11. Ja spāņu piemērs pats runā par latviešu valodu (`el letón`), tulkojums paliek precīzs („łotewski”); bet skaidrojumos piemērus izvēlies poļu lasītājam („na przykład hiszpański albo polski”).
12. Ģeogrāfiskie un personvārdi piemēru tulkojumos — pēc poļu tradīcijas (Madrid → Madryt, Sevilla → Sewilla, Valencia → Walencja, México → Meksyk; personvārdi kā Juan, María, Pedro paliek nemainīti).
13. Neitrāla, cieņpilna valoda (osoba z niepełnosprawnością u. tml.), kā LV oriģinālā un PL glosās.

## Krāsu akcenti (`sectionAccents`)
Formāts (skat. `cards/de/k-01.json`, `cards/en/k-01.json`):
```
"sectionAccents": {
  "explanation": [ {blue:[…], purple:[…]}, … ],        // viens objekts katram explanation punktam
  "examples":    [ {"es": {blue:[…]}, "lv": {purple:[…]}}, … ],   // 5
  "comparison":  [ {"word": {green:[word]}, "meaning": {purple:[meaning daļas]}}, … ],  // 3
  "tip":         [ {…}, {…} ],
  "important":   [ {…}, {…} ]
}
```
- **blue** = kartītes spāņu vārds un tā formas (no `es`, `forms`) un salīdzinājuma spāņu vārdi, kā tie redzami tekstā.
- **purple** = **poļu** vārds/frāze, kas tulko kartītes spāņu vārdu tieši šajā tekstā, **tieši tādā formā, kā tas ir tekstā** (piem. `małym`, `młodszy`, `napisał`, `mam`).
- **green** = tikai `comparison[].word` (visu `word` tekstu).
- Katrs termins ir **precīza apakšvirkne savā tekstā kā vesels vārds** (tie paši burti, tas pats lielais/mazais burts, tie paši poļu burti). Bez dublikātiem. Tukšu krāsu neraksta (`{}` ja nav nekā).

Darba gaita:
1. Kad faila tulkojums gatavs, palaid
   `python3 courses/es/tools/gen_accents.py courses/es/cards/pl/k-NN.json courses/es/cards/pl/k-NN.json` (katram failam)
   — tas ieliek zilos (spāņu) akcentus un mēģina atrast violetos (poļu valodā atrod tikai daļu — locījumi, veidi, mijas).
2. **Pārskati violetos un zilos KATRAI kartītei ar roku:**
   - **ja spāņu piemērā ir zilais akcents (arī salīdzinājuma vārds), tulkojumā OBLIGĀTI jābūt violetajam — tā vārda poļu atbilsmei** tieši tajā formā, kā tā ir teikumā (`Vivimos en un piso pequeño.` → `małym`; `Es mi hermano pequeño.` → `młodszy`); skripts to uzskata par kļūdu E. Tikai ja poļu teikumā atbilsmes tiešām nav (piem. `No lo sé.` → `Nie wiem.`), raksti `"lv": {"none": true}` un uzskaiti PR.
   - Darbības vārdiem iekrāso visu formu ar `się`, ja tas ir blakus (`kąpię się`); ja atbilsme ir izteiciens, iekrāso izteicienu (`tener prisa` → `spieszę się`, `hace falta` → `trzeba`). Vienus pašus palīgvārdus (`w`, `we`, `na`, `z`, `do`, `nie`, `by`, `się`, `czy`) neiekrāso.
   - `explanation`, `tip`, `important`: violetie tur, kur tekstā ir `translation` nozīmes vai salīdzinājuma vārdu nozīmes poliski.
   - izņem nepareizos (spāņu vārdi violetajā, vārdi, kas neattiecas uz kartītes vārdu, gen_accents nejaušās celma sakritības).
   - **Zilo slazdi (poļu un spāņu raksts ir latīņu):** gen_accents iekrāso zilu katru teksta vārdu, kas sakrīt ar spāņu salīdzinājuma vārdu — arī tad, ja tekstā tas ir **poļu** vārds: `a` (poļu „a”), `no` (poļu „no”), `tu`, `te`, `mi`, `para`, `los`, `nos`, `dar`, `da`, `solo`, `mar`, `luz`, `pan`, `ser`, `sol`, `cena`, `rata`, `rana`, `lata`, `sala`, un īpaši vārdi, kas abās valodās raksta vienādi — **`forma`, `media`, `oferta`, `nota`, `radio`, `foto`, `mapa`, `kilo`, `drama`, `trauma`, `papa`** (poļu „forma czasownika” nav spāņu `forma`!). Ja zilais termins tekstā ir poļu vārds (piem. `a` teikumā „a to znaczy …”, `forma` teikumā „ta forma czasownika …”), **izņem to no zilā** (skripts: W „ir arī pl vārds”); ja tas ir kartītes vārda poļu tulkojums (kartītē la forma: „forma” poliski), tas ir **violetais**, ne zilais. Renderētājs iekrāso VISAS termina vietas tekstā — tāpēc, ja tas pats vārds tekstā ir gan spāņu, gan poļu nozīmē, pārfrāzē poļu teikumu, lai poļu vārds neatkārtotos („a” → „zaś/natomiast”, „no” → „cóż”, „forma” → „postać/odmiana”).
   - Ja zilais tekstā ir ar lielo burtu, bet teikuma vidū — izlabo tekstu (noteikums 10), nevis akcentu.
3. **Paralēli aģenti** drīkst strādāt pie savas daļas failiem, ja: pirmās ~25 kartītes vispirms pārtulko viens aģents un tās ir stila paraugs visiem pārējiem (uzruna, termini, pēdiņas, mazais burts pēc „Główna myśl:”, `translation` formāts, spāņu vārdi nelocīti); beigās viens vienots pārskats visiem daļas failiem (termini, uzruna, kalki, pēdiņas, zilo slazdi); `check_cards_lang.py` palaists visiem daļas failiem kopā; **viens PR** daļai.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/pl /tmp/hun/es
for x in dic aff; do
  curl -sSfo /tmp/hun/pl/pl_PL.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/pl_PL/pl_PL.$x
  curl -sSfo /tmp/hun/es/es_ES.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.$x
done
cd courses/es
HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES python3 tools/check_cards_lang.py pl cards/pl/k-NN.json …   # visi savas daļas faili
```
- **`E` (kļūdas) jābūt 0.** (Tostarp: kirilica vai čehu/slovāku burti, LV/DE burti, trūkstošs violetais, vairāk nekā viena ` – ` salīdzinājuma piemērā.)
- **NEKAD nemaini spāņu tekstu (arī skaidrojumos), lai apietu skripta brīdinājumu.** Ja skripts dod E par pareizu tekstu, atstāj tekstu, kā ir, un PR aprakstā uzraksti, kurš E un kāpēc tas ir nepareizs (Claude izlabos skriptu).
- **`W` (aizdomīgi)** — izskati katru: izlabo, ja tā ir kļūda (drukas kļūda, pazudis spāņu vārds, trūkst violetā, zilais poļu vārdam („ir arī pl vārds”), translation nesaskan ar glosu, nepielāgota LV piezīme, pēdiņas, lielais burts pēc „Główna myśl:”); ja tas ir pareizi (piem. īpašvārds, Hunspell nepazīst pareizu vārdu), atstāj un **PR aprakstā uzskaiti, kuri W palika un kāpēc** (grupās, ne katru atsevišķi, ja to ir daudz).
- Ja Hunspell vārdnīcas nevar lejupielādēt, palaid bez tām (skripts to pasaka) un PR aprakstā to norādi.

## PR
Commit **tikai** savas daļas `courses/es/cards/pl/k-NN.json` failus (nekādu citu failu — ne skriptu, ne LV/EN/DE/RU/UK kartīšu). PR uz `spanu-valoda`: **`UZDEVUMS365-<daļa>: ES kartītes PL k-NN…k-MM`** (piem. `UZDEVUMS365-A: ES kartītes PL k-01…k-06`). Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W);
- palikušie W un iemesls;
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- `comparison[].word` LV daļas tulkojums (ja tavā daļā ir a1:701, b2:1650, b2:1962, b2:2837);
- `"lv": {"none": true}` gadījumi (id);
- izņemtie zilie slazdi (cik un kuri vārdi);
- kartītes, kur bija šaubas par tulkojumu (id + īsi).
