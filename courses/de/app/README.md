# Vācu darba versija (`app/pilna/`)
`APP_LANG=<spanu-valoda kopija> APP_BASE=<main kopija> node courses/de/app/pilna/build.js <mape>` uzbūvē vācu kursu ar lietotnes kodu un šī zara datiem un skaņu; lietotnes failus nemaina. No kopijām vajag tikai mapi `languages/`.
- `vacu-dati.js`: saspiesto datu un skaņas ielāde (viens fails valodai, skaņa ap 1 MB gabalos). `build.js` aizstāj tikai ielādi, pārējais ir tāds pats kā lietotnē.
- Saskarnes teksti: jaunākie no abiem zariem (`spanu-valoda` un šis), salīdzinot ar `main`.
- `main` jauninājumi, kas te nav: Android atpakaļ poga, iOS malu atkāpes, pogas „Novērtēt / Ieteikt / Privātuma politika”.
- Izmērs 224 MB no 256 MB. Lapa: https://claude.ai/artifact/1rptDm3FZDfbveDKTVZUuT (2026-12-31). Sūtot failus, vienā reizē līdz 64 MB.
- `Joghurt / Jogurt` un `drin / drinnen` kartītē skaņas pogas nav: tāpat ir lietotnē.
- **33. valoda:** Português (Brasil) (`br`) nāk no `courses/de/br/` ar `pilna/br.js` (ieslēgta 2026-12-31); pārējās 32 no `data/`. Ja vācu teksts mainās un tulkojums vairs nesakrīt, būve apstājas un nosauc vietu.
