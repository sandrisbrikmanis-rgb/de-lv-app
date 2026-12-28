# DA vārdnīcas pārbaude (2026-12-28): angļu kurss
Darba mape `/home/claude/w` (skripti tur, dati `w/da`, `w/dl`, `w/dkavoti`, `w/kt/da`, `w/bib/DA`). Vārdnīcu datus repo NELIKT.
**Avoti:** COR 1.5.1.0 (Dansk Sprognævn, Retskrivningsordbogen 5.1: norma, dzimte, visas formas; CC0), COR.EXT 1.0 un COR.SEM 1.0 (DSL, CST; CC0), DanNet 2026-10-02 (dāņu skaidrojumi; CC BY-SA 4.0). Lapas no čaulas slēgtas; faili ir lietotāja datorā `Biblioteka/DA/avoti/` → izpakot `w/dkavoti/` (DanNet uz `w/dkavoti/dn/`), tad `cor_taisi.py` (→ `da/cor.sqlite`, vajag arī indeksu uz `f(id)`). Papildus: kaikki.org Danish + OMW dan (`kaik_da.py`), sešas Vikivārdnīcas (`dl_en.py`, `dl_tr.py`), PONS EN–DE (`../hr/pons.js`).
Secība: `dl_*`, `cor_taisi.py`, `kaik_da.py` → `datok.py` → `stav.py` (kas nav COR) → `lem_da.py` → `gram_da.py`, `pred.py` (likumi PIRMS palīgiem) → `saraksti_da.py`, `lasit1_da.py`, `lasit2_da.py` → abi palīgi → `c*_da.py` + `c_raksti.py`, `pienem_da.py`, `daapply.py` → 2. palīgs izlasa ielikto → `vardi_da.py`, `pab_da.py`, `pielikt_numurus.py DA`.
Meklēt vārdu: `dav.py [--p] <vārdi>`, `dav.py --en <angļu vārds>`; kur kursā: `kur.py '<regex>'`.
Komati: kartītes BEZ startkomma, nodarbības AR startkomma (abi pareizi; vienā tekstā vienādi).
Citi kursi: `citi_priek.py` → `citi-ieteikumi.tsv` (68 vietas). **IELIKTS 2026-12-28 (`citi_ieliec.py`; otrreiz nelaist).**
