# Angļu darba versija (`app/pilna/`)
`APP_LANG=<repo mape ar jaunākajiem languages/*/ui.js, tagad spanu-valoda> node courses/en/app/pilna/build.js <mape>` uzbūvē visu angļu kursu ar lietotnes kodu; lietotnes failus nemaina. Pārbaude pārlūkā: `python3 -m http.server` mapē, tad `parbaude.py <adrese> [valodas]` (vārds „null” vācu, skandināvu, ungāru, igauņu un luksemburgiešu kartītēs nozīmē nulli, tā nav kļūda).
- `ui-en.js` funkcijas, kas atšķiras no vācu kursa; `en-dati.js`, `en-ielade.js` ielāde; `dati.py` vārdi, teikumi, darbības vārdi, kartītes; `kurss-build.js`, `kurss.js` sadaļa Kurss; `ui-teksti.py` → `ui-teksti.json` nosaukumi 32 valodās; `ui-de.json`, `kurss-de.json` vācu saskarne.
- Izvēle „Lielbritānija / ASV” maina visu angļu tekstu. ASV artikuli un daudzskaitļi: `variants/us/vardi-formas.tsv` (`tools/build_us_formas.py`).
- Darbības vārdiem 7 formas; formas, kuru nav (know, must …), nerāda. Rakstot der jebkurš variants no „a • b”, un „went” der tikpat labi kā „he went”.
- **Skaņa** (2027-01-01): `../audio/`, sk. turienes README. `dati.py` saliek ap 2 MB gabalos `audio/<v>-NNN.mp3`, atskaņo `EnAudio` failā `en-dati.js`. Skaņa ir vārdiem, daudzskaitļiem un teikumiem; Kursā un darbības vārdos nav (kā spāņu kursā).
- „Avoti un licences” paslēpts: tur ir vācu kursa avoti.
- **Português (Brasil)** (`br`) ir 33. valoda: avoti `courses/en/br/`, ieliek `br.js`.
- Pirms būves vajag `python3 tools/build_us_cards.py paraugs k-01 … k-27 papildus` (kartīšu starpfaili `variants/us/cards/build/{gb,us}/`; vajag hunspell en_GB un en_US mapē /home/claude/w/hs).
