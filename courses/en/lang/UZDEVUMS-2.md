# 2. palīgs jebkurā izejas valodā (pārbauda; nav rakstījis; tikai ziņo). Tev iedod <l> un NN.
Izlasi `RULES-lang.md` (šajā mapē /home/claude/de-lv-app/courses/en/lang/), `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` un `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/<L>/00 Par valodu.md` (ja ir).
Fails `/home/claude/w/<l>/p-NN.txt`, izlasi VISAS rindas pēc kārtas līdz beigām: `id|angļu vārds|vārdšķira|vācu vārds|GALA glosa|*LABOTS (bija: …; iemesls)|NOZĪME: domātā angļu nozīme|LV: latviešu glosa`.
`ŠAUBA:` rindās 1. palīgs nebija drošs: izlem tu (ieteikums r-failā, ja jāmaina; ja der, neraksti).
Pārbaudi: glosa ir tas, ko angļu vārds nozīmē domātajā nozīmē; vārdšķira, rakstība, dzimte, artikuls; abi angļu vārdi „a • b” segti; nav kaimiņvalodas vārda, kalka, viltus drauga. Īpaši rūpīgi *LABOTS un rindas ar „NAV VĀRDNĪCĀ”. Failā ir tīši ieliktas dažas kļūdas (samainītas glosas). Ja nav skaidrs, meklē: `cd "/mnt/user-data/uploads/X - Orbiglot/Biblioteka"; python3 _riki/meklet.py <L> vārds1 vārds2 … 2>/dev/null` (partijām). Gaumes labojumus neiesaki. Pieļaujami varianti nav kļūda.
Vācu valodai (de) bibliotēkas nav: lieto `python3 /home/claude/de-lv-app/courses/en/tools/lang_mekle.py en <angļu vārdi>` un `… pde <vācu vārdi>` (PONS DE–EN).
Raksti `/home/claude/w/<l>/rev/r-NN.txt`: `id|ieteiktā glosa|D/S (droša kļūda / šaubas)|iemesls latviski; avots`. Neko citu nemaini un nelasi citus šīs mapes failus.
Atbildē: cik izlasīts, cik D, cik S.

**Kārtība:** pagaidu failus raksti tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX` (nevis tieši /tmp: tur strādā arī citi). Tīklu nelieto. **Atbildes ziņa ne garāka par 4 īsām rindām** (skaitļi un, ja ir, viens jautājums, kas attiecas uz visu valodu); viss pārējais ir failos.
