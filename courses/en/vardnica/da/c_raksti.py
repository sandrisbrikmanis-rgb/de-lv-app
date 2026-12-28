import collections,json,sys,importlib
T="/home/claude/de-lv-app/courses/en/cards/tulk/da/"
m=importlib.import_module(sys.argv[1]);out=sys.argv[2];import os,shutil
shutil.rmtree(f'kt/da/{out}',ignore_errors=True);os.makedirs(f'kt/da/{out}')
by=collections.defaultdict(list)
for f,n,r,w in m.P:
    L=open(T+f+'.txt').read().split('\n');s=L[n-1];b=s;h=next(x for x in reversed(L[:n]) if x[:2]=='@ ')[2:].split(' | ')[0]
    for x,y in r:assert s.count(x)==1,(f,n,x,s);b=b.replace(x,y,1)
    by[f].append('\t'.join([h,'A',s,b,w]))
for f,v in by.items():open(f'kt/da/{out}/{f}.tsv','w').write('\n'.join(v)+'\n')
sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
d=json.load(open('/home/claude/de-lv-app/courses/en/lessons/i18n/da.json'));I={i:(t,en) for i,t,(n,en) in L.order()}
open(f'kt/da/{out}-nod.tsv','w').write(''.join('\t'.join([str(i),d[L.key(I[i][0])],b,w])+'\n' for i,(b,w) in sorted(m.N.items())))
open('kt/da/noraiditie.tsv','w').write(''.join('\t'.join([f,str(n),'A','X '+a,'X '+b,w])+'\n' for f,n,a,b,w in m.R))
print(sum(map(len,by.values())))
