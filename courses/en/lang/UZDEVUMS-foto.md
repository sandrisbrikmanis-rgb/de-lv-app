# Uzdevums: vārdu pārbaude nofotografētā papīra vārdnīcā
Angļu valodas kurss; valoda <l>. Lietotājs atļāva izmantot savas vārdnīcas foto (tikai pārbaudei: vārdnīcas tekstu nekur nepārraksti, repo neliec nekad, atskaitē tikai vārds un lappuse).

**Darba lapa** `/home/claude/w/net/<l>/lapa.txt`: `id|angļu|nozīme|glosa|PĀRBAUDĀMS|vācu|1. palīga iemesls`. Jāapstiprina, ka vārds kolonnā PĀRBAUDĀMS valodā <l> pastāv un nozīmē to pašu, ko ANGĻU vārds. Vācu kolonna ir tilts: vācu vārds var būt plašāks par angļu, tāpēc skaties nozīmi. Ja ir fails `/home/claude/w/net/<l>/paliek.txt`, strādā tikai ar tā rindām.

**Foto** ir lietotāja datorā. Rīki: ToolSearch `select:mcp__remote-devices__device_list_dir,mcp__remote-devices__device_stage_files`. Mape `C:\Users\sandr\Desktop\X - Orbiglot\Foto vardnicas\<mape>`. Tikai lasi; datorā neko nemaini. Faili (WhatsApp) jākārto pēc laika un iekavu numura SKAITLISKI (bez numura = 0); idx no 0. Kura lappuse ir kurā foto, rakstīts pie valodas uzvednē.

**Gaita**
1. Vienreiz izgūsti mapes sarakstu (nerecursive) un izveido karti idx → fails (karti saglabā `/home/claude/w/net/<l>/foto-karte.json`).
2. Sāc ar virzienu vācu → <l>: vācu vārdam aprēķini aptuveno lappusi (izlases foto galvenes, tad interpolē pēc alfabēta). Ņem lapas pa ≤50 vienā stage izsaukumā; blakus vārdiem viena lapa der vairākiem. Lapu apskati ar Read; ja teksts sīks, izgriez un palielini ar Pillow savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX`.
3. Ko nav vācu pusē, meklē <l> → vācu pusē.
4. Ko foto nav (vārdkopas, jauni vārdi), pārbaudi internetā: WebSearch / WebFetch vispirms normas vārdnīcā, tad laikrakstos vai iestāžu lapās. Bloķētas lapas neapiet; ar pauzēm.

**Izvade** `/home/claude/w/net/<l>/spriedumi.txt`, KATRAI rindai no darba lapas viena rinda: `id|spriedums|glosa|avots`
- `OK` — apstiprināts (glosa kā ir); avots: „foto lpp. 123” vai tīmekļa adrese.
- `LABOT` — glosa nav pareiza vai ir skaidri labāks vārds; kolonnā glosa PILNA jaunā glosa (varianti ar „ • ”, ne vairāk kā 3; slāvu valodās veidu pāris = viens variants); avots, kas to pierāda.
- `NAV` — neviens avots neapstiprina, bet kļūda arī nav pierādīta; avots: kur meklēts.
Neizdomā avotus: raksti OK tikai tad, ja pats to redzēji. Rakstību saglabā kā glosā (lielie burti, apostrofi). Repo failus nemaini.

**Atbildes ziņa: tikai VIENA rinda**, piem. „gatavs: 111 rindas, OK 95, LABOT 6, NAV 10”.
