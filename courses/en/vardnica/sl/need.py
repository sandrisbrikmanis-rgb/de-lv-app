from slan import *
H=json.load(open(D+'heads.json'));Hs=set(H)
prop=lambda l:l[:1].isupper()
q2=[];q3=[];nav=[]
for l,(k,f) in LEM.items():
    s=slug(l)
    if s in SS:t=l
    elif s+'-se' in SS:t=l+' se'
    elif s+'-si' in SS:t=l+' si'
    else:nav.append(l);continue
    (q2 if l in Hs else q3).append(t.lower())
srt=lambda q:'\n'.join(sorted(set(q)))
open(D+'q2.txt','w').write(srt(q2));open(D+'q3.txt','w').write(srt(q3))
sp=[l for l in nav if slug(l) in SP or slug(l)+'-se' in SP]
open(D+'q4sp.txt','w').write(srt([(l if slug(l) in SP else l+' se').lower() for l in sp]))
print('SSKJ virsr.',len(set(q2)),'pārējie',len(set(q3)),'nav SSKJ',len(nav),'no tiem īpašv.',sum(map(prop,nav)),'ir SP',len(sp))
r=[l for l in nav if not prop(l) and l not in sp]
print(len(r))
for l in sorted(r):print(l,LEM[l][0][:4],'H' if l in Hs else '',len(sum(LEM[l][1].values(),[])),','.join(x.split('-')[0] for x in irs(l))[:60],{r[4][:3] for f in LEM[l][1] for r in A[f.lower()] if r[0]==l},FQ.get(l,0),sep='|')
