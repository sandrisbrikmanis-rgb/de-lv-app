import json,sys,collections
B='/home/claude/de-lv-app/courses/en/cards/'
for l in sys.argv[1:]:
    for v in('gb','us'):
        a=json.load(open(B+f'de/kartites-{v}.json'));b=json.load(open(B+f'{l}/kartites-{v}.json'));c=collections.Counter()
        for x,y in zip(a,b):
            if set(x)!=set(y):c['lauki']+=1
            for k in('id','level','en','type','forms'):
                if x.get(k)!=y.get(k):c[k]+=1
            for k,q in x.items():
                if isinstance(q,list):
                    if len(q)!=len(y.get(k,[])):c['garums '+k]+=1
                    for m,n in zip(q,y.get(k,[])):
                        if isinstance(m,dict):
                            for z in('en','word','example_en'):
                                if m.get(z)!=n.get(z):c[k+'.'+z]+=1
        print(l,v,len(a),len(b),dict(c) or 'vienādi')
