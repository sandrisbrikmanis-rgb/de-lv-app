#!/usr/bin/env python3
"""srLex 1.3 un hrLex 1.3 (clarin.si 11356/1233, 1232) → sr/lex.sqlite: m(forma,lemma,msd,sr,hr). srlex.py taisi"""
import gzip,sqlite3,os,sys
P='/home/claude/w/sr/lex.sqlite'
if __name__=='__main__' and sys.argv[1:]==['taisi']:
    if os.path.exists(P):os.remove(P)
    c=sqlite3.connect(P);c.execute('pragma journal_mode=off');c.execute('create table m(forma text,lemma text,msd text,sr int)');c.execute('create table h(forma text,lemma text,msd text,hr int)')
    for f,t in(('srLex','m'),('hrLex','h')):
        def g():
            for s in gzip.open(f'dl/{f}.gz','rt'):
                a=s.rstrip('\n').split('\t')
                if a[2][:1]=='Z':continue
                yield a[0].lower(),a[1],a[2],int(a[6]) if a[6].isdigit() else 0
        c.executemany(f'insert into {t} values(?,?,?,?)',g());c.execute(f'create index i{t} on {t}(forma)');c.execute(f'create index l{t} on {t}(lemma)');c.commit()
    print(c.execute('select count(*) from m').fetchone(),c.execute('select count(*) from h').fetchone(),c.execute('select sum(sr) from m').fetchone(),c.execute('select sum(hr) from h').fetchone())
