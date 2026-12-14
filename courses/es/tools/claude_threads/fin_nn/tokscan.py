import json,os,hashlib,subprocess,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
def api(d,w):
    url=f'https://ord.uib.no/api/articles?w={urllib.parse.quote(w)}&dict={d}&scope=ei'
    c=f'/home/claude/cache/nn/api_{d}'; os.makedirs(c,exist_ok=True)
    f=os.path.join(c,hashlib.md5(url.encode()).hexdigest()+'.json')
    if not os.path.exists(f):
        r=subprocess.run(['curl','-sS','--max-time','20',url],capture_output=True,text=True)
        if not r.stdout.startswith('{'): return None
        open(f,'w').write(r.stdout)
    try: return bool((json.load(open(f)).get('articles') or {}).get(d))
    except Exception: return None
def one(w):
    n=api('nn',w)
    if n: return None
    b=api('bm',w)
    return (w,n,b)
ws=open('/home/claude/w/newtok.txt').read().split()
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,ws):
        if r: print(*r,sep='\t',flush=True)
