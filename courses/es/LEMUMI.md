# Spāņu atbilsmes — Claude lēmumi un avoti

Lietotājs spāņu valodu nezina (2026-12-07) → spāņu jautājumus izlemj Claude pēc avotiem: RAE DLE/DPD/NGLE, Fundéu, PONS „Das große Schulwörterbuch Spanisch” (tikai salīdzināšanai, dati netiek kopēti), Wiktionary.

## 2026-12-07 — pēc salīdzinājuma ar PONS (es-01…06)
- Dzimte: 1 145 sakrīt, 42 „nesakrīt” — visas pārbaudītas, kļūdu nav (PONS „-o, -a” pāri = m/f; capital m (nauda), mañana f (rīts), frente m (militārā fronte), asma f (DLE „asma f.”, ar el), internet/casete abu dzimšu (DLE „amb.”), policía mf (persona)).
- Labots (Codex bija novirzījies no PONS un LV nozīmes):
  - a2:934 Menü (ēdienkarte): carta → **menú** (PONS; carta jau = Brief).
  - a2:735 Jogging: carrera suave → **footing** (PONS, Spānijas lietojums).
  - a2:813 Kleingeld: monedas sueltas → **calderilla** (PONS, DLE).
  - a2:1116 Quark (LV biezpiens): queso quark → **requesón** (PONS ≈ requesón; LV nozīme).
  - b1:417 Beutel: bolsita → **bolsa** (PONS; pamazināmā forma nav pamatota).
- es-04/05/06: noņemta Codex atzīme „@E” 9 daudzskaitļos; Feierabend → los fines de la jornada laboral, R3-EXPR.

## 2026-12-07 — es-07…12 (PR #1340)
- check_es 0 kļūdu; PONS: dzimte 1 235 sakrīt, 30 „nesakrīt” — visas pamatotas (-o/-a pāri; lila f (augs, DLE), col f, el personal (darbinieki), lente f, intérprete/agente/jinete mf).
- R3-EXPR 538 — Codex tā atzīmē saliktos vārdus, kam spāņu atbilsme ir vārdkopa (plato de carne, filtro de aire) — pareizi, tikai atzīme.
- Labots: b1:2341 Rückfahrkarte R3-SKIP → **billete de ida y vuelta** (parasts nosaukums; RULES > 4 vārdi precizēts); b1:1910 Morgenrot arrebol matutino → **aurora** (PONS, DLE).
- Regresijas pret PONS (80, bez R2) izskatītas — pārējās pieņemamas (filete ruso = Bulette, matrona, jáquer — Fundéu/DLE pielāgojums); iespējamās sakritības (Panzerschrank armario blindado, Gegenteil opuesto) — kopējā dublikātu solī.

## 2026-12-07 — es-13…17 (PR #1341)
- check_es 0 kļūdu, BET salīdzinājums ar PONS + galotņu pārbaude atrada **kļūdas, ko Codex neredzēja**: mainot uz sinonīmu, atstāts iepriekšējā vārda artikuls/dzimte/daudzskaitlis. Izlabots (DLE dzimte):
  - Einkommen la renta (bija el, los rentas); Gestrüpp la maleza; Tempo la velocidad; Aufklärung el esclarecimiento; Dünkel el engreimiento; Umbruch la transformación política; Kostenanschlag la estimación de costes; Abenteuerlust el afán de aventura; Äußerung el enunciado • la expresión; Bügel el asa (f) • la percha; Schwachsinn el disparate.
  - c1:421 Machtergreifung bija „socio comercial” (no blakus rindas Handelspartner) → **toma del poder**, R2-DUP ar Machtübernahme.
- Pareizi (nelabot): la testigo (Zeugin), la miembro (DPD: miembro — kopdzimtes), Strandkorb R3-SKIP (nav spāņu nosaukuma).
- check_es papildināts: brīdinājums, ja dzimte neatbilst galotnei; RULES: pēc sinonīma maiņas artikulu/dzimti/daudzskaitli noteikt no jauna.

