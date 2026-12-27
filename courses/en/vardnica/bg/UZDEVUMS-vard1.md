# BG (bulgāru) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības bulgāriski (mūsdienu literārā valoda). Pārbaudi, vai katrs vārds eksistē un ir pareizi uzrakstīts, vai dzimte un galotnes ir pareizas un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto.
**WebFetch DRĪKST lietot** (lietotājs atļāvis; ja parādās atļaujas prasījums, gaidi atbildi). Lapas, kas atsaka, ir slēgtas vai prasa cilvēka/pārlūka pārbaudi, NEAPIET (ne ar curl, ne citādi): ņem citu avotu un pieraksti atskaitē, kura lapa. Zināms, ka slēgtas: ibl.bas.bg/rbe, beron.mon.bg, slovored.com, bg.wiktionary.org (429). Vispirms vietējie rīki: visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/bg/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/bg/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/bg/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/bg.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini).
- Izlemts, NEAIZTIKT: променям • променя (change), хвърчило (kite), получавам отказ • получа отказ, красноречив, вършея. Pareizi ir arī бутик, имейл, кликвам, незрящ, зарница, кушет, торфище, мобинг; багажник = auto bagāžnieks. Stāvus skaita kā briti (партер, първи етаж). „да + tagadne” ir norma. два дни / два дена, шейсет / шестдесет: abas formas pareizas.
- Nodarbības `/home/claude/w/tr/bg/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | bulgāru`).
- **„Речко” = galvenā bulgāru vārdnīca (bez tīkla):** forma, dzimte, locījumi, skaidrojums, sinonīmi, stila atzīmes. NAV valsts norma, un tajā ir caurumi: „NAV” vēl nav kļūda. Skaidrojums jau ir sarakstos („Речко <pamatforma> = …”). Atzīmes Разг., Остар., Диал., Жарг., Грубо, Пренебр., Книж. ir brīdinājums: katru izvērtē.
- **`python3 bgv.py [--p] <vārdi>`** (daudz vārdu uzreiz; palaid no `/home/claude/w`): „Речко”, Hunspell, sešas Vikivārdnīcas, veida pāris; `--p` visas formas. **`bgv.py --en <angļu vārds>`**: PONS EN–DE (ko nozīmē angļu vārds) un bulgāru tulkojumi avotos. **`bgv.py --kur '<regex>'`**: kur vārds ir kursā.
- Nozīmei vajag DIVUS avotus, kas saskan („Речко” + Vikivārdnīca, vai „Речко” skaidrojums + PONS angļu vārda nozīme). WebSearch ≤30 kopā (bulgāru valsts lapas, prese: bnr.bg, dnevnik.bg, capital.bg, lex.bg). Kas nav divos avotos: neapstiprināts, NEMAINĪT.
- Saraksti `/home/claude/w/bg/lasit1/` (faili ≤22 KB; lasi pa VIENAM ar `cat`, neapvieno, grep lasīšanas vietā nelieto). Kolonnas: ID, vieta, angļu, bulgāru, LV, avoti, „Речко” skaidrojums ¦ Vikivārdnīca, PONS.
  - `L1a-*`: neviens avots automātiski neapstiprināja. SVARĪGĀKIE. `L1b-*`: apstiprina viens avots. Izlasi visas rindas.
  - **Katrai L1a un L1b rindai spriedums** failā `/home/claude/w/kt/bg/vard1-spriedumi/<saraksta fails>.tsv` (piem. `L1a-virsraksti-01.txt.tsv`): `ID<TAB>H|P|N|?` pa rindai katram ID:
    `H` = izlasīji „Речко” skaidrojumu (vai sinonīmus), un tas TIEŠI satur šo nozīmi (ko nozīmē angļu vārds šajā kartītē; skat. PONS un LV); `P` = nozīme skaidri izriet no daļām, bet nav tieša (izteiciens, cits vids, atvasinājums); `N` = nozīme neatbilst vai ir cita (tad ieteikums vai vard1-nav.tsv); `?` = skaidrojuma nav, ir apgriezts vai nepietiek. Ja bulgāru pusē ir vairāki vārdi ar komatu, `H` tikai tad, ja tas ir VISIEM. Neliec `H` no galvas un neģenerē spriedumus ar skriptu pēc pazīmēm: tikai pēc izlasīta skaidrojuma. Šie spriedumi nonāks lietotāja bibliotēkā.
  - `L6-stils-reti-*`: stila atzīmes, reti vārdi, vārdi bez skaidrojuma. Izlasi visus.
  - `/home/claude/w/bg/L0-virsraksti.txt`, `L0-nozimes.txt`, `L0-nodarbibas.txt`: apstiprina 2+ avoti; izlasi ātri (pa ~200 rindām). `/home/claude/w/bg/L3-nav.txt`: „Речко” nav; meklē neesošus un kļūdaini uzrakstītus, izrunas pierakstus un īpašvārdus izlaid.
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo (NAV jāziņo): pilnais artikuls aiz „означава” (предпоследният, следният), „ви” → „Ви” vienam svešam 13 vietās, stāvi nodarbībās, „с глас / без глас” → „звучно / беззвучно” par th. Saskaņu, prievārdu un skaitļu automātiskā pārbaude ir tīra. 2. palīgs vienlaikus lasa pilnos teikumus.
## Ko meklēt
1. Vārdi, kuru bulgāru valodā nav; rusismi un serbismi, krievu burti; latviešu, vācu, angļu kalki; rakstība kopā/šķirti/ar defisi (по-, най-, „не” šķirti no darbības vārda), я/е mija, ъ/а, dubultie līdzskaņi (-нн-), ѝ pret и.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi (krievu un latviešu); homonīmi; tulkots latviešu, nevis angļu vārds.
3. Gramatika: dzimte pret galotni; пълен/кратък член (-ът/-ят tikai teikuma priekšmetam un aiz съм); бройна форма (два стола) un двама/трима cilvēkiem; vids; се/си; с/със, в/във; komati; vienam svešam Вие/Ви/Вас/Ваш.
4. Viens jēdziens — viens vārds kartītē un us-kartītē.
5. Kad atrodi kļūdu, ar `bgv.py --kur` sameklē to pašu VISOS bg failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visur.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos. Jaunajam vārdam jābūt vārdnīcā ar pareizo nozīmi un vēl vienā avotā. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/bg/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- Pēc KATRA izlasītā faila rinda žurnālā `/home/claude/w/kt/bg/vard1-zurnals.txt`: fails, rindu skaits, apšaubītais vai „nekas”.
- `/home/claude/w/kt/bg/vard1/<fails>.tsv` (piem. k-01.tsv), 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko tieši avoti saka).
- Nodarbībām `/home/claude/w/kt/bg/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/bg/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/bg/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3 vārdam, kas nav izrunas pieraksts vai īpašvārds. `apstiprināts` tikai ar īstu avotu (Hunspell IR = „rakstība: Hunspell bg_BG”; Vikivārdnīca, prese: kurš), nevis „izskatās pareizi”.
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/„“ ir pāros un spriedumi ir visiem L1 ID.
Atbildē īsi: cik failu un rindu no KATRA saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji, kurš), spriedumu skaits H/P/N/?, cik A/B, kas jāizlemj, kuras lapas atteica.
