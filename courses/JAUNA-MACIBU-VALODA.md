# Jaunas mācību valodas pievienošana — darba process (veidne pēc spāņu valodas; saglabāts 2026-12-10, papildināts 2026-12-22: 3.b lekcijas un lapas, 3.c to tulkošana)

Lietotājs 2026-12-10: „Ar nākamo valodu es biju domājis, piemēram, franču valodu, kad liksi klāt, tāpat kā pašreiz spāņu valodu.”
Šis fails = **kā pievienot jaunu MĀCĪBU valodu** (piem. franču, itāļu, islandiešu) tieši tāpat, kā tika darīts ar spāņu valodu (no 2026-12-07).
Spāņu paraugs: zars `spanu-valoda`, mape `courses/es/` (RULES-es.md, LEMUMI.md, cards/RULES-kartites.md, UZDEVUMS352–358.md, tools/).
Projekta faili: claude/spanu-valoda-plans.md (lēmumi), claude/spanu-valoda-stavoklis.md (gaita), claude/spanu-valoda-4-posms-process.md (4. posms), claude/tulkojumu-parbaudes-seciba.md (avotu secība), claude/vairakas-macibu-valodas-plans.md (dzinējs + valodas paka).

Turpmāk `<L>` = jaunās mācību valodas kods (piem. `fr`), `courses/<L>/` = tās darba mape.

## PAMATNOTEIKUMS: raksta viens, pārbauda cits (lietotājs 2026-12-23; visām valodām un visam saturam)
1. Raksta viens vai vairāki palīgi pēc noteikumiem un apstiprināta parauga.
2. Pārbauda CITS palīgs, kurš tekstu nav rakstījis: izlasa visu rindu pa rindai un tikai ziņo (esošā rinda, ieteikums, iemesls un avots, A = droša kļūda / B = šaubas). Neko nelabo.
3. Claude katru ziņoto kļūdu pārbauda atsevišķi, labo tikai īstās un to pašu kļūdu meklē visā saturā.
4. Automātiskā pārbaude → 0 kļūdu; žurnālu saglabā `work/parbaude/`.
5. Lietotājam: cik izlasīts, atrasts, izlabots, nepieņemts, nepārbaudīts.
6. Tikai tad nākamais solis (variants, tulkojumi, audio).
Paraugi palīgiem: `courses/en/cards/UZDEVUMS-rakstitajam.md`, `courses/en/cards/UZDEVUMS-parbauditajam.md`.

## PAMATNOTEIKUMS: vācu–latviešu kursa nodarbības ir PARAUGS (lietotājs 2026-12-24; visām valodām)
Visu pārējo valodu kursu nodarbībām jāizskatās TIEŠI TĀ kā vācu–latviešu kursā (`data/courseLessons.js`, attēlojums `ui.js` un `style.css`).
1. Tās pašas sadaļas, nosaukumi un SECĪBA katrā lekcijā; tas pats teikumu, vārdiņu, vingrinājumu un Pārtulko saturs un kartīšu veids; tie paši krāsainie numuri, atveramās sadaļas, tabulas.
2. Citādi drīkst būt tikai tas, ko prasa mācāmā valoda (gramatika, izruna) un lietotāja agrākie lēmumi (cilvēku vārdi, mūsdienīgi vārdi, varianti). Citu atkāpi vispirms jautā lietotājam.
   **Vārdiņi un teikumi ir saistīti (lietotājs 2026-12-24):** katra lekcija papildina iepriekšējo ar jauniem vārdiņiem. Teikumos, tekstā, vingrinājumos un Pārtulko drīkst būt tikai vārdi, kas ir šīs vai kādas agrākas lekcijas vārdiņos, un tajā pašā nozīmē. Ja teikums mācāmajā valodā jāpārveido (geht → is stepping), vispirms meklē teikumu ar zināmiem vārdiem, citādi jauno vārdu ieliek tās lekcijas vārdiņos. Pārbaude: `courses/en/tools/check_vocab.py`.
