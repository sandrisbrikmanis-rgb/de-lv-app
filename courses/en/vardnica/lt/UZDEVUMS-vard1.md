# LT (lietuviešu) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības lietuviski. Pārbaudi, vai katrs vārds lietuviešu normā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/lt/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/lt/NOTEIKUMI.md`. Agrāk izlemtais (žurnāli `…/cards/tulk/parbaude/lt/*.tsv`): ar grep paskaties, vai par rindu jau lemts; to bez jauna avota nemaini.
- Nodarbības `/home/claude/w/tr/lt/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | lietuviešu`).
- **`python3 /home/claude/w/ltv.py [--f] <vārdi>`** (daudz vārdu uzreiz): DLKŽ = Dabartinės lietuvių kalbos žodynas (norma + skaidrojums; GALVENAIS avots nozīmei), BLKŽ = Bendrinės lietuvių kalbos žodynas (norma; virsraksts ir/nav; nav pabeigta, „NAV” nav kļūda), Hunspell (--f visi locījumi), Vikivārdnīca = tikai palīgs.
- `python3 /home/claude/w/citas.py <angļu vārds>`: PONS EN–DE (ko nozīmē angļu vārds).
- Ja vārda tur nav: WebFetch `https://www.vle.lt/straipsnis/<vārds bez garumzīmēm>/`, WebSearch (≤50 kopā): vlkk.lt, lrt.lt, delfi.lt, 15min.lt, e-tar.lt. Lapas, kas bloķē, neapiet. Pārlūkus nelieto; ja vajag vēl kādu vārdu DLKŽ, ieraksti to `/home/claude/w/kt/lt/vajag-dlkz.txt` un turpini.
- Saraksti `/home/claude/w/lt/` (izlasi VISAS rindas, pa ~200 reizē; ar `cut -c1-420` var saīsināt):
  - `L3b-nav-nekur.txt` vārdi, kuru nav ne BLKŽ, ne Hunspell (daudz angļu piemēru, izrunas pierakstu un īpašvārdu: tos izlaid). Meklē neesošus, svešus un kļūdaini uzrakstītus.
  - `L3-nav-blkz.txt` vārdi, ko Hunspell pazīst, bet BLKŽ virsrakstos nav (daudz ir tikai formas).
  - `L1-virsraksti.txt` virsraksta nozīmes ar vārdnīcas skaidrojumu, ko Vikivārdnīca neapstiprināja: vieta, angļu, lietuviešu, LV, skaidrojums. Salīdzini KATRAM skaidrojumu ar angļu nozīmi. Vairums ir pareizi.
  - `L0-virsraksti-ok.txt` Vikivārdnīca apstiprina: izlasi ātri.
  - `L2-violetie.txt` piemēri, kur violetais nav virsraksta vārds. `L2c-nozimes.txt` C rindu nozīmes, kas neapstiprinājās; `L2c0-nozimes-ok.txt` ātri.
  - `L5-saskana.txt` automātiskas aizdomas par saskaņu, prievārdiem un rekciju (vairums troksnis; īstās piem.: k-17:491 „o ne gerą manieras”, k-24:72 „tau malonų komplimentas”).
  - Nodarbību skats-1…5: izlasi VISAS rindas.
## Jau zināmas kļūdas (ieraksti ieteikumos)
Drukas kļūdas: „kalbojeės” (k-15:627), „kalbojeė” (k-26:372), „kalbojeę” (k-23:101) → „kalboje”; k-06:609 „suaugusysį”; pārbaudi arī, vai šajās rindās viss teikums ir pareizs.
## Ko meklēt
1. Vārdi, kuru lietuviešu normā nav; latviešu, krievu vai angļu vārdi un kalki lietuviešu vārda vietā; svešvārds, kam vārdnīca dod citu rakstību vai dzimti.
2. Nozīmes kļūdas: viltus draugi (latviešu–lietuviešu, angļu–lietuviešu), homonīmi (kasa, šalis …), cita vārda nozīme; tulkots latviešu, nevis angļu vārds.
3. Dzimte un saskaņa (īpašības vārds, divdabis, vietniekvārds pret lietvārdu), skaitlis, locījums; prievārda un darbības vārda rekcija; noliegums + kilmininkas; ą ę į ų galotnēs; y/į/i, ū/ų.
4. Priedēkļa veikslas, ja maina nozīmi; -ti/-tis (atgriezeniskie).
5. Izdomāti salikteņi, ja ir cits parasts vārds. Caurskatāms atvasinājums vai saliktenis NAV kļūda.
6. Kalki, ko VLKK skaidri uzskata par kļūdu (tikai ar avotu).
7. Viens jēdziens — viens vārds kartītē un us-kartītē.
8. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu VISOS lt failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visās vietās ar saskaņotu dzimti un locījumu.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, atstāj). Jaunajam vārdam jābūt atrastam DLKŽ/BLKŽ vai valsts/preses avotā ar pareizo nozīmi. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā pieraksti `/home/claude/w/kt/lt/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/lt/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (ko vārdnīca saka). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/lt/vard1-nod.tsv`, 4 lauki: nr, esošais lietuviešu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/lt/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/lt/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3/L3b vārdam, kas NAV angļu vārds, izrunas pieraksts vai īpašvārds.
- Raksti failus pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*` skaits pāra un A/B lauks ir A vai B.
Atbildē īsi: cik rindu no katra saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
