"""frs.py [--sp] <vārdu fails> — ātrāka Fran šķirkļu lasīšana (kešs kā fran.py): id minējums pēc alfabēta ranga + tuvākie enkuri; ≥1 s starp pieprasījumiem"""
import sys,re,os,json,html,time,bisect,glob,requests
import fran;from fran import D,V,BEIGAS,SAK,slug,burti,key
S=requests.Session();S.headers['User-Agent']='Mozilla/5.0';last=[0];NREQ=[0]
def get(u):
    time.sleep(max(0,1.05-(time.time()-last[0])));last[0]=time.time()
    try:r=S.get(u,timeout=40);t=r.content.decode('utf-8','replace')
    except Exception as e:print('ERR',repr(e)[:100],flush=True);t='';time.sleep(10)
    NREQ[0]+=1;return t
fran.get=get
class Q:
    def __init__(s,d):
        s.d=d;I=json.load(open(D+'/idx.json'))[V[d]];E=[(int(n),w) for w,v in I.items() for n in v if n.isdigit()]
        s.cnt={w:len(v) for w,v in I.items()}
        old=sorted(x for x in E if x[0]<97000);new=[x for x in E if x[0]>=97000]
        # jaunos ieliek alfabētiski (bez diakritikas: minējums pēc blakus slugiem)
        P=[w.replace('-','') for _,w in old]
        # monotona aptuvenā secība: skaitīt, cik jauno ir pirms katra vecā (pēc pirmās vietas, kur kaimiņi der)
        import collections;pos=collections.defaultdict(list)
        for i,w in enumerate(P):pos[w].append(i)
        SP=sorted(set(P));L=[]
        for n,w in new:
            k=w.replace('-','');j=bisect.bisect(SP,k)
            c=[SP[x] for x in range(max(0,j-3),min(len(SP),j+3))]
            b=max(c,key=lambda x:(len(os.path.commonprefix([x,k])),-abs(len(x)-len(k))));L.append((pos[b][-1]+(0.5 if b<=k else -0.5),w))
        A=sorted([(i,w) for i,(_,w) in enumerate(old)]+L)
        s.rk={};s.slugs=[w for _,w in A]
        for r,(_,w) in enumerate(A):s.rk.setdefault(w,[]).append(r)
        s.known={};s.anch=[]   # id->key ; (rank,id)
        for p in glob.glob(f'{D}/lapas/{d}-*.json'):s.add(int(p.split('-')[-1][:-5]),json.load(open(p))[0])
        if not s.anch:
            for q in range(SAK[d][1],SAK[d][1]+12):
                s.lapa(q)
                if s.anch:break
    def add(s,i,h):
        if i in s.known:return
        s.known[i]=h
        r=s.rk.get(slug(h),[]) if h else []
        if len(r)==1:
            a=(r[0],i);k=bisect.bisect(s.anch,a);
            ok=(k==0 or s.anch[k-1][1]<i) and (k==len(s.anch) or s.anch[k][1]>i)
            if ok:s.anch.insert(k,a)
    def guess(s,r):
        k=bisect.bisect(s.anch,(r,0));a=s.anch[k-1] if k else None;b=s.anch[k] if k<len(s.anch) else None
        if a and b:return round(a[1]+(r-a[0])*(b[1]-a[1])/max(1,b[0]-a[0]))
        e=a or b;return e[1]+r-e[0]
    def lapa(s,i):
        r=fran.lapa(s.d,i)
        if r:s.add(i,r[0])
        return r
    def mekle(s,w):
        """[(id,virsraksts,teksts)]; [] = nav indeksā; None = nav atrasts"""
        sl=slug(w);R=s.rk.get(sl)
        if not R:return []
        t=key(w);O={}
        multi=len(R)
        for r0 in (R if multi<8 else R[:1]):
            i=s.guess(r0);tried=set();lo,hi=-1,10**9;hit=None
            for z in range(14):
                while i in tried:i+=1
                tried.add(i);r=s.lapa(i)
                if not r:break
                if slug(r[0])==sl:hit=i;break
                k=key(r[0]) if r[0] else ''
                rr=s.rk.get(slug(r[0])) if r[0] else None
                if rr:
                    q=min(rr,key=lambda x:abs(x-r0-(i-s.guess(r0))))
                    n=i+(r0-q)
                else:n=i+(1 if k<t else -1)
                if k and k<t:lo=max(lo,i)
                elif k:hi=min(hi,i)
                if n==i or n in tried or not lo<n<hi:
                    n=i+1 if k<t else i-1
                    while n in tried:n+=1 if k<t else -1
                i=n
            if hit:
                O[hit]=1
                if len(R)>1:
                    for z in(1,-1):
                        k=hit
                        while len(O)<len(R):
                            k+=z;r=s.lapa(k)
                            if not r or slug(r[0])!=sl:break
                            O[k]=1
            if len(O)>=len(R):break
        if not O:return None
        return sorted((i,*s.lapa(i)) for i in O)
if __name__=='__main__':
    a=sys.argv[1:];d='134' if '--sp' in a else '133';a=[x for x in a if x!='--sp'];lim=float(a[1]) if len(a)>1 else 1e9
    f=Q(d);W=[x.strip() for x in open(a[0]) if x.strip()];OUT=f'{D}/res{d}.json';RES=json.load(open(OUT)) if os.path.exists(OUT) else {}
    t=time.time();n=0
    def save():json.dump(RES,open(OUT+'.tmp','w'),ensure_ascii=False);os.replace(OUT+'.tmp',OUT)
    for w in W:
        if w in RES:continue
        m=f.mekle(w);RES[w]=m if m is None else [o[0] for o in m];n+=1
        if n%25==0:save();print(n,len(W),NREQ[0],round((time.time()-t)/n,2),w,sum(v is None for v in RES.values()),flush=True)
        if time.time()-t>lim:break
    save();print('BEIDZIES' if len([w for w in W if w not in RES])==0 else 'TURPINĀT',n,NREQ[0],'nav atrasti',[w for w in W if RES.get(w,1) is None][:40])
