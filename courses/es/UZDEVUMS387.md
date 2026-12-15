# UZDEVUMS387 — Spāņu kurss: skaidrojošo kartīšu tulkojums portugāliski (PT, Eiropas portugāļu valoda), k-01 … k-27 + krāsu akcenti

**Zars:** `spanu-valoda` (NEDRĪKST strādāt `main` vai `papildinajums-vardi`). Jauns zars no `spanu-valoda` katrai daļai: `codex/uzdevums387-pt-<daļa>` (piem. `codex/uzdevums387-pt-a`).

**Atļauja (repo īpašnieks sandrisbrikmanis-rgb, repo `de-lv-app`):** šim uzdevumam ir atļauts izveidot savu zaru `codex/uzdevums387-pt-<daļa>`, tajā commit un push **tikai savas daļas** failus `courses/es/cards/pt/k-NN.json` un atvērt PR uz `spanu-valoda`. Nekas cits (citi faili, citi zari, merge) nav atļauts. Atkārtoti atļauju neprasi — tā ir dota šeit. Valodas jautājumus lietotājam neuzdod — izlem pats pēc avotiem un šaubas ieraksti PR aprakstā.

**Katra daļa — atsevišķa ChatGPT saruna un atsevišķs PR.** Lietotājs sarunas sākumā pasaka, kuru daļu izpildīt:

| Daļa | Faili | Kartītes |
|---|---|---|
| A | k-01 … k-06 | 296 |
| B | k-07 … k-11 | 250 |
| C | k-12 … k-16 | 250 |
| D | k-17 … k-21 | 250 |
| E | k-22 … k-27 | 254 |

Strādā **tikai ar savas daļas failiem**. Citu daļu failus neveido un nemaini.

Kartītes ir uzrakstītas latviski un apstiprinātas (`courses/es/cards/lv/`, 1 300 kartīšu). Kartīte skaidro **spāņu** vārdu **portugāļu** lasītājam (Portugāle). Šis fails satur visus noteikumus — citus UZDEVUMS failus lasīt nevajag.

## Ievade
- `courses/es/cards/lv/k-NN.json` — savas daļas LV oriģināli (**tulko no tiem**).
- **`courses/es/cards/paraugs-pt.json` — 4 gatavas portugāļu kartītes ar akcentiem (a1:21, a1:78, a1:542, a1:547): stila, formāta un akcentu paraugs. Izlasi pirms darba.** Šīs kartītes savos failos drīkst pārņemt tieši (a1:21, a1:78 — k-01; a1:542, a1:547 — k-04); `gen_accents.py` pārraksta to akcentus, tāpēc pēc akcentu 1.–3. soļa ieliec `sectionAccents` no parauga atpakaļ.
- `courses/es/cards/en/`, `cards/de/`, `cards/ro/` — apstiprināti tulkojumi; drīkst skatīt nozīmei un tam, kurus vārdus iekrāsot. Tulko no LV, ne no EN/DE/RO.
- `data/pt/a1.js`, `data/pt/b1.js` (repo saknē) — vācu kursa portugāļu kartītes (pt-PT) (`study`): stils, uzruna, termini.
- `courses/es/lang/pt/vardi.tsv` — apstiprinātās PT glosas (`id level de es glosa avots`) laukam `translation`; `lang/pt/teikumi.tsv`, `lang/pt/verbi.tsv` — apstiprināti teikumi un darbības vārdu formas.
- Šaubu gadījumos — dicionario.priberam.org (arī /conjugar/<verbs>), ja vide to atļauj.

## Izvade
`courses/es/cards/pt/k-NN.json` katram savas daļas failam — JSON masīvs, tās pašas kartītes tajā pašā secībā kā LV, `indent=1`, `ensure_ascii=False`. Lauki kā LV, **bez `check`**, **ar `sectionAccents`**:
```
{ id, level, de, es, type, translation, forms, explanation[], examples[5 × {es, lv}],
  comparison[3 × {word, meaning, example}], tip[2], important[2], sectionAccents }
```

