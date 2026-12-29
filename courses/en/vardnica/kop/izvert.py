"""python3 kop/izvert.py <l> rada [no]        visas palīgu atzīmes ar numuriem un pilnu rindu → arī kt/<l>/saraksts.json; tīšās kļūdas atsevišķi
python3 kop/izvert.py <l> liec <kārta>   lemumi: kt/<l>/lemumi-<kārta>.txt: „n +”, „n - iemesls”, „n = jaunais teksts || iemesls”, „+ vieta || vecais || jaunais || iemesls” (Claude paša)
Žurnāls: cards/tulk/parbaude/<l>-vardnica/<fails>.tsv un lessons/i18n/parbaude/<l>-vardnica.tsv; noraidītie kt/<l>/noraiditie.tsv"""
import sys;from pamats import *
l,c=sys.argv[1:3];K=f'kt/{l}/';T=R+f'cards/tulk/{l}/';import saraksti as Z
def rowmap():
    M={};cnt=None
    for b,n,k,en,t in cards(l):
        if k=='@':cnt=collections.Counter();s=Z.AV[b,n]
        else:cnt[k]+=1;s=Z.AV[b,n]
        M[f'{b}:{n}']=(k,en,t,s)
    for f,i,_,en,t,lv in lessons(l):M[f'nod:{i}']=('L',en,t,f'{en} = {lv}')
    return M
def rd(kar):
    o=[]
    for g in ([f'{K}1/ieteikumi-*.tsv',f'{K}2/atzimes-*.tsv'] if kar=='1' else [f'{K}{kar}/*.tsv']):
        for p in sorted(glob.glob(g)):
            for s in open(p):
                x=s.rstrip('\n').split('\t')
                if len(x)<5:
                    if s.strip():print('?? slikta rinda',p,s[:120])
                    continue
                o.append([x[0].strip().replace(' E','').replace(' C',''),x[1],x[2],x[3],x[4],p.split('/')[-2]+'/'+os.path.basename(p)[:-4].split('-')[-1]])
    return o
if c=='rada':
    kar=sys.argv[3] if len(sys.argv)>3 else '1';M=rowmap();S={x[1]:x for x in json.load(open(f'.t/{l}.json'))} if kar in('1','3') else {};fnd=set();O=collections.OrderedDict()
    NO={tuple(x.rstrip('\n').split('\t')[:3]) for x in open(K+'noraiditie.tsv')} if os.path.exists(K+'noraiditie.tsv') else set();DN={(x.split('\t')[0]) for x in open(K+'ieliktie.tsv')} if os.path.exists(K+'ieliktie.tsv') else set()
    for p in glob.glob(f'.t/{l}-*.json'):
        if kar=='1':S.update({x[1]:x for x in json.load(open(p))})
    for v,ab,a,b,w,src in rd(kar):
        if '/' in v:continue
        if v not in M:print('?? vietas nav',v,a,b);continue
        k,en,t,s=M[v];note=''
        if (v,a,b) in NO or (v in DN and b.strip('_ ') in t and a not in t):continue
        for p in('E ','C ','X ','T ','I ','@ '):
            if a.startswith(p) and a not in t:a=a[2:];b=b[2:] if b.startswith(p) else b
        if v in S and src[0] in '23' and a not in t and a in S[v][3]:fnd.add(v);continue
        if v in S and src[0] in '23' and a in S[v][3] and S[v][3].replace(a,b,1)==S[v][2]:fnd.add(v);continue
        if a not in t:note=' !!NAV RINDĀ'
        elif t.count(a)>1:note=' !!VAIRĀKAS'
        key=(v,t.replace(a,b,1) if not note else a+b)
        if key in O:O[key][6]+='+'+src;O[key][5]+=' ‖ '+w
        else:O[key]=[v,ab,a,b,note,w,src]
    if S:
        print('TĪŠĀS: atrastas',len(fnd),'no',len(S));P=collections.Counter(S[v][0] for v in fnd);print('  pa daļām',dict(P))
        for v in S:
            if v not in fnd:print('  NAV ATRASTA',S[v][0],v,'|',S[v][2][:80],'→',S[v][3][:80])
    import nodk
    L=list(O.values());json.dump(L,open(K+f'saraksts-{kar}.json','w'),ensure_ascii=False)
    for i,(v,ab,a,b,nt,w,src) in enumerate(L,1):
        k,en,t,s=M[v];s=s+('  [ANGĻU VIETAS: '+' ¦ '.join(nodk.ctx(v[4:]))+']' if v[:3]=='nod' and len(nodk.ctx(v[4:]))>1 else '');print(f'#{i} {v} {k} {ab} {src}{nt} | {s[:230]}\n   {t[:260]}\n   «{a}» → «{b}» | {w[:230]}')
