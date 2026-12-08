# Spāņu darbības vārdu tabulas (2. posms)

Lietotāja lēmumi 2026-12-08: **neregulārie darb. v. A1–B1** + paraugi `hablar`, `comer`, `vivir` + `haber`; **abi veidi** — viena forma katram laikam (tulkojumam un testiem, kā vācu `data/verbs.js`) un pilna tabula ar 6 personām (bez tulkojuma).

## Faili
- `saraksts.tsv` — 210 darb. v.: `id` (saite uz spāņu kursa vārdu → glosas 32 valodās; `haber` bez id), `level`, `es`, `de`, `lv`, `model` (`IRR`, `REG` paraugs, `AUX`).
- `labojumi.tsv` — formas, ko Claude labojis pēc DLE/DPD (ar avotu); `gen_verbs.py` tās pārraksta pāri ģenerētajām.
- `verbs-es.json` — rezultāts: `forms` (presente, indefinido, imperfecto, futuro, subjuntivo, participio) + `table` (5 laiki × yo, tú, él, nosotros, vosotros, ellos).
- `verbs-es.tsv` — tas pats pārskatīšanai.

## Galvenās formas (`forms`)
- presente: `yo tengo · él tiene` (1. pers. rāda yo-neregularitāti: tengo, hago, conozco); pārējie laiki `él …`; subjuntivo `que él tenga`; participio bez vietniekvārda.
- Atgriezeniskie ar vietniekvārdu (`yo me siento · él se sienta`); `doler` ar `le` (`le duele`); `llover`, `nevar` — tikai 3. pers. vsk. (`llueve`), pārējās personas tukšas.
- Tulkojumi katrai valodai — 4. posmā (viena valoda = viena saruna), kā vācu `data/<l>/verbs.js`.

## Būvēšana un pārbaude
```
pip install verbecc spylls
python3 courses/es/tools/gen_verbs.py
python3 courses/es/tools/check_verbs.py jehle_verb_database.csv   # github.com/ghidinelli/fred-jehle-spanish-verbs
```
`check_verbs.py`: struktūra, Hunspell es_ES (katra forma), salīdzinājums ar Fred Jehle datubāzi (138 no 210 darb. v.); izskaidrotie izņēmumi — `KNOWN`. Ortografía 2010 (`rio`, `riais`, `hui`, `huis`, `guio`, `fie`; `dé`, `sé` paliek) — `orto2010()`.
