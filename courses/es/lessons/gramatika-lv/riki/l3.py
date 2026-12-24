from lab import *
lab([
('24','*se* rāda, ka tā dara cilvēki vispār.','*se* rāda, ka to dara kāds, kuru nenosaucam, vai cilvēki vispār.'),
('24','Spāniski te vajag *se*.','Spāniski te bieži lieto *se*.'),
('24','pieliek *el uno al otro* (viens otru): *Se miran el uno al otro.*','pieliek *el uno al otro* (viens otru) vai, ja abas ir sievietes, *la una a la otra*: *Se miran el uno al otro.*'),
('20','vēl nezinām, vai tā būs','nezinām, vai tā ir vai būs'),
('20','Luis siempre ayuda a la madre.','Luis siempre ayuda a su madre.'),('20','viņš vienmēr palīdz mātei','viņš vienmēr palīdz savai mātei'),
('20','Pat ja rīt līs, es eju uz pludmali.','Pat ja rīt līs, es iešu uz pludmali.'),('20','Pat ja līs, mēs ejam uz mežu.','Pat ja līs, mēs iesim uz mežu. (ar tagadni)'),
('25','Ar gadiem tante kļuva mierīgāka.','Ar gadiem tante kļuva mierīgāka. (mainījās raksturs)'),
('25','Es gribu kļūt par skolotāju.','Es gribu kļūt par skolotāju. (visvienkāršāk)'),
('25','Luiss ir kļuvis sarkans.','Luiss ir nosarcis. (burtiski: kļuvis sarkans)'),
])
vards('24','todos los días','katru dienu');vards('20','abierto, abierta','vaļā, atvērts, atvērta');vards('20','su','viņa, viņas; savs');vards('22','su','viņa, viņas; savs');vards('21','triste','bēdīgs, bēdīga')
import json
p='21-nedari.json';d=json.load(open(p))
for s in d['sections']:
  for b in s['b']:
    if b['t']=='list' and any(r[0].startswith('ser →') for r in b['rows']):
      for r in b['rows']:
        if r[0].startswith('ser →'): r.append('kāds esi: *no seas perezoso*')
      b['rows'].append(['estar → *no estés*','neesi','kā jūties: *no estés triste*'])
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p='25-klut.json';d=json.load(open(p))
d['sections'][0]['b'].insert(1,{'t':'ex','rows':[['La niña se puso nerviosa.','Meitene kļuva nervoza.'],['Mi primo se hizo jardinero.','Mans brālēns kļuva par dārznieku.']]})
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
