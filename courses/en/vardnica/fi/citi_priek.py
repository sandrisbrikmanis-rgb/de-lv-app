"""Tās pašas kļūdas vācu, spāņu un Meksikas kursā → fi/citi-ieteikumi.tsv (fails, rinda, bija, ir, iemesls). VĒL NAV IELIKTS."""
import re
import citi_fi as C
E=C.E;o=[];done=set()
P='Aiz „tarkoittaa” nozīme ir objekts partitīvā (KTS: „tarkoittaa promillea”)'
Q='Nozīmes skaidrojums ir viens citāts, tāpēc pēdiņas aptver to visu'
N='KTS: netti ir sarunvaloda (ark.); rakstu valodā internet'
D='data/fi/';S='courses/es/cards/nozimes/tulk/fi/k-'
def add(f,n,r,w):
    s=open(E+f,encoding='utf-8').read().split('\n')[n-1];b=s
    for x,y in r:
        assert s.count(x)>=1,(f,n,x,s);b=b.replace(x,y)
    assert (f,n) not in done,(f,n);done.add((f,n));o.append((f,n,s.strip(),b.strip(),w))
for f,n,r in (('a1',23445,[('tarkoittaa turvallinen (','tarkoittaa turvallista ('),('tai varma (','tai varmaa (')]),('a2',10099,[('tarkoittaa tietty tai määrätty','tarkoittaa tiettyä tai määrättyä')]),('a2',32085,[('gut tarkoittaa hyvä.','gut tarkoittaa hyvää.')]),
('a2',45693,[('tarkoittaa kaukainen, kaukana','tarkoittaa kaukaista, kaukana'),('tarkoittaa väljä, laaja, avara','tarkoittaa väljää, laajaa, avaraa')]),('a2',48578,[('tarkoittaa pitkä:','tarkoittaa pitkää:')]),('a2',50641,[('tarkoittaa samanlainen, sama:','tarkoittaa samanlaista, samaa:')]),
('b1',10551,[('tarkoittaa tietty:','tarkoittaa tiettyä:')]),('b1',11011,[('tarkoittaa liikuttunut, myös levoton tai tapahtumarikas','tarkoittaa liikuttunutta, myös levotonta tai tapahtumarikasta')]),('b1',11050,[('myös tapahtumarikas (','myös tapahtumarikasta (')]),('b1',12268,[('tarkoittaa paljas:','tarkoittaa paljasta:')]),
('b1',17516,[('tarkoittaa yksiselitteinen, selvästi ymmärrettävä, kiistaton.','tarkoittaa yksiselitteistä, selvästi ymmärrettävää, kiistatonta.')]),('b1',17924,[('tarkoittaa yhdentekevä –','tarkoittaa yhdentekevää –')]),('b1',18690,[('tarkoittaa yksivärinen – sellainen, jossa','tarkoittaa yksiväristä – sellaista, jossa')]),('b1',29087,[('tarkoittaa yhteinen:','tarkoittaa yhteistä:')]),
('b1',38678,[('tarkoittaa liian tiukka, liian pieni.','tarkoittaa liian tiukkaa, liian pientä.')]),('c1',3733,[('tarkoittaa satunnainen tai yksittäinen:','tarkoittaa satunnaista tai yksittäistä:')])):add(D+f+'.js',n,r,P)
W='KTS: „katsoa jkn perään” — paremmin: huolehtia'
add(D+'a1.js',18029,[('pitää jostakin, tykätä”','pitää jostakin”')],'KTS: tykätä ir sarunvaloda (ark.)')
add(D+'a1.js',21792,[('hän katsoo lapsen perään','hän huolehtii lapsesta')],W);add(D+'a1.js',21814,[('Hän katsoo lapsen perään.','Hän huolehtii lapsesta.')],W)
add(D+'a2.js',47556,[('(tarkistaa, katsoa perään)','(tarkistaa, huolehtia)')],W);add(D+'a2.js',47600,[('katsoa perään, tarkistaa','huolehtia, tarkistaa')],W)
Z='KTS: „Liike on suljettu [paremmin: kiinni t. suljettuna] heinäkuun” (stāvoklis ar laika norādi)'
add(D+'a2.js',37456,[('on suljettu sunnuntaina','on kiinni sunnuntaina')],Z)
add('courses/es/cards/fi/k-05.json',261,[('on suljettu sunnuntaisin','on suljettuna sunnuntaisin')],Z+'; kartītē violetais vārds paliek „suljettu…”')
add('courses/es/cards/fi/k-07.json',2492,[('’raskas’, vaikea:','’raskas, vaikea’:')],Q)
Y='KTS: „kirjoittaa ylös” ir sarunvaloda (ark.), rakstu valodā „kirjoittaa muistiin”'
T='„tulla tekemään” nākotnes kalks; KTS: „Tulen käsittelemään” — paremmin: „Käsittelen”'
for k,n,r,w in (('04',324,[('(kirjoittaa ylös)','(kirjoittaa muistiin)')],Y),('04',522,[('Appeni kokkaa','Appeni laittaa ruokaa')],'KTS: kokata ir sarunvaloda (ark.)'),
('09',309,[('_liikkuva_ tai liikuteltava','_liikkuvaa_ tai liikuteltavaa')],P),('09',359,[('_ahkera_','_ahkeraa_'),('_työläs_ eli paljon vaivaa vaativa','_työlästä_ eli paljon vaivaa vaativaa')],P),
('09',461,[('tyhjä ja _autio_','tyhjää ja _autiota_'),('_murtama_ ja onneton','_murtamaa_ ja onnetonta')],P),('11',580,[('”_vesitiivis_” eli sellainen, jonka','”_vesitiivis_” eli sellaista, jonka')],P),
('12',2,[('eli kyvyiltään vaatimaton.','eli kyvyiltään vaatimatonta.')],P),('12',10,[('rajaton netti','rajaton internetyhteys')],N),('13',401,[('netissä','internetissä')],N),
('13',461,[('”_rauhallinen_”, väkivallaton,','”_rauhallinen_, väkivallaton”,')],Q),('14',257,[('”_osittainen_”, ei koko,','”_osittainen_, ei koko”,'),('”_puolueellinen_”, toista osapuolta suosiva.','”_puolueellinen_, toista osapuolta suosiva”.')],Q),
('14',410,[('”_äkillinen_”, odottamaton,','”_äkillinen_, odottamaton”,'),('”_töykeä_”, epäystävällinen.','”_töykeä_, epäystävällinen”.')],Q),('14',648,[('”_alkuperäinen_”, aivan alussa oleva.','”_alkuperäinen_, aivan alussa oleva”.')],Q),
('16',206,[('palvelu tulee maksamaan','palvelu maksaa')],T),('17',206,[('_jääkylmä_ tai jäätynyt','_jääkylmää_ tai jäätynyttä')],P),('17',478,[('usein _loistava_','usein _loistavaa_')],P),
('20',707,[('netistä','internetistä')],N),('21',190,[('’_niukka_’, juuri ja juuri riittävä.','’_niukka_, juuri ja juuri riittävä’.')],Q),('29',243,[('on _suljettu_ sunnuntaisin','on _suljettuna_ sunnuntaisin')],Z),
('30',137,[('(netti, puhelin)','(internet, puhelin)')],N),('30',274,[('mitä tulee tapahtumaan','mitä tapahtuu')],T)):add(S+k+'.txt',n,r,w)
# Meksika: tie paši teksti (bez krāsām) + savi
U=[(a,b,w) for f,n,a,b,w in list(o) if f.startswith('courses/es')]
cl=lambda s:re.sub(r'^(?:[@XECTI] |"(?:lv|meaning|example|translation)": )','',re.sub('[*_]','',s)).strip().strip(',').strip('"')
import difflib
for f in ('courses/es/variants/mx/nozimes/fi.json','courses/es/variants/mx/teksti/fi.json','courses/es/variants/mx/akcenti/fi.json'):
    L=open(E+f,encoding='utf-8').read().split('\n')
    R=[]
    for a,b,w in U:
        x,y=cl(a),cl(b)
        for part in ([x],[y]),:
            pass
        sm=difflib.SequenceMatcher(None,x,y,autojunk=False);ops=[q for q in sm.get_opcodes() if q[0]!='equal']
        i=max(0,ops[0][1]-22);j=min(len(x),ops[-1][2]+10);R.append((x[i:j],y[i:len(y)-(len(x)-j)],w))
    for n,s in enumerate(L,1):
        r=[(x,y,w) for x,y,w in R if x in s]
        if r and (f,n) not in done:add(f,n,[(x,y) for x,y,_ in r[:1]],r[0][2])
M='courses/es/variants/mx/nozimes/fi.json'
for n,r,w in ((25383,[('(kirjoittaa ylös)','(kirjoittaa muistiin)')],Y),(131593,[('netistä','internetistä')],N),(62185,[('on suljettu talvella','on suljettuna talvella')],Z)):
    if (M,n) not in done:add(M,n,r,w)
if __name__=='__main__':
    o.sort(key=lambda x:(x[0],x[1]))
    open('fi/citi-ieteikumi.tsv','w').write(''.join('\t'.join(map(str,x))+'\n' for x in o))
    import collections;print(len(o),collections.Counter('vācu' if x[0][:4]=='data' else 'Meksikas' if '/mx/' in x[0] else 'spāņu' for x in o))
    for x in o:
        if '/mx/' in x[0] or 'cards/fi' in x[0]:print(x[1],x[2][:200],'\n   →',x[3][:200])
