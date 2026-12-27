"""Claude 1. kārtas labojumi (automātiskās pārbaudes): kt/hu/claude1/*.tsv un claude1-nod.tsv"""
import collections,json,sys
T='/home/claude/de-lv-app/courses/en/cards/tulk/hu/'
P=[('k-06',456,[('a *hour*','az *hour*')],'Pirms angļu vārda a/az liek pēc izrunas: *hour* sākas ar patskani (h neizrunā). Kursa likums. Atrada Claude'),
('k-11',320,[('Az *once more*','A *once more*')],'Pirms angļu vārda a/az liek pēc izrunas: *once* sākas ar līdzskani (wʌns). Kursa likums. Atrada Claude')]
N={1365:('Ki egészséges, és ki dolgozhat?','Izlaists angļu „and” (Who is healthy and who may work?). Atrada Claude'),
1947:('óra','*the watch* ir rokas vai kabatas pulkstenis, nevis „óra (falon vagy asztalon)” = pulkstenis pie sienas vai uz galda. HuWN: óra = arī „watch”. Atrada Claude'),
1407:('a földműves','*farmer* = földműves (Vikivārdnīcas EN, CS, DE, PL, FR); paraszt HuWN pirmā nozīme ir „rupjš, neizglītots cilvēks”, tas var skanēt nievājoši. Atrada Claude'),
1408:('a földműves (nő)','Tas pats: földműves; sieviešu forma atzīmēta tāpat kā citās nodarbību rindās „(nő)”. Atrada Claude'),
1409:('A gazda, a gazdasszony és a földműves (férfi vagy nő) az angolban egy és ugyanaz a szó: *farmer*.','Tas pats: földműves. Atrada Claude'),
1476:('Ez az erdő a földművesé.','Tas pats: földműves. Atrada Claude')}
if __name__=='__main__':
    by=collections.defaultdict(list)
    for f,n,r,w in P:
        L=open(T+f+'.txt').read().split('\n');s=L[n-1];b=s;h=next(x for x in reversed(L[:n]) if x[:2]=='@ ')[2:].split(' | ')[0]
        for x,y in r:assert s.count(x)==1,(f,n,x,s);b=b.replace(x,y,1)
        by[f].append('\t'.join([h,'A',s,b,w]))
    for f,v in by.items():open(f'kt/hu/claude1/{f}.tsv','w').write('\n'.join(v)+'\n')
    sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
    d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/hu.json'));I={i:(t,en) for i,t,(n,en) in L.order()}
    s=d[L.key(I[1459][0])];N[1459]=(s.replace('Az erdő a paraszté','Az erdő a földművesé'),'Tas pats: földműves. Atrada Claude');o=[]
    for i,(b,w) in sorted(N.items()):
        s=d[L.key(I[i][0])];assert s!=b;o.append('\t'.join([str(i),s,b,w]));print(i,I[i][1],'|',s,'=>',b)
    open('kt/hu/claude1-nod.tsv','w').write('\n'.join(o)+'\n')