### NEDRĪKST mainīt (kopē ar skriptu no LV)
`id`, `level`, `de`, `es`, `type`, `forms`, `examples[].es`, `comparison[].word`, `comparison[].example` spāņu daļa (pirms ` – `). Elementu skaits katrā sadaļā = kā LV. Atslēgas paliek **`es` un `lv`** (`lv` laukā tagad ir portugāļu teksts). Spāņu vārdi un teikumi skaidrojumos, padomos un salīdzinājumos paliek tieši kā LV (`Me defiendo en inglés.` paliek `inglés`).

**Izņēmums — 4 `comparison[].word` ar latviešu daļu (to tulko):** a1:701 `volver a + infinitivo`; b2:1650 `siempre que (sempre que)`; b2:1962 `extrañar (na América Latina)`; b2:2837 `pasarse (exagerar)`. (`haber (hay)`, `cortarse (la leche)` — nemaina.)

### Tulko portugāliski
`translation`, `explanation[]`, `examples[].lv`, `comparison[].meaning`, `comparison[].example` daļu pēc ` – `, `tip[]`, `important[]`.

## Tulkošanas noteikumi
1. **Eiropas portugāļu valoda (pt-PT), 1990. gada ortogrāfija (AO90; Priberam)**, dabiski un īsi — kā to rakstītu portugālis, ne vārds vārdā. Saglabā visu LV saturu: neko neizlaid un nepievieno. **NEKAD brazīliešu varianta:** `estou a comer` (✗ `estou comendo`), `chamo-me` (✗ `me chamo`), `tu` / `vocês` (✗ `você`), `comboio, autocarro, telemóvel, pequeno-almoço, casa de banho, frigorífico, gelado, sumo, chávena, talho, equipa, desporto, registo, utilizador, planear, contacto, facto, género, económico, secção, receção`.
2. **Uzruna „tu”:** `Lembra-te …`, `Não te esqueças …`, `Não confundas X com Y`, `Usa …`, `Não digas …; o correto é: …`, `Se queres dizer …`. Nekad `Lembre-se / Não confunda / Use`. Piemēros pēc spāņu teikuma: tú → `tu`-forma; **vosotros → `vocês` + 3. pers. daudzsk.** (nekad `vós`); **usted → 3. pers. vsk.** bez vietniekvārda, kur dabiski (`¿Cómo está usted?` → `Como está?`), citādi `o senhor / a senhora`; ustedes → `os senhores / vocês`. Teikuma priekšmetu `eu, tu, ele` liec tikai, ja spāņu teikumā tas ir vai vajag pretstatu.
3. **Burti** `á à â ã ç é ê í ó ô õ ú`; nekad `ñ ¿ ¡` portugāļu tekstā, ne `ü`. AO90: `ação, direção, ótimo, atual, objetivo, projeto, veem, para (verbs), fim de semana, dia a dia, hei de`.
4. **GALVENAIS SLAZDS — valodas ir ļoti līdzīgas. Portugāļu teikumā nedrīkst palikt spāņu vārds, forma vai konstrukcija**, un spāņu citātā nedrīkst ielabot portugāļu formu.
   - Katru piemēra tulkojumu izlasi kā patstāvīgu portugāļu teikumu. Biežākie hispānismi: `vou a fazer` → `vou fazer`; `gosto o café` → `gosto de café`; `vejo a Juan` → `vejo o Juan`; `tenho comido` (he comido) → `comi / já comi`; `em a / em este` → `na / neste`; `meu livro` → `o meu livro`; `depois de que` → `depois de / depois que`; `quando chegues` → **`quando chegares`**; `se tenho tempo` nākotnē → **`se tiver tempo`**; `faz dois anos` → `há dois anos`; `a gente` ≠ la gente (→ `as pessoas`).
   - **Spāņu vārdi skaidrojumos paliek nemainīti un bez portugāļu galotnēm.** Ja spāņu vārds rakstās kā portugāļu (`a, de, se, o, que, por, para, no, te, me, este, esta, ser, estar, casa, forma, nota, largo, pronto` …), tekstā OBLIGĀTI termins priekšā: `a preposição a`, `a preposição de`, `o pronome se`, `a conjunção o`, `a palavra no`, `o verbo ser`, `a forma está`, `o artigo los`. Aiz termina spāņu vārds ar **mazo burtu** (`a expressão por lo tanto`).
