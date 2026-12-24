from lab import *
C=lambda a,b:(a,b)
lab([
('02','Par nākotni spāniski runā galvenokārt divējādi. Vispirms iemācies pirmo veidu: tas ir vieglāks, un sarunā to lieto ļoti bieži.','Nākotnei spāniski visbiežāk lieto divas formas. Vispirms iemācies pirmo: tā ir vieglāka, un sarunā to lieto ļoti bieži.'),
('02','Vārdus *me, te, lo* liek vai nu pašā priekšā, vai pievieno pamatformai: *Lo voy a comprar* vai *Voy a comprarlo* — es to nopirkšu.','Vārdus *me, te, lo* liek vai nu tieši pirms *voy, vas, va* …, vai pievieno pamatformai: *Lo voy a comprar* vai *Voy a comprarlo* — es to nopirkšu. Ar noliegumu: *No lo voy a comprar.* — Es to nepirkšu.'),
('02','mainās vārda sākums, bet galotnes','mainās daļa pirms galotnes, bet galotnes'),
('02','Latviski abas formas tulko','Latviski abas formas parasti tulko'),
('02','Šovakar es lasīšu grāmatu.','Šovakar es lasīšu grāmatu. (ar *ir a*)'),('02','Ko jūs rīt darīsiet? (draugiem)','Ko jūs rīt darīsiet? (draugiem; ar *ir a*)'),('02','Mēs nevakariņosim mājās.','Mēs nevakariņosim mājās. (ar *ir a*)'),('02','Ana rakstīs vēstuli.','Ana rakstīs vēstuli. (ar *ir a*)'),
('02','Es tev piezvanīšu pirmdien.','Es tev piezvanīšu pirmdien. (viena forma, bez *ir*)'),('02','Es teikšu patiesību.','Es teikšu patiesību. (bez *ir*)'),('02','Nākamnedēļ man būs daudz laika.','Nākamnedēļ man būs daudz laika. (bez *ir*)'),('02','Bērni drīz atnāks.','Bērni drīz atnāks. (bez *ir*)'),
('03','["Joprojām līst."','["Joprojām līst. (ar *seguir*)"') if 0 else ('03','Joprojām līst.','Joprojām līst. (ar *seguir*)'),
('04','Latviešu „savs” spāniski atsevišķa vārda nav.','Latviešu vārdam „savs” spāniski nav atsevišķa vārda.'),
('04','*su libro* — viņa vai viņu grāmata, *sus libros* — viņa vai viņu grāmatas','*su libro* — viņa, viņas vai viņu grāmata, *sus libros* — viņa, viņas vai viņu grāmatas'),
('05','*nadie, nada, nunca* vai *tampoco* stāv aiz','*nadie, nada, nunca, ninguno* vai *tampoco* stāv aiz'),
('05','Es arī to nezinu.','Arī es to nezinu.'),('05','Viņa nekad nesmēķē.','Viņa nekad nesmēķē. (sāc ar *nunca*)'),('05','Neviens nestrādā.','Neviens nestrādā. (sāc ar *nadie*)'),
('06','Pirmdienās es mācos no diviem līdz četriem.','Pirmdienās es mācos no diviem līdz četriem. (ar *de … a*)'),
('06','sākot no pirmdienas','sākot ar pirmdienu'),('06','Sākot no pirmdienas, es','Sākot ar pirmdienu, es'),
('07','Man tā šķiet laba ideja.','Tā man šķiet laba ideja.'),('07','Kas interesē, trūkst, šķiet','Interesē, patīk, trūkst, šķiet'),
])
vards('02','volver','atgriezties'); vards('04','los hijos','bērni (dēli un meitas); arī dēli'); vards('05','el bebé','mazulis')
import json
p='03-sobrid.json';d=json.load(open(p))
for s in d['sections']:
  for b in s['b']:
    if b['t']=='ex' and b['rows'][0][0]=='El niño sigue llorando.': b['rows'].append(['El bebé todavía está durmiendo.','Mazulis vēl guļ.'])
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p='07-man-sap.json';d=json.load(open(p))
for s in d['sections']:
  for b in s['b']:
    if b['t']=='ex' and b['rows'][0][0]=='Me encanta cantar.': b['rows']+= [['Me parece que Ana está enferma.','Man šķiet, ka Ana ir slima.'],['No me importa el dinero.','Man nauda nav svarīga.']]
    if b['t']=='text' and b['s'].startswith('*me, te, le* … ir vajadzīgs'): b['s']+=' *le* un *les* lieto arī pieklājīgi: *¿Le duele la cabeza?* — Vai Jums sāp galva?'
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
