import json,re,sys
ES='/home/claude/de-lv-app/courses/es'
def items(c):
    A=c['sectionAccents']
    for k in ('explanation','tip','important'):
        for i,t in enumerate(c[k]):
            if i<len(A.get(k,[])): yield k,i,'-',t,A[k][i]
    for i,e in enumerate(c['examples']):
        if i<len(A.get('examples',[])): yield 'examples',i,'lv',e['lv'],A['examples'][i].get('lv',{})
    for i,x in enumerate(c['comparison']):
        if i<len(A.get('comparison',[])): yield 'comparison',i,'meaning',x['meaning'],A['comparison'][i].get('meaning',{})
n=0
for f in sys.argv[1:]:
    for c in json.load(open(f'{ES}/cards/sl/{f}.json')):
        for k,i,sub,t,a in items(c):
            for p in a.get('purple',[]) if isinstance(a,dict) else []:
                if ' ' in p and re.search(r'\b(se|si)\b',p): continue
                if re.search(r'(?<![^\W\d_])'+re.escape(p)+r' (se|si)(?![^\W\d_])',t) or re.search(r'(?<![^\W\d_])(se|si) '+re.escape(p)+r'(?![^\W\d_])',t):
                    n+=1; print(f,c['id'],f'{k}[{i}]',sub,p,'|',t[:90])
print('kopā',n,file=sys.stderr)
