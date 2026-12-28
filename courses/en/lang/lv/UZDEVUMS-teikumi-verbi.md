# LV teikumi un darbības vārdi, 1. palīgs (raksta)
Pārbaudei bez tīkla: `python3 /home/claude/de-lv-app/courses/en/tools/lang_mekle.py en|lv|de <vārdi>`. Latviešu tekstus pārbauda lietotājs, dzimtās valodas runātājs.
## Teikumi: `/home/claude/w/lv/teikumi.txt` (796, izlasi visus)
Latviešu teikumam (TAGAD) jāatbilst ANGĻU teikumam: skaitlis, persona, laiks, nozīme, visi varianti „A • B”. Ja atbilst, neraksti neko; gaumes dēļ nemaini. Pārbaudi arī latviešu valodu (kļūdas, komati, vācismi). Skati īpaši: 82, 166, 533, 567, 582, 660, 664.
Raksti `/home/claude/w/lv/out/t.txt`: `idx|jaunais latviešu teikums|iemesls`. Kļūda angļu teikumā: `idx|EN|kas nepareizi`.
## Darbības vārdi: `/home/claude/w/lv/verbi.txt` (193)
Raksti `/home/claude/w/lv/out/verbi.tsv`, atdalītājs TAB, virsraksts: `id	infinitive	present	continuous	past	perfect	future	participle`; visas 193 rindas tādā pašā secībā, `id` kā avotā, visas kolonnas latviski:
- infinitive: ANGĻU vārda nozīme (1–2, „ • ”). Angļu nozīme nosaka, ne vācu.
- present: „es degu · viņš deg” (kur angliski ir „I … · he …”; rain/snow bez personas: „līst”).
- continuous: „viņš pašlaik deg”; ja angliski (nav) — atstāj tukšu.
- past: „viņš dega”; perfect: „viņš ir dedzis”; future: „viņš degs” (saliktais: „viņš dedzinās”); participle: pagātnes divdabis, pārejošam ciešamās kārtas („dedzināts”), nepārejošam darāmās („aizgājis”).
- Pēc 1. nozīmes, visās formās viens un tas pats latviešu vārds. Can/must/should: dabiskas latviešu formas; kur angliski ir „be able to / have to” forma, to pašu nozīmi.
Katru locījumu pārbaudi Tēzaura formās (lang_mekle.py lv <forma> rāda „forma no”). VĀCU KURSĀ rindas ir jau pārbaudītas: izmanto tās.
Atbildē: skaits un svarīgākās šaubas.
