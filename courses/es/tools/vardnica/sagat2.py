"""sagat2.py <l>: skaidrojošās kartītes (+ Meksika), 41 gramatikas lapa un vārdu saraksts (+ teikumi): esv/<l>/d2/rindas.json, rakst.tsv, noz.tsv. Otrs palīgs šos tekstus jau ir lasījis (23.–28.12.); te tikai vārdnīcu daļa.
rindas.json: [nr, fails, atslēga, veids, spāņu, latviešu, tulkojums]; fails: k-NN | mx | gram | vardi"""
import sys;from pam import *
l=sys.argv[1];V=Val(l);O=D+l+'/d2/';os.makedirs(O,exist_ok=True);R=[]
SK=set()
def add(f,k,t,es,lv,tr):
    if f=='mx':
        if tr in SK:return
    else:SK.add(tr);SK.add(tr.replace('*','').replace('_',''))
    if tr and tr!=lv:R.append([len(R)+1,f,k,t,es,lv,tr])
def bl(p):return [b.rstrip('\n').split('\n') for b in re.split(r'(?m)^(?=@ )',open(p,encoding='utf8').read()) if b.startswith('@ ')]
N=ES+'cards/nozimes/';PARI=[]
for p in sorted(glob.glob(N+'txt/*.txt')):
    b=os.path.basename(p)[:-4]
    A=bl(p);B=bl(N+f'tulk/{l}/{b}.txt');assert len(A)==len(B),(l,b,len(A),len(B))
    for x,y in zip(A,B):
        x=[r for r in x if r[:2] in('@ ','X ','E ','C ','T ','I ')];y=[r for r in y if r[:2] in('@ ','X ','E ','C ','T ','I ')];assert [r[0] for r in x]==[r[0] for r in y],(l,b,x[0],y[0])
        h=x[0][2:].split(' | ');es=h[0]
        for i,(r,s) in enumerate(zip(x,y)):
            t=r[0];k=f'{es}#{i}'
            if t=='@':add(b,k,'@',es,h[3],s[2:].split(' | ',1)[1])
            elif t=='E':e,v=r[2:].split(' = ',1);add(b,k,'E',e.replace('*',''),v,s[2:])
            elif t=='C':q=r[2:].split(' = ',2);z=s[2:].split(' = ',1);add(b,k,'C',q[0],q[1],z[0]);e,_,v=q[2].partition(' – ');add(b,k,'Ct',e,v,z[1])
            else:add(b,k,t,'',r[2:],s[2:])
def walk(a,b,p,f,e=''):
    if isinstance(a,dict):
        e=next((a[q] for q in('es','front','word') if isinstance(a.get(q),str)),e)
        for k in a:
            if k in b:walk(a[k],b[k],p+'/'+str(k),f,e)
    elif isinstance(a,list):
        for i,(x,y) in enumerate(zip(a,b)):walk(x,y,p+'/'+str(i),f,e)
    elif isinstance(a,str) and a!=b and re.search(LET,str(b)):add(f,p,'mx',e if e!=a else '',a,b)
mx=ES+'variants/mx/nozimes/'
walk(json.load(open(mx+'lv.json')),json.load(open(mx+l+'.json')),'','mx')
G=ES+'lessons/gramatika';fs=sorted(glob.glob(G+'-lv/*.json'))
for p in fs:
    q=G+f'/{l}/'+os.path.basename(p)
    if os.path.exists(q):walk(json.load(open(p)),json.load(open(q)),os.path.basename(p)[:-5],'gram')
def tsv(p):
    r=[x.split('\t') for x in open(p,encoding='utf8').read().split('\n') if x];return r[0],{x[0]:x for x in r[1:]}
h,a=tsv(ES+'lang/lv/vardi.tsv');h2,b=tsv(ES+f'lang/{l}/vardi.tsv');e=h2.index('es');g=h2.index('glosa')
for k,x in b.items():
    if k in a and len(x)>g:add('vardi',k,'v',x[e],a[k][h.index('glosa')],x[g])
