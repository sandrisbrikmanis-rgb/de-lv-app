#!/usr/bin/env python3
"""fj.py [--ex] <vārdi> — Fjalor i Gjuhës Shqipe (Akadēmija 2006) caur fjalorthi.com; ja tur nav — fjale.al.
Teksta formu (librat) lapa pati pārsūta uz pamatformu; darbības vārdu formas un pārējās meklē sq/lem.json, ja tas ir.
  --saraksts fails   sameklē kešā (3 pavedieni)      --verbi fails   locīšanas tabulas
get(w) -> {'v':šķirklis,'e':[{'g':vārdšķira,'f':formas,'m':[nozīmes ar piemēriem]}]} | [] (nav) | None (neatbild)"""
import sys,os,re,json,html,time,urllib.parse,urllib.request,urllib.error,ssl
from concurrent.futures import ThreadPoolExecutor
B=os.path.dirname(os.path.abspath(__file__));C=B+'/fj-cache/';V=B+'/vb-cache/';A=B+'/al-cache/'
for x in(C,V,A):os.makedirs(x,exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (Orbiglot vardnicas parbaude)'};q=lambda w:urllib.parse.quote(w,safe='')
def http(u,n=4):
    for i in range(n):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25);return r.status,r.geturl(),r.read().decode('utf8','replace')
        except urllib.error.HTTPError as e:
            if e.code==404:return 404,u,''
            time.sleep(3*(i+1) if e.code!=429 else 20)
        except Exception:time.sleep(2*(i+1))
    return 0,u,''
def txt(h):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',h))).strip()
def parse(h):
    o=[]
    for s in re.findall(r'<section class="entry".*?</section>',h,re.S):
        s=re.sub(r'<!-- -->','',s);P=re.findall(r'<p[^>]*>(.*?)</p>',s,re.S);d={'g':'','f':[],'m':[]}
        def cl(x):
            x=re.sub(r'<abbr[^>]*>(.*?)</abbr>',r'\1',x);x=re.sub(r'<span class="usage-expanded".*?</span>','',x);return txt(x)
        g=re.findall(r'<abbr title="([^"]*)"',P[0]) if P else [];d['g']=html.unescape('; '.join(g[:3]))
        d['f']=[(txt(a),txt(b).replace('́','')) for a,b in re.findall(r'<span class="form"><small>(.*?)</small>(.*?)</span>',P[0] if P else '',re.S)]
        d['h']=cl(P[0]) if P else '';d['m']=[cl(x) for x in P[1:]];o.append(d)
    return o
def get(w,net=True):
    p=C+q(w)+'.json'
    if os.path.exists(p):
        r=json.load(open(p));return r if r and r['e'] else []
    if not net:return None
    c,u,h=http('https://fjalorthi.com/'+q(w))
    if c==0:return None
    r=[] if c==404 else {'v':urllib.parse.unquote(u.split('fjalorthi.com/')[-1]),'e':parse(h)}
    json.dump(r,open(p,'w'),ensure_ascii=False);return r
def verb(w,net=True):
    p=V+q(w)+'.json'
    if os.path.exists(p):return json.load(open(p))
    if not net:return None
    c,u,h=http('https://fjalorthi.com/prod/conjugateverb/'+q(w))
    if c==0:return None
    try:r=json.loads(h) if c==200 else []
    except Exception:r=[]
    json.dump(r,open(p,'w'),ensure_ascii=False);return r
def al(w,net=True):
    p=A+q(w)+'.json'
    if os.path.exists(p):return json.load(open(p))
    if not net:return None
    c,u,h=http('https://fjale.al/'+q(w))
    if c==0:return None
    t=txt(re.sub(r'<(script|style).*?</\1>',' ',h,flags=re.S).replace('<',' <')) if c==200 else '';i=t.find('FJALË Fjalor Shqip');t=t[i+18:].strip() if i>=0 else '';j=t.find('Shih edhe:');t=t[:j].strip() if j>0 else t[:1500]
    json.dump(t,open(p,'w'),ensure_ascii=False);return t
def show(w,ex=False):
    L=json.load(open(B+'/sq/lem.json')) if os.path.exists(B+'/sq/lem.json') else {}
    try:
        import ovr;L.update(ovr.O)
    except ImportError:pass
    o=[]
    for l in dict.fromkeys([w]+L.get(w.lower(),[])[:4]):
        r=get(l)
        if r is None:o.append(f'{l}: ??? (neatbild)')
        elif r:
            for e in r['e']:o.append(f"{r['v']}{'' if r['v']==l else ' (← '+l+')'}: {e['h'][:160]}\n   "+'\n   '.join((m if ex else m[:170]) for m in e['m'][:12 if ex else 8]))
    if not o:
        t=al(w);o.append(f'{w}: NAV fjalorthi; fjale.al: '+(t[:900 if ex else 350] if t else 'NAV' if t=='' else '???'))
    return '\n'.join(o)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0] in('--saraksts','--verbi','--al'):
        ws=[x.strip() for x in open(a[1]) if x.strip()];f={'--saraksts':get,'--verbi':verb,'--al':al}[a[0]];t=time.time();n=0
        with ThreadPoolExecutor(3) as P:
            for r in P.map(f,ws):
                n+=1
                if n%500==0:print(n,len(ws),round(time.time()-t),flush=True)
        print('gatavs',n,round(time.time()-t),'neatbild',sum(f(w,False) is None for w in ws))
    else:
        ex='--ex' in a
        for w in a:
            if w!='--ex':print('=====',show(w,ex))