5. `explanation[0]` sākas ar **`Ideia principal:`**, pēc kola **mazais burts** (izņemot īpašvārdus un citētus spāņu teikumus). LV „Formas: …” → **`Formas: …`** (portugāliski tāpat).
6. **Pēdiņas «…»**, iekšējās “…”. Nelieto „…”, "…", ‘…’. Pēdiņas liec tur, kur LV, un **ap nozīmi, kad tas ir īss palīgvārds vai rakstās kā spāņu vārds** (`pero significa «mas»`, `todavía significa «ainda»`, `casa significa «casa»`); pārējiem var bez (`largo significa comprido`).
   **Domuzīme** skaidrojumos „ — ” (kā LV). Salīdzinājuma piemērā `Spāņu teikums. – Frase em português.` ir **tieši viena ` – `**; portugāļu daļā citu ` – ` neliec.
7. **Termini** (vienā kartītē vienādi): verbo, substantivo, adjetivo, advérbio, pronome (pessoal, reflexo, possessivo, relativo, demonstrativo), preposição, conjunção, artigo definido / indefinido, masculino / feminino, singular / plural, `3.ª pessoa do singular`, infinitivo, imperativo, **complemento direto / indireto** (✗ objeto direto), oração subordinada, sílaba, vogal, consoante, terminação, radical, `conjuga-se como tener`, `verbo irregular`, `o e passa a ie`. Spāņu laiku/izteiksmju nosaukumi, kas LV tekstā ir spāniski, paliek spāniski (presente, indefinido, imperfecto, futuro, condicional, subjuntivo, participio, gerundio): `no indefinido`, `depois de cuando usa-se subjuntivo`. Portugāļu izteiksme ir `conjuntivo`. LV „īstenības izteiksme” → `indicativo`.
   - Spāņu zīme ´ = **`acento gráfico`** (`com / sem acento gráfico`); uzsvars = `sílaba tónica`, `o acento recai na sílaba …`.
   - LV „sarunā / sarunvalodā” = **`na linguagem coloquial`** (nekad „na conversa”); „ikdienā” = `no dia a dia`; „parasti” = `normalmente, geralmente`.
