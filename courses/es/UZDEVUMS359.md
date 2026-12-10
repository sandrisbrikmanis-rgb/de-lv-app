# UZDEVUMS359 — Spāņu kurss: skaidrojošo kartīšu tulkojums angliski (EN), k-01 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda`: `codex/uzdevums359-en-k01`.

Spāņu kursa skaidrojošās kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/k-01.json` … `k-27.json`, 1 300 kartīšu). Tās jāpārtulko 31 izejas valodā. Šis ir **pirmais (izmēģinājuma) uzdevums: angļu valoda, tikai `k-01.json` (49 kartītes)**. Kartīte skaidro **spāņu** vārdu angliski runājošam lasītājam.

## Ievade
- `courses/es/cards/lv/k-01.json` — LV oriģināls (tulko no šī).
- `courses/es/cards/paraugs-en.json` — **2 gatavas EN kartītes (a1:2 el agua, a1:6 pequeño)** — tieši tāds formāts, stils un akcenti, kādi vajadzīgi. Šīs divas kartītes izvadē ieliec nemainītas.
- `courses/es/lang/en/vardi.tsv` — apstiprinātās EN glosas (`id level de es glosa avots`) — `translation` laukam (sk. zemāk).
- `courses/es/cards/RULES-kartites.md` — kartīšu noteikumi (LV oriģinālam).
- `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` — akcentu ģenerators un pārbaude.

## Izvade
`courses/es/cards/en/k-01.json` — JSON masīvs, **tās pašas 49 kartītes tajā pašā secībā**, `indent=1`, `ensure_ascii=False` (UTF-8, bez `\uXXXX`).

Katra kartīte — tie paši lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē burtiski no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, katra piemēra `es`, katra salīdzinājuma `word`, un `comparison[].example` **spāņu daļu** (pirms ` – `). Elementu skaits katrā sadaļā = kā LV.
Piemēru atslēgas paliek **`es` un `lv`** — `lv` laukā tagad ir **angļu** teksts (tāpat kā vācu kursa `data/en/*.js`, kur `lv` = izejas valodas teksts).

### Tulko angliski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Britu angļu** (colour, flat, underground, -ise), dabiski un īsi, nevis vārds vārdā. Saglabā LV jēgu un visu saturu — neko neizlaid un nepievieno.
2. **Spāņu vārdi un teikumi tekstā paliek nemainīti** (ar akcentiem, ñ, ¿ ¡): `el agua fría`, `Cuando era pequeño…`. Netulko un nelabo spāņu tekstu.
3. `explanation[0]` sākas ar **`Main idea:`** (LV „Galvenā doma:”).
4. Pēdiņas **“…”** (LV „…” → “…”); apostrofs ’ vai '. Salīdzinājuma piemērs: `Spāņu teikums. – English sentence.` (viena ` – `).
5. Termini: spāņu laiku nosaukumi paliek spāniski (presente, indefinido, imperfecto, futuro, subjuntivo, participio); pārējie angliski: noun, verb, adjective, adverb, pronoun, preposition, article, gender, masculine, feminine, singular, plural, infinitive, reflexive verb.
6. **`translation`** = kartītes spāņu vārda nozīme angliski, ar mazo burtu (izņemot īpašvārdus), alternatīvas atdala ar `; `, darbības vārdi ar `to` (`to say`). Ņem **EN glosu no `lang/en/vardi.tsv`** tam pašam `id` (ja `id` tur nav — rindu ar to pašu `es`): glosas vārdi jāizmanto (piem. glosa `Small • Little` → `small; little`). Ja LV kartītes `translation` satur vēl kādu nozīmi, ko glosa nesedz, pievieno to angliski.
7. **Latviešu valodai specifiskas piezīmes pielāgo angļu lasītājam.** Ja LV tekstā ir „latviešu „pie” spāniski…”, „latviski …”, salīdzinājums ar vācu valodu u. tml. — pārraksti par angļu valodu (piem. „latviešu „būt” spāniski ir divi darbības vārdi” → „English “to be” is two verbs in Spanish”). Ja LV piezīme angliski nav vajadzīga vai nav patiesa (piem. angļu valodā nav tā paša slazda), pārveido to par neitrālu skaidrojumu par spāņu vārdu. EN tekstā nekad nerakstīt „in Latvian”. **Katru tā pielāgoto kartīti uzskaiti PR aprakstā** (id + īsi, kas mainīts).
8. Neitrāla, cieņpilna valoda (cilvēki ar invaliditāti u. tml.), kā LV oriģinālā.

## Krāsu akcenti (`sectionAccents`)
Formāts (skat. `cards/paraugs-en.json`):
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
- **purple** = **angļu** vārds/frāze, kas tulko kartītes spāņu vārdu tieši šajā tekstā (piem. `water`, `waters`, `small`, `little`, `younger`).
- **green** = tikai `comparison[].word` (visu `word` tekstu).
- Katrs termins ir **precīza apakšvirkne savā tekstā kā vesels vārds** (tie paši burti, tas pats lielais/mazais burts). Bez dublikātiem. Tukšu krāsu neraksta (`{}` ja nav nekā).

Darba gaita:
1. Kad `cards/en/k-01.json` tulkojums gatavs, palaid
   `python3 courses/es/tools/gen_accents.py courses/es/cards/en/k-01.json courses/es/cards/en/k-01.json`
   — tas ieliek zilos (spāņu) akcentus droši un mēģina atrast violetos (atrod tikai daļu).
2. **Pārskati violetos KATRAI kartītei ar roku:**
   - **katram `examples[].lv` jābūt violetajam** — angļu vārdam/frāzei, kas tulko kartītes spāņu vārdu tajā teikumā (`I have a small problem.` → `small`; `This is my younger brother.` → `younger`). Ja teikumā tas izteikts citādi, iekrāso to izteicienu; tukšs tikai tad, ja angļu teikumā tiešām nav atbilsmes.
   - `explanation`, `tip`, `important`: violetie tur, kur tekstā ir `translation` nozīmes vai salīdzinājuma vārdu nozīmes angliski.
   - izņem nepareizos (spāņu vārdi violetajā, palīgvārdi vieni paši — `a`, `the`, `to` — un vārdi, kas neattiecas uz kartītes vārdu).
   - zilos nemaini, ja vien tie nav kļūdaini.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/en /tmp/hun/es
for x in dic aff; do
  curl -sSfo /tmp/hun/en/en_GB.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/en/en_GB.$x
  curl -sSfo /tmp/hun/es/es_ES.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.$x
done
cd courses/es
HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES python3 tools/check_cards_lang.py en cards/en/k-01.json
```
- **`E` (kļūdas) jābūt 0.**
- **`W` (aizdomīgi)** — izskati katru: izlabo, ja tā ir kļūda (drukas kļūda, pazudis spāņu vārds, trūkst violetā, translation nesaskan ar glosu, nepielāgota LV piezīme); ja tas ir pareizi (piem. īpašvārds, Hunspell nepazīst pareizu vārdu), atstāj un **PR aprakstā uzskaiti, kuri W palika un kāpēc**.
- Ja Hunspell vārdnīcas nevar lejupielādēt, palaid bez tām (skripts to pasaka) un PR aprakstā to norādi.

## PR
Commit **tikai** `courses/es/cards/en/k-01.json`. PR uz `spanu-valoda`: **`UZDEVUMS359: ES kartītes EN k-01`**. Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W);
- palikušie W un iemesls;
- pielāgotās „latviešu/vācu” piezīmes (id + kas mainīts);
- kartītes, kur bija šaubas par tulkojumu (id + īsi).
