"""Tās pašas kļūdas spāņu un Meksikas kursā → hu/citi-ieteikumi.tsv (fails, rinda, bija, ir, iemesls)"""
import json,re
E='/home/claude/w/es/courses/es/';o=[]
AZ='Pirms spāņu vārda a/az liek pēc izrunas (h neizrunā), kā citur kursā'
def add(f,n,r,w,js=0):
    s=open(E+f,encoding='utf-8').read().split('\n')[n-1];b=s
    for x,y in r:assert x in b,(f,n,x,s);b=b.replace(x,y)
    o.append('\t'.join([f,str(n),s.strip(),b.strip(),w]))
C='cards/nozimes/tulk/hu/'
MT='Ungāru Zinātņu akadēmijas pareizrakstības lapa: '
add(C+'k-15.txt',393,[('élő _lény_','_élőlény_')],MT+'élőlény (kopā)')
add(C+'k-19.txt',785,[('_élénk_ piros','_élénkpiros_')],MT+'élénkpiros (kopā)')
add(C+'k-30.txt',316,[('ésszerű = Ésszerű','észszerű = Észszerű')],MT+'észszerű')
add(C+'k-30.txt',321,[('ésszerűen','észszerűen')],MT+'észszerű')
add(C+'paraugs.txt',47,[('A *hace mucho','Az *hace mucho')],AZ)
add(C+'paraugs.txt',106,[('a *hacer cuentas*','az *hacer cuentas*')],AZ)
add(C+'paraugs.txt',139,[('A *He tenido','Az *He tenido')],AZ)
add(C+'k-20.txt',175,[('A „hablar”','Az „hablar”')],AZ)
add(C+'k-26.txt',327,[('a *usar*','az *usar*')],AZ)
add(C+'k-14.txt',625,[('az *hueso*','a *hueso*')],AZ+': hue- sākas ar līdzskani (a hueco)')
add(C+'k-23.txt',189,[('az *huésped*','a *huésped*')],AZ+': hue- sākas ar līdzskani (a hueco)')
add(C+'k-23.txt',190,[('az *huésped*','a *huésped*')],AZ+': hue- sākas ar līdzskani (a hueco)')
L='lessons/i18n/hu.json'
add(L,2429,[('A *hay*','Az *hay*')],AZ)
G='el/la conserje = gondnok (paša spāņu kursa vārds b1:3503, PONS Hausmeister); takarító ir apkopējs (la limpiadora)'
for n,r in((365,[('az iskolai takarító','az iskolai gondnok')]),(507,[('az iskolai takarítónő','az iskolai gondnok (nő)')]),(274,[('takarítónőnek','gondnoknak')]),(911,[('segíteni a takarítónőnek','segíteni a gondnoknak')]),(2083,[('a takarító?','a gondnok?')]),(2233,[('takarítónőnek','gondnoknak')]),(2325,[('takarítónőnek','gondnoknak (nő)')]),(2928,[('A takarítónő ','A gondnok ')]),(3186,[('takarítónak','gondnoknak')])):add(L,n,r,G)
add(L,941,[('a fát?','a tűzifát?')],'la leña šajā nodarbībā ir tűzifa (malka), nevis fa (koks)')
T='variants/mx/teksti/hu.json'
for n,r in((17,[('a en la tarde jel','az en la tarde jel'),('a en elöl','az en elöl')]),(92,[('"A ustedes','"Az ustedes')]),(192,[('"A ustedes','"Az ustedes')]),(312,[('a en la mañana jel','az en la mañana jel'),('a en elöl','az en elöl')]),(1149,[('"A acostado','"Az acostado')]),(1172,[('a en la noche jel','az en la noche jel'),('A napszakot a en','A napszakot az en')]),(1177,[('a en elöl','az en elöl')]),(2139,[('a agarrar','az agarrar')])):add(T,n,r,AZ)
s=open(E+T).read().split('\n')
N='variants/mx/nozimes/hu.json'
for n,r in((4453,[('"A en la noche','"Az en la noche')]),(66079,[('a el permanente','az el permanente')]),(95378,[('a escándalo','az escándalo')]),(101757,[('"A incapacidad','"Az incapacidad')]),(162256,[('"A engrapar','"Az engrapar')]),(31924,[('"A hay tráfico','"Az hay tráfico')])):add(N,n,r,AZ)
for i,q in enumerate(open(E+N).read().split('\n'),1):
    for x,y in(('A „hablar”','Az „hablar”'),('a hacer cuentas jelent','az hacer cuentas jelent'),('a usar igéről','az usar igéről'),('élénk piros','élénkpiros'),('az huésped','a huésped'),('az hueso szó','a hueso szó'),('élő lény','élőlény'),('A He tenido','Az He tenido'),('A hace mucho','Az hace mucho'),('ésszerű = Ésszerű','')):
        if x in q:add(N,i,[(x,y)],'Tas pats Meksikas kursā')
    if re.search('[éÉ]sszerű',q):add(N,i,[(z,z[0]+'sz'+z[1:]) if 0 else (z,z.replace('sszer','szszer')) for z in set(re.findall('[éÉ]sszerű',q))],'Tas pats Meksikas kursā: '+MT+'észszerű')
# teksti: arī „a en elöljárószó”
H={x.split('\t')[0]+':'+x.split('\t')[1] for x in o}
for q in open('/home/claude/w/kt/hu/vard2b.tsv',encoding='utf-8'):
    v,a,b,w=q.rstrip('\n').split('\t')
    if not w.startswith('JAUNA.'):continue
    f,n=v.rsplit(':',1);t=open(E+f,encoding='utf-8').read().split('\n')[int(n)-1].strip();assert t.rstrip(',')==a.strip().rstrip(','),(v,t,a);assert v not in H
    if t.endswith(',') and not b.strip().endswith(','):b=b.strip()+','
    o.append('\t'.join([f,n,t,b.strip(),w[7:]+'. Atrada 2. palīgs']))
o.sort(key=lambda x:(x.split('\t')[0],int(x.split('\t')[1])))
open('hu/citi-ieteikumi.tsv','w').write('\n'.join(o)+'\n');print(len(o));print('\n'.join(re.sub(r'\t',' | ',x)[:330] for x in o))
