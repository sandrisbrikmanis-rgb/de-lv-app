import re,json,sys,os
sys.path.insert(0,'/home/claude/w/es/courses/es/tools');sys.argv=['x'];os.chdir('/home/claude/w/es')
import mx_nozimes_buve as M
R=[x.rstrip('\n').split('\t') for x in open('/home/claude/w/hu/citi-ieteikumi.tsv',encoding='utf-8')]
val=lambda s:json.loads(re.match(r'(?:"[^"]+": )?(".*"),?$',s)[1])
Q,_=M.salikt('hu');D=os.path.abspath(M.D)+'/tulk/hu/';cl=lambda s:re.sub('[*_]','',s);add=[]
SUB=[('Az *computadora','A *computadora'),('az *computadora','a *computadora'),('A *en la noche','Az *en la noche'),('az *rentar','a *rentar'),('A *hay tráfico','Az *hay tráfico'),('a *el permanente','az *el permanente'),('az *contacto','a *contacto'),('az *tomar','a *tomar'),('a *escándalo','az *escándalo'),('A *incapacidad','Az *incapacidad'),('A *engrapar','Az *engrapar')]
for f,i,a,b,w in R:
    if not f.endswith('nozimes/hu.json'):continue
    H=[(k,c,j,s) for k,q in Q.items() for c in 'xti' for j,s in enumerate(q[c]) if cl(s)==val(a)]
    for k,c,j,s in H:
        t=s
        for x,y in SUB:t=t.replace(x,y)
        assert cl(t)==val(b),(i,s,t);z=0
        for p in('1.txt','2.txt','gala.tsv'):
            u=open(D+p,encoding='utf-8',newline='').read()
            if s in u:assert u.count(s)==1;open(D+p,'w',encoding='utf-8',newline='').write(u.replace(s,t));z=1;print('avots',p,i);break
        if not z:add.append(f'{k[0]}|{k[1]}\t{c}{j}\t{t}')
p=D+'gala.tsv';u=open(p,encoding='utf-8',newline='').read();open(p,'w',encoding='utf-8',newline='').write(u+('' if u.endswith('\n') else '\n')+'\n'.join(add)+'\n');print('gala',len(add))
