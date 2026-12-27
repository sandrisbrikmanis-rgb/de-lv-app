"""→ LEM.json {pamatforma:[vārdšķira,{forma:[vietas]}]}, UNK.json, heads.json"""
from huskan import *
W=json.load(open(D+'W.json'));O.preload(list(W))
heads=collections.Counter()
for x in list(hutok.cards())+list(hutok.lessons()):
    t=hutok.clean(x[4]);q=t.split(' • ') if x[2]=='@' else [t.split(' = ')[0]] if x[2]=='C' else [t] if x[2]=='L' and len(t.split())<=3 and not re.search('[.?!]',t) else []
    for m in q:
        for p in re.split('[;,] ',m):
            c=cw(p)
            for w in c:heads[w.lower()]+=len(c)==1
L={};U={};HD=set()
for w,v in W.items():
    a=an(w)
    if not a:U[w]=v;continue
    e=a[0]
    if heads.get(w.lower()) and any(x[0].lower()==w.lower() for x in a):e=next(x for x in a if x[0].lower()==w.lower())
    d=L.setdefault(e[0],[e[1] or 'X',{}]);d[1].setdefault(w,[]).extend(v)
    if w.lower() in heads:HD.add(e[0])
json.dump(L,open(D+'LEM.json','w'),ensure_ascii=False);json.dump(U,open(D+'UNK.json','w'),ensure_ascii=False);json.dump(sorted(HD),open(D+'heads.json','w'),ensure_ascii=False)
print('lemmas',len(L),'heads',len(HD),'unk',len(U))
