# SQ (albāņu) tulkojumu pārbaude pēc vārdnīcām — 1. palīgs (tikai ieteikumi)
Angļu kursa kartītes un nodarbības albāniski. Pārbaudi, vai katrs vārds albāņu literārajā valodā eksistē un vai NOZĪME atbilst angļu vārdam. Failus repo NELABO — tikai raksti ieteikumus. Citus palīgus nesauc, git nelieto. Visi vārdi JAU sameklēti vārdnīcā (kešs), saraksti gatavi.
## Kur kas ir
- Kartītes: `/home/claude/de-lv-app/courses/en/cards/tulk/sq/<fails>.txt` (`@` virsraksts, X skaidrojums, E piemērs, C nozīme = piemērs, T, I). Angļu+latviešu avots: `…/cards/tulk/src/<fails>.txt`. **Angļu teikums ir noteicošais.** Noteikumi — izlasi vispirms: `…/cards/RULES-tulkosana.md`, `…/cards/tulk/sq/NOTEIKUMI.md`.
- Nodarbības: `/home/claude/w/tr/sq/skats-1.txt … skats-5.txt` (`nr | angļu | latviešu | albāņu`).
- **Galvenā vārdnīca: Fjalor i Gjuhës Shqipe (fjalorthi.com)**: `python3 /home/claude/w/fj.py [--ex] <vārdi>` — pats atrod pamatformu, dod vārdšķiru, dzimti (m./f.), noteikto un dsk. formu, nozīmes. Ja tur nav, tas pats rīks rāda fjale.al. Ātri (kešs vai 0,5 s). SVARĪGI: fjalorthi trūkst arī parastu vārdu (parlament, pacient, krijesë) — tad skaties fjale.al; ja nav arī tur, jaunvārdiem WebSearch (akademia.al/shkenca, valsts likumi qbz.gov.al, prese: panorama, shekulli, bbc shqip/dw shqip, sq.wikipedia tikai kā palīgs). Šķirklis var būt cita rakstība par meklēto (dhimbje → dhembje; iekavās dots variants): ja vārdnīca dod variantu iekavās, tas NAV kļūda.
- Vikivārdnīca (palīgs, ne norma): angļu nozīmes ir sarakstos aiz „Wikt:”. Subtitru biežums `/home/claude/w/src/sq_full.txt`. Lietotāja vārdnīcas nozīmes noskaidrošanai: `python3 /home/claude/w/citas.py <angļu vai vācu vārds>` (EN/ES/IT/PL/TR/GR/IS/LV–DE).
- Saraksti `/home/claude/w/sq/` (izlasi VISAS rindas; lasi pa daļām, piem., 250 rindas reizē):
  - `L1-virsraksti.txt` virsraksta nozīmes, ko programma pret vārdnīcu nevarēja apstiprināt (vieta, angļu, albāņu, LV, vārdnīca). Ļoti daudzas ir pareizas: skaidrojums ir albāniski, lasi to.
  - `L2-violetie.txt` piemēri, kur violetais nav virsraksta vārds: vai tā ir angļu vārda nozīme un vai teikums atbilst angļu teikumam.
  - `L2c-nozimes.txt` C rindu nozīmes, kas neapstiprinājās.
  - `L3-nav.txt` vārdi, kuru fjalorthi NAV; pēdējā kolonna: ko dod fjale.al.
  - `L4-atzimes.txt` vārdi, kam vārdnīcā ir tikai atzīme vjet./krahin./keq./hist. vai „shih …”.
  - `L5-formas.txt`, `L6-dzimte-varianti.txt` formas, kas nesakrīt ar vārdnīcas dzimti vai rakstību (daudz troksnis: -oji, izrunas pieraksti, angļu vārdi; meklē īstās dzimtes/formas kļūdas).
