# Spāņu kurss — noteikumi spāņu atbilsmēm (RULES-es)

Mērķis: katram vācu lietotnes vārdam (9 995 ieraksti, `data/a1.js` … `data/c2.js`) atrast **spāņu mācību vārdu** — to vārdu, ko spāņu kursa skolēns mācīsies. Līmenis paliek tas pats, kas vācu ierakstam.

## 1. Norma
- **Spānijas spāņu valoda** (RAE/ASALE, DLE, DPD). Ortografía 2010 (solo, este bez tildes).
- Spānijas leksika: ordenador, coche, móvil, zumo, patata, gafas, conducir, aparcar, piso, billete, melocotón, nevera/frigorífico, autobús, vale.
- Tikai literārā/neitrālā valoda. Nav sarunvalodas, vulgārismu, latīņamerikānismu, novecojušu vārdu.

## 2. Nozīme
- Nozīmi nosaka **LV glosa** (kolonna `lv`); `en` palīdz to saprast. Spāņu vārdam jāizsaka tieši šī nozīme, jo pārējo valodu glosas ņemsim no vācu ieraksta.
- `es_old` ir esošā spāņu glosa (pārbaudīta). Tā ir sākumpunkts, bet tā rakstīta kā tulkojums, ne kā mācību vārds — to drīkst mainīt.
- Ja LV glosai ir vairākas nozīmes (`a • b • c`), izvēlas **ne vairāk kā 2** svarīgākās nozīmes. Ja kāda LV nozīme paliek bez spāņu vārda — `note` to pasaka.

## 3. Mācību vārda forma
- **Lietvārds:** vienskaitlis bez artikula (`manzana`); artikuls kolonnā `es_article`. Tikai daudzskaitlī lietots → `es_article` = `los`/`las`, `es`= daudzskaitļa forma.
- **Darbības vārds:** nenoteiksme; atgriezeniskais ar `-se` (`acercarse`). Vācu `sich …` ne vienmēr = spāņu `-se` — izvēlas dabisko spāņu formu.
- **Īpašības vārds:** vīriešu dzimte vienskaitlī (`rápido`).
- Vārdkopa atļauta, ja tā ir parasts spāņu nosaukums (`seguro de vida`, `montar a caballo`).
- Lielais burts tikai īpašvārdiem un tur, kur spāņu valoda to prasa (mēnešu un dienu nosaukumi — mazais burts: `lunes`, `octubre`).

## 4. Trīs noteikumi (lietotāja lēmums 2026-12-07)
- **R1 — viens vācu vārds → divi spāņu vārdi:** ne vairāk kā **2** biežāk lietotie, atdalīti ar ` • ` (`ser • estar`, `esquina • rincón`). Tikai tad, ja viens spāņu vārds nenosedz LV nozīmi.
- **R2 — vairāki vācu vārdi → viens spāņu vārds:** ieraksti ar vienādu `grp` ir vienā partijā. Vispirms **meklē precīzāku spāņu sinonīmu**, kas atbilst vācu nozīmes niansei (`ansehen → mirar`, `betrachten → contemplar`, `beobachten → observar`). Sinonīmam jābūt parastam, Spānijā lietotam vārdam, ne retam vai mākslīgam. Ja precīzāka vārda nav — atstāj to pašu spāņu vārdu un `rule` = `R2-DUP` (izlemsim vēlāk; parasti paliek ieraksts ar zemāko līmeni).
- **R3 — nav viena vārda atbilsmes:** dabiska īsa vārdkopa (`Feierabend → fin de la jornada`) → `rule` = `R3-EXPR`. Tīri vācu kultūras vārds bez spāņu atbilsmes → `rule` = `R3-SKIP` (`es` tukšs).

