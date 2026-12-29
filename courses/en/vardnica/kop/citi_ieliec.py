"""python3 kop/citi_ieliec.py <zars-mape> <l> <saraksts.tsv> [data]: ieliek citu kursu labojumus (fails, rinda, bija, ir). Meklē pēc rindas nr., tad pēc satura. languages/ (lietotne) izlaiž. mx/nozimes/<l>.json rindas → /tmp-brīvs fails w/<l>/mx-atlikums.json (tās rodas būvējot)."""
import sys,json,glob,os
B,l,S=sys.argv[1].rstrip('/')+'/',sys.argv[2],sys.argv[3];DATA=len(sys.argv)>4
T=lambda s:s.strip().replace('\t','⇥');n=sk=ui=0;mx=[];les=[]
for x in open(S,encoding='utf-8'):
    if '\t' not in x:continue
    f,i,a,b=x.rstrip('\n').split('\t')[:4]
    if DATA and not f.startswith('data'):continue
    if f.startswith('languages/'):ui+=1;continue
    if f.endswith(f'mx/nozimes/{l}.json'):mx.append((a,b));continue
    p=B+f;L=open(p,encoding='utf-8',newline='').read().split('\n');k=int(i)-1
    if k>=len(L) or T(L[k])!=a:
        c=[j for j,s in enumerate(L) if T(s)==a]
        if not c:
            print('  jau' if any(T(s)==b for s in L) else '  NAV',f,i,a[:110]);sk+=1;continue
        if len(c)>1:print('  vairākas',f,i,c);c=[min(c,key=lambda j:abs(j-k))]
        k=c[0]
    q=L[k];ind=q[:len(q)-len(q.lstrip())];end=q[len(q.rstrip()):];L[k]=ind+b.replace('⇥','\t')+end
    open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));n+=1
    if f.endswith(f'lessons/i18n/{l}.json'):
        g=lambda x:json.loads('{'+x.rstrip(',')+'}').popitem()[1];les.append((g(a),g(b)))
h=0
for a,b in les:
    A,Z=(json.dumps(x,ensure_ascii=False) for x in(a,b));g=0
    for p in glob.glob(B+f'courses/es/lessons/{l}/*.json')+glob.glob(B+f'courses/es/variants/mx/lessons/{l}/*.json'):
        s=open(p,encoding='utf-8',newline='').read()
        if A in s:g+=s.count(A);open(p,'w',encoding='utf-8',newline='').write(s.replace(A,Z))
    h+=g
    if not g:print('  nodarbībās nav',a[:80])
if not DATA:json.dump(mx,open(f'/home/claude/w/{l}/mx-atlikums.json','w'),ensure_ascii=False)
print(l,'ielikts',n,'izlaists',sk,'lietotnes teksti',ui,'mx',len(mx),'nodarbību failos',h)
