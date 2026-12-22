from h import *
subj=['Yo','Tú','Él','Ella','El niño','Nosotros','Vosotros','Ellos']
de=['debo','debes','debe','debe','debe','debemos','debéis','deben']
po=['puedo','puedes','puede','puede','puede','podemos','podéis','pueden']
lv1=['Man nevajag ņemt nazi, jo es nedrīkstu mizot ābolu.','Tev nevajag ņemt nazi, jo tu nedrīksti mizot ābolu.','Viņam nevajag ņemt nazi, jo viņš nedrīkst mizot ābolu.','Viņai nevajag ņemt nazi, jo viņa nedrīkst mizot ābolu.','Bērnam nevajag ņemt nazi, jo tas nedrīkst mizot ābolu.','Mums nevajag ņemt nazi, jo mēs nedrīkstam mizot ābolu.','Jums nevajag ņemt nazi, jo jūs nedrīkstat mizot ābolu.','Viņiem nevajag ņemt nazi, jo viņi nedrīkst mizot ābolu.']
D=[R(f'd.{n+1}',f'{s} no {d} coger el cuchillo porque no {p} pelar la manzana.',l) for n,(s,d,p,l) in enumerate(zip(subj,de,po,lv1))]
D+=[R('d.9','Federico, ¿ves las manzanas allí?','Federiko, vai tu redzi tur ābolus?'),
 R('d.10','¿Puedo coger un cuchillo?','Vai es drīkstu paņemt nazi?'),
 R('d.11','Sí, ¡coge un cuchillo!','Jā, ņem nazi!'),
 R('d.12','¿Qué hace el niño?','Ko dara zēns?'),
 R('d.13','Coge un cuchillo.','Viņš ņem nazi.'),
 R('d.14','¿Puede Luis pelar una manzana?','Vai Luiss drīkst nomizot ābolu?'),
 R('d.15','Sí, puede pelar una manzana.','Jā, viņš drīkst nomizot ābolu.'),
 R('d.16','¿Pueden Carmen y Roberto también pelar una manzana y partirla por la mitad?','Vai Karmena un Roberto arī drīkst nomizot ābolu un pārgriezt to uz pusēm?'),
 R('d.17','Sí, pueden pelar la manzana y partirla por la mitad.','Jā, viņi drīkst nomizot ābolu un pārgriezt to uz pusēm.'),
 R('d.18','¿Qué les gusta comer a los niños?','Ko bērni labprāt ēd?'),
 R('d.19','A los niños les gusta comer manzanas, peras, ciruelas y cerezas.','Bērni labprāt ēd ābolus, bumbierus, plūmes un ķiršus.'),
 R('d.20','¡Come la manzana!','Ēd ābolu!'),
 R('d.21','¿Qué hace Lucía?','Ko dara Lūsija?'),
 R('d.22','Come la manzana.','Viņa ēd ābolu.'),
 R('d.23','Señora García, ¡coma usted también una manzana!','Garsijas kundze, ēdiet arī jūs ābolu!'),
 R('d.24','Mamá, ¿podemos comer estas peras?','Mamma, vai mēs drīkstam ēst šos bumbierus?'),
 R('d.25','No, niños, no debéis comer estas peras; no están maduras, están verdes.','Nē, bērni, šos bumbierus jums nevajag ēst; tie nav ienākušies, tie ir neienākušies.')]
