# Spāņu skaidrojošās kartītes — noteikumi
Lietotājs 2026-12-23: kartīte ir vārdam ar VAIRĀKĀM NOZĪMĒM (das Eis = ledus, saldējums; carta = vēstule, ēdienkarte, spēļu kārts). Paraugs: `cards/nozimes/txt/paraugs.txt` (10 kartītes) — tieši tāds garums, stils un marķējums.

## Teksta formāts (`cards/nozimes/txt/k-NN.txt`)
```
@ vārds | id | līmenis | Nozīme • Nozīme • Nozīme | forma, forma
X ×3 (1. sākas ar "Galvenā doma:")   E ×5  "Español. = Latviski."
C ×3 "palabra = nozīme = Español. – Latviski."   T ×2   I ×2   K (pēc vajadzības) iemesls, kāpēc jāpārbauda
```
`*spāņu vārds*` = zils, `_latviešu nozīme_` = violets. Katrā E rindā jābūt gan zilam, gan violetam. C rindās marķējuma nav. Zīmes `*`, `_`, ` = `, ` | ` citādi nelieto. `forms` — tikai formas, kas tekstā tiešām ir.

## Saturs
1. Virsraksts: nozīmes no darba saraksta, katra ar lielo burtu, atdalītas ar „ • ”, 2–4 nozīmes, svarīgākā pirmā, bez liekām iekavām.
2. **Katrai virsraksta nozīmei ir vismaz viens piemērs.** Piemēros nav nozīmju, kas nav paskaidrotas.
3. Piemēri: īsi, dabiski, ikdienas, A1–A2 vārdi, arī augstos līmeņos. Tulkojums dabisks latviski, nevis vārds vārdā; piemēri nedrīkst atkārtoties citās kartītēs; mainīt situācijas un vārdus.
4. Skaidrojums: kā nozīmi atpazīt (vārdšķira, blakus vārds, prievārds), formas neregulāriem vārdiem.
5. Salīdzinājums: tuvākie spāņu vārdi, ar kuriem jauc, vai pretstats.
6. „Svarīgi”: tipiskā kļūda, ko dara latviešu lasītājs.
7. Norma: Spānijas spāņu (RAE/ASALE, vosotros, Spānijas leksika). Lietvārdam virsrakstā artikuls. Meksikas atšķirības nāk atsevišķā slānī, kartītē tās nepiemin.
8. **Neko neizdomāt.** Nozīmei jābūt PONS rindā vai vispārzināmai. Ja saraksta nozīme šķiet nepareiza, reta vai robežgadījums — uzraksti kartīti ar pareizajām nozīmēm un pievieno K rindu ar iemeslu. Ja vārdam īsti ir tikai viena nozīme — arī K rinda, sākums „IZMEST:”.
9. Latviešu tekstā nav vācu vārdu un nav spāņu vārdu bez zilā marķējuma (nepareizos spāņu paraugus liek „…”). Termini: lietvārds, darbības vārds, īpašības vārds, prievārds, daudzskaitlis, pagātne. Uzruna „tu”. Pēdiņas „…”.
10. Latviešu gramatika: locījumi, garumzīmes, komati pirms „ka, kad, kas, lai, ja, bet, jo”; aiz ievadvārda „lūdzu” komati.

## Pārbaude
`python3 courses/es/tools/check_nozimes.py k-NN` → KĻŪDAS 0; W rindas izskatīt (latviešu vārdnīca nepazīst daļu pareizu vārdu).

## Darba gaita (pamatnoteikums, lietotājs 2026-12-23 21:04)
Viens palīgs raksta, CITS izlasa visu un tikai ziņo, Claude katru atradumu pārbauda atsevišķi un labo; tad programma (0 kļūdu), tad ziņojums lietotājam un tikai tad nākamais solis. Žurnāli: `cards/nozimes/parbaude/`.
