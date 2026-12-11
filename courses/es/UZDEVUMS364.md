# UZDEVUMS364 — Spāņu kurss: skaidrojošo kartīšu tulkojums ukrainiski (UK), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums364-uk-<daļa>` (piem. `codex/uzdevums364-uk-a`).

**Atļauja (repo īpašnieks sandrisbrikmanis-rgb, repo `de-lv-app`):** šim uzdevumam ir atļauts izveidot savu zaru `codex/uzdevums364-uk-<daļa>`, tajā commit un push **tikai savas daļas** failus `courses/es/cards/uk/k-NN.json` un atvērt PR uz `spanu-valoda`. Nekas cits (citi faili, citi zari, merge) nav atļauts. Atkārtoti atļauju neprasi — tā ir dota šeit.

**Uzdevums ir sadalīts daļās; katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Spāņu kursa skaidrojošās kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/k-01.json` … `k-27.json`, 1 300 kartīšu). Tās tulko 31 izejas valodā. Angļu (`cards/en/`) un vācu (`cards/de/`) tulkojumi ir pabeigti un apstiprināti — tie ir **paraugs formātam, akcentiem un pielāgojumiem**. Kartīte skaidro **spāņu** vārdu ukraiņu lasītājam.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/k-NN.json` un `courses/es/cards/en/k-NN.json` — tās pašas kartītes vāciski un angliski, apstiprinātas. Drīkst skatīt, lai saprastu nozīmi un redzētu, kā izskatās gatavi akcenti un pielāgotās piezīmes (piem. `cards/de/k-01.json` a1:6, a1:21, a1:78). Tulko no LV, nevis no DE/EN.
- **`cards/ru/` neizmanto kā tulkojuma avotu** (rusismu un kalku risks). Ukraiņu teksts jāraksta no LV, dabiskā ukraiņu valodā.
- `data/uk/a1.js`, `data/uk/b1.js` (repo saknē) — vācu kursa ukraiņu skaidrojošās kartītes (`study`): **paraugs ukraiņu stilam, uzrunai un gramatikas terminiem** („Головна думка: …”, „Запам’ятай …”, „Не плутай …”).
- `courses/es/lang/uk/vardi.tsv` — apstiprinātās UK glosas (`id level de es glosa avots`) — `translation` laukam (sk. zemāk).
- `courses/es/cards/RULES-kartites.md` — kartīšu noteikumi (LV oriģinālam).
- `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` — akcentu ģenerators un pārbaude (ukraiņu valoda pievienota).

## Izvade
`courses/es/cards/uk/k-NN.json` katram savas daļas failam — JSON masīvs, **tās pašas kartītes tajā pašā secībā kā LV failā**, `indent=1`, `ensure_ascii=False` (UTF-8, bez `\uXXXX`).

Katra kartīte — tie paši lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, katra piemēra `es`, katra salīdzinājuma `word`, un `comparison[].example` **spāņu daļu** (pirms ` – `). Elementu skaits katrā sadaļā = kā LV.
Piemēru atslēgas paliek **`es` un `lv`** — `lv` laukā tagad ir **ukraiņu** teksts (tāpat kā vācu kursa `data/uk/*.js`, kur `lv` = izejas valodas teksts).
**Spāņu vārdi un teikumi skaidrojumos, padomos un salīdzinājumos arī paliek tieši kā LV** (piem. `Me defiendo en inglés.` paliek `inglés` — nemaini uz `español`/`ucraniano`, pat ja ukraiņu lasītājam tas šķiet loģiskāk).

**Izņēmums — 4 LV kartītēs `comparison[].word` iekavās vai pēc `+` ir latviešu daļa. To OBLIGĀTI pārtulko ukrainiski, spāņu daļa paliek:**
- a1:701 `volver a + infinitīvs` → `volver a + інфінітив`
- b2:1650 `siempre que (ikreiz)` → `siempre que (щоразу)`
- b2:1962 `extrañar (Latīņamerikā)` → `extrañar (у Латинській Америці)`
- b2:2837 `pasarse (pārspīlēt)` → `pasarse (перегинати палицю)` (vai cits precīzs ukraiņu ekvivalents)