## 2026-12-07 — es-18…22 (PR #1342) un dublikāti starp partijām (UZDEVUMS357, PR #1343)
- es-18…22: kļūdu nav; PONS dzimte — pamatoti (aterrizaje m, linde/chinche amb.); wiski (DLE).
- Dublikāti: 1 165 grupas → 369 precīzāki sinonīmi (R2-SYN; neviens nav jau izmantots, dzimte pārbaudīta ar PONS + galotnēm — kļūdu nav), 1 096 R2-DUP (izlaižami; paliek zemākais līmenis). Spāņu kurss: **8 895 vārdi** (9 995 − 4 R3-SKIP − 1 096 R2-DUP).
- Garās vārdkopas saīsinātas (DLE/parasts lietojums): Abiturient → el/la bachiller; föhnen → secarse el pelo; winken → saludar con la mano; Erdsatellit → satélite artificial; Organempfänger → receptor de órganos; Viehbestand → cabaña ganadera (DLE cabaña 4); Wasserwerfer → cañón de agua; nachsitzen → quedarse castigado; Kabelanschluss → conexión por cable; Fuhrunternehmen → empresa de transportes; Bundesdeutsche → R3-SKIP. Paliek (oficiāli/parasti nosaukumi): impuesto sobre el valor añadido, billete de ida y vuelta, indemnización por daños y perjuicios, impresora de inyección de tinta u.c.

## 2026-12-07 — skaidrojošo kartīšu atlase (Claude, pēc RULES 5. punkta kritērijiem)
- 244 kandidāti → **156 atlasīti** (GENDER 57, FORM 38, PAIR 20, ACCENT 19, USAGE 13, FALSE 9) (`work/kartites-atlase.tsv`). Paliek: visi PAIR, FALSE, ACCENT (vienam vārdam viena kartīte — atkārtojumus kā weshalb/weswegen → por qué atstāj pie warum); GENDER — tikai īstie slazdi (el + f: agua, águila, hambre, alma, arma, hada …; -a vīr. dz.: problema, día, mapa, idioma …; -o siev. dz.: mano, foto, radio; nozīme mainās ar dzimti: capital, orden, frente, coma, cometa, editorial, papa); FORM — konstrukcijas (gustar, doler, ocurrirse, acordarse de, dejar de, ojalá, sino, tanto… como, sin + inf.), apokope (ningún, algún, cualquier), neregulāri daudzskaitļi (joven, examen, carácter, imagen, lápiz, pez, jersey, álbum, origen), viens nemainīgā daudzskaitļa paraugs (paraguas, abrelatas, dosis, lunes); USAGE — almuerzo, listo, la tarde, mujer, el extranjero, Estado, turismo (Pkw), tratar de usted, hurto/robo, la pareja.
- Izmesti: salikteņi, kur slazds ir jau citā kartītē (agua mineral, ala del sombrero, sistema operativo …), dublikāti starp sinonīmiem (schmerzen/wehtun, Regenschirm/Schirm), nebūtiskas piezīmes (Gewebe, Tagegeld, verstauchen …).
- **Paplašināts (lietotājs 2026-12-07):** kartītes arī visiem spāņu kursa vārdiem, kuriem vācu kursā ir skaidrojošā kartīte (696, `source`=DE) + 156 spāņu slazdi (`source`=ES; 32 pārklājas) = **820 kartītes** (A1 164, A2 228, B1 307, B2 98, C1 21, C2 2). Vēlāk iespējams papildināt pēc kategorijām (neregulārie darb. v., darb. v. ar noteiktu prievārdu, īpašības vārdi ar ser/estar nozīmes maiņu).

