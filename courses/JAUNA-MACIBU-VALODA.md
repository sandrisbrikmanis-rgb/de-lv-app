# Jaunas mācību valodas pievienošana — darba process (veidne pēc spāņu valodas; saglabāts 2026-12-10)

Lietotājs 2026-12-10: „Ar nākamo valodu es biju domājis, piemēram, franču valodu, kad liksi klāt, tāpat kā pašreiz spāņu valodu.”
Šis fails = **kā pievienot jaunu MĀCĪBU valodu** (piem. franču, itāļu, islandiešu) tieši tāpat, kā tika darīts ar spāņu valodu (no 2026-12-07).
Spāņu paraugs: zars `spanu-valoda`, mape `courses/es/` (RULES-es.md, LEMUMI.md, cards/RULES-kartites.md, UZDEVUMS352–358.md, tools/).
Projekta faili: claude/spanu-valoda-plans.md (lēmumi), claude/spanu-valoda-stavoklis.md (gaita), claude/spanu-valoda-4-posms-process.md (4. posms), claude/tulkojumu-parbaudes-seciba.md (avotu secība), claude/vairakas-macibu-valodas-plans.md (dzinējs + valodas paka).

Turpmāk `<L>` = jaunās mācību valodas kods (piem. `fr`), `courses/<L>/` = tās darba mape.

## 0. Lēmumi pirms darba (saskaņot ar lietotāju; spāņu valodai 2026-12-07 bija šādi)
- Valodas **norma/variants** (ES: Spānijas spāņu, RAE/ASALE; FR būtu: Francijas franču — Académie/Larousse/Robert; ortogrāfija izlemt). Tā pati norma, kas vācu kursa `data/<L>/sentences.js`.
- **Vārdus no jauna NEVEIDO:** kurss = <L> atbilsmes tiem pašiem **9 995 vācu vārdiem** ar tiem pašiem līmeņiem A1–C2.
- **Izejas valodas (32):** 31 esošā (bez <L>) + **vācu (DE)**. DE glosa = vācu vārds ar artikulu; pārējās ņem no vācu ieraksta, pārbauda tikai atšķirīgās nozīmes (4. posms).
- **Lietotājs mācību valodu var nezināt** → visus <L> valodas lēmumus Claude pieņem pats pēc autoritatīviem avotiem un pieraksta `courses/<L>/LEMUMI.md`; lietotājam — tikai **latviešu teksti** (kartītes, nodarbības) un vispārīgi lēmumi.
- **Atsevišķs zars** `<valoda>-valoda` (no tā paša zara kā `spanu-valoda`); dati `courses/<L>/`, ko lietotne neielādē. `main` netiek aiztikts. **Lietotnes kods nemainās līdz publicēšanai.**
- Viens Premium abonements visām valodām. **Audio — pašās beigās**, kad 4. posms pabeigts visās 32 valodās.
- Projektā: `claude/<valoda>-valoda-plans.md`, `claude/<valoda>-valoda-stavoklis.md` (kā spāņu) — ja projektā ir vieta.

## Sagatavošana
- Repo: `git clone --depth 1 --branch spanu-valoda https://github.com/sandrisbrikmanis-rgb/de-lv-app`; jaunais zars; **nokopēt `courses/es/` struktūru un rīkus uz `courses/<L>/`** un pielāgot (valodas kods, norma, Hunspell vārdnīca, kolonnu nosaukumi es → <L>).
- Hunspell <L> no LibreOffice dictionaries (`fr_FR`, `it_IT` …) + spylls. Konjugācija: verbecc (fr, it, pt, ro, es, ca); citām — ar roku + normatīvā vārdnīca.
- Divvalodu vārdnīca salīdzināšanai: ja lietotājam ir digitalizēta (kā PONS ES–DE `Desktop/X - Orbiglot/vardnica-es-de.html`) — tikai pārbaudei, nekad repo/lietotnē; ja nav — normatīvās vārdnīcas tīmeklī + Wiktionary.
- Pārbaudīt, kuras normatīvās vārdnīcas var lasīt no čaulas (curl) — piem. Priberam (PT), dexonline (RO); citādi WebSearch/WebFetch.

