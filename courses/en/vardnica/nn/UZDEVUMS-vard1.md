# NN (jaunnorvēģu, nynorsk) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības nynorskā. Pārbaudi, vai katrs vārds nynorsk normā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/nn/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/nn/NOTEIKUMI.md`. Agrāk izlemtais (žurnāli `…/cards/tulk/parbaude/nn/*.tsv`): ar grep paskaties, vai par rindu jau lemts; to bez jauna avota nemaini.
- Nodarbības `/home/claude/w/tr/nn/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | nynorsk`).
- **`python3 /home/claude/w/nnv.py [--f] <vārdi>`** (daudz vārdu uzreiz): Nynorskordboka (norma, dzimte, skaidrojumi, piemēri; --f visi locījumi); ja nynorskā nav, parāda Bokmålsordboka; Vikivārdnīca = tikai palīgs. Nynorskordboka ir GALVENAIS avots gan rakstībai, gan nozīmei.
- `python3 /home/claude/w/citas.py <angļu vai vācu vārds>`: PONS EN–DE (ko nozīmē angļu vārds).
- Ja tur nav: WebSearch (≤40 kopā): sprakradet.no, nrk.no/nynorsk, framtida.no, dagogtid.no, lovdata.no, nn.wikipedia.org. Lapas, kas bloķē, neapiet.
- Saraksti `/home/claude/w/nn/` (izlasi VISAS rindas, pa ~200 reizē; ar `cut -c1-420` var saīsināt):
  - `L3b-bokmal.txt` (63) vārds ir Bokmålsordboka, bet NAV Nynorskordboka: gandrīz visi ir bokmål vārdi nynorsk vietā (izņemot angļu piemērus un caurskatāmus salikteņus no nynorsk vārdiem kā flytur, neglelakk). Sāc ar šo.
  - `L5-saskana.txt` (161) artikula/dzimtes aizdomas (vairums troksnis; īstās: ein delikatesse, ei stillingsannonse, eit halskjede/perlekjede, eit spindelvev, eit snev …).
  - `L3-nav.txt` (1026) vārdi, kuru Nynorskordboka nav (salikteņi, īpašvārdi, angļu vārdi, izrunas pieraksti). Meklē neesošus un aizdomīgus (attersitjing, leiaravgjerd, medmenneskelegheit, kjøleg, morgost, ombordstiging, føretaksemd …).
  - `L1-virsraksti.txt` (1533) virsraksta nozīmes ar vārdnīcas skaidrojumu, ko Vikivārdnīca neapstiprināja: vieta, angļu, nynorsk, LV, skaidrojums. Salīdzini katram vārdnīcas skaidrojumu ar angļu nozīmi. Vairums ir pareizi.
  - `L0-virsraksti-ok.txt` (1560) Vikivārdnīca apstiprina: izlasi ātri.
  - `L2-violetie.txt` (710) piemēri, kur violetais nav virsraksta vārds.
  - `L2c-nozimes.txt` (843) C rindu nozīmes, kas neapstiprinājās; `L2c0-nozimes-ok.txt` (2184) ātri.
  - `L7-varianti.txt` (8) divas viena vārda formas vienā kartītē; `L6-predikats.txt` (35), `L5b-verbi.txt` (2).
  - Nodarbību skats-1…5: izlasi VISAS rindas.
## Ko meklēt
1. Bokmål vai dāņu vārdi un formas, kuru Nynorskordboka nav (gave → gåve, tåle → tole, stirre → stire, maleri → måleri, bestride, gjengi, opptreden, strebe, omdanne, utbryte, vevde …). Nynorskā ATĻAUTI (nav kļūda): begynne, forskjell, spørsmål, forklaring, begge infinitīvi -e/-a, setje/sette, kjøken/kjøkken, no/nå, venn/ven, gi/gje. Tikai vienā kartītē vienādi.
2. Nozīmes kļūdas: viltus draugi, homonīmi, cita vārda nozīme; tulkots latviešu, nevis angļu vārds; hengje ≠ henge, vekkje ≠ vakne, liggje ≠ leggje, sitje ≠ setje.
3. Dzimte un saskaņa (ein/ei/eit, min/mi/mitt, īpašības vārds, -a/-en/-et, liten/lita/lite, eigen/eiga/eige), daudzskaitlis, stiprie darbības vārdi (tagadne bez -er: kjem, skriv, tek), supīns, dubultā noteiktība.
4. Izdomāti salikteņi, ja ir cits parasts vārds. Caurskatāms saliktenis no nynorsk vārdiem NAV kļūda.
5. Viens jēdziens — viens vārds kartītē un us-kartītē.
6. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu VISOS nn failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus un salikteņus) un iesaki labojumu visās vietās ar saskaņotu dzimti un locījumu.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, atstāj). Jaunajam vārdam jābūt atrastam Nynorskordboka vai valsts/preses avotā ar pareizo nozīmi. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā pieraksti `/home/claude/w/kt/nn/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/nn/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (ko vārdnīca saka). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/nn/vard1-nod.tsv`, 4 lauki: nr, esošais nynorsk teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/nn/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs — ko avoti neapstiprina.
- `/home/claude/w/kt/nn/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3/L3b vārdam, kas NAV caurskatāms saliktenis, īpašvārds, angļu vārds vai izrunas pieraksts, bet paliek tekstā.
- Raksti failus pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*` skaits pāra un A/B lauks ir A vai B.
Atbildē īsi: cik rindu no katra saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