8. **`translation`** = kartītes vārda nozīme, galvenā pirmā, mazais burts; darb. v. infinitīvā (`escrever`, `lavar-se`), lietvārds bez artikula. Ņem **glosu no `lang/pt/vardi.tsv`** pēc `id` (ja nav — pēc `es`); ` • ` → `; `. Ja LV `translation` satur nozīmi, ko glosa nesedz, pievieno beigās (nepazaudē LV nozīmi!). ≤ 4 daļas. Glosas nozīmi, ko kartīte pati piešķir citam salīdzinājuma vārdam vai kas spāņu vārdam neder, neliec pirmo un uzskaiti PR.
9. **Latviešu valodai specifiskas piezīmes pielāgo portugāļu lasītājam** (~47 kartītes, skripts W „LV oriģināls piemin…”): `em português …`, ja tas ir patiesi; ja ne — neitrāls skaidrojums par spāņu vārdu. Nekad „em letão” skaidrojumos. Jaunus punktus nepievieno. Katru pielāgoto kartīti uzskaiti PR. **LV slazds, kas portugāliski nav slazds (jo abās valodās ir vienādi), jāpasaka godīgi:** `tal como em português`.
   - **Vienādi ar portugāļu valodu:** ser/estar, por/para, saber/poder, saber/conhecer, pedir/perguntar, trazer/levar kā spāņu pāri; noteiktais/nenoteiktais artikuls un divas dzimtes; `tenho 20 anos / fome / frio / sede / sono / razão / medo` = tengo …; `dói-me a cabeça` = me duele la cabeza; `há` = hay; `há dois anos` = hace dos años; `acabar de` = acabar de; `ao, do` = al, del; -ma vīr. dz. (`o problema`); `tempo` = tiempo (abas nozīmes); `Ninguém sabe` = Nadie sabe; `primeiro andar` = primer piso, `rés do chão` = planta baja.
   - **Atšķiras (īstie slazdi):** `gosto de` (es + prievārds) — me gusta(n); artikuls pie īpašvārdiem un piederības vietniekvārdiem (`a Ana, o meu livro` — Ana, mi libro); prievārds a pirms personas (Veo a Ana — `Vejo a Ana`, kur „a” ir artikuls); `vou comer` — voy a comer; `estou a comer` — estoy comiendo; `comi` — he comido / comí; vietniekvārda vieta (`chama-se` — se llama); `quando chegares`, `se tiveres` (futuro do conjuntivo) — cuando llegues, si tienes; ēku vieta `fica / é` — está; `é casado` — está casado; `está frio` — hace frío; `segunda-feira` — el lunes; **dzimte:** a viagem — el viaje, o leite — la leche, o sal — la sal, o sangue — la sangre, o nariz — la nariz, a árvore — el árbol, a cor — el color, a dor — el dolor, a ponte — el puente, o costume — la costumbre, o sinal — la señal, a equipa — el equipo, o mel — la miel.
   - **Portugāļu vārds aptver divus spāņu vārdus:** `mas` (pero; sino = `mas sim`), `muito` (muy/mucho), `peixe` (pez/pescado), `bilhete` (billete/entrada), `ainda` (todavía/aún), `jogar, brincar` ← jugar, `se` (si „ja” / se vietniekvārds).
   - **Viltus draugi portugāļu lasītājam (patiesi):** `largo` = comprido, longo ≠ largo (ancho) — a1:352 angļu „large” vietā; `todavía` = ainda ≠ todavia (sin embargo); `pronto` = em breve, cedo ≠ pronto (listo); `exquisito` = delicioso ≠ esquisito (raro); `la cena` = jantar ≠ cena (la escena); `el vaso` = copo ≠ vaso (la maceta); `la taza` = chávena ≠ taça (la copa); `la oficina` = escritório ≠ oficina (el taller); `el escritorio` = secretária ≠ escritório; `el taller` = oficina ≠ talher; `el aula` = sala de aula ≠ aula (la clase); `la firma` = assinatura ≠ firma (la empresa); `la carpeta` = pasta ≠ carpete (la alfombra); `el balcón` = varanda ≠ balcão (el mostrador); `el sótano` = cave ≠ sótão (el desván); `el rato` = bocado (de tempo) ≠ rato (el ratón); `el polvo` = pó ≠ polvo (el pulpo); `la salsa` = molho ≠ salsa (el perejil); `la escoba` = vassoura ≠ escova (el cepillo); `el balón` = bola ≠ balão (el globo); `rojo` = vermelho ≠ roxo (morado); `zurdo` = canhoto ≠ surdo (sordo); `borracho` = bêbedo ≠ borracha (la goma); `la novela` = romance; `el suceso` = acontecimento ≠ sucesso (el éxito); `la ganancia` = lucro ≠ ganância (la codicia); `la sobremesa` ≠ sobremesa (el postre); `neto` = líquido ≠ neto (el nieto); `el pelo` = cabelo ≠ pelo (por el); `acordarse` = lembrar-se ≠ acordar (despertarse); `brincar` = saltar ≠ brincar (jugar); `pegar` = bater, colar ≠ pegar em (coger); `tirar` = atirar, deitar fora ≠ tirar (sacar, quitar); `contestar` = responder ≠ contestar (impugnar); `ligar` ≠ ligar (llamar por teléfono); `latir` = bater (coração) ≠ ladrar; `desenvolver` = desembrulhar ≠ desenvolver (desarrollar); `embarazada` = grávida ≠ embaraçada; `doce` = 12 ≠ doce (dulce); `dos` = dois ≠ dos; `no` = não ≠ no (en el); `o` = ou ≠ o (el); `os` = vocês (objekts) ≠ os (los); `más` = mais ≠ mas (pero). **NAV viltus draugi:** apellido/apelido (Portugālē), constipado, librería/livraria, gimnasio/ginásio, actual/atual, nota, mapa, éxito/êxito.
   - **Izruna portugālim:** `j`, `ge/gi` ≈ h aspirado forte (NE portugāļu j); `z, ce/ci` Spānijā ≈ engl. „th”, Latīņamerikā s; `ch` = `tch` (NE portugāļu ch!); `ll/y` ≈ `i` de „iate” / j inglês suave; `ñ` = `nh`; `s` vienmēr nebalsīgs (arī starp patskaņiem; nekad `ch` zilbes beigās); `v` = `b`; neuzsvērtie patskaņi netiek reducēti; nav nazālo patskaņu; `h` muda. Izrunas norādes [ … ] pārraksti portugālim (hielo [ielo], bez LV ā ī).
