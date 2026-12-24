# BS vārdnīcas pārbaude (2026-12-24)
Darba mape `/home/claude/w` (skripti tur, dati `w/src`, saraksti `w/bs`). Der arī HR, SR (tie paši avoti).
Dati: hrLex_v1.3, srLex_v1.3 (clarin.si 11356/1232, 1233), kaikki.org Serbo-Croatian → `src/sh.jsonl`, LibreOffice bs_BA, FrequencyWords 2018 bs/hr/sr.
Secība: `bstok.py` (vārdi) → `bslex.py` → `kaik.py` → `lem.py` → `hjp.py --fails` (~55 min) → `mean.py`, `cmean.py`, `saraksti.py` → 1. palīgs (`UZDEVUMS-vard1.md`) → `bsapply.py`, `bsnod.py` → 2. palīgs (`UZDEVUMS-vard2.md`) → `bsapply.py`.
Pirms `cards_i18n.py build`: `build_us_cards.py` ar VISĀM partijām (visi `cards/txt` nosaukumi + `papildus`), citādi kartītes iznāk tukšas; vajag `w/hs/en_GB.*`, `en_US.*` (npm dictionary-en-gb, dictionary-en).
