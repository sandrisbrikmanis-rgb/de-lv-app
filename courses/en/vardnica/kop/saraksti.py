"""python3 kop/saraksti.py <l> → <l>/lasit1/{L1a,L1b,L6}-NN.txt (≤21,5 KB), <l>/L0.txt (2+ avoti). ID: a…/b… (L1a = neviens avots, L1b = viens)."""
import sys;from pamats import *
l=sys.argv[1];V=Val(l);SRC=R+'cards/tulk/src/'
def rows(p):
    o={};c=None
    for s in open(p):
        s=s.rstrip('\n')
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[c,'@',0]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[c,s[0],cnt[s[0]]]=s
    return o
SR={os.path.basename(p)[:-4]:rows(p) for p in glob.glob(SRC+'*.txt')}
class _S(dict):
    def __init__(s):
        for b in SR:
            q=R+f'cards/tulk/{l}/{b}.txt'
            if not os.path.exists(q):continue
            A=[x.rstrip('\n') for x in open(SRC+b+'.txt') if re.match('[@XECTI] ',x)];B=[(i,x) for i,x in enumerate(open(q),1) if re.match('[@XECTI] ',x)];assert [x[0] for x in A]==[x[1][0] for x in B],b
            for a,(i,_) in zip(A,B):s[b,i]=a
AV=_S()
pons=lambda e:' / '.join(x[0][:150] for x in V.K.execute('select x from pons where en=? limit 3',(norm(e),)))
def items():
    cnt=None
    for b,n,k,en,t in cards(l):
        if k=='@':
            cnt=0;q=AV[b,n].split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ')
            for j,m in enumerate(t.split(' • ')):yield f'{b}:{n}',en,m,lv[j] if j<len(lv) else ''
        elif k=='C':e=AV[b,n][2:].split(' = ');yield f'{b}:{n}',e[0],t.split(' = ')[0],e[1]
    for f,i,_,en,m,lv in lessons(l):
        if en and m and '*' not in m and '{' not in m and len(m.split())<=4 and not re.search(r'[.?!—/=→;:]',m) and '…' not in m:yield f'nod:{i}',en,m,lv
def main():
    seen=set();o=collections.defaultdict(list)
    for v,en,m,lv in items():
        k=(norm(en),V.key(m))
        if k in seen or not k[1]:continue
        seen.add(k);z=max((V.hits(en,p) for p in re.split('[;,/] ',re.sub(r'\([^)]*\)','',m)) if V.key(p)),key=len,default=())
        if len(z)>=2:o['L0'].append(f'{v}\t{en}\t{m}\t{lv}\t{len(z)}')
        else:o['L1b' if z else 'L1a'].append('\t'.join([v,en,m,lv,'+'.join(z) or '-',V.expl(m,200 if z else 260)[:(420 if z else 620)],'PONS: '+pons(en)[:(90 if z else 170)]]))
    TXT={f'{x[0]}:{x[1]}':clean(x[4]) for x in list(cards(l))+list(lessons(l))}
    ENW=set(re.findall('[a-z]+',' '.join(open(p).read() for p in glob.glob(SRC+'*.txt')).lower()))
    W_=json.load(open(V.D+'W.json'));low=collections.defaultdict(list);cas={}
    for w,v in W_.items():low[V.low(w)]+=v;cas.setdefault(V.low(w),w)
    for w,v in sorted(low.items()):
        r=V.rakst(w);q=V.web(w)
        if len(w)<2 or (w in ENW and l not in('de','nl','sv') and not set(r)&set('HFVM')) or w in ENW and not set(r)&set('HFVM'):continue
        why=''
        if not set(r)&set('HFVM'):why='rakstības nav bezsaistes avotos'+(f'; {NORM[l]}: ir' if q and q[0] else f'; {NORM[l]}: NAV' if q else '')
        elif set(r)&set('HFVM')<={'H'} and V.fq(w)<5 and l in('sv','nl','de'):why='tikai Hunspell (saliktenis?), reti'
        elif set(r)&set('HFVM')<={'F'} :why='Hunspell nepazīst'
        else:
            D=[d for x in V.lem(w)[:2] for d in V.defs(x)]
            if D and all(re.search(r'colloq|slang|obsol|archaic|dated|dialect|rare|vulgar|regional|ugs|veraltet|разг|устар|прост|potoc|pot\.|przest|daw|fam|vulg|vieilli|vieux|desus|coloq|antiq|gross|volkst|verouderd|informeel|λαϊκ|παρωχ|eskimiş|halk ağzı|hovor|zast|kniž|arcaic|desuet|popolar|reg\.',x[4],re.I) for x in D):why='stila atzīme: '+D[0][4][:40]
        if why:x=TXT[v[0]];p=x.lower().find(w[:20]);o['L6'].append('\t'.join([cas[w],why,f'×{len(v)}',f'subt. {V.fq(w)}',V.expl(w,90)[:130],v[0],x[max(0,p-50):p+45]]))
    os.makedirs(V.D+'lasit1',exist_ok=True)
    for p in glob.glob(V.D+'lasit1/*'):os.remove(p)
    for n in('L1a','L1b','L6'):
        k=1;b=[];z=0
        for i,s in enumerate(o[n],1):
            s=(f'{n[2]}{i}\t' if n!='L6' else '')+s+'\n';y=len(s.encode())
            if z+y>21500:open(f'{V.D}lasit1/{n}-{k:02d}.txt','w').write(''.join(b));k+=1;b=[];z=0
            b.append(s);z+=y
        open(f'{V.D}lasit1/{n}-{k:02d}.txt','w').write(''.join(b));print(l,n,len(o[n]),'faili',k)
    open(V.D+'L0.txt','w').write('\n'.join(o['L0'])+'\n');print(l,'L0',len(o['L0']))
if __name__=='__main__':main()