## Ko meklēt
1. Nozīmes kļūdas: viltus draugi, homonīmi, cita vārda nozīme; tulkots latviešu, nevis angļu vārds.
2. Neesoši vai kļūdaini vārdi, rakstība (ë, ç, -im/-imi), nepareiza dzimte, daudzskaitlis, noteiktā forma, locekļa saskaņa (i/e/të/së), darbības vārda forma, vietniekvārda dublēšana (e, i, ia).
3. Itālismi, anglicismi, gegu formas, ja vārdnīcā ir cits parasts vārds un šī vārda NAV nevienā avotā.
4. Nekonsekvence: viens jēdziens — viens vārds kartītē un us-kartītē. Ja abas formas vārdnīcā ir un juceklis nerodas, NEMAINI.
5. Manis pamanītais, pārbaudi noteikti: çorape/çorapja/çorapen (vārdnīcā çorap m. çorapi), pagurja (pagur m.), poterë (potere), lover = „Dashnor” (vārdnīcā: zakon. keq., precētas sievietes mīļākais; vai „I dashur”?), modelja, arkëtarja, drejtore/drejtoreshë, trapan, bornë, antipastë, barsoletë, korno, kofano, sfilatë, lavatriçe, trombë, animacion, komiks, papafingo, bankinë, shkarazi, konfidencial, kontabilist, qiqrat, geta (ladder), leukoplast, kandidozë, tuitoj, plaster, strabizëm, prirur, gjethja, banjo (nga banja?), samit, kapsit (squint), kroçiere, tëgedhër, kambio, kanaçe, pandispanjë, zmerile, vafer, inlegal, shënjestër, jobashkëpunues.
6. Nodarbības: izlasi VISUS 5 failus, katru vārdu un nozīmi pret angļu tekstu; vārdu saraksti sakrīt ar teikumiem. Izrunas pieraksti nav vārdi.
7. Kad atrodi kļūdu, ar grep sameklē to pašu vārdu visos sq failos (k-, us-, paraugs, nodarbībās) un iesaki labojumu visās vietās ar saskaņotu dzimti un locījumu; virsraksta vārdu mainot, labo to visā kartītē un us-kartītē.
Nemaini gaumes dēļ. Vārdu bez avota NEMAINI pēc minējuma — pieraksti neskaidrajos. Jaunajam vārdam jābūt atrastam vārdnīcā (vai valsts/preses avotā) ar pareizo nozīmi. Iepriekš izlemto (`/home/claude/de-lv-app/courses/en/cards/tulk/sq/NOTEIKUMI.md`; pamatteikums: „Ideja kryesore:”, ti/ju, pēdiņas) nemaini. Nemaini `*zilo*`, `{izrunu}`, angļu vārdus un latviešu tekstu. Kļūdas latviešu/angļu avotā pieraksti `/home/claude/w/kt/sq/avota-kludas.txt`.
## Izvade
- Kartītēm `/home/claude/w/kt/sq/vard1/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (droša kļūda)|B (uzlabojums), ESOŠĀ rinda pilnībā burtiski, JAUNĀ rinda pilnībā (tas pats sākuma burts), iemesls latviski + avots (kura vārdnīca un ko tā saka; saite presei). Viena faila rinda — viens ieteikums ar visām izmaiņām.
- Nodarbībām `/home/claude/w/kt/sq/vard1-nod.tsv`, 4 lauki: nr, esošais albāņu teksts burtiski, labotais, iemesls + avots.
- `/home/claude/w/kt/sq/vard1-nav.tsv`: vārds, vieta, kāpēc neskaidrs — ko avoti neapstiprina.
- `/home/claude/w/kt/sq/vard1-avoti.tsv`: vārds, statuss (`apstiprināts`|`neapstiprināts`), avots — KATRAM īstam albāņu vārdam no L3, kura NAV arī fjale.al (jaunvārdi, īpašvārdi: vari grupēt īpašvārdus „īpašvārds”).
- Raksti failus pa daļām darba gaitā. Beigās ar skriptu pārbaudi, ka esošās rindas failos ir burtiski, `_`/`*` skaits pāra un A/B lauks ir A vai B.
Atbildē īsi: cik rindu no katra saraksta izlasīts (godīgi, ja ko neizlasīji), cik A/B, kas jāizlemj.
**Nelietot fjalori.online** (Akadēmijas jaunā vārdnīca): tās robots.txt automātiskiem rīkiem lietošanu aizliedz. Trešais avots ir `curl -s -X POST https://fjalori.shkenca.org/text.php --data-urlencode "eingabe=<vārds>"` (Fjalor i gjuhës së sotme shqipe, ~40 000 vārdu; meklē pēc sākuma).
