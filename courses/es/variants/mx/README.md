# Meksikas spāņu variants (slānis virs courses/es)

Spānijas kurss paliek pamats. Šeit ir TIKAI tie ieraksti, kur Meksikā saka citādi. Lietotne šo mapi neielādē; varianta izvēle būs pēc dzinēja pārbūves.

- `vardi.tsv` — 426 vārdi: `id`, `es` (kursa ieraksts), `mx` (visa ieraksta aizvietotājs), `veids`, `drosiba`, `avots`.
- `teikumi.tsv` — 65 teikumi: `idx`, pārējais tāpat.
- `veids`: M — jāmaina (Meksikā nelieto, cita nozīme vai rupjš), P — ieteicams (saprot, bet saka citādi), R — cita rakstība, uzsvars vai dzimte.
- `drosiba`: A — avots norāda Meksiku vai Ameriku, vai ir no Meksikas; B — vārdnīcā sinonīms bez Meksikas atzīmes.
- Tulkojumi 32 valodās NEMAINĀS: nozīme ir tā pati, tos ņem no `lang/<l>/vardi.tsv` pēc `id`.
- Pārbaude: `python3 courses/es/tools/check_variant.py mx`. Palaist arī pēc katra labojuma kursa `es` laukā — tad pārbaude pasaka, kuri ieraksti jāpārskata.

## Noteikumi
1. Ne vairāk kā 2 vārdi ierakstā (R1), bez iekavām; pirmais ir tas, ko māca.
2. Jaunu vārdu liek tikai tad, kad tas atrasts avotā (vārdnīca → iestāde → laikraksts).
3. vosotros → ustedes + „ellos” forma; darbības vārdu tabulās (`verbs/`) variantā paslēpj vosotros rindu.

## Vēl nav izdarīts
- 39 vārdi un 8 teikumi bez avota (saraksts projektā: claude/meksikas-spanu-vardi.md); tur paliek Spānijas vārds.
- Skaidrojošās kartītes (`cards/`): nav pārskatītas.
- Kad ieviesīs lietotnē: daži `mx` vārdi kursā jau ir citā ierakstā (tejer, la bolsa, la comida, el piso, el banco, la tarea u. c.) — jāizlemj par dublikātiem. „el boleto” kursā ir arī baravika (b1:2739).
- Audio es-MX.
