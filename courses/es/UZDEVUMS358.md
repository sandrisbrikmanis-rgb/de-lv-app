# UZDEVUMS358 — Spāņu kurss: papildu skaidrojošo kartīšu kategorijas

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`).

Skaidrojošās kartītes jau ir atlasītas 820 vārdiem (`courses/es/work/kartites-atlase.tsv`). Tagad jāatrod vārdi, kam spāņu valodā vajag skaidrojumu šādu iemeslu dēļ. Neregulāros darbības vārdus (A1–B1) Claude jau atrada automātiski (`courses/es/work/kat/irregular.txt`) — tos NAV jāatzīmē.

## Ievade
`courses/es/work/kat/kat-01.tsv` … `kat-04.tsv` (A1–B2; darb. v., īpašības v., apstākļa v., prievārdi, saikļi, izteicieni):
`id level de lv en es pos in_820 irregular`

## Kategorijas (kolonna `cat`; vairākas — ar komatu)
- `PREP` — darbības vārds (vai īpašības vārds) ar **noteiktu prievārdu**, kas jāiemācās kopā un kas atšķiras no vācu/latviešu valodas: `pensar en`, `soñar con`, `depender de`, `confiar en`, `casarse con`, `enamorarse de`, `tratar de`, `consistir en`, `insistir en`, `tardar en`, `dejar de`, `empezar a`, `acabar de`, `preocuparse por`, `interesarse por`, `quejarse de`, `darse cuenta de`, `orgulloso de`, `harto de`, `capaz de`.
- `REFL` — atgriezeniskais darbības vārds, kur **-se maina nozīmi** vai lietojums atšķiras no vācu valodas: `ir / irse`, `quedar / quedarse`, `dormir / dormirse`, `llevar / llevarse`, `parecer / parecerse`, `acordar / acordarse`, `poner / ponerse` (kļūt), `volver / volverse`, `hacerse`.
- `SERESTAR` — īpašības vārds, kura **nozīme mainās ar ser/estar** vai kas lietojams tikai ar vienu no tiem: `listo`, `aburrido`, `malo`, `bueno`, `rico`, `vivo`, `orgulloso`, `cansado`, `seguro`, `atento`, `despierto`, `verde`, `muerto` (estar), `casado`.
- `SUBJ` — vārds, pēc kura **vajag subjuntivo** (vienmēr vai bieži): `ojalá`, `para que`, `antes de que`, `aunque` (nozīmes atšķirība), `cuando` (nākotnei), `esperar que`, `querer que`, `pedir que`, `dudar`, `es posible que`, `quizás`.
- `PORPARA` — vārds/izteiciens, kur jāzina **por vai para**: `für`, `durch`, `wegen`, `um … zu`, `pro`, `gegen` (laiks).

Atzīmē **tikai** tad, ja tas tiešām ir mācību punkts šim vārdam (nevis tikai teorētiski iespējams). Lielākajai daļai rindu `cat` paliek tukšs.

## Izvade
`courses/es/work/kat/kat-01-out.tsv` … `kat-04-out.tsv`, kolonnas:
`id	es	cat	note`
- Katrai ievades rindai viena rinda tajā pašā secībā.
- `note` — tikai ja `cat` nav tukšs: īsi **vāciski** ar spāņu piemēru (`pensar en algo — an etwas denken`; `listo: ser listo = klug, estar listo = fertig`). ≤ 120 zīmes, bez TAB.

## PR
Commit tikai 4 `kat-0N-out.tsv` failus. PR uz `spanu-valoda`: `UZDEVUMS358: ES kartīšu kategorijas`. Aprakstā katrai kategorijai skaits.
