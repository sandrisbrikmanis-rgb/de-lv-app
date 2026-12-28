"""Claude 2. kārta: izvērtētās 2. palīga atzīmes"""
KM='Kartītes rakstītas bez „startkomma” (kursa noteikums). Dansk Sprognævn (Kommaregler): princips visā tekstā vienāds; komats pirms palīgteikuma lieks. Atrada 2. palīgs'
P=[(f,n,[(a,b)],KM) for f,n,a,b in [
('k-04',67,'*, så man ikke','* så man ikke'),('k-04',138,'_dukke sig_, så','_dukke sig_ så'),('k-04',270,'med, _hvis nu_','med _hvis nu_'),
('k-07',66,'of«, selv om','of« selv om'),('k-07',336,'selskab_, så','selskab_ så'),('k-07',491,'diet«, selv om','diet« selv om'),('k-09',101,'ental, selv om','ental selv om'),
('k-09',780,'agree«, selv om','agree« selv om'),('k-11',552,'på, du ikke','på du ikke'),('us-k-11',61,'på, du ikke','på du ikke'),('k-15',507,'_beskæftiget_, så','_beskæftiget_ så'),
('k-19',699,'_fast_, så','_fast_ så'),('k-20',580,'_distrahere_, så','_distrahere_ så')]]
P+=[('k-06',546,[('_forsigtig_, så','_forsigtig_ så'),('_omhyggelig_, når','_omhyggelig_ når')],KM)]
P+=[('k-05',None,[('*Small* om et menneske betyder snarere spinkel eller et barn der stadig er lille.','*Small* bruges snarere om en spinkel person eller om et barn der stadig er lille.')],'„betyder spinkel eller et barn” savieno īpašības vārdu ar lietvārdu; *small* nenozīmē „bērns”, tā saka par bērnu. Atrada 2. palīgs'),
('k-06',None,[('betyder ikke at lade noget gå tabt','betyder at man ikke lader noget gå tabt')],'„betyder ikke at …” lasās kā „nenozīmē …”, tas ir, pretēji; noliegums jāliek palīgteikumā. Atrada 2. palīgs')]
N={}
R=[]
T='/home/claude/de-lv-app/courses/en/cards/tulk/da/'
Q=[]
for f,n,r,w in P:
    if n is None:
        L=open(T+f+'.txt').read().split('\n');i=[k for k,s in enumerate(L,1) if r[0][0] in s];assert len(i)==1,(f,r,i);n=i[0]
    Q.append((f,n,r,w))
P=Q
