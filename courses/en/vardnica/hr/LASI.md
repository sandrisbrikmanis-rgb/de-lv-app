# HR vārdnīcas pārbaude (2026-12-27): angļu kurss GATAVS
Darba mape `/home/claude/w` (skripti tur, dati `w/hr`, `w/dl`, `w/kt/hr`, `w/bib/HR`). Vārdnīcu datus repo NELIKT.
**Avoti:** HJP (hjp.znanje.hr, `../bs/hjp.py`, norma un nozīme, ~2 vārdi sekundē, kešs), hrLex 1.3, Hunspell hr_HR (rakstība, locījumi), sešas Vikivārdnīcas (hr, sh), PONS EN–DE lietotāja datorā. rjecnik.hr: WebFetch to atteica (robots), vairs nelietot.
Secība: `hrlex.py taisi` (h = hrLex, m = srLex), `dl_tr.py`, `dl_en.py`, `pons.js` → `hrtok.py` → `tag.py` (classla hr, ~5 min) un vienlaikus `hjp.py --fails` → `lemmas_hr.py` → `gram_hr.py`, `znaci.py`, `zn2.py` → `saraksti_hr.py`, `lasit1.py`, `lasit2.py` → abi palīgi → `pienem_hr.py`, `hrapply.py`, `hrnod.py` → 2. palīgs izlasa visu ielikto → `vardi_hr.py`, `pab_hr.py`, `pielikt_numurus.py HR`.
`hrskan.H()` = HJP skaidrojums, `hsyn()` = HJP sinonīms, kas ir angļu vārda tulkojums citā avotā. 1. palīgs katrai L1 rindai raksta spriedumu H|P|N|? (kt/hr/vard1-spriedumi).
Pirms `cards_i18n.py build`: `w/hs/en_GB.*`, `en_US.*` un `build_us_cards.py` ar visām partijām un `papildus`, citādi kartītes iznāk tukšas (0 no 1213).
**Citi kursi (gaida lietotāja „jā”):** `citi_hr.py <repo sakne> [liec]` = visas vietas vācu, spāņu un Meksikas kursā (L teksts, VAS uzruna, AK iekrāsojumi).
