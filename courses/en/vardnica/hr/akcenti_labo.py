import json,re
def fix(p,start,a,b,which=None):
    T=open(p,newline='').read().split('\n');n=0
    i=next(k for k in range(start,len(T)) if T[k].strip().rstrip(',')==f'"{a}"')
    T[i]=T[i].replace(f'"{a}"',f'"{b}"');open(p,'w',newline='').write('\n'.join(T));print(p.split('/')[-1],i+1,a,'→',b)
C='courses/es/cards/hr/'
fix(C+'k-07.json',243,'liječnik','liječnika');fix(C+'k-21.json',1255,'pijanac','pijanca')
m='courses/es/variants/mx/akcenti/hr.json'
for k,a,b in(('a1:691','hrana','hranu'),('b1:3172','straža','stražu'),('b1:3312','profesija','profesiju'),('b2:329','kolera','koleru'),('b2:1069','kapica','kapicu'),('b2:1069','Hauba','Poklopac motora'),('b2:1069','Hauba','Poklopac motora'),('b2:2162','tata','tatu')):
    L=open(m,newline='').read().split('\n');s=next(i for i,x in enumerate(L) if x.strip().startswith(f'"{k}"'));fix(m,s,a,b)
