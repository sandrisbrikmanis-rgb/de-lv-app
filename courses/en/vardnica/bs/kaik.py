import json,collections
G=collections.defaultdict(list);FM=collections.defaultdict(set)
REG={'Bosnia','Croatia','Serbia','Bosnian','Croatian','Serbian','Montenegro','Kajkavian','Chakavian','Ekavian','Ijekavian'}
import re
for s in open('src/sh.jsonl'):
    d=json.loads(s);w=d.get('word','')
    if not w or re.search('[А-я]',w):continue
    ht=[h for x in d.get('head_templates',[]) for h in [x.get('expansion','')]][:1]
    for f in d.get('forms',[]):
        x=f.get('form','').lower()
        x=x.translate(str.maketrans('áàȁȃéèȅȇíìȉȋóòȍȏúùȕȗāēīōū','aaaaeeeeiiiioooouuuuaeiou')).replace('ŕ','r').replace('ȑ','r').replace('ȓ','r').replace('r̀','r').replace('̄','')
        if x and x!=w and ' ' not in x and x!='-':FM[x].add(w)
    for q in d.get('senses',[]):
        if q.get('form_of') or q.get('alt_of'):
            for z in q.get('form_of',[])+q.get('alt_of',[]):FM[w.lower()].add(z.get('word',''))
            if q.get('form_of'):continue
        g='; '.join(q.get('glosses',[])[-1:]);t=[x for x in q.get('tags',[]) if x in REG or x in('archaic','obsolete','dated','rare','regional','dialectal','colloquial','slang','vulgar','offensive','nonstandard','misspelling','proscribed')]
        G[w].append([d['pos'],g[:160],','.join(t),(ht or [''])[0][:70]])
json.dump(G,open('bs/kg.json','w'),ensure_ascii=False);json.dump({k:sorted(v) for k,v in FM.items()},open('bs/kf.json','w'),ensure_ascii=False)
print(len(G),len(FM))
