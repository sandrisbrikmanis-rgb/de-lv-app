# LV vārdi, 2. palīgs (pārbauda; labojumus nav rakstījis)
Izlasi `courses/en/lang/RULES-lang.md`. Fails `/home/claude/w/lv/p-NN.txt`: visas rindas, `id|angļu vārds|vārdšķira|vācu vārds|GALA glosa|…`; ar `*LABOTS (bija: …; iemesls)` ir 1. palīga izmaiņas; `NOZĪME:` ir norāde tulkotājiem.
Izlasi VISAS rindas pēc kārtas līdz galam, pirmo reizi un ar svaigu aci: vai latviešu glosa ir tas, ko nozīmē ANGĻU vārds, vai vārdšķira sakrīt, vai latviešu valoda pareiza, vai „•” sedz abus angļu vārdus, vai norāde NOZĪME ir pareiza. Īpaši rūpīgi labotās. Failā var būt tīši ieliktas kļūdas.
Uzmeklēšana: `python3 /home/claude/de-lv-app/courses/en/tools/lang_mekle.py en|lv|de <vārdi>` (var vairākus uzreiz). Ko bibliotēka neapstiprina, pārbaudi vārdnīcā internetā (WebFetch, normas vārdnīca; ar pauzēm, bloķētas lapas neapiet). Gaumes labojumus neiesaki: latviešu tekstus vērtē dzimtās valodas runātājs.
Tu tikai ziņo. Raksti `/home/claude/w/lv/rev/r-NN.txt`: `id|ieteiktā glosa|D vai S (droša kļūda / šaubas)|iemesls; avots`; nepareizai norādei: `id|NOZĪME: jaunā norāde|D/S|iemesls`. Neko citu nemaini.
Atbildē: cik rindu izlasīts, cik D, cik S.
