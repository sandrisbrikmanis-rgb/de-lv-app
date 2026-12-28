"""Jaunie Bokmålsordboka šķirkļi, kuru nav Norsk ordbank 2022 (nb/form.jsonl + art.jsonl) → nb/ord.sqlite f (src BOB)"""
import json,sqlite3
c=sqlite3.connect('nb/ord.sqlite');c.execute("delete from f where src='BOB'")
F=dict(json.loads(x) for x in open('nb/form.jsonl'));A={}
for x in open('nb/art.jsonl'):
    try:i,a=json.loads(x);A[int(i)]=a
    except Exception:pass
G={'Masc':'m','Fem':'f','Neuter':'n'}
def tag(p,t):
    P=p['tags']
    if 'NOUN' in P or 'PROPN' in P:
        g=next((G[x] for x in P if x in G),'x')
        return f"sb.{g}.{'pl' if 'Plur' in t else 'sg'}.{'best' if 'Def' in t else 'ubest'}"
    if 'VERB' in P:
        if 'Adj' in t or '<PerfPart>' in t:return 'vb.part.'+('pl' if 'Plur' in t else 'best' if 'Def' in t else 'n' if 'Neuter' in t else 'mf') if '<PresPart>' not in t else 'vb.part.præs'
        if '<PresPart>' in t:return 'vb.part.præs'
        for k,v in(('Pass','vb.pass'),('Inf','vb.inf'),('Pres','vb.præs'),('Past','vb.præt'),('PerfPart','vb.perf.part'),('Imp','vb.imp')):
            if k in t:return v
        return 'vb.inf'
    if 'ADJ' in P:
        if 'Cmp' in t:return 'adj.kompar'
        if 'Sup' in t:return 'adj.superl.'+('best' if 'Def' in t else 'ubest')
        return 'adj.'+('pl' if 'Plur' in t else 'best' if 'Def' in t else 'n' if 'Neuter' in t else 'f' if t==['Pos','Fem','Ind','Sing'] else 'mf')
    return {'ADV':'adv','ADP':'præp','INTJ':'udråbsord','ABBR':'fork'}.get((P or ['ADV'])[0],'adv')
R=set()
for w,v in F.items():
    for i in v:
        for L in (A.get(i) or {}).get('lemmas',[]):
            if c.execute("select 1 from f where lemma=? and src='ordbank' and lf=?",(L['lemma'],w)).fetchone():continue
            for p in L['paradigm_info']:
                for q in p['inflection']:
                    if q.get('word_form'):R.add((q['word_form'].lower(),q['word_form'],L['lemma'],9000000+L['id'],tag(p,q['tags']),'N','BOB'))
c.executemany('insert into f values(?,?,?,?,?,?,?)',sorted(R));c.commit();print('BOB formas',len(R),'pamatformas',len({r[2] for r in R}))
