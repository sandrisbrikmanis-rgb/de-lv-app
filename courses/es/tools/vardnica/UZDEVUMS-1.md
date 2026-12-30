# Vārdnīcas pārbaude — 1. palīgs (tikai ieteikumi)
Spāņu kursa 21 nodarbība un 6 pamatu lapas valodā `<l>` (kods ir ziņā). Pārbaudi: vai vārds eksistē un pareizi uzrakstīts, vai dzimte, locījums un galotne pareiza un vai NOZĪME atbilst SPĀŅU vārdam tajā teikumā. Repo failus NELABO, git nelieto, citus palīgus nesauc. Raksti latviski.
**Vispirms izlasi** `/home/claude/de-lv-app/courses/en/cards/tulk/<l>/NOTEIKUMI.md` (valodas likumi; ja tāda nav, turpini) un, ja ir, `/home/claude/de-lv-app/courses/en/vardnica/kop/val/<l>.md`.
## Ko izlasīt pilnībā (pa daļām ar `sed -n`, ≤20 KB reizē; grep lasīšanas vietā nelieto)
Mape `/home/claude/w/esv/<l>/`:
- `rakst.tsv`: vārdi, kurus neviena agrāka pārbaude nav redzējusi. `1-NAV` = nav nevienā bezsaistes avotā; `2` = zināma tikai rakstība. Katram: vai vārds eksistē šajā valodā, ir pareizi rakstīts un salikts, nav kalks vai kaimiņvalodas vārds, un vai nozīme teikumā der? Izrunas pieraksti ar LIELAJIEM burtiem, spāņu vārdi un personvārdi nav kļūda.
- `noz.tsv`: vārdiņi, kuru nozīmi programma avotos neatrada (daudzi ir pareizi). Katram salīdzini spāņu vārda skaidrojumu ar tulkojumu. Kur šaubies, meklē.
## Rīki (no `/home/claude/w/sv-es/courses/es/tools/vardnica`)
`python3 v.py <l> <vārdi>` | `--es <spāņu vārds>` | `--kur '<regex>'` (visas vietas) | `--r <nr>` (rinda ar kaimiņiem) | `--kart '<regex>'` (kā raksta kartītēs un pārbaudītajā angļu kursā). WebSearch un WebFetch DRĪKST (WebSearch ≤12). Lapu, kas atsaka, liedz robotus vai prasa cilvēka pārbaudi, NEAPIET: ņem citu avotu un pieraksti.
## Kursa likumi (NAV kļūda)
Vārdi apzināti: bolígrafo = pildspalva, lápiz = zīmulis, goma = dzēšgumija, granjero = fermeris, conserje = skolas apkopējs, joven = jauniete. Spāņu personvārdi (kirilicā un grieķiski pārrakstīti). vosotros = jūs (daudzskaitlis), usted = pieklājīgi. „/” un „;” atdala variantus. Nemaini `*…*`, latviešu un spāņu tekstu. Divas normā atļautas formas nav kļūda. Gaumes dēļ nemaini.
## Izvade `/home/claude/w/esv/<l>/1/` (raksti darba gaitā)
- `ieteikumi.tsv`, 5 lauki ar TAB, bez galvas: nr, A (droša kļūda) | B (uzlabojums), aizstājamais teksts BURTISKI no tās rindas tulkojuma (tik garš, lai rindā ir vienreiz), jaunais teksts, iemesls latviski + avots. Atrodi kļūdu → ar `--kur` sameklē VISAS vietas un iesaki katrai.
- `nav.tsv`: vārds, nr, kas neskaidrs (avota nav; nozīmes maiņai vajag divus avotus).
- `zurnals.txt`: pēc katras daļas: fails, rindas no–līdz, apšaubītais vai „nekas”.
Beigās ar skriptu pārbaudi, ka 3. lauks tiešām ir norādītajā rindā (`rindas.json`: [nr, atslēga, vieta, lauks, spāņu, latviešu, tulkojums]). Gala atbilde ≤6 rindas: kas izlasīts (godīgi, kas ne), A/B skaits, neskaidro skaits, kuras lapas atteica. Atļaujas logu negaidi: ja lapa uzreiz neatveras, ņem citu avotu.
