import sys,glob,re,json
B=sys.argv[1]+'/';DATA=len(sys.argv)>2
T=lambda s:s.strip().replace('\t','⇥')
R=[x.rstrip('\n').split('\t') for x in open('/home/claude/de-lv-app/courses/en/vardnica/nb/citi-ieteikumi.tsv',encoding='utf-8')]
n=sk=0;mx=[];les=[]
for f,i,a,b,*_ in R:
    if DATA and not f.startswith('data'):continue
    if 'på norsk: jeg har' in a: print('izlaists (locījumu rinda):',a[:90]);continue
    if f.endswith('mx/nozimes/nb.json'): mx.append((a,b));continue
    p=B+f;L=open(p,encoding='utf-8',newline='').read().split('\n');k=int(i)-1
    if k>=len(L) or T(L[k])!=a:
        c=[j for j,s in enumerate(L) if T(s)==a]
        if not c: print('nav:',f,a);sk+=1;continue
        assert len(c)==1,(f,i,c);k=c[0]
    q=L[k];s=q.strip();ind=q[:len(q)-len(q.lstrip())];end=q[len(q.rstrip()):]
    L[k]=ind+b.replace('⇥','\t')+end;open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));n+=1
    if f.endswith('lessons/i18n/nb.json'):
        g=lambda x:json.loads('{'+x.rstrip(',')+'}').popitem()[1]
        les.append((g(a),g(b)))
print('ielikts',n,'izlaists',sk)
if DATA: sys.exit()
for a,b in les:
    A,Z=(json.dumps(x,ensure_ascii=False)[1:-1] for x in(a,b));h=0
    for p in glob.glob(B+'courses/es/lessons/nb/*.json')+glob.glob(B+'courses/es/variants/mx/lessons/nb/*.json'):
        s=open(p,encoding='utf-8',newline='').read()
        if '"'+A+'"' in s: h+=s.count('"'+A+'"');open(p,'w',encoding='utf-8',newline='').write(s.replace('"'+A+'"','"'+Z+'"'))
    print('nodarbībās',h,a[:60])
json.dump(mx,open('/tmp/mx.json','w'),ensure_ascii=False)