## 2026-12-08 — kartīšu kategorijas (lietotāja lēmums: iekļaut)
- Neregulārie darb. v. A1–B1 (viena vārda): 232 (verbecc šabloni; ortogrāfiskās izmaiņas neskaitās).
- UZDEVUMS358 (PR #1344): 393 vārdi ar kategoriju — PREP 198, REFL 120, SERESTAR 64, SUBJ 57, PORPARA 30. Claude pārbaude: kodi, secība, piezīmes — kļūdu nav; galvenie (depender de, enamorarse de, preocuparse por, listo, aburrido, aunque, antes de que, alegrarse) atzīmēti; pensar/soñar/empezar/acordarse u.c. ir neregulāro sarakstā, ojalá/confiar (b1:2903) jau 820 sarakstā; pievienots confiar en (b1:3083) PREP.
- **Kopā 1 305 kartītes** (A1 209, A2 337, B1 521, B2 215, C1 21, C2 2); `source`: DE (vācu kursā ir kartīte), ES (spāņu slazds), IRREG, KAT.

## 2026-12-08 — 2. posms: darbības vārdu tabulas un teikumi
- **Saraksts (lietotāja lēmums: neregulārie A1–B1):** 252 verbecc „neregulārie” → 210. Izņemti kā regulāri: verbecc šabloni tikai ar īp. v. formu kā divdabi (expresar/expreso, fijar, insertar, salvar, sepultar, marchitarse, comprender, suspender, confundir, difundir, comprimir, suprimir, consumir, dividir, prender — DLE/DPD: divdabis ir -ado/-ido); tikai ortogrāfiskas izmaiņas (convencer → convenzo, granizar, relampaguear; kā me:cer); defektīvie (abolir, concernir, acontecer, suceder), arreglárselas (frāze), pasar. Atgriezeniskie pāri — viena tabula (zemākais līmenis; vienādā — biežākā forma: sentarse, despedirse, avergonzarse, divertirse u. c.). Pievienoti paraugi hablar, comer, vivir un haber (palīgdarb. v., kursā nav kā vārds).
- **Divdabji (labojumi.tsv):** atendido, concluido, despertado, elegido, teñido, corregido, excluido, extendido, incluido, sustituido, torcido, poseído, soltado (īsās formas atento, electo, suelto … ir īp. v.); imprimir → „impreso / imprimido” (DPD: abi derīgi).
- **prever:** prevés, prevé, prevéis, prevén, preví, previó (DPD; verbecc deva preve/previ). **roer:** pirmā DLE forma (roo; roa, roas …). **nevar:** verbecc nespēj — formas ar roku (DLE, kā acertar), tikai 3. pers.
- **Ortografía 2010:** vienzilbes bez tildes (rio, riais, rieron; hui, huis, flui; guio, fie); tilde diacrítica paliek (dé, sé).
- **Pārbaude:** Hunspell es_ES — visas formas (izņēmumi pareizi pēc DLE: olamos, oláis); Fred Jehle datubāze — 138 darb. v., atšķirības tikai Jehle kļūdas/nepilnības (tropezéis → pareizi tropecéis; doler tikai 3. pers.); 72 pārējie — salīdzināti ar bāzes darb. v. (contener ← tener u. c.) un pārskatīti ar roku.
- **Kartīšu atlase:** comprender (b1:297) izņemts no IRREG — regulārs. Kartītes: **1 304**.
- **Teikumi:** `sentences/sentences-es.tsv` (idx, es, de) — 796; ES = data/es/sentences.js (jau pārbaudīts), DE = vācu oriģināls; 31 teikumam divi varianti ar ` • ` (vācu teikums divdomīgs: heute Nacht → esta noche • anoche, Es dämmert → … • Amanece) — paliek abi. Pārējo valodu teksts — data/<l>/sentences.js tajā pašā indeksā.

## 2026-12-08 — 3. posms (kartīšu teksti)
- agradecer: Spānijā tranzitīvs (Te agradezco la ayuda); „agradecer por” — Latīņamerikā (RAE DPD „agradecer” 2). Kartītē a1:127.
- Ortografía 2010: solo un este/ese/aquel bez akcenta zīmes arī kā apstākļa vārds / vietniekvārds (kartītes a1:139, a1:165).
- Diennakts daļa Spānijā: por la tarde (en la tarde — Latīņamerikā) (a1:20).
- álbum → álbumes (RAE DPD) (a1:25).
- Lietotāja lēmumi pēc 1. partijas: a1:60 aufs kartīte IZŅEMTA (kartītes 1 303); a1:94 la petición — paliek; a1:129 lo LV glosa „(neitrālais artikuls); viņu, to” (4. posmā glosām); a1:18, a1:165, a1:167 — kā uzrakstīts.
- Tāpat kā aufs, izņemtas a1:293 im un a1:296 ins (vācu saplūdušie prievārdi; spāniski skaidro a1:295 en • a). Kartītes: 1 301.
- reír: indefinido rio bez akcenta zīmes (Ortografía 2010, vienzilbe); sonrió ar zīmi (a1:322, a1:323).
- a1:243 enseguida: spāņu kursā LV glosa tikai „tūlīt” (lietotājs piekrīt; 4. posmā).
- a1:672 zum izņemts (kā aufs/im/ins). Kartītes: 1 300.
- 2026-12-09: siev. dz. vārdiem ar uzsvērtu a- vienskaitlī artikuls el (RAE DPD „el” 2.1): labots work/out — b1:1144 Griff „el • el” (mango • asa; bija „el • la”), b1:904 Fläche „la • el” (superficie • área), b2:90 Arie „el” (aria); darbs/k-16 b1:1144 es = „el mango • el asa”. Skripts pārbaudīja visus work/out: citu šādu kļūdu nav.

## 2026-12-09 — 4. posms (izejas valodas; sāk ar LV)
- **Vācu saplūdušie prievārdi spāņu vārdu sarakstā** (tāpat kā kartītēs): a1:60 aufs, a1:296 ins, a1:293 im, b2:2115 zur → `R3-SKIP` (spāniski tās nav atsevišķas vārdformas; nozīmi sedz a1:295 en • a, a1:426 a, sobre, dentro de). a1:672 zum → **al** (a + el — īsta spāņu saplūdusī forma, tāpat kā a1:634 vom → del). Spāņu kurss: **8 891 vārds** (bija 8 895).
- Glosas katrā izejas valodā: `lang/<l>/vardi.tsv` = vācu kursa glosa (`work/glosses.tsv`, `tools/dump_glosses.js`) + `lang/<l>/labojumi.tsv` (`tools/build_lang.py <l>`). Labo, ja: (1) vācu glosā ir nozīme, ko spāņu vārds nesedz (`note` „… bleibt offen”) — izņem; (2) izlaistais R2-DUP dublikāts nesa citu nozīmi, ko spāņu vārds sedz (salida — izbrauktuve, cuello — apkakle) — pievieno; (3) R1 — glosu saskaņo ar abiem spāņu vārdiem; (4) LV glosā vācu vārdi (b1:3636 „Sie”, c1:489 „sich ü.”).
- esperar: gaidīt • cerēt (DLE „esperar” 1., 2.); chimenea: kamīns • skurstenis (DLE 1., 3.); abeto = baltegle (Abies; egle = pícea).
- **LV glosu 2. kārta (2026-12-09):** visas 2 863 R3-EXPR un R2-SYN glosas, kas nāca no vācu kursa, pārbaudītas pa vienai pret spāņu vārda nozīmi (DLE, Larousse ES; šaubu gadījumos meklēts DLE šķirklis). 521 labojums (`lang/lv/labojumi.tsv`, iemesls „… (4. posms, 2. kārta)”): 321 precizēts pēc spāņu vārda (clausurar — slēgt • noslēgt pasākumu, inaugurar — atklāt, dejar de — pārstāt, abonar — samaksāt), 47 pievienotas spāņu vārda nozīmes (querer — arī mīlēt; precioso — arī skaists; presentarse — arī stādīties priekšā; montar — arī jāt; atracar — arī piestāt; brindar — arī pacelt tostu; cacarear — kladzināt • dziedāt gailim, DLE 1.), 153 LV teksta labojumi (garu aprakstu vietā termins, saīsinājumi „sp.”, „jur.”, kvadrātiekavas, b1:87 vācu „einen Besuch abstatten” LV glosā).
- Neitrāli spāņu vārdi — neitrāla LV glosa: persona con discapacidad física — „cilvēks ar fizisku invaliditāti” (nevis „kroplis”); con discapacidad intelectual — „ar intelektuālās attīstības traucējumiem”; el hombre (a2:790) — „vīrietis • cilvēks” (nevis „puisis”).
- puente colgante — „iekārtais tilts” (vanšu tilts = puente atirantado, izņemts).
- **Darbības vārdu formas LV (2026-12-09):** `lang/lv/verbi.tsv` → `tools/build_verbs_lang.py lv` → `lang/lv/verbi.json` (kā data/verbs.js: {infinitivo, presente, indefinido, imperfecto, futuro, subjuntivo, participio} × {es, lv}). LV nenoteiksme — konkrētā spāņu darbības vārda nozīme (nevis vācu vārda glosa: saber — zināt • prast, nevis „varēt”; poder — varēt • drīkstēt; encontrar — atrast • satikt; parecer — šķist; salir — iziet • izbraukt; concluir — pabeigt • secināt). **Indefinido ↔ imperfecto:** indefinido = pabeigta darbība → LV forma ar priedēkli, kur tāda ir dabiska (escribió — uzrakstīja, comió — apēda, supo — uzzināja, conoció — iepazinās, vio — ieraudzīja); imperfecto — bez priedēkļa (escribía — rakstīja); ja pāra nav, abas vienādas (estuvo/estaba — bija). Subjuntivo „que él …” → „lai viņš …” (vēlējuma izteiksme). Participio: pārejošiem — ciešamās kārtas divdabis (atvērts), nepārejošiem un atgriezeniskajiem — -is (nācis, miris, apsēdies). tener → „man ir · viņam ir”; doler → „viņam sāp”; costar, sonar, fluir, hervir, rodar, resonar — 3. pers. „tas”.
- **Lietotājs 2026-12-09: „Piekrītu taviem lēmumiem”** — apstiprināti: LV glosu labojumi (1. kārta 559, 2. kārta 521), darbības vārdu LV formas (indefinido ar priedēkli / imperfecto bez; subjuntivo „lai …”) un 26.–27. kartīšu partija. LV 4. posms pabeigts.

## 2026-12-17 — nodarbību PARAUGS: 1. nodarbība un lapa „Artikuli un dzimte” (LV melnraksts, gaida lietotāja „Jā”)
- vosotros Spānijā neoficiāli, ustedes oficiāli; Amerikā ustedes ir vienīgā daudzskaitļa forma; usted/ustedes + 3. persona (DPD „usted”, „vosotros”). Rietumandalūzijā un Kanāriju salās arī ustedes — tāpēc tekstā „parasti”.
- el/un pirms sieviešu dzimtes vārda ar uzsvērtu a-/ha-, ja artikuls ir tieši priekšā; una nav kļūda, bet reta (DPD „el”, „uno”).
- al, del; neraksta kopā ar El, kas ir nosaukuma daļa (DPD „al”). Valstu nosaukumi mūsdienās parasti bez artikula (DPD „el”); mēneši bez artikula (Universidad de Piura, Castellano Actual: „Los días y los meses”).
- Daudzskaitlis: -s, -es, z → c, lunes nemainās (DPD „plural”, „días de la semana”).
- Profesija bez artikula: „Su padre es médico” (DPD „ser”). Dzimte cilvēkiem: profesor/profesora, médico/médica, el/la estudiante (DPD „género”).
- Galotnes -aje, -or (parasti vīr.), -ción, -sión, -dad, -tad (siev.): mācību gramatikas (Yepes, LibreTexts; HUB Scuola). RAE (GTG „género”) uzsver, ka galotne dzimti nenosaka droši — tāpēc lapā rakstīts „Bieži”.
- Izruna: c/z Amerikā = s (DPD „seseo”); ll = y (DPD „yeísmo”); México [méjiko] (DPD „México”).
- la radio: raidījumi visur siev. dz.; aparāts Meksikā parasti el radio (DPD „radio”). Kursā a2:1180 „radio” nav sadalīts, tāpēc lapā šo vārdu nelieto; Meksikas slānis nav mainīts.
- Pārbaude: `python3 courses/es/tools/check_lessons.py`. Teksti: `lessons/lv/`, Meksikas atšķirības pēc rindas id: `variants/mx/lessons/lv/` (null = rindu Meksikā nerāda).
- LV tekstā spāņu vārdi ir starp zvaigznītēm (`*un*`), lai tos nesajauktu ar latviešu vārdiem; lietotnē — treknrakstā.

## 2026-12-22 — lekcijas pēc vācu kursa (3.–7. lekcija, LV melnraksts)
- Lietotājs: saturs tāds pats kā vācu kursā; cilvēku vārdi spāņu; novecojušie vārdi aizstāti VIENĀDI visās 21 lekcijā (tabula lessons/TEMAS.md).
- coger Meksikā: nozīme „realizar el coito” ir meksikānisms (Revista de la Universidad de México, 2009, „Gramática del deseo”) → MX slānī tomar/agarrar (jau vardi.tsv a1:435).
- hay: verbs nemainās daudzskaitlī (DPD „haber”); pēc hay parasti nenoteikts grupas vārds (NGLE 2010, citēts Gragoatá 2022) → tekstā „parasti”.
- Pavēle: vosotros -d (cantad); usted/ustedes -e/-a (+n); Amerikā daudzskaitlī ustedes (DPD „vosotros”, „usted”). estar: imperatīvs estate (ar pronomenu), estad, esté.
- la navaja (saliekamais nazis) nav kursa sarakstā; lietots 6. lekcijā („Er macht das Messer auf”).

## 2026-12-22 — 8.–14. lekcija (LV melnraksts)
- 8.: vācu e → i/ie → spāņu decir (e → i, digo), -ir galotnes (escribir), atgriezeniskie (levantarse); vācu akuzatīva vingrinājums → a pirms cilvēkiem (al, a la) un bez a pirms lietām (personas a: RAE NGLE). Kartīte „Vai tu atvēri logu?”: Spānijā he abierto, Meksikā abrí (perfecto/pretérito atšķirība, jau MX slānī L teikumiem).
- 9.: dieser/jener → este/aquel (ese pieminēts); pēc todos lieto artikulu; cerrar e → ie.
- 10.: sein → ser (kas) / estar (kā jūtas); vecums ar tener; vācu „sei gesund!” → frāze „¡que estés sano!”.
- 11.: haben → tener; kein → no … ningún / ni (spāņu dubultnoliegums); denn → porque (vārdu kārtība nemainās); saliktie lietvārdi → lietvārds + de/para + lietvārds, dzimti nosaka pirmais.
- 12.: salīdzināmās pakāpes más … que, tan … como, el más; vecums mayor/menor; neregulārās mejor/peor/mayor/menor.
- 13.: jeder → cada (nemainās); ķermeņa daļas ar artikulu (me corto las uñas); vācu Umlaut tagadnē → e → ie / o → ue.
- 14.: müssen → tener que, wollen/mögen → querer, munden → gustar (me, te, le, nos, os, les).

## 2026-12-22 — 15.–21. lekcija (LV melnraksts)
- 15.: sollen → deber (pienākums), müssen → tener que (14.); dürfen → poder (spāņu poder = varēt un drīkstēt); gern → me gusta + pamatforma; reif/unreif → estar maduro / estar verde (stāvoklis ar estar).
- 16.: vācu datīvs → a + lietvārds (a + el = al) un nepilnā papildinātāja vietniekvārds le/les, ko parasti liek arī tad, ja cilvēks nosaukts (RAE NGLE „duplicación de complementos”); par cilvēkiem gan ko?, gan kam? ar a.
- 17.: mit → con; mit wem / womit → ¿con quién? / ¿con qué?; con + yo/tú → conmigo/contigo; wieder → volver a + pamatforma (o → ue).
- 18.: wohin/wo → ¿adónde? (a) / ¿dónde? (en); poner/meter/echar + en (jautā ¿dónde?); el agua — sieviešu dzimte ar el (RAE DPD „el”).
- 19.: vor/hinter/unter/über/neben/zwischen → delante de, detrás de, debajo de, encima de, al lado de, entre; prievārds kurp? un kur? jautājumā tas pats, kustību rāda darbības vārds; de + el = del. Meksikā entrar a, Spānijā entrar en (RAE DPD „entrar”).
- 20.: Spānijā stāvs la planta, dzīvoklis el piso; Meksikā stāvs el piso, dzīvoklis el departamento; tejado/techo, desván/ático. Materiāls ar de bez artikula; kārtas skaitļi primer/tercer pirms vīr. dz. lietvārda.
- 21.: aus/von → de (kustību rāda salir/sacar/bajar/quitar de); von dem Freund → de casa del amigo; el hacha / un hacha.

## 2026-12-22 — 5 gramatikas lapas (LV melnraksts)
- Vietniekvārdi: vācu Nominativ/Akkusativ/Dativ → spāņu kas? (yo, tú …), ko? (me, te, lo, la, nos, os, los, las), kam? (me, te, le, nos, os, les), pēc prievārda (mí, ti; conmigo, contigo). Pamatā lo/la vīr./siev. dzimtei (RAE DPD „leísmo” — le vīriešu personai Spānijā pieļaujams, bet kursā nelieto). Meksikā bez vosotros/os: ustedes, los/las, les.
- Izruna: vācu garie/īsie patskaņi → spāņu 5 patskaņi (vienmēr īsi), uzsvara likumi un uzsvara zīme (RAE Ortografía 2010), divskaņi un hiāts (día, río, país).
- Līdzskaņi: h, j/ge/gi, gue/gui/güe, c/z (Spānijā distinción, Meksikā seseo), qu, ll/y (yeísmo), ñ, r/rr, b/v, ch, d, x (México → h).
- Darbības vārdu pamati: 1. un 2. lekcijas darbības vārdi visās formās (kā vācu lapā) + -ar/-er/-ir galotnes.
- Teikuma uzbūve: ¿ ? ¡ !, jautājums bez vārdu kārtības maiņas vai ar darbības vārdu priekšā, vietniekvārda izlaišana, jautājamie vārdi ar uzsvara zīmi, no pirms darbības vārda; 2. lekcijas teikumi.
