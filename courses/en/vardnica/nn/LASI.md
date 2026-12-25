# NN vārdnīcas pārbaude (2026-12-25)
Darba mape `/home/claude/w` (skripti tur, dati `w/src`, `w/nn`, `w/kt/nn`). Der arī NB (dict=bm).
Dati: Nynorskordboka/Bokmålsordboka API (`nnf.py`, kešs `w/nn/*.jsonl`, ~45 min), visu šķirkļu saraksti `src/https___ord.uib.no_{nn,bm}_fil_article.json`, kaikki.org Norwegian Nynorsk (`src/nnk.jsonl.gz`), PONS EN–DE.
Secība: `izveidot.py NN "Norwegian Nynorsk"` → `nntok.py` → `nnf.py` → `saraksti_nn.py` (L3b = ir bokmål, nav nynorsk), `gram_nn.py` → 1. palīgs → Claude → `nnapply.py`, `nnnod.py` → 2. palīgs → `nntok.py`, `nnf.py` vēlreiz → `vardi_nn.py`, `pab_nn.py`, `saraksts_nn.py` → `skaits_nn.py` (tie paši vārdi citos kursos; tīrs saraksts `citi-kursi.tsv`).
`nnv.py [--f] <vārdi>` = viss par vienu vārdu.
