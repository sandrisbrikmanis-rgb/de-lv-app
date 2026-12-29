# Kopīgie rīki vārdnīcu pārbaudei (14 valodas, 2026-12-29)
Darba mape `/home/claude/w`, `kop` = saite uz šo mapi. Valodas kods visur pirmais arguments (gr = grieķu). Vārdnīcu datus repo NELIKT.
1. Dati: `Biblioteka/<L>/{formas,vardnica,tulkojumi}.zip` → `lib/<l>/`; `rakstiba` → `/home/claude/cache/<l>/`; `tools/vd_dump.js` → `vd/`; `dl.py <izdevumi>` (11 Vikivārdnīcu izdevumi, ~1 min); `fq/<l>.txt` (FrequencyWords 2018); `dl/wordnet.zip`, `dl/wn-data-*.tab` (OMW).
2. `taisi.py <l>` → `<l>/k.sqlite`; `net.py <l>` fonā (dexonline, Triantafyllidis, SSJČ, goroh, Woordenlijst, CNRTL; svenska.se tikai esamība); `gram.py <l>` (spaCy saskaņa, daudz viltus trauksmju); `kols.py <l>`.
3. `saraksti.py <l>` → 1. palīga saraksti; `lasit2.py <l>` → 2. palīga kopija ar tīšām kļūdām (`tisas.py`; atbildes `.t/<l>.json`).
4. Palīgu uzdevumi `UZDEVUMS-1.md`, `UZDEVUMS-2.md`, `UZDEVUMS-2b.md`, valodas likumi `val/<l>.md`.
5. `izvert.py <l> rada|liec`: Claude lēmums par KATRU atzīmi; žurnāls `cards/tulk/parbaude/<l>-vardnica/`.
6. `bib.py <l> <commit>`: papildina bibliotēku; `citi.py <l>`: tās pašas kļūdas vācu, spāņu, Meksikas kursā.
Meklēt: `v.py <l> <vārdi>` | `--en` | `--kur` | `--sk`.

## Pabeigts 29.12.2026: visas 14 valodas
Katrai valodai `vardnica/<l>/`: `ieliktie.tsv` (bija, ir, iemesls), `noraiditie.tsv`, `neapstiprinatie.tsv`, `citi-ieteikumi.tsv` (tās pašas kļūdas vācu, spāņu, Meksikas kursā, NAV ielikts). SSJČ (cs) darbības vārdi šķirklī ir ar -ti (`net.py` to tagad mēģina).
**IELIKTS 29.12.2026 (lietotāja „jā” 12:39), otrreiz nelaist:** visi `citi-ieteikumi.tsv` + turku lielais burts aiz kola (845) + islandiešu hálf- (10): `spanu-valoda` 3f8264edf, `papildinajums-vardi` fcb643ca7. Rīki: `citi_ieliec.py`, `citi_mx.py`, `citi_parb.py`, `tr_citi_kols*.py`. `languages/tr/ui.js` (4 rindas, dilbilgisi → dil bilgisi) NAV likts: lietotnes teksts.
