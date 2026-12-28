"""68 vietas → avoti. Lieto: citi_ieliec.py <repo sakne> [data]. MX nozimes tikai būvējot (2.txt, gala.tsv)."""
import sys
B=sys.argv[1].rstrip('/')+'/';DATA=len(sys.argv)>2;n=0;P=[]
for x in open('/home/claude/w/da/citi-ieteikumi.tsv',encoding='utf-8'):
    f,i,a,b,w=x.rstrip('\n').split('\t')
    if DATA and not f.startswith('data') or f.endswith('mx/nozimes/da.json'):continue
    p=B+f;L=open(p,encoding='utf-8',newline='').read().split('\n');q=L[int(i)-1];k=int(i)-1
    if q.strip()!=a:
        c=[j for j,s in enumerate(L) if s.strip()==a];assert len(c)==1,(f,i,c);k=c[0];q=L[k]
    L[k]=q.replace(a,b);open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));n+=1
print('teksti',n)
