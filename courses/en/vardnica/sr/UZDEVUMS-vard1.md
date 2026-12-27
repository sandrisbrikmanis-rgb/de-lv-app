# SR (serbu) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības serbiski (LATĪŅU raksts, ekavica). Pārbaudi, vai katrs vārds serbu normā eksistē un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. WebFetch drīkst lietot un prasīt atļauju (lietotājs 27.12.); pārlūkus nelieto. Serbu skaidrojošās vārdnīcas (raskovnik.org, srpskirecnik.com, rsjp.rs, vokabular.org, jezikoslovac.com) no šejienes nav pieejamas: neapiet. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/sr/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/sr/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/sr/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/sr.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini). Izlemts, neaiztikt: ändern = menjati • promeniti; proračun, zrak = stars, vlakno, zastupnik, tiskanje ir pareizi. Stāvus skaita kā briti (prizemlje, prvi sprat).
- Nodarbības `/home/claude/w/tr/sr/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | serbu`).
- **`python3 /home/claude/w/srv.py [--p] <vārdi>`** (daudz vārdu uzreiz; palaid no `/home/claude/w`; ~14 s): srLex (rakstība, dzimte, locījumi; biežums serbu un horvātu korpusā: ja horvātu ir daudzkārt lielāks, iespējams horvātisms; korpusa vārdnīca, tā nav norma), Hunspell sr-Latn, sešas Vikivārdnīcas. **`srv.py --en <angļu vārds>`**: PONS EN–DE (ko nozīmē angļu vārds) un serbu tulkojumi avotos ([hr], [bs] = horvātu, bosniešu).
- **`python3 /home/claude/w/hjp.py <vārdi>`** (HJP, horvātu norma, nozīmes skaidrojums; tikai šaubīgajiem, ≤150 vārdi). HJP atzīmes „( + srp. )”, „reg.”, „ekspr.” vai „NAV” serbu vārdam NAV kļūda.
- Nozīmei vajag DIVUS avotus, kas saskan. WebSearch ≤30 kopā (politika.rs, rts.rs, danas.rs, gov.rs, Matica srpska). Kas nav divos avotos: neapstiprināts, NEMAINĪT.
- Saraksti `/home/claude/w/sr/lasit1/` (faili ≤22 KB; lasi pa VIENAM ar `cat`, neapvieno, grep lasīšanas vietā nelieto). Kolonnas: vieta, angļu, serbu, LV, avoti, ko avoti saka par serbu vārdu, PONS. EnV, csV, deV, plV, ruV, frV = Vikivārdnīcas:
  - `L1a-*`: neviens avots automātiski neapstiprināja. SVARĪGĀKIE: katram salīdzini nozīmi. Vairums ir pareizi (izteicieni, cits vids).
  - `L1b-*`: apstiprina viens avots. Izlasi visas.
  - `L6-stils-reti-*`: horvātismi, reti vai ar stila atzīmi (pamatforma dažkārt horvātu, bet kursā serbu forma: ko/tko, sto/stol; tas nav nekas).
  - `/home/claude/w/sr/L0-*.txt`: apstiprina 2+ avoti; izlasi ātri. `/home/claude/w/sr/L3-nav.txt`: nav srLex; meklē neesošus un kļūdaini uzrakstītus, angļu piemērus un izrunas pierakstus izlaid.
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo (NAV jāziņo): „znači” + nominatīvs → akuzatīvs vai pēdiņas; saskaņas, prievārdu un skaitļu locījumu automātiskā pārbaude (tīra).
## Ko meklēt
1. Vārdi, kuru serbu normā nav; horvātismi (kruh, vlak, tjedan, tisuća, točno, tko, uopće, vlastiti „-irati” u. c.) un ijekavica; latviešu, krievu, vācu, angļu kalki; rakstība kopā/šķirti/ar defisi (Pravopis Matice srpske 2010), „ne” kopā vai šķirti, č/ć, dž/đ.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi; homonīmi; tulkots latviešu, nevis angļu vārds.
3. Gramatika: dzīvie/nedzīvie, vids (svršeni/nesvršeni), darbības vārda un prievārda locījums, enklītiku vieta (sam, se, ga, je), svoj, „da + prezent”, futūrs „pisaću”, komati.
4. Viens jēdziens — viens vārds kartītē un us-kartītē.
5. Kad atrodi kļūdu, ar grep sameklē to pašu VISOS sr failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visur.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums). Jaunajam vārdam jābūt srLex vai Hunspell un ar pareizo nozīmi divos avotos. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/sr/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- Pēc KATRA izlasītā faila rinda žurnālā `/home/claude/w/kt/sr/vard1-zurnals.txt`: fails, rindu skaits, apšaubītais vai „nekas”.
- `/home/claude/w/kt/sr/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko tieši avoti saka).
- Nodarbībām `/home/claude/w/kt/sr/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/sr/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/sr/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3 vārdam, kas nav angļu vārds, izrunas pieraksts vai īpašvārds. `apstiprināts` tikai ar īstu avotu (Hunspell IR = „rakstība: Hunspell sr-Latn”; Vikivārdnīca, HJP, prese: kurš), nevis „izskatās pareizi”.
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/„” ir pāros.
Atbildē īsi: cik failu un rindu no KATRA saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji, kurš), cik A/B, kas jāizlemj.
