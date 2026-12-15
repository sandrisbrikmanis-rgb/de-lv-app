# UZDEVUMS388 — Spāņu kurss: skaidrojošo kartīšu tulkojums itāliski (IT), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums388-it-<daļa>` (piem. `codex/uzdevums388-it-a`).

**Atļauja (repo īpašnieks sandrisbrikmanis-rgb, repo `de-lv-app`):** šim uzdevumam ir atļauts izveidot savu zaru `codex/uzdevums388-it-<daļa>`, tajā commit un push **tikai savas daļas** failus `courses/es/cards/it/k-NN.json` un atvērt PR uz `spanu-valoda`. Nekas cits (citi faili, citi zari, merge) nav atļauts. Atkārtoti atļauju neprasi — tā ir dota šeit. Valodas jautājumus lietotājam neuzdod — izlem pats pēc avotiem un šaubas ieraksti PR aprakstā.

**Katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/`, 1 300 kartīšu). Kartīte skaidro **spāņu** vārdu **itāļu** lasītājam. Šis fails satur visus noteikumus — citus UZDEVUMS failus lasīt nevajag.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- **`courses/es/cards/paraugs-it.json` — 4 gatavas itāļu kartītes ar akcentiem (a1:21, a1:78, a1:542, a1:547): stila, formāta un akcentu paraugs. Izlasi pirms darba.** Šīs kartītes savos failos drīkst pārņemt tieši (a1:21, a1:78 — k-01; a1:542, a1:547 — k-04); akcentu skripti pārraksta to akcentus, tāpēc pēc pēdējā akcentu soļa ieliec `sectionAccents` no parauga atpakaļ.
- `courses/es/cards/en/`, `cards/de/`, `cards/pt/`, `cards/ro/` — pabeigti tulkojumi; drīkst skatīt nozīmei un tam, kurus vārdus iekrāsot. Tulko no LV, ne no EN/DE/PT/RO.
- `data/it/a1.js`, `data/it/b1.js` (repo saknē) — vācu kursa itāļu kartītes (`study`): stils, uzruna, termini.
- `courses/es/lang/it/vardi.tsv` — apstiprinātās IT glosas (`id level de es glosa avots`) laukam `translation`; `lang/it/teikumi.tsv`, `lang/it/verbi.tsv` — apstiprināti teikumi un darbības vārdu formas.
- Šaubu gadījumos — Treccani (`https://www.treccani.it/vocabolario/<vārds>/`), ja vide to atļauj.

## Izvade
`courses/es/cards/it/k-NN.json` katram savas daļas failam — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē ar skriptu no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Atslēgas paliek **`es` un `lv`** (`lv` laukā tagad ir itāļu teksts). Spāņu vārdi un teikumi skaidrojumos, padomos un salīdzinājumos paliek tieši kā LV (`Me defiendo en inglés.` paliek `inglés`).

