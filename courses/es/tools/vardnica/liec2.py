"""liec2.py <l> [rada [no]] : esv/<l>/d2/*/ieteikumi.tsv + d2/lemumi.tsv (nr TAB N TAB iemesls | nr TAB R TAB veco TAB jauno TAB iemesls | +nr TAB veco TAB jauno TAB iemesls) -> kartītes (tulk + json), Meksika, gramatika, lang/<l>/vardi.tsv + labojumi.tsv; žurnāls parbaude/d2/<l>.tsv"""
import sys,json,glob,re,os,subprocess,collections
ES=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/';l=sys.argv[1];O=f'/home/claude/w/esv/{l}/d2/'
R={r[0]:r for r in json.load(open(O+'rindas.json'))};X=[];bad=[]
for p in sorted(glob.glob(O+'*/ieteikumi.tsv')):
    for s in open(p,encoding='utf8').read().split('\n'):
        q=s.rstrip('\r').split('\t')
        if len(q)<4 or not q[0].strip().isdigit():
            if s.strip():bad.append(s[:120])
            continue
        X.append((int(q[0]),q[1].strip(),q[2],q[3],q[4] if len(q)>4 else '',p.split('/')[-2]))
seen=set();X=[x for x in X if not((x[0],x[2],x[3]) in seen or seen.add((x[0],x[2],x[3])))]
L={};P=[];f=O+'lemumi.tsv'
if os.path.exists(f):
    for s in open(f,encoding='utf8').read().split('\n'):
        q=s.split('\t')
        if not s.strip():continue
        if s[0]=='+':P.append((int(q[0][1:]),'C',q[1],q[2],q[3] if len(q)>3 else '','Claude'))
        else:
            for i in q[0].split(','):L[int(i)]=q[1:]
if len(sys.argv)>2:
    no=int(sys.argv[3]) if len(sys.argv)>3 else 0
    for x in X:
        r=R[x[0]]
        if x[0]<no:continue
        v=r[6].replace(x[2],x[3],1) if r[1]=='vardi' else f'«{x[2][:60]}» → «{x[3][:60]}»'
        print(x[0],x[1]+('' if r[1]=='vardi' else ' '+r[1]),r[4][:32],'|',(r[6] if r[1]=='vardi' else '')[:60],'⇒',v[:90])
    print('nederīgas',bad);sys.exit()
# iepriekšējā gājienā ieliktie teksti (d2/mainitas-v1.txt): kartītē tagad var būt starpvariants
V1={};f=O+'mainitas-v1.txt'
if os.path.exists(f):
    for m in re.finditer(r'(?m)^(\d+) \| .*\n   BIJA: .*\n   IR:   (.*)$',open(f,encoding='utf8').read()):V1[int(m[1])]=m[2]
T={};z=[];C=collections.Counter()
for x in X+P:
    n,a,v,j,ie,av=x;r=R[n];q=L.get(n);t=T.get(n,r[6])
    if q and av!='Claude':
        if q[0]=='N':C['noraidīts']+=1;z.append((n,r[1],r[2],r[4],'noraidīts',v,j,ie+' || Claude: '+(q[1] if len(q)>1 else ''),a+av));continue
        v,j=q[1],q[2];ie+=' || Claude: '+(q[3] if len(q)>3 else '')
    if n in T and j in t:C['dublis']+=1;continue
    if t.count(v)!=1:
        if j in t:C['dublis']+=1;continue
        print('KONFLIKTS',n,v,'→',j,'|',t[:150]);C['konflikts']+=1;continue
    T[n]=t.replace(v,j);C['pieņemts']+=1;z.append((n,r[1],r[2],r[4],'ielikts',v,j,ie,a+av))
T={n:t for n,t in T.items() if t!=R[n][6]}
for n,t in T.items():
    p=[x.strip().lower() for x in t.split('•')]
    if len(set(p))<len(p) or t.count('_')%2 or t.count('*')%2 or t.count('_')!=R[n][6].count('_') and R[n][1]!='vardi':print('PĀRBAUDI',n,t[:150])
