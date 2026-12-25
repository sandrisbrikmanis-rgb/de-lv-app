# IS vārdnīcas pārbaude (2026-12-25)
Darba mape `/home/claude/w` (skripti tur, dati `w/src`, saraksti `w/is`, `w/kt/is`). `pip install islenska spylls`.
Dati: BÍN (pakotne islenska), lietotāja vardnica-de-is/en-de/de-lv.html (`izvilkt.js` → `w/dati-vardnicas/*.json`), kaikki.org Icelandic (`src/ic.jsonl.gz`), LibreOffice is, FrequencyWords 2018 is.
Secība: `izveidot.py IS Icelandic` → `istok.py` → `lem_is.py` (BÍN formas) → `saraksti_is.py`, `norma_is.py` (BÍN normas atzīmes), `gram_is.py`, `gram2.py` (saskaņa) → `norma_lab.py` → 1. palīgs → Claude → `isapply.py`, `isnod.py` → 2. palīgs → `vardi_is.py`, `pab_is.py` → `skaits3.py` (tie paši vārdi citos kursos).
`bin.py <vārdi>` = viss par vienu vārdu. Visu formu sameklēšana ilgst mazāk par minūti.
