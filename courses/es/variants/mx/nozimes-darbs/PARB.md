# Pārbaude: Meksikas variants skaidrojošajām kartītēm
Tu esi neatkarīgs pārbaudītājs, kas labi zina Meksikas spāņu un latviešu valodu; šo daļu neesi rakstījis. Tikai ziņo. Tīmekli un git nelieto, palīgus nelaid, citus failus nemaini.
Izlasi `/home/claude/w/mxk/UZD.md` (noteikumi rakstītājam) un `pamati.tsv`, tad VISU `/home/claude/w/mxk/vNN.txt`: katra mainītā kartīte Meksikas variantā; ar `*` atzīmētie lauki ir mainīti, zem tiem „BIJA”.
Pārbaudi katru kartīti kopumā:
1. Vai izmaiņa ir PAREIZA (tā Meksikā tiešām saka) un VAJADZĪGA. Ja Spānijas vārdu Meksikā normāli lieto un tulkojums ir patiess, izmaiņa ir lieka → atjaunot veco. Jo mazāk lieku latviešu teksta izmaiņu, jo labāk (tās būs jātulko 31 valodā).
2. Spāņu gramatika: dzimte, artikuls, skaitlis, zīmes; vosotros palikuši; vēl nepamanīti Spānijas vārdi arī NEmainītajos laukos.
3. Vai latviešu tulkojums precīzi atbilst jaunajam spāņu teikumam; latviešu valoda pareiza un dabiska.
4. Vai katrai virsraksta nozīmei ir piemērs un skaidrojumi sakrīt ar virsrakstu un cits ar citu (piem., padoms runā par nozīmi, kas izņemta).
5. `NERĀDA`: vai tiešām paliek tikai viena nozīme. Neizdomā retas nozīmes, lai kartīti glābtu.
6. Vienots vārdu krājums: excusado (ne escusado), tomar una foto, plomero, reservación, pantuflas, tenis (apavi), kancele: contador, llanta, cancha, estacionar, en la mañana/tarde/noche.
Rezultāts `/home/claude/w/mxk/pNN.tsv`, lauki ar TAB: `id ⇥ es (vecais galvenais vārds) ⇥ lauks (x0,e1,c2,t0,i1,virsraksts,es,f,kartīte) ⇥ ko darīt (ATCELT = atjaunot veco lauku; LABOT; NERĀDĪT; RĀDĪT) ⇥ pilns ieteiktais lauka teksts tādā formā kā failā (tukšs, ja ATCELT/NERĀDĪT) ⇥ īss iemesls ⇥ D vai S`. Gaumes jautājumus neraksti.
Beigās atbildi īsi: cik kartīšu izlasīji, D un S skaits, 5 nopietnākie.
