"""Bokmålsordboka: šķirkļi (nb/art.jsonl) visām kursa pamatformām; pa vienam ar pauzi, kešs. nbf.py [vārdi]"""
import json,os,sys,time,urllib.parse,requests
S=requests.Session();S.headers['User-Agent']='Orbiglot-dictionary-check/1.0'
from nkan import *
P='nb/art.jsonl';PF='nb/form.jsonl'
def get(u):
    for k in range(5):
        try:
            time.sleep(.2);r=S.get(u,timeout=40)
            if r.status_code==200:return r.json()
            if r.status_code==404:return None
            print('HTTP',r.status_code,u,flush=True)
            if r.status_code in(401,403,429):raise SystemExit('ATTEICA')
        except requests.RequestException as e:print(e)
        time.sleep(4*(k+1))
    raise SystemExit('tīkls '+u)
def load(p):return dict(json.loads(s) for s in open(p)) if os.path.exists(p) else {}
def arts(ids):
    C=load(P);T=[i for i in dict.fromkeys(ids) if str(i) not in C];print('vajag',len(T),flush=True)
    with open(P,'a') as o:
        for n,i in enumerate(T,1):
            a=get(f'https://ord.uib.no/bm/article/{i}.json');o.write(json.dumps([str(i),a and {k:a.get(k) for k in('article_id','lemmas','body')}],ensure_ascii=False)+'\n')
            if n%200==0:o.flush();print(n,time.strftime('%H:%M:%S'),flush=True)
def forms(ws):
    C=load(PF)
    with open(PF,'a') as o:
        for w in dict.fromkeys(w.lower() for w in ws):
            if w not in C:
                r=(get(f'https://ord.uib.no/api/articles?w={urllib.parse.quote(w)}&dict=bm&scope=ei') or {}).get('articles',{}).get('bm',[]);C[w]=r;o.write(json.dumps([w,r],ensure_ascii=False)+'\n');o.flush()
    return C
if __name__=='__main__':
    if sys.argv[1:]:
        C=forms(sys.argv[1:]);arts([i for w in sys.argv[1:] for i in C[w.lower()]]);sys.exit()
    W=json.load(open('nb/W.json'));H={x.lower() for x in json.load(open('nb/heads0.json'))}
    en=set(json.load(open('nb/enw.json')));low={w.lower() for w in W};K=[]
    unk=[w for w in low if not an(w) and w not in en];print('formas',len(unk),flush=True)
    C=forms(unk);K+=[i for w in unk for i in C[w]]
    L=[]
    for w in sorted(low,key=lambda w:w not in H):
        l=list(dict.fromkeys(a[0] for a in an(w)))
        z=[] if l else dalas(w)
        for q in z:l+=[a[0] for a in an(q)][:2]
        L+=l
    PR=json.load(open('nb/prio.json')) if os.path.exists('nb/prio.json') else []
    K+=[r[0] for l in dict.fromkeys(PR+L) for r in bob(l)]
    arts(K)
