"""Claude 1. kārtas labojumi (automātiskās pārbaudes): kt/bg/claude1/*.tsv un claude1-nod.tsv"""
import os,collections
T='/home/claude/de-lv-app/courses/en/cards/tulk/bg/'
K='Aiz „означава” vārds ir papildinātājs, tāpēc īsais artikuls (pilnais tikai teikuma priekšmetam un aiz съм). Atrada Claude'
Q='Pirms galvenā teikuma aiz „Когато…” palīgteikuma vajag komatu; citās kartītēs tā jau ir. Atrada Claude'
V='Uzruna vienam svešam cilvēkam (klientam, pacientam): Ви ar lielo burtu, kā kursa noteikumos un citās kartītēs. Atrada Claude'
P=[('k-11',31,[('_предпоследният_','_предпоследния_')],K),('us-k-11',2,[('_предпоследният_','_предпоследния_')],K),
('k-12',529,[('означава _следният_','означава _следния_'),('или _следващият_','или _следващия_')],K),
('k-19',599,[('пари и работа значението','пари и работа, значението')],Q),('k-24',377,[('за пари думата','за пари, думата')],Q),
('k-09',550,[('желанията ви','желанията Ви')],V),('k-09',556,[('да ви помогна','да Ви помогна')],V),('k-09',606,[('Благодаря ви','Благодаря Ви')],V),('k-09',670,[('Благодаря ви','Благодаря Ви')],V),('k-09',709,[('Благодаря ви','Благодаря Ви')],V),
('k-13',80,[('Поръчката ви','Поръчката Ви')],V),('k-13',469,[('Трябва ли ви','Трябва ли Ви')],V),('k-13',584,[('поръчката ви','поръчката Ви')],V),('k-13',702,[('ще ви се','ще Ви се')],V),('k-13',708,[('ще ви помогне','ще Ви помогне')],V),
('k-14',99,[('че ви ','че Ви ')],V),('k-14',622,[('ще ви приеме','ще Ви приеме')],V),('k-15',552,[('ще ви приеме','ще Ви приеме')],V)]
if __name__=='__main__':
    import json,sys
    by=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');s=L[n-1];b=s;h=next(x for x in reversed(L[:n]) if x[:2]=='@ ')[2:].split(' | ')[0]
        for x,y in r:assert s.count(x)==1 and x in b,(f,n,x,s);b=b.replace(x,y,1)
        by[f].append('\t'.join([h,'A',s,b,w]))
    for f,v in by.items():open(f'kt/bg/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
    S='Kursa likums (NOTEIKUMI.md): bulgāriem stāvus rāda kā britiem (партер, първи етаж), kartītes tā jau dara; nodarbībās bija pretēji. „Речко”: партер = приземен етаж. Atrada Claude'
    G='Valodniecības termins ir „звучен / беззвучен” („Речко”: беззвучна съгласна), kā jau citās nodarbību rindās. Atrada Claude'
    N={1365:([('здрав, кой','здрав и кой')],'Izlaists angļu „and”. Atrada Claude'),
    1841:([('четвърти','трети')],S),1853:([('четвъртия','третия')],S),1896:([('четвъртия','третия')],S),
    1852:('Във Великобритания партерът е *the ground floor*, а *the first floor* е първият етаж над него, също както на български. Затова „третият етаж“ е *the third floor*. В САЩ се брои по друг начин: там партерът вече е първият етаж.',S),
    2496:('В САЩ етажите се броят по друг начин, отколкото на български: *the first floor* е партерът, а *the fourth floor* — третият етаж. Във Великобритания партерът е *the ground floor*, а *the first floor* е първият етаж, както на български.',S),
    1947:([('часовник (стенен)','часовник')],'*the watch* ir rokas vai kabatas pulkstenis, nevis sienas pulkstenis. Atrada Claude'),
    203:([('Без глас,','Беззвучно,'),('С глас,','Звучно,')],G),2449:([('Без глас,','Беззвучно,'),('С глас,','Звучно,')],G),
    365:([('с глас','звучно')],G),2456:([('с глас','звучно')],G),1159:([('е без глас','е беззвучен'),('— с глас','— звучен')],G),
    1573:([('С глас:','Звучно:'),('Без глас:','Беззвучно:')],G),2488:([('С глас:','Звучно:'),('Без глас:','Беззвучно:')],G),
    1799:([('без глас','беззвучно'),('с глас','звучно')],G),2495:([('без глас','беззвучно'),('с глас','звучно')],G)}
    sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
    d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/bg.json'));I={i:(t,en) for i,t,(n,en) in L.order()};o=[]
    for i,(r,w) in sorted(N.items()):
        s=d[L.key(I[i][0])];b=r if isinstance(r,str) else s
        if not isinstance(r,str):
            for x,y in r:assert b.count(x)==1,(i,x,b);b=b.replace(x,y)
        o.append('\t'.join([str(i),s,b,w]));print(i,I[i][1],'|',I[i][0][:60],'\n   ',s,'\n   ',b)
    open('kt/bg/claude1-nod.tsv','w').write('\n'.join(o)+'\n')
