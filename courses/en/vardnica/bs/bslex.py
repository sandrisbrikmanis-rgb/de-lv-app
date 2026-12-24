import json,gzip,re,collections
W=json.load(open('W.json'));T={w.lower() for w in W}
L=collections.defaultdict(dict)
for f in('hrLex','srLex'):
    for s in gzip.open(f'../src/{f}_v1.3.gz','rt'):
        a=s.rstrip('\n').split('\t');w=a[0].lower()
        if w in T:
            e=L[w].setdefault(a[1]+'|'+a[2][:3 if a[2][0] in'NV' else 1],{'t':[], 'hr':0,'sr':0})
            if a[2] not in e['t']:e['t'].append(a[2])
            e[f[:2]]=max(e[f[:2]],int(a[6]) if a[6].isdigit() else 0)or 1
json.dump(L,open('lex.json','w'),ensure_ascii=False)
F={}
for l in('bs','hr','sr'):
    d={};tot=0
    for s in open(f'../src/{l}_sub.txt'):
        p=s.split()
        if len(p)==2:
            tot+=int(p[1])
            if p[0] in T:d[p[0]]=int(p[1])
    F[l]=(tot,d);print(l,tot,len(d))
json.dump(F,open('freq.json','w'),ensure_ascii=False)
from spylls.hunspell import Dictionary
H=Dictionary.from_files('../src/bs_BA')
hs={w:H.lookup(w) for w in W};json.dump(hs,open('hs.json','w'),ensure_ascii=False)
no=[w for w in W if w.lower() not in L]
print('nav leksikonā',len(no),'nav ne leks ne hunspell',sum(not hs[w] for w in no),'lemmas',len({k for v in L.values() for k in v}))
