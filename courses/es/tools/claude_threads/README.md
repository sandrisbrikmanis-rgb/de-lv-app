# Claude pavedienu kārtība kartīšu tulkošanai (no CS, 2026-12-12)
1. `UZDEVUMS36N.md` valodai (šablons UZDEVUMS366.md — CS) + `LANG['<l>']` check_cards_lang.py + `check_cards_lang_ok/<l>.txt`.
2. Izmēģinājums k-01 (1 tulkotājs + 1 pārbaudītājs), tad k-02…k-27: 6 tulkotāji paralēli pa 4 failiem
   (`translator_cs.txt` → nomainīt valodu, FILES, TAG), pēc katra — neatkarīgs pārbaudītājs (`checker_cs.txt`, TAG cN).
   Darba faili /home/claude/w; Hunspell /home/claude/cache/<l>/, /home/claude/es/cache/es_ES.
3. Labojumi: `python3 tools/claude_threads/apply_review.py <l> cN k-NN …` (review_cN.tsv + review_cN_accents.tsv no /home/claude/w; raksta tikai norādītos failus), check, commit uz spanu-valoda.
4. Pārbaudītāju mācības → UZDEVUMS noteikumos. Patēriņš CS: ~5 % Ultra nedēļas limita, ~16 % 5 st. sesijas, ~2,5 h.


SK (2026-12-12, UZDEVUMS367): translator_sk.txt / checker_sk.txt; bez k-01 izmēģinājuma — 7 tulkotāji paralēli (k-01–03 + 6×4), tad 7 pārbaudītāji. ~3,3 milj. tokenu tulkošana + ~2,7 milj. pārbaude. Pēc pārbaudēm: (1) salīdzināt examples[].es zilos ar cards/cs (CS ir zilais, jaunajai valodai nav → pārnest zilos + violetie ar atsevišķu pavedienu); (2) grep sistemātiskiem kalkiem visos failos (SK: „so se” → „so zámenom se”). **Commit tikai pārbaudītos failus pa vārdam** (ne `git add courses/es`).

HR (2026-12-12, UZDEVUMS368): translator_hr.txt / checker_hr.txt; 7 tulkotāji (k-01–03 + 6×4) — 5 st. limits pārtrauca 6 no tiem pēc ~25 min, turpināti ar SendMessage pēc atiestatīšanas (darbs nepazūd). Tulkotājiem uzreiz `copy_es_blue.py hr sk k-NN` (salīdzinājuma vārdu zilie piemēros no SK). Pēc pārbaudēm: `s/sa` + spāņu vārds ar skriptu visos failos; salīdzinājumu nobīde — trigrammu salīdzinājums ar cards/sk. check_cards_lang `badwords` (srbizmi → W).

SR (2026-12-12, UZDEVUMS369): translator_sr.txt / checker_sr.txt; latinica, ekavica; check_cards_lang LANG['sr'] — sr-Latn Hunspell pieņem arī ijekavicu un kroātismus → badwords + `ijek` heuristika (ije/je → e, ja ekavisks variants ir vārds → W; izņēmumi IJEK_OK). Tulkotāji `copy_es_blue.py sr hr`. 7 tulkotāji (~380–515k tokenu, 30–52 min), 7 pārbaudītāji (~310–440k, 9–15 min) — 5 st. limits netika sasniegts. Pēc pārbaudēm ar skriptu: „menja se e → ie” → „konjuguje se sa …”, prievārds + spāņu vārds, nobīde pret cards/hr.

BS (2026-12-12, UZDEVUMS370): translator_bs.txt / checker_bs.txt; latinica, ijekavica, bosniešu leksika (ko, hiljada, hljeb, voz, tačno, historija, porodica, sedmica, španski, tokom, također), futur „pisat ću”, pēdiņas „…“ (kā data/bs). check_cards_lang LANG['bs'] — Hunspell bs_BA|hr_HR (vairākas vārdnīcas ar „|”), badwords kroātismi + ekavica + serbu futūrs (spāņu vārdi izņemti). Tulkotāji `copy_es_blue.py bs sr`. 7 tulkotāji (~410–535k tokenu, 25–34 min), 7 pārbaudītāji (~330–400k, 6–8 min) — 5 st. limits netika sasniegts. Labojumi c1 72+12, c2 76+1, c3 64+21, c4 8+9, c5 37+12, c6 20+16, c7 13+13; pēc tam skripts 103 (prievārds + spāņu vārds).

SL (2026-12-12, UZDEVUMS371; paralēli BG sarunai — 4 tulkotāji pa 6–7 failiem): translator_sl.txt / checker_sl.txt; knjižna slovenščina, „Glavna misel:”, pēdiņas »…« (kā data/sl), ostrivec (´), dvojina, komats pirms palīgteikuma, enklītiķi (je/bom beigās), rodilnik zanikanja. check_cards_lang LANG['sl'] — Hunspell sl_SI, ć/đ → E, badwords BCS vārdi. Tulkotāji `copy_es_blue.py sl bs`. 4 tulkotāji (~670–750k tokenu, 45–61 min), 4 pārbaudītāji (~435–640k, 9–12 min). Labojumi c1 32+12, c2 65+49, c3 24+6, c4 56+134; pēc tam skripts 105 + 13 (prievārds + spāņu vārds) + 58 violetie (nenoteiksme + se/si).
