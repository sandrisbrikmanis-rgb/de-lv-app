import json,collections
from binl import look
W=json.load(open('is/W.json'));L={};G={};R=[]
for w in W:
    a,b=look(w)
    if a:L[w]=[[m.ord,m.ofl,m.bin_id,m.mark] for m in a]
    elif b:G[w]=[[m.ord,m.ofl,m.mark] for m in b]
    else:R.append(w)
json.dump([L,G,R],open('is/lem.json','w'),ensure_ascii=False)
print(len(W),'BIN',len(L),'minējums',len(G),'nav',len(R))
