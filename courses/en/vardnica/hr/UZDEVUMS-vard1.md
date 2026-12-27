# HR (horvātu) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības horvātiski (ijekavica, Horvātijas norma). Pārbaudi, vai katrs vārds horvātu normā eksistē un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto.
**WebFetch DRĪKST lietot** (lietotājs atļāvis 27.12.; ja parādās atļaujas prasījums, gaidi atbildi). Bet lapas, kas atsaka vai prasa pārlūka pārbaudi, NEAPIET (ne ar curl, ne citādi): ņem citu avotu un pieraksti. Vispirms vietējie rīki: visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/hr/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/hr/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/hr/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/hr.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini). Izlemts, neaiztikt: Verdienst = zasluga; pareizi ir arī abažur, ašov, karafa, roštiljada, tostirati, zalistak, blještav, prtljažnik = auto bagāžnieks. Stāvus skaita kā briti (prizemlje, prvi kat).
- Nodarbības `/home/claude/w/tr/hr/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | horvātu`).
- **HJP (Hrvatski jezični portal) = galvenā avots: horvātu skaidrojošā vārdnīca, norma.** Skaidrojums jau ir sarakstos („HJP <pamatforma> = …”). Atzīmes „reg.”, „razg.”, „žarg.”, „zast.”, „jez. knjiž.”, „v.” (skat. pareizo vārdu), „( + srp. )” IR brīdinājums: katru izvērtē. „NAV” vēl nav kļūda (forma, atvasinājums, jauns vārds).
- **`python3 /home/claude/w/hrv.py [--p] <vārdi>`** (daudz vārdu uzreiz; palaid no `/home/claude/w`; ~10 s): hrLex (rakstība, dzimte, locījumi; biežums horvātu/serbu korpusā), HJP, Hunspell, sešas Vikivārdnīcas. **`hrv.py --en <angļu vārds>`**: PONS EN–DE (ko nozīmē angļu vārds) un horvātu tulkojumi avotos. **`python3 hjp.py <vārdi>`** meklē HJP vārdu, kura nav kešā.
- Strīdā par normu: Školski rječnik hrvatskoga jezika (IHJJ), `https://rjecnik.hr/search.php?q=<vārds>` (pa vienam, ar pauzēm; tikai šaubīgiem; ja parādās „One moment, please”, apstājies).
- Nozīmei vajag DIVUS avotus, kas saskan (HJP + Vikivārdnīca vai HJP + PONS angļu vārda nozīme). WebSearch ≤30 kopā (hrt.hr, vecernji.hr, jutarnji.hr, narodne-novine.nn.hr, jezik.hr). Kas nav divos avotos: neapstiprināts, NEMAINĪT.
- Saraksti `/home/claude/w/hr/lasit1/` (faili ≤22 KB; lasi pa VIENAM ar `cat`, neapvieno, grep lasīšanas vietā nelieto). Kolonnas: ID, vieta, angļu, horvātu, LV, avoti, HJP skaidrojums ¦ Vikivārdnīca, PONS (ko nozīmē angļu vārds). EnV, csV, deV, plV, ruV, frV = Vikivārdnīcas:
  - `L1a-*`: neviens avots automātiski neapstiprināja. SVARĪGĀKIE. `L1b-*`: apstiprina viens avots. Izlasi visas rindas.
  - **Katrai L1a un L1b rindai spriedums** failā `/home/claude/w/kt/hr/vard1-spriedumi/<saraksta fails>.tsv`: `ID<TAB>H|P|N|?` pa rindai katram ID:
    `H` = izlasīji HJP skaidrojumu, un tas TIEŠI satur šo nozīmi (to, ko nozīmē angļu vārds šajā kartītē; skat. PONS un LV); `P` = nozīme skaidri izriet no HJP daļām, bet nav tieša (izteiciens, cits vids, atvasinājums); `N` = nozīme HJP neatbilst vai ir cita (tad ieteikums vai vard1-nav.tsv); `?` = HJP skaidrojuma nav, ir apgriezts vai nepietiek. Ja horvātu pusē ir vairāki vārdi ar komatu, `H` tikai tad, ja HJP to rāda VISIEM. Neliec `H` no galvas: tikai pēc redzamā skaidrojuma. Šie spriedumi nonāks lietotāja bibliotēkā.
  - `L6-stils-reti-*`: serbismi, HJP NAV, stila atzīmes, reti vārdi. Izlasi visus.
  - `/home/claude/w/hr/L0-*.txt`: apstiprina 2+ avoti; izlasi ātri. `/home/claude/w/hr/L3-nav.txt`: nav hrLex; meklē neesošus un kļūdaini uzrakstītus, angļu piemērus un izrunas pierakstus izlaid.
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo (NAV jāziņo): „znači” + nominatīvs → akuzatīvs vai pēdiņas; saskaņas, prievārdu un skaitļu automātiskā pārbaude (tīra). 2. palīgs vienlaikus lasa pilnos teikumus.
## Ko meklēt
1. Vārdi, kuru horvātu normā nav; serbismi un ekavica (hiljada, voz, hleb, nedelja, sedmica, tačno, ko, šta, uopšte, sprat, makaze, kašika, supa; -ovati/-isati, kur horvātiski -irati); latviešu, krievu, vācu, angļu kalki; rakstība kopā/šķirti/ar defisi, „ne” kopā vai šķirti, č/ć, dž/đ, ije/je.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi; homonīmi; tulkots latviešu, nevis angļu vārds.
3. Gramatika: dzīvie/nedzīvie, vids (svršeni/nesvršeni), rekcija, enklītiku vieta, svoj, infinitīvs nevis „da + prezent”, futūrs „pisat ću” (bet „doći ću”), komati, vienam svešam Vi/Vas/Vam.
4. Viens jēdziens — viens vārds kartītē un us-kartītē.
5. Kad atrodi kļūdu, ar grep sameklē to pašu VISOS hr failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visur.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums). Jaunajam vārdam jābūt HJP ar pareizo nozīmi un vēl vienā avotā. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/hr/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- Pēc KATRA izlasītā faila rinda žurnālā `/home/claude/w/kt/hr/vard1-zurnals.txt`: fails, rindu skaits, apšaubītais vai „nekas”.
- `/home/claude/w/kt/hr/vard1/<fails>.tsv` (piem. k-01.tsv), 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko tieši avoti saka).
- Nodarbībām `/home/claude/w/kt/hr/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/hr/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/hr/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3 vārdam, kas nav angļu vārds, izrunas pieraksts vai īpašvārds. `apstiprināts` tikai ar īstu avotu (Hunspell IR = „rakstība: Hunspell hr_HR”; HJP, Vikivārdnīca, prese: kurš), nevis „izskatās pareizi”.
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/„” ir pāros un spriedumi ir visiem L1 ID.
Atbildē īsi: cik failu un rindu no KATRA saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji, kurš), spriedumu skaits H/P/N/?, cik A/B, kas jāizlemj.
