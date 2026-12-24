# Meksikas variants 1 371 skaidrojošajai kartītei (spāņu kurss latviešiem)
Kartītes ir rakstītas Spānijas spāņu valodā. Tev jāatrod vietas, kur MEKSIKĀ (ikdienas, neitrāla valoda) saka citādi, un jāuzraksta Meksikas teksts. Pamata kartītes NEMAINI. Tīmekli un git nelieto, palīgus nelaid, citus failus neaiztiec.

Faili mapē `/home/claude/w/mxk/`: `dNN.txt` — tavas kartītes; `pamati.tsv` — jau apstiprināti vārdu pāri Spānija → Meksika (izlasi visu); `vardi.tsv` — kursa vārdu saraksts ar Meksikas vārdiem (`id es mx veids`; meklē ar grep). Lieto TOS PAŠUS vārdus.

Kartītes lauki: `es` galvenais vārds, `f` formas, `x0…` skaidrojums, `e0…` piemēri (spāniski = latviski), `c0…` salīdzinājums (vārds = nozīme = piemērs – tulkojums), `t0…` padoms, `i0…` svarīgi.

## Ko mainīt
- vosotros, vuestro, os, -áis/-éis, pavēles -ad/-ed/-id → ustedes, su, les/los/se, 3. pers. dsk.
- Spānijas vārdus, ko Meksikā nelieto, kas nozīmē ko citu vai ir rupji: coger (rupjš!) → tomar / agarrar / recoger…, piso → departamento, suelo → piso, móvil → celular, gafas → lentes, billete/entrada → boleto, manzana (kvartāls) → cuadra, conducir → manejar, enfadado → enojado, patata → papa, zumo → jugo, ordenador → computadora, aparcar → estacionar, grifo → llave, tarta → pastel, por la mañana → en la mañana u. c. (sk. pamati.tsv).
- *le* par vīrieti kā tiešo papildinātāju (le vi) → *lo*.
## Ko NEMAINĪT
coche, autobús, tren, bici; saliktā pagātne (he comprado) un pagātnes izvēle; euro, Madride, Spānijas pilsētas un cilvēku vārdi; vārdi, ko Meksikā saprot un lieto, lai gan ir arī cits sinonīms. Neko „neuzlabo”. Ja neesi drošs, ka Meksikā tā nesaka, nemaini un ieraksti šaubās.
**Latviešu tulkojums piemēriem paliek nemainīts** — Meksikas teikumam jānozīmē tieši tas pats.

## Skaidrojumi (x, t, i, c nozīme)
- Ja mainās tikai spāņu vārds vai frāze skaidrojuma tekstā, bet latviešu teikums paliek patiess → rinda `F` (frāze).
- Ja latviešu teksts Meksikā vairs nav patiess (nozīmes Meksikā nav, ir cita, cits vārds) → rinda `T` ar pilnu jaunu latviešu tekstu šim laukam (īss, vienkāršs, pareiza latviešu valoda, „tu”; spāņu vārdus neizcel; „Meksikā” parasti nav jāpiemin, jo lasītājs mācās Meksikas variantu).
- Kartītei Meksikā jāpaliek kartītei par vārdu ar VAIRĀKĀM nozīmēm. Ja viena virsraksta nozīme Meksikā nepastāv, bet paliek vismaz divas → `V` (jauns virsraksts = nozīmes ar „ • ”) + vajadzīgās E/T rindas; piemēra vietā, kas pazūd, uzraksti citu Meksikā derīgu piemēru par atlikušo nozīmi ar latviešu tulkojumu (`N`). Ja paliek tikai viena nozīme vai vārdu Meksikā nelieto (coger, el piso kā dzīvoklis …) un nav citas labas Meksikas nozīmes → `Z` (kartīti Meksikas variantā nerāda). Ja vārdam Meksikā ir cita bieža nozīme (el piso = grīda, stāvs), pārveido ar V + T + N, nevis Z.

## Rezultāts `/home/claude/w/mxk/rNN.tsv` — lauki atdalīti ar TAB, viena rinda = viena izmaiņa
`tips ⇥ id ⇥ es (galvenais vārds, kā failā) ⇥ lauks ⇥ bija ⇥ ir ⇥ iemesls (vārdu pāris „vecais → jaunais”) ⇥ A vai B`
tipi:
- `E` spāņu teksts laukā: `e0` (tikai spāņu teikums), `c1w` (salīdzinājuma vārds), `c1e` (salīdzinājuma piemēra spāņu daļa pirms „ – ”), `es` (galvenais vārds), `f` (visas formas, atdalītas ar „, ”). „bija” un „ir” — PILNS lauks burtu pa burtam.
- `F` lauks `x0`/`t1`/`i0`: „bija” = tikai spāņu frāze burtu pa burtam, kā tekstā; „ir” = jaunā frāze.
- `T` lauks `x0`/`t1`/`i0`/`c1m` (nozīme): „bija” = pilns vecais latviešu teksts, „ir” = pilns jaunais.
- `N` lauks `e2` vai `c1`: jauns piemērs vai salīdzinājums tāpat kā failā (`español = latviski` vai `vārds = nozīme = piemērs – tulkojums`).
- `V` lauks `virsraksts`: vecās → jaunās nozīmes.
- `Z` lauks `kartīte`: „bija” = nozīmes, „ir” = tukšs, iemesls kāpēc.
A = droši Meksikā, B = parasti saka tā, bet saprot arī Spānijas vārdu.
Teikumā nomaini VISU, kas jāmaina, vienā rindā. Pārbaudi dzimtes, artikulu un īpašības vārdu saskaņu (las gafas negras → los lentes negros).
Izlasi KATRU kartīti, ne tikai meklē vārdus. Beigās `python3 /home/claude/w/mxk/parb.py NN` → 0 kļūdu. Atbildi īsi: cik kartīšu skar, cik E/F/T/N/V/Z, šaubas (id un viens teikums).
