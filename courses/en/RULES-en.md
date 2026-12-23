# Angļu kurss — noteikumi angļu atbilsmēm (RULES-en)
Pēc `courses/es/RULES-es.md` parauga. Mērķis: katram no 9 995 vācu vārdiem (`data/a1.js` … `c2.js`) angļu mācību vārds. Līmenis tas pats.

## 1. Norma
- Pamats: **britu angļu** (Oxford; -ise, colour, centre). **ASV** = slānis `variants/us/` (tikai atšķirības), abi uzreiz.
- Ja viens parasts vārds der abiem (plane, taxi, straight ahead), ņem to.
- Neitrāla valoda, bez sarunvalodas un novecojušiem vārdiem.

## 2. Avotu secība — OBLIGĀTA KATRAM VĀRDAM (lietotājs 2026-12-09, atgādināts 2026-12-23)
0. Bibliotēka `X - Orbiglot/Biblioteka/EN` (`_riki/meklet.py`), spriedumus ieraksta `parbauditie.tsv`.
1. Vārdnīcas: PONS EN–DE/DE–EN (lietotāja digitalizētā; `tools/compare_pons.py`), nozīmei arī DE–LV vārdnīca. Tikai pārbaudei, saturu repo neliek.
2. Norma: Oxford Learner's Dictionaries (WebFetch strādā `…/definition/english/<vārds>`), Cambridge (tikai caur WebSearch), Vikivārdnīca (palīgs), VarCon (rakstība).
3. Ja tur nav: laikraksti (BBC, Guardian; ASV: NYT, AP).
Šaubu gadījumā avotu ieraksta piezīmē vai `LEMUMI.md`. Ja avoti neapstiprina, vārdu neliek, bet pieraksta kā neizlemtu.

## 3. Nozīme un forma
- Nozīmi nosaka **LV glosa**. Ne vairāk kā 2 atbilsmes ` • `.
- Lietvārds vienskaitlī bez artikula; darbības vārds bez `to`; īpašvārdi, dienas, mēneši, valodas un tautības ar lielo burtu.
- `en_count`: `c` skaitāms (a/an + daudzskaitlis), `u` neskaitāms, `pl` tikai daudzskaitlī (arī brothers and sisters, police), `np` īpašvārds bez daudzskaitļa.

## 4. Likumi (`rule`)
- `R1` divas atbilsmes. `R2-SYN` precīzāks sinonīms, lai neatkārtotos. `R3-EXPR` vārdkopa. `R3-SKIP` nav atbilsmes (vācu saplūdušie prievārdi).
- `DUP` tas pats angļu vārds ar **to pašu vai radniecīgu** nozīmi: kursā neliek, piezīmē norāda paliekošo id. Angļu valodā dzimtes nav, tāpēc Lehrer/Lehrerin = teacher.
- `HOM` tas pats angļu vārds, bet cita nozīme vai cita loma (letter vēstule / burts; clean tīrs / tīrīt) — paliek abi. Lietotnei: šādus divus nerādīt vienā atbilžu izvēlē; rakstot pieņem abus. Lietvārds un darbības vārds (work, love) nav dublikāti.

## 5. Kartīšu kandidāti (`card`)
`PAIR` divu vārdu izvēle (say/tell), `FALSE` viltus draugs (become ≠ bekommen), `FORM` neregulāra forma, `USAGE` cits slazds.

## 6. Faili un gaita
`work/in/en-<līmenis>.tsv` → lēmumi → `tools/build_out.py` → `work/out/` (id, de, en, en_article, en_plural, en_count, pos, rule, card, note) → `tools/check_en.py` (0 kļūdu) → `tools/compare_pons.py` (katru nesakritību izlemt) → neatkarīga pārbaude → commit. Līmeņi no A1 uz augšu, lai vārds paliek zemākajā līmenī.
