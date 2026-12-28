"""Claude 1. kārtas labojumi (automātiskās pārbaudes): kt/fi/claude1/*.tsv un claude1-nod.tsv"""
import collections,json,sys
T='/home/claude/de-lv-app/courses/en/cards/tulk/fi/'
K='Aiz „tarkoittaa” nozīme ir objekts partitīvā (KTS: „tarkoittaa promillea”, „merkitsee ’laivaa’”), kā citur kursā (k-04:309 „jämäkkää, määrätietoista”). Atrada Claude'
Q='Nozīmes skaidrojums ir viens citāts, tāpēc pēdiņas aptver to visu; ārpus pēdiņām aiz „tarkoittaa” būtu vajadzīgs partitīvs. Atrada Claude'
P=[('k-02',360,[('_rikki, rikkinäinen_','_rikki, rikkinäistä_')],K),
('k-02',441,[('briteille tulla käymään:','briteille ’tulla käymään’:')],'Nozīme aiz „tarkoittaa” ir citāts, tāpēc vajag pēdiņas ’…’ (kursa noteikums nozīmēm). Bez tām teikums skan kā „nozīmē britiem atnākt”. Atrada Claude'),
('k-03',206,[('_nykyinen_','_nykyistä_')],K),('k-03',223,[('_yleinen_','_yleistä_')],K),('k-03',235,[('_ylin_','_ylintä_')],K),('k-03',733,[('_sokea_','_sokeaa_')],K),
('k-13',36,[('_elävä_ ja','_elävää_ ja'),('_elanto_, siis raha, jolla','_elantoa_, siis rahaa, jolla')],K),
('k-13',327,[('tarkoittaa _hullu_','tarkoittaa _hullua_')],K),('k-13',423,[('_hermostunut, kireä_','_hermostunutta, kireää_')],K),
('k-13',444,[('_uudenlainen_','_uudenlaista_')],K),('k-13',455,[('_uudenlainen_','_uudenlaista_')],K),('k-13',626,[('_epäaito_','_epäaitoa_')],K),
('k-13',716,[('_puoliraaka_, sisältä punainen','_puoliraakaa_, sisältä punaista')],K),('k-14',172,[('_matala_','_matalaa_')],K),
('k-14',360,[('tarkoittaa _todellinen_','tarkoittaa _todellista_')],K),('k-14',411,[('_pehmeä, hillitty_','_pehmeää, hillittyä_')],K),
('k-15',276,[('_nopea, pika-_','_nopeaa, pika-_')],K),('k-20',371,[('_vedetty_','_vedettyä_')],K),('us-k-15',6,[('tarkoittaa _hieno_','tarkoittaa _hienoa_')],K),
('k-22',393,[('’_turha_’, tulokseton','’_turha_, tulokseton’')],Q),('k-23',269,[('’_haastava_’, vaikea mutta kiinnostava','’_haastava_, vaikea mutta kiinnostava’')],Q),
('k-24',206,[('’_osuva_’, hyvin sopiva','’_osuva_, hyvin sopiva’')],Q),('k-24',763,[('’_luottamuksellinen_’, salainen','’_luottamuksellinen_, salainen’')],Q),
('k-22',359,[('’_kohtuullinen_’, ei liian korkea','’_kohtuullinen_, ei liian korkea’')],Q),('k-22',716,[('’_menettelevä_’, ei erinomainen mutta hyväksyttävä','’_menettelevä_, ei erinomainen mutta hyväksyttävä’')],Q),
('k-23',495,[('’_avokätinen_’, runsas','’_avokätinen_, runsas’')],Q),('k-24',155,[('’_epäaito_’, jäljitelty','’_epäaito_, jäljitelty’')],Q),('k-24',767,[('’_kurja_’, hyvin huono','’_kurja_, hyvin huono’')],Q)]
F='*farmer* ir profesija: KTS pie „talonpoika” raksta „ei ammattinimikkeenä” (ne kā profesijas nosaukums); viljelijä = lauksaimnieks (KTS „viljelijöiden [= maanviljelijöiden] etujärjestö”; angļu Vikivārdnīca farmer = maanviljelijä, viljelijä). Atrada Claude'
NT={'Who is healthy and who may work?':('Kuka on terve ja kuka saa tehdä työtä?','Izlaists angļu „and”. Atrada Claude')}
NV=[('talonpoika','viljelijä'),('talonemäntä','viljelijä (nainen)'),('Tämä metsä kuuluu talonpojalle.','Tämä metsä kuuluu viljelijälle.'),
('Pellot, niityt ja metsät kuuluvat talonpojille ja talonemännille.','Pellot, niityt ja metsät kuuluvat viljelijöille.'),
('Maanviljelijä, maatilan emäntä, talonpoika ja talonemäntä ovat englanniksi yksi ja sama sana: *farmer*.','Maanviljelijä, maatilan emäntä ja viljelijä (mies tai nainen) ovat englanniksi yksi ja sama sana: *farmer*.')]
if __name__=='__main__':
    by=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');s=L[n-1];b=s;h=next(x for x in reversed(L[:n]) if x[:2]=='@ ')[2:].split(' | ')[0]
        for x,y in r:assert s.count(x)==1,(f,n,x,s);b=b.replace(x,y,1)
        by[f].append('\t'.join([h,'A',s,b,w]))
    for f,v in by.items():open(f'kt/fi/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
    sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
    d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/fi.json'));o=[];M=dict(NV);seen=set()
    for i,t,(n,en) in L.order():
        k=L.key(t);s=d.get(k,'')
        if k in seen:continue
        b,w=(M[s],F) if s in M else NT.get(en,(None,None))
        if b is None and 'kuuluu talonpojalle' in s:b,w=s.replace('talonpojalle','viljelijälle'),F
        if b and b!=s:seen.add(k);o.append('\t'.join([str(i),s,b,w]));print(i,en,'|',s,'=>',b)
    open('kt/fi/claude1-nod.tsv','w').write('\n'.join(o)+'\n')
