import json,re,collections,glob
W=json.load(open('lodW.json'));S=json.load(open('lodS.json'));B=json.load(open('lodbad.json'))
nei=[w for w in W if S.get(w,['?'])[0]=='NEI'];print('neskaidri',sum(w not in S for w in W),'NEI',len(nei))
# vārdi, kurus palīgi kaut kur aizstāja, bet kas vēl ir citur
old=collections.defaultdict(collections.Counter)
import difflib
for p in glob.glob('kt/lb/lod/*.tsv'):
    for ln in open(p):
        x=ln.rstrip('\n').split('\t')
        if len(x)<4:continue
        a=re.findall(r"[\w’'-]+",x[2].replace('_',''));b=re.findall(r"[\w’'-]+",x[3].replace('_',''))
        for t,i,j,u,v in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
            if t!='equal':
                for q in a[i:j]:
                    q=re.sub(r'^[dD]’','',q)
                    if S.get(q,['?'])[0]=='NEI': old[q][' '.join(b[u:v])]+=1
r=[w for w in nei if w in old]
print('vēl palikuši',len(r))
for w in sorted(r,key=str.lower):print(w,len(W[w]),'→',old[w].most_common(2),W[w][:5])
rest=[w for w in nei if w not in old]
print('pārējie',len(rest));json.dump(rest,open('rest.json','w'))
print(' '.join(f'{w}{len(W[w]) if len(W[w])>1 else ""}' for w in sorted(rest,key=str.lower)))
