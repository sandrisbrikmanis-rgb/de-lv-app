# Papildinājums: jaunie vārdi līdz 10 000 (OWNER-PREP)

**Zars:** `papildinajums-vardi` (no `main` f4e6f5d). `main` netiek mainīts līdz publicēšanai veikalos.
**Statuss:** OWNER-PREP — production dati (`data/*.js`) **NAV mainīti**.
**OWNER uzdevums (2026-12-05):** „Turpini ar trūkstošo vārdu pievienošanu, lai kopā sanāk 10 000 vārdu. Izveido darba zaru.” (MASTER §2.2 — atsevišķs OWNER uzdevums vārdu pievienošanai.)

## Tvērums
- Lietotnē tagad: 8 598 A1–C2 ieraksti → jāpievieno **1 402**.
- Atlases secība:
  1. **642** Goethe-Zertifikat A1/A2/B1 sarakstu vārdi, kuriem lietotnē nav kartītes (formas, reģionālie A/CH varianti, sieviešu formas un izvilkuma kļūdas izslēgti; vārdu formas reducētas uz pamatformu; ja pamatforma jau ir lietotnē — izslēgts).
  2. **760** biežākie vārdi no FrequencyWords (OpenSubtitles 2018, CC BY-SA 4.0), kuru lietotnē nav; izslēgti īpašvārdi, rupjības, aizvainojoši vārdi, vecā rakstība, divdabji un kļūdainas lemmas.
- Līmenis: Goethe vārdiem — zemākais Goethe saraksts (A1/A2/B1); pārējiem — B2 (biežuma rangs ≤ 7000).

## Pārbaudes
- **DE (§7.160):** Duden (duden.de/rechtschreibung) — vārdšķira, artikuls, daudzskaitlis; homonīmiem izvēlēts mācību nozīmei atbilstošais šķirklis. Salīdzināts ar Goethe sarakstu artikulu/daudzskaitli. Verdikti: CONSISTENT, AMBIGUOUS, NOT_IN_SOURCE, MISSING_PLURAL_IN_DATA, SOURCES_DISAGREE.
  Tīkls: tikai duden.de un goethe.de, ≤ 1 pieprasījums/s, kešs ārpus repozitorija. Repozitorijā glabā tikai formu, URL un datumu (nevis Duden tekstu).
- **LV (§7.158):** tulkojums ir **melnraksts (AI)** — nav pierādījums. Pārbaudīts, vai LV vārds ir Tēzaurā (tezaurs.lv, Language Authority Registry Nr. 11). Galīgais LV tulkojums = OWNER lēmums.

## Faili
- `owner-prep-jaunie-vardi.json` — 1 402 ieraksti: `de`, `art`, `pl`, `wortart`, `level`, `src`, `duden` (URL), `de_verdikts`, `lv` (melnraksts), `tezaurs`.
- `avotu-registrs.md` — izmantotie avoti (§7.158 p.5).

## Nākamie soļi (pēc OWNER lēmumiem)
1. OWNER lēmumu fails (`owner-lemumi-jaunie-vardi.json`) → COPY-ONLY pievienošana LV master `data/{a1,a2,b1,b2}.js` (masīvu beigās).
2. Tulkojumi pārējām 31 valodai pa vienai (§7.158 p.7), katrai ar avotu pārbaudi un OWNER apstiprinājumu; tie paši ieraksti tajā pašā secībā `data/{lang}/*.js`.
3. Audio (edge-tts, `de-DE-KatjaNeural`, `scripts/generate-missing-level-audio.js`) un `audio-index.js` atjaunošana.
4. Avotu norādes ekrāns (FrequencyWords, Wiktionary — CC BY-SA 4.0) tajā pašā atjauninājumā.
5. `www/` sinhronizācija, regresija, closure; merge uz `main` tikai pēc publicēšanas veikalos.

## 2026-12-05 — 1. solis izpildīts: LV master
- OWNER lēmumi: `owner-lemumi-jaunie-vardi.json` (1402 × APSTIPRINĀT) + OWNER precizējums čatā: 11 vārdiem vārdnīcas AVOTS-DE-LV-2008 variants (Auskunft→uzziņa, Ahnung→nojauta, auspacken→izsaiņot, Anspruch→prasība, auseinander→šķirti, ausfallen→nenotikt, Wirtschaft→saimniecība, Wut→niknums, wütend→nikns, wozu→kam, wund→ievainots).
- Pievienots data/a1.js +79, a2.js +126, b1.js +437, b2.js +760 (tikai masīvu beigās; esošie ieraksti nemainīti). Kopā 10 000 vārdu.
- Divdzimtes lietvārdiem — pirmā Duden dzimte; substantivētajiem īp. v. — der. Duden „[s]” daudzskaitļi normalizēti (skripti/apply_lv.py).
- Pārbaude: check-js-parse OK; smoke-test-ui --lang=lv: 10 984 kartītes, tās pašas 4 iepriekšējās routing piezīmes kā main (Kiste, Kino, verlaufen), jaunu kļūdu nav.
- Vēl jādara: pārējās 31 valoda (pa vienai, ar avotu pārbaudi un OWNER apstiprinājumu), audio (edge-tts Katja) + audio-index.js, www/ sinhronizācija, atribūcijas ekrāns. Merge uz main tikai pēc publicēšanas veikalos.