### Precizējumi pēc izmēģinājuma (es-01)
- `R2-SYN` liek **tikai** rindai, kurā spāņu vārds atšķiras no grupas kopīgā vārda. Rinda, kas patur kopīgo vārdu: tukšs `rule`, ja tagad tikai tai ir šis vārds; `R2-DUP`, ja tas pats vārds paliek vēl citai rindai.
- `note` atstāj **tukšu**, ja piezīme neko jaunu nepasaka. Nekādu šablona teikumu („Für diese Bedeutung ist dieselbe …”).
- **Vārdkopas daudzskaitlis** (pēc es-02…06): daudzskaitlī liek tikai galveno lietvārdu un tam saskaņotos īpašības vārdus; papildinātājs paliek kā ir (`el fin de la jornada` → `los fines de la jornada`, `la bola de patata` → `las bolas de patata`). **Nekādas atzīmes** (`@E` u.tml.) — šūnā tikai spāņu teksts. Ja vārdkopu daudzskaitlī nelieto — `es_plural` tukšs.
- Vārdkopa > 4 vārdiem: ja tas ir **parasts, vārdnīcā lietots nosaukums** (`billete de ida y vuelta`), to patur. Ja tas ir apraksts/skaidrojums (`estudiante que se presenta al examen…`) — saīsini līdz parastam nosaukumam vai `R3-SKIP` ar `note`. Vārdkopai, kas aizstāj vienu vācu vārdu, vienmēr `rule` = `R3-EXPR`.
- **Mainot vārdu uz sinonīmu, artikulu, dzimti un daudzskaitli nosaka NO JAUNA jaunajam vārdam** (pēc es-13…17: `renta` bija atstāts `el / m / los rentas` no iepriekšējā vārda — kļūda; pareizi `la / f / las rentas`). Pārbaudes skripts tagad brīdina, ja dzimte neatbilst galotnei (-ción, -dad, -eza … = f; -aje, -miento, -ismo, -o = m).
- Pamazināmās formas (bolsita, abuelito) tikai tad, ja vācu vai LV vārds pats ir pamazināms un spāņu valodā tā saka parasti.

## 5. Skaidrojošo kartīšu kandidāti (kolonna `card`)
Atzīmē tikai, ja spāņu vārdā ir kaut kas, kur vācietis vai latvietis kļūdīsies:
- `PAIR` — divu vārdu pāris, kur jāzina, kuru lietot (ser/estar, saber/conocer, pedir/preguntar, por/para).
- `FALSE` — viltus draugs ar vācu vai latviešu valodu (carta ≠ Karte, embarazada, constipado, éxito, librería).
- `GENDER` — dzimtes slazds (el agua, el mapa, el día, el problema, la mano, la foto, la radio).
- `FORM` — neregulāra forma vai konstrukcija (joven → jóvenes, carácter → caracteres, gustar, doler, encantar).
- `ACCENT` — akcenta zīme maina nozīmi (tú/tu, él/el, sé/se, más/mas, sí/si).
- `USAGE` — cits būtisks lietojuma slazds (īsi `note`).
Ja nav — tukšs. Kartīšu tekstus šajā posmā NERAKSTA.

## 6. Izvades formāts
Fails `courses/es/work/out/es-NN.tsv`, UTF-8, TAB atdalītājs, LF rindu beigas, galvene tieši:

```
id	de	es	es_article	es_gender	es_plural	pos	rule	card	note
```

- `id`, `de` — nokopēti no ievades, tādā pašā secībā, katra ievades rinda tieši vienreiz.
- `es` — 1 vai 2 vārdi (` • `), bez artikula.
- `es_article` — lietvārdiem `el` / `la` / `los` / `las` / `el/la` (kopdzimtes: estudiante); ja 2 vārdi — ` • ` katram (`la • el`). Citiem — tukšs.
- `es_gender` — lietvārdiem `m` / `f` / `mf` (katram vārdam, ` • `). `el agua` → `es_article`=`el`, `es_gender`=`f`.
- `es_plural` — lietvārdiem daudzskaitlis ar artikulu (`las manzanas`, `los jóvenes`); ja nav daudzskaitļa — tukšs. Ja 2 vārdi — ` • `.
- `pos` — `n` lietvārds, `v` darbības vārds, `adj`, `adv`, `pron`, `prep`, `conj`, `num`, `art`, `interj`, `expr` (vārdkopa, kas nav lietvārds/darb. v.).
- `rule` — tukšs vai `R1`, `R2-SYN` (izvēlēts precīzāks sinonīms), `R2-DUP`, `R3-EXPR`, `R3-SKIP`.
- `card` — tukšs vai viens no 5. punkta kodiem.
- `note` — tukšs vai īsa piezīme **vāciski** (≤ 120 zīmes): kāpēc R1/R2/R3, kartītes iemesls, izlaista LV nozīme.
- Šūnās nav TAB, jaunas rindas, pēdiņu.

## 7. Darba kārtība
- Katru rindu izlemj atsevišķi, pēc nozīmes. Neizmanto skriptu, kas automātiski kopē `es_old` vai atmet artikulus bez izvērtēšanas.
- Nemaina nevienu citu failu repozitorijā.
