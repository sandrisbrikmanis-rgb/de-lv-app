# Uzdevums: angļu skaidrojošās kartītes latviski
Mape `/home/claude/de-lv-app/courses/en/`. Tu raksti divas partijas k-AA un k-BB (numuri uzdevumā).
1. Pilnībā izlasi `cards/RULES-kartites.md` un `cards/txt/paraugs.txt` (paraugs: tāds pats garums, stils, marķējums).
2. Izlasi `cards/darbs/k-NN.txt` — viens bloks = viena kartīte (`## vārds | id | līmenis`). Kartītes raksti tādā pašā secībā, neko neizlaid.
3. Raksti pats ar galvu, NEVIS ar skriptu vai veidni. Raksti pa daļām (~12 kartītes vienā Write: `cards/txt/k-NN.p1` … `p4`), tad apvieno uz `cards/txt/k-NN.txt` un p-failus izdzēs.
4. `python3 tools/check_cards.py k-NN` → KĻŪDAS 0; W rindas izskati un īstās kļūdas izlabo.
5. Beigās vēlreiz izlasi visu savu tekstu kā latviešu valodas redaktors: vai katrai virsraksta nozīmei ir piemērs; vai angļu teikums skan dabiski; vai latviešu tulkojums precīzs, locījumi, garumzīmes, komati pareizi; vai skaidrojums ir patiess.
6. Raksti TIKAI savus `cards/txt/k-NN*` failus (un JSON, ko būvē check_cards). Nemaini rīkus, noteikumus, citus failus. Nekādu git komandu. Nelieto citus aģentus. Tīmeklī meklē tikai, ja par faktu šaubies (ne vairāk kā 8 vaicājumi).
7. Atbildē īsi (līdz 25 rindām): kartīšu skaits, visas K rindas (vārds — iemesls), vietas, kur mainīji saraksta nozīmes, un kas palika nepārbaudīts. Netēlo pārbaudi, ko neesi darījis.
8. Partijas k-11…k-26 ir plašākais saraksts, kurā ir robežgadījumi. Ja abas nozīmes latviski ir gandrīz sinonīmi vai otra nozīme ir ļoti reta, kartīti tomēr uzraksti, bet pievieno `K IZMEST: iemesls`. Paraugam noderēs arī gatavā `cards/txt/k-01.txt` pirmās kartītes.
