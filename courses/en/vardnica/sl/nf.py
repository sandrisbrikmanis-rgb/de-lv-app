import json,fran,frs
f=fran.F('133');p=fran.D+'/res133.json';R=json.load(open(p))
for w in [w for w in R if R[w] is None]:
    m=f.mekle(w);ok=[x for x in m if x[0]]
    print(w,[ (x[0],x[1]) for x in ok][:3],flush=True)
    if ok:R[w]=[x[0] for x in ok]
json.dump(R,open(p,'w'),ensure_ascii=False)
