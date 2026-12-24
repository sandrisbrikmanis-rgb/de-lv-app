#!/usr/bin/env python3
"""hjp.py <vārdi> | --fails saraksts  — Hrvatski jezični portal (hjp.znanje.hr): vārds → ir/nav, vārdšķira, dzimte, nozīmes, atzīmes.
UZMANĪBU: horvātu norma. Bosniešu norma drīkst atšķirties (hljeb, sedmica, hiljada, voz, kafa, supa, opći/opšti ...). --form rāda arī formas. Kešs w/hjp-cache."""
import sys,os,re,html,json,time,subprocess,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
C='/home/claude/w/hjp-cache';os.makedirs(C,exist_ok=True)
def fetch(url,data=None):
    for k in range(3):
        try:
            r=urllib.request.Request(url,data=data,headers={'User-Agent':'Mozilla/5.0'})
            t=urllib.request.urlopen(r,timeout=30).read().decode('utf-8','replace')
            time.sleep(.35);return t
        except Exception as e:time.sleep(4*(k+1))
def strip(t):return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))).strip()
def one(t):
    s=strip(re.sub(r'<script.*?</script>','',t,flags=re.S))
    i=s.find('Izvedeni oblici');i=i if i>=0 else s.find('Definicija')
    h=s[max(0,i-220):i];h=h.split('Hrvatski jezični portal')[-1].split('Kontakt')[-1].strip()
    m=re.search(r'Izvedeni oblici (.*?) Definicija',s);f=m[1][:900] if m else ''
    m=re.search(r'Definicija (.*?)(?: Sintagma| Frazeologija| Onomastika| Etimologija| Izravna poveznica|$)',s);d=m[1][:900] if m else ''
    return {'h':h[:160],'f':f,'d':d}
def look(w):
    fn=C+'/'+urllib.parse.quote(w,safe='')+'.json'
    if os.path.exists(fn):return json.load(open(fn))
    t=fetch('https://hjp.znanje.hr/index.php?show=search',urllib.parse.urlencode({'word':w,'search':'x'}).encode())
    if t is None:return None
    if 'Nijedna natuknica' in t:R=[]
    elif 'Pronađeno je više' in t:
        R=[]
        t2=t[t.find('Pronađeno je više'):]
        for u in list(dict.fromkeys(re.findall(r'href="([^"]*search_by_id[^"]*)"',t2)))[:6]:
            q=fetch(urllib.parse.urljoin('https://hjp.znanje.hr/',html.unescape(u)))
            if q:R.append(one(q))
        if not R:R=[{'h':'vairāki šķirkļi','f':'','d':''}]
    elif 'Izvedeni oblici' in t or 'Definicija' in t:R=[one(t)]
    else:return None
    json.dump(R,open(fn,'w'),ensure_ascii=False);return R
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='--fails':
        L=open(a[1]).read().split('\n');t0=time.time();n=0
        with ThreadPoolExecutor(3) as P:
            for w,r in zip(L,P.map(look,L)):
                n+=1
                if n%500==0:print(n,int(time.time()-t0),flush=True)
        print('beigas',n,int(time.time()-t0));sys.exit()
    fm='--form' in a
    for w in a:
        if w[:2]=='--':continue
        r=look(w)
        if r is None:print(w,'\t??? (neatbild)')
        elif not r:print(w,'\tNAV HJP')
        for e in r or []:print(w,'\t',e['h'],'\n    =',e['d'][:500],('\n    formas: '+e['f'][:600]) if fm else '')
