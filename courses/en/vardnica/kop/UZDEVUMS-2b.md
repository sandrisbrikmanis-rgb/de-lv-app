# Ielikto labojumu pārlasīšana (tu NEesi autors)
Valodas kods `<l>` ir ziņā. Tikai ziņo; repo failus NELABO, git nelieto, palīgus nesauc. Raksti latviski. Vispirms izlasi `/home/claude/w/kop/val/<l>.md` un `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md`. Rīki (no `/home/claude/w`): `python3 kop/v.py <l> <vārdi> | --en | --kur '<regex>' | --sk k-05:117`. WebSearch un WebFetch drīkst; lapu, kas atsaka, neapiet.
1. `/home/claude/w/kt/<l>/ieliktie.tsv` (vieta, avota rinda, BIJA, IR, iemesls): izlasi KATRU rindu. Vai jaunais teksts ir gramatiski un nozīmē pareizs pēc ANGĻU avota, vai iemesls patiess, vai kartītē (`--sk`) un us- failā nekas nav palicis nesaskaņots (dzimte, locījums, violetais vārds, virsraksts)? Sērijveida labojumiem pietiek ar pašu rindu.
2. `/home/claude/w/<l>/citi-ieteikumi.tsv` (fails zem `/home/claude/w/es/`, rinda, bija, ir, iemesls, grupa): tā pati kļūda vācu, spāņu un Meksikas kursā, NAV ielikta. Izlasi KATRU. Tur mācāmā valoda ir vācu vai spāņu: vai labojums der arī tur?
3. Pameklē, vai tā pati kļūda nav palikusi (a) angļu kursā (`--kur`), (b) citos kursos (`python3 kop/citi.py <l> '<regex>'`).
Izvade `/home/claude/w/kt/<l>/2b/atzimes.tsv`, 5 lauki ar TAB: vieta (angļu kursam `k-05:117`; citiem kursiem `fails:rinda`), A|B, aizstājamais teksts burtiski (rindā vienreiz), jaunais teksts (liekam ieteikumam citos kursos: NELABOT), iemesls + avots. Atbildē ĪSI: cik izlasīts, katra apšaubītā vieta vienā rindā.
## Tīmekļa atļaujas (lietotājs 29.12. 10:35; attiecas TIKAI uz tulkošanu un tulkojumu pārbaudi)
1. Visus tulkošanai un pārbaudei vajadzīgos avotus (vārdnīcas, valsts valodas iestādes, prese) atvērt un lasīt uzreiz, sarunā par to nejautājot. Vajadzīgu avotu NEIZLAIST tikai tāpēc, ka varētu parādīties atļaujas logs.
2. Vispirms bezlīmita avoti un WebSearch; ar WebFetch pēc iespējas ņemt adreses no meklēšanas rezultātiem. Vārdnīcas vārda lapas adresi pēc zināma parauga drīkst veidot; citas adreses neminēt.
3. Ja lietotne logu tomēr parāda, to izlemj lietotājs. Kamēr gaida, darīt pārējo. Ja viņš atsaka, ņemt citu avotu.
4. Lapas, kas automātiskiem rīkiem aizliegtas, bloķē vai prasa cilvēka pārbaudi, neapiet. Ja cita avota nav, vārds paliek „neapstiprināts” un netiek mainīts.
5. Citiem darbiem (kods, publicēšana, e-pasts, maksājumi, dzēšana) šis noteikums neder.

**Gala atbilde: ne garāka par 6 rindām. Tīmekļa atļaujas logu negaidi: ja lapa uzreiz neatveras, ņem citu avotu.**