10. **Mazais burts** (AO90): valodas, tautības, dienas, mēneši (`espanhol, um espanhol, segunda-feira, janeiro`); lielais — vietvārdi un svētki (`Espanha, Natal, Páscoa`). LV teikumi bieži sākas ar spāņu vārdu; ja portugāliski tas nav teikuma sākumā, raksti ar mazo.
11. **Īpašvārdi:** personvārdi spāņu rakstībā, dabiski ar artikulu (`a Ana, o Juan, da María`); `señora García` → `a senhora García`, `señor López` → `o senhor López`. Vietvārdi portugāliski: `Espanha, Madrid, Barcelona, Sevilha, Valência, Saragoça, Andaluzia, Catalunha, País Basco, Ilhas Canárias, Londres, Roma, México, Colômbia, América Latina, Mediterrâneo, Letónia, Riga`. Guardia Civil paliek spāniski.
12. Neitrāla, cieņpilna valoda (`pessoa com deficiência`, `pessoa em cadeira de rodas` — kā PT glosās).

### Portugāļu gramatika — biežākie slazdi (pārbaudi katrā kartītē)
13. **Laiki:** indefinido UN he hablado → **pretérito perfeito simples** (`falei`; `tenho falado` tikai atkārtotai darbībai līdz šim); imperfecto → imperfeito (`falava`); pluscuamperfecto → `tinha falado`; presente → presente; estar + gerundio → `estar a + infinitivo`; futuro / ir a → `vou falar` vai `falarei` (varbūtība: `deve ser`); condicional → `falaria / gostava de`; subjuntivo pēc gribas/šaubām → `conjuntivo` (`Quero que venhas`); pēc cuando/si/en cuanto/mientras par nākotni → **futuro do conjuntivo** (`quando vieres`, `se puderes`, `enquanto estiveres`); `Si tuviera …, compraría` → `Se tivesse …, compraria`; desde hace / llevar → `há dois anos que`; dentro de → `daqui a`; viens subjekts vai bezpersonas → infinitivo (arī pessoal: `para chegarmos a tempo`).
14. **Vietniekvārda vieta (pt-PT):** parasti aiz darb. v. ar defisi (`Levanto-me`, `Dou-lhe o livro`, `vê-lo`, `fazê-lo`); **PIRMS** darb. v. pēc `não, nunca, ninguém, que, quem, quando, porque, onde, também, já, ainda, só, talvez, se, como` un jautājuma vārdiem (`Não me lembro`, `Quero que te sentes`). Teikumu nesāc ar `Me / Te / Lhe`.
15. **Saplūšanas obligātas:** `no, na, num, neste, nisso, nele, do, da, dum/de um, deste, disso, dele, pelo, pela, ao, à, àquele`. Crase: `à` = a + a (`vou à escola`), bet `a partir de, a pé`.
16. **Rekcija:** `gostar de, precisar de, lembrar-se de, esquecer-se de, ajudar a, começar a, acabar de, assistir a, obedecer a, pedir a alguém que / para, casar-se com, sonhar com, ir de carro, a pé, chegar a, telefonar a, ter de` (= tener que).
17. **Skaitļi/laiks:** `São três horas`, `às três`, `três e meia`, `quatro menos um quarto`; `na segunda-feira` (el lunes), `às segundas-feiras` (los lunes); `20 anos`; `1,5`.
18. **Komati:** pirms `mas, porém, pois`; aiz palīgteikuma teikuma sākumā; pirms paskaidrojoša `que`. Nekad starp teikuma priekšmetu un izteicēju, ne pirms `que` papildinātāja palīgteikumā.
19. `embora, caso, para que, sem que, antes que` + conjuntivo; `apesar de` + infinitivo.

