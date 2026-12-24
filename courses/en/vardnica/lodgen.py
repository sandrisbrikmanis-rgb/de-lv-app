import re,glob,json,sys,collections
sys.path.insert(0,'/home/claude/w');import lod
S=json.load(open('lodS.json'));bad=json.load(open('lodbad.json'))
def gen(w):
    s=S.get(w)
    if not s or s[0] not in('JA','N-LIKUMS'):return None
    g=set()
    for q in(w,w+'n',w+'nn'):
        for x in lod.search(q) or []:
            if x['word_lb']==q and x['pos'].startswith('SUBST') :g|=set(re.findall(r'\+([MFN])\b',x['pos'])) or {'?'}
        if g:break
    return g
P={}
def plsame(w):
    if w in P:return P[w]
    r=False
    for i in S[w][1]:
        t=lod.info(i);m=re.search(r'Pl\. ([^;)]*)',t)
        if m and any(x.strip().split()[-1:]==[w] or x.strip().split()[-1:]==[w+'n'] for x in re.split(r'[/,]',m[1])):r=True
    P[w]=r;return r
D={'d’':'FN','de':'M','den':'M','eng':'F','en':'MN','e':'MN','der':'F','enger':'F','dem':'MN','engem':'MN','am':'MN','vum':'MN','zum':'MN','beim':'MN','um':'MN','virum':'MN','säi':'MN','mäi':'MN','däi':'MN','säin':'MN','mäin':'MN','däin':'MN','seng':'F','meng':'F','deng':'F','keng':'F','dës':'FN','dësen':'M','dëse':'M','dëst':'N','dësem':'MN','dat':'N','kee':'MN','keen':'MN','senger':'F','menger':'F','denger':'F','sengem':'MN','mengem':'MN','dengem':'MN','dësem':'MN','deem':'MN'}
def grp(f):
    m=re.search(r'k-(\d\d)',f)
    if 'papildus' in f:return 9
    if not m:return 1
    return min(9,(int(m[1])-1)//3+1)
out=collections.defaultdict(list);cache={}
for f in sorted(glob.glob('/home/claude/de-lv-app/courses/en/cards/tulk/lb/*.txt')):
    if 'NOTEIK' in f:continue
    b=f.split('/')[-1][:-4]
    for n,l in enumerate(open(f),1):
        if not re.match(r'[@XECTI] ',l):continue
        t=re.sub(r'\*[^*]+\*','*',l[2:]).replace('_','')
        for m in re.finditer(r"(?<![A-Za-zÀ-ÿ])([Dd]’|[A-Za-zÀ-ÿ]+ )((?:[a-zà-ÿ]+ )?)([A-ZÄËÉÖÜ][a-zà-ÿé-]+)",t):
            a=m[1].strip().lower();adj=m[2].strip();w=m[3]
            if a not in D or (adj and (adj in D or not re.search(r'(en|e|t|er|g|ch)$',adj))):continue
            if w not in cache:cache[w]=gen(w)
            g=cache[w]
            if g and '?' not in g and not g&set(D[a]):
                if a in('d’','seng','meng','deng','keng','dës','der','enger','den') and plsame(w):continue
                if a in('den','der') and S[w][0]=='N-LIKUMS':continue
                out[grp(b)].append(f'{b}:{n}\t{m[0]}\tLOD dzimte {"/".join(sorted(g))}')
unk=collections.defaultdict(list);W=json.load(open('lodW.json'))
for k,name in(('no','nav ne LOD, ne Hunspell'),('hs','nav LOD, ir Hunspell')):
    for w in bad[k]:
        for p in W[w][:1]:pass
        g=sorted({grp(p.split(':')[0]) for p in W[w]})
        unk[g[0]].append((k,w,S[w],W[w]))
for g in range(1,10):print(g,'dzimte',len(out[g]),'vārdi',len(unk[g]))
for g in range(1,10):
    with open(f'/home/claude/w/lodg-{g}.txt','w') as F:
        F.write('## DZIMTE (artikuls neatbilst LOD dzimtei)\n'+'\n'.join(out[g])+'\n## VĀRDI, KURU NAV LOD (faila rinda aiz vārda)\n')
        for k,w,s,p in unk[g]:F.write(f'{w}\t{"-" if k=="no" else "Hunspell pazīst"}{" LOD: KĻŪDAINA RAKSTĪBA" if s[0]=="KĻŪDA" else ""}\t{" ".join(p[:12])}\n')
print('\n'.join(x for g in out for x in out[g][:12]))
