# Angļu skaidrojošo kartīšu tulkošana (GB 1 213, USA 1 187 kartītes; 31 valoda)
Avots: `cards/tulk/src/k-NN.txt` (britu kartītes, pilnas) un `src/us-k-NN.txt` (amerikāņu variants: tikai rindas, kuru teksts atšķiras no britu kartītes). Rezultāts: `cards/tulk/<l>/` ar tiem pašiem failu nosaukumiem. Valodas noteikumi: `cards/tulk/<l>/NOTEIKUMI.md`.

## Izvades formāts — angļu teikumus NERAKSTI, tos ieliek rīks
```
@ angļu vārds | Nozīme • Nozīme
X …        E tikai tulkojums        C nozīme = tikai piemēra tulkojums        T …        I …
```
- Tās pašas kartītes un tās pašas rindas tajā pašā secībā kā avotā (k-failos parasti X×3 E×5 C×3 T×2 I×2; us-failos tikai dažas rindas, reizēm neviena). Starp kartītēm tukša rinda. `@` rindā angļu vārds burtiski, tad tikai virsraksts (bez id, līmeņa un formām).
- `*…*` = zils = angļu vārds vai frāze, burtiski kā avota rindā. `_…_` = violets = nozīme mērķvalodā, vesels vārds, tādā formā kā tekstā. C rindās krāsu zīmju nav; C rindā tieši viens ` = `. Zīmes `*`, `_`, ` = `, ` | ` citādi nelieto.
- Katrā E rindā vismaz viens violets: tikai kartītes vārda nozīme, nevis viss teikums. Zilo E rindā neraksti.

## Saturs
1. Tulko NOZĪMI, nevis latviešu vārdus. **Angļu teikums ir noteicošais**; latviešu tulkojums tikai parāda, kura nozīme domāta. Neko neizlaid un nepievieno.
2. Virsrakstā tikpat nozīmju kā avotā, tajā pašā secībā, katra ar lielo sākumburtu. Ja mērķvalodā divām nozīmēm ir VIENS UN TAS PATS vārds, pieliec īsu precizējumu iekavās: „Bank (Geldinstitut) • Bank (zum Sitzen)”.
3. Kartītē nozīmes sauc vienādi virsrakstā, skaidrojumā, piemēros un padomos (locīt drīkst; cits vārds tikai, ja teikumā citādi nevar). us-failā lieto tos pašus vārdus, ko tās pašas kartītes britu tulkojumā.
4. **Piezīmes par latviešu valodu („latviski…”, „latviešu…”, „mēs sakām”) lasītājam neder.** Pārraksti tā, lai tā ir PATIESA par mērķvalodu, vai, ja tur slazda nav, uzraksti neitrālu, noderīgu un patiesu piezīmi par to pašu angļu vārdu tajā pašā rindā. Tas pats rindām, kas brīdina no latviešu lasītāja kļūdas: „X ir Y, nevis Z” jābūt loģiskam mērķvalodā. Latvija, Rīga un latviešu valoda piemēros (E, C) paliek.
5. **Stāvi:** LV skaita no pirmā stāva. GB *second floor* = LV trešais, ASV *second floor* = LV otrais. Raksti tā, kā skaita mērķvalodā; sk. valodas noteikumus.
6. Piemēri dabiski, kā runātu dzimtais. Personvārdi paliek angliski, vietvārdi pēc mērķvalodas tradīcijas. *you* = „tu” forma, ja nav skaidrs, ka runā ar svešu cilvēku vai klientu.
7. „Galvenā doma:” → valodas noteikumos dotais teksts.
8. Gramatikas termini mērķvalodas skolas valodā. „sarunvalodā” nav „sarunā”.
9. Nepareizos angļu paraugus („in home”) atstāj pēdiņās bez krāsas, burtiski.
10. Izrunas pierakstus latviešu burtiem („ou”, „poust”) pārraksti mērķvalodas burtiem tā, lai lasītājs izrunā pareizi.
11. Latviešu saīsinātos teikumus izvērs dabiskā teikumā, nekopē konstrukciju: „Par cilvēku tas ir…” → „Ja runa ir par cilvēku, *x* nozīmē…”; „Nozīmi rāda papildinātājs” → „Nozīmi pazīst pēc papildinātāja”; „saka ar *with*” → „angliski lieto *with*”.
12. „amerikāņi/briti saka” — apgalvojumu nemaini. Vienā teikumā nejauc uzrunu ar bezpersonas formu.
13. Neko neizdomā. Ja LV vai angļu tekstā redzi kļūdu, tulko pareizi un pieraksti atskaitē. Nekas nepaliek netulkots, neviena latviešu vārda.
14. Violeto neliek vārdam, kam vajag CITU angļu vārdu („Skolas tāfele ir *blackboard*”: „tāfele” bez krāsas).

