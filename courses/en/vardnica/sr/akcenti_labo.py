import re,sys
R=sys.argv[1]+'/';es='pv' not in R
def rep(f,D):
    p=R+f;T=open(p,newline='').read().split('\n');add=[]
    for r,a,b,mode in D:
        assert T[r-1].strip().rstrip(',')==f'"{a}"',(f,r,T[r-1])
        if mode=='R':T[r-1]=T[r-1].replace(f'"{a}"',f'"{b}"')
        else:add.append((r,a,b))
    for r,a,b in sorted(add,reverse=True):
        s=T[r-1];ind=s[:len(s)-len(s.lstrip())];T.insert(r-1,f'{ind}"{b}",')
    open(p,'w',newline='').write('\n'.join(T));print(f,len(D))
import json
def txt(f,i):
    T=open(R+f).read().split('\n');j=i-1
    while '"explanation": [' not in T[j]:j-=1
    k=j
    while not re.match(r'\s*\],?$',T[k]):k+=1
    return '\n'.join(T[j:k])
def has(t,x):return re.search(r'(?<![^\W\d_])'+re.escape(t)+r'(?![^\W\d_])',x) is not None
V=[('a1',9480,9541,'braća i sestre','braću i sestre'),('a1',10190,10247,'baba i deda','babu i dedu'),('a1',17541,17560,'muž','muža'),('a2',47171,47224,'blizanac','blizanca'),('b1',12698,12747,'ambasada','ambasadu'),('b1',12698,12748,'poruka','poruku'),('b1',27546,27593,'hrana za životinje','hranu za životinje'),('b1',28402,28450,'plata','platu'),('b1',32558,32609,'gomila','gomilu'),('b1',79271,79326,'naslednik','naslednika')]
B={}
for l,i,r,a,b in V:
    f=f'data/sr/{l}.js';x=txt(f,i);n=has(b,x);o=has(a,x);print(l,r,a,'vecais tekstā',o,'jaunais',n)
    if n:B.setdefault(f,[]).append((r,a,b,'A' if o and r!=28450 else 'R'))
print(open(R+'data/sr/b1.js').read().split('\n')[28444:28452])
if 'liec' in sys.argv:
    for f,D in B.items():
        seen=set();E=[]
        for d in D:
            if (f,d[2]) in seen:continue
            seen.add((f,d[2]));E.append(d)
        rep(f,E)
    if es:
        C='courses/es/cards/sr/'
        rep(C+'k-04.json',[(2600,'država','državu','R')]);rep(C+'k-05.json',[(88,'stranac','stranca','R'),(241,'stranac','stranca','R')]);rep(C+'k-07.json',[(294,'lekar','lekara','R'),(295,'doktor','doktora','R')]);rep(C+'k-12.json',[(553,'prodavac','prodavca','R')])
        rep('courses/es/variants/mx/akcenti/sr.json',[(2139,'hrana','hranu','R'),(13996,'tata','tatu','R')])
