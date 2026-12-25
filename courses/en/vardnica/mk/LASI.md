# MK vārdnīcas pārbaude (2026-12-25)
Darba mape `/home/claude/w` (skripti tur, dati `w/src`, saraksti `w/mk`). Dati: kaikki.org Macedonian → `src/mk.jsonl`, npm dictionary-mk, FrequencyWords 2018 mk.
Vārdnīca DRMJ (http://drmj.eu): `onto.py` no angļu puses (ātri, 4–5 lapas sekundē), `drmj.py` no maķedoniešu puses (lēni; vajag User-Agent, citādi „NoAgent”).
Secība: `mktok.py` → `tiers.py` → `onto_todo.py` → `onto.py --fails` (~70 min) → `drmj.py --fails` atlikumam → `merge.py` → `saraksti.py`, `L1b.py` → 1. palīgs → Claude izvērtē → `mkapply.py`, `mknod.py` → 2. palīgs → `vardi.py` (bibliotēkas vardi.tsv).
Citām valodām vērts vispirms meklēt, vai vārdnīcai ir „no angļu puses” lapas: viens pieprasījums dod daudz vārdu.
