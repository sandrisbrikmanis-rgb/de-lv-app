import collections
T='/home/claude/de-lv-app/courses/en/cards/tulk/sk/'
W='„znamenať” prasa akuzatīvu; kursā citur jau tā („znamená _loptu_”, „_skupinu_”, „_pevnú_”), tāpēc viena forma visur (SNK datubāze: nominatīvs un akuzatīvs šim vārdam atšķiras). Atrada Claude'
Q='Vietniekvārds vai izsauciens aiz „znamená” ir citēts vārds, tāpēc pēdiņās (nominatīvs bez pēdiņām te ir locījuma kļūda); tā JÚĽŠ poradňa („znamená „na tomto mieste““) un jau citās kartītēs („_nemôžem_“). Atrada Claude'
N='nápoveda nav SNK datubāzē un Hunspell to nepazīst; Vikivārdnīca: kļūdaina rakstība, pareizi nápoveď (Hunspell pazīst). Atrada Claude'
P=[('k-01',305,[('_tam_, _ich_ a _oni sú_','„_tam_“, „_ich_“ a „_oni sú_“')],Q),('k-01',694,[('znamenajú _nikto_','znamenajú „_nikto_“')],Q),
('k-02',529,[('alebo _sekunda_ –','alebo _sekundu_ –'),('šesťdesiatina','šesťdesiatinu')],W),
('k-07',36,[('podstatné meno _obálka_ knihy','podstatné meno _obálku_ knihy')],W),('k-07',116,[('znamená _divák_','znamená _diváka_'),('televízny _divák_','televízneho _diváka_')],W),
('k-07',118,[('_recenzia_','_recenziu_')],W),('k-07',412,[('_prova_','_provu_')],W),('k-08',16,[('znamená _maliar_ – umelec aj remeselník, ktorý','znamená _maliara_ – umelca aj remeselníka, ktorý')],W),
('k-09',149,[('znamená _škoda_','znamená „_škoda_“')],Q),
('k-10',2,[('znamená _štátny príslušník_','znamená _štátneho príslušníka_')],W),('k-10',13,[('znamená _štátny príslušník_','znamená _štátneho príslušníka_')],W),
('k-10',410,[('znamená _kamarát_','znamená _kamaráta_')],W),('k-10',412,[('znamená _partner_','znamená _partnera_')],W),('k-10',660,[('znamená _ktokoľvek_','znamená „_ktokoľvek_“')],Q),
('k-12',410,[('_výhovorka_','_výhovorku_')],W),('k-12',531,[('_priaznivci_ alebo stúpenci','_priaznivcov_ alebo stúpencov')],W),('k-12',540,[('_priaznivci_','_priaznivcov_')],W),
('k-20',393,[('znamená _invalid_','znamená _invalida_')],W),('k-21',319,[('_na zdravie_','„_na zdravie_“'),('_vďaka_','„_vďaka_“')],Q),('k-21',321,[('znamená _vďaka_','znamená „_vďaka_“')],Q),
('k-22',38,[('_príbuzní_','_príbuzných_')],W),('k-23',30,[('_milovník_','_milovníka_')],W),
('paraugs',19,[('_pružina_ (kovová špirála)','_pružinu_ (kovovú špirálu)')],W),('paraugs',104,[('_objednávka_','_objednávku_')],W),('us-k-10',38,[('meno _partner_','meno _partnera_')],W),
('k-06',743,[('nápoveda, náznak = Daj mi nápovedu!','nápoveď, náznak = Daj mi nápoveď!')],N)]
o=collections.defaultdict(list)
for f,n,r,w in P:
    L=open(T+f+'.txt').read().split('\n');a=b=L[n-1]
    for x,y in r:assert x in b,(f,n,x,b);b=b.replace(x,y)
    h=next(L[k][2:].split(' | ')[0] for k in range(n-1,-1,-1) if L[k][:2]=='@ ');o[f].append('\t'.join([h,'B' if w is Q else 'A',a,b,w]));print(f,n,b[:230])
for f,v in o.items():open(f'kt/sk/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
