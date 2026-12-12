# AI skolotājs (izmēģinājums, 1.–3. posms)

Vācu valodas sarunu skolotājs latviešu skolēnam. Lietotnē (`ui.js`, `premium.js` u.c.) šajā posmā NEKAS nav mainīts.

| Fails | Kas tas ir |
|---|---|
| `ai-tutor-core.js` | Kodols: sistēmas instrukcija, 4 situācijas (iepazīšanās A1–A2, veikals A1–A2, ceļa jautāšana A2–B1, pie ārsta A2–B1), vārdu saraksti no `data/a1.js`, `a2.js`, `b1.js`, ziņu veidošana, JSON parsēšana/validācija, pārjautāšana. Tas pats fails vēlāk ies lietotnē (5. posms). |
| `ai-tutor-tests.js` | 3. posma testi: 40 teikumi ar zināmu kļūdu + 20 pareizi (arī stila varianti, ko nedrīkst labot), vērtēšana TP/FN/TN/FP. |
| `page/izmeginajums.src.html` | Izmēģinājuma lapas avots (claude.ai artefakts: `sample`, `dictation`, `tts`, `db`). |
| `build-page.js` | `node ai-tutor/build-page.js` → `izmeginajums.html` (viens fails: lapa + kodols + testi). |

Lapa: https://claude.ai/artifact/U6UfRxG9j2x2eJRrBfULsK

## Atbildes formāts (JSON)
```json
{"atbilde": "…vāciski…", "tulkojums": "…latviski…",
 "labojumi": [{"tavs": "eine Bruder", "pareizi": "einen Bruder", "skaidrojums": "…latviski…", "veids": "dzimte"}],
 "jauni_vardi": [{"de": "die Quittung", "lv": "kvīts"}],
 "piezime": "", "merkis_sasniegts": false}
```
`veids`: locījums / dzimte / vārdu secība / darbības vārda forma / vārda izvēle / pareizrakstība / cits.
Papildus plānam: `tulkojums` (A1 skolēnam), `piezime` (jautājumi latviski, novirzīšanās no tēmas), `merkis_sasniegts`.

## Noteikumi
- Vispirms atbild lomā, labojumi atsevišķi; maks. 3 labojumi; **ja šaubās — nelabo** (stila varianti, brīva apstākļu secība, „zu dem/zum”).
- Balss režīmā (diktēts teksts) nelabo rakstību, lielos burtus, pieturzīmes.
- Validācija izmet labojumus, kur `tavs = pareizi`, nezināmu veidu pārvērš par „cits”, atzīmē, ja `tavs` nav skolēna tekstā; ja JSON nederīgs — vienreiz pārjautā.

## Ierobežojumi izmēģinājumā
- Tokenu skaits ir **aptuvens** (rakstzīmes ÷ 3,5) — artefakta `sample` neatdod precīzu skaitu. Precīzus skaitļus dos API 4. posmā.
- Diktēšanas valodu nevar iestatīt; jāpārbauda, vai vācu runu atpazīst labi.
- Daži pamatvārdi nav A1–B1 kartītēs (wohnen, der Name, die Woche, der Zahn, das Rezept, zeigen, der Supermarkt…) — situācijās pievienoti ar atzīmi `papildu`. Ieteicams papildināt kartītes.
