import re,glob,os
B='/home/claude/de-lv-app/courses/en/cards/tulk/'
def R(f,a,b,n=1):
    t=open(B+f+'.txt').read();c=t.count(a)
    print('NAV',f,a[:60],c) if c!=n else open(B+f+'.txt','w').write(t.replace(a,b))
cnt={}
M={'es':('casi siempre','normalmente'),'it':('quasi sempre','di solito'),'pt':('quase sempre','na maioria das vezes')}
for l,(a,b) in M.items():
    for f in glob.glob(B+l+'/*.txt'):
        s=B+'src/'+os.path.basename(f)
        if not os.path.exists(s):continue
        S=open(s).read().split('\n');L=open(f).read().split('\n')
        S=[x for x in S if re.match(r'[@XECTI] ',x)];idx=[i for i,x in enumerate(L) if re.match(r'[@XECTI] ',x)]
        if len(S)!=len(idx):print('rindas',f,len(S),len(idx));continue
        for x,i in zip(S,idx):
            if x[0]!=L[i][0]:print('nesakrīt',f,i);break
            if a in L[i] and 'isbiežāk' in x and 'gandrīz vienmēr' not in x:
                L[i]=L[i].replace(a,b);cnt[l]=cnt.get(l,0)+1
        open(f,'w').write('\n'.join(L))
for f in glob.glob(B+'es/*.txt'):
    t=open(f).read();o=t
    t=re.sub(r'(ingl[eé]s|lenguaje coloquial|coloquial) americano',r'\1 estadounidense',t)
    t=re.sub(r'\b([Ll]os|[Aa] los|[Ee]ntre los|de los) americanos\b',r'\1 estadounidenses',t)
    if '/us-' in f: t=re.sub(r'\bpatios\b','jardines',re.sub(r'\bpatio\b','jardín',t))
    if t!=o:open(f,'w').write(t);cnt['es2']=cnt.get('es2',0)+1
for f,a,b in [('es/k-01','T *You know* en la conversación es','T *You know* al hablar es'),('es/k-01','En la conversación cotidiana, para','En la vida cotidiana, para'),('es/k-02','X En la conversación, un','X Al hablar, un'),
 ('es/k-03','*The States* en la conversación','*The States* en lenguaje coloquial'),('es/k-03','y, en la conversación, también','y, en lenguaje coloquial, también'),('es/k-03','X En la conversación, *pick up*','X En lenguaje coloquial, *pick up*'),('es/k-03','I En la conversación, a la','I Al hablar, a la'),('es/k-03','X En la conversación significa','X En lenguaje coloquial significa'),('es/k-03','en la conversación di *watch*','al hablar di *watch*'),
 ('es/k-08','*gender* en la conversación','*gender* al hablar'),('es/us-k-03','En la conversación basta','Al hablar basta'),('es/us-k-03','*a lift* en la conversación','*a lift* en lenguaje coloquial'),
 ('es/us-k-08','@ cabinet | Armario pequeño • Consejo de Ministros','@ cabinet | Armario pequeño • Gabinete (Gobierno)'),
 ('it/k-22','@ defect | Difetto • Defezionare','@ defect | Difetto • Defezionare'),('it/k-22','come verbo significa _disertare_, passare','come verbo significa _defezionare_, passare'),('it/k-22','X Nel senso di _disertare_ il','X Nel senso di _defezionare_ il'),('it/k-22','— _disertare_ e passare','— _defezionare_ e passare'),('it/k-22','La spia ha _disertato_ ed è','La spia ha _defezionato_ ed è'),('it/k-22','un politico, significa _disertare_','un politico, significa _defezionare_'),
 ('pt/k-05','_remar_ soa com «ou»','_remar_ soa com «ôu»'),('pt/k-08','— ',None),('pt/k-17','um som «ou» longo, como em «coun»','um som longo «ôu», como em «côun»'),('pt/us-k-05','com «ou», como em *go*','com «ôu», como em *go*'),
 ('pt/k-22','Descarregar • Corrimento','Descarregar • Secreção'),('pt/k-22','de uma ferida sai um _corrimento_','de uma ferida sai uma _secreção_'),('pt/k-22','ferida ou nariz — _corrimento_','ferida ou nariz — _secreção_')]:
    if b is None: continue
    R(f,a,b)
print(cnt)
