# UZDEVUMS363 — Spāņu kurss: skaidrojošo kartīšu tulkojums krieviski (RU), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums363-ru-<daļa>` (piem. `codex/uzdevums363-ru-a`).

**Uzdevums ir sadalīts daļās; katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Spāņu kursa skaidrojošās kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/k-01.json` … `k-27.json`, 1 300 kartīšu). Tās tulko 31 izejas valodā. Angļu (`cards/en/`) un vācu (`cards/de/`) tulkojumi ir pabeigti un apstiprināti — tie ir **paraugs formātam, akcentiem un pielāgojumiem**. Kartīte skaidro **spāņu** vārdu krieviski runājošam lasītājam.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- `courses/es/cards/de/k-NN.json` un `courses/es/cards/en/k-NN.json` — tās pašas kartītes vāciski un angliski, apstiprinātas. Drīkst skatīt, lai saprastu nozīmi un redzētu, kā izskatās gatavi akcenti un pielāgotās piezīmes (piem. `cards/de/k-01.json` a1:6, a1:21, a1:78). Tulko no LV, nevis no DE/EN.
- `data/ru/a1.js`, `data/ru/b1.js` (repo saknē) — vācu kursa krievu skaidrojošās kartītes (`study`): **paraugs krievu stilam, uzrunai un gramatikas terminiem** („Главное: …”, „Учи …”, „Не говори …”).
- `courses/es/lang/ru/vardi.tsv` — apstiprinātās RU glosas (`id level de es glosa avots`) — `translation` laukam (sk. zemāk).
- `courses/es/cards/RULES-kartites.md` — kartīšu noteikumi (LV oriģinālam).
- `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` — akcentu ģenerators un pārbaude (krievu valoda pievienota).

## Izvade
`courses/es/cards/ru/k-NN.json` katram savas daļas failam — JSON masīvs, **tās pašas kartītes tajā pašā secībā kā LV failā**, `indent=1`, `ensure_ascii=False` (UTF-8, bez `\uXXXX`).

Katra kartīte — tie paši lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, katra piemēra `es`, katra salīdzinājuma `word`, un `comparison[].example` **spāņu daļu** (pirms ` – `). Elementu skaits katrā sadaļā = kā LV.
Piemēru atslēgas paliek **`es` un `lv`** — `lv` laukā tagad ir **krievu** teksts (tāpat kā vācu kursa `data/ru/*.js`, kur `lv` = izejas valodas teksts).
Izņēmums: 3 LV kartītēs `comparison[].word` satur latviešu daļu (a1:701 „volver a + infinitīvs”, b2:1962 „extrañar (Latīņamerikā)”, b2:2837 „pasarse (pārspīlēt)”) — tur latviešu daļu pārtulko krieviski, spāņu daļa paliek.

### Tulko krieviski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Literārā krievu valoda**, dabiski un īsi, nevis vārds vārdā. Saglabā LV jēgu un visu saturu — neko neizlaid un nepievieno.
2. **Uzruna „ты”** (kā vācu kursa `data/ru`): „Запомни …”, „Не говори …”, „Используй …”, „Если хочешь сказать …”. Nekad „вы/Вы” skaidrojumos un padomos. Piemēru teikumos uzruna — tieši kā spāņu teikumā (tú → ты, usted/ustedes → вы/Вы).
3. **Burts „ё”** rakstāms visur, kur tas ir (ещё, всё, её, идёт, лёд, нашёл) — konsekventi, kā RU glosās.
4. **Spāņu vārdi un teikumi tekstā paliek nemainīti, latīņu burtiem** (ar akcentiem, ñ, ¿ ¡): `el agua fría`, `Cuando era pequeño…`. Netulko, nelabo, **netransliterē kirilicā** un **nelokī** spāņu vārdus (pareizi: „слово agua”, „с глаголом ser”; nepareizi: „агуа”, „серу”). Nekad nejauc kirilicas un latīņu burtus vienā vārdā (skripts to uzskata par kļūdu E).
5. `explanation[0]` sākas ar **`Главное:`** (LV „Galvenā doma:”).
6. **Pēdiņas «…»**, pēdiņas pēdiņās „…“ (LV „…” → «…»). Nelieto “…” vai "…". Salīdzinājuma piemērs: `Spāņu teikums. – Русское предложение.` — **tieši viena ` – `** (domuzīme ar atstarpēm) kā atdalītājs; krievu daļā citu ` – ` neliec (ja vajag, lieto „—”). Skaidrojumos krievu domuzīme ir „—”.
7. **Termini:** spāņu laiku/formu nosaukumi paliek spāniski latīņu burtiem (presente, indefinido, imperfecto, futuro, subjuntivo, participio, gerundio, infinitivo) un netiek locīti („в indefinido”, „форма subjuntivo”). Pārējie — krieviski, kā `data/ru`: существительное, глагол, прилагательное, наречие, местоимение, предлог, союз, артикль (определённый/неопределённый), род (мужской/женский), число (единственное/множественное), инфинитив, возвратный глагол, ударение, **спряжение** (darbības vārda formas — NE „склонение”, NE „сгибание”). Spāņu lietvārdiem un īpašības vārdiem locījumu nav — raksti „согласуется в роде и числе”, nevis „склоняется по падежам”; „прямое/косвенное дополнение” vietniekvārdiem lo/le.
8. **`translation`** = kartītes spāņu vārda nozīme krieviski; **galvenā kartītes nozīme pirmā**, ar mazo burtu (izņemot īpašvārdus), alternatīvas atdala ar `; `, darbības vārdi nenoteiksmē. Ņem **RU glosu no `lang/ru/vardi.tsv`** tam pašam `id` (ja `id` tur nav — rindu ar to pašu `es`): glosas vārdi jāizmanto, ` • ` aizstāj ar `; ` (piem. glosa `тоже • также` → `тоже; также`; `купаться • искупаться` → `купаться; искупаться`). Precizējums iekavās paliek kā glosā. Ja LV kartītes `translation` satur vēl kādu nozīmi, ko glosa nesedz, pievieno to krieviski beigās. Ne vairāk par 4 daļām.
9. **Latviešu valodai specifiskas piezīmes pielāgo krievu lasītājam** (LV oriģinālā ~47 kartītes piemin latviešu/vācu/angļu valodu — skripts tās atzīmē W). Ja LV tekstā ir „latviešu „pie” spāniski…”, „latviski …”, salīdzinājums ar vācu valodu u. tml. — pārraksti par krievu valodu (piem. „latviešu „būt” spāniski ir divi darbības vārdi” → «русскому „быть“ в испанском соответствуют два глагола»). Ja LV piezīme krieviski nav vajadzīga vai nav patiesa (krievu valodā nav tā paša slazda), pārveido to par neitrālu skaidrojumu par spāņu vārdu. Krievu tekstā nekad nerakstīt „в латышском языке”, „по-латышски”. **Katru tā pielāgoto kartīti uzskaiti PR aprakstā** (id + īsi, kas mainīts).
   - Krievu valodā, tāpat kā latviešu, nav artikulu — LV piezīmes par artikuliem parasti der, tikai pārraksti tās par krievu valodu.
   - Ja tas palīdz, esošā punktā drīkst pieminēt krievu valodas analoģiju (veids: indefinido bieži ≈ совершенный вид, imperfecto ≈ несовершенный вид) vai viltus draugu krievu lasītājam, **bet jaunus punktus nepievieno** un punktu skaits paliek kā LV.
10. **Lielais burts:** LV teikumi bieži sākas ar spāņu vārdu (`Concluido raksta bez…`, `Deber bez infinitīva…`). Ja krieviski šis vārds vairs nav teikuma sākumā, raksti to **ar mazo burtu**: `Слово concluido пишется без знака ударения.`, `Без инфинитива deber значит …`, `Используй cuando + subjuntivo.` Lielais burts paliek tikai citētā spāņu teikuma sākumā (`Скажи: Estoy cansado.`) un īpašvārdiem.
11. Ja spāņu piemērs pats runā par latviešu valodu (`el letón`), tulkojums paliek precīzs («латышский»); bet skaidrojumos piemērus izvēlies krievu lasītājam («например, испанский или русский»).
12. Ģeogrāfiskie un personvārdi piemēru tulkojumos — pēc krievu tradīcijas (Valencia → Валенсия, Juan → Хуан).
13. Neitrāla, cieņpilna valoda (человек с инвалидностью u. tml.), kā LV oriģinālā un RU glosās.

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
- **purple** = **krievu** vārds/frāze, kas tulko kartītes spāņu vārdu tieši šajā tekstā, **tieši tādā formā, kā tas ir tekstā** (piem. `маленькой`, `младший`, `написал`, `у меня есть`).
- **green** = tikai `comparison[].word` (visu `word` tekstu).
- Katrs termins ir **precīza apakšvirkne savā tekstā kā vesels vārds** (tie paši burti, tas pats lielais/mazais burts, tas pats ё/е). Bez dublikātiem. Tukšu krāsu neraksta (`{}` ja nav nekā).

Darba gaita:
1. Kad faila tulkojums gatavs, palaid
   `python3 courses/es/tools/gen_accents.py courses/es/cards/ru/k-NN.json courses/es/cards/ru/k-NN.json` (katram failam)
   — tas ieliek zilos (spāņu) akcentus droši un mēģina atrast violetos (krievu valodā atrod tikai daļu — locījumi, veidi, mijas).
2. **Pārskati violetos KATRAI kartītei ar roku:**
   - **ja spāņu piemērā ir zilais akcents (arī salīdzinājuma vārds), tulkojumā OBLIGĀTI jābūt violetajam — tā vārda krievu atbilsmei** tieši tajā formā, kā tā ir teikumā (`Vivimos en un piso pequeño.` → `маленькой`; `Es mi hermano pequeño.` → `младший`); skripts to uzskata par kļūdu E. Tikai ja krievu teikumā atbilsmes tiešām nav (piem. `No lo sé.` → `Не знаю.`), raksti `"lv": {"none": true}` un uzskaiti PR.
   - Darbības vārdiem iekrāso visu formu ar `-ся`; ja atbilsme ir izteiciens, iekrāso izteicienu (`tener prisa` → `спешу`, `hace falta` → `нужно`). Vienus pašus palīgvārdus (`в`, `на`, `не`, `бы`, `ли`, `же`) neiekrāso.
   - `explanation`, `tip`, `important`: violetie tur, kur tekstā ir `translation` nozīmes vai salīdzinājuma vārdu nozīmes krieviski.
   - izņem nepareizos (spāņu vārdi violetajā, vārdi, kas neattiecas uz kartītes vārdu, gen_accents nejaušās celma sakritības).
   - zilos nemaini (kirilicas un latīņu burtu dēļ krievu tekstā zilo „slazdu” nav). Ja zilais tekstā ir ar lielo burtu, bet teikuma vidū — izlabo tekstu (noteikums 10), nevis akcentu.
3. **Paralēli aģenti** drīkst strādāt pie savas daļas failiem, ja: pirmās ~25 kartītes vispirms pārtulko viens aģents un tās ir stila paraugs visiem pārējiem (uzruna, termini, pēdiņas, `translation` formāts); beigās viens vienots pārskats visiem daļas failiem (termini, uzruna, „ё”, pēdiņas); `check_cards_lang.py` palaists visiem daļas failiem kopā; **viens PR** daļai.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/ru /tmp/hun/es
for x in dic aff; do
  curl -sSfo /tmp/hun/ru/ru_RU.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/ru_RU/ru_RU.$x
  curl -sSfo /tmp/hun/es/es_ES.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.$x
done
cd courses/es
HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES python3 tools/check_cards_lang.py ru cards/ru/k-NN.json …   # visi savas daļas faili
```
- **`E` (kļūdas) jābūt 0.**
- **NEKAD nemaini spāņu tekstu (arī skaidrojumos), lai apietu skripta brīdinājumu.** Ja skripts dod E par pareizu tekstu, atstāj tekstu, kā ir, un PR aprakstā uzraksti, kurš E un kāpēc tas ir nepareizs (Claude izlabos skriptu).
- **`W` (aizdomīgi)** — izskati katru: izlabo, ja tā ir kļūda (drukas kļūda, pazudis spāņu vārds, trūkst violetā, translation nesaskan ar glosu, nepielāgota LV piezīme, pēdiņas, latīņu vārds, kas nav spāņu); ja tas ir pareizi (piem. īpašvārds, Hunspell nepazīst pareizu vārdu), atstāj un **PR aprakstā uzskaiti, kuri W palika un kāpēc** (grupās, ne katru atsevišķi, ja to ir daudz).
- Ja Hunspell vārdnīcas nevar lejupielādēt, palaid bez tām (skripts to pasaka) un PR aprakstā to norādi.

## PR
Commit **tikai** savas daļas `courses/es/cards/ru/k-NN.json` failus (nekādu citu failu — ne skriptu, ne LV/EN/DE kartīšu). PR uz `spanu-valoda`: **`UZDEVUMS363-<daļa>: ES kartītes RU k-NN…k-MM`** (piem. `UZDEVUMS363-A: ES kartītes RU k-01…k-06`). Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W);
- palikušie W un iemesls;
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- `"lv": {"none": true}` gadījumi (id);
- kartītes, kur bija šaubas par tulkojumu (id + īsi).
