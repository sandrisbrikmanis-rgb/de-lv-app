"""sagat.py <l>: nodarbību un 6 lapu darba lapas. esv/<l>/tr.json (visi teksti), rakst.tsv (vārdi bez pārbaudīta avota), noz.tsv (vārdiņi, kuru nozīmi avoti automātiski neapstiprina), lasit/<A|B>/NN.txt (2. palīgam, ar tīšām kļūdām)"""
import random,sys;from pam import *;import es_sync
l=sys.argv[1];V=Val(l);O=D+l+'/';os.makedirs(O,exist_ok=True)
lv=json.load(open(M.I18N+'/lv.json'));tr=json.load(open(f'{M.I18N}/{l}.json'))
if any(k not in tr for k in lv):tr=es_sync.pilns(l,tr);json.dump({k:tr[k] for k in lv},open(f'{M.I18N}/{l}.json','w'),ensure_ascii=False,indent=0,sort_keys=True)
U=units();R=[(n,k,vt,f,es,L,tr[k]) for n,k,vt,f,es,L in U];json.dump(R,open(O+'rindas.json','w'),ensure_ascii=False)
# 1. rakstība
C=collections.OrderedDict()
for r in R:
    if r[3]=='ipa':continue
    for w in V.toks(re.sub(r'\([^)]*[A-ZČŅА-ЯЁΑ-Ω]{2,}[^)]*\)',' ',r[6])):
        if len(w)>1:C.setdefault(w,[]).append(r[0])
V.hun(list(C)+[w.lower() for w in C]);T={r[0]:r for r in R};a=b=0
with open(O+'rakst.tsv','w') as f:
    f.write('grupa\tvārds\tavoti\tvietas\tpiemērs (spāņu | latviešu | tulkojums)\tskaidrojums\n')
    X=[]
    for w,n in C.items():
        if all(re.search(rf'(?<![^\W\d_]){re.escape(w)}(?![^\W\d_])',T[i][5]+' '+T[i][4],re.I) for i in n):continue  # galotnes, spāņu un latviešu īpašvārdi, kas ir arī avotā
        s=V.rakst(w)
        if 'B' in s or 'K' in s or (l=='en' and 'H' in s and V.sk(w)):continue
        g='1-NAV' if not s else '2-tikai rakstība';X.append((g,w,s or '-',n))
    for g,w,s,n in sorted(X,key=lambda x:x[0]):
        r=T[n[0]];f.write('\t'.join([g,w,s,','.join(map(str,n[:6])),f'{r[4][:70]} | {r[5][:80]} | {clean(r[6])[:110]}',V.sk(w)[:300]])+'\n');a+=1;b+=g[0]=='1'
# 2. vārdiņu nozīme
q=m=0
with open(O+'noz.tsv','w') as f:
    f.write('nr\tspāņu\tlatviešu\ttulkojums\tspāņu vārda skaidrojums (angliski)\ttulkojuma skaidrojums avotos\n')
    for r in R:
        if r[3]!='lv' or not r[4] or len(r[4].split())>4 or re.match(r'(yo|tú|él|ella|usted|nosotros|vosotros|ellos|ustedes)\b.* ',r[4]) or re.search('[?!]',r[4]):continue
        q+=1;P=[V.low(x).strip() for x in re.split(r'[;,/•]',re.sub(r'\([^)]*\)','',clean(r[6]))) if x.strip()];LP={x.strip().lower() for x in re.split(r'[;,/•]',re.sub(r'\([^)]*\)','',r[5]))};K=en_keys(r[4]);ok=0
        for p in P:
            t=p.split();S=set()
            for w in t:S|=set(V.lem(w))
            S.add(p);h=0
            for x in S:
                if any(z[0] and LP&{y.strip().lower() for y in z[1].split('•')} for z in V.lib.get(x,())):h=1
            if not h and l=='en':h=any(p==k or re.sub(r'^(the|a|an|to) ','',p)==k for k in K)
            if not h:
                E=set()
                for k in K:E|=V.en2l(k)
                h=any(x in E for x in S)
            ok+=bool(h)
        if P and ok==len(P):continue
        m+=1;f.write('\t'.join([str(r[0]),r[4],r[5],r[6],' | '.join(es_en(r[4]))[:260],' ¦ '.join(filter(None,(V.sk(w,110) for w in V.toks(r[6])[:4])))[:330]])+'\n')
