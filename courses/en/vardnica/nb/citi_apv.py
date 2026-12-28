"""citi-ieteikumi.tsv + kt/nb/vard2b.tsv (2. palīgs)"""
import collections
D='/home/claude/w/';T=lambda s:s.strip().replace('\t','⇥')
R=[x.rstrip('\n').split('\t') for x in open(D+'nb/citi-ieteikumi.tsv')];V=[x.rstrip('\n').split('\t') for x in open(D+'kt/nb/vard2b.tsv')]
no={x[0] for x in V if x[2]=='NELABOT'};M={(r[0]+':'+r[1]):r for r in R if r[0]+':'+r[1] not in no}
for v in V:
    if v[2]=='NELABOT' or v[0].startswith('courses/en/') or v[0] in M:continue
    f,i=v[0].rsplit(':',1);s=open(D+'es/'+f,encoding='utf-8').read().split('\n')[int(i)-1];assert T(s)==T(v[1]),v[0]
    M[v[0]]=[f,i,T(s),T(v[2]),v[3].replace('JAUNA. ',''),'lielais burts aiz kola' if 'kola' in v[3] else 'vārdi']
L=sorted(M.values(),key=lambda r:(r[0],int(r[1])));assert all(len(r)==6 for r in L)
open(D+'nb/citi-ieteikumi.tsv','w').write('\n'.join('\t'.join(r) for r in L)+'\n')
k=lambda f:'vācu' if f.startswith('data') else 'Meksika' if '/mx/' in f else 'spāņu nodarbības' if '/lessons/' in f else 'spāņu'
print(len(L),collections.Counter((k(r[0]),r[5]) for r in L))
