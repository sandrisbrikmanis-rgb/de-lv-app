# Uzdevums: neatkarīga kļūdu meklēšana spāņu skaidrojošajās kartītēs (latviešu teksts)
Tu šīs kartītes redzi pirmo reizi. Atrodi kļūdas un tikai ZIŅO; kartīšu failos NEKO nelabo.
Faili (tikai lasīt): `/home/claude/sv/courses/es/cards/nozimes/txt/k-NN.txt`. Noteikumi: `cards/nozimes/RULES-nozimes.md` (izlasi pirmos). PONS nozīmes: `cards/nozimes/darbs/k-NN.txt`.
Marķējums: `*spāņu*`, `_latviešu nozīme_`. X skaidrojums, E piemērs, C salīdzinājums, T padoms, I svarīgi, K rakstītāja piezīme. Norma: Spānijas spāņu.

Izlasi KATRU rindu pilnībā (pa ~200 rindām, lai izvade netiktu nogriezta). Katrā kartītē:
1. Virsraksts: vai nozīmes ir īstas un biežas; vai trūkst ļoti biežas nozīmes; vai divas nav gandrīz sinonīmi.
2. Vai katrai virsraksta nozīmei ir piemērs, kas to tiešām rāda.
3. Spāņu teikumi: gramatika, dabiskums, akcenti, ¿ ¡, artikuls un dzimte.
4. Latviešu tulkojums: precīza nozīme (persona, skaitlis, laiks, nekas nav izlaists vai pielikts), locījumi, garumzīmes, komati, dabiska valoda.
5. Faktu apgalvojumi (lietojums, formas, „nesaki …”): vai patiesi. Ja šaubies, pārbaudi tīmeklī (RAE DLE, Fundéu, Vikivārdnīca; līdz 15 vaicājumiem) un ieraksti avotu.
6. Pretrunas kartītes iekšienē, maldinošs padoms, izcēlums nepareizam vārdam.
7. Rakstītāja K rindas: vai piekrīti (arī „IZMEST”). Savu viedokli ieraksti kā B.
Neziņo par gaumi vai stilu, tikai par to, kas ir kļūda vai maldina.

Rezultāts katrai partijai `/home/claude/w/rev/k-NN.tsv`, tabulatoru atdalīts, viena kļūda rindā:
`vārds⇥A vai B⇥pilna esošā rinda tieši kā failā⇥pilna ieteiktā rinda⇥iemesls un avots`
A = droša kļūda, B = šaubas. Ja rindu nevar vienkārši aizstāt, 4. laukā raksti `-`. Beigās ar skriptu pārbaudi, ka katra 3. lauka rinda burtiski ir failā un katrā rindā ir 5 lauki.
Nekādu git komandu, nelieto citus aģentus. Atbildē (līdz 15 rindām): cik kartīšu izlasīts pilnībā, A un B skaits katrā partijā, kas netika pārbaudīts.
