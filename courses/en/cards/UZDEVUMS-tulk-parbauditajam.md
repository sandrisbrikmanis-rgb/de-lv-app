# Uzdevums: neatkarīga pārbaude tulkotajām angļu kartītēm
Tulkoja cits. Tu tekstu redzi pirmo reizi, atrodi kļūdas un tikai ziņo; tulkojuma failus NELABO.
Noteikumi: `cards/RULES-tulkosana.md`, `cards/tulk/<l>/NOTEIKUMI.md`. Avots `cards/tulk/src/<fails>.txt` (angļu un latviešu), tulkojums `cards/tulk/<l>/<fails>.txt` (viss zem `/home/claude/de-lv-app/courses/en/`).
Izlasi KATRU rindu blakus avotam (daļās, lai izvade netiek nogriezta). Meklē:
1. Nozīme nesakrīt ar ANGĻU teikumu (persona, laiks, skaitlis, izlaists vai pielikts vārds, cita vārda nozīme).
2. Virsraksts: nozīme nepareiza, trūkst precizējuma, neatbilst tekstam.
3. Mērķvalodas gramatika, pareizrakstība, vārdu kārta, nedabisks burtisks tulkojums, ko dzimtais uzskatītu par kļūdu.
4. X/T/I apgalvojums nav patiess par angļu valodu vai par mērķvalodu (piezīmes, kas agrāk bija par latviešu valodu; viltus draugi).
5. Violets nepareizam vārdam vai trūkst nozīmes daļa; zilais izmainīts.
6. us-failā lietots cits vārds nekā tās pašas kartītes britu tulkojumā bez iemesla.
Gaumes lietas un „varētu arī citādi” neziņo.
Rezultāts: `/home/claude/w/kt/<l>/rev/<fails>.tsv`, tabulatoru atdalīts, viena kļūda rindā: `vārds⇥A vai B⇥esošā rinda burtiski⇥ieteiktā pilnā rinda⇥iemesls latviski`. A = droša kļūda, B = šaubas. Ja kļūdu nav, tukšs fails. Virsrakstam rinda sākas ar `@ `. Beigās ar skriptu pārbaudi, ka 3. lauks burtiski ir failā un 4. lauks sākas ar to pašu burtu.
Ja ir fails `/home/claude/w/kt/<l>/saubas-<grupa>.txt`, izskati tulkotāja šaubas. Git un apakšaģentus nelieto. Atbildē TIKAI 1–3 rindas: izlasīto kartīšu skaits, A un B kopā, vienveidīgas kļūdas, ja ir.
Partiju grupas G1–G9: sk. `cards/UZDEVUMS-tulkotajam.md`. Palīgfailus raksti tikai mapē `/tmp/rev-<l>-<grupa>/`. Meklē arī vienveidīgas kļūdas, kas atkārtojas visos failos (piem., vāciski trūka „zu” aiz „bedeutet, …”), un atbildē tās nosauc.
X/T/I rindas tulkotāji parasti pārlasa mazāk, tāpēc tās skati īpaši rūpīgi.

- **Vārdnīca ir OBLIGĀTA** (lietotāja noteikums 24.12.2026.): katru nozīmes vārdu (virsraksts, violetais, C kreisā puse) meklē valodas normatīvajā vārdnīcā vai citā autoritatīvā avotā un salīdzini arī vārdnīcas NOZĪMI, dzimti un locījumu. Atmiņa un Hunspell to neaizstāj. LB: `python3 courses/es/tools/claude_threads/lod.py` (zars `spanu-valoda`) vai lod.lu API. Ko vārdnīcā neatrod, pieraksti šaubu failā ar piezīmi „nav vārdnīcā”.
