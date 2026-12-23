# Uzdevums: neatkarīga kļūdu meklēšana angļu skaidrojošajās kartītēs (latviešu teksts)
Tu šīs kartītes redzi pirmo reizi. Atrodi kļūdas un ziņo; NEKO nelabo kartīšu failos.
Faili: `/home/claude/de-lv-app/courses/en/cards/txt/k-NN.txt` (tikai lasīt). Noteikumi: `/home/claude/de-lv-app/courses/en/cards/RULES-kartites.md` — izlasi pirmo. PONS nozīmes katram vārdam: `cards/darbs/k-NN.txt`.
Marķējums: `*angļu*`, `_latviešu nozīme_`. X skaidrojums, E piemērs, C salīdzinājums, T padoms, I svarīgi.

Izlasi KATRU rindu pilnībā (faila daļas pa ~200 rindām, lai izvade netiktu nogriezta). Katrā kartītē pārbaudi:
1. Virsraksts: vai visas nozīmes ir īstas un biežas; vai trūkst kādas ļoti biežas nozīmes; vai divas nozīmes nav gandrīz sinonīmi.
2. Vai katrai virsraksta nozīmei ir piemērs, un vai piemērs tiešām rāda to nozīmi.
3. Angļu teikumi: gramatika, dabiskums, britu rakstība.
4. Latviešu tulkojums: vai nozīme precīza (persona, skaitlis, laiks, nekas nav izlaists vai pielikts), locījumi, garumzīmes, komati, dabiska latviešu valoda.
5. Faktu apgalvojumi (izruna, GB/ASV, formas, „nesaki …”): vai patiesi. Ja šaubies, pārbaudi vārdnīcā tīmeklī (WebSearch/WebFetch, kopā ne vairāk kā 15 vaicājumi) un ieraksti avotu.
6. Pretrunas kartītes iekšienē; padoms, kas maldina; izcēlums nepareizam vārdam.
NEziņo par gaumi, stilu vai „varētu arī citādi” — tikai to, ko lasītājs uzskatītu par kļūdu vai kas maldina. Labāk 10 īstas kļūdas nekā 100 sīkumu. Ja nav pārliecības, liec B.

Rezultāts katrai partijai: `/home/claude/w/rev/k-NN.tsv`, tabulatoru atdalīts, viena kļūda rindā:
`vārds⇥A vai B⇥pilna esošā rinda tieši kā failā (ar marķējumu)⇥pilna ieteiktā rinda (ar marķējumu)⇥iemesls un avots`
A = droša kļūda, B = šaubas. Ja rindu nevar aizstāt vienkārši (piem., virsraksts, trūkst nozīmes), 4. laukā raksti „-” un iemeslā paskaidro.
Beigās pārbaudi ar skriptu, ka katra 3. lauka rinda burtiski ir failā.
Nekādu git komandu, nelieto citus aģentus. Atbildē (līdz 15 rindām): cik kartīšu izlasīts pilnībā, A un B skaits katrā partijā, svarīgākās kļūdas, kas netika pārbaudīts. Esi godīgs, ja ko neizlasīji.
