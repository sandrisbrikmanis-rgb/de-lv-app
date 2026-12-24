# Meksikas variants 1 371 skaidrojošajai kartītei
- `r01–r14.tsv` — 1. redakcija; `p01–p14.tsv` — neatkarīgo pārbaudītāju atradumi; `papild.tsv`, `fr.tsv` — Claude papildinājumi.
- `galigi.py` apvieno visu un raksta `g.tsv` (GALĪGĀS rindas; formāts UZD.md). E/F der visām valodām, T/N/V jātulko 31 valodā, Z = Meksikā nerāda.
- `lapa.py` — LV tekstu pārbaudes lapa. Lietotājs LV tekstus un 59 nerādāmo sarakstu apstiprināja 2026-12-24 15:32.
- **PABEIGTS 2026-12-24: slānis visās 32 valodās `../nozimes/<l>.json`** (828 pilnas kartītes ar krāsām + 59 `nerada`; atslēga id + es; `mx` = jaunais galvenais vārds). NELABOT ar roku: `tools/mx_nozimes_buve.py buve <l>`, pārbaude `parb <l>`.
- `tulk/<l>/` — tulkojums (1.txt, 2.txt, virsraksti.json), pārbaudes un gala lasīšanas žurnāli ar lēmumiem, `gala-mans.tsv` = Claude aizstāšanas; `kopeji.tsv` = kopīgie labojumi.
- Izmaiņu pamats (vārdu pāris un drošība A/B) ir `g.tsv` pēdējās divās kolonnās; `kartites-pamati.tsv` ir tikai vecajām, arhivētajām kartītēm.
- `riki/` — darba skripti (ceļi uz pagaidu mapi). `spsk3.py` meklē Spānijas vārdus piezīmēs, kuru LV nav.
- Nav pārbaudīts: dzimtie lasītāji nav lasījuši; gala lasīšanas labojumi nav otrreiz izlasīti. Darba versijā slānis pieslēgts 2026-12-24; īstajā lietotnē nav.
