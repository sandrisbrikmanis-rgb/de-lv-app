# Spāņu audio (Spānija un Meksika)
Tvērums tāds pats kā vācu kursam: vārdi, daudzskaitļi, darbības vārdi, 796 teikumi un skaidrojošo kartīšu virsraksti. Nodarbībām, gramatikas lapām un kartīšu piemēriem audio nav (vācu kursā arī nav).
- `tools/audio_saraksts.py` → `es.tsv` (14 517), `mx.tsv` (14 462); kopā ap 407 000 zīmju. Pēc spāņu teksta labojuma palaist vēlreiz; nemainītajiem faila nosaukums paliek.
- `ierunat.js` — Azure AI Speech, es-ES-ElviraNeural un es-MX-DaliaNeural, 24 kHz/48k mono MP3 → `public/audio-es/<es|mx>/`. Pārbaudīts tikai ar izmēģinājuma serveri; ar īsto Azure vēl nav palaists.
