# SL (slovēņu) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības slovēniski. Pārbaudi, vai katrs vārds slovēņu normā eksistē un vai NOZĪME atbilst angļu vārdam. Repo failus NELABO, raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. **WebFetch un pārlūkus NELIETO (tie aptur darbu).** No čaulas tīklā neko nemeklē. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/sl/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/sl/NOTEIKUMI.md`. Agrāk izlemtais: žurnāli `…/cards/tulk/parbaude/sl/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/sl.tsv` (ar grep paskaties, vai par rindu jau lemts; bez jauna avota nemaini). Izlemtie vārdi, ko neaiztikt: ändern = spremeniti, binnen = v roku, dreschen = mlatiti; prtljažnik = auto bagāžnieks; plima ≠ poplava; pritličje/prvo nadstropje kā britiem.
- Nodarbības `/home/claude/w/tr/sl/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | slovēņu`).
- **`python3 /home/claude/w/slv.py [--p] <vārdi>`** (daudz vārdu uzreiz; palaid no `/home/claude/w`; ~5 s): SSKJ² (skaidrojums, stila atzīmes; GALVENAIS avots), Slovenski pravopis (rakstība), Sloleks (visi locījumi; --p paradigma; AUTOMATIC normu nepierāda), Vikivārdnīca = tikai palīgs. „gl.” = skat. citu šķirkli (bieži tikai otra pieļaujamā forma).
- `python3 /home/claude/w/citas.py <angļu vārds>`: PONS EN–DE (ko nozīmē angļu vārds).
- Ja vārda tur nav: WebSearch (≤30 kopā): fran.si, rtvslo.si, delo.si, dnevnik.si, uradni-list.si. Vārdu, ko vēl vajag Fran, ieraksti `/home/claude/w/kt/sl/vajag.txt` un turpini.
- Saraksti `/home/claude/w/sl/` (izlasi VISAS rindas, pa ~150–200 reizē, `cut -c1-420`):
  - `L1-virsraksti.txt`: vieta, angļu, slovēņu, LV, SSKJ² skaidrojums; angļu atbilsme automātiski NEsakrita. Salīdzini KATRAM skaidrojumu ar angļu nozīmi. Vairums ir pareizi.
  - `L0-virsraksti-ok.txt` un `L2c0-nozimes-ok.txt` (Vikivārdnīca apstiprina): izlasi ātri. `L2c-nozimes.txt`: C rindu nozīmes, kas neapstiprinājās.
  - `L2-violetie.txt`: piemēri, kur violetais nav virsraksta vārds.
  - `L3-nav.txt`: vārdi, kuru nav ne SSKJ², ne Pravopisā. Meklē neesošus, svešus (īpaši horvātu/serbu) un kļūdaini uzrakstītus.
  - `L6-stils.txt`: vārdi ar stila atzīmi (pog., nižje pog., nar., zastar., star.): vai kartītē tas der vai vajag neitrālu vārdu.
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo atsevišķi (NAV jāziņo): kails nominatīvs aiz „pomeni” dzīvām būtnēm („pomeni _državljan_” → „pomeni »_državljan_«”).
## Ko meklēt
1. Vārdi, kuru slovēņu normā nav; horvātu/serbu vārdi; latviešu, vācu, angļu kalki; vārdnīca dod citu rakstību (kopā/šķirti, piem., kateri koli).
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi; homonīmi; tulkots latviešu, nevis angļu vārds.
3. Gramatika: divskaitlis, ģenitīvs pēc nolieguma, skaitlis + locījums, dzimte, dovršni/nedovršni, enklītiku secība, prievārda locījums.
4. Viens jēdziens — viens vārds kartītē un us-kartītē. Aprauti teikumi.
5. Kad atrodi kļūdu, ar grep sameklē to pašu VISOS sl failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visur.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, neko nemini, atstāj). Jaunajam vārdam jābūt SSKJ²/Pravopisā (vai valsts/preses avotā) ar pareizo nozīmi. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā: `/home/claude/w/kt/sl/avota-kludas.txt`.
Tulkojums kopumā ir ļoti labs; ja kļūdu ir maz, tā arī raksti. Neizdomā ieteikumus skaita dēļ.
## Izvade
- `/home/claude/w/kt/sl/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu), JAUNĀ rinda pilnībā, iemesls latviski + avots (ko vārdnīca saka).
- Nodarbībām `/home/claude/w/kt/sl/vard1-nod.tsv`, 4 lauki: nr, esošais teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/sl/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/sl/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3 vārdam, kas nav angļu vārds, izrunas pieraksts vai īpašvārds. `apstiprināts` tikai ar īstu avotu (cita Fran vārdnīca ar šo rakstību un nozīmi, likums, prese), nevis „izskatās pareizi”.
- Raksti pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*`/»« ir pāros.
Atbildē īsi: cik rindu no katra saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
