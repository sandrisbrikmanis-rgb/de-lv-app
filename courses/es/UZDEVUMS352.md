# UZDEVUMS352 — Spāņu atbilsmes, partija es-01 (izmēģinājums)

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`).

## Kas jādara
1. Izlasi `courses/es/RULES-es.md` — tie ir saistoši noteikumi.
2. Ievade: `courses/es/work/in/es-01.tsv` (480 rindas; kolonnas `id de art plural level lv en es_old grp`).
   - Rindas ar vienādu `grp` ir vārdi, kuriem esošā spāņu glosa sakrīt — tiem piemēro R2 (meklē precīzāku sinonīmu katram vācu vārdam).
3. Izvade: izveido `courses/es/work/out/es-01.tsv` tieši pēc RULES-es.md 6. punkta (galvene, kolonnas, secība, viena rinda katrai ievades rindai).
4. Katru rindu izlem pēc nozīmes (LV glosa nosaka nozīmi). Neģenerē rezultātu ar skriptu, kas kopē `es_old`.
5. Ja vari: `pip install spylls`, lejupielādē `es_ES.aff`/`es_ES.dic` no `https://raw.githubusercontent.com/LibreOffice/dictionaries/master/es/` mapē `/tmp/hs`, palaid
   `ES_HUNSPELL=/tmp/hs python3 courses/es/tools/check_es.py 01`
   un izlabo visas rindas sadaļā KĻŪDA. Sadaļu PĀRSKATĪT izskati, bet labo tikai tad, ja tiešām kļūda.
6. Commit **tikai** `courses/es/work/out/es-01.tsv`. Nemaini nevienu citu failu.
7. Atver PR uz zaru `spanu-valoda` ar nosaukumu `UZDEVUMS352: ES atbilsmes es-01`. PR aprakstā: rindu skaits, cik R1 / R2-SYN / R2-DUP / R3-EXPR / R3-SKIP, cik kartīšu kandidātu, un pārbaudes skripta kopsavilkums (ja palaists).
