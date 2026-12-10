# Spāņu kurss — 4. posms LB (luksemburgiešu kā izejas valoda) — PABEIGTS 2026-12-10 (lietotājs 18:43: „Piekritu”)

- Lietotājs 2026-12-10 18:14: „Sāc 4. posmu nākamajai valodai — LB”. LB = 32. (pēdējā) izejas valoda.
- Avoti: PONS ES–DE (X - Orbiglot), Hunspell lb_LU (spellchecker.lu, caur wooorm/dictionaries — LibreOffice repo lb_LU nav), LOD.lu (Lëtzebuergeschen Online Dictionnaire, API lod.lu/api/lb/search?query=…&lang=lb|de|en, /api/lb/entry/<ID> — nozīmes un konjugācijas tabulas).
- Konvencija (pēc data/lb): standarta luksemburgiešu (2019. g. ortogrāfija, LOD), lietvārdi ar lielo burtu bez artikula, darb. v. nenoteiksmē; n-likums (Eifeler Regel); „zeréck” (nevis „zréck”); „ • ”, parasti 2 alternatīvas (3 tikai a1:129); neitrāli vārdi (Persoun mat enger Behënnerung, blann Persoun, schwaarz Persoun).
- Glosas labojumi.tsv: 367 (LAB 367, DE 8 524). Darba fails 3 838 vārdi (visu 31 pabeigto valodu labojumu id + R3-EXPR/R2-SYN), pārskatīti pa vienai (18 daļas). Iemesli: pievienota nozīme 129, precizēts 127, R1 60, formāts 22, nozīme izņemta 10, viltus draugs 10, neitrāli 7, LV lēmums 2. 2. kārta: 3 alternatīvu glosu ārpus darba faila nav; 4 „zréck…” → „zeréck…”.
- Teikumi teikumi-labojumi.tsv: 55 (39 precizēti pēc spāņu teikuma, 16 — spāņu teikumam divi varianti).
- Darbības vārdi verbi.tsv → verbi.json (210, 0 kļūdu). Ģenerators tools/gen_verbs_lb.py + verbs/spec-lb.tsv (formas no LOD konjugācijas tabulām).
