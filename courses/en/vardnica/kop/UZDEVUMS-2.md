# Otrā lasīšana — 2. palīgs (tu NEesi autors)
Angļu kursa kartītes un nodarbības valodā `<l>` (valodas kods un tava daļa ir ziņā). Vajag ĪSTU lasīšanu rindu pa rindai. Tikai ziņo; repo failus NELABO, git nelieto, citus palīgus nesauc. Raksti latviski.
**Vispirms izlasi:** `/home/claude/w/kop/val/<l>.md`, `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md`.
## Kārtība (obligāti)
- Lasi `/home/claude/w/<l>/lasit2/<daļa>/` failus pēc kārtas: **viens fails = viena ziņa ar vienu `cat`** (≤22 KB), tad uzreiz žurnāla rinda un atzīmes, tad nākamais. Neapvieno, grep lasīšanas vietā nelieto, žurnālu uz priekšu neraksti.
- Žurnāls `/home/claude/w/kt/<l>/2/zurnals-<daļa>.txt`: fails, pirmā un pēdējā vieta, apšaubītais vai „nekas”. Žurnāla rindu un atzīmes vari rakstīt vienā Bash izsaukumā kopā ar nākamā faila `cat`.
- Lasīšanas kopijā ir vairākas APZINĀTI ieliktas kontroles kļūdas; ja atrastas mazāk par 80 %, viss jālasa vēlreiz. Ziņo par to, ko redzi lasāmajā failā, arī ja repo failā ir citādi.
## Failu veidi
- `teikumi`: `vieta E|C [kartīte] angļu → tulkojums`. Vai tulkojums nozīmē to pašu, ko ANGĻU teikums (laiks, skaitlis, persona, noliegums, izlaists, pielikts vai aizstāts vārds)? C: vai nozīme kreisajā pusē atbilst angļu vārdam?
- `skaidrojumi`: `##` virsraksta nozīmes, X skaidrojumi, T padomi, I piezīmes: valodas kļūdas; nepatiess apgalvojums par angļu vai šo valodu.
- `nodarbibas`: `nod:nr | angļu | latviešu | tulkojums`.
## Ko meklēt (DROŠAS kļūdas)
Katrā rindā pa vārdam: artikuls ↔ dzimte ↔ īpašības vārda galotne; skaitlis; locījums un rekcija; darbības vārda persona, laiks, veids; vietniekvārdi; prievārdi; vārdu kārta; kopā, šķirti vai ar defisi; komati pēc šīs valodas normas; diakritika; neesošs vārds; kalks no latviešu, angļu, krievu vai vācu valodas; viltus draugs; aprauts teikums; angļu teikumam neatbilstoša nozīme.
Kursa likumi (NOTEIKUMI.md) nav kļūda. Divas normā atļautas formas nav kļūda. Gaumes dēļ neko nemaini; bet katru drošu kļūdu ziņo un to pašu sameklē visur ar `--kur`.
Vietas, kur citās valodās bija kļūdas: k-02:441, k-04:309, k-05:117, k-13:359, k-14:597, k-15:104, k-19:744, k-20:220, k-21:201, k-21:593; nodarbības 1365, 1407–1409, 1459, 1476, 1497, 1498, 1698, 1700, 1841–1896, 1947, 2496.
## Rīki (no `/home/claude/w`)
`python3 kop/v.py <l> <vārdi>` (rakstība, normas vārdnīca, skaidrojumi), `--en <angļu vārds>`, `--kur '<regex>'`, `--sk k-05:117` (visa kartīte ar avotu). WebSearch un WebFetch drīkst (WebSearch ≤10); lapu, kas atsaka vai prasa cilvēka pārbaudi, neapiet. Nozīmes maiņai vajag divus avotus; vārdu bez avota nemaini, raksti jautājumos.
## Izvade
`/home/claude/w/kt/<l>/2/atzimes-<daļa>.tsv`, 5 lauki ar TAB: vieta, A (droša) | B (uzlabojums), aizstājamais teksts BURTISKI kā lasāmajā failā (pietiekami garš, lai rindā ir vienreiz; ar `_`, ja tur ir), labotais teksts, iemesls latviski + likums vai avots. Šaubas bez avota: `jautajumi-<daļa>.tsv`. Atbildē ĪSI: izlasītie faili (godīgi, kuri ne), A/B skaits. Atzīmes atbildē neatkārto.
## Tīmekļa atļaujas (lietotājs 29.12. 10:35; attiecas TIKAI uz tulkošanu un tulkojumu pārbaudi)
1. Visus tulkošanai un pārbaudei vajadzīgos avotus (vārdnīcas, valsts valodas iestādes, prese) atvērt un lasīt uzreiz, sarunā par to nejautājot. Vajadzīgu avotu NEIZLAIST tikai tāpēc, ka varētu parādīties atļaujas logs.
2. Vispirms bezlīmita avoti un WebSearch; ar WebFetch pēc iespējas ņemt adreses no meklēšanas rezultātiem. Vārdnīcas vārda lapas adresi pēc zināma parauga drīkst veidot; citas adreses neminēt.
3. Ja lietotne logu tomēr parāda, to izlemj lietotājs. Kamēr gaida, darīt pārējo. Ja viņš atsaka, ņemt citu avotu.
4. Lapas, kas automātiskiem rīkiem aizliegtas, bloķē vai prasa cilvēka pārbaudi, neapiet. Ja cita avota nav, vārds paliek „neapstiprināts” un netiek mainīts.
5. Citiem darbiem (kods, publicēšana, e-pasts, maksājumi, dzēšana) šis noteikums neder.

**Gala atbilde: ne garāka par 6 rindām. Tīmekļa atļaujas logu negaidi: ja lapa uzreiz neatveras, ņem citu avotu.**
