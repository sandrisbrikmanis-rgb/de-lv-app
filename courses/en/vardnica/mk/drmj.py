#!/usr/bin/env python3
"""drmj.py [--ex] [--syn] <vārdi> | --fails saraksts — Дигитален речник на македонскиот јазик (http://drmj.eu, tikai http).
Pats atrod pamatformu (децата→дете). Izvade: vārds, šķirkļi (vārdšķira, dzimte, formas), nozīmes + angļu tulkojums [EN], slično so. --ex piemēri un izteicieni. --syn sinonīmi. Kešs w/drmj-cache."""
import sys,os,re,html,json,time,threading,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
C='/home/claude/w/drmj-cache';os.makedirs(C,exist_ok=True);B='http://drmj.eu'
def fetch(u):
    for k in range(2):
        try:
            t=urllib.request.urlopen(urllib.request.Request(B+urllib.parse.quote(u,safe='/%?=&'),headers={'User-Agent':'curl/8.5.0'}),timeout=90).read().decode('utf-8','replace')
            time.sleep(.15);return t
        except urllib.error.HTTPError as e:
            if e.code==404:return ''
            time.sleep(5*(k+1))
        except Exception:time.sleep(5*(k+1))
S=lambda t:re.sub(r'\s+([,.;)])',r'\1',html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))).strip()
def lex(t):
    m=re.search(r'<h2 class="lexem" name="([^"]*)"',t)
    if not m:return None
    t=t[m.start():].split('id="lexem_links"')[0]
    g=lambda c:[S(x) for x in re.findall(rf'<div class="{c}"\s*>(.*?)</div>',t,re.S)]
    D=[]
    for d in re.split(r'<div class="definition"\s*>',t)[1:]:
        d=re.split(r'<div style="font-weight: bold',d)[0]
        q=lambda c:[S(x) for x in re.findall(rf'<div class="{c}"\s*>(.*?)</div>',d,re.S)]
        D.append({'m':' '.join(q('meaning')),'en':[S(x) for x in re.findall(r'<span class="translation eng"\s*>(.*?)</span>',d,re.S)],'ex':q('example'),'l':' '.join(q('semem-links')),'u':' '.join(S(x) for x in re.findall(r'<span class="tag"\s*>(.*?)</span>',d,re.S))})
        D[-1]['en']=[re.sub(r'^Англиски:\s*','',x) for x in D[-1]['en']]
    return {'n':html.unescape(m[1]),'f':' '.join(g('flexion')),'g':' '.join(g('grammar')).replace('Вид збор: ',''),'d':D,'i':g(r'prepend-2 last idiom')}
def look(w):
    fn=C+'/'+urllib.parse.quote(w,safe='')+'.json'
    if os.path.exists(fn):return json.load(open(fn))
    t=fetch('/search/'+w)
    if t is None:return None
    if 'word_not_found' in t:R=[]
    else:
        a=lex(t)
        if not a:return None
        R=[a]
        names=[html.unescape(x) for x in re.findall(r'<a href="/search/[^"]*" name="([^"]*)"',t)]
        for n in names:
            if n!=a['n'] and n.split('/')[0]==w:   # homonīmi ar tieši šo rakstību
                b=lex(fetch('/show/'+n) or '')
                if b:R.append(b)
    json.dump(R,open(fn,'w'),ensure_ascii=False);return R
def show(w,ex=0):
    r=look(w)
    if r is None:print(w,'\t??? (neatbild)');return
    if not r:print(w,'\tNAV DRMJ');return
    for e in r:
        print(f"{w}\t{e['n']} — {e['g']} — {e['f']}")
        for d in e['d']:
            print('   ',d['m'],f"[{'; '.join(d['en'])}]" if d['en'] else '',('{'+d['u']+'}') if d['u'] else '',d['l'])
            if ex:
                for x in d['ex'][:4]:print('        •',x)
        if ex:
            for x in e['i'][:25]:print('      izt.:',x)
def syn(w):
    t=fetch('/synonyms/show/'+w) or '';i=t.find('id="main_content"');print(w,'sin.:',S(re.sub(r'<script.*?</script>','',t[i:].split('id="right_bar"')[0],flags=re.S))[18:700])
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='--fails':
        L=open(a[1]).read().split('\n');t0=time.time();n=0;bad=0
        with ThreadPoolExecutor(1) as P:
            for w,r in zip(L,P.map(look,L)):
                n+=1;bad+=r is None
                if n%500==0:print(n,int(time.time()-t0),'neatbild',bad,flush=True)
        print('beigas',n,int(time.time()-t0),'neatbild',bad);sys.exit()
    for w in a:
        if w[:2]=='--':continue
        show(w,'--ex' in a)
        if '--syn' in a:syn(w)