print(l,'teksti',len(R),'dažādi vārdi',len(C),'rakst',a,'t.sk. NAV',b,'vārdiņi',q,'nozīme jāskatās',m)

# 3. lasīšanas lapas ar tīšām kļūdām (2. palīgam)
rnd=random.Random(sum(map(ord,l))*7919);ip={}
for r in R:
    if r[3]=='ipa':ip.setdefault(r[4],r)
L=[r for r in R if r[3]!='ipa'];TX={r[0]:r[6] for r in L};cand=[r for r in L if r[3]=='lv' and r[4] and len(V.toks(r[6]))>=3 and '*' not in r[6]];rnd.shuffle(cand);zem={0:0,1:0};K=[]
def liec(r):
    t=r[6];W_=[w for w in V.toks(t) if len(w)>=4 and w[0].islower() and t.count(w)==1];rnd.shuffle(W_);v=len(K)%4
    for w in W_:
        if v==0 and len(w)>=6:
            i=rnd.randrange(2,len(w)-2);x=w[:i]+w[i+1:]
            if not V.rakst(x):return w,x,'burts'
        elif v in(1,2) and V.db['formas']:
            fs=[]
            for q in V.lem(w)[1:3]:fs+=[V.low(a) for (a,) in V.db['formas'].execute('select f from formas join lemmas on lemmas.id=formas.l where lemmas.l=?',(q,)) if ' ' not in a]
            fs=[a for a in dict.fromkeys(fs) if a!=V.low(w) and a[:2]==V.low(w)[:2] and a[-1:]!=w[-1:]];rnd.shuffle(fs);fs=[a for a in fs[:12 if l=='tr' else None] if ('K' in V.rakst(a) or l=='en' and 'H' in V.rakst(a))]
            if fs:return w,rnd.choice(fs),'locījums'
        elif v==3:
            o=[q for q in cand if q[0]!=r[0] and len(V.toks(q[6]))>=3];q=rnd.choice(o);y=[z for z in V.toks(q[6]) if len(z)>=5 and z[0].islower() and z[-1]==w[-1] and z not in t]
            if y:return w,y[0],'nozīme'
half=len(L)//2;pos={r[0]:(0 if i<half else 1) for i,r in enumerate(L)}
for r in cand:
    if len(K)>=16:break
    p=pos[r[0]]
    if zem[p]>=8:continue
    z=liec(r)
    if z:TX[r[0]]=re.sub(rf'(?<![^\W\d_]){re.escape(z[0])}(?![^\W\d_])',z[1],r[6],count=1);K.append((r[0],'AB'[p],*z));zem[p]+=1
os.makedirs(D+'.t',exist_ok=True);json.dump(K,open(D+f'.t/{l}.json','w'),ensure_ascii=False)
import shutil;shutil.rmtree(O+'lasit',ignore_errors=True)
for p in(0,1):
    os.makedirs(O+f'lasit/{"AB"[p]}');buf='';n=1
    def out():
        global buf,n
        if buf:open(O+f'lasit/{"AB"[p]}/{n:02d}.txt','w').write(buf);n+=1;buf=''
    for r in L:
        if pos[r[0]]!=p:continue
        s=f'{r[0]} | {r[2]}{"" if r[3]=="lv" else " "+r[3]} | {r[4][:260]} | {r[5]} | {TX[r[0]]}'+(f' {{{ip[r[4]][0]}: {ip[r[4]][6]}}}' if r[4] and r[4] in ip and r[3]=='lv' else '')+'\n'
        if len(buf.encode())+len(s.encode())>21500:out()
        buf+=s
    out()
print('  lasāmie faili',len(glob.glob(O+'lasit/*/*')),'tīšās',len(K),collections.Counter(k[4] for k in K))