P=['yo','tú','él / ella','nosotros','vosotros','ellos / ellas']
pr7=['yo','tú','él','ella','nosotros','vosotros','ellos']
L={'id':'lesson15','title':'Lekcija 15','subtitle':'deber, poder, comer, augļi',
'intro':'Piecpadsmitā lekcija: deber (vajag, pienākums), poder (drīkstēt), comer (ēst) un augļu vārdi.','sections':[
S('teksts','Teksts / Lasīšana',[G(None,D)]),
S('vardini','Vārdiņi',[G(None,[
 R('v.1','deber','vajadzēt, būt pienākumam','deBER'),
 *[R(f'v.{n+2}',f'{p} {f}',l) for n,(p,f,l) in enumerate(zip(pr7,['debo','debes','debe','debe','debemos','debéis','deben'],['man vajag, man jādara','tev vajag, tev jādara','viņam vajag, viņam jādara','viņai vajag, viņai jādara','mums vajag, mums jādara','jums vajag, jums jādara','viņiem / viņām vajag']))],
 R('v.9','poder','drīkstēt (arī: varēt)','poDER'),
 *[R(f'v.{n+10}',f'{p} {f}',l) for n,(p,f,l) in enumerate(zip(pr7,['puedo','puedes','puede','puede','podemos','podéis','pueden'],['es drīkstu','tu drīksti','viņš drīkst','viņa drīkst','mēs drīkstam','jūs drīkstat','viņi / viņas drīkst']))],
 R('v.17','no','ne','no'),
 R('v.18','el cuchillo','nazis','el kuČIjo'),
 R('v.19','la manzana','ābols','la manTHAna'), R('v.20','las manzanas','āboli','las manTHAnas'),
 R('v.21','pelar','mizot','peLAR'),
 R('v.22','partir por la mitad','pārgriezt uz pusēm','parTIR por la miTAD'),
 R('v.23','la pera','bumbieris','la PEra'), R('v.24','las peras','bumbieri','las PEras'),
 R('v.25','la ciruela','plūme','la thiRUEla'), R('v.26','las ciruelas','plūmes','las thiRUElas'),
 R('v.27','la cereza','ķirsis','la theREtha'), R('v.28','las cerezas','ķirši','las theREthas'),
 R('v.29','me gusta comer','es labprāt ēdu','me GUSta koMER'),
 R('v.30','maduro, madura','ienācies, nogatavojies','maDUro, maDUra'),
 R('v.31','verde','neienācies, nenogatavojies (arī: zaļš)','BERde'),
 R('v.32','coger','ņemt','koHER'),
 R('v.33','yo cojo','es ņemu','jo KOho'), R('v.34','tú coges','tu ņem','tu KOhes'), R('v.35','él coge','viņš ņem','el KOhe'),
 R('v.36','comer','ēst','koMER'),
 *[R(f'v.{n+37}',f'{p} {f}',l) for n,(p,f,l) in enumerate(zip(['yo','tú','él','nosotros','vosotros','ellos'],['como','comes','come','comemos','coméis','comen'],['es ēdu','tu ēd','viņš ēd','mēs ēdam','jūs ēdat','viņi / viņas ēd']))]])]),
S('gramatika','Gramatika',[
 G('*deber* — vajadzēt (pienākums)',[
  N('g1.0','*deber* + darbības vārda pamatforma nozīmē „vajag” pienākuma nozīmē: tā ir jādara, jo tā pieklājas vai tā liek kāds cits.')],'g-deber'),
 G('Salīdzinājums',[
  R('g2.1','tener que','vajadzēt aiz nepieciešamības'),
  R('g2.2','deber','vajadzēt pienākuma nozīmē'),
  R('g2.3','Tengo que estudiar.','Man jāmācās, jo tas ir nepieciešams.'),
  R('g2.4','Debo estudiar.','Man jāmācās, jo tas ir mans pienākums.')],'g-salid'),
 G('*deber* formas',[
  N('g3.0','*deber* ir parasts darbības vārds ar galotni -er, tāpat kā *comer*.'),
  *conj('g3',[f'{p} {f}' for p,f in zip(P,['debo','debes','debe','debemos','debéis','deben'])],['man vajag','tev vajag','viņam / viņai vajag','mums vajag','jums vajag','viņiem / viņām vajag'])],'g-deberf'),
 G('*poder* — drīkstēt',[
  N('g4.0','*poder* jau zināms no 10. lekcijas kā „varēt”. Spāniski tas pats vārds nozīmē arī „drīkstēt”: *¿Puedo comer?* — Vai es drīkstu ēst? Uzsvērtajā zilbē o vietā ir ue, bet *nosotros* un *vosotros* formā paliek o.'),
  *conj('g4',[f'{p} {f}' for p,f in zip(P,['puedo','puedes','puede','podemos','podéis','pueden'])],['es drīkstu','tu drīksti','viņš / viņa drīkst','mēs drīkstam','jūs drīkstat','viņi / viņas drīkst'])],'g-poder'),
 G('*comer* — ēst',[
  N('g5.0','*comer* loka šādi.'),
  *conj('g5',[f'{p} {f}' for p,f in zip(P,['como','comes','come','comemos','coméis','comen'])],['es ēdu','tu ēd','viņš / viņa ēd','mēs ēdam','jūs ēdat','viņi / viņas ēd'])],'g-comer'),
 G('Labprāt',[
  N('g6.1','Vārda „labprāt” vietā spāniski saka *me gusta* + darbības vārda pamatforma (kā 14. lekcijā).'),
  R('g6.2','Me gusta comer cerezas.','Es labprāt ēdu ķiršus.'),
  R('g6.3','A los niños les gusta comer peras.','Bērni labprāt ēd bumbierus.')],'g-gusta'),
 G('*partir por la mitad*',[
  N('g7.1','„Pārgriezt uz pusēm” spāniski ir *partir por la mitad*. Ja ābolu nenosauc vēlreiz, pamatformai pievieno *la* (to): *partirla* — pārgriezt to.'),
  R('g7.2','Parto la manzana por la mitad.','Es pārgriežu ābolu uz pusēm.'),
  R('g7.3','Puedo partirla por la mitad.','Es drīkstu to pārgriezt uz pusēm.')],'g-partir'),
 G('Ienācies — *estar maduro*',[
  N('g8.1','Ienācies vai neienācies ir stāvoklis, kas mainās, tāpēc lieto *estar* (kā 10. lekcijā).'),
  R('g8.2','La pera está madura.','Bumbieris ir ienācies.'),
  R('g8.3','Las peras están verdes.','Bumbieri ir neienākušies.')],'g-maduro')]),
S('izruna','Izruna',[G(None,[
 N('i.1','Burti ch skan kā latviešu č: *cuchillo* (kuČIjo).'),
 N('i.2','Burtus ll izrunā kā j: *cuchillo* (kuČIjo).'),
 N('i.3','Burtu c pirms e un i un burtu z Spānijā izrunā kā th: *cereza* (theREtha), *ciruela* (thiRUEla), *manzana* (manTHAna).'),
 N('i.4','Burtu v izrunā kā b: *verde* (BERde).'),
 N('i.5','Burts g pirms e un i skan kā h: *coges* (KOhes).')])]),
S('partulko','Pārtulko',[G(None,[
 T('t.1','Kas ir vesels, kas drīkst strādāt?','¿Quién está sano, quién puede trabajar?'),
 T('t.2','Pedro ir vesels, viņš drīkst strādāt.','Pedro está sano, puede trabajar.'),
 T('t.3','Vai vectēvs drīkst strādāt?','¿Puede trabajar el abuelo?','¿El abuelo puede trabajar?'),
 T('t.4','Nē, vectēvs nedrīkst strādāt, jo viņš ir slims.','No, el abuelo no puede trabajar porque está enfermo.'),
 T('t.5','Mamma, vai es drīkstu ēst plūmes?','Mamá, ¿puedo comer las ciruelas?'),
 T('t.6','Nē, plūmes tev nevajag ēst, tās ir neienākušās.','No, no debes comer las ciruelas, están verdes.'),
 T('t.7','Vai tu ēd ābolu vai bumbieri?','¿Comes una manzana o una pera?'),
 T('t.8','Es ēdu bumbieri.','Como una pera.'),
 T('t.9','Kā garšo bumbieris?','¿Qué tal está la pera?'),
 T('t.10','Bumbieris garšo ļoti labi.','La pera está muy buena.'),
 T('t.11','Kam jāmācās?','¿Quién tiene que estudiar?'),
 T('t.12','Skolniekam jāmācās.','El alumno tiene que estudiar.'),
 T('t.13','Vai viņš grib tikt uz priekšu?','¿Quiere avanzar?'),
 T('t.14','Jā, viņš grib tikt uz priekšu.','Sí, quiere avanzar.'),
 T('t.15','Vai bērns drīkst ņemt nazi?','¿Puede coger el cuchillo el niño?','¿El niño puede coger el cuchillo?'),
 T('t.16','Bērnam nevajag ņemt nazi, jo nazis ir ass.','El niño no debe coger el cuchillo porque el cuchillo está afilado.')])],PT)]}