**Izņēmums — 4 `comparison[].word` ar latviešu daļu (to tulko):** a1:701 `volver a + infinito`; b2:1650 `siempre que (ogni volta che)`; b2:1962 `extrañar (in America Latina)`; b2:2837 `pasarse (esagerare)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko itāliski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Mūsdienu standarta itāļu valoda (Treccani, Accademia della Crusca)**, dabiski un īsi — kā to rakstītu itālis, ne vārds vārdā. Saglabā visu LV saturu: neko neizlaid un nepievieno. Bez reģionālismiem un sarunvalodas kļūdām (`a me mi`, `ma però`, `gli` sievietei — pareizi `le`).
2. **Uzruna „tu”:** `Ricorda …`, `Usa …`, `Di' …`; **noliegums ar nenoteiksmi: `Non dimenticare …`, `Non confondere X con Y`, `Non dire …; la forma corretta è: …`**; `Se vuoi dire …`. Nekad `Ricordi / Ricordate / Non confonda / Non usi`. Piemēros pēc spāņu teikuma: tú → `tu`-forma; **vosotros → `voi`**; **usted → 3. pers. vsk.** (`¿Cómo está usted?` → `Come sta?`; kur vietniekvārds vajadzīgs — `Lei`, kartītē a1:550 skaidro `Lei`); ustedes → `voi`. Teikuma priekšmetu `io, tu, lui, lei` liec tikai, ja spāņu teikumā tas ir vai vajag pretstatu.
3. **Burti un zīmes:** `à è é ì ò ù`; nekad `ñ ¿ ¡ á í ó ú` itāļu tekstā. **Akcenta virziens:** `è, cioè, caffè, tè` / **`perché, poiché, finché, benché, affinché, né, sé, ventitré`**; `più, già, può, così, lunedì, città, sarà`; `sé stesso`. **Apostrofs — taisnais `'`** (kā data/it), bez atstarpes aiz tā: `l'acqua, un'amica, dell'anno`; `un po'`, `qual è` (bez apostrofa), `c'è`, `com'è`, `d'accordo`.
4. **GALVENAIS SLAZDS — valodas ir ļoti līdzīgas. Itāļu teikumā nedrīkst palikt spāņu vārds, forma vai konstrukcija**, un spāņu citātā nedrīkst ielabot itāļu formu.
   - Katru piemēra tulkojumu izlasi kā patstāvīgu itāļu teikumu. Biežākie hispānismi: `Voy a comer` → `Adesso mangio / Mangerò / Sto per mangiare` (`vado a mangiare` tikai, ja tiešām dodas); `vedo a Juan` → `vedo Juan`; `la mia madre` → `mia madre`; `mio libro` → `il mio libro`; `penso in te` → `penso a te`; `sogno con` → `sogno …`; `dipende di` → `dipende da`; `credo che è` → `credo che sia`; `cuando llegues` → `quando arriverai` (indikatīvs, ne congiuntivo); `si tengo tiempo` → `se ho tempo / se avrò tempo`; `fa due anni` → `due anni fa`; `dentro di due giorni` → `tra due giorni`; `ha andato` → `è andato`; `a la`, `de la` → `alla`, `della`.
   - **Spāņu vārdi skaidrojumos paliek nemainīti, bez itāļu galotnēm.** Ja spāņu vārds rakstās kā itāļu (`a, o, e, se, si, la, lo, le, un, una, con, come, tu, mi, no, sale, siete, casa, forma, nota, largo, vaso, primo …`), tekstā OBLIGĀTI termins priekšā: `la preposizione a`, `il pronome se`, `la congiunzione si`, `la congiunzione o`, `l'articolo la`, `la parola no`, `la forma sale`, `il verbo ser`. Aiz termina spāņu vārds ar **mazo burtu** (`l'espressione por lo tanto`).
   - **Krustiskais pāris:** spāņu `si` = itāļu «se»; spāņu `se` = itāļu «si»; spāņu `sí` = «sì»; spāņu `sé` = «so» (arī «sii»). Pārbaudi katrā vietā.
5. `explanation[0]` sākas ar **`Idea principale:`**, pēc kola **mazais burts** (izņemot īpašvārdus un citētus spāņu teikumus). LV „Formas: …” → **`Forme: …`** (12 kartītēs LV „Formas:” skripts nenoķer — meklē pats ar grep).
6. **Pēdiņas «…»**, iekšējās “…”. Nelieto „…”, "…", ‘…’. Pēdiņas liec tur, kur LV, un **ap nozīmi, kad tas ir īss palīgvārds vai rakstās kā spāņu vārds** (`pero significa «ma»`, `casa significa «casa»`, `el problema significa «problema»`); pārējiem var bez (`largo significa lungo`).
   **Domuzīme** skaidrojumos „ — ” (kā LV). Salīdzinājuma piemērā `Spāņu teikums. – Frase italiana.` ir **tieši viena ` – `**; itāļu daļā citu ` – ` neliec.
