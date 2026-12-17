# Meksikas spāņu variants (slānis virs courses/es)

Spānijas kurss paliek pamats. Šeit ir TIKAI tie ieraksti, kur Meksikā saka citādi. Lietotne šo mapi neielādē; varianta izvēle būs pēc dzinēja pārbūves.

- `vardi.tsv` — 436 vārdi: `id`, `es` (kursa ieraksts), `mx` (visa ieraksta aizvietotājs), `veids`, `drosiba`, `avots`.
- `teikumi.tsv` — 68 teikumi: `idx`, pārējais tāpat.
- `vardi-formas.tsv` — 363 lietvārdu artikuls, dzimte un daudzskaitlis (tukšs, ja daudzskaitli nelieto), kā Spānijas `work/out`.
- `verbi.json`, `verbi.tsv` — 212 darbības vārdu tabulas; NELABOT ar roku, ģenerē `tools/gen_verbs_mx.py` no `verbs/verbs-es.json` un `verbi-izmainas.tsv` (conducir → manejar, devolver → regresar; pielikti descomponerse, reprobar). Nav vosotros; laiku nosaukumi kā Meksikas skolās: pretérito, copretérito.
- `verbi-lv.tsv` — šo 4 darbības vārdu latviešu formas (descomponerse un reprobar — melnraksts). Citās valodās manejar ņem no `conducir` rindas (no infinitīva tikai daļu pirms „ • ”), regresar no `devolver` rindas.
- `kartites.tsv` — 1194 vietas 565 skaidrojošajās kartītēs (no 1300): `id`, `lauks`, `es`, `mx`, `veids`, `drosiba`, `pamats`. Lauks: `es` galvenais vārds, `forms` formas (atdala ` | `), `e0`–`e4` piemērs, `c0`–`c2` salīdzinājuma piemērs (daļa pirms „ – ”), `w0`–`w2` salīdzinājuma vārds. Spāņu teksts visās 32 valodās ir vienāds, tāpēc vienu reizi derīgs visām.
- `kartites-pamati.tsv` — katrs vārdu pāris, uz ko balstās kartīšu izmaiņas, ar avotu; `pamats` atsaucas uz to.
- `teksti/lv.json` — **MELNRAKSTS, gaida lietotāja pārbaudi (2026-12-17):** Meksikas latviešu teksts 45 kartītēm, kurām mainās galvenais vārds: `explanation`, `tip`, `important` un `comparison` (tikai nomainītie salīdzinājumi, pilns ieraksts). Pēc apstiprināšanas tulko 31 valodā (`teksti/<l>.json`).
- `kartites-teksti.tsv` — 355 kartītes, kuru skaidrojums, padoms vai „Svarīgi” Meksikai jāpārskata (nav pārrakstīts).
- `veids`: M — jāmaina (Meksikā nelieto, cita nozīme vai rupjš), P — ieteicams (saprot, bet saka citādi), R — cita rakstība, uzsvars vai dzimte.
- `drosiba`: A — avots norāda Meksiku vai Ameriku, vai ir no Meksikas; B — vārdnīcā sinonīms bez Meksikas atzīmes.
- Tulkojumi 32 valodās NEMAINĀS: nozīme ir tā pati, tos ņem no `lang/<l>/vardi.tsv` pēc `id`.
- Pārbaude: `python3 courses/es/tools/check_variant.py mx`. Palaist arī pēc katra labojuma kursa `es` laukā — tad pārbaude pasaka, kuri ieraksti jāpārskata.

## Noteikumi
1. Ne vairāk kā 2 vārdi ierakstā (R1), bez iekavām; pirmais ir tas, ko māca.
2. Jaunu vārdu liek tikai tad, kad tas atrasts avotā (vārdnīca → iestāde → laikraksts).
3. vosotros → ustedes + „ellos” forma.

## Vēl nav izdarīts
- 34 vārdi un 5 teikumi bez avota (saraksts projektā: claude/meksikas-spanu-vardi.md); tur paliek Spānijas vārds.
- Kartīšu skaidrojumi (`kartites-teksti.tsv`): vispirms latviski, lietotāja pārbaude, tad 31 valoda. 45 kartītēm mainās galvenais vārds; 56 tikai piemin Spāniju vai Ameriku un var palikt.
- Kartītēs saliktā pagātne (he comprado) atstāta: Meksikā to saprot, bet par nesen notikušo biežāk saka compré.
- Dažu salīdzinājumu nozīme Meksikā sašaurinās (el piso — stāvs, grīda; el billete — banknote; suspender — atcelt): jālabo kopā ar skaidrojumiem.
- Kad ieviesīs lietotnē: daži `mx` vārdi kursā jau ir citā ierakstā (tejer, la bolsa, la comida, el piso, el banco, la tarea u. c.) — jāizlemj par dublikātiem. „el boleto” kursā ir arī baravika (b1:2739).
- `descomponerse` un `reprobar` tulkojumi 31 valodā.
- Audio es-MX.
