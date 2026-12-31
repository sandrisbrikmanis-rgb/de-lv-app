# Português (Brasil) vācu kursam (kods `br`) — darba faili
Lietotāja uzdevums 2026-12-30. `br` ir pilnvērtīga dzimtā valoda blakus `pt` (Portugāle), kas paliek neskarta. Darba versijā vēl NAV ieslēgta (6. posms).
- `vardi.tsv` — 1. posms (2026-12-31), 9 995 vārdi: `id, level, de, glosa`. `id` = vieta līmeņa failā (`a1:0` = `data/a1.js` 1. vārds). Secība tāda pati kā `data/`.
- `pamanits-avotos.tsv` — palīgu piezīmes: šaubīgi brazīliešu vārdi un iespējamas kļūdas LV/EN/ES/PT glosās. Kolonna `vesture` rāda, kur vārds jau izskatīts (94 no 103 avotu piezīmju vārdiem jau bija; lietotājs 2026-12-31: vairs nejautāt). Nav labotas.
- `kartites/<līmenis>.txt` — 2. posms (2026-12-31), 803 skaidrojošās kartītes, tikai brazīliešu teksts: `### id | vācu vārds`, tad T = tulkojums, S = skaidrojums, P = piemēri, C = salīdzinājums (nozīme | piemērs), I = padoms, B = svarīgi; `_violets_`. `kartites.js` saliek pilnas kartītes: vācu tekstu un zilo/zaļo krāsu ņem no `data/pt`; ja rinda trūkst vai ir lieka, apstājas.
- `kartites-piezimes.tsv` — tulkotāju piezīmes par kartītēm (avotu vietas vārdnīcā vēl nav pārbaudītas un nav labotas).
- 2. posma gaita: seši tulkotāji, seši citi pārskatītāji (42 no 42 tīšām kļūdām; 18 īstas atzīmes, visas izlabotas), gala lēmumi Claude; Claude pats lasīja izlasi (ap 50 kartīšu). du = você, ihr = vocês, Sie = o senhor / a senhora; Perfekt paliek „Perfekt” (Brazīlijā „pretérito perfeito composto” ir cits laiks), Umlaut = trema.
- `NOTEIKUMI.md` — valodas noteikumi (tie paši kā angļu un spāņu kursā).
- Gaita: melnraksts no angļu un spāņu kursa `br`; pieci tulkotāji izlasīja visu pret vācu vārdu, pieci citi pārskatīja (37 no 37 tīšām kļūdām atrastas), gala lēmumi Claude. A1 un A2 Claude izlasīja arī pats.
- Avoti: Michaelis, Dicio (tikai šaubīgie vārdi, pa vienam), Hunspell pt_BR, Vikivārdnīca. Aulete un academia.org.br (VOLP) NELIETOT: noteikumi vai robots to aizliedz.
- Lēmumi: Krüppel = aleijado (pejorativo); taubstumm = surdo-mudo (em desuso); duzen = tratar informalmente • tratar por tu; Advento ar lielo burtu; Dosenmilch = leite evaporado.
- Atlicis: 3. teikumi, 4. darbības vārdi, 5. kurss, 6. pārbaude un ieslēgšana.
