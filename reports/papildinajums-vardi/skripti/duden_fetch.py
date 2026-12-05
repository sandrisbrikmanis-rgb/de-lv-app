import json,re,time,subprocess,os,html,urllib.parse
L=json.load(open('/home/claude/jaunie1402.json'))
C='/tmp/duden/cache'
def slug(w):
    return w.replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('Ä','Ae').replace('Ö','Oe').replace('Ü','Ue').replace('ß','sz')
def get(url,fn):
    p=os.path.join(C,fn)
    if os.path.exists(p): return open(p,encoding='utf-8',errors='ignore').read()
    time.sleep(1.1)
    r=subprocess.run(['curl','-sS','-m','25','-A','Mozilla/5.0 (personal vocabulary check)','-w','\n%{http_code}',url],capture_output=True,text=True)
    body,code=r.stdout.rsplit('\n',1) if '\n' in r.stdout else (r.stdout,'000')
    body=body if code=='200' else ''
    open(p,'w',encoding='utf-8').write(body)
    return body
def txt(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def parse(s):
    d={}
    m=re.search(r'Wortart:\s*ⓘ?\s*(?:</[^>]+>\s*)*<[^>]*>([^<]+)',s) or re.search(r'Wortart:.{0,200}?<dd class="tuple__val">([^<]+)',s,re.S)
    t=txt(s)
    m=re.search(r'Wortart:\s*ⓘ?\s*([^Ⓘⓘ]+?)\s+(Häufigkeit|Gebrauch|Aussprache|Worttrennung|Rechtschreibung|Info|Bedeutung|Beispiel|Herkunft|Grammatik|Synonym|Wussten|Anzeige)',t)
    d['wortart']=m.group(1).strip() if m else ''
    m=re.search(r'Plural:\s*([^,;→]+?)(?:\s*→|\s+Zur|;|,|\s+Bedeut|\s+Synonym|\s+Herkunft)',t)
    d['plural']=m.group(1).strip() if m else ''
    d['ohne_plural']=bool(re.search(r'ohne Plural',t))
    d['nur_plural']=bool(re.search(r'Plural(wort)?\b.{0,20}(Substantiv, Plural)|Substantiv, Plural',t))
    m=re.search(r'Gebrauch:\s*ⓘ?\s*(.+?)\s+(Häufigkeit|Aussprache|Worttrennung|Rechtschreibung|Bedeutung|Beispiel|Herkunft|Grammatik|Synonym)',t)
    d['gebrauch']=m.group(1)[:80] if m else ''
    m=re.search(r'id="bedeutung[a-z]*"(.{0,4000})',s,re.S)
    if m:
        blk=m.group(1)
        e=re.search(r'class="enumeration__text">(.*?)</div>',blk,re.S)
        if e: d['bedeutung']=txt(e.group(1))[:300]
        else:
            b=re.split(r'<dl class="note"|<figure|</section',blk)[0]
            d['bedeutung']=txt(re.sub(r'<header.*?</header>','',b,flags=re.S))[:300]
    else: d['bedeutung']=''
    return d
res={}
if os.path.exists('/tmp/duden/res.json'): res=json.load(open('/tmp/duden/res.json'))
for i,x in enumerate(L):
    w=x['de']
    if w in res: continue
    url='https://www.duden.de/rechtschreibung/'+urllib.parse.quote(slug(w))
    s=get(url,slug(w)+'.html')
    alts=[]
    sr='' if s else get('https://www.duden.de/suchen/dudenonline/'+urllib.parse.quote(w),'S_'+slug(w)+'.html')
    for h in sorted(set(re.findall(r'href="/rechtschreibung/('+re.escape(slug(w))+r'(?:_[A-Za-z0-9_]+)?)"',sr))): alts.append(h)
    r={'url':url if s else '','found':bool(s),'alts':alts}
    if s: r.update(parse(s))
    elif alts:
        s2=get('https://www.duden.de/rechtschreibung/'+alts[0],alts[0]+'.html')
        if s2: r.update(parse(s2)); r['url']='https://www.duden.de/rechtschreibung/'+alts[0]
    res[w]=r
    if i%25==0:
        json.dump(res,open('/tmp/duden/res.json','w'),ensure_ascii=False); print(i,w,r.get('wortart'),r.get('plural'),flush=True)
json.dump(res,open('/tmp/duden/res.json','w'),ensure_ascii=False); print('DONE',len(res))
