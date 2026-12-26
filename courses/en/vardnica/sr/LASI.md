# SR vārdnīcas pārbaude (2026-12-26): GATAVA
Darba mape `/home/claude/w` (skripti tur, dati `w/sr`, `w/dl`, `w/kt/sr`, `w/bib/SR`). Vārdnīcu datus repo NELIKT.
**Avoti:** srLex 1.3 un Hunspell sr-Latn (rakstība, locījumi); nozīmei ≥2 no sešām Vikivārdnīcām (EN CS DE PL RU FR); HJP (`../bs/hjp.py`, horvātu norma) tikai šaubīgajiem. Serbu skaidrojošās vārdnīcas nav pieejamas: neapiet.
Secība: srLex, hrLex → `srlex.py taisi`; `bib/_riki/izveidot.py SR Serbo-Croatian --dati dl`; `dl_tr.py`, `dl_en.py`; PONS `dl/en-de.json`; `pip install classla spylls`; `classla.download('sr')` → `srtok.py` → `tag.py` (~8 min) → `lemmas_sr.py` → `gram_sr.py`, `znaci.py` → `saraksti_sr.py` → 1. palīgs → `c1_sr.py`, `lasit2.py` (pilnā lasīšana 2. palīgam) → `pienem_sr.py` → `srapply.py`, `srnod.py` → 2. palīgs → `vardi_sr.py`, `pab_sr.py`.
`srv.py [--p] <vārdi>` / `--en <angļu vārds>` = viss par vienu vārdu. `znaci_es.py` = tā pati kļūda citos kursos.
**Pieredze:** `znaci.py` neredz vārdus, kuru nav srLex (firma, pivara, gledalac): pēc labojumiem meklēt ar roku arī „a kao imenica”, aiz domuzīmes un ārpus violetā (2. palīgs atrada vēl 24). Abi palīgi var strādāt vienlaikus. Der HR un BS.
