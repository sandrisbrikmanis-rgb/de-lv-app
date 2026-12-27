#!/usr/bin/env python3
"""rechko.py — bulgāru vārdnīca „Речко” (rechnik.chitanka.info) BEZ tīkla: skaidrojums, sinonīmi, visas formas ar birku, kļūdainās rakstības.
  curl -sSL -o w/bg/db.sql.gz https://rechnik.chitanka.info/db.sql.gz   (71 MB; lapa pati to piedāvā „За речника”)
  rechko.py taisi            → w/bg/rechko.sqlite (~2 min). Lasa TIKAI tabulas word, derivative_form, incorrect_form, word_type; lietotāju tabulas neaiztiek. Pēc tam db.sql.gz izdzēst.
  rechko.py [--f] <vārdi>    forma → pamatforma, birka, skaidrojums, sinonīmi; --f visas formas. Datus repo NELIKT."""
import gzip,re,sqlite3,sys,os
W='/home/claude/w/bg/';P=W+'rechko.sqlite'
TK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|(\()|(\))",re.S)
U={'n':'\n','r':'','t':' ','0':''}
def rows(s):
    r=None
    for m in TK.finditer(s):
        if m[3]:
            if r is None:r=[]
        elif m[4]:
            if r is not None:yield r;r=None
        elif r is not None:
            if m[1] is not None:r.append(re.sub(r'\\(.)',lambda k:U.get(k[1],k[1]),m[1]))
            else:r.append(None if m[2].strip()=='NULL' else m[2].strip())
def taisi():
    if os.path.exists(P):os.remove(P)
    c=sqlite3.connect(P);c.execute('create table w(id int,name text,stress text,meaning text,syn text,type int,src text)')
    c.execute('create table f(form text,tag text,base int)');c.execute('create table k(form text,base int)');c.execute('create table t(id int,name text,kl text)')
    for s in gzip.open(W+'db.sql.gz','rt',encoding='utf8',errors='replace'):
        m=re.match(r'INSERT INTO `(word|derivative_form|incorrect_form|word_type)` VALUES ',s)
        if not m:continue
        R=rows(s[m.end():])
        if m[1]=='word':c.executemany('insert into w values(?,?,?,?,?,?,?)',((r[0],r[1],r[2],r[5],r[6],r[8],r[17]) for r in R if len(r)>19 and r[19] is None))
        elif m[1]=='derivative_form':c.executemany('insert into f values(?,?,?)',((r[1].lower(),r[5],r[7]) for r in R if r[1]))
        elif m[1]=='incorrect_form':c.executemany('insert into k values(?,?)',((r[1].lower(),r[2]) for r in R if r[1]))
        else:c.executemany('insert into t values(?,?,?)',((r[0],r[1],' '.join(x for x in r[2:] if x)) for r in R))
    for q in('f(form)','f(base)','w(id)','w(name)','k(form)'):c.execute(f'create index i{abs(hash(q))} on {q}')
    c.commit();print({t:c.execute(f'select count(*) from {t}').fetchone()[0] for t in 'wfkt'},'ar skaidrojumu',c.execute("select count(*) from w where length(meaning)>40").fetchone()[0])
def look(c,w):
    o={}
    for tag,b in c.execute('select tag,base from f where form=?',(w.lower(),)):o.setdefault(b,[]).append(tag)
    for b, in c.execute('select id from w where name=? or name=?',(w,w.lower())):o.setdefault(b,[])
    return [(c.execute('select name,meaning,syn,type,src from w where id=?',(b,)).fetchone(),b,t) for b,t in o.items()]
if __name__=='__main__':
    a=sys.argv[1:]
    if a==['taisi']:taisi();sys.exit()
    c=sqlite3.connect(P)
    for w in a:
        if w[:2]=='--':continue
        R=[x for x in look(c,w) if x[0]]
        if not R:
            k=[c.execute('select name from w where id=?',(b,)).fetchone() for b, in c.execute('select base from k where form=? limit 3',(w.lower(),))]
            print(w,'\tNAV',('kļūdaina rakstība? → '+', '.join(x[0] for x in k if x)) if k else '');continue
        for (n,m,s,ty,src),b,t in R:
            print(w,'→',n,'|',', '.join(x for x in t if x)[:120],'|',src);print('    =',re.sub(r'\s+',' ',re.sub(r'[`\[\]_]','',m or '(skaidrojuma nav)'))[:600])
            if s:print('    sin.:',re.sub(r'\s+',' ',re.sub(r'[`\[\]_]','',s))[:200])
            if '--f' in a:print('    formas:',', '.join(f'{x}/{y}' for x,y in c.execute('select form,tag from f where base=?',(b,)))[:1500])
