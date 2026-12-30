# Português (Brasil) spāņu kursam (kods `br`) — darba faili
Lietotāja uzdevums 2026-12-30. `br` ir pilnvērtīga dzimtā valoda blakus `pt` (Portugāle), kas paliek neskarta. Lietotnē ieliks, kad gatavi visi posmi; tikai darba versijā.
- `vardi.tsv` — 1. posms, 8891 vārds (gatavs). `kartites/<līmenis>.json` — 2. posms, visas 1371 kartīte (a1 197, a2 374, b1 523, b2 241, c1c2 36; gatavs): `{ids, es, br:[tulkojums, skaidrojums, piemēri, salīdzinājums, padoms, svarīgi], mx:{ceļš: teksts}}`; `mx` ceļi kā `data/k-<l>-mx.js`; `*zils*` `_violets_`. `NOTEIKUMI.md` — valodas noteikumi.
- Gaita: viens palīgs tulko, cits pārskata, gala lēmums Claude; pēc katra posma lietotāja „Jā”.
- Bez droša brazīliešu avota: chuva com neve (aguanieve), bala azedinha, ponta do pão (cuscurro), tomar a lição, fundo de seguro de saúde, nota vermelha.
- Pamanīts spāņu avotā (nav labots): b2:1575 „la corredera” RAE nav nozīmes „bulta, aizbīdnis”; b2:2421 Meksikas „asaltar” nav nozīmes „piestāt (kuģim)”; kartītes „el fin” piemērā latviskas pēdiņas „ ” spāņu tekstā; `mx_nozimes_buve`/`kartites_app.py` apstājas pie lb „la planta” un pt „empeñar” (json neatbilst tekstam).
- Pamanīts spāņu kartītēs (nav labots): Meksikas „la venta” (c565) latviešu avotā ir vārds „undefined” (m565.6.3.1); „congreso” (c694) apraksta tikai Spāniju; „ladrón” kā dakšas adapteris (c881) varbūt ir tikai Spānijā; „despejar” (c748) pēdējam brīdinājumam (desahuciar) nav Meksikas varianta.
- `teikumi.tsv` — 3. posms, 796 teikumi (`idx`, `es`, `teikums`; gatavs). Viens tulkojums Spānijai un Meksikai (73 teikumi Meksikā skan citādi). Skaidri rakstīts „usted” = o senhor.
- Teikums 683 „¿Te bañas todos los días?”: tulkots kā peldēties (kā latviski), bet Meksikā „bañarse” parasti ir mazgāties.
