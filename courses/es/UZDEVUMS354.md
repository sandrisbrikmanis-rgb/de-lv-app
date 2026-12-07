# UZDEVUMS354 — Spāņu atbilsmes, partijas es-07 … es-12

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`).

Tas pats darbs kā UZDEVUMS352/353, sešām partijām pēc kārtas.

1. Izlasi `courses/es/RULES-es.md` — arī sadaļu „Precizējumi pēc izmēģinājuma (es-01)” (tostarp vārdkopu daudzskaitlis — bez atzīmēm kā `@E`).
2. Katrai partijai NN = 07, 08, 09, 10, 11, 12: ievade `courses/es/work/in/es-NN.tsv` → izvade `courses/es/work/out/es-NN.tsv` (RULES-es.md 6. punkts).
   - Partijās ar `grp` piemēro R2 (precīzāks sinonīms katram vācu vārdam; ja nav — R2-DUP).
3. Katru rindu izlem pēc nozīmes (LV glosa). Neģenerē rezultātu ar skriptu, kas kopē `es_old`.
4. Pārbaude katrai partijai:
   ```
   pip install spylls
   mkdir -p /tmp/hs && curl -s -o /tmp/hs/es_ES.aff https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.aff && curl -s -o /tmp/hs/es_ES.dic https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.dic
   ES_HUNSPELL=/tmp/hs python3 courses/es/tools/check_es.py 07 08 09 10 11 12
   ```
   Izlabo visas KĻŪDAS. PĀRSKATĪT izskati, labo tikai īstas kļūdas.
5. Commit **tikai** `courses/es/work/out/es-07.tsv` … `es-12.tsv`. Nemaini citus failus.
6. Atver **vienu** PR uz zaru `spanu-valoda`: `UZDEVUMS354: ES atbilsmes es-07…es-12`. Aprakstā katrai partijai: rindu skaits, R1 / R2-SYN / R2-DUP / R3-EXPR / R3-SKIP, kartīšu kandidāti, pārbaudes skripta pirmā rinda (`=== es-NN: …`) burtiski.
