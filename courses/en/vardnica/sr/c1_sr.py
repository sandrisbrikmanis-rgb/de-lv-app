import collections,re
T='/home/claude/de-lv-app/courses/en/cards/tulk/sr/'
W='„značiti” prasa papildinātāju akuzatīvā (HJP: „značiti (što)”); kursā citur jau tā („znači _loptu_”, „_grupu_”, „_odeću_”), tāpēc viena forma visur (srLex: nominatīvs un akuzatīvs šim vārdam atšķiras). Atrada Claude'
Q='Vietniekvārds, izsauciens vai vesels teikums aiz „znači” ir citēts, tāpēc pēdiņās; tā jau citās kartītēs („_kopnom_”, „_mrzi me_”, „_ne mogu_ da pomognem”). Viena forma visur. Atrada Claude'
def q(*a):return [('_'+x+'_','„_'+x+'_”') for x in a]
P=[('k-01',87,[('_stanica_','_stanicu_')],W),('k-01',305,q('oni su'),Q),('k-01',359,q('ti','vi'),Q),('k-01',461,[('_muva_','_muvu_')],W),('k-01',694,q('niko'),Q),
('k-02',65,[('_narodi_','_narode_')],W),('k-02',359,[('_pauza_','_pauzu_')],W),('k-02',427,[('_runda_','_rundu_')],W),('k-02',497,q('razumem'),Q),('k-02',529,[('_sekunda_','_sekundu_')],W),
('k-03',220,[('znači ribizla','znači ribizlu')],W),('k-03',223,[('_general_','_generala_')],W),('k-03',422,[('znači _moram da priznam_','znači „_moram da priznam_”')],Q),('k-03',558,q('Izaberi šta želiš!'),Q),
('k-04',4,[('znači _izgledi_','znači _izglede_')],W),('k-04',14,q('Ni slučajno!','Nema šanse!'),Q),('k-04',49,[('znači slatka _pavlaka_','znači slatku _pavlaku_')],W),('k-04',133,q('Prihvati se posla!','Nastavi!'),Q),
('k-04',274,[('_novčana kazna_','_novčanu kaznu_')],W),('k-04',286,q('u redu je','odgovara mi'),Q),('k-04',287,q('ne treba, hvala'),Q),('k-04',325,[('_masnoća_','_masnoću_')],W),('k-04',733,[('_kasa_','_kasu_')],W),
('k-05',99,q('Super!','Dobro!'),Q),('k-05',121,[('_karta u jednom smeru_','_kartu u jednom smeru_')],W),('k-05',201,q('Molim Vas, sačekajte na vezi'),Q),('k-05',257,[('_mera_: jedinica za','_meru_: jedinicu za')],W),('k-05',497,[('_vladavina_','_vladavinu_')],W),
('k-05',558,[('_trka s vremenom_','_trku s vremenom_')],W),('k-05',677,[('_video sam_','„_video sam_”'),('_testera_','_testeru_')],W),
('k-06',2,[('_posekotina_','_posekotinu_')],W),('k-06',70,[('_vrsta_','_vrstu_')],W),
('k-07',16,[('_lažna uzbuna_','_lažnu uzbunu_')],W),('k-07',191,[('znači _uslovi_','znači _uslove_')],W),('k-07',343,[('znači _uslovi_','znači _uslove_')],W),('k-07',694,[('_promotivna akcija_','_promotivnu akciju_')],W),
('k-08',16,[('_slikar_','_slikara_'),('_moler_','_molera_')],W),('k-08',123,[('_grobovi_','_grobove_')],W),('k-08',169,q('to nije pošteno'),Q),('k-08',252,q('Kako si?','Šta ima?'),Q),('k-08',559,[('znači _izgledi_','znači _izglede_')],W),
('k-09',2,[('_poljoprivredni proizvodi_','_poljoprivredne proizvode_')],W),('k-09',138,q('Kakva šteta!'),Q),('k-09',626,q('Nema veze!'),Q),
('k-10',2,[('_državljanin_','_državljanina_')],W),('k-10',13,[('_državljanin_','_državljanina_')],W),('k-10',412,[('znači _partner_','znači _partnera_')],W),('k-10',616,[('znači _bilo šta_','znači „_bilo šta_”')],Q),('k-10',642,q('Dogovoreno!'),Q),
('k-10',648,q('neko','niko','bilo ko'),Q),('k-10',660,q('bilo ko'),Q),('k-10',728,q('Odmakni se!'),Q),
('k-11',225,q('Sačekaj!'),Q),('k-11',327,q('Samo trenutak!'),Q),('k-11',633,q('Požuri!'),Q),('k-11',713,q('Sagni se!'),Q),
('k-13',14,[('_sfera_','_sferu_')],W),('k-13',582,[('_dostava, slanje_','_dostavu, slanje_')],W),('k-14',427,[('_maniri_','_manire_')],W),
('k-15',445,[('državni _nadležni organi_ ili predstavnici vlasti','državne _nadležne organe_ ili predstavnike vlasti')],W),('k-15',457,[('lokalna uprava','lokalnu upravu')],W),
('k-16',286,[('_provala_','_provalu_')],W),('k-17',106,[('znači _sudija_','znači _sudiju_')],W),('k-17',359,[('velika _korpa sa poklopcem_','veliku _korpu sa poklopcem_')],W),('k-17',679,[('_jednokratna isplata_','_jednokratnu isplatu_')],W),
('k-18',371,[('_sklonost, tendencija_','_sklonost, tendenciju_')],W),('k-18',405,[('znači _nervoza_','znači _nervozu_')],W),('k-18',427,[('_službenik_, osoba na','_službenika_, osobu na')],W),('k-18',474,[('znači testenina','znači testeninu')],W),('k-18',682,[('_rešetka_','_rešetku_')],W),
('k-20',683,q('Oprez!'),Q),('k-21',87,[('_ponuda_','_ponudu_')],W),('k-21',319,q('živeli','hvala'),Q),('k-21',321,q('hvala'),Q),('k-21',359,[('_reklama_','_reklamu_')],W),('k-21',699,q('Molim?'),Q),('k-21',700,q('oprostite','molim'),Q),
('k-22',38,[('_odnosi_','_odnose_'),('_rođaci_','_rođake_')],W),('k-22',47,[('_rođak_','_rođaka_'),('_veza_','_vezu_'),('_odnosi_','_odnose_')],W),('k-22',121,[('_povelja_','_povelju_')],W),('k-22',259,[('kratka _proba_','kratku _probu_')],W),
('k-23',21,[('_ljubavnici_','_ljubavnike_')],W),('k-23',293,[('_svetli pramenovi_','_svetle pramenove_'),('_najbolji trenuci_','_najbolje trenutke_')],W),('k-23',542,[('_ratna mornarica_','_ratnu mornaricu_')],W),('k-23',610,[('*idol* znači idol, neko koga','*idol* znači idola, nekoga koga')],W),('k-23',614,[('_praznina_','_prazninu_')],W),('k-23',684,[('vatreni _pristalica_','vatrenog _pristalicu_')],W),
('k-25',339,q('Odlazi!'),Q),('k-25',475,[('znači _podela_, nesloga','znači _podelu_, neslogu')],W),('k-26',276,[('_promena okoline_','_promenu okoline_')],W),
('paraugs',122,[('znači _obala_','znači _obalu_')],W),('us-k-03',10,[('znači _država_','znači _državu_')],W),('us-k-04',56,q('mislim'),Q),('us-k-04',99,q('Daj gas!'),Q),('us-k-10',38,[('znači _partner_','znači _partnera_')],W),('us-k-17',74,[('velika _korpa sa poklopcem_','veliku _korpu sa poklopcem_')],W),
('us-k-18',35,[('znači _nervoza_','znači _nervozu_')],W),('us-k-22',21,[('lekarska ordinacija','lekarsku ordinaciju')],W),('us-k-22',37,[('optuženička klupa','optuženičku klupu')],W),('us-k-23',29,[('_ratna mornarica_','_ratnu mornaricu_')],W)]
if __name__=='__main__':
    o=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');a=b=L[n-1]
        for x,y in r:
            assert x in b,(f,n,x,b);b=b.replace(x,y,1)
        h=next(L[k][2:].split(' | ')[0] for k in range(n-1,-1,-1) if L[k][:2]=='@ ');o[f].append('\t'.join([h,'B',a,b,w]));print(f,n,b[:260])
    for f,v in o.items():open(f'kt/sr/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
    print(len(P))
