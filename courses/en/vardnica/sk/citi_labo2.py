"""vēl 7 vietas (lietotāja jā 2026-12-26 21:49)"""
import sys
N='courses/es/cards/nozimes/tulk/sk/'
P=[('data/sk/sentences.js','veci do krabíc!','veci do škatúľ!'),('courses/es/lang/sk/teikumi.tsv','veci do krabíc!','veci do škatúľ!'),
(N+'k-25.txt','a *profesor* – _zástupca_ alebo asistent.','a *profesor* – _zástupcu_ alebo asistenta.'),
(N+'k-14.txt','_príkry_ človek, hlas alebo tón.','_príkry_ (o človeku, hlase alebo tóne).'),
(N+'k-03.txt','teda tretia mocnina.','teda tretiu mocninu.'),(N+'k-04.txt','znamená príbuzný „_z manželovej','znamená „_z manželovej'),
('courses/es/cards/sk/k-05.json','Oddeľ biele prádlo.','Oddeľ bielu bielizeň.')]
R=sys.argv[1]+'/'
for f,a,b in P:
    if sys.argv[2]=='vacu' and not f.startswith('data'):continue
    t=open(R+f,encoding='utf-8',newline='').read();assert t.count(a)==1,(f,a,t.count(a));open(R+f,'w',encoding='utf-8',newline='').write(t.replace(a,b));print(f)
