# ET vārdnīcas pārbaude (2026-12-26)
Darba mape `/home/claude/w` (skripti tur, dati `w/et`, `w/kt/et`, `w/src`, `w/bib/ET`).
**Avots:** Sõnaveeb, EKI ühendsõnastik 2026 (norma + skaidrojums + angļu atbilsmes + rekcija), no čaulas, ≥1 s pauze, ~1,3 s vārdam (10 119 vārdi ~3,6 h). Lapas paliek kešā `et/sv/`, repo un bibliotēkā nav kopētas. Fona darbam ir 2 h robeža: turpināt priekšplānā pa 10 min (`svget.py` izlaiž jau sameklēto).
Secība: `ettok.py` → `lemmas.py` (Vabamorf, pamatformas teikuma kontekstā; `et/need.json`) → `svget.py <saraksts>` → `svparse.py` (`et/sv.json`; lxml teksts jāpārvērš par str, citādi beidzas atmiņa) → `saraksti_et.py`, `gram_et.py`, `tahendab.py`, `tsit.py` → 1. palīgs → `pienem_et.py` → `etapply.py`, (`etnod.py`) → 2. palīgs → `etapply.py` → `vardi_et.py`, `pab_et.py` (arī HTML).
`etv.py [--p] <vārdi>` = viss par vienu vārdu. `citi-kursi.txt` = tie paši vārdi vācu, spāņu un Meksikas kursā (`citi.py`; NAV labots, gaida lietotāja atbildi).
