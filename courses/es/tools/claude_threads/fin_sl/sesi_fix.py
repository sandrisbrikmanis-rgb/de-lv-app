import json,re,glob,sys
ES='/home/claude/de-lv-app/courses/es'
W=lambda p: r'(?<![^\W\d_])'+re.escape(p)+r'(?![^\W\d_])'
n=0
def fixa(a,t,cid):
    global n
    if not isinstance(a,dict) or not a.get('purple'): return
    out=[]
    for p in a['purple']:
        q=p
        if ' ' not in p and re.search(r'(ti|či)$',p,re.I):
            m=re.search(W(p)+r' (se|si)(?![^\W\d_])',t) or None
            if m: q=p+' '+m.group(1)
            else:
                m=re.search(r'(?<![^\W\d_])(se|si) '+re.escape(p)+r'(?![^\W\d_])',t)
                if m: q=m.group(1)+' '+p
        if q!=p: n+=1; print(cid,p,'→',q)
        if q not in out: out.append(q)
        if q!=p:
            rest=re.sub(W(q),' ',t)
            if re.search(W(p),rest) and p not in out: out.append(p)
    a['purple']=out
for f in sorted(glob.glob(ES+'/cards/sl/k-*.json')):
    D=json.load(open(f,encoding='utf-8'))
    for c in D:
        A=c['sectionAccents']
        for k in ('explanation','tip','important'):
            for i,t in enumerate(c[k]):
                if i<len(A.get(k,[])): fixa(A[k][i],t,c['id'])
        for i,e in enumerate(c['examples']):
            if i<len(A.get('examples',[])): fixa(A['examples'][i].get('lv'),e['lv'],c['id'])
        for i,x in enumerate(c['comparison']):
            if i<len(A.get('comparison',[])): fixa(A['comparison'][i].get('meaning'),x['meaning'],c['id'])
    if '--write' in sys.argv: json.dump(D,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('kopā',n)