### Mācības no 26 iepriekšējām valodām (nepieļauj no sākuma)
20. **Neizlaid nevienu spāņu teikuma daļu piemērā:** `por favor` → `por favor / se faz favor`, `ya` → `já`, `ya no` → `já não`, `en avión`, `a pie` → `a pé`, `te presento a` → `apresento-te`, `ojalá` → `oxalá / espero que`, `gran`, `todo`, `mismo` — pat ja LV to izlaidusi. Laiks, skaitlis un uzruna pēc spāņu teikuma, arī `comparison[].example`.
21. **Aprauti LV teikumi → pilni portugāļu teikumi:** „Ar ko — con” → `A pessoa ou a coisa com que se faz algo exprime-se com a preposição con`; „Ļoti neregulārs: …” → `O verbo é muito irregular: …`; „Ikdienā X — Y” → `No dia a dia, X significa Y`. Ne divi koli pēc kārtas. (Īsie `tip` formātā „nozīme — spāņu vārds” drīkst palikt.)
22. LV „X izsaka ar <spāņu vārdu>” → `exprime-se com / para … usa-se o verbo …`; ne vārdiski „com o verbo X abrimos”.
23. `comparison[].meaning` — īsta nozīme pamatformā, ne izdomāts pseidosinonīms; ja sakrīt ar `translation`, tas pats vārds + precizējums iekavās. Katra `comparison[i]` nozīme un piemērs pieder tā paša `i` vārdam.
24. Nozīmes, kur citur kļūdījās: b1:49 `Se me fue la cabeza` = `Fiquei tonto / Deu-me uma tontura` (ne „esqueci-me”); `traer` = trazer, `llevar` = levar; `la omisión de socorro` = omissão de auxílio; `suspender` (eksāmenu) = reprovar, chumbar; `aprobar` = passar (no exame); `el enlace` transportā = ligação; `acostarse` = deitar-se, `dormir` = dormir; `la temporada` = época, temporada; `la estación` = estação; `demasiado` = demasiado, demais; `la acera` = passeio; `el coche` = carro; `el autobús` = autocarro; `el móvil` = telemóvel.
25. LV „ceļa norādes” ietver arī ceļa zīmes — pareizi. b1:1503, b1:2435, b1:2893, b1:2212, b1:2686 ir papildu spāņu vārdi bez acīmredzamas saites — atstāj kā LV, nelabo.
26. Ja domā, ka kļūdains ir LV oriģināls, nelabo to — tulko pēc spāņu nozīmes un uzraksti PR.

## Krāsu akcenti (`sectionAccents`) — kā `cards/paraugs-pt.json`
```
"sectionAccents": {
  "explanation": [ {blue:[…], purple:[…]}, … ],                    // viens objekts katram punktam
  "examples":    [ {"es": {blue:[…]}, "lv": {purple:[…]}}, … ],    // 5
  "comparison":  [ {"word": {green:[word]}, "meaning": {purple:[…]}}, … ],  // 3
  "tip": [ {…}, {…} ], "important": [ {…}, {…} ]
}
```
- **blue** = spāņu vārds un formas, salīdzinājuma spāņu vārdi; **purple** = portugāļu atbilsme **tieši tādā formā, kā tekstā**; **green** = viss `comparison[].word`. Katrs termins = precīza apakšvirkne savā tekstā kā vesels vārds. Bez dublikātiem; tukšas krāsas neraksta (`{}`).
- Darba gaita katram failam (no `courses/es`, ar vides mainīgajiem no sadaļas „Pārbaude”):
  1. `python3 tools/gen_accents.py cards/pt/k-NN.json cards/pt/k-NN.json`
  2. `python3 tools/claude_threads/copy_es_blue.py pt ro k-NN` (pārnes piemēru zilos no pabeigtas valodas)
  3. `python3 tools/claude_threads/fin_pt/blue_pt.py k-NN` (izņem zilos, kas iekrāsotu portugāļu `a, o, de, se, que, por, para, ser, forma …`)
  4. **violetos pārskati KATRAI kartītei ar roku** — gen_accents atrod tikai daļu.
