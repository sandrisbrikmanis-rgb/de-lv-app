import glob,os,json,collections
T='/home/claude/de-lv-app/courses/en/cards/tulk/et/';K='kt/et/'
FL={os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(T+'*.txt')}
O=collections.OrderedDict();src=collections.Counter()
def head(f,i):return next(FL[f][k][2:].split(' | ')[0] for k in range(i,-1,-1) if FL[f][k][:2]=='@ ')
for d in('claude1','vard1'):
    for p in sorted(glob.glob(K+d+'/*.tsv')):
        f=os.path.basename(p)[:-4]
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if d=='vard1' and x[2].startswith('C möödasõidutee'):continue
            assert x[2] in FL[f],(f,x[2]);assert (f,x[2]) not in O,(f,x);O[f,x[2]]=x;src[d]+=1
def c(f,n,pairs,why,ab='A'):
    old=FL[f][n-1];new=old
    assert (f,old) not in O,(f,n)
    for a,b in pairs:assert a in new,(f,n,a,new);new=new.replace(a,b)
    O[f,old]=[head(f,n-1),ab,old,new,why];src['claude2']+=1
c('k-20',335,[('möödasõidutee (püsiv) = Sõida möödasõiduteed','ümbersõidutee (püsiv) = Sõida ümbersõiduteed')],'Sõnaveeb: „möödasõidutee“ nav; „ümbersõidutee“ = tee ümbersõiduks, arī satiksmes novadīšanai no pilsētas (1. palīgs ieteica „ümbersõit“, Claude pārrakstīja)','B')
P='Sõnaveeb: „prahtima“ = tikai kuģi nomāt jūras pārvadājumam; „rentima“ = tasu eest kasutada võtma. Kartītē ir lidmašīna un laiva uz nedēļu'
c('k-22',120,[('Prahtima','Rentima (lennukit, laeva)')],P);c('k-22',121,[('laeva _prahtida_','laeva „_rentima_“')],P);c('k-22',124,[('_prahtis_','_rentis_')],P);c('k-22',126,[('_prahtida_','_rentida_')],P);c('k-22',132,[('_prahtimisest_','_rentimisest_')],P)
n0=next(i for i,s in enumerate(FL['us-k-22'],1) if s.startswith('@ charter'));c('us-k-22',n0,[('Prahtima','Rentima (lennukit, laeva)')],P)
c('us-k-15',19,[('C tagasilugemine, aja mahalugemine = Uue aasta saabumiseni on alanud aja mahalugemine.','C stardiloendus, pöördloendus = On alanud stardiloendus uue aastani.')],'Sõnaveeb: „tagasilugemine“ ir tikai aviācijas termins ar citu nozīmi, „mahalugemine“ nav; „stardiloendus“ = skaitīšana atpakaļ līdz nullei, kas iezīmē notikumu („stardiloendus katastroofini“)')
os.makedirs(K+'vard1f',exist_ok=True)
for f in FL:
    r=[v for (g,_),v in O.items() if g==f]
    if r:open(K+f'vard1f/{f}.tsv','w').write('\n'.join('\t'.join(x) for x in r)+'\n')
print(len(O),src)
for (f,o),x in O.items():
    for g,L in FL.items():
        if g!=f and o in L and (g,o) not in O:print('ARĪ',g,o[:120])