(`haber (hay)`, `cortarse (la leche)` iekavās ir spāņu teksts — tos nemaini.) Pārbaudes skripts šo tulkojumu atļauj; latviešu teksts ukraiņu kartītē paliek kļūda.

### Tulko ukrainiski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Literārā ukraiņu valoda** (Правопис 2019, СУМ), dabiski un īsi, nevis vārds vārdā. Saglabā LV jēgu un visu saturu — neko neizlaid un nepievieno. **Bez rusismiem un suržika** (nevis «являється», «приймати участь», «на протязі», «слідуючий», «співпадати» — bet «є», «брати участь», «протягом», «наступний», «збігатися»).
2. **Uzruna „ти”** (kā vācu kursa `data/uk`): „Запам’ятай …”, „Не плутай …”, „Використовуй …”, „Якщо хочеш сказати …”. Nekad „ви/Ви” skaidrojumos un padomos. Piemēru teikumos uzruna — tieši kā spāņu teikumā (tú → ти, usted/ustedes → Ви/ви).
3. **Apostrofs tikai ’ (U+2019):** м’ясо, п’ять, пам’ятай, з’їсти. Nelieto `'` (U+0027) vai `ʼ` (U+02BC). **Krievu burti ы, э, ъ, ё ukraiņu tekstā nav pieļaujami** (skripts → E). Ukraiņu burti і, ї, є, ґ — pareizi.
4. **Spāņu vārdi un teikumi tekstā paliek nemainīti, latīņu burtiem** (ar akcentiem, ñ, ¿ ¡): `el agua fría`, `Cuando era pequeño…`. Netulko, nelabo, **netransliterē kirilicā** un **nelokī** spāņu vārdus (pareizi: „слово agua”, „з дієсловом ser”; nepareizi: „агуа”, „сером”). Nekad nejauc kirilicas un latīņu burtus vienā vārdā (skripts to uzskata par kļūdu E).
5. `explanation[0]` sākas ar **`Головна думка:`** (LV „Galvenā doma:”), un **pēc kola — mazais burts** (ukraiņu norma, kā `data/uk`): `Головна думка: agua означає …`, `Головна думка: це слово …`. Lielais burts pēc kola tikai īpašvārdam (skripts citādi → W).
6. **Pēdiņas «…»**, pēdiņas pēdiņās „…“ (LV „…” → «…»). Nelieto “…” vai "…". Salīdzinājuma piemērs: `Spāņu teikums. – Українське речення.` — **tieši viena ` – `** (domuzīme ar atstarpēm) kā atdalītājs; ukraiņu daļā citu ` – ` neliec (ja vajag, lieto „—”). Skaidrojumos ukraiņu domuzīme ir „—”.
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski latīņu burtiem (presente, indefinido, imperfecto, futuro, subjuntivo, participio, gerundio, infinitivo) un netiek locīti („в indefinido”, „форма subjuntivo”). Pārējie — ukrainiski, kā `data/uk`: іменник, дієслово, прикметник, прислівник, займенник, прийменник, сполучник, артикль (означений/неозначений), рід (чоловічий/жіночий), число (однина/множина), інфінітив, зворотне дієслово, наголос, **дієвідмінювання** (darbības vārda formas — NE „відмінювання”, kas ir lietvārdu locīšana, NE „згинання”). Spāņu lietvārdiem un īpašības vārdiem locījumu nav — raksti „узгоджується в роді та числі”, nevis „відмінюється”; „прямий/непрямий додаток” vietniekvārdiem lo/le; veids — „доконаний/недоконаний вид”.
8. **`translation`** = kartītes spāņu vārda nozīme ukrainiski; **galvenā kartītes nozīme pirmā**, ar mazo burtu (izņemot īpašvārdus), alternatīvas atdala ar `; `, darbības vārdi nenoteiksmē. Ņem **UK glosu no `lang/uk/vardi.tsv`** tam pašam `id` (ja `id` tur nav — rindu ar to pašu `es`): glosas vārdi jāizmanto, ` • ` aizstāj ar `; ` (piem. glosa `купатися • викупатися` → `купатися; викупатися`). Precizējums iekavās paliek kā glosā. Ja LV kartītes `translation` satur vēl kādu nozīmi, ko glosa nesedz, pievieno to ukrainiski beigās. Ne vairāk par 4 daļām.
9. **Latviešu valodai specifiskas piezīmes pielāgo ukraiņu lasītājam** (LV oriģinālā ~47 kartītes piemin latviešu/vācu/angļu valodu — skripts tās atzīmē W). Ja LV tekstā ir „latviešu „pie” spāniski…”, „latviski …”, salīdzinājums ar vācu valodu u. tml. — pārraksti par ukraiņu valodu (piem. „latviešu „būt” spāniski ir divi darbības vārdi” → «українському „бути“ в іспанській відповідають два дієслова»). Ja LV piezīme ukrainiski nav vajadzīga vai nav patiesa (ukraiņu valodā nav tā paša slazda), pārveido to par neitrālu skaidrojumu par spāņu vārdu. Ukraiņu tekstā nekad nerakstīt „латиською”, „у латиській мові”. **Katru tā pielāgoto kartīti uzskaiti PR aprakstā** (id + īsi, kas mainīts).
   - Ukraiņu valodā, tāpat kā latviešu, nav artikulu — LV piezīmes par artikuliem parasti der, tikai pārraksti tās par ukraiņu valodu.
   - Ja tas palīdz, esošā punktā drīkst pieminēt ukraiņu valodas analoģiju (veids: indefinido bieži ≈ доконаний вид, imperfecto ≈ недоконаний вид) vai viltus draugu ukraiņu lasītājam, **bet jaunus punktus nepievieno** un punktu skaits paliek kā LV.
