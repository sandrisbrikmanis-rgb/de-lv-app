#!/usr/bin/env python3
"""huwn.py — ungāru WordNet (HuWN, CC BY-SA 4.0) BEZ tīkla: ungāru vārds → skaidrojums ungāriski, sinonīmi, angļu WordNet vārdi un skaidrojums; --en <angļu vārds> otrādi.
  mkdir -p w/hu; git clone --depth 1 https://github.com/mmihaltz/huwn w/hu/huwn   (24 MB)
  curl -sSL -o w/hu/wordnet.zip https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip   (angļu WordNet 3.0)
  huwn.py taisi → w/hu/huwn.sqlite;  huwn.py <vārdi>;  huwn.py --en <vārdi>. Datus repo NELIKT. „NAV” nav kļūda (49 932 vārdi un frāzes; pamatformas)."""
import re,sqlite3,sys,os,zipfile
W='/home/claude/w/hu/';P=W+'huwn.sqlite'
def taisi():
    if os.path.exists(P):os.remove(P)
    c=sqlite3.connect(P);c.execute('create table s(id text,d text,lits text,en text,gl text)');c.execute('create table l(w text,id text)');c.execute('create table e(w text,id text)')
    z=zipfile.ZipFile(W+'wordnet.zip');E={}
    for f,p in(('noun','n'),('verb','v'),('adj','a'),('adv','b')):
        for s in z.read(f'wordnet/data.{f}').decode('utf8','replace').split('\n'):
            m=re.match(r'(\d{8}) \d\d (\w) ([0-9a-f]{2}) (.*) \| (.*)',s)
            if m:x=m[4].split(' ');n=int(m[3],16);E[m[1]+'-'+p]=([re.sub(r'\(.*','',y).replace('_',' ') for y in x[:2*n:2]],m[5].strip())
    for i,y in enumerate(re.findall(r'<SYNSET>.*?</SYNSET>',open(W+'huwn/huwn.xml',encoding='utf8',errors='replace').read(),re.S)):
        L=[l.strip() for l in re.findall(r'<LITERAL>([^<]+)',y)];d=re.search(r'<DEF>([^<]*)',y);k=re.search(r'<ID3>ENG30-(\d{8}-\w)',y);en,g=E.get(k[1],([],'')) if k else ([],'')
        c.execute('insert into s values(?,?,?,?,?)',(i,d[1] if d else '',', '.join(L),', '.join(en),g))
        c.executemany('insert into l values(?,?)',{(l.lower(),i) for l in L});c.executemany('insert into e values(?,?)',{(l.lower(),i) for l in en})
    for t in 'le':c.execute(f'create index i{t} on {t}(w)')
    c.commit();print({t:c.execute(f'select count(*) from {t}').fetchone()[0] for t in 'sle'},'ar skaidrojumu',c.execute("select count(*) from s where d<>''").fetchone()[0],'ar angļu vārdu',c.execute("select count(*) from s where en<>''").fetchone()[0])
if __name__=='__main__':
    a=sys.argv[1:]
    if a==['taisi']:taisi();sys.exit()
    c=sqlite3.connect(P);t='l'
    if a[:1]==['--en']:t='e';a=a[1:]
    for w in a:
        R=c.execute(f'select distinct s.lits,s.d,s.en,s.gl from {t} join s on s.id={t}.id where {t}.w=?',(w.lower(),)).fetchall()
        print('=====',w,'' if R else 'NAV')
        for l,d,e,g in R:print('  ',l,'=',d or '(skaidrojuma nav)','| EN:',e or '-','|',g[:120])