## 1. posms — <L> atbilsmes 9 995 vācu vārdiem
1. `tools/load.js` + `tools/make_batches.py` → `work/in/<L>-NN.tsv` (22 partijas ~450–480; kolonnas id, de, art, plural, level, lv, en, <L>_old (esošā glosa vācu kursā), grp — vienāda <L>_old glosa = R2 grupa).
2. `RULES-<L>.md` (pēc RULES-es.md parauga): norma un leksika; nozīmi nosaka **LV glosa**, ≤ 2 nozīmes; mācību vārda forma (lietvārds bez artikula + artikuls/dzimte/daudzskaitlis kolonnās, darb. v. nenoteiksme, īp. v. pamatforma, vārdkopas); **R1** viens vācu → ≤ 2 <L> vārdi „a • b”; **R2** vairāki vācu → viens <L>: vispirms precīzāks sinonīms (R2-SYN), citādi R2-DUP (paliek zemākais līmenis); **R3** nav viena vārda: R3-EXPR vārdkopa / R3-SKIP tīri vācu kultūras vārds; skaidrojošo kartīšu kandidāti (PAIR, FALSE, GENDER, FORM, ACCENT, USAGE — pielāgot valodai); izvades formāts `work/out/<L>-NN.tsv` (id, de, <L>, <L>_article, <L>_gender, <L>_plural, pos, rule, card, note).
   Spāņu pieredzes precizējumi (iekļaut uzreiz): R2-SYN tikai rindai, kur vārds atšķiras; note tukšs, ja nekā jauna; vārdkopas daudzskaitlis — tikai galvenais lietvārds; nekādas atzīmes šūnās; vārdkopa > 4 vārdiem — tikai parasts nosaukums; **mainot sinonīmu, artikulu/dzimti/daudzskaitli noteikt no jauna**; pamazināmās formas — tikai ja oriģināls pamazināms.
3. Izpilde: spāņu valodai — Codex (ChatGPT Work) uzdevumi `UZDEVUMS3NN.md` pa 1–6 partijām, PR uz zaru; Claude pārbauda (nekad neuzticas atskaitei: `gh api`, `git fetch origin pull/N/head`, skripti, izlase), apvieno. Var darīt arī Claude pats (kā 2.–4. posmā) — izlemt ar lietotāju.
4. Pārbaude katrai partijai: `tools/check_<L>.py` (formāts, artikuls/dzimte/daudzskaitlis, dzimte pret galotni, Hunspell, dublikāti) + salīdzinājums ar divvalodu vārdnīcu (dzimte, tulkojums; claude/compare_pons.py paraugs) → labojumi + `LEMUMI.md`.
5. Dublikāti starp partijām (UZDEVUMS357 paraugs): R2 grupas → precīzāki sinonīmi vai R2-DUP; `tools/apply_dup.py`; garās vārdkopas saīsināt.
6. **Skaidrojošo kartīšu atlase** `work/kartites-atlase.tsv`: (a) visi vārdi, kam vācu kursā ir kartīte (`source`=DE), (b) <L> slazdi no `card` koda, (c) kategorijas pēc lietotāja lēmuma: neregulārie darb. v. A1–B1 (IRREG, verbecc), darb. v. ar prievārdu, atgriezeniskie, valodai specifiskās (ES: SERESTAR, SUBJ, PORPARA; FR piem.: être/avoir palīgverbs, subjonctif, partitīvs, y/en). Spāņu valodai kopā 1 300.
   Rezultāts ES: 8 891 vārds (9 995 − R3-SKIP − R2-DUP).

## 2. posms — darbības vārdu tabulas un teikumi
- ~210 darb. v. (biežākie + visi neregulārie no kartīšu saraksta): `verbs/saraksts.tsv` → `tools/gen_verbs.py` (verbecc) + `verbs/labojumi.tsv` (ar roku) → `verbs/verbs-<L>.json`; `tools/check_verbs.py`. 6 laiki, izvēlēti valodai (ES: presente, indefinido, imperfecto, futuro, subjuntivo presente, participio; FR ieteikums: présent, passé composé, imparfait, futur simple, subjonctif présent, participe passé — saskaņot ar lietotāju). Forma: „yo … · él …”, pārējie laiki 3. personā; bezpersonas (lietus, sniegs), palīgverbs atsevišķi.
- Teikumi: 796 kursa teikumi `sentences/sentences-<L>.tsv` (idx, <L>, de) — <L> teksts no `data/<L>/sentences.js` (jau pārbaudīts kā izejas valoda), normas pārbaude; `tools/build_sentences.js`.