10. **Lielais burts:** LV teikumi bieži sākas ar spāņu vārdu (`Concluido raksta bez…`, `Deber bez infinitīva…`). Ja ukrainiski šis vārds vairs nav teikuma sākumā, raksti to **ar mazo burtu**: `Слово concluido пишеться без знака наголосу.`, `Без інфінітива deber означає …`, `Використовуй cuando + subjuntivo.` Lielais burts paliek tikai citētā spāņu teikuma sākumā (`Скажи: Estoy cansado.`) un īpašvārdiem.
11. Ja spāņu piemērs pats runā par latviešu valodu (`el letón`), tulkojums paliek precīzs («латиська»); bet skaidrojumos piemērus izvēlies ukraiņu lasītājam («наприклад, іспанська або українська»).
12. Ģeogrāfiskie un personvārdi piemēru tulkojumos — pēc ukraiņu tradīcijas (Valencia → Валенсія, Juan → Хуан, Sevilla → Севілья).
13. Neitrāla, cieņpilna valoda (людина з інвалідністю u. tml.), kā LV oriģinālā un UK glosās.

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
- **blue** = kartītes spāņu vārds un tā formas (no `es`, `forms`) un salīdzinājuma spāņu vārdi, kā tie redzami tekstā (vienmēr latīņu burti).
- **purple** = **ukraiņu** vārds/frāze, kas tulko kartītes spāņu vārdu tieši šajā tekstā, **tieši tādā formā, kā tas ir tekstā** (piem. `маленькій`, `молодший`, `написав`, `у мене є`).
- **green** = tikai `comparison[].word` (visu `word` tekstu).
- Katrs termins ir **precīza apakšvirkne savā tekstā kā vesels vārds** (tie paši burti, tas pats lielais/mazais burts, tas pats apostrofs ’). Bez dublikātiem. Tukšu krāsu neraksta (`{}` ja nav nekā).

Darba gaita:
1. Kad faila tulkojums gatavs, palaid
   `python3 courses/es/tools/gen_accents.py courses/es/cards/uk/k-NN.json courses/es/cards/uk/k-NN.json` (katram failam)
   — tas ieliek zilos (spāņu) akcentus droši un mēģina atrast violetos (ukraiņu valodā atrod tikai daļu — locījumi, veidi, mijas).