json.dump(R,open(O+'rindas.json','w'),ensure_ascii=False);T={r[0]:r for r in R}
# pārbaudītie teksti: angļu kurss un spāņu nodarbības (30.12.)
KN={V.low(w) for v in json.load(open(f'{M.I18N}/{l}.json')).values() for w in V.toks(v)}
C=collections.OrderedDict()
for r in R:
    for w in V.toks(r[6]):
        if len(w)>1:C.setdefault(w,[]).append(r[0])
V.hun(list(C)+[w.lower() for w in C]);a=[];hf=0;ku=V.kurss()
for w,n in C.items():
    q=V.low(w)
    if q in ku or q in KN or any(x[0] for x in V.lib.get(q,())):continue
    if all(re.search(rf'(?<![^\W\d_]){re.escape(w)}(?![^\W\d_])',T[i][5]+' '+T[i][4],re.I) for i in n):continue
    s=V.rakst(w)
    # forma no pārbaudīta pamatvārda (locījumu tabula) = zināma
    if 'F' in s and any(x in ku or x in KN or any(y[0] for y in V.lib.get(x,())) for x in V.lem(w)[1:]):continue
    if 'H' in s and 'F' in s:hf+=1;continue  # rakstība UN locījumu tabula to zina
    a.append(('1-NAV' if not s else '2-H' if s=='H' else '3-HF' if 'H' in s else '4-F',w,n))
a.sort(key=lambda x:x[0])
with open(O+'rakst.tsv','w') as f:
    f.write('grupa\tvārds\tvietas\tkur\tspāņu | latviešu | tulkojums\tskaidrojums\n')
    for g,w,n in a:
        r=T[n[0]];t=clean(r[6]);i=t.find(w);f.write('\t'.join([g,w,','.join(map(str,n[:4]))+('…%d'%len(n) if len(n)>4 else ''),r[1],f'{r[4][:45]} | {"" if r[4] else clean(r[5])[:60]} | {t[max(0,i-32):i+len(w)+28]}',V.sk(w)[:80]])+'\n')
# nozīmes: virsraksti, C vārdi, vārdu saraksts
q=0;b=[]
for r in R:
    if r[3] not in('@','C','v') or not r[4]:continue
    q+=1;P=[V.low(x).strip() for x in re.split(r'[;,/•]',re.sub(r'\([^)]*\)','',clean(r[6]))) if x.strip()];LP={x.strip().lower() for x in re.split(r'[;,/•]',re.sub(r'\([^)]*\)','',r[5]))};K=set()
    for e in re.split(r' • |, ',r[4]):K|=en_keys(e)
    ok=0
    for p in P:
        S={p}
        for w in p.split():S|=set(V.lem(w))
        h=any(z[0] and LP&{y.strip().lower() for y in z[1].split('•')} for x in S for z in V.lib.get(x,()))
        if not h and l=='en':h=re.sub(r'^(the|a|an|to) ','',p) in K
        if not h:h=any(x in E for k in K for E in (V.en2l(k),) for x in S)
        ok+=bool(h)
    if ok<len(P):b.append((r,ok))
with open(O+'noz.tsv','w') as f:
    f.write('nr\tfails\tspāņu\tlatviešu\ttulkojums\tspāņu vārds angliski\ttulkojuma vārdi avotos\n')
    for r,ok in b:f.write('\t'.join([str(r[0]),r[1],r[4],r[5],r[6],' | '.join(x for e in re.split(r' • |, ',r[4]) for x in es_en(e)[:3])[:100],' ¦ '.join(filter(None,(V.sk(w,60) for w in V.toks(r[6])[:3])))[:110]])+'\n')
print(l,'rindas',len(R),collections.Counter(r[1][:2] for r in R),'vārdi',len(C),'rakst',collections.Counter(x[0] for x in a),'H+F izlaisti',hf,os.path.getsize(O+'rakst.tsv')//1000,'KB; nozīmes',q,'jāskatās',len(b),os.path.getsize(O+'noz.tsv')//1000,'KB')
