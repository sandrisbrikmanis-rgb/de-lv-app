#!/usr/bin/env python3
"""onto.py <angļu vārds> …  — DRMJ no angļu puses: http://drmj.eu/ontology/<vārds>/<м|св|прид|прил> (ĀTRS, 0,3–0,9 s): visi maķedoniešu vārdi ar šo angļu nozīmi, vārdšķira, dzimte, formas, skaidrojums. Kešs onto-cache.
--fails saraksts: rindas „vārds<TAB>šķira”."""
import sys,os,re,json,time,html,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
C='/home/claude/w/onto-cache';os.makedirs(C,exist_ok=True)
S=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))).strip()
def look(en,p):
    fn=C+'/'+urllib.parse.quote(en+'|'+p,safe='')+'.json'
    if os.path.exists(fn):return json.load(open(fn))
    t=None
    for k in range(3):
        try:
            t=urllib.request.urlopen(urllib.request.Request('http://drmj.eu/ontology/'+urllib.parse.quote(en,safe='')+'/'+urllib.parse.quote(p),headers={'User-Agent':'curl/8.5.0'}),timeout=60).read().decode('utf-8','replace');break
        except urllib.error.HTTPError as e:
            if e.code==404:t='';break
            time.sleep(4*(k+1))
        except Exception:time.sleep(4*(k+1))
    time.sleep(.1)
    if t is None:return None
    R=[]
    for b in re.split(r'<h2 class="lexem"',t)[1:]:
        m=re.match(r'\s*name="([^"]*)"',b);g=lambda c:[S(x) for x in re.findall(rf'<div class="{c}"\s*>(.*?)</div>',b,re.S)]
        R.append({'n':html.unescape(m[1]),'f':' '.join(g('flexion')),'g':' '.join(g('grammar')).replace('Вид збор: ',''),'m':g('meaning'),'u':[S(x) for x in re.findall(r'<span class="tag"\s*>(.*?)</span>',b,re.S)]})
    json.dump(R,open(fn,'w'),ensure_ascii=False);return R
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='--fails':
        L=[x.split('\t') for x in open(a[1]).read().split('\n') if x];t0=time.time();n=bad=hit=0
        with ThreadPoolExecutor(2) as P:
            for r in P.map(lambda x:look(*x),L):
                n+=1;bad+=r is None;hit+=bool(r)
                if n%500==0:print(n,'/',len(L),int(time.time()-t0),'s atrasti',hit,'neatbild',bad,flush=True)
        print('beigas',n,int(time.time()-t0),hit,bad);sys.exit()
    for w in a:
        print('==',w)
        for p in('м','св','прид','прил'):
            for e in look(w,p) or []:print('  ',e['n'],'|',e['g'],'|',e['f'],'|',' // '.join(x[:110] for x in e['m'][:4]),'{'+', '.join(e['u'])+'}' if e['u'] else '')