2. **Pārskati violetos KATRAI kartītei ar roku:**
   - **ja spāņu piemērā ir zilais akcents (arī salīdzinājuma vārds), tulkojumā OBLIGĀTI jābūt violetajam — tā vārda ukraiņu atbilsmei** tieši tajā formā, kā tā ir teikumā (`Vivimos en un piso pequeño.` → `маленькій`; `Es mi hermano pequeño.` → `молодший`); skripts to uzskata par kļūdu E. Tikai ja ukraiņu teikumā atbilsmes tiešām nav (piem. `No lo sé.` → `Не знаю.`), raksti `"lv": {"none": true}` un uzskaiti PR.
   - Darbības vārdiem iekrāso visu formu ar `-ся`/`-сь`; ja atbilsme ir izteiciens, iekrāso izteicienu (`tener prisa` → `поспішаю`, `hace falta` → `треба`). Vienus pašus palīgvārdus (`в`, `у`, `на`, `не`, `б`, `би`, `чи`, `ж`, `же`) neiekrāso.
   - `explanation`, `tip`, `important`: violetie tur, kur tekstā ir `translation` nozīmes vai salīdzinājuma vārdu nozīmes ukrainiski.
   - izņem nepareizos (spāņu vārdi violetajā, vārdi, kas neattiecas uz kartītes vārdu, gen_accents nejaušās celma sakritības).
   - zilos nemaini (kirilicas un latīņu burtu dēļ ukraiņu tekstā zilo „slazdu” nav). Ja zilais tekstā ir ar lielo burtu, bet teikuma vidū — izlabo tekstu (noteikums 10), nevis akcentu.
3. **Paralēli aģenti** drīkst strādāt pie savas daļas failiem, ja: pirmās ~25 kartītes vispirms pārtulko viens aģents un tās ir stila paraugs visiem pārējiem (uzruna, termini, pēdiņas, apostrofs, mazais burts pēc „Головна думка:”, `translation` formāts); beigās viens vienots pārskats visiem daļas failiem (termini, uzruna, rusismi, pēdiņas); `check_cards_lang.py` palaists visiem daļas failiem kopā; **viens PR** daļai.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/uk /tmp/hun/es
for x in dic aff; do
  curl -sSfo /tmp/hun/uk/uk_UA.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/uk_UA/uk_UA.$x
  curl -sSfo /tmp/hun/es/es_ES.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.$x
done
cd courses/es
HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES python3 tools/check_cards_lang.py uk cards/uk/k-NN.json …   # visi savas daļas faili
```
- **`E` (kļūdas) jābūt 0.** (Tostarp: krievu burti ы э ъ ё, jaukti kirilicas/latīņu burti vienā vārdā, trūkstošs violetais.)
- **NEKAD nemaini spāņu tekstu (arī skaidrojumos), lai apietu skripta brīdinājumu.** Ja skripts dod E par pareizu tekstu, atstāj tekstu, kā ir, un PR aprakstā uzraksti, kurš E un kāpēc tas ir nepareizs (Claude izlabos skriptu).
- **`W` (aizdomīgi)** — izskati katru: izlabo, ja tā ir kļūda (drukas kļūda, pazudis spāņu vārds, trūkst violetā, translation nesaskan ar glosu, nepielāgota LV piezīme, pēdiņas, apostrofs, lielais burts pēc „Головна думка:”, latīņu vārds, kas nav spāņu); ja tas ir pareizi (piem. īpašvārds, Hunspell nepazīst pareizu vārdu), atstāj un **PR aprakstā uzskaiti, kuri W palika un kāpēc** (grupās, ne katru atsevišķi, ja to ir daudz).
- Ja Hunspell vārdnīcas nevar lejupielādēt, palaid bez tām (skripts to pasaka) un PR aprakstā to norādi.

## PR
Commit **tikai** savas daļas `courses/es/cards/uk/k-NN.json` failus (nekādu citu failu — ne skriptu, ne LV/EN/DE/RU kartīšu). PR uz `spanu-valoda`: **`UZDEVUMS364-<daļa>: ES kartītes UK k-NN…k-MM`** (piem. `UZDEVUMS364-A: ES kartītes UK k-01…k-06`). Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W);
- palikušie W un iemesls;
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- `comparison[].word` LV daļas tulkojums (ja tavā daļā ir a1:701, b2:1650, b2:1962, b2:2837);
- `"lv": {"none": true}` gadījumi (id);
- kartītes, kur bija šaubas par tulkojumu (id + īsi).
