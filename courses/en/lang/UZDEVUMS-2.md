# 2. palīgs jebkurā izejas valodā (pārbauda; nav rakstījis; tikai ziņo). Tev iedod <l> un NN.
Izlasi `RULES-lang.md` (šajā mapē /home/claude/de-lv-app/courses/en/lang/), `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` un `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/<L>/00 Par valodu.md` (ja ir).
Fails `/home/claude/w/<l>/p-NN.txt`, izlasi VISAS rindas pēc kārtas līdz beigām: `id|angļu vārds|vārdšķira|vācu vārds|GALA glosa|*LABOTS (bija: …; iemesls)|NOZĪME: domātā angļu nozīme|LV: latviešu glosa`.
`ŠAUBA:` rindās 1. palīgs nebija drošs: izlem tu (ieteikums r-failā, ja jāmaina; ja der, neraksti).
Pārbaudi: glosa ir tas, ko angļu vārds nozīmē domātajā nozīmē; vārdšķira, rakstība, dzimte, artikuls; abi angļu vārdi „a • b” segti; nav kaimiņvalodas vārda, kalka, viltus drauga. Īpaši rūpīgi *LABOTS un rindas ar „NAV VĀRDNĪCĀ”. Failā ir tīši ieliktas dažas kļūdas (samainītas glosas). Ja nav skaidrs, meklē: `cd "/mnt/user-data/uploads/X - Orbiglot/Biblioteka"; python3 _riki/meklet.py <L> vārds1 vārds2 … 2>/dev/null` (partijām). Gaumes labojumus neiesaki. Pieļaujami varianti nav kļūda.
Vācu valodai (de) bibliotēkas nav: lieto `python3 /home/claude/de-lv-app/courses/en/tools/lang_mekle.py en <angļu vārdi>` un `… pde <vācu vārdi>` (PONS DE–EN).
Raksti `/home/claude/w/<l>/rev/r-NN.txt`: `id|ieteiktā glosa|D/S (droša kļūda / šaubas)|iemesls latviski; avots`. Neko citu nemaini un nelasi citus šīs mapes failus.


**Kārtība:** pagaidu failus raksti tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX` (nevis tieši /tmp: tur strādā arī citi). Ko bibliotēka neapstiprina, pārbaudi vārdnīcā internetā (WebFetch, normas vārdnīca; ar pauzēm, bloķētas lapas neapiet). **Atbildes ziņa: tikai VIENA rinda** (piem. „gatavs: 1109 rindas, D 3, S 7”); viss pārējais ir failos, jautājumus par visu valodu raksti /home/claude/w/<l>/jautajumi.txt (pieliec beigās). Dzēs tikai savu pagaidu mapi, nekad `tmp-*`.

Islandiešu valodai (is) BÍN darbojas bez tīkla: `python3 -c "from islenska import Bin; print(Bin().lookup('vārds')[1][:3])"` (tukšs = formas nav). Glosa ar defisi (iðnaðar-) atļauta tikai tad, ja īpašības vārda nav.
Ja vārds paliek, kā ir, r-failā to neraksti.

Nynorsk (nn): nenoteiksmes -e/-a jaukums nav kļūda (galotni pēc tam vienādo skripts), to neraksti.

Valodām tr, pl, it, es ir arī PONS vārdnīca (tikai pārbaudei, bez tīkla): `python3 /home/claude/w/pons/pons.py <l> vārdi…` (uz vācu val.) un `… <l> --de vācu vārdi…`. Lieto to PIRMO; ja tā nozīmi apstiprina, „!” neliec. Ja nav „00 Par valodu.md”, tas nav jāpiemin.
