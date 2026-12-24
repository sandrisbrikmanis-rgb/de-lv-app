import json,collections
W=json.load(open('W.json'));X=json.load(open('lex.json'));G=json.load(open('kg.json'));K=json.load(open('kf.json'))
B={}
for w in W:
    l=w.lower()
    c=sorted(X.get(l,{}).items(),key=lambda e:-(e[1]['hr']+e[1]['sr']))
    B[w]=[k.split('|')[0] for k,_ in c][:1] or (K.get(l) or ([l] if l in G else []))[:2]
json.dump(B,open('best.json','w'),ensure_ascii=False)
S=sorted({x for v in B.values() for x in v});print('lemmas HJP meklēšanai',len(S));open('hjp-todo.txt','w').write('\n'.join(S))
print('bez lemmas',sum(not v for v in B.values()))