## IS tulkojumi (2026-12-05)
- 1402 IS tulkojumi pievienoti data/is/{a1,a2,b1,b2}.js beigās (a1 702→781, a2 1638→1764, b1 3359→3796, b2 2114→2874); esošie ieraksti nemainīti.
- OWNER lēmumi: owner-lemumi-is-jaunie-vardi.json (1402 APSTIPRINĀT). Avoti: VASAORDABOK-DE-IS (DE→IS 629, IS→DE 77), tīmeklis 2 (Landsbankinn: veltureikningur; EU-OSHA tēzaurs: starfsmannaráð), AI melnraksts 694 (OWNER apstiprināts). Visas formas pārbaudītas BÍN.
- Skripts: skripti/apply_is.py. Pārbaude: visi 4 faili parsējas; smoke-test-ui --lang=is — tās pašas 4 vecās routing piezīmes kā main.

## LV pārbaude tezaurs.lv (2026-12-06)
Visi 1402 jaunie LV vārdi pārbaudīti tezaurs.lv (esamība, forma, stila atzīmes). OWNER lēmums: labot 4 —
Prost „prieka!” → „priekā!”, Nudel „nūdele” → „nūdeles”, davonkommen → „izsprukt • tikt cauri sveikā”,
durchgeknallt → „sajucis • prātā sajucis” (abi varianti, OWNER 2026-12-06); pārējie ieteikumi (meistarot, blenzt, ķiķināt, paļaušanās,
burvestība, ielaušanās, murgs, muiža, apartaments, blogs) — atstāt kā ir. Nozīme nemainās — valodu tulkojumi netiek ietekmēti.

## OWNER lēmumi 2026-12-06 (vācu fakti, LV nozīmes) + 30 valodas
- Trīs AI pārbaude (ChatGPT, Claude, Grok) visām 30 valodām; kļūdas, ko apstiprināja ≥2 AI vai pārbaudāms avots, izlabotas; OWNER izlēma vācu faktus un LV nozīmes, pārbaudot vārdnīcās un Duden.
- Skripts skripti/apply_labojumi_1206.py (LV master + data/is, tikai jaunie ieraksti):
  Finnin → somiete; Auszubildender → der Auszubildende; artikuli: die Daten, die Medien, die Ostsee, die Schweiz, die Ukraine,
  die Reform (die Reformen), der Tierpark (die Tierparks), das Wunder (die Wunder); Prost → prost (izsauksmes vārds, bez artikula);
  dran → „pie tā; kārtā”; zurecht → zu Recht „pamatoti”; wiederhaben → „atkal dabūt”; infrage → infrage stellen „apšaubīt” (IS draga í efa);
  ausfindig → ausfindig machen „sameklēt”; vorsprechen → „iet uz noklausīšanos”.
- 5 dublikāti izņemti (pēc labojuma sakrita ar lietotnē jau esošiem vārdiem ar to pašu nozīmi; OWNER: izlaist):
  West (= der Westen A2), obdachlos (= der Obdachlose B1), Angestellter (= der Angestellte A2), Abgeordneter (= der Abgeordnete C1), Ketschup (= der Ketchup A2).
  Jaunie vārdi tagad 1397; A1–C2 kopā 9 995.
- Skripts skripti/apply_valodas.py: 1397 tulkojumi katrā no 30 valodām (data/{lang}/{a1,a2,b1,b2}.js beigās, LV master secībā).
  OWNER lēmumi: valodas/owner-lemumi-{lang}-jaunie-vardi.json — visās 30 valodās visi APSTIPRINĀT bez labojumiem.
- Pārbaude: check-js-parse OK; test-embedded-language-registry pass; smoke-test-ui visām 31 valodām + LV: 10 979 kartītes,
  tikai tās pašas 4 vecās routing piezīmes kā main (Kiste, Kino, sich verlaufen, verlaufen).
