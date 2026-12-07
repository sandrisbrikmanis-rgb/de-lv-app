# UZDEVUMS357 — Spāņu atbilsmes: dublikāti starp partijām

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`).

Visas 22 partijas ir gatavas, bet 1 165 spāņu vārdi (vai vārdu pāri) atkārtojas vairākiem vācu vārdiem dažādās partijās. Spāņu kursā katram mācību vārdam jābūt vienreiz.

## Ievade
`courses/es/work/dup/dup-01.tsv`, `dup-02.tsv`, `dup-03.tsv` — kolonnas:
`dgrp keep id de level lv en es es_article es_gender es_plural pos rule card note`
- Rindas ar vienādu `dgrp` ir vienā grupā (vienāds `es`).
- `keep` = `1` — ieraksts ar zemāko līmeni. **To NEMAINA** (patur spāņu vārdu).
- `courses/es/work/dup/used.txt` — visi spāņu vārdi, kas kursā jau ir izmantoti (mazie burti).

## Kas jādara katrai rindai, kur `keep` ir tukšs
1. Izlasi `courses/es/RULES-es.md` (visi noteikumi ir spēkā, īpaši R2 un „Precizējumi”).
2. Pēc LV nozīmes (`lv`, palīgā `en`) meklē **precīzāku, parastu Spānijas spāņu vārdu**, kas atšķiras no grupas vārda (piem. `manchmal → a veces` paliek, `gelegentlich → de vez en cuando` vai `ocasionalmente`).
   - Jaunais vārds **nedrīkst būt `used.txt`** sarakstā un nedrīkst atkārtoties citā rindā šajā uzdevumā.
   - Ja atrasts: `rule` = `R2-SYN`; **artikulu, dzimti, daudzskaitli un `pos` nosaki NO JAUNA** jaunajam vārdam.
   - Ja precīzāka parasta vārda nav (piem. tieši sinonīmi `Song`/`Lied → canción`), atstāj `es` kā ir un `rule` = `R2-DUP`.
3. `card` un `note` — kā RULES-es.md (note vāciski, tukšs, ja nav ko teikt).

## Izvade
`courses/es/work/dup/dup-01-out.tsv`, `dup-02-out.tsv`, `dup-03-out.tsv` — **tās pašas kolonnas un rindas tādā pašā secībā** kā ievadē (arī `keep`=1 rindas, nemainītas). TAB, UTF-8, LF, bez atzīmēm (`@E` u.tml.).

## Pārbaude un PR
- Pārbaudi: rindu skaits un `id` secība = ievade; `keep`=1 rindas nemainītas; neviens jaunais `R2-SYN` vārds nav `used.txt` un neatkārtojas.
- Commit **tikai** trīs `dup-0N-out.tsv` failus. Atver PR uz `spanu-valoda`: `UZDEVUMS357: ES dublikāti starp partijām`. Aprakstā katram failam: rindu skaits, cik R2-SYN, cik R2-DUP.
