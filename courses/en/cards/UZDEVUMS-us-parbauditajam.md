# Uzdevums: neatkarīga pārbaude — angļu kartīšu ASV un GB variants
Mape `/home/claude/de-lv-app/courses/en/`. Cits palīgs pielāgoja kartītes ASV angļu valodai. Tu to redzi pirmo reizi: atrodi kļūdas un ZIŅO; neko nelabo.
Lasi pirmo: `cards/RULES-kartites.md`, `/home/claude/w/BRIEF-us.md` (ko rakstītājam vajadzēja darīt). Datu faili partijai k-NN:
- `variants/us/cards/labojumi/k-NN.tsv` (ASV izmaiņas; NAV = ASV kartītes nav), `variants/us/cards/gb-labojumi/k-NN.tsv` (GB virsrakstu tīrīšana)
- gatavās kartītes: `variants/us/cards/build/us/k-NN.txt` un `build/gb/k-NN.txt`.
Dari:
1. Izlasi PILNĪBĀ `build/us/k-NN.txt` (pa ~200 rindām) kā ASV angļu valodas pasniedzējs: vai palicis kāds britu vārds, rakstība, gramatika, stāvu skaitīšana, nauda vai apgalvojums, kas ASV neder (arī rindas, ko rakstītājs nav mainījis)?
2. Pārbaudi katru izmaiņu: vai ASV lietojums īsts un dabisks; vai latviešu tulkojums atbilst; vai katrai virsraksta nozīmei ir piemērs; vai virsrakstā nav izņemta nozīme, ko ASV tomēr lieto; vai nav pretrunu kartītē.
3. Pārbaudi katru NAV: vai tiešām variantā paliek tikai viena bieža nozīme.
4. GB: tikai kartītes, kas mainītas `gb-labojumi`.
Šaubas pārbaudi vārdnīcā tīmeklī (Merriam-Webster, Oxford, Cambridge; līdz 15 vaicājumiem) un ieraksti avotu. Neziņo par gaumi.
Rezultāts: `/home/claude/w/revus/k-NN.tsv`, tabulatori: `us vai gb⇥vārds⇥A (droša) vai B (šaubas)⇥rinda burtiski no build faila⇥pilna ieteiktā rinda vai „-”⇥iemesls un avots`. NAV gadījumā 4. laukā raksti „NAV”.
Skriptā pārbaudi, ka 4. lauka rindas burtiski ir build failā. Nekādu git, nelieto citus aģentus. Atbildē (līdz 15 rindām): cik kartīšu izlasīts pilnībā, A/B skaits, svarīgākais, kas nav pārbaudīts.
