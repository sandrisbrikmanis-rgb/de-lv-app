# MK (maķedoniešu) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (ieteikumi)
Angļu kursa kartītes un nodarbības maķedoniski. Pārbaudi, vai katrs vārds maķedoniešu valodā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — tikai raksti ieteikumus. Citus palīgus nesauc, git nelieto.
## Kur kas ir
- Kartītes: `/home/claude/de-lv-app/courses/en/cards/tulk/mk/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I). Angļu+latviešu avots: `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Noteikumi — izlasi vispirms: `…/cards/RULES-tulkosana.md`, `…/cards/tulk/mk/NOTEIKUMI.md`.
- Nodarbības: `/home/claude/w/tr/mk/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | maķedoniešu`).
- **Galvenā vārdnīca DRMJ** (Дигитален речник на македонскиот јазик): `python3 /home/claude/w/drmj.py [--ex] [--syn] <vārdi>` — pats atrod pamatformu, dod vārdšķiru, dzimti, formas, skaidrojumu, angļu tulkojumu [..], atzīmes {..}. Serveris ir LĒNS (3–10 s vārdam) un fonā jau tiek meklēti visi vārdi (kešs kopīgs); meklē tikai to, kas vajadzīgs spriedumam, vairākus vārdus vienā komandā, taimautu 10 min. Rinda „??? (neatbild)” nozīmē serveri, nevis to, ka vārda nav: pamēģini vēlreiz.
- Vietējie dati (ātri): angļu Vikivārdnīca `/home/claude/w/mk/kg.json` {vārds: [[vārdšķira, nozīme, atzīmes, dzimte]]}, formas→pamatforma `/home/claude/w/mk/kf.json`, Hunspell `/home/claude/w/mk/hs.json`, subtitru biežums `/home/claude/w/src/mk_sub.txt`. Vikivārdnīca ir palīgs, norma ir DRMJ. Ja DRMJ nav (jaunvārds, termins), WebSearch pēc maķedoniešu avotiem (laikraksti, likumi, mk.wikipedia, ukim.edu.mk). Neapej bloķētas lapas.
- Saraksti `/home/claude/w/mk/` (atjauno pirms katra saraksta lasīšanas: `python3 /home/claude/w/mk/saraksti.py`, ~20 s, tad ielasās jaunākie DRMJ dati):
  - `L1-virsraksti.txt` ~1250 virsraksta nozīmes, kuras programma nevarēja apstiprināt (fails:rinda, angļu, maķedoniešu, LV, vārdnīca). Izlasi VISAS.
  - `L2-violetie.txt` ~500 piemēru rindas, kur violetais nav virsraksta vārds. Izlasi VISAS: vai violetais ir angļu vārda nozīme, vai teikums atbilst angļu teikumam.
  - `L2c-nozimes.txt` ~400 C rindu nozīmes, kas neapstiprinājās. Izlasi VISAS.
  - `L3-nav.txt` ~950 vārdi bez vārdnīcas ieraksta (daudzi ir izrunas pieraksti, īpašvārdi, pārākās pakāpes по-/нај-, darbības lietvārdi -ње; tos izlaid). Izlasi VISAS.
  - `L4-atzimes.txt` ~75+ vārdi ar atzīmi (разговорно, архаизам, misspelling, dialectal…).
## Ko meklēt
1. Nozīmes kļūdas: viltus draugi, homonīmi, cita vārda nozīme; tulkots latviešu, nevis angļu vārds.
2. Neesoši vai kļūdaini vārdi, nepareiza rakstība (piem., волшебство → волшепство pēc Vikivārdnīcas — pārbaudi), forma, dzimte, daudzskaitlis, veids (свршен/несвршен), dubultotais objekts.
3. Bulgārismi, serbismi, krievismi, ja DRMJ ir cits parasts vārds vai DRMJ šo vārdu nedod.
4. Nekonsekvence: viens jēdziens — viens vārds; ja abas formas DRMJ ir pareizas un juceklis nerodas, NEMAINI.
5. Manis pamanītie, pārbaudi noteikti: раскренува, преседнува (pārsēsties citā vilcienā; vai прекачува?), прохладен, кришка (tosta šķēle), пребег, посластица, довидување (kopā/šķirti), воскликнува, запарува, протресува, подврзува, потчукнува, закукурига, Патец во косата, подмамка, отежнува, испакнатина, цвркотење, пообзирно, избегаша/побегна, штипка/шнола, хидромасажна.
6. Nodarbības: izlasi VISUS 5 failus, katru vārdu un nozīmi pret angļu tekstu; vienu vārdu visur tulko vienādi; vārdu saraksti sakrīt ar teikumiem.
7. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu visos mk failos (k-, us-, paraugs, nodarbībās) un iesaki labojumu visās vietās ar saskaņotu dzimti un locījumu. Virsraksta vārdu mainot, labo to visā kartītē (X, E, T, I) un us-kartītē.
Nemaini gaumes dēļ. Vārdu bez avota nemaini — pieraksti neskaidrajos. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā tikai pieraksti `/home/claude/w/kt/mk/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/mk/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (DRMJ / Vikivārdnīca / saite; citē, ko avots saka). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/mk/vard1-nod.tsv`, 4 lauki: nr, esošais maķedoniešu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/mk/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs — vārdi, ko avoti neapstiprina.
- Raksti failus pa daļām darba gaitā, nevis tikai beigās. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski un A/B lauks ir A vai B.
Atbildē īsi: cik no katra saraksta izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
