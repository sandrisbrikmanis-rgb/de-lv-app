"""kaikki.org Finnish → fi/kaik.sqlite: k(lemma,pos,gloss,tags). FinnWordNet → l(vārds,id), e(angļu vārds,id), s(id,gl)"""
import gzip,json,sqlite3,os,zipfile,re
P='fi/kaik.sqlite'
if os.path.exists(P):os.remove(P)
c=sqlite3.connect(P);c.execute('create table k(l text,p text,g text,t text)');c.execute('create table l(w text,id text)');c.execute('create table e(w text,id text)');c.execute('create table s(id text,gl text)')
T={'colloquial','archaic','dated','obsolete','rare','dialectal','literary','slang','vulgar','regional','historical','derogatory','informal','formal','offensive'}
K=[]
for s in gzip.open('dl/dictionary_Finnish.jsonl.gz','rt'):
    d=json.loads(s);w=d['word'];p=d.get('pos','')
    for q in d.get('senses',[]):
        if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g and not re.match(r'(inflection|genitive|partitive|plural|(first|second|third)-person|.{0,30} (singular|plural|participle|infinitive).{0,20}) of ',g):K.append((w,p,g,','.join(t for t in q.get('tags',[]) if t in T)))
c.executemany('insert into k values(?,?,?,?)',K)
z=zipfile.ZipFile('dl/wordnet.zip')
for f,p in(('noun','n'),('verb','v'),('adj','a'),('adv','r')):
    for s in z.read(f'wordnet/data.{f}').decode('utf8','replace').split('\n'):
        m=re.match(r'(\d{8}) \d\d (\w) ([0-9a-f]{2}) (.*) \| (.*)',s)
        if m:
            x=m[4].split(' ');n=int(m[3],16);i=m[1]+'-'+p;c.execute('insert into s values(?,?)',(i,m[5].strip()))
            c.executemany('insert into e values(?,?)',{(re.sub(r'\(.*','',y).replace('_',' ').lower(),i) for y in x[:2*n:2]})
for s in open('fi/finwn.tab'):
    x=s.rstrip('\n').split('\t')
    if len(x)==3 and x[1].endswith('lemma'):c.execute('insert into l values(?,?)',(x[2].lower().replace('_',' '),x[0].replace('-s','-a')))
for t,a in(('k','l'),('l','w'),('l','id'),('e','w'),('e','id'),('s','id')):c.execute(f'create index i{t}{a} on {t}({a})')
c.commit();print({t:c.execute(f'select count(*) from {t}').fetchone()[0] for t in 'kles'})
