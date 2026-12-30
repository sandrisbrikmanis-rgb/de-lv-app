# Spāņu darba versija (tikai sadaļa Kurss)
`node courses/es/app/build.js <mape>` uzbūvē lapu ar 6 pamatu lapām, 21 nodarbību un pogu „Gramatika” (41 lapa) 32 valodās, izmantojot lietotnes `style.css`. Lietotnes failus (`index.html`, `ui.js`, `www/`) nemaina. Izvēlnē ir poga „Spānija / Meksika”: `data/<l>.js` un `data/<l>-mx.js`. Meksikas variantu saliek `app/variants.js` no `variants/mx/lessons/<l>/` (nodarbības, pamatu lapas) un `variants/mx/gramatika.json` (41 gramatikas lapa).
Poga „Vārdi ar vairākām nozīmēm”: 1 371 skaidrojošā kartīte (Meksikā 1 312) pa līmeņiem un ar meklēšanu. Datus saliek `tools/kartites_app.py` (k-es, k-<l>, k-<l>-mx), uzraksti `app/kartites-ui.json`.

Nodarbību pirmā sadaļa (dialogi, teksts; 1. nodarbībā „Piemēri”) ir tikai spāniski, kā vācu kursā (lietotājs 2026-12-25): `build.js` tulkojumu neieliek, avota failos `lessons/<l>/` tas paliek pārbaudei.

# Pilnā darba versija (`app/pilna/`)
`node courses/es/app/pilna/build.js <mape>` uzbūvē visu spāņu kursu ar tās pašas lietotnes kodu: `index.html`, `ui.js`, `style.css` u. c. ņem no lietotnes un būvējot aizstāj tikai to, kas vāciski (artikuli, darbības vārdu formas, skaņa). Lietotnes failus nemaina.
- `ui-es.js` — funkcijas, kas spāņu kursā citādas; `es-dati.js` — vārdu, teikumu, darbības vārdu un skaņas ielāde; `ui-vardi.js` — „vācu” → „spāņu” saskarnes tekstos 31 valodā; `ui-de.json` — saskarne vāciski.
- `dati.py` — dati no `lang/`, `variants/mx/`, `verbs/`; skaņu no `audio/mp3/` saliek ap 1 MB gabalos ar rādītāju. Vajag zaru `spanu-audio`.
- Izvēle „Spānija / Meksika” sākuma ekrānā maina tekstu un balsi (Triana / Dalia).
- Atšķirības no vācu kursa: darbības vārdiem 7 formas (nevis 5); rakstot der jebkurš no variantiem „a • b”; ja vārdam ir vairākas skaidrojošās kartītes, tās rāda pēc kārtas; „Avoti un licences” paslēpts, jo tur ir vācu kursa avoti.
- **Izmērs:** artefakta robeža ir 256 MB (268 435 456 baiti), pašlaik brīvi ap 1,6 MB. Tāpēc dati ir saspiesti (`es-ielade.js`) un skaņai beigās atstāts 0,1 s klusuma: `griezt.py` ar 0.1 → mape, tad `ES_MP3=<mape> node courses/es/app/pilna/build.js <izvade>`. Skaņas kvalitāte tā pati (48 kbit/s); 32 kbit/s nogriež „s” un „th” skaņas, tāpēc nelietot.
- **33. valoda:** „Português (Brasil)” (`br`) nāk no `courses/es/br/` ar `pilna/br.js`; pārējās 32 no `lang/`, `cards/`, `lessons/`.
