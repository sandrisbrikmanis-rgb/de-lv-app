import glob,re,json,os,sys
from collections import defaultdict
E='/home/claude/de-lv-app/courses/en/lang/';W='/home/claude/w/'
rd=lambda p:[x.rstrip('\n').split('\t') for x in open(p,encoding='utf8')][1:]
GL=[r.rstrip('\n').split('\t') for r in open(W+'glosses.tsv',encoding='utf8')]
DE={r[0]:r for r in rd(E+'de/vardi.tsv')}; NZ={r[0]:r[1] for r in rd(E+'nozimes-en.tsv')}
bare=lambda s:re.sub(r'\s+',' ',re.sub(r'\([^)]*\)','',s)).strip(' .!?…,')
AR=re.compile(r"^(der/die|der|die|das|ein|eine|sich|el|la|los|las|un|una|l'|il|lo|gli|le|i|uno|o|η|ο|το|οι|τα) ?(?=\S)",re.I)
nt=lambda s:re.sub(r'[|·*]','',s).lower()
def full(r):  # galvas vārds ielikts ~ vietā
    h=nt(r[1]).split(',')[0].strip(); return h,' '+nt(' '.join(map(str,r[2:]))).replace('~',h)+' '
def D(l):
    d=json.load(open(W+(f'pons/{l}.json' if l!='en' else 'pons-en.json'))); o={}
    for k,v in d.items():
        i=defaultdict(list)
        for r in v:
            h,t=full(r); h=re.sub(r'\(.*?\)','',h).strip(); i[h].append(t)
            for y in h.split(' '): 
                if ' ' in h: i[y].append(h+t)
        o[k]=i
    return o
has=lambda t,w:re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',t) is not None
def forms(v):
    v=bare(v).lower(); s={v,AR.sub('',v)}; s|={re.sub(r' (se|si|się)$','',x) for x in list(s)}; return {x for x in s if x}
def ok(dic,l,a,b): # a=valodas vārds, b=otras puses vārdi (kopa); atrasts kādā virzienā
    A=forms(a); o=[k for k in dic if k!=l][0] if l!='enx' else None
    for x in A:
        for y in b:
            for h in {x,x.split(' ')[0],max(x.split(' '),key=len)}:
                for t in dic[l].get(h,[]):
                    if (h==x or has(t,x)) and has(t,y): return True
            for h in {y,y.split(' ')[0],max(y.split(' '),key=len)}:
                for t in dic[o].get(h,[]):
                    if (h==y or has(t,y)) and has(t,x): return True
    return False
def marked(l):
    V={r[0]:r for r in rd(E+l+'/vardi.tsv')}; c='de_gl' if l=='de' else l; ci=GL[0].index(c); B={r[0]:r[ci] for r in GL[1:]}; o=[]
    for f in sorted(glob.glob(W+l+'/out/f-*.txt')):
        for x in open(f,encoding='utf8'):
            p=x.rstrip('\n').split('|')
            if len(p)>2 and '!' in p[2] and p[0].strip() in V:
                i=p[0].strip()
                if V[i][4]!=p[1].strip(): continue
                old={bare(v).lower() for v in B[i].split(' • ')}
                new=[v for v in V[i][4].split(' • ') if bare(v).lower() not in old]
                o.append((i,V[i],new,'|'.join(p[3:])))
    return o
def raksti():
    n=0
    for l in 'bg bs cs da es et fi fr gr hr hu is it lb lt mk nb nl nn pl pt ro ru sk sl sq sr sv tr uk'.split():
        dg={x[0] for x in json.load(open(W+f'net/{l}-dig.json'))} if os.path.exists(W+f'net/{l}-dig.json') else None
        o=[]
        for i,r,new,why in marked(l):
            if dg is not None and i not in dg: continue
            o.append(f"{i}|{r[3]}|{NZ.get(i,'')}|{r[4]}|{' • '.join(new) or r[4]}|{DE[i][4]}|{why}")
        os.makedirs(W+f'net/{l}',exist_ok=True); open(W+f'net/{l}/lapa.txt','w',encoding='utf8').write('id|angļu|nozīme|glosa|PĀRBAUDĀMS|vācu|1. palīga iemesls\n'+'\n'.join(o)+'\n'); print(l,len(o),end=' '); n+=len(o)
    print('kopā',n)
