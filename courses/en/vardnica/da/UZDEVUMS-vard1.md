# DA (dāņu) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības dāniski (rigsdansk). Pārbaudi, vai katrs vārds eksistē un ir pareizi uzrakstīts, vai dzimte, locījumi un galotnes ir pareizas un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. Raksti latviski.
**WebFetch DRĪKST lietot** (lietotājs atļāvis; ja parādās atļaujas prasījums, gaidi atbildi). Lapas, kas atsaka, ir slēgtas vai prasa cilvēka/pārlūka pārbaudi, NEAPIET (ne ar curl, ne citādi): ņem citu avotu un pieraksti atskaitē, kura lapa. **ordnet.dk (Den Danske Ordbog) atteica: to NEJAUTĀT.** ro.dsn.dk un citas lapas: pa vienai, ar pauzi vismaz 5 s, un tikai tad, ja vietējie rīki nepietiek (2. palīgs lapas NElieto, tās ir tikai tavas). WebSearch ≤20 kopā.
## Kur kas ir (palaid no `/home/claude/w`)
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/da/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/da/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/da/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/da.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini).
- Izlemts, NEAIZTIKT: tærske (b2:441). Stāvi: stueetage / første sal (GB ground floor = stueetage, first floor = første sal).
- **`python3 dav.py [--p] <vārdi>`** (daudz vārdu uzreiz): COR (Dansk Sprognævn, Retskrivningsordbogen 5.1: NORMA rakstībai, dzimtei un formām), COR.EXT (DSL papildu vārdi), dāņu skaidrojumi (COR.SEM + DanNet; „…” = teksts avotā saīsināts; [sprogbrug] = stila ierobežojums, [frekvens] = rets), sešas Vikivārdnīcas. **`dav.py --en <angļu vārds>`**: PONS EN–DE (ko nozīmē angļu vārds) un dāņu tulkojumi avotos. **`python3 kur.py '<regex>'`**: kur vārds ir kursā. „COR: NAV” vēl nav kļūda (saliktenis, atvasinājums).
- Nozīmei vajag DIVUS avotus, kas saskan. Kas nav divos avotos: neapstiprināts, NEMAINĪT.
- Saraksti `/home/claude/w/da/lasit1/` (faili ≤22 KB; lasi pa VIENAM ar `cat`, neapvieno, grep lasīšanas vietā nelieto). Kolonnas: ID, vieta, angļu, dāņu, LV, avoti, skaidrojumi, PONS.
  - `L1a-*`: neviens avots automātiski neapstiprināja. SVARĪGĀKIE. `L1b-*`: apstiprina viens avots. Izlasi visas rindas.
  - **Katrai L1a un L1b rindai spriedums** failā `/home/claude/w/kt/da/vard1-spriedumi/<saraksta fails>.tsv` (piem. `L1a-virsraksti-01.txt.tsv`): `ID<TAB>H|P|N|?` pa rindai katram ID:
    `H` = izlasīji dāņu vārda skaidrojumu (DanNet/COR.SEM vai Vikivārdnīca), un tas TIEŠI satur šo nozīmi (ko nozīmē angļu vārds šajā kartītē; skat. PONS un LV); `P` = nozīme skaidri izriet no daļām vai atvasinājuma, bet nav tieša (izteiciens, saliktenis); `N` = nozīme neatbilst vai ir cita (tad ieteikums vai vard1-nav.tsv); `?` = skaidrojuma nav vai nepietiek. Ja dāņu pusē ir vairāki vārdi ar komatu, `H` tikai tad, ja tas ir VISIEM. Ja sarakstā skaidrojums nogriezts, skaties `dav.py`. Neliec `H` no galvas un neģenerē spriedumus ar skriptu pēc pazīmēm: tikai pēc izlasīta skaidrojuma. Šie spriedumi nonāks lietotāja bibliotēkā.
  - `L6-stils-reti-*`: vārdi, kuru nav COR vai ir tikai COR.EXT, stila atzīmes, salikteņi (daudz pareizu). Izlasi visus: vai saliktenis tiešām rakstāms kopā un ar pareizo savienotāju (-s-, -e-, nekā), vai vārds nav sarunvaloda, neesošs vai norvēģu/zviedru/vācu/angļu kalks. Īpaši: hurtigmad, flaskeøl, rendere, usamarbejdsvillig, mavse, clean, crash, sportsliga, lertavle, kortfarve, pigrokke, cigaretaske, Fladere/Fladest u. c.
  - `/home/claude/w/da/L0-virsraksti.txt`, `L0-nozimes.txt`, `L0-nodarbibas.txt`: apstiprina 2+ avoti; izlasi ātri (pa ~200 rindām).
  - Nodarbības `/home/claude/w/tr/da/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | dāņu`): izlasi VISAS rindas (pa ~200).
- Claude jau izlaboja (NAV jāziņo): 14 lieki komati pirms palīgteikuma kartītēs; k-15:351 „et spa” → „et kursted”. 2. palīgs vienlaikus lasa pilnos teikumus.
## Ko meklēt
1. Vārdi, kuru dāņu valodā nav; norvēģu, zviedru, vācu, angļu, latviešu kalki; kopā/šķirti/ar defisi; savienotājs saliktenī.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi (saraksts NOTEIKUMI.md); homonīmi; tulkots latviešu, nevis angļu vārds; stils.
3. Gramatika: dzimte (en/et) pret artikulu un īpašības vārdu; -t un -e galotnes; noteiktā forma; darbības vārda formas (nutids-r); er/har + divdabis; prievārds.
4. Viens jēdziens — viens vārds kartītē un us-kartītē.
5. Kad atrodi kļūdu, ar `kur.py` sameklē to pašu VISOS da failos (arī locījumus) un iesaki labojumu visur.
Kursā pieņemts (nav kļūda): aiz „betyder”/„er det” violets darbības vārds ar vai bez „at”; kartītēs latīņu termini (verbum, substantiv) un bez „startkomma”, nodarbībās dāņu termini (navneord, kendeord) un AR „startkomma”.
Vietas, kur citās valodās bija kļūdas (pārbaudi): k-02:441, k-05:117, k-21:593, k-04:309, k-13:359, k-14:597, k-19:744, k-21:201; nodarbības 1365, 1407–1409, 1459, 1476 (*the farmer* = bonde pie „zemnieks”; landmand 1399), 1497, 1498, 1700 (*the caretaker* = pedel), 1698, 1841–1896 un 2496 (stāvi), 1947 (*the watch* = rokas pulkstenis).
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos. Jaunajam vārdam jābūt vārdnīcā ar pareizo nozīmi un vēl vienā avotā. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/da/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- Pēc KATRA izlasītā faila rinda žurnālā `/home/claude/w/kt/da/vard1-zurnals.txt`: fails, rindu skaits, apšaubītais vai „nekas”.
- `/home/claude/w/kt/da/vard1/<fails>.tsv` (piem. k-01.tsv), 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko tieši avoti saka).
- Nodarbībām `/home/claude/w/kt/da/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/da/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs (TAB).
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/»« ir pāros un spriedumi ir visiem L1 ID.
Atbildē īsi: cik failu un rindu no KATRA saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji, kurš), spriedumu skaits H/P/N/?, katrs ieteikums vienā rindā, kas jāizlemj, kuras lapas atteica.
