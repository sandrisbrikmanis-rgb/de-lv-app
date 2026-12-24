# Krāsu zīmju likšana (latviešu teksts paliek burtu pa burtam)
Fails `/home/claude/w/mxt/mN.txt`: `# spāņu vārds | nozīmes | formas`, tad rindas `nr ⇥ veids ⇥ teksts`. Uzraksti `/home/claude/w/mxt/aN.txt` ar tām pašām rindām `nr ⇥ veids ⇥ teksts ar zīmēm` (bez # rindām). Tekstu citādi NEMAINI.
- `*…*` = zils = spāņu vārds vai frāze. `_…_` = violets = kartītes vārda nozīme latviski, tādā formā kā tekstā, vesels vārds vai vārdi.
- Veids S (skaidrojums, latviski ar spāņu vārdiem): KATRS spāņu vārds vai frāze zils (arī kartītes vārds pats, piemēri, citi spāņu vārdi); iekavas, pieturzīmes un domuzīmes ārpus zīmēm; daudzpunktu neietver. Spāņu paraugus pēdiņās „…”, kas ir NEPAREIZI, atstāj bez krāsas. Violets: vārdi, kas ir kartītes vārda nozīmes (no virsraksta, jebkurā locījumā); vārdu, kam vajag CITU spāņu vārdu, violetu neliek („Pastmarka ir *el timbre*”: pastmarka bez krāsas). Violetā var nebūt.
- Veids E (`spāniski = latviski`): spāņu pusē tieši kartītes vārds zils (tā forma teikumā, bez artikula; atgriezeniskam arī *me … levanto*, ja kopā), latviešu pusē tā tulkojums violets. Abās pusēs vismaz viens.
- Veids Z (tikai spāņu teikums): zils kartītes vārds tā formā.
Paraugi:
`X Galvenā doma: *cortar* ir _griezt_ ar nazi vai šķērēm, bet arī _atslēgt_ ūdeni.`
`T Skaties, kas ir aiz darbības vārda: *cortar el pan* — _griezt_ maizi, *cortar la luz* — _atslēgt_ strāvu.`
`I Kad pats izslēdz lampu, saka *apagar la luz*. *Cortar la luz* nozīmē, ka strāvu _atslēdz_ visai mājai.`
`E ¿Me *cortas* un trozo de pan? = Vai _nogriezīsi_ man gabaliņu maizes?`
Raksti pats, neizmanto skriptu marķēšanai. Beigās palaid `python3 /home/claude/w/mxt/akcp.py N` → 0 kļūdu. Tīmekli un git nelieto, palīgus nelaid. Atbildi vienā teikumā.
