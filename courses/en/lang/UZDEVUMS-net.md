# Uzdevums: vārdu pārbaude vārdnīcās internetā
Angļu valodas kurss; valoda <l>. Šos vārdus tulkotājs nevarēja apstiprināt bibliotēkā.

**Darba lapa** `/home/claude/w/net/<l>/paliek.txt`: `id|angļu|nozīme|glosa|PĀRBAUDĀMS|vācu|1. palīga iemesls`. Jāapstiprina, ka vārds vai vārdkopa kolonnā PĀRBAUDĀMS valodā <l> pastāv, ir pareizi uzrakstīts, dabiski lietots un nozīmē to pašu, ko ANGĻU vārds (skat. nozīmi). Vācu vārds ir tikai palīgs.

**Kur meklēt (šādā secībā)**
1. Izlasi `/mnt/user-data/uploads/X - Orbiglot/Biblioteka/<L>/00 Par valodu.md` (ja ir): kuras vārdnīcas ir autoritatīvas un kuras lapas automātiskiem rīkiem aizliegtas. Tajā pašā mapē var būt gatavs skripts šīs valodas vārdnīcai (piem. fj.py, rechko.py, fran.py, et_sv.py, hjp.py, drmj.py, lod.py); to drīksti lietot.
2. Normas un skaidrojošās vārdnīcas internetā: ar skriptu/curl vai WebFetch. Starp pieprasījumiem vismaz 1 s pauze, nekad paralēli uz vienu lapu.
3. Vārdkopām un jauniem vārdiem: WebSearch ar precīzu vārdkopu <l> valodā; der iestāžu lapas, laikraksti, žurnāli, uzņēmumu lapas šajā valodā, kur redzams tieši šis lietojums un nozīme. Ja var, vienā meklējumā pārbaudi vienu vārdkopu.
Lapas, kas bloķē, prasa pieteikties vai cilvēka pārbaudi, neapiet: ņem citu avotu. Ja adrese prasa atļauju un to nedod, dodies tālāk.

**Izvade** `/home/claude/w/net/<l>/spriedumi.txt`, KATRAI rindai no darba lapas viena rinda: `id|spriedums|glosa|avots`
- `OK` — apstiprināts (glosa kā ir); avots: lapas adrese, kur to redzēji.
- `LABOT` — glosa nav pareiza vai avots skaidri rāda labāku vārdu; kolonnā glosa PILNA jaunā glosa (varianti ar „ • ”, ne vairāk kā 3; slāvu valodās veidu pāris = viens variants); avots, kas to pierāda, un īss iemesls.
- `NAV` — neviens avots neapstiprina, bet kļūda arī nav pierādīta; avots: kur meklēts.
Neizdomā avotus: raksti OK tikai tad, ja pats to redzēji. Gaumes labojumus neiesaki. Rakstību saglabā kā glosā (lielie burti, apostrofi). Raksti failā pa daļām (ik pa ~25 rindām), lai nekas nepazūd. Repo failus nemaini; pagaidu failus tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX`.

**Atbildes ziņa: tikai VIENA rinda**, piem. „gatavs: 57 rindas, OK 48, LABOT 5, NAV 4”.
