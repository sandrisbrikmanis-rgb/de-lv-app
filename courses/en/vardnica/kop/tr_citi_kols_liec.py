import json,re,glob,collections
B='/home/claude/w/ml/';D='/home/claude/w/tr/ck/'
n0=lambda s:re.sub('[*_]','',s)
V0=json.load(open(D+'visi0.json'));G0=json.load(open(D+'grupas0.json'));V=json.load(open(D+'visi.json'))
S=set();Y={203,445,706,815,2485,2488,2811,4669,4731,4865}
for p in glob.glob(D+'out/[0-9]*.tsv'):
    for x in open(p):
        a=x.rstrip('\n').split('\t')
        if len(a)>1 and (a[1].strip()=='S' or int(a[0]) in Y):S.add(int(a[0]))
K=set()
for j in S:
    for q in G0[j]:o=V0[q];K.add((o[0],o[1],n0(o[3]).split('¦')[1][:25]))
def norm(t):return t.replace('özgeçmiş','öz geçmiş')
R=[o for o in V if (o[0],o[1],n0(o[3]).split('¦')[1][:25]) in K]
hit={(o[0],o[1],n0(o[3]).split('¦')[1][:25]) for o in R}
print('S grupas',len(S),'vietas',len(K),'atrastas',len(R),'nav',[k for k in K if k not in hit][:20])
F=collections.defaultdict(list)
for o in R:F[o[0]].append(o)
C=lambda c:{'i':'İ','ı':'I'}.get(c,c.upper());log=[];ac=[]
for f,L in F.items():
    T=open(B+f,encoding='utf-8',newline='').read().split('\n')
    for f_,i,p,t in sorted(L,key=lambda o:(o[1],-o[2])):
        s=T[i-1];old=s;m=re.compile(r'(?:<[^>]+>|[^\w<]|_)*').match(s,p);k=m.end();assert s[k].islower(),(f,i,s[p:p+30])
        T[i-1]=s[:k]+C(s[k])+s[k+1:];log.append([f,i,old,T[i-1]])
    open(B+f,'w',encoding='utf-8',newline='').write('\n'.join(T))
open(D+'ielikti.tsv','w').write('\n'.join('\t'.join([a,str(b),c.strip().replace('\t','⇥'),d.strip().replace('\t','⇥')]) for a,b,c,d in log)+'\n');print(len(log),collections.Counter('data' if a.startswith('data') else 'mx' if '/mx/' in a else 'es' for a,*_ in log))
