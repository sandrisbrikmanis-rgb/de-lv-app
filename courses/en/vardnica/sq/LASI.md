# SQ vārdnīcas pārbaude (2026-12-25)
Darba mape `/home/claude/w` (skripti tur, dati `w/src`, saraksti `w/sq`). Dati: kaikki.org Albanian, UniMorph sqi, LibreOffice sq_AL, FrequencyWords 2018 sq.
Vārdnīca: fjalorthi.com (vārdu lapas; visu šķirkļu saraksts sitemap failos; locīšanas tabulas /prod/conjugateverb/), otrā fjale.al. fjalori.online nelietot (robots.txt aizliedz).
Secība: `sqtok.py` → sitemap uz `sq/sm.json` → `fj.py --verbi`, `fj.py --saraksts` → `lem.py` → `saraksti.py` → `par.py`, `l6.py`, `fal.py` → 1. palīgs → Claude izvērtē → `sqapply.py`, `sqnod.py` → 2. palīgs → `vardi.py`, `pab.py` (bibliotēka). `ovr.py` = pamatformas ar roku.
Uzmanību: viena LV atslēga nodarbībās var būt diviem angļu vārdiem (pulkstenis = watch un clock); pirms labošanas pārbaudīt visas vietas.
