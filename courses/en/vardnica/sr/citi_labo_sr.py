"""SR: tās pašas kļūdas vācu, spāņu un Meksikas kursā: (fails, rinda, vecais, jaunais). Palaišana: citi_labo_sr.py <repo sakne> [liec] [tikai data/]"""
import sys
A='data/sr/';N='courses/es/cards/nozimes/tulk/sr/';C='courses/es/cards/sr/';M='courses/es/variants/mx/'
L=[(A+'a1.js',9480,'znači braća i sestre, tj. sva deca','znači braću i sestre, tj. svu decu'),(A+'a1.js',10190,'znači baba i deda','znači babu i dedu'),(A+'a1.js',17541,'znači muž.','znači muža.'),(A+'a1.js',27967,'znači železnica ili vozovi','znači železnicu ili vozove'),(A+'a1.js',29665,'dezert','desert'),
(A+'a2.js',7582,'znači trkačka staza','znači trkačku stazu'),(A+'a2.js',7856,'znači banda (grupa','znači bandu (grupu'),(A+'a2.js',47171,'znači blizanac, jedno','znači blizanca, jedno'),(A+'a2.js',49008,'znači mališani, deca','znači mališane, decu'),
(A+'b1.js',12698,'znači ambasada — zvanično predstavništvo države u inostranstvu; takođe poruka, vest','znači ambasadu — zvanično predstavništvo države u inostranstvu; takođe poruku, vest'),(A+'b1.js',12733,'znači ambasada','znači ambasadu'),(A+'b1.js',27546,'znači hrana','znači hranu'),(A+'b1.js',28402,'znači plata','znači platu'),(A+'b1.js',32558,'znači mnogo, gomila','znači mnogo, gomilu'),(A+'b1.js',43062,'znači hrana, ishrana','znači hranu, ishranu'),(A+'b1.js',51479,'znači pošta, Posten – položaj ili stavka','znači poštu, Posten – položaj ili stavku'),(A+'b1.js',79271,'znači naslednik — osoba','znači naslednika — osobu'),(A+'c1.js',3777,'slučaj ili prilika','slučaj ili priliku'),
(N+'k-01.txt',21,'_svi_ ljudi','„_svi_” (ljudi)'),(N+'k-01.txt',429,'_dizalica_','_dizalicu_'),(N+'k-01.txt',508,'_menstruacija_','_menstruaciju_'),(N+'k-05.txt',665,'_maniri_','_manire_'),(N+'k-06.txt',219,'znači kunić','znači kunića'),(N+'k-11.txt',813,'znači sloboda','znači slobodu'),(N+'k-14.txt',779,'i greška ili kvar i sudska _presuda_','i grešku ili kvar i sudsku _presudu_'),
(N+'k-15.txt',393,'znači _beba_ ili mališan','znači _bebu_ ili mališana'),(N+'k-16.txt',54,'znači _resursi_: prirodna bogatstva, novac ili ljudi','znači _resurse_: prirodna bogatstva, novac ili ljude'),(N+'k-16.txt',508,'fizički ili fizičar','fizički ili fizičara'),
(N+'k-17.txt',242,'znači crna kafa','znači crnu kafu'),(N+'k-18.txt',224,'znači _dokumenti_','znači _dokumente_'),(N+'k-19.txt',274,'a kao imenica — _poznanik_','a kao imenica — _poznanika_'),(N+'k-20.txt',558,'i svađa i diskusija','i svađu i diskusiju'),(N+'k-20.txt',745,'i izložba i izlaganje','i izložbu i izlaganje'),
(N+'k-21.txt',410,'znači _kometa_ na nebu, a *la cometa*, u ženskom rodu, _zmaj_','znači _kometu_ na nebu, a *la cometa*, u ženskom rodu, _zmaja_'),(N+'k-21.txt',427,'_koma_ — duboka nesvest','_komu_ — duboku nesvest'),(N+'k-21.txt',631,'znači _papa_, poglavar','znači _papu_, poglavara'),(N+'k-21.txt',648,'znači i _menstruacija_','znači i _menstruaciju_'),
(N+'k-22.txt',118,'znači večera','znači večeru'),(N+'k-22.txt',257,'znači _izdavačka kuća_','znači _izdavačku kuću_'),(N+'k-22.txt',461,'znači bolest _kolera_','znači bolest _koleru_'),(N+'k-23.txt',83,'znači _banana_','znači _bananu_'),(N+'k-23.txt',234,'znači _kukavica_','znači _kukavicu_'),(N+'k-24.txt',81,'a inače _muva_','a inače _muvu_'),(N+'k-24.txt',407,'znači biljka','znači biljku'),(N+'k-24.txt',559,'znači _slatka pavlaka_','znači _slatku pavlaku_'),
(N+'k-25.txt',378,'znači _zamenik_','znači _zamenika_'),(N+'k-25.txt',728,'znači čaša ili flaša','znači čašu ili flašu'),(N+'k-26.txt',286,'znači velika buka i zbrka','znači veliku buku i zbrku'),(N+'k-26.txt',558,'znači _konjugacija_','znači _konjugaciju_'),(N+'k-26.txt',581,'znači _mešanac_','znači _mešanca_'),(N+'k-26.txt',648,'znači _krpice_, odeća','znači _krpice_, odeću'),(N+'k-26.txt',711,'znači gotova _slika_','znači gotovu _sliku_'),(N+'k-27.txt',88,'znači _pojava_','znači _pojavu_'),(N+'k-27.txt',711,'znači kancelarija','znači kancelariju'),(N+'k-30.txt',497,'znači _vernik_','znači _vernika_'),
(N+'k-17.txt',57,'dezert','desert'),(N+'k-17.txt',209,'dezert','desert'),(N+'k-18.txt',446,'dezert','desert'),(N+'k-19.txt',437,'dezert = Za dezert','desert = Za desert'),(N+'k-19.txt',538,'dezert','desert'),
(C+'k-04.json',2541,'znači država kao politička vlast','znači državu kao političku vlast'),(C+'k-05.json',18,'znači i stranac','znači i stranca'),(C+'k-05.json',66,'ne znači stranac','ne znači stranca'),(C+'k-07.json',234,'znači lekar (često u obraćanju) i doktor','znači lekara (često u obraćanju) i doktora'),(C+'k-12.json',485,'znači prodavac','znači prodavca'),(C+'k-21.json',1279,'znači pijanica','znači pijanicu'),(C+'k-22.json',529,'Iscrpeti','Iscrpsti'),
(M+'nozimes-darbs/tulk/sr/1.txt',32,'dezert','desert'),(M+'nozimes-darbs/tulk/sr/1.txt',329,'znači _gomila_','znači _gomilu_'),(M+'teksti/sr.json',556,'znači hrana','znači hranu'),(M+'teksti/sr.json',3029,'Iscrpeti','Iscrpsti'),(M+'teksti/sr.json',3239,'znači tata','znači tatu'),(M+'nozimes-darbs/tulk/sr/gala.tsv',18,'dezert','desert'),(M+'nozimes-darbs/tulk/sr/gala.tsv',19,'dezert','desert'),
('data/sr/b1.js', 11921, 'znači i mokraćna bešika', 'znači i mokraćnu bešiku'),
('data/sr/b1.js', 28570, 'neka materija ili svojstvo', 'neku materiju ili svojstvo'),
('courses/es/cards/nozimes/tulk/sr/k-27.txt', 14, 'znači matematika', 'znači matematiku'),
('courses/es/variants/mx/nozimes-darbs/tulk/sr/2.txt', 538, 'znači matematika', 'znači matematiku'),
('courses/es/cards/nozimes/tulk/sr/k-11.txt', 642, '— _divljak_', '— _divljaka_'),
('courses/es/cards/nozimes/tulk/sr/k-12.txt', 149, '— _kritičar_', '— _kritičara_'),
('courses/es/cards/nozimes/tulk/sr/k-12.txt', 302, '— _naučnik_', '— _naučnika_'),
('courses/es/cards/nozimes/tulk/sr/k-15.txt', 727, '— _fizičar_', '— _fizičara_'),
('courses/es/cards/nozimes/tulk/sr/k-16.txt', 387, '— _diplomata_', '— _diplomatu_'),
('courses/es/cards/nozimes/tulk/sr/k-16.txt', 693, '— _protivnik_', '— _protivnika_'),
('courses/es/cards/nozimes/tulk/sr/k-24.txt', 506, '— _ivica_', '— _ivicu_'),
('courses/es/cards/nozimes/tulk/sr/k-25.txt', 81, '— _noćni čuvar_', '— _noćnog čuvara_'),
('courses/es/cards/nozimes/tulk/sr/k-25.txt', 387, '— _zamenik_ ili pomoćnik', '— _zamenika_ ili pomoćnika'),
('courses/es/cards/nozimes/tulk/sr/k-26.txt', 319, '— _kućni sluga_', '— _kućnog slugu_'),
('courses/es/cards/nozimes/tulk/sr/k-27.txt', 642, '— _pasiva_', '— _pasivu_'),
('courses/es/cards/nozimes/tulk/sr/k-28.txt', 609, 'pa otuda i _zamenik_', 'pa otuda i _zamenika_'),
('courses/es/cards/nozimes/tulk/sr/k-29.txt', 285, '— _lučki pilot_', '— _lučkog pilota_'),
('courses/es/cards/nozimes/tulk/sr/k-30.txt', 47, '— _sudbina_', '— _sudbinu_'),
('courses/es/cards/nozimes/tulk/sr/k-30.txt', 506, '— _vernici_', '— _vernike_')]
if __name__=='__main__':
    R=sys.argv[1].rstrip('/')+'/';liec='liec' in sys.argv;nd='data/' in sys.argv;bad=0;n=0;rows=set()
    for f,i,a,b in L:
        if nd and not f.startswith('data/'):continue
        T=open(R+f,encoding='utf-8',newline='').read().split('\n');s=T[i-1]
        if a not in s:print('NAV',f,i,a,'|',s[:200]);bad+=1;continue
        n+=1;rows.add((f,i));T[i-1]=s.replace(a,b)
        if liec:open(R+f,'w',encoding='utf-8',newline='').write('\n'.join(T))
        print(f'{f}:{i}\n  bija: {s.strip()[:330]}\n  ir:   {T[i-1].strip()[:330]}')
    print('vietas',n,'rindas',len(rows),'vācu',sum(f.startswith('data') for f,_ in rows),'spāņu',sum(f.startswith((N,C)) for f,_ in rows),'mx',sum(f.startswith(M) for f,_ in rows),'nav',bad)