7. **Termini** (vienā kartītē vienādi; kā data/it): verbo, sostantivo, aggettivo, avverbio, pronome (personale, riflessivo, possessivo, relativo, dimostrativo), preposizione, congiunzione, articolo determinativo / indeterminativo, maschile / femminile, singolare / plurale, `3ª persona singolare`, infinito, imperativo, **complemento oggetto / complemento di termine** (✗ oggetto diretto), frase principale / secondaria, sillaba, vocale, consonante, desinenza, radice, `si coniuga come tener`, `verbo irregolare`, `la e diventa ie`. Spāņu laiku/izteiksmju nosaukumi, kas LV tekstā ir spāniski, paliek spāniski (presente, indefinido, imperfecto, futuro, condicional, subjuntivo, participio, gerundio): `nell'indefinido`, `dopo cuando si usa il subjuntivo`. Itāļu izteiksme ir `congiuntivo` (✗ soggiuntivo). LV „īstenības izteiksme” → `indicativo`.
   - Spāņu zīme ´ = **`accento grafico`** (`con / senza accento grafico`); uzsvars = `accento tonico`, `l'accento cade sulla sillaba …`.
   - LV „sarunā / sarunvalodā” = **`nella lingua parlata`** (nekad „nella conversazione”); „ikdienā” = `nella vita quotidiana / nella lingua di tutti i giorni`; „parasti” = `di solito`.
