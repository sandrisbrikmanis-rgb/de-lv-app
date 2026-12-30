# Angļu darba versija (`app/pilna/`)
`APP_LANG=<repo mape ar jaunākajiem languages/*/ui.js, tagad spanu-valoda> node courses/en/app/pilna/build.js <mape>` uzbūvē visu angļu kursu ar lietotnes kodu; lietotnes failus nemaina. Pārbaude pārlūkā: `python3 -m http.server` mapē, tad `parbaude.py <adrese> [valodas]` (vārds „null” vācu, skandināvu, ungāru, igauņu un luksemburgiešu kartītēs nozīmē nulli, tā nav kļūda).
- `ui-en.js` funkcijas, kas atšķiras no vācu kursa; `en-dati.js`, `en-ielade.js` ielāde; `dati.py` vārdi, teikumi, darbības vārdi, kartītes; `kurss-build.js`, `kurss.js` sadaļa Kurss; `ui-teksti.py` → `ui-teksti.json` nosaukumi 32 valodās; `ui-de.json`, `kurss-de.json` vācu saskarne.
- Izvēle „Lielbritānija / ASV” maina visu angļu tekstu. ASV artikuli un daudzskaitļi: `variants/us/vardi-formas.tsv` (`tools/build_us_formas.py`).
- Darbības vārdiem 7 formas; formas, kuru nav (know, must …), nerāda. Rakstot der jebkurš variants no „a • b”, un „went” der tikpat labi kā „he went”.
- **Skaņas vēl nav** (lietotājs 2026-12-29). Kad būs: `EnAudio` failā `en-dati.js` un audio gabali `dati.py` tāpat kā `courses/es/app/pilna`.
- „Avoti un licences” paslēpts: tur ir vācu kursa avoti.
- **Português (Brasil)** (`br`) ir 33. valoda: avoti `courses/en/br/`, ieliek `br.js`.
