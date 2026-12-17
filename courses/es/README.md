# Spāņu valodas kurss (darba mape)

Zars `spanu-valoda`. Pašreizējā lietotne šo mapi neielādē — dati tiks pievienoti lietotnei tikai pēc dzinēja pārbūves (pēc publicēšanas).

- `RULES-es.md` — noteikumi spāņu atbilsmēm (Spānijas norma, R1/R2/R3, kartīšu kandidāti, izvades formāts).
- `work/in/es-NN.tsv` — ievades partijas (9 995 vācu vārdi no `data/*.js` + LV/EN/esošā ES glosa). Izveido `tools/load.js` + `tools/make_batches.py`.
- `work/out/es-NN.tsv` — spāņu atbilsmes (Codex).
- `tools/check_es.py` — automātiska pārbaude (formāts, artikuls/dzimte/daudzskaitlis, Hunspell es_ES, dublikāti).
- `UZDEVUMS*.md` — uzdevumi Codex.
- `verbs/` — darbības vārdu tabulas (2. posms): `saraksts.tsv`, `labojumi.tsv`, `verbs-es.json`; `tools/gen_verbs.py`, `tools/check_verbs.py` (sk. `verbs/README.md`).
- `sentences/sentences-es.tsv` — kursa teikumi (ES + DE oriģināls); `tools/build_sentences.js`.
- `lang/<l>/` — 4. posms: spāņu kursa glosas izejas valodā `<l>`: `vardi.tsv` (id, level, de, es, glosa, avots DE/LAB), `labojumi.tsv` (Claude labojumi). Būvē: `node tools/dump_glosses.js` (→ `work/glosses.tsv`, netiek glabāts git) un `python3 tools/build_lang.py <l>`; pārbaudes lapa — `tools/review_glosses.py`.
- `lang/<l>/verbi.tsv` → `tools/build_verbs_lang.py <l>` → `lang/<l>/verbi.json`: darbības vārdu formu tulkojumi (210 × infinitivo + 6 formas).
- `variants/mx/` — Meksikas variants: tikai atšķirīgie vārdi un teikumi (sk. `variants/mx/README.md`); pārbaude `tools/check_variant.py mx`.