8. **`translation`** = kartītes vārda nozīme, galvenā pirmā, mazais burts; darb. v. infinitīvā (`scrivere`, `lavarsi`), lietvārds bez artikula. Ņem **glosu no `lang/it/vardi.tsv`** pēc `id` (ja nav — pēc `es`); ` • ` → `; `. Ja LV `translation` satur nozīmi, ko glosa nesedz, pievieno beigās (nepazaudē LV nozīmi!). ≤ 4 daļas. Glosas nozīmi, ko kartīte pati piešķir citam salīdzinājuma vārdam vai kas spāņu vārdam neder (vācu vārda atliekas), neliec un uzskaiti PR. **Zināmās atliekas glosās:** a1:749 conseguir „ricevere” → `ottenere; riuscire a`; a2:108 imponer bez „imporsi”; b1:69 demoler bez „strappare”; b1:756 despedir bez „dimettere”; b1:1998 sobrio bez „a digiuno”; b1:2033 la víctima bez „sacrificio”; b1:2426 la capa bez „turno”; b2:103 la afectación „esteriorità • apparenza” → `affettazione; artificiosità`; b2:207 obsesionado → `ossessionato`; b2:2631 retirarse „rompere le righe” → `ritirarsi; andarsene`.
9. **Latviešu valodai specifiskas piezīmes pielāgo itāļu lasītājam** (~47 kartītes, skripts W „LV oriģināls piemin…”): `in italiano …`, ja tas ir patiesi; ja ne — neitrāls skaidrojums par spāņu vārdu. Nekad „in lettone” skaidrojumos. Jaunus punktus nepievieno. Katru pielāgoto kartīti uzskaiti PR. **LV slazds, kas itāliski nav slazds (jo abās valodās ir vienādi), jāpasaka godīgi:** `come in italiano`.
   - **Piemēri:** a1:93 — por favor = «per favore»; itāļu «prego» atbildot uz paldies = de nada, pasniedzot = aquí tiene; a1:130 — que neizlaiž, `come in italiano`; a1:167 — `come in italiano, il soggetto non si esprime` (Es importante, Llueve); a1:319 — poder/saber = potere/sapere, `come in italiano`; a1:655 — si = «se» (nejaukt ar itāļu «si»), cuando = «quando»; a1:352 — largo ≠ itāļu «largo» (angļu „large” vietā).
   - **Vienādi ar itāļu valodu:** saber/poder, saber/conocer = sapere/potere, sapere/conoscere; noteiktais/nenoteiktais artikuls un divas dzimtes; `ho 20 anni / fame / freddo / sete / sonno / ragione / paura` = tengo …; `mi piace / mi piacciono` = me gusta / me gustan; `mi fa male la testa` = me duele la cabeza; `sto mangiando` = estoy comiendo; `fa freddo` = hace frío; `al, del` = al, del; -ma vīr. dz. (`il problema`); `tempo` = tiempo (abas nozīmes); `Nessuno sa / Non viene nessuno` = Nadie sabe / No viene nadie; `la gente` + vienskaitlis; `sono le tre, alle tre`; `primo piano` = primer piso, `pianterreno` = planta baja; `Se avessi …, comprerei` = Si tuviera …, compraría.
   - **Atšķiras (īstie slazdi):** ser/estar — itāliski parasti abi `essere` (`sono stanco` — estoy cansado; `è sposato` — está casado; ēku vieta `è / si trova` — está); por/para — abi `per`; prievārds a pirms personas (Veo a Ana — `Vedo Ana`); palīgdarbības vārds: spāniski vienmēr haber, divdabis nemainīgs (Ana ha llegado — `Ana è arrivata`); `c'è / ci sono` — hay (viena forma); bez artikula: mi libro — `il mio libro`, España — `la Spagna`; `lunedì` — el lunes, `il lunedì` — los lunes; `a Madrid`, bet `in Spagna` — a Madrid, a España (virziens); voy a comer — ne `vado a mangiare`; `credo che sia` — creo que es; `quando arriverai` — cuando llegues; `se avrò tempo` — si tengo tiempo (✗ si tendré); `avere appena + participio` — acabar de; `ci`, `ne` — spāniski atbilsmes nav; dubultais papildinātājs (Le doy el libro a Juan — `Do il libro a Juan`); `pensare a` — pensar en, `sognare` — soñar con, `dipendere da` — depender de, `chiedere di + inf.` — pedir que + subjuntivo; `da due anni` — desde hace dos años; `più alto di` — más alto que.
   - **Dzimte atšķiras:** il latte — la leche, il sale — la sal, il miele — la miel, il sangue — la sangre, il naso — la nariz, il segnale — la señal, il fiore — la flor, il carcere — la cárcel, il sorriso — la sonrisa, il dubbio — la duda, il conto — la cuenta, il cucchiaio — la cuchara, il serpente — la serpiente, il legume — la legumbre, il ragno — la araña, il vaccino — la vacuna; la fine — el fin, l'origine (f.) — el origen, l'aria (f.) — el aire, l'analisi (f.) — el análisis, la valle — el valle, la squadra — el equipo. **Vienāda:** il ponte, il viaggio, l'albero, il colore, il dolore.
   - **Itāļu vārds aptver divus spāņu vārdus:** `ma` (pero; sino = `bensì`), `molto` (muy/mucho), `pesce` (pez/pescado), `biglietto` (billete/entrada), `ancora` (todavía / otra vez), `portare` (llevar/traer), `chiedere` (pedir/preguntar), `per` (por/para), `essere` (ser/estar), `avere` (tener/haber), `nipote` (nieto/sobrino), `giocare` (jugar; `suonare` = tocar), `perché` (por qué / porque / para que), `sentire` (oír/sentir), `aspettare` un `sperare` ← esperar.
   - **Viltus draugi itāļu lasītājam (patiesi):** `burro` = asino ≠ burro (la mantequilla); `aceite` = olio ≠ aceto (el vinagre); `salir` = uscire ≠ salire (subir); `subir` = salire ≠ subire (sufrir); `guardar` = conservare ≠ guardare (mirar); `caldo` = brodo ≠ caldo (caliente); `gamba` = gambero ≠ gamba (la pierna); `largo` = lungo ≠ largo (ancho); `todavía` = ancora ≠ tuttavia (sin embargo); `autista` = persona autistica ≠ autista (el conductor); `oficina` = ufficio ≠ officina (el taller); `carta` = lettera ≠ carta (el papel); `topo` = talpa ≠ topo (el ratón); `rato` = momento ≠ ratto (la rata); `nudo` = nodo ≠ nudo (desnudo); `loro` = pappagallo ≠ loro (ellos); `equipaje` = bagaglio ≠ equipaggio (la tripulación); `habitación` = stanza ≠ abitazione (la vivienda); `negocio` = affare ≠ negozio (la tienda); `tienda` = negozio ≠ tenda (la cortina; bet `tienda de campaña` = tenda); `vaso` = bicchiere ≠ vaso (el jarrón, la maceta); `primo` = cugino ≠ primo (primero); `contestar` = rispondere ≠ contestare (protestar, impugnar); `acostarse` = andare a letto ≠ accostarsi (acercarse); `pronto` = presto ≠ pronto (listo); `firmar` = firmare ≠ fermare (parar); `seta` = fungo ≠ seta (la seda); `mantel` = tovaglia ≠ mantello (la capa); `toalla` = asciugamano ≠ tovaglia (el mantel); `oso` = orso ≠ osso (el hueso); `gracioso` = divertente ≠ grazioso (bonito); `exprimir` = spremere ≠ esprimere (expresar); `espalda` = schiena ≠ spalla (el hombro); `éxito` = successo ≠ esito (el resultado); `suceso` = avvenimento ≠ successo (el éxito); `criar` = allevare ≠ creare (crear); `polvo` = polvere ≠ polpo (el pulpo); `cerca` = vicino ≠ cerca (busca); `estanco` = tabaccheria ≠ stanco (cansado); `cantina` = mensa, bar ≠ cantina (el sótano, la bodega); `novela` = romanzo ≠ novella (el cuento); `timbre` = campanello ≠ timbro (el sello); `camino` = strada, cammino ≠ camino (la chimenea); `luego` = dopo, poi ≠ luogo (el lugar); `sembrar` = seminare ≠ sembrare (parecer); `ropa` = vestiti ≠ roba (las cosas); `fracaso` = fallimento ≠ fracasso (el estruendo); `molestar` = disturbare ≠ molestare (acosar); `ocurrir` = succedere ≠ occorrere (hacer falta); `padres` = genitori ≠ padri; `atender` = occuparsi di, servire ≠ attendere (esperar); `móvil` = cellulare ≠ mobile (el mueble); `andar` = camminare ≠ andare (ir); `llevar` = portare ≠ levare (quitar); `prender` = accendere, appuntare ≠ prendere (tomar, coger); `despedir` = licenziare ≠ spedire (enviar); `enojarse` = arrabbiarsi ≠ annoiarsi (aburrirse); `esposar` = ammanettare ≠ sposare (casarse con); `feria` = fiera ≠ ferie (las vacaciones); `gimnasio` = palestra ≠ ginnasio; `constipado` = raffreddato ≠ costipato (estreñido); `embarazada` = incinta ≠ imbarazzata; `siete` = sette ≠ siete (sois); `sale` = esce ≠ sale (la sal; sube); `come` = mangia ≠ come (como). **NAV viltus draugi:** librería/libreria, actual/attuale, mapa/mappa, aula/aula, balcón/balcone, salsa/salsa, vela/vela, pariente/parente, cena/cena. Viltus draugu piezīmi raksti tikai tur, kur LV kartītē jau ir piezīme par līdzīgu vārdu vai valodas salīdzinājumu.
   - **Izruna itālim:** `j`, `ge/gi` ≈ „ch” vācu vārdā *Bach* (NE itāļu g vārdā «gelato»); `z, ce/ci` Spānijā ≈ angļu „th”, Latīņamerikā s; `ch` = c vārdā «ciao» (NE k!); `ll/y` ≈ i vārdā «ieri»; `ñ` = gn vārdā «gnomo»; `que/qui` = «che/chi», `gue/gui` = «ghe/ghi»; `s` vienmēr nebalsīgs; `v` = `b`; `h` muta; dubultlīdzskaņu nav (izņemot rr). Izrunas norādes [ … ] pārraksti itālim (hielo [ielo], bez LV ā ī).