by=collections.defaultdict(dict)
for n in T:by[R[n][1]][n]=T[n]
N=ES+'cards/nozimes/';km=[]
for fl,D in by.items():
    if fl.startswith('k-') or fl.startswith('par'):
        p=N+f'tulk/{l}/{fl}.txt';B=re.split(r'(?m)^(?=@ )',open(p,encoding='utf8').read())
        for n,t in D.items():
            es,i=R[n][2].rsplit('#',1);i=int(i);hit=0
            for bi,b in enumerate(B):
                if not b.startswith('@ '+es+' |'):continue
                Z=b.split('\n');k=[m for m,s in enumerate(Z) if s[:2] in('@ ','X ','E ','C ','T ','I ')][i];s=Z[k];old=next((o for o in(t,R[n][6],V1.get(n)) if o and o in s),R[n][6])
                if old in s and s.count(old)>=1:
                    a=s.index(old) if R[n][3]!='Ct' else s.index(' = ')+3
                    if s[a:a+len(old)]==old:Z[k]=s[:a]+t+s[a+len(old):];hit+=1;B[bi]='\n'.join(Z)
                elif t in s:hit+=1
            if hit!=1:print('NAV IELIKTS',n,fl,es,hit)
        open(p,'w',encoding='utf8').write(''.join(B));km.append(fl)
def setp(d,path,old,new,n):
    *a,z_=[int(x) if x.isdigit() else x for x in path]
    for k in a:d=d[k]
    if isinstance(d[z_],str):d[z_]=new
    else:print('NAV IELIKTS',n,path)
strip=lambda x:re.sub('[*_]','',x)
KK=[(R[n],t) for n,t in T.items() if R[n][1].startswith('k-')]
if 'mx' in by or KK:
    p=ES+f'variants/mx/nozimes/{l}.json';s=open(p).read();d=json.loads(s)
    # tās pašas kartītes Meksikas slānī: vienādie teksti un krāsas
    W=collections.defaultdict(dict)
    for r,t in KK:
      for b_ in(r[6],V1.get(r[0])):
        if not b_ or b_==t:continue
        es=r[2].rsplit('#',1)[0];W[es][strip(b_)]=strip(t);o_,n_=re.findall('_([^_]+)_',b_),re.findall('_([^_]+)_',t)
        if len(o_)==len(n_):W[es].update({x:y for x,y in zip(o_,n_) if x!=y})
    def wk(x,w):
        if isinstance(x,dict):return {k:wk(v,w) for k,v in x.items()}
        if isinstance(x,list):return [wk(v,w) for v in x]
        if isinstance(x,str):
            if x in w:return w[x]
            h,m,y=x.partition(' – ')
            if m and y in w:return h+m+w[y]
        return x
    d['kartites']=[wk(c,W[c['es']]) if c.get('es') in W else c for c in d['kartites']]
    for n,t in by.get('mx',{}).items():setp(d,re.split('/',R[n][2])[1:],R[n][6],t,n)
    ind=re.search(r'\n( +)',s);json.dump(d,open(p,'w'),ensure_ascii=False,indent=len(ind[1]) if ind else None,**({} if ind or ', ' in s[:300] else dict(separators=(',',':'))))
    BASE=json.loads(subprocess.run(['git','show',f'2e9cc5a8e:courses/es/variants/mx/nozimes/{l}.json'],cwd=ES,capture_output=True,text=True).stdout)
    MXN={t for t in by.get('mx',{}).values()}
    def acc(d,fix=False):
        o=set()
        for ci,c in enumerate(d['kartites']):
            for k,v in c['sectionAccents'].items():
                for i,x in enumerate(v if isinstance(v,list) else []):
                    if not isinstance(x,dict):continue
                    if k in('explanation','tip','important'):P,tx=x.get('purple',[]),c[k][i]
                    elif k=='examples':P,tx=(x.get('lv') or {}).get('purple',[]),c[k][i]['lv']
                    else:continue
                    for j,y in enumerate(P):
                        if y in tx:continue
                        if fix:
                            q=BASE['kartites'][ci]['sectionAccents'][k][i];q=(q.get('purple',[]) if k!='examples' else (q.get('lv') or {}).get('purple',[]))
                            cand=[q[j]] if j<len(q) else [];cand+=sorted(set(W.get(c['es'],{}).values())|MXN,key=len,reverse=True)
                            z_=next((w for w in cand if len(w)<60 and w in tx and w not in P),None)
                            if z_:P[j]=z_;continue
                        o.add((c['es'],k,i,y))
        return o
    q=acc(d,True)-acc(BASE);json.dump(d,open(p,'w'),ensure_ascii=False,indent=len(ind[1]) if ind else None,**({} if ind or ', ' in s[:300] else dict(separators=(',',':'))))
    if q:print('MX KRĀSAS',sorted(q))
