# FI vārdnīcas pārbaude: sagatave (2026-12-28); pārbaude vēl NAV sākta
Uzdevums: projekta fails `claude/UZDEVUMS-vardnicu-parbaude-30-valodas.md`, sadaļa „FI sagatave”. Paraugs visiem pārējiem skriptiem: `../hu/` (`../hu/LASI.md`).
- `kts.py` = Kielitoimiston sanakirja (Kotus): `isi(vārds)` → nozīmes ar numuriem, stila atzīmes (ark., vanh.…), piemēri, locījumi. Kešs `/home/claude/w/fi/kts` (repo NELIKT), 1 s pauze. Ja atsaka vai prasa cilvēka pārbaudi: apstāties, neapiet.
- `fitok.py` (palaist no `/home/claude/w`, vajag mapi `fi/`): vārdi no kartītēm un nodarbībām → `fi/W.json`.
- Voikko: `apt-get install libvoikko1 voikko-fi python3-libvoikko` (pareizrakstība, pamatforma, locījums).
