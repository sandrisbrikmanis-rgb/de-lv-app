import re,glob,sys,json
sys.path.insert(0,'/home/claude/w');import lod
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('lodS.json'));R=[]
for f in sorted(glob.glob('/home/claude/de-lv-app/courses/en/cards/tulk/lb/*.txt')):
    if 'NOTEIK' in f:continue
    b=f.split('/')[-1][:-4]
    for n,l in enumerate(open(f),1):
        if l[:2]=='@ ':
            en,_,h=l[2:].rstrip('\n').partition(' | ')
            for m in h.split(' • '):
                m0=re.sub(r'\([^)]*\)','',m).strip()
                for x in re.split(r', ',m0):
                    x=re.sub(r'^(Sech|sech|D’|d’|en|e|eng) ','',x.strip())
                    if x and ' ' not in x:R.append((b,n,en,m,x))
def en(x):
    out=[]
    for q in dict.fromkeys([x,x[:1].lower()+x[1:]]):
        s=lod.status(q)
        if s and s[1]:
            for i in dict.fromkeys(s[1]):
                t=lod.info(i);out.append(t)
    return out
W=list(dict.fromkeys(r[4] for r in R))
with ThreadPoolExecutor(8) as P:I=dict(zip(W,P.map(en,W)))
G={g:[] for g in range(1,10)}
sys.argv=['x'];src=open('lodgen.py').read();exec(src[src.index('def grp'):src.index("out=coll")])
k=0
for b,n,e,m,x in R:
    t=' | '.join(I[x]).lower();enp=' '.join(y.split(' / ')[-1] for y in t.split(' | ') )
    e0=re.sub(r'\(.*?\)','',e).strip().lower()
    st=e0[:-1] if e0.endswith('e') else e0
    if not t:G[grp(b)].append(f'{b}:{n}\t{e}\t{m}\tLOD nav atrasts');continue
    if not re.search(r'\b'+re.escape(st),enp):G[grp(b)].append(f'{b}:{n}\t{e}\t{m}\t'+t[:200])
    else:k+=1
for g in G:
    open(f'lodm-{g}.txt','w').write('\n'.join(G[g])+'\n');print(g,len(G[g]))
print('sakrīt',k,'no',len(R))
