# Spāņu atbilsmes — Claude lēmumi un avoti

Lietotājs spāņu valodu nezina (2026-12-07) → spāņu jautājumus izlemj Claude pēc avotiem: RAE DLE/DPD/NGLE, Fundéu, PONS „Das große Schulwörterbuch Spanisch” (tikai salīdzināšanai, dati netiek kopēti), Wiktionary.

## 2026-12-07 — pēc salīdzinājuma ar PONS (es-01…06)
- Dzimte: 1 145 sakrīt, 42 „nesakrīt” — visas pārbaudītas, kļūdu nav (PONS „-o, -a” pāri = m/f; capital m (nauda), mañana f (rīts), frente m (militārā fronte), asma f (DLE „asma f.”, ar el), internet/casete abu dzimšu (DLE „amb.”), policía mf (persona)).
- Labots (Codex bija novirzījies no PONS un LV nozīmes):
  - a2:934 Menü (ēdienkarte): carta → **menú** (PONS; carta jau = Brief).
  - a2:735 Jogging: carrera suave → **footing** (PONS, Spānijas lietojums).
  - a2:813 Kleingeld: monedas sueltas → **calderilla** (PONS, DLE).
  - a2:1116 Quark (LV biezpiens): queso quark → **requesón** (PONS ≈ requesón; LV nozīme).
  - b1:417 Beutel: bolsita → **bolsa** (PONS; pamazināmā forma nav pamatota).
- es-04/05/06: noņemta Codex atzīme „@E” 9 daudzskaitļos; Feierabend → los fines de la jornada laboral, R3-EXPR.

## 2026-12-07 — es-07…12 (PR #1340)
- check_es 0 kļūdu; PONS: dzimte 1 235 sakrīt, 30 „nesakrīt” — visas pamatotas (-o/-a pāri; lila f (augs, DLE), col f, el personal (darbinieki), lente f, intérprete/agente/jinete mf).
- R3-EXPR 538 — Codex tā atzīmē saliktos vārdus, kam spāņu atbilsme ir vārdkopa (plato de carne, filtro de aire) — pareizi, tikai atzīme.
- Labots: b1:2341 Rückfahrkarte R3-SKIP → **billete de ida y vuelta** (parasts nosaukums; RULES > 4 vārdi precizēts); b1:1910 Morgenrot arrebol matutino → **aurora** (PONS, DLE).
- Regresijas pret PONS (80, bez R2) izskatītas — pārējās pieņemamas (filete ruso = Bulette, matrona, jáquer — Fundéu/DLE pielāgojums); iespējamās sakritības (Panzerschrank armario blindado, Gegenteil opuesto) — kopējā dublikātu solī.

## 2026-12-07 — es-13…17 (PR #1341)
- check_es 0 kļūdu, BET salīdzinājums ar PONS + galotņu pārbaude atrada **kļūdas, ko Codex neredzēja**: mainot uz sinonīmu, atstāts iepriekšējā vārda artikuls/dzimte/daudzskaitlis. Izlabots (DLE dzimte):
  - Einkommen la renta (bija el, los rentas); Gestrüpp la maleza; Tempo la velocidad; Aufklärung el esclarecimiento; Dünkel el engreimiento; Umbruch la transformación política; Kostenanschlag la estimación de costes; Abenteuerlust el afán de aventura; Äußerung el enunciado • la expresión; Bügel el asa (f) • la percha; Schwachsinn el disparate.
  - c1:421 Machtergreifung bija „socio comercial” (no blakus rindas Handelspartner) → **toma del poder**, R2-DUP ar Machtübernahme.
- Pareizi (nelabot): la testigo (Zeugin), la miembro (DPD: miembro — kopdzimtes), Strandkorb R3-SKIP (nav spāņu nosaukuma).
- check_es papildināts: brīdinājums, ja dzimte neatbilst galotnei; RULES: pēc sinonīma maiņas artikulu/dzimti/daudzskaitli noteikt no jauna.