MX={**{f'd.{n+1}':{'es':f'{s} no {d} tomar el cuchillo porque no {p} pelar la manzana.'} for n,(s,d,p) in enumerate(zip(subj,de,po))},
 'd.7':{'es':'Ustedes no deben tomar el cuchillo porque no pueden pelar la manzana.'},
 'd.10':{'es':'¿Puedo tomar un cuchillo?'},'d.11':{'es':'Sí, ¡toma un cuchillo!'},'d.13':{'es':'Toma un cuchillo.'},
 'd.25':{'es':'No, niños, no deben comer estas peras; no están maduras, están verdes.'},
 'v.7':{'es':'ustedes deben'},'v.15':{'es':'ustedes pueden'},
 'v.32':{'es':'tomar','ipa':'toMAR'},'v.33':{'es':'yo tomo','ipa':'jo TOmo'},'v.34':{'es':'tú tomas','ipa':'tu TOmas'},'v.35':{'es':'él toma','ipa':'el TOma'},
 'v.41':{'es':'ustedes comen'},
 'g3.5':None,'g3.6':{'es':'ellos / ellas / ustedes deben','lv':'viņiem / viņām / jums vajag'},
 'g4.0':{'lv':'*poder* jau zināms no 10. lekcijas kā „varēt”. Spāniski tas pats vārds nozīmē arī „drīkstēt”: *¿Puedo comer?* — Vai es drīkstu ēst? Uzsvērtajā zilbē o vietā ir ue, bet *nosotros* formā paliek o.'},
 'g4.5':None,'g4.6':{'es':'ellos / ellas / ustedes pueden','lv':'viņi / viņas / jūs drīkst'},
 'g5.5':None,'g5.6':{'es':'ellos / ellas / ustedes comen','lv':'viņi / viņas / jūs ēd'},
 'i.3':{'lv':'Burts c pirms e un i un burts z Meksikā skan kā s: *cereza* (seREsa), *ciruela* (siRUEla), *manzana* (manSAna).'},
 'i.5':{'lv':'Burts g pirms e un i skan kā h: *girar* (hiRAR).'},
 't.15':{'es':'¿Puede tomar el cuchillo el niño?','also':['¿El niño puede tomar el cuchillo?']},
 't.16':{'es':'El niño no debe tomar el cuchillo porque el cuchillo está afilado.'}}
save(15,L,autoipa(L,MX))
