"""Tās pašas kļūdas (lieks komats pirms palīgteikuma) spāņu un Meksikas kursā → da/citi-ieteikumi.tsv (fails, rinda, bija, ir, iemesls)"""
import re,citi_da as C
E=C.E;W='Kartītes rakstītas bez „startkomma”; Dansk Sprognævn: princips visā tekstā vienāds, komats pirms palīgteikuma lieks'
ES='01:21 01:135 01:183 01:203 01:319 02:338 02:372 02:628 02:764 03:133 05:33 05:780 06:734 10:16 10:423 11:49 11:134 11:219 11:223 11:361 11:798 13:83 13:373 19:540 22:679 23:270 26:373 27:66 27:372'.split()
MX=[79,1060,1283,10029,13716,15563,36272,49679,67591,67769,72858,83837,128137,145675,168466]
o=[]
def add(f,n):
    s=open(E+f,encoding='utf-8').read().split('\n')[n-1]
    M=list(re.finditer(r',(_?)( _?)(mens|selv om|selvom|når|fordi|så man ikke)\b',s))
    if len(M)!=1:print('?',f,n,s.strip(),len(M));return
    m=M[0];b=s[:m.start()]+m[1]+s[m.start()+1+len(m[1]):];o.append((f,str(n),s.strip(),b.strip(),W))
for x in ES:k,n=x.split(':');add(f'courses/es/cards/nozimes/tulk/da/k-{k}.txt',int(n))
for n in MX:add('courses/es/variants/mx/nozimes/da.json',n)
open('da/citi-ieteikumi.tsv','w',encoding='utf-8').write('\n'.join('\t'.join(x) for x in o)+'\n');print(len(o))
import json
L2=[]
def ed(f,n,x,y,w):
    s=open(E+f,encoding='utf-8').read().split('\n')[n-1];assert s.count(x)==1,(f,n,x,s);L2.append((f,str(n),s.strip(),s.replace(x,y).strip(),w))
K='courses/es/cards/nozimes/tulk/da/k-';M='courses/es/variants/mx/nozimes/da.json';Tk='courses/es/variants/mx/teksti/da.json';I='courses/es/lessons/i18n/da.json'
B='„betyder ikke at …” lasās kā „nenozīmē …”, bet domāts „nozīmē ne-”'
ed(K+'09.txt',660,'betyder ikke at røbe noget','betyder at man ikke røber noget',B);ed(M,59906,'betyder ikke at røbe noget','betyder at man ikke røber noget',B)
ed(K+'24.txt',591,'betyder det ikke at kunne _fordrage_','betyder det »ikke at kunne _fordrage_«',B+'; pēdiņas kā tajā pašā kartītē, 580. rindā')
ed(K+'21.txt',104,'_tilbage_, så','_tilbage_ så',W);ed(M,112333,'ser, fordi','ser fordi',W);ed(M,154195,'guardar, selvom','guardar selvom',W)
ed(Tk,89,'regalo), mens','regalo) mens',W);ed(Tk,2023,'en, der er','en der er',W)
V='Vācu kursā teksts ir AR „startkomma”; Dansk Sprognævn: princips visā tekstā vienāds, te komata trūkst'
for f,n,x,y in (('a1',30012,'den tid man','den tid, man'),('a2',8477,'altså en der arbejder','altså en, der arbejder'),('a2',26495,'stedet hvor man','stedet, hvor man'),('a2',31723,'noget man når','noget, man når'),('a2',35825,'både om at noget afgiver en lugt (lugte, dufte) og','både om, at noget afgiver en lugt (lugte, dufte), og'),('b1',51471,'et sted hvor nogen','et sted, hvor nogen'),('b2',19556,'noget der tilføjes','noget, der tilføjes')):ed('data/da/'+f+'.js',n,x,y,V)
R='Bez akcenta „der” lasās kā attieksmes vietniekvārds („vēstule, kas ir īsa”); norādāmais „tur” = dér, kā jau izlabots angļu kursa nodarbībās'
ed(I,2464,'skolepige der, dette vindue, de knive der','skolepige dér, dette vindue, de knive dér',R)
for n,x,y in ((212,'viskelædere der','viskelædere dér'),(428,'brev der er','brev dér er'),(438,'bog der er','bog dér er'),(2989,'blyant der fra','blyant dér fra'),(1187,'viskelæder der','viskelæder dér'),(2600,'breve der er','breve dér er'),(3251,'skål der er','skål dér er')):ed(I,n,x,y,R)
ed('data/da/courseLessons.js',851,'blyant der fra','blyant dér fra',R)
o+=L2;open('da/citi-ieteikumi.tsv','w',encoding='utf-8').write('\n'.join('\t'.join(x) for x in o)+'\n')
import collections;print(len(o),collections.Counter('vācu' if x[0].startswith('data') else 'Meksika' if '/mx/' in x[0] else 'spāņu nodarbības' if 'lessons' in x[0] else 'spāņu kartītes' for x in o))
