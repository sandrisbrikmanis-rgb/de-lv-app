# Uzdevums: angļu kartīšu tulkotājam
Mape `/home/claude/de-lv-app/courses/en`. Izlasi pirmos: `cards/RULES-tulkosana.md` un `cards/tulk/<l>/NOTEIKUMI.md`; parauga labam rezultātam ieskaties `cards/tulk/de/paraugs.txt` (vācu, gatavs).
Avots `cards/tulk/src/<fails>.txt`, raksti `cards/tulk/<l>/<fails>.txt`. Katrai partijai vispirms k-fails, tad us-fails ar tiem pašiem vārdiem. Avotu lasi daļās, lai izvade netiek nogriezta; tulkojumu raksti pats (bez mašīntulkošanas skriptiem). Pēc katra faila `python3 tools/cards_i18n.py check <l> <fails>`: izlabo visas E, izskati W (vārdnīca nepazīst daļu pareizu vārdu). Beigās vienu reizi pārlasi visu pret angļu teikumiem.
Citus failus neaiztiec; palīgfailus tikai `/tmp/<l>-<pirmais fails>/`; git un apakšaģentus nelieto.
Šaubas un pamanītās avota kļūdas ieraksti `/home/claude/w/kt/<l>/saubas-<grupa>.txt` (pārbaudītājs to izlasīs). Atbildē TIKAI 1–2 rindas: grupa, kartīšu skaits, KĻŪDAS skaits, īstas avota kļūdas.

Partiju grupas: G1 = paraugs, us-paraugs, k-01…k-03 + us; G2 = k-04…06 + us; G3 = k-07…09 + us; G4 = k-10…12 + us; G5 = k-13…15 + us; G6 = k-16…18 + us; G7 = k-19…21 + us; G8 = k-22…24 + us; G9 = k-25…27 + us, us-papildus.

- **Vārdnīca ir OBLIGĀTA** (lietotāja noteikums 24.12.2026.): katru nozīmes vārdu (virsraksts, violetais, C kreisā puse) meklē valodas normatīvajā vārdnīcā vai citā autoritatīvā avotā un salīdzini arī vārdnīcas NOZĪMI, dzimti un locījumu. Atmiņa un Hunspell to neaizstāj. LB: `python3 courses/es/tools/claude_threads/lod.py` (zars `spanu-valoda`) vai lod.lu API. Ko vārdnīcā neatrod, pieraksti šaubu failā ar piezīmi „nav vārdnīcā”.