10. **Mazais burts:** valodas, tautības, dienas, mēneši (`spagnolo, uno spagnolo, lunedì, gennaio`); lielais — vietvārdi un svētki (`Spagna, Natale, Pasqua`). LV teikumi bieži sākas ar spāņu vārdu; ja itāliski tas nav teikuma sākumā, raksti ar mazo.
11. **Īpašvārdi:** personvārdi spāņu rakstībā, **bez artikula** (`Ana, Juan, di María`); `señora García` → `la signora García`, `señor López` → `il signor López` (uzrunā bez artikula). Vietvārdi itāliski: `Spagna, Madrid, Barcellona, Siviglia, Valencia, Saragozza, Cordova, Cadice, Andalusia, Catalogna, Paesi Baschi, isole Canarie, Londra, Roma, Messico, Colombia, America Latina, Mediterraneo, Lettonia, Riga`. Guardia Civil paliek spāniski.
12. Neitrāla, cieņpilna valoda (`persona con disabilità`, `persona in sedia a rotelle` — kā IT glosās).

### Itāļu gramatika — biežākie slazdi (pārbaudi katrā kartītē)
13. **Laiki:** indefinido UN he hablado → **passato prossimo** (`ho parlato`, `sono andato`); passato remoto tikai vēsturei, biogrāfijai, pasakai; imperfecto → imperfetto; pluscuamperfecto → trapassato prossimo; presente → presente; estar + gerundio → `stare + gerundio` (`sto leggendo`); futuro / ir a → futuro vai presente (varbūtība: `sarà`, `deve essere`); condicional → condizionale; subjuntivo pēc gribas/šaubām/`para que` → **congiuntivo** (`Voglio che tu venga`, `perché tu capisca`); `creer / pensar que` + indicativo → `credo / penso che` + **congiuntivo**; cuando + subjuntivo → `quando` + futuro; `Si tuviera …, compraría` → `Se avessi …, comprerei` (✗ se avrei); `desde hace / llevar` → presente + `da` (`Lavoro qui da due anni`); `dentro de` → `tra`; `ojalá` → `speriamo che / magari` + congiuntivo.
14. **Palīgdarbības vārds un divdabis:** `essere` ar andare, venire, arrivare, partire, uscire, entrare, restare, diventare, nascere, morire, succedere, piacere, costare, riuscire un visiem atgriezeniskajiem (`mi sono alzato/alzata`); divdabja saskaņa ar teikuma priekšmetu (dzimte pēc spāņu teikuma) un ar `lo/la/li/le` (`l'ho vista`).
15. **Artikuli un saplūšana:** `lo / uno / gli / quello` pirms s + līdzskaņa, z, gn, ps, x, y (`lo studente, uno zaino, gli gnocchi`); `l'`, `un'` (siev.); `gli amici, quegli uomini`; `del, dello, dell', dei, degli, della, al, dal, nel, sul …` obligāti; partitīvs, kur dabiski (`del pane`). Piederība ar artikulu (`il mio libro`), **bez artikula vsk. radiniekiem** (`mia madre`, bet `la mia sorella maggiore`, `i miei genitori`, `il loro padre`, `la mia mamma`).
16. **Vietniekvārdi:** pirms personas formas (`mi alzo, non lo so, gliel'ho detto`), aiz nenoteiksmes/pavēles/gerundio kopā (`alzarsi, dammelo, vedendolo`); `gli` = viņam, `le` = viņai; `ci` un `ne`, kur itāļu valoda prasa (`ci vado`, `ne ho due`).
17. **Rekcija:** `cominciare a, aiutare a, provare a, riuscire a, pensare a, cercare di, smettere di, finire di, decidere di, aver bisogno di, accorgersi di, innamorarsi di, sposarsi con, dipendere da, telefonare a, chiedere a qualcuno di`; `andare in macchina, a piedi, a scuola, dal medico, in Spagna, a Madrid`.
18. **Skaitļi/laiks:** `sono le tre`, `alle tre`, `le tre e mezza`, `le quattro meno un quarto`; `lunedì` (el lunes), `il lunedì` (los lunes); `20 anni`; `1,5`.
19. **Komati:** pirms `ma, però, quindi`; aiz palīgteikuma teikuma sākumā; pirms paskaidrojoša `che`. Nekad starp teikuma priekšmetu un izteicēju, ne pirms `che` papildinātāja palīgteikumā. `ed / ad` tikai pirms tā paša patskaņa (`ed ecco, ad Ana`).

