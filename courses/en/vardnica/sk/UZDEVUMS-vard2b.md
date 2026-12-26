# SK (slovāku) otrā lasīšana, atkārtota — 2. palīgs
Iepriekšējā lasīšana bija tikai ātra caurskate. Tagad vajag ĪSTU lasīšanu rindu pa rindai. Tikai ziņo; repo failus NELABO, git nelieto, citus palīgus nesauc, **WebFetch un pārlūkus nelieto**.
## Kārtība (obligāti)
- Lasi failus pa VIENAM (katrs ≤22 KB, lai izvads netiktu apgriezts): `cat` viens fails vienā izsaukumā. Nelieto grep lasīšanas vietā, neapvieno failus.
- Pēc KATRA faila uzreiz pieraksti žurnālā `/home/claude/w/kt/sk/lasit/zurnals-<daļa>.txt` rindu: faila vārds, pirmā un pēdējā rinda, kas apšaubīts (vai „nekas”). Bez šī ieraksta fails nav izlasīts.
- Atskaitē godīgi: kuri faili izlasīti, kuri ne. Labāk mazāk, bet tiešām izlasīts; ja nepagūsti, pasaki, no kura faila jāturpina.
## Ko meklēt (DROŠAS kļūdas)
`ec*.txt`: `vieta E|C angļu → slovāku`. Vai slovāku teikums nozīmē to pašu, ko ANGĻU teikums (laiks, skaitlis, persona, noliegums, izlaists vai pielikts vārds)? C: vai nozīme kreisajā pusē atbilst angļu vārdam. Abos: locījums, dzīvs/nedzīvs, dzimte, rekcija, sa/si vieta, svoj, komats, vids, s/so z/zo k/ku v/vo, neesošs vārds, čehisms, viltus draugs, nedabisks kalks, aprauts teikums.
`x*.txt`: skaidrojumi (X), padomi (T), piezīmes (I): valodas kļūdas, kā augšā, un nepatiess apgalvojums par slovāku vai angļu valodu; vai virsraksta (`##`) nozīmes sakrīt ar skaidrojumu.
Kursa likumi: `/home/claude/de-lv-app/courses/en/cards/tulk/sk/NOTEIKUMI.md` un `/home/claude/de-lv-app/courses/en/cards/RULES-tulkosana.md` (izlasi vispirms). „znamená” + akuzatīvs, vietniekvārds/izsauciens/vesels teikums „_…_“; „je to” + nominatīvs. Stāvus skaita kā briti. Izlemts, neaiztikt: Drachen = šarkan, ändern = meniť • zmeniť. Neskaidrie, ko atstāj: `/home/claude/w/kt/sk/vard1-nav.tsv`, `/home/claude/w/kt/sk/vard2-jautajumi.tsv`.
Agrāk lemto skaties `/home/claude/de-lv-app/courses/en/cards/tulk/parbaude/sk/*.tsv` (grep pēc rindas).
Avoti: no `/home/claude/w` `python3 skv.py [--p] <vārdi>` (SNK datubāze = galvenais; Hunspell; WordNet; Vikivārdnīcas) un `python3 skv.py --en <angļu vārds>` (PONS + tulkojumi). WebSearch ≤10. Latviešu avots: `/home/claude/de-lv-app/courses/en/cards/tulk/src/<fails>.txt`. Vārdu bez avota NEMAINI.
Teksts kopumā ir ļoti labs. Gaumes dēļ neko nemaini, ieteikumus skaita dēļ neizdomā; bet katru drošu kļūdu ziņo.
## Izvade
`/home/claude/w/kt/sk/vard3-<daļa>/<fails>.tsv` (angļu vārds, A|B, rinda BURTISKI kā tagad kartīšu failā ar sākuma burtu, labotā rinda ar to pašu sākuma burtu, iemesls + avots vai gramatikas likums; TAB). Ja labojumam avota nav: `/home/claude/w/kt/sk/vard3-<daļa>-jautajumi.tsv`. Ar skriptu pārbaudi, ka esošā rinda kartīšu failā ir burtiski un `_`/`*`/„“ ir pāros. Atbildē: izlasītie faili, A/B skaits, par katru atzīmēto vietu viena rinda.
