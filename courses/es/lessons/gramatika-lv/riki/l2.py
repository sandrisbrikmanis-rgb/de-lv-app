from lab import *
lab([
('17','*sin*", "bez; neko nedarot','X') if 0 else ('17','bez; neko nedarot','bez; kaut ko nedarot'),
('17','Pirmais vārds mainās pa personām, otrais paliek pamatformā.','Otrais darbības vārds paliek pamatformā. Pirmais mainās pa personām, bet *hay que*, *para* un *sin* nemainās.'),
('17','Bez *de* vārds *dejar* nozīmē „nolikt” vai „atstāt”: *Dejo el libro en la mesa.* — Es nolieku grāmatu uz galda.','Bez *de* vārds *dejar* parasti nozīmē „nolikt” vai „atstāt”: *Dejo el libro en la mesa.* — Es nolieku grāmatu uz galda. Ar pamatformu bez *de* tas nozīmē „ļaut”.'),
('17','Mēs tikko atnācām.','Mēs tikko ieradāmies.'),
('16','otrā daļā — tagadne vai pavēle.','otrā daļā — tagadne, nākotne vai pavēle.'),
('16','Corre, si no, llegamos tarde.','Corre; si no, llegamos tarde.'),
('18','Vārdiem ar *ie* un *ue* maiņa','*-ar* un *-er* vārdiem ar *ie* un *ue* maiņa'),
('18','Quiero que escribas la carta.','Quiero que escribas una carta.'),
('18','Es tev iesaku iet pie ārsta.','Es tev iesaku iet pie ārsta. (ar *que*)'),
('18','Arī frāzē *¡Que estés sano!* ir šī forma.','Arī frāzēs *¡Que estés sano!* un *¡No hables en voz baja!* ir šī forma.'),
('19','Es tev dodu grāmatu, lai tu mācītos.','Es tev dodu šo grāmatu, lai tu mācītos.'),('19','Te doy el libro para que estudies.','Te doy este libro para que estudies.'),
('19','antes de que venga el profesor','antes de que llegue el profesor'),
('14','To mācīsies vēlāk.','Par to ir lapa „Šaubas, vēlēšanās, jūtas”.'),
('14','*en cambio* salīdzina divus cilvēkus vai divas lietas.','*en cambio* rāda pretstatu starp diviem cilvēkiem vai divām lietām.'),
('11','Zēns ir līdzīgs tēvam.','Zēns ir līdzīgs savam tēvam.'),('11','El niño se parece al padre.','El niño se parece a su padre.'),
('11','Es sāku strādāt.','Mēs sākam strādāt.'),('11','Empiezo a trabajar.','Empezamos a trabajar.'),
('11','"mi, mis", "mans, mani"','') if 0 else ('11','mans, mani','mans, mana; mani, manas'),
('11','Es domāju par ceļojumu.','Mēs domājam par ceļojumu.'),('11','Pienso en el viaje.','Pensamos en el viaje.'),
('12','Ar *ser* saka, kāds kāds ir:','Ar *ser* saka, kādas īpašības ir cilvēkam vai lietai:'),
('12','Karmena ir līdzīga savai māsai.','Karmena ir līdzīga savai māsai. (ar *parecido*)'),
('13','Es braucu uz pilsētu ar vilcienu.','Mēs braucam uz pilsētu ar vilcienu.'),('13','Voy a la ciudad en tren.','Vamos a la ciudad en tren.'),
('09','Vai tu steidzies?','Vai jūs steidzaties? (draugiem)'),('09','¿Tienes prisa?','¿Tenéis prisa?'),
('09','Kalnā ir auksts.','Kalnos ir auksts.'),
('08','Kuru tu labāk gribi — lielo vai mazo?','Kuru (suni) tu labāk gribi — lielo vai mazo?'),
('08','Cik skaists dārzs!','Cik skaists dārzs! (ar *más*)'),
('08','Cik suns ir liels!','Cik liels ir suns!'),('08','Cik koki ir augsti!','Cik augsti ir koki!'),('08','Cik māja ir maza!','Cik maza ir māja!'),
('10','Šī soma ir tev.','Šī soma ir domāta tev.'),('10','Vēstule ir vectēvam.','Vēstule ir domāta vectēvam.'),
])
vards('15','oír (oigo)','dzirdēt (es dzirdu)'); vards('19','oír → oiga','dzirdēt'); vards('17','llegar','ierasties, atnākt'); vards('08','el zapato','kurpe')
import json
p='18-gribu-lai.json';d=json.load(open(p))
for s in d['sections']:
  for b in s['b']:
    if b['t']=='list':
      for r in b['rows']:
        if r[0].startswith('saber →') and len(r)==2: r.append('jāiemācās, šim likumam neseko')
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
