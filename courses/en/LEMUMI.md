# Angļu atbilsmes — Claude lēmumi un avoti
Angļu jautājumus izlemj Claude pēc avotiem (secība RULES-en.md 2. punktā).

## 2026-12-23 — A1 (781 vārds → kursā 751)
- 25 DUP, 5 R3-SKIP (aufs, im, ins, vom, zum). ASV slānis: 45 vārdi, katram avots.
- PONS salīdzinājums: 742 sakrīt; 20 PONS formulē citādi un 45 nav šķirkļa — izlemti pa vienam. Neatkarīga otrā pārbaude: visas 781 rinda izlasīta.
- Pēc PONS mainīts: geradeaus straight ahead (der GB un ASV); ankreuzen mark with a cross; Praktikum work placement / ASV internship; achten respect • pay attention to; lustig cheerful • fun; abfliegen depart; blond blond (abiem).
- Pēc otrās pārbaudes: telefonieren make a phone call; fett fatty (ēdiens); alle all • everyone; Freundin friend • girlfriend; Ausflug trip; gleich straight away / ASV right away; Durchsage un Kraftwagen → DUP.
- mögen A1 = want (LV glosa „vēlēties, gribēt”); gefallen = like. wollen (b2:2114) tāpēc būs DUP.
- LV glosa nosaka: Butterbrot sviestmaize → sandwich (PONS: slice of buttered bread).
- 4. posmam (LV glosu precizēšana): du „tu • jūs”, wissen „zināt • pazīt”, nach tikai „pēc”, baden tikai „mazgāties vannā”.
- Neizlemts, avots nav atrasts: midday → ASV noon; felt-tip pen → ASV marker (PONS marker = Filzstift bez reģiona). Paliek kopīgais vārds.

## 2026-12-23 — A2–C2 (9 214 vārdi) un dublikāti
- Kursā: **8 867 vārdi** (A1 750, A2 1 631, B1 3 321, B2 2 479, C1 495, C2 190). Izlaisti 1 119 DUP (paliek zemākais līmenis) un 9 R3-SKIP. Spāņu kursā salīdzinājumam 8 891.
- ASV slānis: 554 vārdi; drošība A — avots norāda reģionu, B — avots apstiprina tikai to, ka pamatvārds ir britu.
- Pārbaude: katrai rindai blakus PONS teksts jau lemjot; pēc tam `compare_pons.py` nesakritības izskatītas pa partijām; reģioni ar `region.py`; dublikāti 916 grupas; visas atlikušās A2–C2 rindas (8 117) otrreiz izlasītas ar svaigu aci.
- Vārdkopas: no 2 369 PONS nebija 560; 414 atrastas Vikivārdnīcā (šķirklis vai citāti no grāmatām un preses); 146 pārbaudītas atsevišķi (`work/vardkopas-avoti.tsv`). **Neapstiprinātas palika 10:** b1:1181 outdoor shoe, b1:1481 publicly insured patient, b1:1562 student record book, b1:2073 unpeeled boiled potato, b2:1054 harbour basin, b2:1066 snow crust, c1:25 flying weather, c1:275 transit ban, c1:373 border violation, c1:408 disabled war veteran.
- 83 no šīm 146 ir parastas caurspīdīgas vārdkopas, tās tīmeklī nav meklētas.
- Kur LV glosa neatbilst vācu vārdam, angļu vārds parasti seko LV; izņēmumi un saraksts lietotājam: projektā claude/lv-glosas-saubigas.md.
- Iespējamas ASV atšķirības bez avota (nav ieliktas): make-up → makeup, compasses → compass, registry office, walking stick → cane, pay in → deposit, graze → scrape.
- PONS vārdi ar zvaigznīti (verstärken*) sākumā netika atrasti; rīki izlaboti 18:35.

