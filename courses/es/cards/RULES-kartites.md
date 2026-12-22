# Spāņu skaidrojošās kartītes — noteikumi (3. posms)

Lietotāja lēmumi 2026-12-08: formāts kā vācu kartītēm; **raksta Claude pats**; lietotājs pārbauda LV tekstu izlasē (~10 % no partijas) + visas, ko Claude atzīmē kā šaubīgas.

## Avoti
- Saraksts: `work/kartites-atlase.tsv` (1 304). Darba partijas: `cards/darbs/k-NN.json` (27 × 50, secība A1→C2, id skaitliski).
- Spāņu vārds ar artikulu — no `work/out/es-*.tsv`; LV glosa — no `work/in/es-*.tsv` (var precizēt kartītē, ja vācu glosa neder spāņu vārdam, piem. `lo`).
- Spāņu norma: Spānija (RAE/ASALE, vosotros, Spānijas leksika). Šaubas — RAE DLE/DPD, Fundéu; lēmumu pieraksta `courses/es/LEMUMI.md`.

## Formāts (`cards/lv/k-NN.json`, masīvs)
```
{ id, level, es, type, translation,
  forms: [spāņu formas iekrāsošanai],
  explanation: [3 punkti; 1. sākas ar "Galvenā doma:"],
  examples: [5 × {es, lv}],
  comparison: [3 × {word, meaning, example: "ES teikums. – LV teikums."}],
  tip: [2], important: [2],
  check: "" | "īss iemesls, kāpēc lietotājam jāpaskatās" }
```
`sectionAccents` ir visās 32 valodās, arī `cards/lv` (2026-12-22): zils = spāņu vārds, violets = izejas valodas nozīme, zaļš = salīdzinājuma vārds. Mainot kartītes tekstu, jāmaina arī akcenti; pārbaude visām valodām un Meksikai: `python3 courses/es/tools/check_accents.py` (0 kļūdu).

## Saturs
- Kartīte skaidro **spāņu** vārdu latviešu lasītājam: nozīme, formas, konstrukcija, tipiskā kļūda. Iemesls kartītei (`card` kods/`note`) jāatspoguļo skaidrojumā un „Svarīgi”.
- Avots `DE` (vārdam vācu kursā ir kartīte): skaidro, kā šo nozīmi izsaka spāniski (piem. `es` → subjekts parasti izlaists; `ello` reti).
- `IRREG`: obligāti tagadnes neregularitāte + citi laiki, kur forma neregulāra (indefinido, futuro, participio, subjuntivo).
- Piemēri: īsi, dabiski, ikdienas, A1–A2 vārdu krājums arī augstākos līmeņos, kur iespējams; LV tulkojums dabisks, nevis vārds vārdā. Vismaz viens piemērs ar kartītes slazdu.
- Salīdzinājums: tuvākie spāņu vārdi, ar kuriem jauc (pāris, sinonīms, viltus draugs).
- Valodai specifiskas piezīmes (salīdzinājums ar latviešu vai vācu valodu) — tikai tad, ja tās palīdz; tulkojot 4. posmā tās pielāgo katrai valodai (atzīmēt tulkotāja piezīmē).
- Bez vācu vārdiem LV tekstā (izņemot, ja tieši vajag DE salīdzinājumu — tad pielāgo 4. posmā).
- Termini: tagadne → presente; laiku nosaukumi spāniski kā tabulās (indefinido, imperfecto, futuro, subjuntivo, participio); „darbības vārds”, „lietvārds”, „īpašības vārds”, „vietniekvārds”, „prievārds”, „artikuls”, „dzimte”, „daudzskaitlis”.
- Pēdiņas latviski „…”; spāņu teikumi ar ¿ ¡; domuzīme starp ES un LV: „ – ”.

## Pārbaude (`tools/check_cards.py`)
Struktūra un skaits, `Galvenā doma:` sākums, ¿/¡ pāri, Hunspell es_ES spāņu teikumiem, `forms` atrodamas tekstā, dublēti piemēri, vācu atlikumi LV tekstā.

## Tulkojumi citās izejas valodās (no 2026-12-10)
- Codex tulko no `cards/lv/k-NN.json` uz `cards/<l>/k-NN.json` (UZDEVUMS359 — EN k-01 izmēģinājums); Claude pārbauda ar `tools/check_cards_lang.py <l> …` (+ nejauša izlase ~10 % ar roku) un apvieno PR.
- Tie paši lauki kā LV, bez `check`, ar `sectionAccents`; piemēru atslēgas paliek `es`/`lv` (`lv` = izejas valodas teksts, kā vācu kursa `data/<l>/`). Spāņu lauki nemainīti.
- Akcenti: `tools/gen_accents.py` (zilie droši, violetie daļēji) → tulkotājs pārskata violetos ar roku. Paraugs EN: `cards/paraugs-en.json`.
- Jaunai valodai `check_cards_lang.py` `LANG` vārdnīcā pievieno iestatījumus (Hunspell, `main` prefikss kā vācu kursa `data/<l>/a1.js`, pēdiņas, atļautie burti).
