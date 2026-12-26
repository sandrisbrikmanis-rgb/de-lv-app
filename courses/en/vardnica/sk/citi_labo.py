"""37 vietas: vecais → jaunais; argumenti: mape, 'visi' vai 'vacu'"""
import sys,re
D='data/sk/';N='courses/es/cards/nozimes/tulk/sk/';C='courses/es/cards/sk/';M='courses/es/variants/mx/'
P=[(D+'a1.js','znamená súrodenci, t. j. bratia a sestry','znamená súrodencov, t. j. bratov a sestry'),
(D+'a1.js','znamená starí rodičia — stará mama a starý otec spolu','znamená starých rodičov — starú mamu a starého otca spolu'),
(D+'a1.js','znamená ona (sie ist), v množnom čísle oni alebo ony (sie sind)','znamená „ona“ (sie ist), v množnom čísle „oni“ alebo „ony“ (sie sind)'),
(D+'a2.js','znamená die Bande banda (skupina zločincov)','znamená die Bande bandu (skupinu zločincov)'),
(D+'a2.js','die Kleinen znamená maličkí, deti','die Kleinen znamená maličkých, deti'),
(D+'a2.js','Natierame stenu na bielo.','Natierame stenu nabielo.'),(D+'a2.js','Lakuje si nechty na červeno.','Lakuje si nechty načerveno.'),
(D+'b1.js','znamená veľa, kopa: ein','znamená veľa, kopu: ein'),(D+'b1.js','ktoré znamená strava.','ktoré znamená stravu.'),
(D+'b1.js','die Spritze znamená injekčná striekačka','die Spritze znamená injekčnú striekačku'),(D+'b1.js','vymaľujeme kuchyňu na bielo','vymaľujeme kuchyňu nabielo'),
(D+'b2.js','predložte dokumentáciu do piatku','predložte dokumentáciu do piatka'),
(N+'k-11.txt','znamená sloboda prejavu','znamená slobodu prejavu'),(N+'k-13.txt','o oblohe znamená _zamračená_','o oblohe znamená „_zamračená_“'),
(N+'k-16.txt','znamená veselá, smiešna','znamená „veselá“, „smiešna“'),(N+'k-17.txt','znamená pevnina','znamená pevninu'),(N+'k-17.txt','vždy to znamená _sama_','vždy to znamená „_sama_“'),
(N+'k-18.txt','znamená dôvod, pravda alebo rozum','znamená dôvod, pravdu alebo rozum'),(N+'k-23.txt','znamená _chlapík_ len','znamená _chlapíka_ len'),(N+'k-25.txt','znamená _zástupca_:','znamená _zástupcu_:'),
(N+'k-27.txt','von: klíčok zo zeme','von: klíček zo zeme'),(N+'k-27.txt','sa objaví klíčok alebo','sa objaví klíček alebo'),
(N+'k-03.txt','C krb; komín = V zime si zakúrime v krbe.','C kozub; komín = V zime si zakúrime v kozube.'),(N+'k-07.txt','izba neupratená','izba neuprataná'),
(N+'k-01.txt','dvere na zeleno','dvere nazeleno'),(N+'k-01.txt','dvere na modro','dvere namodro'),
(C+'k-12.json','znamená predavač v obchode','znamená predavača v obchode'),(C+'k-21.json','znamená opilec.','znamená opilca.'),
(C+'k-01.json','Polož krabicu na','Polož škatuľu na'),(C+'k-01.json','v krabici, en','v škatuli, en'),(C+'k-01.json','Od pondelka do piatku','Od pondelka do piatka'),
(C+'k-14.json','Krabica obsahuje','Škatuľa obsahuje'),(C+'k-19.json','zviazal krabicu','zviazal škatuľu'),
('courses/es/lang/sk/labojumi.tsv','b1:1454\tkrb • komín\t','b1:1454\tkozub • komín\t'),
(M+'nozimes-darbs/tulk/sk/1.txt','znamená _kopa_ alebo _hromada_','znamená _kopu_ alebo _hromadu_'),(M+'teksti/sk.json','v peci alebo v krbe','v peci alebo v kozube'),(M+'teksti/sk.json','znamená ocko, otec (hovorovo)','znamená ocka, otca (hovorovo)')]
if __name__=='__main__':
    R=sys.argv[1]+'/';print(len(P))
    for f,a,b in P:
        if sys.argv[2]=='vacu' and not f.startswith('data'):continue
        t=open(R+f,encoding='utf-8',newline='').read();n=t.count(a);assert n==1,(f,a,n)
        open(R+f,'w',encoding='utf-8',newline='').write(t.replace(a,b))
    print('gatavs')
