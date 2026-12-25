# IS (islandiešu) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības islandiski. Pārbaudi, vai katrs vārds islandiešu literārajā valodā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/is/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/is/NOTEIKUMI.md`. Agrāk izlemtais (pārbaužu žurnāli `…/cards/tulk/parbaude/is/*.tsv`): ar grep paskaties, vai par šo rindu jau lemts; to bez jauna avota nemaini.
- Nodarbības `/home/claude/w/tr/is/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | islandiešu`).
- **`python3 /home/claude/w/bin.py [--f] <vārdi>`**: BÍN (rakstība, dzimte, normas atzīme, --f visi locījumi), lietotāja vārdnīca IS→DE un DE→IS, Vikivārdnīca (palīgs), subtitru biežums. BÍN nozīmi NEDOD; „MINĒJUMS” = šķirkļa nav, tikai salikteņa minējums.
- `python3 /home/claude/w/citas.py <angļu vai vācu vārds>`: PONS EN→DE, tad DE→IS (angļu vārds → vācu → islandiešu).
- Ja tur nav: WebSearch (≤40 kopā): is.wikipedia, althingi.is, stjornarradid.is, heilsuvera.is, visir.is, mbl.is u. c. **Nelietot un neapiet:** islenskordabok.arnastofnun.is, malid.is, snara.is (automātiskiem rīkiem aizliegts). bin.arnastofnun.is API tikai atsevišķiem vārdiem.
- Saraksti `/home/claude/w/is/` (izlasi VISAS rindas, pa ~200 reizē):
  - `L1-virsraksti.txt` (651) virsraksta nozīmes, ko programma pret vārdnīcu nevarēja apstiprināt: vieta, angļu, islandiešu, LV, vārdnīca. Vairums ir pareizi.
  - `L2-violetie.txt` (590) piemēri, kur violetais nav virsraksta vārds: vai tā ir angļu vārda nozīme un vai teikums atbilst angļu teikumam.
  - `L2c-nozimes.txt` (183) C rindu nozīmes, kas neapstiprinājās.
  - `L3-nav.txt` (550) vārdi, kuru BÍN NAV (salikteņi, angļu vārdi, izrunas pieraksti).
  - `L4-norma.txt` (53) vārdi, kam BÍN ir normas atzīme (4 = nepareiza rakstība, 2 = otršķirīgs).
  - `L4-saskana.txt`, `L5-prievardi.txt`, `L6-predikats.txt`: dzimtes, locījuma un rekcijas aizdomas (vairums troksnis; Claude tās jau caurskatīja un kļūdu neredzēja, pārlasi ātri).
## Ko meklēt
1. Nozīmes kļūdas: viltus draugi, homonīmi, cita vārda nozīme; tulkots latviešu, nevis angļu vārds.
2. Neesoši vārdi, nepareiza rakstība, dzimte, daudzskaitlis, noteiktā forma, stiprā/vājā locīšana, darbības vārda un prievārda rekcija (þolfall, þágufall, eignarfall).
3. Norvēģu/dāņu/vācu/angļu vārdi islandiešu vietā, izdomāti salikteņi, ja ir cits parasts vārds.
4. Viens jēdziens — viens vārds kartītē un us-kartītē. Ja abas formas vārdnīcā ir un juceklis nerodas, NEMAINI.
5. BÍN atzīme 4 rakstību (kótiletta → kóteletta, pýramídi → píramídi, pítsa → pitsa, maríjúana → marijúana, rúnnstykki → rúnstykki, sentímetri → sentimetri, kúrena → kúrenna, internet, chilipipar) Claude ieliks pats ar skriptu: tās NERAKSTI, bet pasaki, ja kādai redzi šķērsli.
6. Pārbaudi noteikti: miðavörður (conductor), klukkustundavísir (BÍN ir stundavísir), hjarðflauta (BÍN ir hjarðpípa), leikstía/leikgrind (playpen), járnbrautarþverun (level crossing), gegnumferð/gegnumferðaráritun (transit), peð (counter = spēles kauliņš), markaðshátíð (fair), blómadropar/dropar (essence), þeytiundinn, límónusaft/ávaxtasaft (cordial), tilraunaflaska (flask), karlbýfluga (drone), tengiskaut (terminal), refasmáraspírur, bakkalár, útsetja fyrir (expose), múrhúðaður (plaster), sólflúra (sole), múrsvölungur (swift), húsgagnasett, vinnusloppur (overall), fiskitorfa (shoal), hengiskraut (charm), eftirseta (detention), veiðibúnaður (tackle).
7. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu visos is failos (k-, us-, paraugs, nodarbībās) un iesaki labojumu visās vietās ar saskaņotu dzimti un locījumu; virsraksta vārdu mainot, labo to visā kartītē un us-kartītē.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, atstāj). Caurskatāms saliktenis no BÍN vārdiem nav kļūda. Jaunajam vārdam jābūt atrastam vārdnīcā vai valsts/preses avotā ar pareizo nozīmi. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā pieraksti `/home/claude/w/kt/is/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/is/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (kura vārdnīca un ko tā saka; saite presei). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/is/vard1-nod.tsv`, 4 lauki: nr, esošais islandiešu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/is/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs — ko avoti neapstiprina.
- `/home/claude/w/kt/is/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — KATRAM īstam islandiešu vārdam no L3 (salikteņiem bez BÍN šķirkļa: apstiprināts tikai ar ārēju avotu — IS–DE vārdnīca, prese, valsts lapa; citādi `neapstiprināts` ar piezīmi „caurskatāms saliktenis no BÍN vārdiem X+Y”). Īpašvārdiem avots „īpašvārds”. Angļu vārdus un izrunas pierakstus izlaid.
- Raksti failus pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*` skaits pāra un A/B lauks ir A vai B.
Atbildē īsi: cik rindu no katra saraksta izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
