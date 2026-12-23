#!/usr/bin/env python3
"""Angļu darbības vārdu tabulas no verbs/avots.txt → verbs/verbs-en.json, verbs-en.tsv un variants/us/verbi.json, verbi.tsv.
Formas (lietotājs 2026-12-23 „Ja sac”): present, continuous, past, perfect, future, participle."""
import json,os,re,glob
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');L='a1 a2 b1 b2 c1 c2'.split()
course=[]
lv={l.split('\t')[0]:l.split('\t')[5] for f in glob.glob(R+'/work/in/en-*.tsv') for l in open(f,encoding='utf-8')}
for f in glob.glob(R+'/work/out/en-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]:
        x=l.split('\t')
        if x[6]=='v' and x[7] not in('DUP','R3-SKIP'): course.append(x)
course.sort(key=lambda x:(L.index(x[0][:2]),int(x[0][3:])))
def cid(v):
    for t in (lambda e:e==v, lambda e:v in e.split(' • '), lambda e:any(w.split()[0]==v for w in e.split(' • '))):
        for x in course:
            if t(x[2]): return x
DBL={'begin','bet','cut','dig','fit','forbid','forget','get','hit','let','put','run','set','shut','sit','spin','spit','split','stop','swim','win','plan'}
V='aeiou'
def s3(v):
    if v in('have',):return 'has'
    if v=='be':return 'is'
    if v in('do','go'):return v+'es'
    if re.search(r'[^aeiou]y$',v):return v[:-1]+'ies'
    return v+('es' if re.search(r'(s|x|z|ch|sh)$',v) else 's')
def ing(v,us):
    if v=='be':return 'being'
    if v in('lie','die'):return v[:-2]+'ying'
    if v in DBL or (not us and v in('travel','cancel')):return v+v[-1]+'ing'
    if v.endswith('e') and not v.endswith(('ee','ye','oe')):return v[:-1]+'ing'
    return v+'ing'
def ed(v,us):
    if v in DBL or (not us and v in('travel','cancel')):return v+v[-1]+'ed'
    if v.endswith('e'):return v+'d'
    if re.search(r'[^aeiou]y$',v):return v[:-1]+'ied'
    return v+'ed'
def build(us):
    out=[]
    for l in open(R+'/verbs/avots.txt',encoding='utf-8'):
        if l[0]=='#' or not l.strip():continue
        f=(l.rstrip('\n').split('|')+['']*6)[:6];v=f[0]
        fl=f[5].split()[0] if f[5] else '';IT='IT' in f[5].split();fl='' if fl=='IT' else fl;irr=bool(f[1]) or fl=='MOD'
        w='practice' if us and v=='practise' else v
        p=(us and f[3]) or f[1] or ed(w,us);q=(us and f[4]) or f[2] or ed(w,us)
        c=cid(v);P=['I','you','he','we','they']
        e={'id':c[0] if c else '','level':(c[0][:2].upper() if c else ''),'infinitive':w,'de':c[1] if c else '','model':fl if fl in('AUX','MOD') else ('IRR' if irr else 'REG'),'stative':fl=='S','impersonal':fl=='IMP'}
        s='it' if fl=='IMP' or IT else 'he'
        if fl=='MOD':
            m={'can':dict(present='I can · he can',continuous='',past='he could',perfect='he has been able to',future='he will be able to',participle=''),
               'must':dict(present='I must · he must',continuous='',past='he had to',perfect='he has had to',future='he will have to',participle=''),
               'should':dict(present='I should · he should',continuous='',past='he should have (+ participle)',perfect='',future='',participle='')}[v]
            e['forms']=m;e['table']={'present':[v]*5}
            if v!='should':e['table']['past']=[m['past'][3:]]*5
        else:
            pr=['am','are','is','are','are'] if v=='be' else [w,w,s3(w),w,w]
            pa=['was','were','was','were','were'] if v=='be' else [p]*5
            be=['am','are','is','are','are'];hv=['have','have','has','have','have'];g=ing(w,us)
            T={'present':pr,'continuous':[f'{b} {g}' for b in be],'past':pa,'perfect':[f'{h} {q}' for h in hv],'future':[f'will {w}']*5}
            if fl=='S':del T['continuous']
            if fl=='IMP':T={k:['','',x[2],'',''] for k,x in T.items()}
            e['forms']={'present':(f"I {pr[0]} · he {pr[2]}" if s=='he' else f'it {pr[2]}'),'continuous':'' if fl=='S' else f'{s} is {g}','past':f'{s} {pa[2]}','perfect':f'{s} has {q}','future':f'{s} will {w}','participle':q}
            e['ing']=g;e['table']=T
        out.append(e)
    return out
gb,us=build(0),build(1);K=['present','continuous','past','perfect','future','participle']
def tsv(p,rows): open(p,'w',encoding='utf-8').write('id\tlevel\tinfinitive\tde\tlv\tmodel\t'+'\t'.join(K)+'\n'+''.join('\t'.join([e['id'],e['level'],e['infinitive'],e['de'],lv.get(e['id'],''),e['model']]+[e['forms'][k] for k in K])+'\n' for e in rows))
json.dump(gb,open(R+'/verbs/verbs-en.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);tsv(R+'/verbs/verbs-en.tsv',gb)
d=[dict(u,gb=g['infinitive']) for g,u in zip(gb,us) if (g['forms'],g['table'])!=(u['forms'],u['table'])]
json.dump(d,open(R+'/variants/us/verbi.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);tsv(R+'/variants/us/verbi.tsv',d)
print(len(gb),'darbības vārdi; ASV atšķiras',len(d),'; bez id',[e['infinitive'] for e in gb if not e['id']])
