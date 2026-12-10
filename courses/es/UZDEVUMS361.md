# UZDEVUMS361 — Spāņu kurss: skaidrojošo kartīšu tulkojums angliski (EN), k-02 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums361-en-<daļa>` (piem. `codex/uzdevums361-en-a`).

**Uzdevums ir sadalīts daļās; katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-02 … k-06 | 247 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**.

Spāņu kursa skaidrojošās kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/k-01.json` … `k-27.json`, 1 300 kartīšu). Tās jāpārtulko 31 izejas valodā. Izmēģinājums `k-01` (UZDEVUMS359, PR #1346) ir pārbaudīts un apvienots — **`courses/es/cards/en/k-01.json` ir apstiprināts paraugs** stilam, terminiem, pielāgojumiem un akcentiem. Kartīte skaidro **spāņu** vārdu angliski runājošam lasītājam.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (tulko no tiem).
- `courses/es/cards/en/k-01.json` — **49 apstiprinātas EN kartītes** — tieši tāds formāts, stils un akcenti, kādi vajadzīgi. Pirms sāc, izlasi vismaz 10 no tām (arī a1:21, a1:78, a1:93, a1:167 — pielāgotās piezīmes).
- `courses/es/lang/en/vardi.tsv` — apstiprinātās EN glosas (`id level de es glosa avots`) — `translation` laukam (sk. zemāk).
- `courses/es/cards/RULES-kartites.md` — kartīšu noteikumi (LV oriģinālam).
- `courses/es/tools/gen_accents.py`, `courses/es/tools/check_cards_lang.py` — akcentu ģenerators un pārbaude.

## Izvade
`courses/es/cards/en/k-NN.json` katram savas daļas failam — JSON masīvs, **tās pašas kartītes tajā pašā secībā kā LV failā**, `indent=1`, `ensure_ascii=False` (UTF-8, bez `\uXXXX`).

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
6. **`translation`** = kartītes spāņu vārda nozīme angliski; **galvenā kartītes nozīme pirmā**, ar mazo burtu (izņemot īpašvārdus), alternatīvas atdala ar `; `, darbības vārdi ar `to` (`to say`). Ņem **EN glosu no `lang/en/vardi.tsv`** tam pašam `id` (ja `id` tur nav — rindu ar to pašu `es`): glosas vārdi jāizmanto (piem. glosa `Small • Little` → `small; little`). Ja LV kartītes `translation` satur vēl kādu nozīmi, ko glosa nesedz, pievieno to angliski.
7. **Latviešu valodai specifiskas piezīmes pielāgo angļu lasītājam.** Ja LV tekstā ir „latviešu „pie” spāniski…”, „latviski …”, salīdzinājums ar vācu valodu u. tml. — pārraksti par angļu valodu (piem. „latviešu „būt” spāniski ir divi darbības vārdi” → „English “to be” is two verbs in Spanish”). Ja LV piezīme angliski nav vajadzīga vai nav patiesa (piem. angļu valodā nav tā paša slazda), pārveido to par neitrālu skaidrojumu par spāņu vārdu. EN tekstā nekad nerakstīt „in Latvian”. **Katru tā pielāgoto kartīti uzskaiti PR aprakstā** (id + īsi, kas mainīts).
8. **Lielais burts:** LV teikumi bieži sākas ar spāņu vārdu (`Concluido raksta bez…`, `Deber bez infinitīva…`). Ja angliski šis vārds vairs nav teikuma sākumā, raksti to **ar mazo burtu**: „Write concluido without an accent.”, „Without an infinitive, deber means…”, „Use cuando + subjuntivo”. Lielais burts paliek tikai citētā spāņu teikuma sākumā (`Use Estoy cansado.`) un īpašvārdiem.
9. Ja spāņu piemērs pats runā par latviešu valodu (`el letón`), tulkojums paliek precīzs („Latvian”); bet skaidrojumos piemērus izvēlies angļu lasītājam („such as Spanish or English”).
10. Neitrāla, cieņpilna valoda (cilvēki ar invaliditāti u. tml.), kā LV oriģinālā.

## Krāsu akcenti (`sectionAccents`)
Formāts (skat. `cards/en/k-01.json`):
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
1. Kad faila tulkojums gatavs, palaid
   `python3 courses/es/tools/gen_accents.py courses/es/cards/en/k-NN.json courses/es/cards/en/k-NN.json` (katram failam)
   — tas ieliek zilos (spāņu) akcentus droši un mēģina atrast violetos (atrod tikai daļu).
2. **Pārskati violetos KATRAI kartītei ar roku:**
   - **ja spāņu piemērā ir zilais akcents (arī salīdzinājuma vārds, piem. `reforzado`, `tambaleaba`, `Negó`), tulkojumā OBLIGĀTI jābūt violetajam — tā vārda angļu atbilsmei** (`stepped up`, `staggered`, `denied`); skripts to tagad uzskata par kļūdu E. Tikai ja angļu teikumā atbilsmes tiešām nav (piem. `No lo sé.` → `I don’t know.`), raksti `"lv": {"none": true}` un uzskaiti PR. Pēdiņas un apostrofs — kā k-01 (’ “ ”).
   - **katram `examples[].lv` jābūt violetajam** — angļu vārdam/frāzei, kas tulko kartītes spāņu vārdu tajā teikumā (`I have a small problem.` → `small`; `This is my younger brother.` → `younger`). Ja teikumā tas izteikts citādi, iekrāso to izteicienu; tukšs tikai tad, ja angļu teikumā tiešām nav atbilsmes.
   - `explanation`, `tip`, `important`: violetie tur, kur tekstā ir `translation` nozīmes vai salīdzinājuma vārdu nozīmes angliski.
   - izņem nepareizos (spāņu vārdi violetajā, palīgvārdi vieni paši — `a`, `the`, `to` — un vārdi, kas neattiecas uz kartītes vārdu).
   - **zilajos** izņem īsus spāņu vārdus, kas tekstā ir arī angļu vārdi (`a`, `en`, `no`, `me`, `he`, `has`, `son`, `come`, `el`, `de`…), **ja tie konkrētajā tekstā parādās kā angļu vārdi** (piem. „marks **a** limit” — `a` nav zils). Skripts tos atzīmē W „ir arī en vārds”. Citādi zilos nemaini.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/en /tmp/hun/es
for x in dic aff; do
  curl -sSfo /tmp/hun/en/en_GB.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/en/en_GB.$x
  curl -sSfo /tmp/hun/es/es_ES.$x https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.$x
done
cd courses/es
HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES python3 tools/check_cards_lang.py en cards/en/k-NN.json …   # visi savas daļas faili
```
- **`E` (kļūdas) jābūt 0.**
- **NEKAD nemaini spāņu tekstu (arī skaidrojumos), lai apietu skripta brīdinājumu.** Ja skripts dod E par pareizu tekstu, atstāj tekstu, kā ir, un PR aprakstā uzraksti, kurš E un kāpēc tas ir nepareizs (Claude izlabos skriptu).
- **`W` (aizdomīgi)** — izskati katru: izlabo, ja tā ir kļūda (drukas kļūda, pazudis spāņu vārds, trūkst violetā, translation nesaskan ar glosu, nepielāgota LV piezīme); ja tas ir pareizi (piem. īpašvārds, Hunspell nepazīst pareizu vārdu), atstāj un **PR aprakstā uzskaiti, kuri W palika un kāpēc**.
- Ja Hunspell vārdnīcas nevar lejupielādēt, palaid bez tām (skripts to pasaka) un PR aprakstā to norādi.

## PR
Commit **tikai** savas daļas `courses/es/cards/en/k-NN.json` failus. PR uz `spanu-valoda`: **`UZDEVUMS361-<daļa>: ES kartītes EN k-NN…k-MM`** (piem. `UZDEVUMS361-A: ES kartītes EN k-02…k-06`). Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W);
- palikušie W un iemesls;
- pielāgotās „latviešu/vācu” piezīmes (id + kas mainīts);
- kartītes, kur bija šaubas par tulkojumu (id + īsi).
