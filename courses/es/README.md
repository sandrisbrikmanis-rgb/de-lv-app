# Spāņu valodas kurss (darba mape)

Zars `spanu-valoda`. Pašreizējā lietotne šo mapi neielādē — dati tiks pievienoti lietotnei tikai pēc dzinēja pārbūves (pēc publicēšanas).

- `RULES-es.md` — noteikumi spāņu atbilsmēm (Spānijas norma, R1/R2/R3, kartīšu kandidāti, izvades formāts).
- `work/in/es-NN.tsv` — ievades partijas (9 995 vācu vārdi no `data/*.js` + LV/EN/esošā ES glosa). Izveido `tools/load.js` + `tools/make_batches.py`.
- `work/out/es-NN.tsv` — spāņu atbilsmes (Codex).
- `tools/check_es.py` — automātiska pārbaude (formāts, artikuls/dzimte/daudzskaitlis, Hunspell es_ES, dublikāti).
- `UZDEVUMS*.md` — uzdevumi Codex.
