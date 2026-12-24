# 36.–41. gramatikas lapas tulkošana (<l> = tava valoda)
1. Izlasi `/home/claude/w/gt/NOTEIKUMI.md` un `NOTEIKUMI2.md` (4. un 5. punkts) — tie ir spēkā, izņemot rindu skaitu un failu nosaukumus. Valodas noteikumi: `/home/claude/sv/courses/es/cards/nozimes/tulk/<l>/NOTEIKUMI.md`.
2. 1.–35. lapa jau ir iztulkota un pārbaudīta: `/home/claude/w/gt/<l>.txt` (1–2448; oriģināls ar to pašu numuru `lv.txt`). Izlasi 1–110, 671–752 (11. lapa), 1160–1330 un ar grep atrodi, kā līdz šim saukts: „vēlējuma forma”, „parastā forma”, „pamatforma”, „prievārds”, „papildinātājs”, „patskanis”, „Īss pārskats”, „Vārdiņi”, „Uzmanies”, „Pārtulko”, lapu nosaukumi („Pagātne”, „Saikļi”, „Kad, lai, pirms”, „Šaubas, vēlēšanās, jūtas, „pat ja””, „Es gribu, lai tu…”, „Darbības vārds ar prievārdu”, „Vārds ar se un bez se”, „Man sāp, mani interesē”, „Ieteicams pēc lapas”). Lieto TIEŠI TOS PAŠUS terminus, nosaukumus, uzrunu un pēdiņas.
3. Avots `/home/claude/w/gt/lv3.txt` (2449–2896, 448 rindas; aiz `[...]` ir spāņu teikums, no kura tulko nozīmi). Raksti `/home/claude/w/gt/<l>-n3.txt` (`nr|tulkojums`, visi numuri). Tad `python3 /home/claude/w/gt/apv3.py <l>` → KĻŪDAS 0, brīdinājumus izskati.
4. Pielāgo: ja skaidrojums balstās uz latviešu valodu, pārraksti to, lai tas būtu patiess par <l> un noderīgs. Īpaši:
   - 36: „pazaudēju (tagad/vakar)” – <l> tagadne un pagātne; laiks piemēros: *pidió, leyó, trajo* = pabeigta pagātne, *he resuelto, has devuelto* = kā līdz šim 1. lapā.
   - 37: „Latviski otrajā daļā parasti ir „atnāktu”, „būtu”, „zinātu”” → kāda forma tad ir <l>. Teikums *Quería que vinieras* dabiski <l> valodā, bet lai redzams, ka runa ir par pagātni.
   - 38: „ļaut”, „aizliegt”, „nav vajadzīgs, lai…” dabiski <l>.
   - 39: „Dažreiz…”, „ar darbu / par…”: prievārdi <l> valodā; *preferir A a B*.
   - 40: *no… hasta* „burtiski „ne… līdz”, bet nozīmē „tikai””: pārraksti, kā to saka <l> (angļu „not until”, vācu „erst”, poļu „dopiero” …); *otro* bez *un*; *aún* / *aun*; *por poco* ar tagadni par pagātni.
   - 41: *me gusta el vecino* / *me cae bien*; *me siento* (jūtos / apsēžos); *te sientes / te sientas*.
   Skaidrojumā „tas/to” par *lo* un *eso* esi precīzs.
5. Kartītēm (`[kartīte]`) viena skaidra atbilde: ja <l> nerāda dzimti, tu/Jūs, laiku (piem., pabeigta pagātne pret *he cantado*), darītāju vai izvēlēto izteicienu, saglabā vai pieliec īsu norādi iekavās.
6. Beigās pārlasi VISU `<l>-view3.txt` pret spāņu teikumu un izlabo kalkus (labo `<l>-n3.txt`, vēlreiz apv3.py). `<l>.txt` pats nelabo. Tīmekli un git nelieto, palīgus nelaid, citus failus nemaini. Atbildi ļoti īsi: rindu skaits, ko pielāgoji, šaubas (numuri).
**Papildus (atrasts angļu valodā):** 2783 un 2785 „labs / slikts iemesls” (*gracias a* / *por culpa de*) — nedrīkst nozīmēt „pamatots / nepārliecinošs iemesls”; domāts: iemesls, kas devis ko labu / ko sliktu. 2833 *la fiebre* nav gaisa temperatūra.
**LV precizēts 15:00:** 2489 (*construí*, *construyó* ir ar zīmi, *construiste* bez), 2783/2785 („kaut kas labs / slikts” = iemesls bija kaut kas labs / slikts), 2869 (parasti *va*, nevis vienmēr). Tulkojumam jāatbilst jaunajam LV tekstam.
