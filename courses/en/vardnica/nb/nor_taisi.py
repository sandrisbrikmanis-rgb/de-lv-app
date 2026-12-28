"""Norsk ordbank bokmål (Språkrådet, UiB; 2022-02-01) → nb/ord.sqlite
f(lf,form,lemma,id,gr,norm,src)  led(lemma,ledd)  h(lemma_lc,lemma,art) Bokmålsordboka šķirkļi  nn(w) Nynorskordboka šķirkļi  da(w) COR formas"""
import sqlite3,os,json,re,zipfile
A='nb/ob/';P='nb/ord.sqlite'
if os.path.exists(P):os.remove(P)
c=sqlite3.connect(P)
c.executescript('create table f(lf,form,lemma,id int,gr,norm,src);create table led(lemma,ledd,n int);create table h(l,lemma,art int);create table nn(w);create table da(w)')
R=lambda f:(s.rstrip('\r\n').split('\t') for i,s in enumerate(open(A+f,encoding='latin1')) if i)
L={x[1]:x[2] for x in R('lemma.txt')}
G={'mask':'m','fem':'f','nøyt':'n'}
def gr(t):
    t=re.sub(r'<(?!pres-part|perf-part|ordenstall|adj|romertall)[^>]*>','',t).replace(' normert','');x=t.split();k=x[0]
    if k=='subst' or (k=='fork' and 'subst' in x):
        g=next((G[q] for q in x if q in G),'x')
        if 'prop' in x:return 'prop.'+g
        n='sg' if 'ent' in x else 'pl' if 'fl' in x else 'sg';b='best' if 'be' in x else 'ubest'
        return f'sb.{g}.{n}.{b}'
    if k=='verb':
        if len(x)<2:return 'vb.inf'
        if 'pass' in x:return 'vb.pass'
        return 'vb.'+{'inf':'inf','pres':'præs','pret':'præt','perf-part':'perf.part','imp':'imp'}.get(x[1],x[1])
    if k=='adj':
        if '<pres-part>' in x:return 'vb.part.præs'
        p='vb.part.' if '<perf-part>' in x else 'adj.'
        if 'komp' in x:return 'adj.kompar'
        if 'sup' in x:return 'adj.superl.'+('best' if 'be' in x else 'ubest')
        if 'fl' in x:return p+'pl'
        if 'be' in x:return p+'best'
        if 'nøyt' in x:return p+'n'
        if 'fem' in x:return p+'f'
        if 'mask' in x:return p+'m'
        if 'm/f' in x:return p+'mf'
        return p+'mf'
    if k=='det':return 'talord' if 'kvant' in x else 'pron.'+'.'.join(x[1:])
    return {'adv':'adv','prep':'præp','konj':'konj','sbu':'konj','interj':'udråbsord','pref':'præfiks','fork':'fork','symb':'fork','pron':'pron.'+'.'.join(x[1:]),'i':'sms','henv':'henv'}.get(k,'flerord:'+t)
S={}
for x in R('fullformsliste.txt'):
    S.setdefault((x[2],x[1],gr(x[3])),0)
c.executemany('insert into f values(?,?,?,?,?,?,?)',[(f.lower(),f,L.get(i,f),int(i),g,'N','ordbank') for f,i,g in S]);print('f',len(S))
c.executemany('insert into led values(?,?,?)',{(x[2],x[4]+'|'+x[6]+'|'+x[7],len(x[4])) for x in R('leddanalyse.txt') if x[4]})
c.executemany('insert into h values(?,?,?)',[(x[1].lower(),x[1],x[0]) for x in json.load(open('nb/bm.json'))])
c.executemany('insert into nn values(?)',{(x[1].lower(),) for x in json.load(open('nb/nn.json'))})
z=zipfile.ZipFile('/mnt/user-data/uploads/X - Orbiglot/Biblioteka/DA/avoti/cor1.5.1.0.zip');n=z.namelist()[0]
c.executemany('insert into da values(?)',{(s.split('\t')[4].lower(),) for s in z.read(n).decode().split('\n') if s.count('\t')>4})
c.executescript('create index a on f(lf);create index a2 on f(lemma);create index a3 on f(id);create index b on led(lemma);create index h1 on h(l);create index n1 on nn(w);create index d1 on da(w)');c.commit()
print({t:c.execute(f'select count(*) from {t}').fetchone()[0] for t in('f','led','h','nn','da')})
