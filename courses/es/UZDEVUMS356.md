# UZDEVUMS356 — Spāņu atbilsmes, partijas es-18 … es-22 (pēdējās)

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`).

Tas pats darbs kā UZDEVUMS352/353, piecām partijām pēc kārtas.

1. Izlasi `courses/es/RULES-es.md` — arī sadaļu „Precizējumi pēc izmēģinājuma (es-01)” (vārdkopu daudzskaitlis bez atzīmēm kā `@E`; parasts nosaukums > 4 vārdiem — patur, nevis R3-SKIP; mainot uz sinonīmu, artikulu/dzimti/daudzskaitli nosaka no jauna).
2. Katrai partijai NN = 18, 19, 20, 21, 22: ievade `courses/es/work/in/es-NN.tsv` → izvade `courses/es/work/out/es-NN.tsv` (RULES-es.md 6. punkts).
   - Partijās ar `grp` piemēro R2 (precīzāks sinonīms katram vācu vārdam; ja nav — R2-DUP).
3. Katru rindu izlem pēc nozīmes (LV glosa). Neģenerē rezultātu ar skriptu, kas kopē `es_old`.
4. Pārbaude katrai partijai:
   ```
   pip install spylls
   mkdir -p /tmp/hs && curl -s -o /tmp/hs/es_ES.aff https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.aff && curl -s -o /tmp/hs/es_ES.dic https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/es_ES.dic
   ES_HUNSPELL=/tmp/hs python3 courses/es/tools/check_es.py 18 19 20 21 22
   ```
   Izlabo visas KĻŪDAS. PĀRSKATĪT izskati, labo tikai īstas kļūdas.
5. Commit **tikai** `courses/es/work/out/es-18.tsv` … `es-22.tsv`. Nemaini citus failus.
6. Atver **vienu** PR uz zaru `spanu-valoda`: `UZDEVUMS356: ES atbilsmes es-18…es-22`. Aprakstā katrai partijai: rindu skaits, R1 / R2-SYN / R2-DUP / R3-EXPR / R3-SKIP, kartīšu kandidāti, pārbaudes skripta pirmā rinda (`=== es-NN: …`) burtiski.