3. Pirms nodošanas katru lekciju salīdzina ar vācu lekciju blakus (sadaļas, secība, rindu skaits, izskats) un atšķirības ziņo.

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
6. **Skaidrojošo kartīšu atlase — LIETOTĀJA NOTEIKUMS VISĀM VALODĀM (2026-12-23): skaidrojošo kartīti taisa vārdam, kuram ir VAIRĀKAS NOZĪMES** (vācu das Eis = ledus, saldējums; angļu light = gaisma, viegls, gaišs, aizdedzināt).
   - Skatās mācāmās valodas <L> vārda nozīmes, NEVIS to, vai vācu vārdam ir kartīte (Eis → ice, ice cream ir divi vārdi).
   - Kartīti NETAISA tikai tāpēc, ka vārds ir neregulārs, ar prievārdu, atgriezenisks, ar īpašu dzimti vai līdzīgs citam vārdam. To visu raksta kartītes tekstā, darbības vārdu tabulās vai lekcijās; līdzīgos vārdus — sadaļā „Salīdzinājums”.
   - Ja otrā nozīme ir ļoti reta vai abas latviski ir gandrīz sinonīmi — kartīti netaisa.
   - Gaita: visi kursa vārdi → vārdnīcas nozīmes (PONS u. c.) → izskata katru kandidātu → saraksts `work/daudznozimju-vardi.tsv` (vārds, LV nozīmes, svarīgums 1/2) → lapa lietotājam → 10 paraugi → visas. Paraugs un rīki: `courses/en/` (cards/RULES-kartites.md, tools/make_card_batches.py, build_cards.py, check_cards.py). Angļu valodai 1 229 kartītes.
   - Virsrakstā visas galvenās nozīmes: „Nozīme • Nozīme”; katrai vismaz viens piemērs. (Spāņu kursa pirmā atlase 2026-12-08 bija pēc gramatikas kategorijām — tā vairs nav paraugs.)
   Rezultāts ES: 8 891 vārds (9 995 − R3-SKIP − R2-DUP).

## 2. posms — darbības vārdu tabulas un teikumi
- ~210 darb. v. (biežākie + visi neregulārie no kartīšu saraksta): `verbs/saraksts.tsv` → `tools/gen_verbs.py` (verbecc) + `verbs/labojumi.tsv` (ar roku) → `verbs/verbs-<L>.json`; `tools/check_verbs.py`. 6 laiki, izvēlēti valodai (ES: presente, indefinido, imperfecto, futuro, subjuntivo presente, participio; FR ieteikums: présent, passé composé, imparfait, futur simple, subjonctif présent, participe passé — saskaņot ar lietotāju). Forma: „yo … · él …”, pārējie laiki 3. personā; bezpersonas (lietus, sniegs), palīgverbs atsevišķi.
- Teikumi: 796 kursa teikumi `sentences/sentences-<L>.tsv` (idx, <L>, de) — <L> teksts no `data/<L>/sentences.js` (jau pārbaudīts kā izejas valoda), normas pārbaude; `tools/build_sentences.js`.

## 3. posms — skaidrojošās kartītes, gramatikas kartītes, nodarbības (LV teksts)
- Noteikumi `cards/RULES-kartites.md` (spāņu paraugs): formāts kā vācu standardStudy — 3 skaidrojuma punkti (1. „Galvenā doma: …”), 5 piemēri <L>–LV, 3 salīdzinājumi, 2 padomi, 2 „Svarīgi”, `forms`, `check`.
- Kartītes tikai vārdiem ar vairākām nozīmēm (1. posma 6. punkts). **Kartītes raksta Claude pats (drīkst palīgus)**, partijās pa 50 (`cards/darbs/k-NN.json` → `cards/lv/k-NN.json`, daļās pa ~10, apvieno); `tools/check_cards.py` (struktūra, Hunspell <L> piemēriem, forms tekstā, nav vācu/angļu vārdu LV tekstā) → 0 piezīmju; commit; pārbaudes lapa `tools/review_page.py` (5 nejaušas + visas ar `check`) → lietotājs pārbauda LV tekstu (~10 %); neveiklu LV Claude labo pats.
- Vārdi vairākās kartītēs — sadalīt saturu un piemērus, lai neatkārtojas (pirms rakstīšanas grep jau gatavās kartītes).
- `sectionAccents` (zils = <L> vārds/formas, violets = LV atbilsme) — ģenerē skripts pirms ievietošanas lietotnē; paraugu parādīt lietotājam.
- Gramatikas lapas un 21 nodarbība — sk. **3.b** zemāk (spāņu valodai izdarīts 2026-12-17…22).
- Kartīšu/nodarbību tulkojumi citās valodās — no LV ar esošo procesu.

