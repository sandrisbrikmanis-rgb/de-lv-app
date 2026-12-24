# Uzdevums: vai vecās kartītes gramatika ir jaunajās lapās
Spāņu kurss latviešiem. 1 021 veco kartīti pārcels uz arhīvu. Vispirms jāzina, vai kaut kas svarīgs nepazūd.
Tu TIKAI ZIŅO. Neko nelabo, tīmekli un git nelieto, citus failus neaiztiec.

1. Izlasi VISU `/home/claude/w/arh/lapas.txt` (35 gramatikas lapas, ~155 KB; lasi pa daļām).
2. Izlasi savu failu `/home/claude/w/arh/d<N>.tsv`: kartītes numurs, spāņu vārds, tēmas, īss kopsavilkums, ko kartīte māca.
3. Katrai rindai izlem, vai tas ir atrodams 35 lapās vai nodarbībās (`/home/claude/w/arh/nodarbibas.txt`; tajā meklē ar grep). Darbības vārdu formu tabulas (laiki, formas) kursā jau ir atsevišķi, tāpēc trūkstoša atsevišķa vārda forma nav zudums.
4. Ja kopsavilkums neskaidrs, atver pašu kartīti: `grep -l '"id": "b1:3699"' /home/claude/sv/courses/es/cards/lv/*.json`.

Kas ir zudums: LIKUMS vai bieži lietots izteiciens / prievārds / ser vai estar / dzimtes izņēmums, kura nav nekur citur un kura trūkums liktu skolēnam kļūdīties. Vērtē lietderību:
- A = svarīgi (biežs A1–B1 vārds vai likums, bez kura kļūdās bieži)
- B = noderīgi (B1–B2, retāk)
Retus vārdus, sinonīmu nianses, vārdu izvēli un vienreizējas piezīmes NERAKSTI. Pirms raksti „nav”, vienmēr pārbaudi ar grep abos failos (arī citu formu).
Vienādus zudumus apvieno vienā rindā.

Rezultāts `/home/claude/w/arh/r<N>.tsv`, atdalīts ar TAB, viena rinda = viens zudums:
svarīgums (A/B) | kartīšu numuri | kas trūkst, pilnā latviešu teikumā | spāņu piemērs — latviešu tulkojums (pilni teikumi) | kurā lapā (01–35) to pieliktu

Beigās ziņo īsi latviski: cik rindu izlasīji, cik A, cik B, par ko šaubies.
