# Vārdu labošanas noteikumi — vācu un spāņu kurss
Lietotājs 2026-12-16 18:37 „Ja ieraksti.” Iemesls: 2026-12-16 atrastas ap 1 200 kļūdu vietu, kas radās četru cēloņu dēļ (zemāk).
Attiecas uz katru, kas maina tulkojumus (Claude, Codex/ChatGPT, jebkura saruna), un uz katru nākamo mācību valodu.

## Četri noteikumi
1. **Nozīmi nekad nemaina tikai vienā valodā.** Ja vārda nozīme mainīta vienā valodā, tajā pašā darbā pārbauda šo vārdu visās pārējās valodās un kartītēs (translation, salīdzinājumi).
   *Cēlonis:* b1:927 Flut — LV 2026-11-22 mainīja uz „paisums”, 13 valodās palika „plūdi”.
2. **Abi kursi kopā.** Ja izlabots vācu kurss, to pašu Nr. pārbauda spāņu kursā un otrādi. Tulkojumam jāatbilst tam vārdam, ko cilvēks mācās (spāņu kursā — spāņu vārdam, nevis vācu).
   *Cēlonis:* spāņu kursa tulkojumi sākumā pārņemti no vācu kursa; ap 5 300 vārdu valodā pa vienam nav skatīti. c1:378 haften „pielipt” palika pie „responder de”.
3. **Pirms katras publicēšanas — pareizrakstības pārbaude visiem vārdiem abos kursos.** Jābūt 0 neizskatītu vārdu.
   *Cēlonis:* rakstības kļūdas un citas valodas vārdi (NN sarakstā bokmål, čehu garumzīmes).
4. **Jaunu vai mainītu vārdu vispirms pārbauda vārdnīcā; pirmo raksta galveno nozīmi.** Ja vārdnīcā neatrod — neraksta, bet pasaka lietotājam.
   *Cēlonis:* bestehen bija tikai „eksistēt”, bez „nolikt eksāmenu”.

Vienmēr: labo tikai pēc lietotāja „Jā”; par latviešu tekstiem lemj lietotājs; labo tikai to, kas ir nepareizs.
Spāņu kursā labojumu ieraksta divās vietās: `courses/es/lang/<l>/vardi.tsv` (avots LAB) un `labojumi.tsv`. Latīņu burtu valodās ne vairāk par 3 nozīmēm.

5. **Izlemtos vārdus vairs neaiztiek** (lietotājs 2026-12-26). Pirms par vārdu jautā vai to labo, skatās zarā `papildinajums-vardi` `tools/vardu-parbaude/izlemti.tsv` (`python3 tools/vardu-parbaude/izlemti.py <nr>`). Ja vārds tur ir, par to nejautā un to nemaina; ja otrs palīgs to apšauba, atzīmi noraida. Katru jaunu lietotāja lēmumu par vārdu uzreiz ieraksta sarakstā.

6. **Pirms ieteikt labojumu, pārbauda labojumu vēsturi** (lietotājs 2026-12-31): vai šāds gadījums jau nav izskatīts. Attiecas uz visiem kursiem un arī uz palīgu piezīmēm. Skatās pēc numura un pēc vārda: `tools/vardu-parbaude/izlemti.tsv`; `Biblioteka/<VALODA>/parbauditie.tsv` un `vardi.tsv` lietotāja datorā; projekta doki (`claude/lv-glosas-saubigas.md` u. c.); pašreizējā glosa kursa datos. Izlemts: nerāda. Jau pārbaudīts: rāda tikai, ja ir jauns avots vai lēmums šajā kursā vēl nav ielikts, un pasaka, kad un kas izlemts. Nav izskatīts: vispirms vārdnīcā, tad iesaka.
   *Cēlonis:* 2026-12-31 nodots saraksts ar 103 „iespējamām kļūdām”, no kurām 94 vārdi jau bija izskatīti.

## Automātiskā pārbaude
`python3 tools/vardu-parbaude/parbaude.py` — tikai lasa un ziņo, tulkojumus nemaina. Sarakstus liek /tmp/vardu-parbaude.
- `mainas` — kas mainīts kopš pēdējās apstiprinātās pārbaudes (`stavoklis.json`): kurās valodās vārds nav aiztikts, kur otrā kursā vai kartītē palicis vecais tulkojums.
- `rakstiba` — vārdi, ko nepazīst pareizrakstības vārdnīca un kas nav izskatīto sarakstā (`zinami/<l>.txt`).
- `--apstiprinat` — atzīmē visu kā izskatītu. Lieto tikai tad, kad saraksts tiešām izskatīts un lietotājs teicis „Jā”. Nekad nelieto, lai pārbaude kļūtu tukša.
- Pēc publicēšanas, kad vācu kurss būs `main`: `--vacu origin/main` (un nomainīt noklusējumu skriptā).
- Vajag `hunspell` un somu valodai `python3-libvoikko`.

**Kad palaist:** (a) pēc katra tulkojumu labojuma; (b) pēc katra pievienota PR ar vārdiem; (c) pirms katras publicēšanas.

**Ko tā neatrod:** pareizi uzrakstītu vārdu ar nepareizu nozīmi, ja tas nav mainīts. Tāpēc 4. noteikums jāpilda ar vārdnīcu.

## Sākuma stāvoklis 2026-12-16
Maiņas: 0. Rakstība: 313 neizskatīti vārdi — 60 šaubīgi no 2026-12-16 pārbaudes (vēl nav izlemti) un 253, kas ir tikai spāņu kursā un vēl nav pārbaudīti vārdnīcā. 5 027 pārējie nepazīstamie ir jau izskatīti (salikteņi, jaunvārdi).
