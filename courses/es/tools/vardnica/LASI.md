# Spāņu kursa tulkojumu pārbaude vārdnīcās un otrais lasījums (sākts 2026-12-30)
Uzdevums un stāvoklis: projekta `claude/UZDEVUMS-spanu-vardnicu-parbaude.md`. Vārdnīcu datus repo NELIKT.
1. Dati: lietotāja `Biblioteka/<L>/{formas,vardnica,tulkojumi}.zip` → `/home/claude/w/lib/<l>/` (bs, sr = hr), `vardi.tsv` paliek uploads mapē, `rakstiba/*` → `/home/claude/cache/<l>/`; `apt install hunspell voikko-fi python3-libvoikko`.
2. `../lesson_i18n.py extract`; `sagat.py <l>` → `/home/claude/w/esv/<l>/`: `rakst.tsv`, `noz.tsv` (1. palīgam), `lasit/A|B/NN.txt` (2. palīgiem, 16 tīšas kļūdas; atbildes `esv/.t/<l>.json`). `es_sync.py` papildina i18n ar uzbūvētajiem failiem.
3. Palīgu uzdevumi `UZDEVUMS-1.md`, `UZDEVUMS-2.md`. Meklēt: `v.py`.
4. `izvert.py <l> rada|liec`: Claude lēmums par KATRU ieteikumu; žurnāls `parbaude/nod/<l>.tsv`.
5. Kartītes, gramatika, vārdu saraksts: `sagat2.py`, `dalas.py`, `UZDEVUMS-4.md` (1. lasījums), `liec2.py <l> rada|` ar `d2/lemumi.tsv`, `viena.py` + `UZDEVUMS-5.md` (noslēguma lasījums), `UZDEVUMS-6.md` (vai katrai spāņu nozīmei ir tulkojums), `parbaudi2.py` (vai viss ielikts ir datos). Žurnāls `parbaude/d2/<l>.tsv`.
