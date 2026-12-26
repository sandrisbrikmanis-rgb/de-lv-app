# SL vārdnīcas pārbaude (2026-12-26): GATAVA
Darba mape `/home/claude/w` (skripti tur, dati `w/sl`, `w/kt/sl`, `w/bib/SL`). Vārdnīcu datus repo NELIKT.
**Avoti:** SSKJ² (nozīme + norma) un Slovenski pravopis (rakstība) no Fran.si; Sloleks 3.0 (visi locījumi bez tīkla); classla (teikuma analīze); Vikivārdnīca un PONS EN–DE tikai palīgi.
- `fran.py` = pamats (indekss, šķirklis). **`frs.py <saraksts> [--sp]` = tas pats ~4× ātrāk** (id minējums pēc alfabēta ranga; ~1,4 s vārdam; ≥1 s starp pieprasījumiem; kešs kopīgs). robots.txt aizliedz `/iskanje/`: nelietot. Ko `frs.py` neatrod (`null`), sameklē `nf.py`.
- `sloleks.py taisi` ~3 min. `tag.py` = classla (pip install classla; no `~/classla_resources/sl/pos/standard.pt` jāizņem `dicts` → `[]`, citādi vajag >7 GB atmiņas): ~9 min visam kursam.
Secība: `sltok.py` → A.json (forma → Sloleks) → `tag.py` → `lemmas_sl.py` → `need.py` → `frs.py` (virsraksti, tad pārējie, tad `--sp`) → `nf.py` → `gram_sl.py`, `pomeni.py`, `saraksti_sl.py -f`, `stils.py`, `nav.py` → 1. palīgs → `c1_sl.py`, `pienem_sl.py` → `slapply.py`, `slnod.py` → 2. palīgs → `slapply.py` → `vardi_sl.py`, `pab_sl.py`.
`slv.py [--p] <vārdi>` = viss par vienu vārdu. `citi_sl.py`, `pomeni_es.py` = tie paši vārdi un tā pati kļūda vācu, spāņu un Meksikas kursā.
