# Claude pavedienu kārtība kartīšu tulkošanai (no CS, 2026-12-12)
1. `UZDEVUMS36N.md` valodai (šablons UZDEVUMS366.md — CS) + `LANG['<l>']` check_cards_lang.py + `check_cards_lang_ok/<l>.txt`.
2. Izmēģinājums k-01 (1 tulkotājs + 1 pārbaudītājs), tad k-02…k-27: 6 tulkotāji paralēli pa 4 failiem
   (`translator_cs.txt` → nomainīt valodu, FILES, TAG), pēc katra — neatkarīgs pārbaudītājs (`checker_cs.txt`, TAG cN).
   Darba faili /home/claude/w; Hunspell /home/claude/cache/<l>/, /home/claude/es/cache/es_ES.
3. Labojumi: `python3 tools/claude_threads/apply_review.py <l> cN k-NN …` (review_cN.tsv + review_cN_accents.tsv no /home/claude/w; raksta tikai norādītos failus), check, commit uz spanu-valoda.
4. Pārbaudītāju mācības → UZDEVUMS noteikumos. Patēriņš CS: ~5 % Ultra nedēļas limita, ~16 % 5 st. sesijas, ~2,5 h.


SK (2026-12-12, UZDEVUMS367): translator_sk.txt / checker_sk.txt; bez k-01 izmēģinājuma — 7 tulkotāji paralēli (k-01–03 + 6×4), tad 7 pārbaudītāji. ~3,3 milj. tokenu tulkošana + ~2,7 milj. pārbaude. Pēc pārbaudēm: (1) salīdzināt examples[].es zilos ar cards/cs (CS ir zilais, jaunajai valodai nav → pārnest zilos + violetie ar atsevišķu pavedienu); (2) grep sistemātiskiem kalkiem visos failos (SK: „so se” → „so zámenom se”). **Commit tikai pārbaudītos failus pa vārdam** (ne `git add courses/es`).
