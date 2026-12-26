import json,collections,os,glob
R=json.load(open('et/tsit.json'))
P={ # papildu labojumi pēc skripta
('k-16',495):[('tähendab viimane või „_lõplik_“','tähendab „viimane“ või „_lõplik_“')],
('k-06',291):[('või suursugune','või „suursugune“')],
('k-18',36):[('„_hubane_, soe“ ja turvaline','„_hubane_, soe ja turvaline“')],
('k-12',665):[('„_südamlik_“, lahke –','„_südamlik_, lahke“ –')],
('k-11',275):[('„_kindel_“, heas korras (','„_kindel_, heas korras“ (')],
('k-19',155):[('„_kahtlane_“, võib-olla ebaaus','„_kahtlane_, võib-olla ebaaus“')],
('k-06',546):[('ja _hoolikas_,','ja „_hoolikas_“,')],
('k-08',87):[('_kindlat_ või _veendunut_','„_kindel_“ või „_veendunud_“')],
('k-21',292):[('või _kogu-_:','või „_kogu-_“:')],
('k-04',699):[('eitusega _mitte ükski_','eitusega „_mitte ükski_“')],
('k-05',104):[('kohta _lühikest kasvu_','kohta „_lühikest kasvu_“')],
('k-17',410):[('„_jässakas_, madal“ ja lai','„_jässakas_, madal ja lai“')],
('k-07',512):[('„_lihtne_“ „toit, _selge_“ tekst või „_ühevärviline_“ kangas','_lihtne_ toit, _selge_ tekst või _ühevärviline_ kangas')],
('k-13',546):[],
}
FIX={('k-13',546):None,('k-07',512):None}
WHY='Aiz „tähendab“ kails nominatīvs: Sõnaveeb „tähendama“ rekcija „mida“ (partitīvs) vai vārda nozīme pēdiņās kā citāts (Sõnaveeb: „tähendab tõlkes „Kolm palli““); kā -ma formām un citās kartītēs; atrada Claude'
o=collections.defaultdict(list);seen=0
for f,n,k,en,a,b in R:
    if (f,n)==('k-07',512):continue
    if (f,n)==('k-13',546):continue
    for x,y in P.get((f,n),[]):
        assert x in b,(f,n,x,b);b=b.replace(x,y)
    assert f!='nod',(n,a,b)
    if a!=b:o[f].append('\t'.join([en.strip(),'B',f'{k} {a}',f'{k} {b}',WHY]));seen+=1
json.dump({k:v for k,v in o.items()},open('et/c1.json','w'),ensure_ascii=False)
for f,v in o.items():open(f'kt/et/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
print(seen,len(o))
