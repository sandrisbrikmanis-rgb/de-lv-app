"""Tās pašas kļūdas vācu, spāņu un Meksikas kursā → nb/citi-ieteikumi.tsv (fails, rinda, bija, ir, iemesls, grupa)"""
import re,collections,sys;sys.path.insert(0,'.')
import citi_nb as C
from kolon_izv import G
E=C.E;L={};W={}
def get(f):
    if f not in L:L[f]=open(E+f,encoding='utf-8',newline='').read().split('\n')
    return L[f]
ch=collections.defaultdict(list)  # (f,i) -> [(iemesls)], jaunais teksts
new={}
def put(f,i,b,w,g):
    a=new.get((f,i),get(f)[i-1])
    if b!=a:new[f,i]=b;ch[f,i].append((g,w))
KW='Språkrådet: aiz kola pilnu teikumu (helsetning) sāk ar lielo burtu; tajā pašā kursā daudzviet tā jau ir'
for r in G+[x.rstrip('\n').split('\t') for x in open('nb/kolon-pap.tsv')]:
    f,i,p=r[1],int(r[2]),int(r[3]);t=new.get((f,i),get(f)[i-1]);m=re.match(r'[_«(*]*',t[p:]);q=p+m.end()
    assert t[q].islower(),(f,i,t[p:p+30]);put(f,i,t[:q]+t[q].upper()+t[q+1:],KW,'lielais burts aiz kola')
V=[(r'hvor _fra_','_hvorfra_','Bokmålsordboka: raksta kopā „hvorfra”'),(r'hvorhen','hvor hen','Bokmålsordboka: raksta šķirti „hvor hen”; „hvorhen” ir dāņu forma'),(r'Hvorhen','Hvor hen','tas pats: „hvor hen”'),
(r'hvor fra(?=[?,_*])','hvorfra','Bokmålsordboka: raksta kopā „hvorfra”'),(r'Hvor fra(?=\?)','Hvorfra','Bokmålsordboka: raksta kopā „hvorfra”'),
('framragende','fremragende','Norsk ordbank un Bokmålsordboka: ir tikai „fremragende”'),('hvitløksfedd','hvitløkfedd','Norsk ordbank: hvitløkfedd, bez -s-'),('([Nn])ødsituasjon',r'\1ødssituasjon','Bokmålsordboka: nødssituasjon (ar diviem s)'),
(r'(?<![a-zæøå])caps(?![a-zæøå])','kaps','Bokmålsordboka: normā „kaps”; „caps” vārdnīcā nav'),('make-up','makeup','Bokmålsordboka: raksta „makeup”'),
('skinnleggene','skinnebeina','„skinnlegg” vārdnīcā nav; Bokmålsordboka: skinnebein'),('skinnleggen','skinnebeinet','„skinnlegg” vārdnīcā nav; Bokmålsordboka: skinnebein'),(r'(?<![a-zæøå])skinnlegg(?![a-zæøå])','skinnebein','„skinnlegg” vārdnīcā nav; Bokmålsordboka: skinnebein')]
for f,i,s in C.lines():
    if 'labojumi.tsv' in f or 'nozimes-darbs' in f:continue
    for a,b,w in V:
        t=new.get((f,i),s)
        if f.endswith('vardi.tsv') and 'make-up' in a:u=re.sub(r'• make-up','• makeup',t)
        else:u=re.sub(a,b,t)
        if u!=t:put(f,i,u,w,'vārdi')
kurs=lambda f:'vācu' if f.startswith('data') else 'Meksika' if '/mx/' in f else 'spāņu'
with open('nb/citi-ieteikumi.tsv','w',encoding='utf-8') as o:
    for (f,i),b in sorted(new.items()):o.write('\t'.join([f,str(i),get(f)[i-1].strip().replace('\t','⇥'),b.strip().replace('\t','⇥'),' + '.join(dict.fromkeys(w for g,w in ch[f,i])),' + '.join(dict.fromkeys(g for g,w in ch[f,i]))])+'\n')
print(len(new),collections.Counter((kurs(f),' + '.join(dict.fromkeys(g for g,w in ch[f,i]))) for f,i in new))
