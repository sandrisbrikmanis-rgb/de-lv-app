import json,glob,re
D='/home/claude/w/es/courses/es/variants/mx/'
L={x.strip() for x in open(D+'nozimes/nb.json',encoding='utf-8')}
left=[(a,b) for a,b in json.load(open('/tmp/mx.json')) if b not in L]
print('MX vēl nav:',len(left))
strip=lambda s:re.sub('[*_]','',s)
src=glob.glob(D+'nozimes-darbs/tulk/nb/*.txt')+[D+'nozimes-darbs/kopeji.tsv']
def val(x):
    x=x.strip().rstrip(',');m=re.match(r'^"(\w+)": (".*")$',x)
    try:return json.loads(m[2] if m else x)
    except Exception:return x
for a,b in left:
    A,Z=val(a),val(b);h=0
    for p in src:
        S=open(p,encoding='utf-8',newline='').read().split('\n');ch=0
        for j,l in enumerate(S):
            c=l.split('\t')
            if strip(c[-1])!=A or('kopeji' in p and c[0]!='nb'):continue
            out='';q=0;t=c[-1]
            # pārnes atšķirības, saglabājot zīmes; garums vienāds
            if len(A)==len(Z):
                for ch1 in t:
                    if ch1 in '*_':out+=ch1
                    else:out+=Z[q];q+=1
            else:print('garums',A,Z);continue
            c[-1]=out;S[j]='\t'.join(c);ch+=1
        if ch:open(p,'w',encoding='utf-8',newline='').write('\n'.join(S));h+=ch
    if h!=1:print(h,A[:150])
