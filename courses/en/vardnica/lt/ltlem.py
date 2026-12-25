import json,lt_ord as O,collections
W=json.load(open('lt/W.json'));L={};nx=[]
for w in W:
    r=O.look(w);L[w]=[list(x) for x in r]
    if not r:nx.append(w)
print(len(W),'bez analīzes',len(nx),'lemmas',len({x[0] for r in L.values() for x in r}))
json.dump(L,open('lt/L.json','w'),ensure_ascii=False);json.dump(nx,open('lt/nx.json','w'),ensure_ascii=False)
