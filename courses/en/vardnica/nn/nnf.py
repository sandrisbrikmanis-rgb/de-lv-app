"""Nynorskordboka/Bokmålsordboka: visas W.json formas -> šķirkļu id (nn/form.jsonl, nn/formbm.jsonl), tad šķirkļi (nn/art/, nn/artbm.jsonl). Kešs; 5 pavedieni ar pauzēm."""
import json,os,sys,time,threading,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
D='/home/claude/w/nn/';lk=threading.Lock()
def get(u):
    for k in range(6):
        try:
            time.sleep(.12)
            r=urllib.request.Request(u,headers={'User-Agent':'Orbiglot-dictionary-check/1.0'})
            return json.load(urllib.request.urlopen(r,timeout=40))
        except urllib.error.HTTPError as e:
            if e.code==404:return None
            time.sleep(4*(k+1))
        except Exception:time.sleep(3*(k+1))
    raise SystemExit('tīkls: '+u)
def load(p):return dict(json.loads(s) for s in open(D+p)) if os.path.exists(D+p) else {}
def run(keys,url,p,f):
    C=load(p);T=[k for k in dict.fromkeys(keys) if str(k) not in C];print(p,'vajag',len(T),flush=True);o=open(D+p,'a');n=[0]
    def one(k):
        x=f(get(url(k)))
        with lk:
            o.write(json.dumps([str(k),x],ensure_ascii=False)+'\n');n[0]+=1
            if n[0]%1000==0:print(p,n[0],flush=True);o.flush()
    with ThreadPoolExecutor(5) as e:list(e.map(one,T))
    o.close();return load(p)
fu=lambda d:lambda w:f'https://ord.uib.no/api/articles?w={urllib.parse.quote(w)}&dict={d}&scope=ei'
def slim(a):return a and {k:a.get(k) for k in('article_id','lemmas','body')}
if __name__=='__main__':
    K=sys.argv[1:] or sorted({w.lower() for w in json.load(open(D+'W.json'))})
    A=run(K,fu('nn'),'form.jsonl',lambda r:(r or {}).get('articles',{}).get('nn',[]))
    no=[w for w in K if not A[w]];print('nav nn',len(no))
    B=run(no,fu('bm'),'formbm.jsonl',lambda r:(r or {}).get('articles',{}).get('bm',[]))
    run([i for w in K for i in A[w]],lambda i:f'https://ord.uib.no/nn/article/{i}.json','art.jsonl',slim)
    run([i for w in no for i in B[w]],lambda i:f'https://ord.uib.no/bm/article/{i}.json','artbm.jsonl',slim)
