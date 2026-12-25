import re,collections
R='/home/claude/es/';N=collections.OrderedDict()
for s in open('/home/claude/w/nn/citi-kursi.tsv'):
    k,K,f,i,_=s.split('\t',4)
    N.setdefault((f,int(i)),K)
SUB=[(r'(ei|Ei) bustadannonse','ein bustadannonse'),(r'\bspisst\b','spist'),
 (r'(Dette) halskjedet er veldig fint','Denne halskjeda er veldig fin'),(r'halskjedet er øydelagd','halskjeda er øydelagd'),(r'\beit (_?)(halskjede|gullkjede|sølvkjede|kjede)\b',r'ei \1\2'),
 (r'\bNeglelakk',r'Naglelakk'),(r'neglelakk','naglelakk'),
 (r'\bneglen, neglene','naglen, neglene'),(r'\bneglen\b','naglen'),(r'\bNeglar\b','Negler'),(r'\bneglar\b','negler'),(r'(?<![A-Za-z])negl\b','nagl'),(r'fingernegl\b','fingernagl'),
 (r'kjøleg\b','kjølig'),(r'Kelnarane','Kelnerane'),(r'Kelnaren','Kelneren'),(r'\bkelnar\b','kelner'),
 (r'\bopptreden;','framføring;'),(r'Opptredenen','Framføringa'),(r'veloppdragen','veloppseda'),
 (r'\bcapsen\b','kapsen'),(r'\bcaps\b','kaps'),(r'(?<=[\t"])såle(?=[\t"])','sole'),(r'(?<=[\t"])skjele(?=[\t"])','skjegle'),(r'\bfure • rynke','fòr • rynke'),
 (r'grusam • forferdeleg','gruseleg • forferdeleg'),(r'grusam • brutal','brutal • hjartelaus'),
 (r'Peikepronomena','Peikeorda'),(r'peikepronomena','peikeorda'),(r'Peikepronomen','Peikeord'),(r'peikepronomen','peikeord')]
o=[];C=collections.Counter()
for f in dict.fromkeys(x for x,_ in N):
    p=R+(f if f[:4]=='data' else 'courses/es/'+f);L=open(p,newline='').read().split('\n')
    for (g,i),K in N.items():
        if g!=f:continue
        a=b=L[i-1]
        for x,y in SUB:b=re.sub(x,y,b)
        if a==b:print('NEMAINĪTS',f,i,a[:90]);continue
        L[i-1]=b;C[K]+=1;o.append('\t'.join([K,f,str(i),a.strip().replace('\t',' ¦ '),b.strip().replace('\t',' ¦ ')]))
    open(p,'w',newline='').write('\n'.join(L))
open('/home/claude/w/nn/citi-labojumi.tsv','w').write('\n'.join(o)+'\n');print(C,len(o))
for x in o:print(x.split('\t',1)[1][:420])
