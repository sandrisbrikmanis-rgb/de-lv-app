# Meksikas spāņu variants (slānis virs courses/es)

Spānijas kurss paliek pamats. Šeit ir TIKAI tie ieraksti, kur Meksikā saka citādi. Lietotne šo mapi neielādē; varianta izvēle būs pēc dzinēja pārbūves.

- `vardi.tsv` — 462 vārdi: `id`, `es` (kursa ieraksts), `mx` (visa ieraksta aizvietotājs), `veids`, `drosiba`, `avots`.
- `teikumi.tsv` — 73 teikumi: `idx`, pārējais tāpat.
- `vardi-formas.tsv` — 386 lietvārdu artikuls, dzimte un daudzskaitlis (tukšs, ja daudzskaitli nelieto), kā Spānijas `work/out`.
- `verbi.json`, `verbi.tsv` — 212 darbības vārdu tabulas; NELABOT ar roku, ģenerē `tools/gen_verbs_mx.py` no `verbs/verbs-es.json` un `verbi-izmainas.tsv` (conducir → manejar, devolver → regresar; pielikti descomponerse, reprobar). Nav vosotros; laiku nosaukumi kā Meksikas skolās: pretérito, copretérito.
- `verbi-lang/<l>.tsv` — 4 jauno darbības vārdu (manejar, regresar, descomponerse, reprobar) tulkojumi un formas 32 valodās; pārējiem 208 der kursa `lang/<l>/verbi.tsv`.
- `kartites.tsv` — 1239 vietas 565 skaidrojošajās kartītēs (no 1300): `id`, `lauks`, `es`, `mx`, `veids`, `drosiba`, `pamats`. Lauks: `es` galvenais vārds, `forms` formas (atdala ` | `), `e0`–`e4` piemērs, `c0`–`c2` salīdzinājuma piemērs (daļa pirms „ – ”), `w0`–`w2` salīdzinājuma vārds. Spāņu teksts visās 32 valodās ir vienāds, tāpēc vienu reizi derīgs visām.
- `kartites-pamati.tsv` — katrs vārdu pāris, uz ko balstās kartīšu izmaiņas, ar avotu; `pamats` atsaucas uz to.
- `teksti/<l>.json` — kartīšu skaidrojumi 32 valodās: 343 kartītes, TIKAI mainītie lauki (`explanation`, `tip`, `important` — pilns saraksts; `comparison` — pēc numura: vai nu tikai `meaning`, vai pilns `word`, `meaning`, `example`). Pārējos laukus ņem no `cards/<l>/`, spāņu teikumus — no `kartites.tsv`. Lauku kopai visās valodās jābūt vienādai (pārbauda skripts). Latviešu tekstu lietotājs var labot jebkurā laikā; tad labojumu ieliek visās valodās.
- `akcenti-es.json` — krāsu akcenti mainītajiem spāņu piemēriem (zilie) un salīdzinājuma vārdiem (zaļie), kopīgi visām valodām; `akcenti/<l>.json` — akcenti tieši tiem laukiem, kas ir `teksti/<l>.json`. Pārējos ņem no `cards/<l>/`. Mainot tekstu, jāmaina arī akcenti; pārbaude `python3 courses/es/tools/check_accents.py`.
- `kartites-teksti.tsv` — darba saraksts ar 355 kartītēm, kuru skaidrojumi bija jāpārskata (PABEIGTS 2026-12-17; 12 kartītēs teksts der abiem variantiem).
- `gramatika.json` — 41 gramatikas lapas atšķirības, kopīgas visām valodām: `rindas` (spāņu teikums vai vārds → Meksikā; null = rindu nerāda), `zvaigznes` (spāņu daļa skaidrojumā starp zvaigznītēm, pa lapām), `iznemt`, `iznemt_bloku`, `parvietot`, `piezimes`, `ustedes_aiz`. Tabulās vosotros rindu izņem un „ellos / ellas” papildina ar ustedes `app/variants.js`. Skaidrojumu tulkojumi nemainās. Apzināti paliek: coche, autobús, conducir (paskaidrots 28. lapā), menos cuarto, por la mañana.
- `nozimes/<l>.json` — Meksikas slānis jaunajām 1 371 kartītēm (32 valodas); apraksts `nozimes-darbs/README.md`. `kartites.tsv`, `teksti/`, `akcenti/` ir vecajām kartītēm.
- `veids`: M — jāmaina (Meksikā nelieto, cita nozīme vai rupjš), P — ieteicams (saprot, bet saka citādi), R — cita rakstība, uzsvars vai dzimte.
- `drosiba`: A — avots norāda Meksiku vai Ameriku, vai ir no Meksikas; B — vārdnīcā sinonīms bez Meksikas atzīmes.
- Tulkojumi 32 valodās NEMAINĀS: nozīme ir tā pati, tos ņem no `lang/<l>/vardi.tsv` pēc `id`.
- Pārbaude: `python3 courses/es/tools/check_variant.py mx`. Palaist arī pēc katra labojuma kursa `es` laukā — tad pārbaude pasaka, kuri ieraksti jāpārskata.

## Noteikumi
1. Ne vairāk kā 2 vārdi ierakstā (R1), bez iekavām; pirmais ir tas, ko māca.
2. Jaunu vārdu liek tikai tad, kad tas atrasts avotā (vārdnīca → iestāde → laikraksts).
3. vosotros → ustedes + „ellos” forma.

## Lēmumi
- 8 vārdiem paliek Spānijas vārds, jo to Meksikā saprot un cits vārds avotos nav apstiprināts: a2:559 las pastas, a2:1720 el campo de deportes, b1:524 el filete ruso, b1:1160 la parcela, b1:1229 la residencia para mayores, b1:1463 el bidón, b1:1789 el rulo, b1:2081 el queroseno.
- Dublikāti: 69 Meksikas vārdi kursā ir vairākos ierakstos (el boleto — biļete un baravika, la comida, el piso, regresar u. c.). Ierakstus NEIZMET, lai abos variantos ir vienādi numuri un lietotāja progress saglabājas. Lietotnei: atbilžu variantos nerādīt divus ierakstus ar vienu un to pašu `mx`; rakstot pieņemt jebkuru no tiem.
- Kartītēs saliktā pagātne (he comprado) atstāta: Meksikā to saprot, bet par nesen notikušo biežāk saka compré.

## Vēl nav (arī Spānijas kursam)
- audio, varianta izvēle lietotnē.