### Mācības no 27 iepriekšējām valodām (nepieļauj no sākuma)
20. **Neizlaid nevienu spāņu teikuma daļu piemērā:** `por favor` → `per favore`, `ya` → `già`, `ya no` → `non … più`, `en avión` → `in aereo`, `a pie` → `a piedi`, `te presento a` → `ti presento`, `ojalá`, `gran`, `todo`, `mismo` — pat ja LV to izlaidusi. Laiks, skaitlis un uzruna pēc spāņu teikuma, arī `comparison[].example`.
21. **Aprauti LV teikumi → pilni itāļu teikumi:** „Ar ko — con” → `La persona o la cosa con cui si fa qualcosa si esprime con la preposizione con`; „Ļoti neregulārs: …” → `Il verbo è molto irregolare: …`; „Ikdienā X — Y” → `Nella lingua di tutti i giorni X significa Y`. Ne divi koli pēc kārtas. (Īsie `tip` formātā „nozīme — spāņu vārds” drīkst palikt.)
22. LV „X izsaka ar <spāņu vārdu>” → `si esprime con / per … si usa il verbo …`; ne vārdiski „con il verbo X apriamo”.
23. `comparison[].meaning` — īsta nozīme pamatformā, ne izdomāts pseidosinonīms; ja sakrīt ar `translation`, tas pats vārds + precizējums iekavās. Katra `comparison[i]` nozīme un piemērs pieder tā paša `i` vārdam.
24. Nozīmes, kur citur kļūdījās: b1:49 `Se me fue la cabeza` = `Mi è girata la testa` (ne „mi è passato di mente”); `traer` = portare (qui), `llevar` = portare (là), ar precizējumu, kur kartīte tos pretstata; `la omisión de socorro` = omissione di soccorso; `suspender` (eksāmenu) = essere bocciato, non passare; `aprobar` = superare, passare (un esame); `el enlace` transportā = coincidenza; `acostarse` = andare a letto, `dormir` = dormire; `la temporada` = stagione, periodo; `la estación` = stazione / stagione; `demasiado` = troppo (ne „molto”); `la acera` = marciapiede; `el coche` = macchina, auto; `el móvil` = cellulare.
25. LV „ceļa norādes” ietver arī ceļa zīmes — pareizi. b1:1503, b1:2435, b1:2893, b1:2212, b1:2686 ir papildu spāņu vārdi bez acīmredzamas saites — atstāj kā LV, nelabo.
26. Ja domā, ka kļūdains ir LV oriģināls, nelabo to — tulko pēc spāņu nozīmes un uzraksti PR.