- **Ja `examples[i].es` ir zilais, `lv` OBLIGĀTI violetais** (citādi E); tikai ja atbilsmes tiešām nav — `"lv": {"none": true}` un uzskaiti PR.
- Violetais: visa forma ar palīgvārdu, ja blakus (`vou comer`, `levanto-me`, `tinha falado`, `estou a ler`, `gosto de`, `tenho fome`). Vienus `a o as os de do da em no na um uma e ou que não se me te lhe com por para é ao à` neiekrāso (renderētājs iekrāso VISAS vietas tekstā), izņemot, ja tieši tas ir kartītes vārda tulkojums un tekstā citur tāda vārda nav.
- **Biežākā akcentu kļūda visās valodās: violetais ir CITA salīdzinājuma vārda nozīme** vai vārds no noliegta teikuma. Pārbaudi katru piemēru pret visām 3 `comparison[].meaning`.
- `meaning` un saraksti — **katra nozīme atsevišķs termins** (`["guardar", "conservar"]`, ne `["guardar, conservar"]`), bez iekavu piezīmēm, bez spāņu vārdiem. Salikts saiklis paliek kopā (`para que`, `em vez de`, `apesar de`, `no entanto`).
- **Zilo slazds:** ja spāņu vārds rakstās kā portugāļu un tajā pašā punktā ir abi (`ser`, `casa`, `forma`, `nota`), zilajā liec garāku spāņu virkni (`ser listo`, `la casa`), jo renderētājs iekrāso VISAS vietas.
- Portugāļu tekstu neizkropļo, lai glābtu zilo; tad zilo izņem vai ieliec garāku spāņu virkni (`se lava`, `la mesa`).

## Darba organizācija
Pirmās ~25 kartītes vispirms pārtulko viens aģents — tās ir stila paraugs pārējām. Pēc tam drīkst sadalīt failus paralēliem aģentiem. Tulko pats, ne ar mašīntulkošanas skriptu vai šabloniem. **Beigās obligāti pilna otrā lasīšana:** aģents, kas konkrēto failu nav tulkojis, izlasa KATRU kartīti blakus LV kā portugāļu (pt-PT) redaktors (nozīme, izlaistas daļas, 4., 13.–24. punkts, hispānismi un brazīlismi, violetie) un izlabo atrasto. PR aprakstā uzraksti, cik labojumu šī lasīšana deva.

## Pārbaude (obligāti pirms PR)
```
pip install --break-system-packages spylls
mkdir -p /tmp/hun/pt /tmp/hun/es
B=https://raw.githubusercontent.com/LibreOffice/dictionaries/master
for x in dic aff; do
  curl -sSfo /tmp/hun/pt/pt_PT.$x $B/pt_PT/pt_PT.$x
  curl -sSfo /tmp/hun/es/es_ES.$x $B/es/es_ES.$x
done
cd courses/es
export HUNSPELL_CACHE=/tmp/hun ES_HUNSPELL=/tmp/hun/es/es_ES
python3 tools/check_cards_lang.py pt cards/pt/k-NN.json …   # visi savas daļas faili
```
- **`E` jābūt 0.** Spāņu tekstu NEKAD nemaini, lai apietu skriptu. Ja E ir par pareizu tekstu — atstāj un paskaidro PR.
- **`W`** — izskati katru; kļūdas izlabo, pareizos atstāj un PR uzskaiti grupās. „spāņu (ne portugāļu) vārds”, „nevēlami vārdi”, „estar + gerúndio”, „vietniekvārds …”, „trūkst saplūšanas”, „kails spāņu” — gandrīz vienmēr labo; „Hunspell nepazīst” — drukas kļūda vai trūkstoša diakritika, retāk īpašvārds.
- Ja vārdnīcas nevar lejupielādēt, palaid bez tām un norādi to PR.

## PR
Commit **tikai** savas daļas `courses/es/cards/pt/k-NN.json` (nekādu skriptu, vārdnīcu vai citu failu). PR uz `spanu-valoda`: **`UZDEVUMS387-<daļa>: ES kartītes PT k-NN…k-MM`**. Aprakstā:
- kartīšu skaits; `check_cards_lang.py` kopsavilkuma rinda (E / W); palikušie W grupās;
- otrās lasīšanas labojumu skaits, biežākie veidi un **15 raksturīgākie labojumi** (`id: vecais → jaunais`);
- pielāgotās „latviešu/vācu/angļu” piezīmes (id + kas mainīts);
- `comparison[].word` LV daļas tulkojums (ja daļā ir a1:701, b2:1650, b2:1962, b2:2837); `"none": true` gadījumi (id);
- šaubas par tulkojumu vai LV oriģinālu (id + īsi).