## 2026-12-23 — 2. posms: darbības vārdi un teikumi
- **Darbības vārdi: 193** (`verbs/avots.txt` → `tools/gen_verbs.py`): visi biežākie neregulārie kursa vārdi, can/must/should un 45 regulārie A1–A2 paraugi. Sešas formas pēc lietotāja „Ja sac”: present, continuous, past, perfect, future, participle; pilna tabula ar 5 personām.
- Stāvokļa vārdiem (know, want, like, believe, need, cost …) ilgstošās formas nav: `stative`. rain, snow tikai ar it.
- GB: „learnt / learned”, burnt, dreamt, smelt, spelt, spoilt (abas formas, pirmā biežākā GB); ASV viena forma. ASV atšķiras 18: got → gotten, fitted → fit, dived → dove, travelled → traveled, practise → practice u. c.
- Pārbaude `tools/check_verbs.py`: visas formas ir Vikivārdnīcā; Hunspell nepazīst tikai kneeled un snuck (Vikivārdnīcā ir); PONS neregulārās formas — pretrunu nav (83 šķirkļi ar formām).
- anhaben (b1:3377) „have on” → **wear**: kursā nebija neviena cita wear.
- **Teikumi: 796** (`sentences/sentences-en.tsv`), 28 laboti (`sentences/labojumi.tsv`). **ASV: 103** (`variants/us/teikumi.tsv`), drošība B 12 rindām (ASV izvēle pēc lietojuma, avots tikai daļējs).
- ASV varianti bez avota NAV ielikti: What time is it? (336), No entry → Do not enter (364, 472), Right turn → Right face (355), Pardon? (214), filled rolls (183), sports hall → gym (488), to the doctor's → to the doctor (694, 699), ring/speak to → talk to (439), cheese roll (523), if worse comes to worst (134).
- outdoor shoe (b1:1181): apstiprinājis lietotājs 2026-12-23.

## Lekciju izruna un gramatika — pārbaude avotos (2026-12-23, lietotājs 21:49)
- Izruna: visi pieraksti iekavās salīdzināti ar Britfone, CMUdict un ipa-dict (GB un USA atsevišķi), rīks `lessons/tools/check_pron.py`; labots belong ASV (biLŌNG); obey, gazebo — Oxford.
- Gramatikas un izrunas skaidrojumi: 451, saite pie katra `work/parbaude/lekcijas-avoti-2026-12-23.tsv`.

## 2026-12-26 — nozīmju pārbaude (lietotājs 09:10 „Ja.”)
- hinterziehen b2:1124: embezzle (DUP) → **evade tax**. Kursā tagad 8 868 vārdi (B2 2 480), DUP 1 118.
- **4. posmam (LV un citas glosas):** vācu kursā LV glosas mainītas pēc vācu vārda, bet angļu vārds šeit māca citu formu, tāpēc angļu kursā jābūt: b2:35 turn down = „noraidīt” (NE „tikt noraidītam”; ir arī kartīte), b1:2525 be to blame = „būt vainīgam” (NE „vaina”), b1:455 bladder • blister = „urīnpūslis • tulzna (ar šķidrumu)”, b1:2558 callus = „tulzna (sacietējusi āda)”.

## 2026-12-28 — 4. posms: vārdi, teikumi, darbības vārdi 32 izejas valodās (`lang/`)
- Lietotājs 28.12. 15:17: „Ja. Driksti nemt paligus cik vien nepieciesams.” Pamats: vācu kursa glosas (zars `papildinajums-vardi`), katra salīdzināta ar ANGĻU vārda nozīmi. Raksta viens, visas rindas pārlasa cits; katrā valodā 16 tīšas kļūdas (LV 20), visas atrastas.
- Angļu ieraksti laboti: b1:1490 the other side, b1:1562 lecture notebook, b2:293 the scene of the fire, b2:734 the executive, c1:191 landscape • scenery, c1:404 security deposit • bail, b2:1316 the military, c1:334 the witching hour, c1:401 the judiciary.
- Teikumos „tu”/„Jūs” izvēle paliek kā vācu kursā. DA un CS glosas sākas ar lielo burtu, kā vācu kursā.
- Glosā ne vairāk kā 3 varianti; slāvu valodās 4 daļas (veidu pāris = viens variants).
- Darbības vārdi: kur valodā nav saliktās pagātnes, perfect = past (slāvu val., PT). IT past = passato remoto, FR = passé simple, RO = perfectul simplu (kā vācu kursā). Vēlējuma formas nākotnes ailē nav ņemtas.
- ES: artikuli glosās noņemti (348 rindas, vienādi ar pārējām); kur bez artikula vārds ir divnozīmīgs, precizējums iekavās.
- IT, FR: taisnais apostrofs, kā esošajos teikumos.
- Bibliotēka: `tools/lang_bib.py` ieliek visus vārdus un labojumus `Biblioteka/<L>/`.
