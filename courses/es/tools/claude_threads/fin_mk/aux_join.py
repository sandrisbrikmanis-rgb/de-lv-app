#!/usr/bin/env python3
"""aux_join.py [--fix] k-NN … — violetais darbības vārds bez tieši blakus esošā ќе/нема да/да/се/си (noteikums 31)."""
import json,re,sys
ES='/home/claude/de-lv-app/courses/es/cards/mk/'
fix='--fix' in sys.argv; files=[a for a in sys.argv[1:] if a!='--fix']
AUX=r'(?:(?:ќе|нема да|да)(?: (?:се|си))?)'
AUXSE=r'(?:(?:ќе|нема да|да) )?(?:се|си)'
def whole(t,w): return re.search(r'(?<![^\W\d_])'+re.escape(w)+r'(?![^\W\d_])',t)
n=0
SKIP={'големи','отсутни','широки','лоша','зафатени','недвосмислени','безвкусни','свесен','способен'}
for f in files:
    p=ES+f+'.json'; d=json.load(open(p,encoding='utf-8'))
    for c in d:
        A=c['sectionAccents']
        def items():
            for i,e in enumerate(c['examples']):
                b=A['examples'][i].get('es',{}).get('blue',[]) if isinstance(A['examples'][i].get('es'),dict) else []
                refl=any(re.search(r'(?:se|se\b|\bse |\bme |\bte |\bnos |\bos )',x) or x.endswith('se') for x in b) or bool(re.search(r'\b(?:se|me|te|nos|os)\b',e['es']))
                yield e['lv'], A['examples'][i].get('lv',{}), f'examples[{i}]', refl
        for t,a,k,refl in items():
            pu=a.get('purple') if isinstance(a,dict) else None
            if not pu: continue
            new=[]
            for x in pu:
                m=re.search(r'(?<![^\W\d_])('+(AUXSE+'|'+AUX if refl else AUX)+r') '+re.escape(x)+r'(?![^\W\d_])',t)
                if m and m.group(1) in ('се','си') and x in SKIP: m=None
                if m and not any(y!=x and m.group(0).endswith(y) and len(y)>len(x) for y in pu):
                    j=m.group(0)
                    # „се” kā „ir” (Тоа се …) — tikai, ja x izskatās pēc darbības vārda (nav prievārda/lietvārda heuristikas) — izdruka pārbaudei
                    print(f'{c["id"]}\t{k}\t{x} → {j}\t| {t}'); n+=1
                    new.append(j)
                else: new.append(x)
            if fix: a['purple']=new
    if fix: json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('kopā',n,file=sys.stderr)
