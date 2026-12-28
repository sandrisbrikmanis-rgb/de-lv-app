"""70 vietas + iekrāsojumi → avoti. MX nozimes: tikai būvējot (gala.tsv). Lieto: citi_ieliec.py <repo sakne> [tikai data]"""
import re,sys,json,subprocess
B=sys.argv[1].rstrip('/')+'/';DATA=len(sys.argv)>2
F='/home/claude/w/fi/citi-ieteikumi.tsv';R=[x.rstrip('\n').split('\t') for x in open(F,encoding='utf-8')];n=0
K=[x.rstrip('\n').split('\t') for x in open('/home/claude/de-lv-app/courses/en/vardnica/fi/citi-krasas.tsv',encoding='utf-8')]
ok=lambda f:(f.startswith('data') if DATA else not f.endswith('mx/nozimes/fi.json'))
for f,i,a,b,w in R:
    if not ok(f):continue
    p=B+f;L=open(p,encoding='utf-8',newline='').read().split('\n');q=L[int(i)-1];assert q.strip()==a,(f,i,q,a);L[int(i)-1]=q.replace(a,b);open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));n+=1
m=0
def acc(p):
    s=open(p).read();return s
for v,a,b,w in K:
    f,i=v.rsplit(':',1)
    if not ok(f):continue
    p=B+f;L=open(p,encoding='utf-8',newline='').read().split('\n');q=L[int(i)-1];assert q.strip()==a,(v,q);L[int(i)-1]=q.replace(a,b);open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));m+=1
print('teksti',n,'krāsas',m)
