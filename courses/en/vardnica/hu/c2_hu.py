"""Claude 2. kārta: izvērtētie palīgu ieteikumi un paša atradumi (kopā/šķirti pret helyesiras.mta.hu)"""
import collections,json,sys
T='/home/claude/de-lv-app/courses/en/cards/tulk/hu/'
M='Ungāru Zinātņu akadēmijas pareizrakstības lapa (helyesiras.mta.hu, AkH 12) dod tikai'
P=[('k-04',378,[('_hatszámjegyű_','_hat számjegyű_')],M+' „hat számjegyű”: skaitļa vārdu no salikteņa (szám+jegy) raksta šķirti. Apšaubīja 1. palīgs'),
('k-05',59,[('_Másold_ át','_Másold át_')],'Krāsojums: átmásol (pārkopēt) ir viens darbības vārds, tāpēc krāsainas ir abas daļas, kā citās kartītēs. Atrada 2. palīgs'),
('k-06',75,[('_válogatta_ szét','_válogatta szét_')],'Krāsojums: szétválogat (sašķirot) ir viens darbības vārds, tāpēc krāsainas ir abas daļas. Atrada 2. palīgs'),
('k-07',169,[('több részes','többrészes')],M+' „többrészes” (kopā). Atrada Claude'),
('k-09',508,[('nem csak','nemcsak')],'Saiklis „nemcsak … hanem” (ne tikai … bet) rakstāms kopā; tā arī visur citur kursā; helyesiras.mta.hu un Vikivārdnīca: nemcsak. Atrada Claude'),
('k-10',461,[('élő _lény_','_élőlény_')],M+' „élőlény” (dzīva būtne, kopā); k-10:469 jau tā ir. Atrada Claude'),
('k-11',267,[('ott hagy =','otthagy =')],'„Atstāt” ir otthagy, viens vārds (HuWN: otthagy = nem visz magával; Hunspell); šķirti „ott hagy” nozīmē „tur atstāj”. Atrada 2. palīgs'),
('k-13',173,[('„kimegy a','„kiment a')],'*be out of fashion* ir stāvoklis „vairs nav modē” = kiment a divatból; „kimegy” būtu „iziet no modes” (*go out of fashion*). Atrada 2. palīgs'),
('k-14',739,[('szeretném mindannyiuknak megköszönni','szeretnék mindannyiuknak köszönetet mondani')],'megköszön prasa papildinātāju (par ko pateicas), teikums bija aprauts; *thank you all* = köszönetet mond (HuWN, Vikivārdnīca). Atrada 2. palīgs'),
('k-15',105,[('az előre _hajol_','az _előrehajol_')],M+' „előrehajol” (kopā). Atrada 2. palīgs'),
('k-15',111,[('Előre _hajolt_','_Előrehajolt_')],M+' „előrehajol” (kopā). Atrada 2. palīgs'),
('k-17',174,[('ésszerű','észszerű')],'helyesiras.mta.hu: „ésszerű” nepareizi, pareizi „észszerű” (AkH 12); citur kursā jau pareizi. Atrada abi palīgi'),
('k-18',577,[('kész áru','készáru')],M+' „készáru” (gatavā prece, kopā); HuWN: készáru. Atrada Claude'),
('k-22',636,[('_felsővezetők_','_felső vezetők_')],M+' „felső vezető” (šķirti); Hunspell kopā rakstīto nepazīst, tā raksta tikai prese. Atrada Claude'),
('us-k-17',24,[('_élénk_ piros','_élénkpiros_')],M+' „élénkpiros” (kopā); k-04:615 jau tā ir. Atrada Claude')]
N={1497:('az iskolai gondnok','*caretaker* = gondnok (HuWN, Vikivārdnīca; PONS: Hausmeister); takarító ir apkopējs, *cleaner*. Atrada 1. palīgs'),
1498:('az iskolai gondnok (nő)','Tas pats: gondnok. Atrada 1. palīgs'),1700:('Hová megy a gondnok?','Tas pats: gondnok. Atrada 1. palīgs'),
1926:('Hová teszed a tűzifát?','*firewood* šajā nodarbībā ir tűzifa (malka), nevis fa (koks). Atrada 2. palīgs')}
R=[('k-17',140,'nagyfokú','nagy fokú','helyesiras.mta.hu atļauj abus; agrāk izlemts „nagyfokú”. Ieteica 1. palīgs'),
('k-06',76,'ilyen fajta','ilyenfajta','helyesiras.mta.hu atļauj abus. Ieteica 2. palīgs'),
('k-22',267,'Minden nap','Mindennap','helyesiras.mta.hu atļauj abus. Ieteica 2. palīgs'),
('k-07',224,'megvendégeli egy barátját ebédre','megvendégeli egy barátját ebéddel','avota, kas aizliegtu -ra/-re, nav. Ieteica 2. palīgs'),
('k-07',228,'Megvendégelt minket fagylaltra','Megvendégelt minket fagylalttal','avota, kas aizliegtu -ra/-re, nav. Ieteica 2. palīgs'),
('k-20',388,'A két jelentésben közös gondolat','A két jelentésben a közös gondolat','teikums ir pareizs: „abām nozīmēm kopīgā doma”. Ieteica 2. palīgs'),
('nod',1846,'macska','a macska','tas pats latviešu teksts „kaķis” der arī skaņu lapas vārdam *cat* bez artikula; mainot, tur būtu lieks artikuls. Ieteica abi palīgi')]
if __name__=='__main__':
    by=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');s=L[n-1];b=s;h=next(x for x in reversed(L[:n]) if x[:2]=='@ ')[2:].split(' | ')[0]
        for x,y in r:assert s.count(x)==1,(f,n,x,s);b=b.replace(x,y,1)
        by[f].append('\t'.join([h,'A',s,b,w]))
    for f,v in by.items():open(f'kt/hu/claude2/{f}.tsv','w').write('\n'.join(v)+'\n')
    sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
    d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/hu.json'));I={i:(t,en) for i,t,(n,en) in L.order()}
    open('kt/hu/claude2-nod.tsv','w').write(''.join('\t'.join([str(i),d[L.key(I[i][0])],b,w])+'\n' for i,(b,w) in sorted(N.items())))
    open('kt/hu/noraiditie.tsv','w').write(''.join('\t'.join([f,str(n),'A','X '+a,'X '+b,w])+'\n' for f,n,a,b,w in R))
