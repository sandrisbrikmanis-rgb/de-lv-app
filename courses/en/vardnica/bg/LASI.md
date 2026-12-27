# BG vārdnīcas pārbaude (2026-12-27): angļu kurss
Darba mape `/home/claude/w` (skripti tur, dati `w/bg`, `w/dl`, `w/kt/bg`, `w/bib/BG`). Vārdnīcu datus repo NELIKT.
**Avoti:** „Речко” (`rechko.py`), Hunspell bg_BG, sešas Vikivārdnīcas (`../hr/dl_tr.py`, `dl_en.py`, kods bg), PONS EN–DE (`../hr/pons.js`).
Secība: `rechko.py taisi`, `dl_tr.py`, `dl_en.py`, `pons.js` → `bgtok.py` → `tag_bg.py` (classla bg, ~7 min) → `lemmas_bg.py` → `gram_bg.py` → `saraksti_bg.py`, `lasit1_bg.py`, `c1_bg.py`, `lasit2_bg.py` → abi palīgi → `pienem_bg.py`, `bgapply.py`, `bgnod.py` → 2. palīgs izlasa ielikto → `vardi_bg.py`, `pab_bg.py`, `pielikt_numurus.py BG`. `skaits_bg.py` = skaitļi atskaitei.
**Pieredze:** lasīšanas kopijā ielikt dažas tīšas kļūdas (ne repo!), lai redzētu, cik 2. palīgs pamana (BG: 5 no 7). `hsyn` nedrīkst par otru avotu skaitīt paša vārda formu. Pirms dzimtes labojuma nodarbībā izlasīt iepriekšējo dialoga rindu: atbilde par момче ir „то” (abi palīgi te kļūdījās).
