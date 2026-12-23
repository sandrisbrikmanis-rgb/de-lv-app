# Spāņu skaidrojošo kartīšu tulkošana (1 371 kartīte, 31 valoda)

Avots: `cards/nozimes/txt/k-NN.txt` + `paraugs.txt` (LV, lietotājs apstiprinājis 2026-12-23). Rezultāts: `cards/nozimes/tulk/<l>/k-NN.txt`; rīks no tā uzbūvē `cards/nozimes/<l>/k-NN.json`. Valodas noteikumi: `cards/nozimes/tulk/<l>/NOTEIKUMI.md`.

## Izvades formāts — spāņu teikumus NERAKSTI, tos ieliek rīks
```
@ spāņu vārds | Nozīme • Nozīme
X …(3 rindas)
E tikai tulkojums (5 rindas, tādā pašā secībā)
C nozīme = tikai piemēra tulkojums (3 rindas)
T …(2 rindas)
I …(2 rindas)
```
- Tās pašas kartītes un rindas tajā pašā secībā kā LV failā. K rindas neraksti.
- Starp kartītēm viena tukša rinda. `@` rindas spāņu vārds burtiski kā LV.
- `*…*` = zils = spāņu vārds vai frāze, burtiski kā LV rindā. `_…_` = violets = nozīme mērķvalodā, tieši tādā formā, kā tekstā, vesels vārds vai vārdi. C rindās krāsu zīmju nav. Zīmes `*`, `_`, ` = `, ` | ` citādi nelieto; C rindā tieši viens ` = `.
- Katrā E rindā vismaz viens violets. Violets ir tikai kartītes vārda nozīme, nevis viss teikums, palīgvārds vai cita vārda nozīme.

## Saturs
1. Tulko NOZĪMI, nevis latviešu vārdus. Spāņu teikums ir noteicošais: tulko to, latviešu tulkojums tikai parāda, kura nozīme domāta. Neko neizlaid (por favor, ya, hoy) un nepievieno.
2. Virsrakstā tikpat nozīmju kā LV, tajā pašā secībā, katra ar lielo sākumburtu. Ja mērķvalodā divām nozīmēm ir VIENS UN TAS PATS vārds, pieliec īsu precizējumu iekavās: „Bank (Geldinstitut) • Bank (zum Sitzen)”.
3. Kartītes iekšienē nozīmes sauc vienādi virsrakstā, skaidrojumā, piemēros un padomos (locīt drīkst; cits vārds tikai, ja teikumā citādi nevar).
4. **Piezīmes par latviešu valodu („latviski…”, „latviešu…”) lasītājam neder.** Pārraksti tā, lai tā būtu PATIESA par mērķvalodu, vai, ja mērķvalodā slazda nav, uzraksti neitrālu, noderīgu piezīmi par to pašu spāņu vārdu tajā pašā rindā. Mērķvalodas nosaukumu min tikai, ja salīdzina valodas. Tas pats „Svarīgi” rindām, kas brīdina no latviešu lasītāja kļūdas: „X ir Y, nevis Z” jābūt loģiskam mērķvalodā (viltus draugi, viens vārds vairākām lietām). Dzimtes piezīme ir tikai par spāņu vārdu.
   Piemēros (E, C) Latvija un latviešu valoda paliek.
5. **Stāvi:** LV skaita no pirmā stāva (segundo piso = trešais stāvs). Mērķvalodā raksti tā, kā skaita tur; sk. valodas noteikumus.
6. Piemēri dabiski, kā runātu dzimtais runātājs. tú → „tu” forma; usted → pieklājības forma. Spāņu personvārdi paliek, vietvārdi pēc mērķvalodas tradīcijas.
7. „Galvenā doma:” → valodas noteikumos dotais teksts.
8. Gramatikas termini mērķvalodas skolas valodā; spāņu laiku nosaukumi paliek spāniski (indefinido, subjuntivo). „sarunvalodā” nav „sarunā”.
9. Nepareizos spāņu paraugus („un medio litro”) atstāj pēdiņās bez krāsas, burtiski.
10. Domuzīme skaidrojumos „ — ” kā LV (LT, ET, HU, PL, CS, SK, NL: „ – ”). Nekas netulkots, nekādu latviešu vārdu. Neko neizdomāt; ja LV šķiet kļūdains, tulko pareizi un pieraksti atskaitē.

11. **Latviešu saīsinātos teikumus izvērs dabiskā mērķvalodas teikumā**, nekopē konstrukciju: „Matus žāvē ar *secar*” = „matu žāvēšanai spāniski lieto vārdu *secar*” (nevis žāvē ar rīku!); „Kam, pasaka ar *a*”; „Nozīmi rāda papildinātājs” (nozīmi pazīst PĒC papildinātāja); „vārds nemaina dzimti” (= forma nemainās pēc dzimtes); „Par sekām saka…”.
12. Vienā teikumā nejauc uzrunu („tu”) ar bezpersonas formu.

## Pārbaude
No `courses/es`: `python3 tools/check_nozimes_lang.py <l> k-NN …` → KĻŪDAS 0; W rindas izskatīt katru.

## Kārtība
Viens palīgs tulko, CITS izlasa visu un tikai ziņo (`/home/claude/w/tr/<l>/rev/k-NN.tsv`), Claude katru atradumu izvērtē un ievieš, tad programma, tad nākamā valoda. Žurnāli: `cards/nozimes/parbaude/<l>/`.

## Biežākās kļūdas (no DE, EN, RU, UK pārbaudēm) — tulkotājs izvairās, pārbaudītājs meklē
- „Par cilvēku tas ir…”, „Par naudu *x* nozīmē…” NAV burtiski („О человеке это…”, „About a person it means…”), bet „Ja runa ir par cilvēku, *x* nozīmē…”.
- „dara ar *verbo*”, „saka ar *con*”, „iet ar prievārdu *a*” → „spāniski to izsaka ar darbības vārdu *verbo*” / „«žāvēt matus» spāniski ir *secar*”.
- „Pirms cilvēka liek *a*” → „Pirms vārda, kas apzīmē cilvēku, …”.
- „Muša ir ar artikulu” → „Nozīmē «muša» vārds stāv ar artikulu”: gramatikas piezīme ir par SPĀŅU vārdu, nevis par mērķvalodas vārdu.
- „ar laiku”, „darbā”, „veselības tematā” → „kopā ar laika norādi”, „profesionālajā dzīvē”, „runājot par veselību”.
- „en voz alta” = balsī (out loud), nevis „skaļā balsī”. „no hay luz” = nav elektrības. „me duele … mala postura” = slikta stāja.
- „I” rindās violeto neliek vārdam, kam vajag CITU spāņu vārdu („Školas tāfele ir *la pizarra*”: „tāfele” bez krāsas).
- Uzrunas forma: pon, haz, ven = tu; ponga, haga, venga = pieklājības forma.
- „los domingos / los sábados” (daudzskaitlis) = katru svētdienu, ne viena svētdiena; „un piso con dos habitaciones” Spānijā = divas guļamistabas.
