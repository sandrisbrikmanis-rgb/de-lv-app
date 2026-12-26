# SK (slovāku) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības slovākiski. Pārbaudi, vai katrs vārds slovāku normā eksistē un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. **WebFetch un pārlūkus NELIETO (tie aptur darbu).** No čaulas tīklā neko nemeklē (www.juls.savba.sk un slovnik.juls.savba.sk automātiskiem rīkiem aizliegti: neapiet). Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/sk/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/sk/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/sk/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/sk.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini). Izlemtie vārdi, ko neaiztikt: ändern = meniť • zmeniť; Drachen = šarkan. Pareizi, lai gan Hunspell nepazīst: budujúca, mobbing, nabíjateľná, nazúvacia, tíšiaci, šľahacia. Stāvus skaita kā briti (prízemie, prvé poschodie).
- Nodarbības `/home/claude/w/tr/sk/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | slovāku`).
- **`python3 /home/claude/w/skv.py [--p] <vārdi>`** (daudz vārdu uzreiz; palaid no `/home/claude/w`; ~10 s): SNK morfoloģiskā datubāze (JÚĽŠ SAV; rakstība, dzimte, visi locījumi; * = ārpus normas vai ar piezīmi, nav automātiska kļūda), Hunspell, slovāku WordNet, sešas Vikivārdnīcas (EN CS DE PL RU FR), sinonīmi. **`skv.py --en <angļu vārds>`**: PONS EN–DE (ko nozīmē angļu vārds) un visi slovāku tulkojumi avotos.
- Skaidrojošās slovāku vārdnīcas NAV pieejamas, tāpēc nozīmei vajag DIVUS avotus, kas saskan. WebSearch (≤30 kopā): JÚĽŠ žurnāli Kultúra slova, Slovenská reč, poradňa; gov.sk, slov-lex.sk, sme.sk, dennikn.sk, pravda.sk. Kas nav divos avotos: neapstiprināts, NEMAINĪT.
- Saraksti `/home/claude/w/sk/` (izlasi VISAS rindas, pa ~150–200 reizē):
  - `L1a-virsraksti.txt`, `L1a-nozimes.txt`, `L1a-nodarbibas.txt`: neviens avots automātiski neapstiprināja (vieta, angļu, slovāku, LV, ko avoti saka par slovāku vārdu, PONS). SVARĪGĀKIE: katram salīdzini nozīmi. Vairums ir pareizi (izteicieni, cits vids).
  - `L1b-*.txt`: apstiprina viens avots. Izlasi visas.
  - `L0-virsraksti.txt`, `L0-nozimes.txt`, `L0-nodarbibas.txt`: apstiprina 2+ avoti. Izlasi ātri.
  - `L3-nav.txt`: vārdi, kuru nav SNK datubāzē (ar Hunspell atbildi). Meklē neesošus, čehiskus un kļūdaini uzrakstītus; angļu piemērus un izrunas pierakstus izlaid.
  - `L6-stils-reti.txt`: reti vārdi vai ar stila atzīmi: vai kartītē tas der.
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo (NAV jāziņo): „znamená” + nominatīvs → akuzatīvs vai pēdiņas; nápoveda → nápoveď; saskaņas un prievārdu locījumu automātiskā pārbaude (tīra).
## Ko meklēt
1. Vārdi, kuru slovāku normā nav; čehismi (kľud, behom, prehlásiť, jednať, obdržať, prevádzať, kludný, dopis, vlak „jazdný poriadok”…) un čehiska nozīme; latviešu, vācu, angļu kalki; rakstība kopā/šķirti, i/y, ä, ô, dĺžne, rytmický zákon.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi; homonīmi; tulkots latviešu, nevis angļu vārds.
3. Gramatika: dzīvie/nedzīvie, vids (dokonavý/nedokonavý), darbības vārda un prievārda locījums, sa/si vieta, svoj, komati.
4. Viens jēdziens — viens vārds kartītē un us-kartītē.
5. Kad atrodi kļūdu, ar grep sameklē to pašu VISOS sk failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visur.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, neko nemini, atstāj). Jaunajam vārdam jābūt SNK datubāzē vai Hunspell un ar pareizo nozīmi divos avotos. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/sk/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- `/home/claude/w/kt/sk/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko tieši avoti saka).
- Nodarbībām `/home/claude/w/kt/sk/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/sk/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/sk/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3 vārdam, kas nav angļu vārds, izrunas pieraksts vai īpašvārds. `apstiprināts` tikai ar īstu avotu (Hunspell IR = „rakstība: Hunspell sk_SK”; Vikivārdnīca, prese, žurnāls: kurš), nevis „izskatās pareizi”.
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/„“ ir pāros.
Atbildē īsi: cik rindu no KATRA saraksta un nodarbībām izlasīts, un cik no tām AR skaidrojumu (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
