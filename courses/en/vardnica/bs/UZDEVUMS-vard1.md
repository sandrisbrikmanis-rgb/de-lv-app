# BS (bosniešu) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (ieteikumi)
Angļu kursa kartītes un nodarbības bosniski. Pārbaudi, vai katrs vārds bosniešu valodā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — tikai raksti ieteikumus. Citus palīgus nesauc.
## Kur kas ir
- Kartītes: `/home/claude/de-lv-app/courses/en/cards/tulk/bs/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C, T, I). Angļu+latviešu paraugs (nozīmes patiesība): `…/cards/txt/<fails>.txt` un `…/cards/tulk/src/<fails>.txt`. Noteikumi: `…/cards/RULES-tulkosana.md`, `…/cards/tulk/bs/NOTEIKUMI.md` — izlasi vispirms.
- Nodarbības: `/home/claude/w/tr/bs/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | bosniešu`).
- Saraksti `/home/claude/w/bs/`:
  - `L1-virsraksti.txt` 1422 virsraksta nozīmes, kuras programma nevarēja automātiski apstiprināt (fails:rinda, angļu, bosniešu nozīme, LV, HJP skaidrojums). Izlasi VISAS.
  - `L2-violetie.txt` 767 piemēru rindas, kur violetais vārds nav virsraksta vārds. Izlasi VISAS: vai violetais tiešām ir angļu vārda nozīme, vai teikums atbilst angļu teikumam.
  - `L3-nav.txt` 1518 vārdi, kuru nav HJP (daudzi ir angļu vārdi, izrunas pieraksti, īpašvārdi, gerundi, bosniešu formas — tos izlaid; `×` reizes, bs-frekv = cik reižu bosniešu subtitros).
  - `L4-atzimes.txt` 890 vārdi, kam HJP ir atzīme (reg., razg., žarg., v. …). „( + srp. )”/„reg.” bosniešu vārdam (hljeb, kašika, kafa, fabrika) NAV kļūda; meklē žargonu, novecojušus vai nepareizas nozīmes.
- HJP: `python3 /home/claude/w/hjp.py [--form] <vārdi>`. Tā ir HORVĀTU norma; bosniešu normatīvā vārdnīca (Čedić 2007; Halilović–Palić–Šehović 2010) tiešsaistē nav. Papildus: srLex/hrLex formas un dzimte `/home/claude/w/bs/lex.json`, angļu Vikivārdnīcas serbohorvātu nozīmes `/home/claude/w/bs/kg.json`, WebSearch pēc bosniešu avotiem (klix.ba, avaz.ba, oslobodjenje.ba, izj.unsa.ba, zakoni) un Halilovića Pravopis, kad bosniešu un horvātu/serbu lietojums atšķiras. Shell nedrīkst apiet bloķētas lapas.
## Ko meklēt
1. Nozīmes kļūdas: viltus draugi, homonīmi, cita vārda nozīme, tulkots latviešu nevis angļu vārds.
2. Neesoši vai kļūdaini vārdi, nepareiza forma, dzimte, locījums, veids (svršeni/nesvršeni), ije/je.
3. Horvātismi vai serbismi, kur bosniešu standartā ir cits parasts vārds (tjelovježba, uprava… tikai, ja tiešām nav bosniski parasts), un nekonsekvence: viens jēdziens — viens vārds. Manis pamanītie pāri, izvēlies vienu un labo visur, kur nozīme tā pati: kompliciran/komplikovan; organizirati/organizovati; kontrolirati/kontrolisati; operirati/operisati; reagirati/reagovati; funkcionirati/funkcionisati; dobivati/dobijati; obuhvaća/obuhvata; stup/stub; pub/pab; kaiš/kajiš; točka (ja punkts)/tačka; pećnica/rerna; vrt/bašta; vršitelj/vršilac; prelaz/prijelaz; osobne/lične; gledatelj/gledalac; atelijer/atelje; bejzbol u. c. Abas formas var būt pareizas bosniski: tad tas ir B, un nemaini, ja abas ir parastas un kartītē nerodas jucekli.
4. Aizdomīgi, pārbaudi noteikti: pokukati, domarka/domarki, termosica, pomirenost, bakalaureat, krivoloviti, renderovati, kolekcionirati, klamerica/heftalica, hoklica, amo-tamo, polokati, smrkavati, tapetirati, lopovljev, pečatirati, kandidijaza, prasić, zakračunati, namršteno, omalterisan, mliječac, bezukusan, pikov, Safa, auto-alarma, konsultantica, nazdravljanje, poklon-kartica, Tačkovi, rvanje.
5. Nodarbības: izlasi VISUS 5 failus, katru vārdu un nozīmi pret angļu tekstu; vienu vārdu visur tulko vienādi; vārdu saraksti sakrīt ar teikumiem.
6. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu visos failos (k-, us-, nodarbībās) un labo visas vietas ar saskaņotu dzimti un locījumu.
Nemaini gaumes dēļ. Vārdu bez avota nemaini — pieraksti neskaidrajos. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu.
## Izvade
- Kartītēm `/home/claude/w/kt/bs/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (HJP / Vikivārdnīca / saite). Viena rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/bs/vard1-nod.tsv`, 4 lauki: nr, esošais bosniešu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/bs/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs — vārdi, ko avoti neapstiprina.
- Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski. Raksti failus pa daļām darba gaitā, nevis tikai beigās.
Atbildē īsi: cik no katra saraksta izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