else:
    kar=sys.argv[3];L=json.load(open(K+f'saraksts-{kar}.json')) if os.path.exists(K+f'saraksts-{kar}.json') else [];M=rowmap();P=[];N=[];used=set()
    for s in open(K+f'lemumi-{kar}.txt'):
        s=s.rstrip('\n')
        if not s.strip() or s[0]=='#':continue
        if s[:2]=='+ ':x=[y.strip(' ') if i!=1 and i!=2 else y for i,y in enumerate(s[2:].split(' || '))];P.append((x[0],x[1],x[2],x[3]+'. Atrada Claude'));continue
        m=re.match(r'([\d, -]+?) ([+=-])(?: (.*))?$',s)
        if not m:print('?? lēmums',s);continue
        nn=[]
        for q in m[1].replace(' ','').split(','):
            a,_,b=q.partition('-');nn+=range(int(a),int(b or a)+1)
        for n in nn:
            used.add(n);v,ab,a,b,nt,w,src=L[n-1]
            if m[2]=='+':P.append((v,a,b,w))
            elif m[2]=='-':N.append((v,a,b,w,m[3] or '',src))
            else:x=m[3].split(' || ');P.append((v,a,x[0],(x[1] if len(x)>1 else w)+'. Claude pārrakstīja palīga ieteikumu'))
    miss=[i for i in range(1,len(L)+1) if i not in used]
    if miss:sys.exit(f'nav lēmuma: {miss}')
    F={};J=collections.defaultdict(list);LM=LSN();lp=R+f'lessons/i18n/{l}.json';raw=open(lp).read();d=json.loads(raw);NK={i:LM.key(t) for i,t,_ in LM.order()};ok=0;I=[]
    for v,a,b,w in P:
        f,n=v.split(':');n=int(n)
        if f=='nod':
            t=d[NK[n]]
            if t.count(a)!=1:print('NEIELIKTS',v,t.count(a),a,'|',t);continue
            d[NK[n]]=t.replace(a,b);J['nod'].append(f'{n}\t{t}\t{d[NK[n]]}\t{w}')
        else:
            q=F.setdefault(f,open(T+f+'.txt').read().split('\n'));t=q[n-1]
            if t.count(a)!=1:print('NEIELIKTS',v,t.count(a),a,'|',t);continue
            q[n-1]=t.replace(a,b);J[f].append('\t'.join([M[v][1],'A',t,q[n-1],w]))
        ok+=1;I.append('\t'.join([v,M[v][3],M[v][2],M[v][2].replace(a,b,1),w]))
    for f,q in F.items():open(T+f+'.txt','w').write('\n'.join(q))
    for ind in(None,0,1,2):
        if json.dumps(json.loads(raw),ensure_ascii=False,indent=ind)==raw.rstrip('\n'):break
    if J.get('nod'):open(lp,'w').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else ''))
    os.makedirs(R+f'cards/tulk/parbaude/{l}-vardnica',exist_ok=True)
    for f,x in J.items():open(R+(f'lessons/i18n/parbaude/{l}-vardnica.tsv' if f=='nod' else f'cards/tulk/parbaude/{l}-vardnica/{f}.tsv'),'a').write('\n'.join(x)+'\n')
    open(K+'noraiditie.tsv','a').writelines('\t'.join(x)+'\n' for x in N);open(K+'ieliktie.tsv','a').writelines(x+'\n' for x in I);print('ielikts',ok,'no',len(P),'noraidīts',len(N))
