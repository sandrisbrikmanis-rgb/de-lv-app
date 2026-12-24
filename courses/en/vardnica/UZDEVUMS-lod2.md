# Otrā lasīšana: LB labojumi pēc LOD (tu NEesi to autors)
Angļu vārdu kartītēm luksemburgiešu tulkojumā (`/home/claude/de-lv-app/courses/en/cards/tulk/lb/<fails>.txt`) nupat ielikti 2110 labojumi, lai vārdi atbilstu oficiālajai vārdnīcai LOD. Tu pārbaudi savu failu labojumus.
Failus NELABO. Raksti tikai ieteikumus.

Ievade: `/home/claude/w/kt/lb/lod/<fails>.tsv` — lauki: angļu vārds, A|B, VECĀ rinda, JAUNĀ rinda (tā tagad ir failā), iemesls. „Méizuel/Eenzuel” pēc tam visur nomainīts uz „Meerzal/Einzal”.
Latviešu paraugs (nozīmes patiesība): `/home/claude/de-lv-app/courses/en/cards/txt/<fails>.txt` (us-… attiecīgi us- fails, ja tāds ir), noteikumi `…/tulk/lb/NOTEIKUMI.md` un `…/cards/RULES-tulkosana.md`.
LOD: `python3 /home/claude/w/lod.py <vārdi>` (`--de/--en/--fr <vārds>` meklē pēc tulkojuma, `--x` piemēri, `--p` formas). Vari padot daudz vārdu reizē.

Izlasi KATRU mainīto rindu un visu tās kartīti failā. Meklē:
1. Jaunais vārds LOD ir, bet ar CITU nozīmi nekā kartītē (homonīmi!) vai ir dīvains/novecojis, kaut LOD ir parastāks vārds ar to pašu nozīmi.
2. Dzimte, artikuls, īpašības vārda galotne, daudzskaitlis, darbības vārda forma, n-likums pēc nomaiņas nesakrīt.
3. Kartītē palicis vecais vārds blakus jaunajam (virsraksts, C, T, I rindas), vai divas nozīmes tagad ir ar vienu un to pašu vārdu bez paskaidrojuma.
4. Pārfrāzējums zaudē nozīmi, ir neveikls vai skaidrojums (T/I) vairs nav patiess.
5. Teikums vairs neatbilst angļu teikumam.
Nemaini gaumes dēļ. Ja vecais variants bija pareizs LOD vārds un labāks, iesaki to atpakaļ.

Izvade: `/home/claude/w/kt/lb/lod2/<fails>.tsv`, 5 lauki ar TAB: angļu vārds, A (kļūda)|B (ieteikums), rinda BURTISKI kā tagad failā, labotā rinda (tas pats sākuma burts; `*zilais*` angļu teksts nemainīts), iemesls + ko saka LOD. Ja rinda failā atkārtojas vairākās vietās, izlabojums attiecas uz visām — pieraksti to. Pārbaudi ar skriptu, ka 3. lauks failā ir burtiski.
Ziņo īsi latviski: cik rindu izlasīts, cik A/B, un tikai to, kas jāizlemj man.
