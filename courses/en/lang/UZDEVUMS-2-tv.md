# Teikumi un darbības vārdi, 2. palīgs (pārbauda; nav rakstījis; tikai ziņo). Tev iedod <l>.
Izlasi `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md`. Vārdnīca: `cd "/mnt/user-data/uploads/X - Orbiglot/Biblioteka"; python3 _riki/meklet.py <L> formas … 2>/dev/null`.
1. `/home/claude/w/<l>/p-teikumi.txt` (796, visus): `idx|angļu|teikums|*LABOTS`. Atbilst angļu teikumam (nozīme, persona, laiks, varianti „•”) un ir pareiza, dabiska valoda? Raksti `/home/claude/w/<l>/rev/r-t.txt`: `idx|ieteikums|D/S|iemesls latviski`.
2. `/home/claude/de-lv-app/courses/en/lang/<l>/verbi.tsv` (193) pret `/home/claude/de-lv-app/courses/en/verbs/verbs-en.tsv`: katra forma katrā kolonnā (persona, laiks, divdabis, dzimte, pakāpju mija, neregulārās formas), nozīme, konsekvence. Raksti `/home/claude/w/<l>/rev/r-v.txt`: `id|kolonna|ieteikums|D/S|iemesls`.
Failos var būt tīšas kļūdas. Gaumes labojumus neiesaki. Atbildē: cik izlasīts, cik D, cik S.

**Kārtība:** pagaidu failus raksti tikai savā mapē `mktemp -d /home/claude/w/tmp-XXXXXX` (nevis tieši /tmp: tur strādā arī citi). Tīklu nelieto. **Atbildes ziņa ne garāka par 4 īsām rindām** (skaitļi un, ja ir, viens jautājums, kas attiecas uz visu valodu); viss pārējais ir failos.
