import glob,os,collections
K='kt/sk/';T='/home/claude/de-lv-app/courses/en/cards/tulk/sk/'
KR='Kultúra slova 4/2011 (JÚĽŠ SAV): normā (kodificēts) ir „škatuľa”, „krabica” nav; tas saskan ar SNK datubāzes atzīmi *; pārējās kartītēs jau ir „škatuľa”'
O=collections.OrderedDict();nor=[]
REJ={'penny':'Noraidīts: vienskaitlim „penca” avota nav, bet teikuma „sto pencí” lieto slovāku prese (podnikam.sk: „100 pencí”); „penny = … pencí” sajauktu divas formas vienā rindā. Pēc lietotāja noteikuma atstāj un pieraksta kā neapstiprinātu'}
for d in('claude1','vard1'):
    for p in sorted(glob.glob(K+d+'/*.tsv')):
        f=os.path.basename(p)[:-4]
        for s in open(p):
            x=s.rstrip('\n').split('\t');k=x[0]
            if d=='vard1' and k in REJ:nor.append(f'{f}\t'+'\t'.join(x[:4])+'\t'+REJ[k]);continue
            if k in('cartoon','out of') and d=='vard1':x[4]=KR+(('; pirms „šk” prievārds „zo”') if k=='out of' else '')
            if k=='ash':x[4]='„kozub” ir neitrālais slovāku vārds, un kursā citur jau ir „kozub” (k-06, k-18); „krb” SNK datubāzē ar atzīmi *, valodnieku rakstā (Musilová, korpus.cz, pēc Pisárčikovej 2011) saukts par sarunvalodas vārdu. Nozīme: slovāku WordNet un angļu Vikivārdnīca'
            if k=='torch':x[4]='„pochodňa” nav ne SNK datubāzē, ne Hunspell; pareizi „pochodeň” (SNK, Hunspell, poļu Vikivārdnīca pochodnia → pochodeň, prese: noviny.sk un teraz.sk „olympijská pochodeň”)'
            assert (f,x[2]) not in O;O[f,x[2]]=x
a='X Hlavná myšlienka: *box* je _škatuľa_ alebo _krabica_. Z jej hranatého tvaru pochádza aj _lóža_ v divadle a _políčko_ vo formulári.'
O['k-04',a]=['box','B',a,a.replace(' alebo _krabica_',''),KR+'; virsrakstā ir tikai „Škatuľa” (Claude)']
by=collections.defaultdict(list)
for (f,_),x in O.items():by[f].append('\t'.join(x))
for f,v in by.items():open(K+f'vard1f/{f}.tsv','w').write('\n'.join(v)+'\n')
open(K+'noraiditie.tsv','w').write('\n'.join(nor)+'\n')
open(K+'vard1f-nod.tsv','w').write('1947\thodiny\thodinky, hodiny\tTā pati latviešu atslēga „pulkstenis” ir „the watch” (21. lekcija, to izņem no kabatas) un „clock” (izrunas lapa). WordNet: hodinky = watch, hodiny = clock; tāpēc vajag abus vārdus (1. palīgs ieteica tikai „hodinky”, Claude pārrakstīja, jo „clock” tad būtu nepareizi)\n1365\tKto je zdravý, kto smie pracovať?\tKto je zdravý a kto smie pracovať?\tangliski „Who is healthy and who may work?”: „and” bija izlaists\n')
print(len(O),len(nor))
for (f,o),x in O.items():
    for p in glob.glob(T+'*.txt'):
        g=os.path.basename(p)[:-4]
        if g!=f and o in open(p).read().split('\n'):print('ARĪ',g,o[:100])
