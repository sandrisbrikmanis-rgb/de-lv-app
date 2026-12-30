# Português (Brasil) angļu kursam (kods `br`)
Lietotāja uzdevums 2026-12-30: brazīliešu portugāļu valoda kā pilnvērtīga dzimtā valoda blakus esošajai `pt` (Portugāle), kas paliek neskarta. Pagaidām tikai darba versijā.
- `vardi.tsv`, `teikumi.tsv`, `verbi.json`: tulkojumi ar angļu pusi blakus (GB). `kartites-gb.json`, `kartites-us.json`: `[ids, angļu vārds, [tulkojums, skaidrojums, piemēri, salīdzinājums, padoms, svarīgi]]`, `*zils*` `_violets_`. `kurss-gb.json`, `kurss-us.json`: lapas, 21 nodarbība, 22 gramatikas lapas. `ui.js`: saskarne. `NOTEIKUMI.md`: valodas noteikumi.
- Lietotnē ieliek `courses/en/app/pilna/br.js` (izsauc `build.js`). Ja angļu vārds, teikums vai kartīte mainās, būve apstājas ar „br: …”, un attiecīgais tulkojums jālabo šeit. GB un USA failos labojums jāieraksta abos.
- `br` nav mapē `lang/`, jo `dati.py` un pārbaudes rīki tur gaida tieši 32 valodas ar pilnu avotu komplektu.
- Pirms `build.js` tīrā kopijā: `python3 tools/build_us_cards.py paraugs k-01 … k-27 papildus` (no `courses/en`).
- Bez droša avota (vēlams parādīt brazīlietim): sacrificar, cúpula, conta-poupança, ovos pochê, scarpin, casas geminadas (em fila), guia; „Proibido o tráfego de passagem!”, „têm o teor do metal gravado”, Koblenz/Coblença, „Encontrar eco”, put down = largar.
