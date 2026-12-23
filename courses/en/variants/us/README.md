# ASV angļu variants (slānis virs courses/en)
Tikai ieraksti, kur ASV saka vai raksta citādi. `vardi.tsv`: id, en (kursa ieraksts), us (visa ieraksta aizvietotājs), veids, drosiba, avots.
- `veids`: M jāmaina (ASV nelieto vai cita nozīme), P ieteicams, R rakstība. `drosiba`: A avots norāda reģionu.
- Dublikātus ASV slānī (pupil un student → student; flat un apartment → apartment) neizmet, lai numuri un progress sakrīt.
- Tulkojumi nemainās. Pārbaude: `python3 courses/en/tools/check_en.py`.
- `verbi.json`, `verbi.tsv` — 18 darbības vārdi, kam ASV formas atšķiras (ģenerē `tools/gen_verbs.py`; ar roku nelabot). `teikumi.tsv` — 103 teikumi: idx, en, us, veids, drosiba, avots.
- `drosiba` B: avots apstiprina, ka pamatvārds ir britu, bet ASV vārdu izvēlējies Claude.

## Kartītes (2026-12-23)
`cards/labojumi/k-NN.tsv` — ASV izmaiņas pret `courses/en/cards/txt`, `cards/gb-labojumi/` — GB virsrakstu tīrīšana; `NAV` = variantā vienai nozīmei kartītes nav. Būve un pārbaude: `python3 tools/build_us_cards.py paraugs k-01 … k-26` → `cards/build/kartites-gb.json` (1 211) un `kartites-us.json` (1 175). Lietotnei ņem šos divus failus, nevis `courses/en/cards/lv`.