## Pārbaude un kārtība
- **Vārdnīca ir OBLIGĀTA** (lietotāja noteikums 24.12.2026.): katru nozīmes vārdu (virsraksts, violetais, C kreisā puse) meklē valodas normatīvajā vārdnīcā vai citā autoritatīvā avotā un salīdzini arī vārdnīcas NOZĪMI, dzimti un locījumu. Atmiņa un Hunspell to neaizstāj. LB: `python3 courses/es/tools/claude_threads/lod.py` (zars `spanu-valoda`) vai lod.lu API. Ko vārdnīcā neatrod, pieraksti šaubu failā ar piezīmi „nav vārdnīcā”.
No `courses/en`: `python3 tools/cards_i18n.py check <l> k-NN us-k-NN …` → KĻŪDAS 0; katru W rindu izskatīt.
Viens palīgs tulko, CITS izlasa visu un tikai ziņo (`/home/claude/w/kt/<l>/rev/k-NN.tsv`), Claude izvērtē katru atradumu, tad programma, tad nākamā valoda. Žurnāli: `cards/tulk/parbaude/<l>/`.

## Biežākās kļūdas (no DE, RU, UK pārbaudēm) — tulkotājs izvairās, pārbaudītājs meklē
- „Par laikapstākļiem *fine* ir…”, „Par sāpēm *x* nozīmē…” NAV burtiski („О погоде *fine* означает…”, „Про біль це…”), bet „Ja runa ir par laikapstākļiem, *fine* nozīmē…” tajā valodā.
- „Runā ar *to*”, „lieto ar *in*”, „biļete ar *for*” lasās kā „sarunājas ar *to*”: raksti „aiz *talk* liek prievārdu *to*”, „*trailer* lieto kopā ar prievārdu *for*”. Kails angļu vārds nestāv kā mērķvalodas lietvārda īpašības vārds („*Remote* vieta” → „vārds *remote* par vietu”).
- „ar laiku”, „ar cilvēku” → „kopā ar laika norādi”, „ja papildinātājs ir cilvēks”. „Šis vārds ir spožs par gaismu” → „nozīmē spožs, ja runa ir par gaismu”.
- Violetajā neliek noliegumu, palīgvārdu vai artikulu, kas nav nozīmes daļa („Не _объедайся_”, „keinen _Buckel_”).
- on Mondays / on Sundays (daudzskaitlis) = katru pirmdienu / svētdienu. „very” nepieliek, ja angliski tā nav, un neizlaiž, ja ir.
- Vārds, kas angliski ir daudzskaitlī/vienskaitlī, mērķvalodā var būt citādi: piezīme ir par ANGĻU vārdu, un apgalvojumam par mērķvalodu jābūt patiesam.
- Vienu un to pašu kļūdu labo gan k-, gan us-failā.
- (no PL) „Ēdienu pasūta ar *order*”, „istabu tīra ar *tidy up*”, „kurpes sien ar *tie*” lasās tā, it kā darbību veiktu ar vārdu: raksti „par ēdiena pasūtīšanu saka *order*”. „Vietu norāda ar *in*” → „vietu norāda aiz prievārda *in*”.
- T rindā „Ja teikumā ir X, runa ir par _darbības vārds_”: ja mērķvalodā aiz „runa ir par / jde o / ide o / radi se o” nevar stāvēt nenoteiksme, raksti „tad tas nozīmē _…_”.
- „Vārds ir skaitāms / neskaitāms” = gramatikas termins, ne „skaitās / ir svarīgs”. „Ar laiku” = „ar laika norādi”.
- Ja piezīme ir par ANGĻU vārdu („_Stari_ bieži ir daudzskaitlī”, „_Atcerēties_ ir oficiālāks nekā *remember*”), teikuma priekšmets ir angļu vārds: „nozīmē _stars_ vārds *ray* bieži ir daudzskaitlī”.
- „britu/amerikāņu angļu valoda” visos failos vienā un tajā pašā formā.
- Aiz „nozīmē” visu uzskaitījumu (arī „a kā lietvārds – …”) liec tajā pašā locījumā.
- on Mondays u. tml.: pēc tulkošanas palaid `python3 courses/en/tools/cards_dienas.py <l>` (rāda visas šādas rindas).
- „Nejauc *x* un *y*” → tā, kā saka mērķvalodā („nesajauc *x* ar vārdu *y*”). „biznesā” ≠ „veikalā”.
- „Aiz nozīmes _x_ seko *to*” → „nozīmē _x_ aiz vārda seko *to*”.
