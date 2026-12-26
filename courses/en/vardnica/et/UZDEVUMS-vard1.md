# ET (igauņu) tulkojumu pārbaude pēc vārdnīcas — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības igauniski. Pārbaudi, vai katrs vārds igauņu normā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — raksti tikai ieteikumus. Citus palīgus nesauc, git nelieto. WebFetch un pārlūkus NELIETO (tie aptur darbu). No čaulas tīklā neko nemeklē. Visi vārdi JAU sameklēti, saraksti gatavi.
## Kur kas ir
- Kartītes `/home/claude/de-lv-app/courses/en/cards/tulk/et/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I); angļu+latviešu avots `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Vispirms izlasi `…/cards/RULES-tulkosana.md` un `…/cards/tulk/et/NOTEIKUMI.md`. Agrāk izlemtais (žurnāli `…/cards/tulk/parbaude/et/*.tsv`, nodarbībām `…/lessons/i18n/parbaude/et.tsv`): ar grep paskaties, vai par rindu jau lemts; to bez jauna avota nemaini.
- Nodarbības `/home/claude/w/tr/et/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | igauņu`).
- **`python3 /home/claude/w/etv.py [--p] <vārdi vai "divu vārdu izteiciens">`** (daudz vārdu uzreiz; palaid no `/home/claude/w`): Sõnaveeb = EKI ühendsõnastik 2026 (norma + skaidrojums + angļu atbilsmes + sinonīmi + rekcija; GALVENAIS avots), Vabamorf (rakstība, locījumi; --p visa paradigma; pieņem JEBKURU salikteni, tāpēc „SALIKTENIS” vēl nav pierādījums), Vikivārdnīca = tikai palīgs.
- `python3 /home/claude/w/citas.py <angļu vārds>`: PONS EN–DE (ko nozīmē angļu vārds).
- Ja vārda tur nav: WebSearch (≤40 kopā): sonaveeb.ee, eki.ee, err.ee, postimees.ee, riigiteataja.ee. Ja vajag vēl kādu vārdu Sõnaveebā, ieraksti to `/home/claude/w/kt/et/vajag.txt` (viens rindā) un turpini.
- Saraksti `/home/claude/w/et/` (izlasi VISAS rindas, pa ~150–200 reizē; ar `cut -c1-420` var saīsināt):
  - `L1-virsraksti.txt` virsraksta nozīmes ar Sõnaveeb skaidrojumu, kam angļu atbilsme automātiski NEsakrita: vieta, angļu, igauņu, LV, skaidrojums. Salīdzini KATRAM skaidrojumu ar angļu nozīmi. Vairums ir pareizi.
  - `L0-virsraksti-ok.txt` Sõnaveeb (SV) vai Vikivārdnīca (Viki) apstiprina: izlasi ātri.
  - `L2c-nozimes.txt` C rindu nozīmes, kas neapstiprinājās; `L2c0-nozimes-ok.txt` ātri. `L2-violetie.txt` piemēri, kur violetais nav virsraksta vārds.
  - `L3-nav-sonaveeb.txt` vārdi, kuru Sõnaveeb ühendsõnastikā nav (daudz caurskatāmu salikteņu un vārda formu). Meklē neesošus, svešus un kļūdaini uzrakstītus vārdus, kopā/šķirti rakstību.
  - `L3b-vabamorf-nepazist.txt` vārdi, ko nepazīst Vabamorf (daudz izrunas pierakstu un īpašvārdu).
  - `L6-stils.txt` vārdi ar stila atzīmi (kõnekeelne, vananenud, harv …): vai kartītē tas der, vai vajag neitrālu vārdu. `L7-eki-iesaka.txt` EKI ieteikumi par lietojumu.
  - `L5-saskana.txt` automātiskas aizdomas par saskaņu, skaitļiem, prievārdiem, infinitīvu, noliegumu (gandrīz viss troksnis; Claude jau caurskatījis).
  - Nodarbību skats-1…5: izlasi VISAS rindas.
- Claude jau labo atsevišķi (tev NAV jāziņo): kails nominatīvs aiz „tähendab” („tähendab _nutikas_” → „tähendab „_nutikas_“”), `kt/et/claude1/`.
## Ko meklēt
1. Vārdi, kuru igauņu normā nav; latviešu, vācu, krievu, somu vai angļu kalki igauņu vārda vietā; vārdnīca dod citu rakstību; saliktenis kopā vai šķirti.
2. Nozīmes kļūdas: vārds IR vārdnīcā, bet ar CITU nozīmi; viltus draugi (somu, angļu, vācu); homonīmi; tulkots latviešu, nevis angļu vārds.
3. Rekcija (Sõnaveeb „REKCIJA”), objekts (osastav / omastav / nimetav), skaitlis + ainsuse osastav, noliegums + osastav, aiz „on” nimetav, ma- un da-infinitīvs, ühendverb.
4. Izdomāti salikteņi, ja ir cits parasts vārds. Caurskatāms atvasinājums vai saliktenis NAV kļūda.
5. Viens jēdziens — viens vārds kartītē un us-kartītē. Aprauti teikumi, burtiski latviski kalki, ja teikums igauniski ir KĻŪDAINS.
6. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu VISOS et failos (k-, us-k-, paraugs, us-papildus, us-paraugs, nodarbībās; arī locījumus) un iesaki labojumu visās vietās ar pareizu locījumu.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos (lietotāja noteikums: ja avota nav, neko nemini, atstāj). Jaunajam vārdam jābūt atrastam Sõnaveebā (vai valsts/preses avotā) ar pareizo nozīmi. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā pieraksti `/home/claude/w/kt/et/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/et/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski (ar sākuma burtu, piem. „E …”), JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (ko vārdnīca saka). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/et/vard1-nod.tsv`, 4 lauki: nr, esošais igauņu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/et/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs.
- `/home/claude/w/kt/et/vard1-avoti.tsv`: vārds (pamatforma), statuss (`apstiprināts`|`neapstiprināts`), avots — katram L3/L3b vārdam, kas NAV angļu vārds, izrunas pieraksts vai īpašvārds. Caurskatāmam saliktenim, kura abas daļas ir Sõnaveebā, statuss `neapstiprināts` un avots „caurskatāms saliktenis a+b, Sõnaveebā nav”.
- Raksti failus pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*` skaits pāra un A/B lauks ir A vai B.
Atbildē īsi: cik rindu no katra saraksta un nodarbībām izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
