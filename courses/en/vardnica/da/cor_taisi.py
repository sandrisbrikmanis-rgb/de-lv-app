"""COR 1.5.1.0 (Dansk Sprognævn, RO 5.1), COR.EXT, COR.SEM (DSL/CST), DanNet → da/cor.sqlite
f(lf,form,lemma,id,gr,norm,src)  sem(id,lemma,ok,kon,nr,hyper,rel,syn,restr,def,ex)"""
import sqlite3,os,csv,collections
P='da/cor.sqlite'
if os.path.exists(P):os.remove(P)
c=sqlite3.connect(P);c.execute('create table f(lf,form,lemma,id,gr,norm,src)');c.execute('create table sem(id,ext,lemma,ok,kon,nr,skift,hyper,rel,syn,restr,cent,def,ex)')
A='dkavoti/'
R=[]
for s in open(A+'cor1.5.1.0.tsv'):
    i,l,g,gr,f,n=s.rstrip('\n').split('\t');R.append((f.lower(),f,l,'.'.join(i.split('.')[:2]),gr,n,'COR'))
for s in open(A+'corext1.0.tsv'):
    x=s.rstrip('\n').split('\t');R.append((x[7].lower(),x[7],x[1],'.'.join(x[0].split('.')[:3]),x[6],'E','EXT'))
c.executemany('insert into f values(?,?,?,?,?,?,?)',R);print('f',len(R))
SY={};EX=collections.defaultdict(list);S2=collections.defaultdict(list)
for r in csv.reader(open(A+'dn/synsets.csv')):SY[r[0]]=r[1]
for r in csv.reader(open(A+'dn/examples.csv')):EX[r[0]].append(r[1])
SE=collections.defaultdict(list)
for r in csv.reader(open(A+'dn/senses.csv')):SE[r[1],r[2]].append(r[0])
W=collections.defaultdict(list)
for r in csv.reader(open(A+'dn/words.csv')):W[r[0]].append(r[1])
n=0
Y2S=collections.defaultdict(list);
for (y,w),q in SE.items():Y2S[y].append((W.get(w,['?'])[0],q[0]))
for i,s in enumerate(open(A+'cor.sem.1.0.tsv')):
    if not i:continue
    x=s.rstrip('\n').split('\t');x+=['']*(25-len(x))
    ys=[y for y in x[17].replace('|',' ').replace(';',' ').split()]
    d=' / '.join(dict.fromkeys(SY.get(y,'') for y in ys if SY.get(y)))
    lm=x[5].split('. ')[-1] if x[5][:1].isdigit() else x[5]
    ex=next((e for y in ys for w,q in Y2S[y] if w==lm for e in EX.get(q,[])),'')
    n+=bool(d);c.execute('insert into sem values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)',(x[1],x[2],lm,x[6],x[7],x[8],x[9],x[10],x[12],x[13],x[20],x[21],d,ex))
print('sem',i,'ar skaidrojumu',n)
# DanNet vārdi, kas nav COR.SEM
have={r[0] for r in c.execute('select distinct lemma from sem')};k=0
for (y,w),q in SE.items():
    for v in W.get(w,[]):
        if v not in have:c.execute('insert into sem values(?,?,?,?,?,?,?,?,?,?,?,?,?,?)',('','',v,'DanNet','','','','','','','','',SY.get(y,''),(EX.get(q[0]) or [''])[0]));k+=1
print('tikai DanNet',k)
c.execute('create index a on f(lf)');c.execute('create index a2 on f(lemma)');c.execute('create index a3 on f(id)');c.execute('create index b on sem(lemma)');c.commit()