## 3.b posms — 6 gramatikas lapas un 21 nodarbība (spāņu paraugs 2026-12-17…22)
**Lietotāja lēmumi (spēkā visām valodām):**
1. **Saturs tieši tāds pats kā vācu kursā** (2026-12-18; pirmais paraugs ar jaunām tēmām „Sveiki! Kas tu esi?” NORAIDĪTS). Katra <L> lekcija = tā pati vācu lekcija: tās pašas sadaļas tajā pašā secībā, tie paši darbības vārdi, vārdiņi, teksts/dialogi, vingrinājumi un Pārtulko kartītes (LV teikumi tie paši); vārdi krājas no lekcijas uz lekciju. 6 gramatikas lapas = tās pašas tēmas kā vācu Kurss (artikuli, vietniekvārdi, izruna, līdzskaņi, darbības vārdu pamati, teikuma uzbūve).
2. **Cilvēku vārdi — mācāmās valodas valstij atbilstoši** (2026-12-22): Paul → Pablo, Marie → María (LV tekstā latviskoti: Marija, Luiss). Tabula `courses/<L>/lessons/TEMAS.md`; jaunu vārdu pievieno tabulā, tiklīdz tas parādās. Uzvārdam ar nozīmi meklē līdzīgu (Hans Grube → Luis Hoyos, el hoyo = bedre).
3. **Novecojušie vārdi → mūsdienīgi, VIENĀDI visās 21 lekcijā** (lekcijas saistītas): Federhalter → pildspalva, Feder → zīmulis (kur Feder un Bleistift vienā teikumā, Bleistift → dzēšgumija), Fräulein Müller → <kundze>, das Fräulein → jauniete, Knecht/Magd → fermeris/fermere, Wagen → automašīna, Schuldiener/Diener → apkopējs. Tabula TEMAS.md — rakstot katru lekciju, OBLIGĀTI to lietot.
4. Gramatikā — tā pati tēma, bet skaidrojums pēc <L> valodas. Vācu likumu, kura <L> nav, aizstāj ar tuvāko <L> tēmu (spāņu: akuzatīvs → personas a; datīvs → a + le/les; wohin/wo → ¿adónde? a / ¿dónde? en; stehen/liegen → hay; Umlaut tagadnē → e→ie/o→ue; kein → ningún; müssen/sollen/dürfen → tener que/deber/poder; saliktie vārdi → lietvārds + de + lietvārds). Vingrinājumu, kas <L> nestrādā (locījuma izvēle), pārveido par to, kas <L> tiešām jāizvēlas (spāņu: al / a la / en / del), satura ziņā tie paši teikumi.
5. Ja tiešs tulkojums <L> nav dabisks, teikumu pārveido (piem. „Kā garšo bumbieris?” → ¿Qué tal está la pera?). Vācu kursa LV kļūdas <L> kursā izlabo, vācu kursu NEAIZTIEK, lietotājam pasaka.
6. Valodas varianti (spāņu: Spānija + Meksika; angļu: GB + US u. tml.) — rakstīt uzreiz abus: pamats + slānis `variants/<v>/lessons/lv/` (tikai atšķirības pēc rindas/grupas id, null = rindu nerāda). Ja atšķiras gramatika vai izruna (vosotros/ustedes, th/s), to pasaka arī LV tekstā.
7. Lietotājs pārbauda TIKAI LV tekstu; <L> valodas jautājumus viņam nedod — Claude lemj pēc avotiem (pieraksts `courses/<L>/LEMUMI.md`).

