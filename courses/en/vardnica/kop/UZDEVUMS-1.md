# Vārdnīcas pārbaude — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības valodā `<l>` (valodas kods un tava daļa ir ziņā). Pārbaudi: vai katrs vārds eksistē un pareizi uzrakstīts, vai dzimte, locījumi un galotnes pareizas un vai NOZĪME atbilst ANGĻU vārdam. Repo failus NELABO, git nelieto, citus palīgus nesauc. Raksti latviski.
**Vispirms izlasi:** `/home/claude/w/kop/val/<l>.md` (šīs valodas avoti un likumi), `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` un `/home/claude/de-lv-app/courses/en/cards/RULES-tulkosana.md`.
**Internets: WebSearch un WebFetch DRĪKST lietot** (WebSearch ≤15, starp vienas lapas lasījumiem ≥5 s). Lapu, kas atsaka, ir slēgta vai prasa cilvēka pārbaudi, NEAPIET ar citu rīku: ņem citu avotu un pieraksti atskaitē. Normas vārdnīcu, ko lasa `kop/net.py` (sk. val/<l>.md), nelasi: tā jau nāk kešā.
## Rīki (no `/home/claude/w`)
- `python3 kop/v.py <l> <vārdi>`: rakstības avoti, pamatformas, normas vārdnīca (kešs), Vikivārdnīcu skaidrojumi, biežums, lietotāja vārdnīca (es, it, gr, pl, tr). `--en <angļu vārds>`: PONS EN–DE un tulkojumi avotos. `--kur '<regex>'`: kur kursā. `--sk k-05:117`: rinda ar visu kartīti, angļu un latviešu avotu.
- „NEVIENĀ bezsaistes avotā” vēl nav kļūda (saliktenis, atvasinājums, īpašvārds, izrunas pieraksts).
- Agrāk izlemtais (bez jauna avota nemaini): `grep` pēc rindas `/home/claude/de-lv-app/courses/en/cards/tulk/parbaude/<l>/*.tsv` un `/home/claude/de-lv-app/courses/en/lessons/i18n/parbaude/<l>.tsv`; lietotāja izlemtie vārdi `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/00 Izlemtie vardi.tsv`.
## Ko lasīt (`/home/claude/w/<l>/lasit1/`, faili pa VIENAM ar `cat`, neapvieno, grep lasīšanas vietā nelieto)
- `L1a-*`: nozīmi neviens avots automātiski neapstiprināja (svarīgākie; daudz pareizu izteicienu). `L1b-*`: viens avots. Kolonnas: ID, vieta, angļu, tulkojums, latviešu, avoti, skaidrojumi, PONS.
- **Katrai L1a un L1b rindai spriedums** `/home/claude/w/kt/<l>/spriedumi/<faila vārds>.tsv`: `ID<TAB>H|P|N|?`. `H` = izlasīji vārda skaidrojumu, un tas TIEŠI satur šo nozīmi; `P` = nozīme skaidri izriet no daļām (izteiciens, saliktenis), bet nav tieša; `N` = neatbilst (tad ieteikums vai nav.tsv); `?` = skaidrojuma nav vai nepietiek. Neģenerē spriedumus ar skriptu un neliec H no galvas: tie nonāks lietotāja bibliotēkā.
- `L6-*`: vārdi bez rakstības avota, reti salikteņi, stila atzīmes. Vai vārds eksistē, ir pareizi salikts (kopā, šķirti, defise, savienotājs), nav sarunvaloda vai kalks?
- `/home/claude/w/<l>/gram.txt` (ja ir): automātiskas saskaņas norādes, ap 95 % ir viltus trauksmes. Pārskati un ziņo tikai īstās kļūdas.
## Ko meklēt
Neesoši vārdi; kaimiņvalodu, angļu, latviešu, krievu un vācu kalki; vārds ar CITU nozīmi (viltus draugi, homonīmi); tulkots latviešu, nevis angļu vārds; nepareizs stils; dzimte pret artikulu un īpašības vārdu; rekcija. Kad atrodi kļūdu, ar `--kur` sameklē to pašu VISOS failos un iesaki labojumu visur, arī us- failos.
Nozīmes maiņai vajag DIVUS avotus, kas saskan. Vārdu bez avota NEMAINI: raksti nav.tsv. Divas normā atļautas formas NAV kļūda. Gaumes dēļ nemaini, ieteikumus skaita dēļ neizdomā. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu; kļūdas avotā: `/home/claude/w/kt/<l>/avota-kludas.txt`.
## Izvade (mape `/home/claude/w/kt/<l>/1/`; raksti darba gaitā)
- `zurnals-<daļa>.txt`: pēc KATRA faila rinda: fails, rindu skaits, apšaubītais vai „nekas”.
- `ieteikumi-<daļa>.tsv`, 5 lauki ar TAB: vieta (`k-05:117` vai `nod:1365`), A (droša kļūda) | B (uzlabojums), aizstājamais teksts BURTISKI no rindas (pietiekami garš, lai rindā ir vienreiz; ar `_`, ja tur ir), jaunais teksts, iemesls latviski + avots (ko tieši avots saka).
- `nav-<daļa>.tsv`: vārds, vieta, kāpēc neskaidrs.
Beigās ar skriptu pārbaudi, ka 3. lauks ir norādītajā rindā un spriedumi ir visiem ID. Atbildē ĪSI: cik failu un rindu izlasīts (godīgi, ja ko neizlasīji, kurš), spriedumu skaits H/P/N/?, ieteikumu skaits A/B, kuras lapas atteica. Ieteikumus atbildē neatkārto (tie ir failā).
## Tīmekļa atļaujas (lietotājs 29.12. 10:35; attiecas TIKAI uz tulkošanu un tulkojumu pārbaudi)
1. Visus tulkošanai un pārbaudei vajadzīgos avotus (vārdnīcas, valsts valodas iestādes, prese) atvērt un lasīt uzreiz, sarunā par to nejautājot. Vajadzīgu avotu NEIZLAIST tikai tāpēc, ka varētu parādīties atļaujas logs.
2. Vispirms bezlīmita avoti un WebSearch; ar WebFetch pēc iespējas ņemt adreses no meklēšanas rezultātiem. Vārdnīcas vārda lapas adresi pēc zināma parauga drīkst veidot; citas adreses neminēt.
3. Ja lietotne logu tomēr parāda, to izlemj lietotājs. Kamēr gaida, darīt pārējo. Ja viņš atsaka, ņemt citu avotu.
4. Lapas, kas automātiskiem rīkiem aizliegtas, bloķē vai prasa cilvēka pārbaudi, neapiet. Ja cita avota nav, vārds paliek „neapstiprināts” un netiek mainīts.
5. Citiem darbiem (kods, publicēšana, e-pasts, maksājumi, dzēšana) šis noteikums neder.

**Gala atbilde: ne garāka par 6 rindām. Tīmekļa atļaujas logu negaidi: ja lapa uzreiz neatveras, ņem citu avotu.**
