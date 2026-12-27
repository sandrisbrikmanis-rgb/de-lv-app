"""kaikki.org Hungarian → hu/kaik.sqlite: f(form,lemma,pos) + k(lemma,pos,gloss,tags)"""
import gzip,json,sqlite3,os
P='hu/kaik.sqlite'
if os.path.exists(P):os.remove(P)
c=sqlite3.connect(P);c.execute('create table f(w text,l text,p text,t text)');c.execute('create table k(l text,p text,g text,t text)')
T={'colloquial','archaic','dated','obsolete','rare','dialectal','literary','slang','vulgar','regional','historical','derogatory','informal','formal','offensive','folksy'}
F=[];K=[]
for s in gzip.open('dl/dictionary_Hungarian.jsonl.gz','rt'):
    d=json.loads(s);w=d['word'];p=d.get('pos','');real=False
    for q in d.get('senses',[]):
        fo=q.get('form_of') or []
        if fo:
            for x in fo:F.append((w,x['word'],p,'fo'))
            continue
        g='; '.join(q.get('glosses',[])[-1:])
        if g:K.append((w,p,g,','.join(t for t in q.get('tags',[]) if t in T)));real=True
    if real:
        F.append((w,w,p,'hw'))
        for x in d.get('forms',[]):
            if set(x.get('tags',[]))&{'table-tags','inflection-template','class','romanization'} or not x['form'] or x['form'].startswith('-') :continue
            F.append((x['form'],w,p,','.join(x.get('tags',[]))[:60]))
c.executemany('insert into f values(?,?,?,?)',F);c.executemany('insert into k values(?,?,?,?)',K)
c.execute('create index iff on f(w)');c.execute('create index il on f(l)');c.execute('create index ik on k(l)');c.commit();print(len(F),len(K))