**Darba gaita:**
- Paraugs: 1.–2. lekcija + lapa „Artikuli” → HTML pārskata lapa (artifact) → lietotāja „Jā” → pa daļām 3.–7., 8.–14., 15.–21., tad 5 lapas; pēc katras daļas „Vai turpinu?”.
- Vācu avots: `data/courseLessons.js` — `COURSE_LESSON_HTML` (1.–7. lekcija un lapas, HTML) un `COURSE_LESSON_DATA.kurssLessonN` (8.–21., ar vingrinājumiem un kartītēm); 1.–7. kartītes `ui.js` (lessonNTrainingCards, lesson7/8ExerciseCards). Izdruka: `node courses/es/lessons/tools/dump.js N`.
- <L> vārds tam pašam vācu vārdam: kursa saraksts `courses/<L>/work/out/<L>-*.tsv` (kolonna de) — `lk.py 'Apfel;Birne'`.
- Formāts: `courses/<L>/lessons/lv/lesson-NN.json` un `page-<tēma>.json` = {id,title,subtitle,intro,sections:[{key,title,intro?,groups:[{title?,id?,items}]}]}; rinda {id,<L>,lv,ipa?,rule?}, piezīme {id,lv}, kartīte {type:'translate',lv,<L>,also?}, vingrinājums {type:'fill',<L>:'… ... …',answer}; LV tekstā <L> vārdi starp *zvaigznītēm*. Sadaļu atslēgas: teksts/dialogi, vardini, gramatika, izruna, vingrinajums, partulko.
- Izruna (`ipa`) ar latviešu burtiem, uzsvērtā zilbe LIELIEM burtiem (kuČIjo, la manTHAna); variantam automātiski (`autoipa`: th → s).
- Rīki (paraugs `courses/es/lessons/tools/`): `h.py` (R, N, T, F, G, S, conj, save, autoipa), `paraugs-l15.py` (vienas lekcijas skripts), `lk.py`, `dump.js`, `render.py` + `tpl.html` (pārskata lapa: LV + <L>, variantu rindas blakus, saites uz lekcijām), `pair.js` (vācu kursa LV ↔ citas valodas tulkojumi).
- Pārbaude pirms rādīšanas: `courses/es/tools/check_lessons.py` (Hunspell <L>/variants/LV, struktūra, ¿?¡! pāri, id dublikāti, variantā nav vosotros, variants ≠ pamats, fill atbilde atbilst uzdevumam, vārdi ārpus A1/A2 — info) → 0 kļūdu; pārskata lapa bez horizontālas pārplūdes (playwright 1100 px un 390 px).
- Commit pēc katras daļas; ja nav push tiesību — ielāps projektā (`git format-patch -1 | gzip -9 | base64`, `claude/<…>-patch-N.md`, pirms project_write failu izlasīt pilnībā).
- Spāņu valodai: 21 lekcija + 6 lapas, ~3 200 LV teksti, ~81 000 zīmes; 1 darba diena (2026-12-22) pēc parauga apstiprināšanas.

## 3.c posms — lekciju un lapu tulkošana no LV 31 valodā
- Rīks `courses/es/tools/lesson_i18n.py`: `extract` (LV → `lessons/i18n/lv.json`, atslēga = sha1(teksts)[:12]) → tulkojums `i18n/<l>.json` → `check <l>` → `build <l>` (`lessons/<l>/`, `variants/<v>/lessons/<l>/`).
- Tulko lv, title, subtitle, intro, ipa. Izrunu pārraksta ar mērķa valodas burtiem (kā vācu kursā Schule (šūle) → EN (shoo-luh)); salīdzinājumus ar latviešu valodu pielāgo; cilvēku vārdi — <L> formā (kirilicā/grieķu — transliterēti).
- Pārtulko kartīšu tulkojumus vispirms ņem no vācu kursa (`pair.js`; spāņu EN: ~11 % zīmju), tad pielāgo vārdus un mūsdienīgos vārdus.
- Viena valoda = viena saruna vai aģents (≤ 20 vienlaikus); pirmā EN kā paraugs. Sīki: projektā claude/UZDEVUMS-spanu-nodarbibas-tulkosana.md.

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
