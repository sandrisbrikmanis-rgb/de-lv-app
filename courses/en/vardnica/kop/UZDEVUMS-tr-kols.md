# Turku: lielais burts aiz kola (vācu, spāņu, Meksikas kurss)
TDK likums (Yazım Kılavuzu, „İki nokta”): ja aiz kola ir pilns TEIKUMS, tas sākas ar lielo burtu; uzskaitījums, piemērs, atsevišķs vārds vai vārdkopa bez izteicēja paliek ar mazo.
Fails `/home/claude/w/tr/ck/NN.txt`: rindā ID, TAB, teksta gabals; `¦` rāda vietu tieši aiz kola. Lasi katru failu ar vienu `cat`, KATRU rindu, un izlem par tekstu aiz `¦`:
- **S** = pilns turku teikums (ir izteicējs: darbības vārds, „demektir”, „vardır”, „değildir”, vārds ar izteicēja galotni -dir/-ım/-sın, pavēle, jautājums), kas sākas ar TURKU vārdu → vajag lielo burtu. Arī īsi („araban hazır”, „önce fiil gelir”).
- **neatzīmē**: fragments, uzskaitījums, tulkojums vai nozīme bez izteicēja („açık, berrak”), viens darbības vārds kā nozīme („sonuç çıkarmak”), locījumu rinda.
- **neatzīmē**: teksts sākas ar spāņu vai vācu vārdu, burtu vai galotni („el golpe „darbe” demektir”, „he puesto”, „ñ harfi…”), arī ja pēc tā seko turku teikums.
- **neatzīmē**: turku teikums, kas ir tikai citāta/vārdnīcas daļa pēdiņās vidū vai teikuma turpinājums aiz „yani”, „örneğin” kā vārdkopa.
- Šaubas: `?`.
Izvade `/home/claude/w/tr/ck/out/NN.tsv`: rindās ID TAB S vai ID TAB ? (pārējos neraksti). Pirms raksti, pārliecinies, ka ID ir no šī faila. Izlem lasot, nevis ar skriptu. Repo failus nelabo, git un palīgus nelieto, tīmeklis nav vajadzīgs. Pagaidu failus tikai savā mapē `/home/claude/w/tr/ck/out/`. Gala atbilde līdz 5 rindām latviski: faili, cik rindu izlasīts, cik S, cik ?.