## 3. posms — skaidrojošās kartītes, gramatikas kartītes, nodarbības (LV teksts)
- Noteikumi `cards/RULES-kartites.md` (spāņu paraugs): formāts kā vācu standardStudy — 3 skaidrojuma punkti (1. „Galvenā doma: …”), 5 piemēri <L>–LV, 3 salīdzinājumi, 2 padomi, 2 „Svarīgi”, `forms`, `check`.
- **Kartītes raksta Claude pats**, partijās pa 50 (`cards/darbs/k-NN.json` → `cards/lv/k-NN.json`, daļās pa ~10, apvieno); `tools/check_cards.py` (struktūra, Hunspell <L> piemēriem, forms tekstā, nav vācu/angļu vārdu LV tekstā) → 0 piezīmju; commit; pārbaudes lapa `tools/review_page.py` (5 nejaušas + visas ar `check`) → lietotājs pārbauda LV tekstu (~10 %); neveiklu LV Claude labo pats.
- Vārdi vairākās kartītēs — sadalīt saturu un piemērus, lai neatkārtojas (pirms rakstīšanas grep jau gatavās kartītes).
- `sectionAccents` (zils = <L> vārds/formas, violets = LV atbilsme) — ģenerē skripts pirms ievietošanas lietotnē; paraugu parādīt lietotājam.
- Gramatikas kartītes (kā vācu Kurss: artikuli, vietniekvārdi, izruna, līdzskaņi, darb. v. pamati, teikuma uzbūve — pielāgot valodai) un ~21 nodarbība — tēmas saskaņot ar lietotāju. (Spāņu valodai vēl nav izdarīts — papildināt šo failu, kad būs.)
- Kartīšu/nodarbību tulkojumi citās valodās — no LV ar esošo procesu.

## 4. posms — katra izejas valoda pa vienai (32)
- Sīki: projektā claude/spanu-valoda-4-posms-process.md; rīki `courses/es/tools` (work_file, show_work, apply_fixes, scan_format, spell, review_glosses, review_verbs_sentences, gen_verbs_verbecc, build_lang, build_verbs_lang, dump_glosses) — pielāgot <L>.
- Secība: LV, EN, tad pārējās (lietotājs nosauc). Katrai: glosas (pēc visu iepriekšējo valodu labojumiem + R3-EXPR/R2-SYN pa vienai), formāts, teikumi, darb. v. formu tulkojumi → 2 pārbaudes lapas → lietotāja „Piekrītu” → pieraksts. Viena izejas valoda = viena saruna.
- DE kā izejas valoda: glosa = vācu vārds ar artikulu; teikumi = vācu oriģināls.

## 5. posms — audio
- Tikai kad 4. posms pabeigts visās 32 valodās: <L> TTS balss (Azure, standarta variants), piegādes veids (paka vai lietotnē) — izlemj tad.

## 6. Pēc publicēšanas
- Dzinēja pārbūve (izņemt vāciski iekodēto) → vācu kursa pārbaude → <L> pakas pievienošana; valodas izvēle „ko mācīties” → „no kuras valodas”.

## Darba kārtība (no spāņu pieredzes)
- **Obligāti: `docs_and_rules/VARDU-LABOSANAS-NOTEIKUMI.md`** (nozīmi nemaina tikai vienā valodā; visi kursi kopā; pareizrakstība pirms publicēšanas; vārdnīca) un `python3 tools/vardu-parbaude/parbaude.py` pēc katra labojuma. Jaunam kursam pārbaudi papildināt ar `courses/<L>/`.
- Codex/ChatGPT darbu Claude vienmēr pārbauda pats (atskaitēm neuzticas). Katrs Codex uzdevums — jaunā ChatGPT sarunā.
- Šaubīgi vārdi: lietotāja vārdnīcas → normatīvās vārdnīcas → laikraksti; iemeslā norādīt avotu. Neitrāli vārdi.
- Katrā solī: commit + push uz zaru; stāvokļa pieraksts; lietotājs pēc „Piekrītu” var dzēst sarunu.
- Repo push: ja 403 — `add_repo` (sandrisbrikmanis-rgb/de-lv-app, push), `git -c push.negotiate=true push`.
