import glob,os,collections
T='/home/claude/de-lv-app/courses/en/cards/tulk/lt/'
FL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(T+'*.txt')}
O=collections.OrderedDict()   # (fails, vecā rinda) → [vārds, AB, vecā, jaunā, iemesls]
SKIP={('k-21',"@ reservation"),('us-k-21','@ reservation')}
for p in sorted(glob.glob('kt/lt/vard1/*.tsv')):
    f=os.path.basename(p)[:-4]
    for s in open(p):
        x=s.rstrip('\n').split('\t')
        if x[0]=='reservation':continue   # pārrakstu
        O[f,x[2]]=x
def head(f,i):
    return next(FL[f][k][2:].split(' | ')[0] for k in range(i,-1,-1) if FL[f][k][:2]=='@ ')
def c(f,n,pairs,why,ab='A'):
    old=FL[f][n-1];new=O[f,old][3] if (f,old) in O else old
    for a,b in pairs:
        assert a in new,(f,n,a,new);new=new.replace(a,b)
    if (f,old) in O:O[f,old][3]=new;O[f,old][4]+='; '+why
    else:O[f,old]=[head(f,n-1),ab,old,new,why]
G='„reiškia“ prasa galininko (lt/NOTEIKUMI.md); atrada Claude'
Y='Locījums: aiz „yra/tai/buvo/liktų“ vardininkas; atrada Claude'
c('k-11',325,[('_menkutis, nežymų_','_menkutį, nežymų_')],G)
c('k-16',786,[('reiškia _vykstantis į_','reiškia _vykstantį į_')],G)
c('k-04',274,[('_bauda_','_baudą_')],G);c('k-04',325,[('_riebalai_','_riebalus_')],G)
c('k-10',421,[('_bičiulis_','_bičiulį_')],G);c('us-k-10',42,[('_pora_','_porą_'),('_matas_','_matą_')],G)
c('k-25',404,[('_konkurso pasiūlymas_','_konkurso pasiūlymą_')],G);c('k-12',557,[('_pirmasis_','_pirmąjį_')],G)
c('k-05',750,[('visiems patinkantis _hitą_','visiems patinkantį _hitą_')],G)
c('k-17',631,[('tai _gnybtą_','tai _gnybtas_')],Y);c('k-21',439,[('buvo paukštį','buvo paukštis')],Y);c('k-25',597,[('tai _traną_','tai _tranas_')],Y);c('k-26',512,[('toks pat gerą','toks pat geras')],Y)
c('k-13',372,[('„jis _įsitikinusį_“','„jis _įsitikinęs_“'),('tyrimas _teigiamą_','tyrimas _teigiamas_')],Y)
c('k-11',167,[('_Tikslą_ pateisina','_Tikslas_ pateisina')],'Sakāmvārds: tikslas (vard.) pateisina priemones; atrada Claude')
TK='Pielikums pie galininka: tokį, kuris (tāpat k-07 considerate, k-08 original); atrada Claude'
for f,n in(('k-13',529),('k-13',716),('k-16',223),('k-16',478),('k-19',87),('us-k-23',38)):c(f,n,[('– toks, ','– tokį, ')],TK)
c('k-26',291,[('– toks, ','– tokį, '),(', pasirengęs',', pasirengusį')],TK)
R='DLKŽ un BLKŽ: rezervacija = tikai teritorija (Indėnų r.); vietas pasūtīšana likumā (Turizmo įstatymas) „paslaugų užsakymas (vietų rezervavimas)“'
RI='DLKŽ un BLKŽ: rezervacija = kolonizētas zemes senajiem iedzīvotājiem piešķirta teritorija (Indėnų r.); rezervatas = dabas liegums'
for f,n in(('k-21',341),('us-k-21',59)):c(f,n,[('Rezervacija • Dvejonė • Rezervatas','Užsakymas (vietos) • Dvejonė • Rezervacija (indėnų)')],R+'; '+RI)
c('k-21',342,[('yra _rezervacija_ viešbutyje','yra vietos _užsakymas_ viešbutyje'),('čiabuvių _rezervatas_','čiabuvių _rezervacija_')],R+'; '+RI)
c('k-21',343,[('– atlikti _rezervaciją_','– pateikti _užsakymą_')],R);c('k-21',345,[('_rezervaciją_','_užsakymą_')],R);c('k-21',347,[('_rezervate_','_rezervacijoje_')],RI)
c('k-21',348,[('_rezervaciją_','_užsakymą_')],R);c('k-21',350,[('rezervacija (dažniau GB)','vietos užsakymas (dažniau GB)'),('rezervacijos numeris','užsakymo numeris')],R)
c('k-21',353,[('– _rezervacija_','– _užsakymas_'),('– _rezervate_','– _rezervacijoje_')],R+'; '+RI)
c('k-21',207,[('užsakymo ar rezervacijos','užsakymo ar vietos rezervavimo')],R);c('k-21',214,[('rezervacija = ','vietos užsakymas = '),('savo rezervaciją','savo užsakymą')],R)
c('k-21',218,[('rezervacijos _pat','užsakymo _pat')],R)
c('us-k-21',27,[('rezervacija = Rezervacija yra','vietos užsakymas = Užsakymas yra')],R)
c('us-k-01',28,[('_Rezervacija_ amerikiečiams','_Vietos užsakymas_ amerikiečiams'),('Turiu _rezervaciją_','Turiu _užsakymą_')],R)
c('k-01',286,[('yra _rezervacija_','yra _vietos užsakymas_'),('Turiu _rezervaciją_','Turiu _užsakymą_')],R)
c('k-14',148,[('rezervacija = Turiu rezervaciją dviem','vietos užsakymas = Turiu kambario užsakymą dviem')],R)
c('k-19',403,[('renginį, rezervaciją','renginį, užsakymą')],R);c('k-20',351,[('planą, rezervaciją','planą, užsakymą'),('kambario rezervaciją','kambario užsakymą')],R)
S='DLKŽ: skiepai dgs. med. „vakcina: S. nuo raupų“; vienskaitlis skiepas = uzpotēts kociņš'
c('us-k-19',83,[('Skiepas','Skiepai')],S);c('us-k-19',84,[('_skiepas_','_skiepai_')],S);c('us-k-19',85,[('_skiepą_','_skiepus_')],S);c('us-k-19',87,[('_skiepas_','_skiepai_')],S);c('us-k-19',88,[('_Skiepą_','_Skiepus_')],S)
for f in FL:
    r=[v for (g,_),v in O.items() if g==f]
    if r:open(f'kt/lt/vard1f/{f}.tsv','w').write('\n'.join('\t'.join(x) for x in r)+'\n')
print(len(O),'rindas')
# vai vecā rinda ir vēl citā failā
for (f,o),x in O.items():
    for g,L in FL.items():
        if g!=f and o in L and (g,o) not in O:print('ARĪ',g,o[:120])
