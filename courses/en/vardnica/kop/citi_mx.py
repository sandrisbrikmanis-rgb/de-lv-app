"""python3 kop/citi_mx.py <zars-mape> <l>: Meksikas kartīšu atlikums → nozimes-darbs avotos (zīmes *_ saglabā); pēc tam vēlreiz mx_nozimes_buve.py buve <l>"""
import sys,json,glob,re,difflib
D=sys.argv[1].rstrip('/')+'/courses/es/variants/mx/';l=sys.argv[2]
L={x.strip() for x in open(D+f'nozimes/{l}.json',encoding='utf-8')}
left=[(a,b) for a,b in json.load(open(f'/home/claude/w/{l}/mx-atlikums.json')) if b not in L]
strip=lambda s:re.sub('[*_]','',s)
def val(x):
    x=x.strip().rstrip(',');m=re.match(r'^"(\w+)": (".*")$',x)
    try:return json.loads(m[2] if m else x)
    except Exception:return x
def merge(t,A,Z):
    pos=[];q=0                      # zīmju vietas tīrajā tekstā
    for c in t:
        if c in '*_':pos.append((q,c))
        else:q+=1
    mp={}
    for tag,i,j,k,m in difflib.SequenceMatcher(None,A,Z,autojunk=False).get_opcodes():
        for u in range(i,j+1):mp.setdefault(u,k+(u-i) if tag=='equal' else (k if u==i else m))
    ins=[(mp.get(p,len(Z)),c) for p,c in pos];o='';k=0
    for i in range(len(Z)+1):
        while k<len(ins) and ins[k][0]<=i:o+=ins[k][1];k+=1
        o+=Z[i:i+1]
    return o
src=glob.glob(D+f'nozimes-darbs/tulk/{l}/*.txt')+[D+'nozimes-darbs/kopeji.tsv']+glob.glob(D+f'nozimes-darbs/tulk/{l}/virsraksti.json')
print(l,'Meksikā vēl nav',len(left))
for a,b in left:
    A,Z=val(a),val(b);h=0
    for p in src:
        S=open(p,encoding='utf-8',newline='').read().split('\n');ch=0
        for j,x in enumerate(S):
            c=x.split('\t')
            if strip(c[-1])!=A or('kopeji' in p and c[0]!=l):continue
            c[-1]=merge(c[-1],A,Z);assert strip(c[-1])==Z,(c[-1],Z);S[j]='\t'.join(c);ch+=1;print('  ',p.split('/')[-1],j+1,c[-1][:170])
        if ch:open(p,'w',encoding='utf-8',newline='').write('\n'.join(S));h+=ch
    if h!=1:print('  ??',h,A[:170],'→',Z[:170])
