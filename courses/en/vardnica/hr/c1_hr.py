import collections,re
T='/home/claude/de-lv-app/courses/en/cards/tulk/hr/'
W='„značiti” prasa papildinātāju akuzatīvā (HJP: „značiti (što)”); kursā citur jau tā („znači _loptu_”, „_skupinu_”, „_odjeću_”), tāpēc viena forma visur (hrLex: nominatīvs un akuzatīvs šim vārdam atšķiras). Atrada Claude'
Q='Vietniekvārds, izsauciens vai vesels teikums aiz „znači” ir citēts, tāpēc pēdiņās; tā jau citās kartītēs („_kopnom_”, „_svejedno_ mi je”, „Pusti me na miru!”.). Viena forma visur. Atrada Claude'
def a(*x):return [(p,q) for p,q in zip(x[::2],x[1::2])]
def q(*x):return [('_'+y+'_','„_'+y+'_”') for y in x]
def z(y):return [('_'+y+'_','„_'+y+'_”.')]   # izsauciens teikuma beigās
P=[('k-01',305,q('oni su'),Q),('k-01',359,q('ti','vi'),Q),('k-01',694,q('nitko'),Q),('k-02',497,q('razumijem'),Q),
('k-03',87,a('_praznici_','_praznike_'),W),('k-03',223,a('_general_.','_generala_.'),W),('k-03',422,q('moram priznati'),Q),('k-03',558,z('Izaberi što želiš!'),Q),
('k-04',4,a('znači _izgledi_','znači _izglede_'),W),('k-04',14,q('Ni slučajno!')+z('Nema šanse!'),Q),('k-04',133,q('Primi se posla!')+z('Nastavi!'),Q),('k-04',274,a('_novčana kazna_','_novčanu kaznu_'),W),
('k-04',286,q('u redu je','odgovara mi'),Q),('k-04',287,q('ne treba, hvala'),Q),('k-04',308,a('imenica _tvrtka_','imenica _tvrtku_'),W),('k-04',322,a('a ne ruka neke','a ne ruku neke'),W),('k-04',325,a('_masnoća_','_masnoću_'),W),('k-04',733,a('_blagajna_','_blagajnu_'),W),
('k-05',99,q('Super!')+z('Dobro!'),Q),('k-05',121,a('_karta u jednom smjeru_','_kartu u jednom smjeru_'),W),('k-05',201,q('Molim Vas, pričekajte'),Q),('k-05',254,q('ne obraćaj pozornost'),Q),('k-05',257,a('_mjera_: jedinica za','_mjeru_: jedinicu za'),W),
('k-05',558,a('_utrka s vremenom_','_utrku s vremenom_'),W),('k-05',676,q('vidio je'),Q),('k-05',677,q('vidio sam')+a('druga _pila_','druga _pilu_'),W),
('k-06',2,a('_posjekotina_','_posjekotinu_'),W),('k-06',70,a('_vrsta_','_vrstu_'),W),('k-06',659,q('nema na čemu'),Q),
('k-07',16,a('_lažna uzbuna_','_lažnu uzbunu_'),W),('k-07',116,a('znači _gledatelj_, na primjer televizijski _gledatelj_','znači _gledatelja_, na primjer televizijskog _gledatelja_'),W),('k-07',118,a('osvrt ili recenzija','osvrt ili recenziju'),W),('k-07',191,a('znači _uvjeti_','znači _uvjete_'),W),('k-07',343,a('značiti _uvjeti_ u','značiti _uvjete_ u'),W),('k-07',560,q('Zabranjen ulaz','Zabranjen promet u ovom smjeru'),Q),('k-07',694,a('_promotivna akcija_','_promotivnu akciju_'),W),
('k-08',16,a('_slikar_','_slikara_','_soboslikar_','_soboslikara_'),W),('k-08',123,a('_grobovi_','_grobove_'),W),('k-08',169,q('to nije pošteno'),Q),('k-08',252,q('Kako je?')+z('Što ima?'),Q),('k-08',559,a('znači _izgledi_','znači _izglede_'),W),
('k-09',2,a('_poljoprivredni proizvodi_','_poljoprivredne proizvode_'),W),('k-09',138,z('Kakva šteta!'),Q),('k-09',325,a('_konjušnica_','_konjušnicu_'),W),('k-09',616,a('_Pazi_, stepenica!','„_Pazi_, stepenica!”.'),Q),('k-09',626,z('Nema veze!'),Q),
('k-10',2,a('_državljanin_','_državljanina_'),W),('k-10',13,a('_državljanin_','_državljanina_'),W),('k-10',412,a('znači _partner_','znači _partnera_'),W),('k-10',616,a('znači _bilo što_','znači „_bilo što_”'),Q),('k-10',642,q('Dogovoreno!'),Q),('k-10',648,q('netko','nitko','bilo tko'),Q),('k-10',660,q('bilo tko'),Q),('k-10',728,z('Odmakni se!'),Q),
('k-11',225,z('Pričekaj!'),Q),('k-11',327,z('Samo trenutak!'),Q),('k-11',633,z('Požuri!'),Q),('k-11',713,q('Sagni se!'),Q),('k-12',540,a('_sljedbenici_','_sljedbenike_'),W),('k-13',564,q('Guraj'),Q),('k-13',582,a('_dostava, slanje_','_dostavu, slanje_'),W),
('k-15',99,a('mlada, nedavno osnovana tvrtka','mladu, nedavno osnovanu tvrtku'),W),('k-15',457,a('lokalna uprava','lokalnu upravu'),W),('k-15',643,a('odnosno profesija','odnosno profesiju'),W),
('k-17',106,a('znači _sudac_','znači _suca_'),W),('k-17',359,a('velika _košara s poklopcem_','veliku _košaru s poklopcem_'),W),('k-18',427,a('_službenik_, osoba na','_službenika_, osobu na'),W),('k-18',541,q('Rukovati oprezno'),Q),('k-18',682,a('_rešetka_','_rešetku_'),W),
('k-19',235,a('_besplatna dostava_','_besplatnu dostavu_'),W),('k-19',395,a('znači _ostaci_','znači _ostatke_'),W),('k-19',421,a('_šupa_','_šupu_'),W),('k-19',591,a('znače _sorta_ i _sorte_','znače _sortu_ i _sorte_'),W),('k-19',735,a('znači _smrtnici_','znači _smrtnike_'),W),
('k-20',271,a('_vrećica za kupnju_, a ne osoba koja','_vrećicu za kupnju_, a ne osobu koja'),W),('k-20',393,a('znači _invalid_','znači _invalida_'),W),('k-20',514,a('_dogradnja_','_dogradnju_'),W),('k-20',531,a('_osumnjičenik_','_osumnjičenika_'),W),('k-20',614,a('_predstavnik_','_predstavnika_'),W),('k-20',683,q('Oprez!'),Q),
('k-21',87,a('_ponuda_','_ponudu_'),W),('k-21',99,a('_navodnici_','_navodnike_'),W),('k-21',251,a('znači _kućni ljubimac_','znači _kućnog ljubimca_'),W),('k-21',319,q('živjeli','hvala'),Q),('k-21',321,q('hvala'),Q),('k-21',359,a('_reklama_','_reklamu_'),W),('k-21',427,a('_tvit_, kratka objava','_tvit_, kratku objavu'),W),('k-21',626,a('mirna _pomirenost_','mirnu _pomirenost_'),W),('k-21',642,a('_ljubavna afera_','_ljubavnu aferu_'),W),('k-21',699,a('znači _Molim?_','znači „_Molim?_”.'),Q),('k-21',700,q('oprostite','molim'),Q),
('k-22',38,a('_odnosi_','_odnose_','_rođaci_','_rođake_'),W),('k-22',47,a('_rođak_','_rođaka_','_odnosi_','_odnose_'),W),('k-22',121,a('_povelja_, službeni','_povelju_, službeni'),W),('k-22',259,a('kratka _proba_','kratku _probu_'),W),
('k-23',21,a('_ljubavnici_','_ljubavnike_'),W),('k-23',293,a('_svijetli pramenovi_','_svijetle pramenove_','_najbolji trenuci_','_najbolje trenutke_'),W),('k-23',542,a('_ratna mornarica_','_ratnu mornaricu_'),W),('k-23',610,a('znači osoba ili lik','znači osobu ili lik'),W),('k-23',614,a('_praznina_','_prazninu_'),W),('k-23',684,a('vatreni _pristaša_','vatrenog _pristašu_'),W),
('k-25',339,q('Odlazi!'),Q),('k-25',404,a('_ponuda na natječaju_','_ponudu na natječaju_'),W),('k-25',475,a('_podjelu_, nesloga','_podjelu_, neslogu'),W),('k-26',276,a('_promjena okoline_','_promjenu okoline_'),W),
('us-k-04',56,q('mislim'),Q),('us-k-04',99,q('Stisni gas!'),Q),('us-k-07',44,q('Zabranjen ulaz','Zabranjen promet u ovom smjeru'),Q),('us-k-10',38,a('znači _partner_','znači _partnera_'),W),('us-k-17',74,a('velika _košara s poklopcem_','veliku _košaru s poklopcem_'),W),('us-k-19',81,a('_šupa_','_šupu_'),W),
('us-k-22',21,a('liječnička ordinacija','liječničku ordinaciju'),W),('us-k-22',37,a('optuženička klupa','optuženičku klupu'),W),('us-k-23',29,a('_ratna mornarica_','_ratnu mornaricu_'),W)]
if __name__=='__main__':
    o=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');x0=b=L[n-1]
        for x,y in r:
            assert x in b,(f,n,x,b);b=b.replace(x,y,1)
        assert b!=x0
        h=next(L[k][2:].split(' | ')[0] for k in range(n-1,-1,-1) if L[k][:2]=='@ ');o[f].append('\t'.join([h,'B',x0,b,w]));print(f,n,b[:300])
    for f,v in o.items():open(f'kt/hr/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
    print(len(P))