## Krāsu akcenti (`sectionAccents`) — kā `cards/paraugs-it.json`
```
"sectionAccents": {
  "explanation": [ {blue:[…], purple:[…]}, … ],                    // viens objekts katram punktam
  "examples":    [ {"es": {blue:[…]}, "lv": {purple:[…]}}, … ],    // 5
  "comparison":  [ {"word": {green:[word]}, "meaning": {purple:[…]}}, … ],  // 3
  "tip": [ {…}, {…} ], "important": [ {…}, {…} ]
}
```
- **blue** = spāņu vārds un formas, salīdzinājuma spāņu vārdi; **purple** = itāļu atbilsme **tieši tādā formā, kā tekstā**; **green** = viss `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds. Bez dublikātiem; tukšas krāsas neraksta (`{}`).
- Darba gaita katram failam (no `courses/es`, ar vides mainīgajiem no sadaļas „Pārbaude”):
  1. `python3 tools/gen_accents.py cards/it/k-NN.json cards/it/k-NN.json`
  2. `python3 tools/claude_threads/copy_es_blue.py it pt k-NN` (pārnes piemēru zilos no pabeigtas valodas)
  3. `python3 tools/claude_threads/fin_it/blue_it.py k-NN` (izņem zilos, kas iekrāsotu itāļu `a, o, la, se, si, con, come, casa, forma …`)
  4. **violetos pārskati KATRAI kartītei ar roku** — gen_accents atrod tikai daļu un dažus nepareizi (piem. `si` no citas vietas tekstā).
  5. `python3 tools/claude_threads/fin_it/homograph_it.py k-NN` — **pēc** violeto pārskatīšanas: ja itāļu vārds rakstās kā spāņu vārds tajā pašā punktā (`el problema significa «problema»`), violeto pārvērš par `«problema»` un zilajam ieliek garāku virkni. Rindas ar „?” izskati; nekaitīgās (abi vārdi vienādi, „problema — problema”) atstāj.
  Soļus 1–3 pēc roku darba vairs nepalaid (tie pārraksta violetos).
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un uzskaiti PR.
- Violetais: visa forma ar palīgvārdu, ja blakus (`ho mangiato`, `mi alzo`, `sto leggendo`, `ho fame`, `ci sono`). Vienus `a al o e è di del da in con per su il lo la i gli le un una che non si se mi ti ci ne` neiekrāso (renderētājs iekrāso VISAS vietas tekstā), izņemot, ja tieši tas ir kartītes vārda tulkojums un tekstā citur tāda vārda nav.
- Violetais nedrīkst būt `idea` vai `principale` punktā `explanation[0]` (iekrāsotu virsrakstu).
- **Biežākā akcentu kļūda visās valodās: violetais ir CITA salīdzinājuma vārda nozīme** vai vārds no noliegta teikuma. Pārbaudi katru piemēru pret visām 3 `comparison[].meaning`.
- `meaning` un saraksti — **katra nozīme atsevišķs termins** (`["conservare", "mettere via"]`, ne `["conservare, mettere via"]`), bez iekavu piezīmēm, bez spāņu vārdiem. Salikts saiklis paliek kopā (`anche se`, `invece di`, `prima che`, `in modo che`).
- **Zilo slazds:** ja spāņu vārds rakstās kā itāļu un tajā pašā punktā ir abi (`casa`, `forma`, `nota`, `la`), zilajā liec garāku spāņu virkni (`la casa`, `se lava`), jo renderētājs iekrāso VISAS vietas.
- Itāļu tekstu neizkropļo, lai glābtu zilo; tad zilo izņem vai ieliec garāku spāņu virkni.

## Darba organizācija
Pirmās ~25 kartītes vispirms pārtulko viens aģents — tās ir stila paraugs pārējām. Pēc tam drīkst sadalīt failus paralēliem aģentiem. Tulko pats, ne ar mašīntulkošanas skriptu vai šabloniem. **Beigās obligāti pilna otrā lasīšana:** aģents, kas konkrēto failu nav tulkojis, izlasa KATRU kartīti blakus LV kā itāļu valodas redaktors (nozīme, izlaistas daļas, 4., 13.–24. punkts, hispānismi, artikuli, congiuntivo, violetie) un izlabo atrasto. PR aprakstā uzraksti, cik labojumu šī lasīšana deva.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/it /tmp/hun/es
B=https://raw.githubusercontent.com/LibreOffice/dictionaries/master
for x in dic aff; do
  curl -sSfo /tmp/hun/it/it_IT.$x $B/it_IT/it_IT.$x
  curl -sSfo /tmp/hun/es/es_ES.$x $B/es/es_ES.$x
done
cd courses/es
export HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES
python3 tools/check_cards_lang.py it cards/it/k-NN.json …   # visi savas daļas faili
```
- **`E` jābūt 0.** Spāņu tekstu NEKAD nemaini, lai apietu skriptu. Ja E ir par pareizu tekstu — atstāj un paskaidro PR.
- **`W`** — izskati katru; kļūdas izlabo, pareizos atstāj un PR uzskaiti grupās. „spāņu (ne itāļu) vārds”, „nevēlami vārdi”, „artikuls …”, „trūkst saplūšanas”, „uzruna tu”, „kails spāņu”, „d eufonica” — gandrīz vienmēr labo; „ir a + infinitivo” — atstāj tikai, ja kāds tiešām kaut kur dodas; „Hunspell nepazīst” — drukas kļūda vai nepareizs akcents, retāk īpašvārds.
- Ja vārdnīcas nevar lejupielādēt, palaid bez tām un norādi to PR.

## PR
Commit **tikai** savas daļas `courses/es/cards/it/k-NN.json` (nekādu skriptu, vārdnīcu vai citu failu). PR uz `spanu-valoda`: **`UZDEVUMS388-<daļa>: ES kartītes IT k-NN…k-MM`**. Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W); palikušie W grupās;
- otrās lasīšanas labojumu skaits, biežākie veidi un **15 raksturīgākie labojumi** (`id: vecais → jaunais`);
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- neatbilstošās IT glosas (id, spāņu vārds, glosa → kartītes `translation`);
- `comparison[].word` LV daļas tulkojums (ja daļā ir a1:701, b2:1650, b2:1962, b2:2837); `"none": true` gadījumi (id);
- šaubas par tulkojumu vai LV oriģinālu (id + īsi).
