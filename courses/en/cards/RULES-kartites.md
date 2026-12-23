# Angļu skaidrojošās kartītes — noteikumi
Lietotājs 2026-12-23: kartīte ir vārdam ar VAIRĀKĀM NOZĪMĒM (das Eis = ledus, saldējums; light = gaisma, viegls, gaišs, aizdedzināt). Paraugs: `cards/txt/paraugs.txt` (10 kartītes) — tieši tāds garums, stils un marķējums.

## Teksta formāts (`cards/txt/k-NN.txt`)
```
@ vārds | id | līmenis | Nozīme • Nozīme • Nozīme | forma, forma
X ×3 (1. sākas ar "Galvenā doma:")   E ×5  "English. = Latviski."
C ×3 "word = nozīme = English. – Latviski."   T ×2   I ×2   K (pēc vajadzības) iemesls, kāpēc jāpārbauda
```
`*angļu vārds*` = zils, `_latviešu nozīme_` = violets. Katrā E rindā jābūt gan zilam, gan violetam. C rindās marķējuma nav. Zīmes `*`, `_`, ` = `, ` | ` citādi nelieto. `forms` — tikai formas, kas tekstā tiešām ir.

## Saturs
1. Virsraksts: nozīmes no darba saraksta, katra ar lielo burtu, atdalītas ar „ • ”, 2–4 nozīmes, svarīgākā pirmā, bez liekām iekavām (drīkst „(ASV)”/„(GB)”).
2. **Katrai virsraksta nozīmei ir vismaz viens piemērs.** Piemēros nav nozīmju, kas nav paskaidrotas.
3. Piemēri: īsi, dabiski, ikdienas, A1–A2 vārdi, arī augstos līmeņos. Tulkojums dabisks latviski, nevis vārds vārdā; piemēri nedrīkst atkārtoties citās kartītēs; mainīt situācijas un vārdus.
4. Skaidrojums: kā nozīmi atpazīt (vārdšķira, blakus vārds, prievārds), formas neregulāriem vārdiem.
5. Salīdzinājums: tuvākie angļu vārdi, ar kuriem jauc, vai pretstats.
6. „Svarīgi”: tipiskā kļūda, ko dara latviešu lasītājs, vai GB/ASV atšķirība.
7. Rakstība britu (colour, centre). ASV atšķirību piemin tikai tad, ja par to esi drošs (PONS vai zināms Oxford/Cambridge fakts).
8. **Neko neizdomāt.** Nozīmei jābūt PONS rindā vai vispārzināmai. Ja saraksta nozīme šķiet nepareiza, reta vai robežgadījums — uzraksti kartīti ar pareizajām nozīmēm un pievieno K rindu ar iemeslu. Ja vārdam īsti ir tikai viena nozīme — arī K rinda, sākums „IZMEST:”.
9. Latviešu tekstā nav vācu vārdu un nav angļu vārdu bez zilā marķējuma (nepareizos angļu paraugus liek „…”). Termini: lietvārds, darbības vārds, īpašības vārds, prievārds, daudzskaitlis, pagātne. Uzruna „tu”. Pēdiņas „…”.
10. Latviešu gramatika: locījumi, garumzīmes, komati pirms „ka, kad, kas, lai, ja, bet, jo”; aiz ievadvārda „lūdzu” komati.

## Pārbaude
`python3 courses/en/tools/check_cards.py k-NN` → KĻŪDAS 0; W rindas izskatīt (latviešu vārdnīca nepazīst daļu pareizu vārdu).
