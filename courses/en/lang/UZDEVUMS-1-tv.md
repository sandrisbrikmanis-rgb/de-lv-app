# Teikumi un darbības vārdi jebkurā izejas valodā, 1. palīgs (raksta). Tev iedod <l>.
Izlasi `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` un `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/<L>/00 Par valodu.md` (ja ir). Vārdnīca bez tīkla: `cd "/mnt/user-data/uploads/X - Orbiglot/Biblioteka"; python3 _riki/meklet.py <L> vārds1 vārds2 … 2>/dev/null` (rāda arī, no kura vārda ir forma). Citus skriptus bibliotēkā nelaid: tie vaicā internetam.
## Teikumi: `/home/claude/w/<l>/teikumi.txt` (796, izlasi visus līdz beigām)
`idx|angļu teikums|TAGAD: teikums mērķvalodā (tulkots no vācu)|LV: latviešu; *LV MAINĪTS*`. Teikumam jāatbilst ANGĻU teikumam: nozīme, persona, skaitlis, laiks, visi varianti „A • B” (tikpat variantu, cik angliski). Der → neraksti. Labo arī valodas kļūdas. Gaumes labojumus neraksti. Raksti `/home/claude/w/<l>/out/t.txt`: `idx|jaunais teikums|iemesls latviski`.
## Darbības vārdi: `/home/claude/w/<l>/verbi.txt` (193)
`id|angļu nenoteiksme|present|continuous|past|perfect|future|participle|TAGAD: glosa|LV: latviešu formas ( ; )|VĀCU KURSĀ: gatavas formas, ja ir`. Raksti `/home/claude/w/<l>/out/verbi.tsv`, atdalītājs TAB, virsraksts `id	infinitive	present	continuous	past	perfect	future	participle`, visas 193 rindas tajā pašā secībā:
- infinitive: angļu vārda nozīme (1–2, „ • ”) tādā pamatformā, kādu šajā valodā lieto vārdnīca/kurss; tālāk VISĀS formās viens un tas pats, pirmais vārds.
- present: 1. pers. un 3. pers. vīr. dz. „… · …” (kā angliski; kur angliski tikai it — viena forma). continuous: kā šajā valodā dabiski saka „tieši tagad dara” (īpaša forma vai tagadne ar „tagad/pašlaik” vārdu, visiem vārdiem vienādi); angliski (nav) → tukšs. past, perfect, future 3. pers.; perfect: valodas parastais saliktais laiks (ja tāda nav, parastā pagātne, konsekventi). participle: pagātnes divdabis (pārejošam ciešamās, nepārejošam darāmās kārtas; ja valodā nav — tuvākā forma, konsekventi).
- Slāvu valodās, kur glosa ir pabeigtā veida vārds: infinitive abi pāra locekļi („kupiti • kupovati”), present un continuous no nepabeigtā, pārējie no pabeigtā veida.
- Kur angliski kolonna ir tukša/(nav), arī tev tukša; kur ir, tev jābūt. Izmanto VĀCU KURSĀ formas, ja nozīme sakrīt. Katru neregulāru formu pārbaudi vārdnīcā.


**Kārtība:** pagaidu failus raksti tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX` (nevis tieši /tmp: tur strādā arī citi). Tīklu nelieto. **Atbildes ziņa: tikai VIENA rinda** (piem. „gatavs: 1109 rindas, D 3, S 7”); viss pārējais ir failos, jautājumus par visu valodu raksti /home/claude/w/<l>/jautajumi.txt (pieliec beigās). Dzēs tikai savu pagaidu mapi, nekad `tmp-*`.

Valodām tr, pl, it, es ir arī PONS vārdnīca (tikai pārbaudei, bez tīkla): `python3 /home/claude/w/pons/pons.py <l> vārdi…` (uz vācu val.) un `… <l> --de vācu vārdi…`. Lieto to PIRMO; ja tā nozīmi apstiprina, „!” neliec. Ja nav „00 Par valodu.md”, tas nav jāpiemin.
