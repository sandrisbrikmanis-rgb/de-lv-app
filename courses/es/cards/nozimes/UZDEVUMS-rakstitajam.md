# Uzdevums: spāņu skaidrojošās kartītes latviski (vārdi ar vairākām nozīmēm)
Mape `/home/claude/sv/courses/es/`. Tavas partijas (k-NN) ir uzdevumā.
1. Pilnībā izlasi `cards/nozimes/RULES-nozimes.md` un `cards/nozimes/txt/paraugs.txt` (lietotāja apstiprināts paraugs: tāds pats garums, stils, marķējums).
2. Izlasi `cards/nozimes/darbs/k-NN.txt` (viens bloks = viena kartīte, `## vārds | id | līmenis`). Raksti tajā pašā secībā, neko neizlaid; virsrakstā vārds tieši kā `##` rindā, ar artikulu.
3. Ja ir „VECĀ KARTĪTE”, izmanto tās derīgos teikumus un skaidrojumus, bet papildini tā, lai katrai virsraksta nozīmei būtu skaidrojums un piemērs. Pārējām raksti no jauna.
4. Raksti pats ar galvu, NEVIS ar skriptu vai veidni. Pa daļām (~12 kartītes vienā Write: `cards/nozimes/txt/k-NN.p1` … `p4`), tad apvieno uz `cards/nozimes/txt/k-NN.txt` un p-failus izdzēs.
5. Saraksta NOZĪMES ir priekšlikums. Ja kāda ir nepareiza, reta vai ļoti līdzīga citai, izvēlies pareizās pēc PONS un zināšanām un pievieno `K iemesls`. Ja īsti ir tikai viena nozīme vai abas latviski ir gandrīz sinonīmi: kartīti uzraksti, bet pievieno `K IZMEST: iemesls`.
6. Ja nozīmei ir cits artikuls (el cura / la cura, el orden / la orden) vai tikai noteikta forma (quedarse, llevarse), to skaidri pasaki kartītē. Meksikas lietojumu nepiemin, ja vien tas nav virsraksta nozīmē.
7. `cd /home/claude/sv/courses/es && python3 tools/check_nozimes.py k-NN` → KĻŪDAS 0; W rindas izskati un īstās kļūdas izlabo. Kļūda „piemērs jau ir kartītē” nozīmē, ka savs teikums jāmaina.
8. Beigās izlasi visu savu tekstu kā redaktors: vai katrai nozīmei ir piemērs, vai spāņu teikums dabisks (akcenti, ¿ ¡), vai tulkojums precīzs (persona, skaitlis, laiks), vai locījumi, garumzīmes un komati pareizi, vai skaidrojums patiess.
9. Raksti TIKAI savus `cards/nozimes/txt/k-NN*` failus (JSON būvē pārbaudes rīks). Nemaini rīkus un noteikumus. Nekādu git komandu, nelieto citus aģentus. Tīmeklī meklē tikai, ja par faktu šaubies (līdz 8 vaicājumiem).
10. Atbildē īsi (līdz 20 rindām): kartīšu skaits, visas K rindas (vārds — iemesls), kur mainīji nozīmes, kas palika nepārbaudīts. Netēlo pārbaudi, ko neesi darījis.