if 'gram' in by:
    G=collections.defaultdict(dict)
    for n,t in by['gram'].items():a,_,b=R[n][2].partition('/');G[a][n]=(b.split('/'),t)
    tp=ES+f'lessons/gramatika/{l}/tulk.txt';tx=open(tp,encoding='utf8').read().split('\n')
    for a,D in G.items():
        p=ES+f'lessons/gramatika/{l}/{a}.json';s=open(p).read();d=json.loads(s)
        for n,(b,t) in D.items():
            setp(d,b,R[n][6],t,n);tx=[re.sub(r'^(\d+\|).*',lambda m:m[1]+t,y) if y.partition('|')[2].strip()==R[n][6].strip() else y for y in tx]
        ind=re.search(r'\n( +)',s);json.dump(d,open(p,'w'),ensure_ascii=False,indent=len(ind[1]) if ind else None,**({} if ind or ', "' in s[:300] else dict(separators=(',',':'))));
    open(tp,'w',encoding='utf8').write('\n'.join(tx))
if 'vardi' in by:
    V={R[n][2]:t for n,t in by['vardi'].items()};p=ES+f'lang/{l}/vardi.tsv';Y=open(p,encoding='utf8').read().split('\n');g=Y[0].split('\t').index('glosa')
    for i,s in enumerate(Y):
        q=s.split('\t')
        if q[0] in V:q[g]=V[q[0]];Y[i]='\t'.join(q)
    open(p,'w',encoding='utf8').write('\n'.join(Y))
    p=ES+f'lang/{l}/labojumi.tsv';s=open(p,encoding='utf8').read();Y=s.rstrip('\n').split('\n');Y=[y for y in Y if y.split('\t')[0] not in V]+[f'{k}\t{t}\tvārdnīcu pārbaude 2026-12-30' for k,t in V.items()];open(p,'w',encoding='utf8').write('\n'.join(Y)+'\n')
P_=ES+'tools/vardnica/parbaude/d2/';os.makedirs(P_,exist_ok=True)
open(P_+l+'.tsv','w').write('nr\tfails\tvieta\tspāņu\tlēmums\tbija\tir\tiemesls\tkas atzīmēja\n'+'\n'.join('\t'.join(map(str,x)) for x in z)+'\n')
open(O+'mainitas.txt','w').write('\n'.join(f'{n} | {R[n][1]} | {R[n][4]} | {R[n][5]}\n   BIJA: {R[n][6]}\n   IR:   {T[n]}' for n in sorted(T))+'\n')
if km:
    r=subprocess.run([sys.executable,'tools/check_nozimes_lang.py',l]+sorted(k for k in km ),cwd=ES,capture_output=True,text=True);print((r.stdout+r.stderr).strip().split('\n')[-1])
if bad:print('nederīgas',bad)
print(l,dict(C),'rindas',len(T),{k:len(v) for k,v in by.items()})
