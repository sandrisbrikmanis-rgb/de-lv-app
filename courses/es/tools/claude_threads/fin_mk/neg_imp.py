#!/usr/bin/env python3
"""neg_imp.py [--fix] k-NN … — noliegtā pavēlē enklītiķis pirms darbības vārda: „Не заборавај го” → „Не го заборавај”."""
import json,re,sys
ES='/home/claude/de-lv-app/courses/es/cards/mk/'
CL='го|ја|ги|ми|ти|му|ѝ|им|ме|те|нѐ|ве|се|си|ни|ви'
P=re.compile(r'(?<![^\W\d_])([Нн]е) (?!(?:'+CL+r')(?![^\W\d_]))([а-шѓќѕљњџј]+(?:ј|и|ете|јте)) ((?:(?:ми|ти|му|ѝ|им|ни|ви) )?(?:'+CL+r'))(?![^\W\d_])')
fix='--fix' in sys.argv; n=0
def walk(o):
    global n
    if isinstance(o,str):
        def r(m):
            global n; n+=1; print(m.group(0),'→',f'{m.group(1)} {m.group(3)} {m.group(2)}'); return f'{m.group(1)} {m.group(3)} {m.group(2)}'
        return P.sub(r,o)
    if isinstance(o,list): return [walk(x) for x in o]
    if isinstance(o,dict): return {k:(walk(v) if k not in ('es','forms','word') else v) for k,v in o.items()}
    return o
for f in [a for a in sys.argv[1:] if a!='--fix']:
    p=ES+f+'.json'; d=json.load(open(p,encoding='utf-8')); d2=walk(d)
    if fix: json.dump(d2,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('kopā',n,file=sys.stderr)
