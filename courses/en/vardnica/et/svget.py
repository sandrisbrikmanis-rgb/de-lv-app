"""svget.py <saraksts.json atslēgas…> — Sõnaveeb lapas kešā et/sv/<kvots>.html.gz ; ≥1 s starp pieprasījumiem"""
import requests,time,gzip,os,sys,json,urllib.parse as U
os.makedirs('et/sv',exist_ok=True)
S=requests.Session();S.headers['User-Agent']='Mozilla/5.0 (curl-compatible; Orbiglot dictionary check)'
def path(w):return 'et/sv/'+U.quote(w,safe='')+'.html.gz'
def get(w):
    if os.path.exists(path(w)):return False
    for k in range(4):
        try:
            r=S.get('https://sonaveeb.ee/search/unif/dlall/dsall/'+U.quote(w),timeout=60)
            if r.status_code==200 and len(r.text)>50000:
                gzip.open(path(w),'wt').write(r.text);time.sleep(1);return True
            print(w,r.status_code,len(r.text),flush=True)
        except Exception as e:print(w,repr(e)[:150],flush=True)
        time.sleep(20*(k+1))
    print('NEIZDEVAS',w,flush=True)
if __name__=='__main__':
    L=[l.rstrip('\n') for l in open(sys.argv[1])];t=time.time();n=0
    for i,w in enumerate(L):
        if w and get(w):n+=1
        if n and n%100==0:print(i,len(L),round((time.time()-t)/n,2),flush=True)
    print('GATAVS',n)
