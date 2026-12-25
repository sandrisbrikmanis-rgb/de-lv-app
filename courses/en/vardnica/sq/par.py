from sqan import *;from paradigma import gen
n=0;b=[]
for s in open(D+'L5-formas.txt'):
    x=s.rstrip('\n').split('\t');w=x[0];ok=False
    ww=re.sub(r"^(s|ç|t|m|n)'",'',w)
    for l in L[w]:
        r=dr(l)
        if r and any(ww in gen(r['v'],e) or ww in gen(l,e) for e in r['e']):ok=True;H[w]=['locīts pēc šķirkļa dzimtes'];L[w]=[l]+[y for y in L[w] if y!=l];break
    n+=ok
    if not ok:b.append(s)
json.dump(L,open(D+'lem.json','w'),ensure_ascii=False);json.dump(H,open(D+'how.json','w'),ensure_ascii=False)
open(D+'L5-formas.txt','w').writelines(b);print(n,len(b));print(''.join(x[:170].rstrip()+'\n' for x in b))
