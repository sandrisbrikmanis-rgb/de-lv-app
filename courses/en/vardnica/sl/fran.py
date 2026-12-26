#!/usr/bin/env python3
"""Fran.si (ZRC SAZU): SSKJ² (nozīme + norma) un Slovenski pravopis (rakstība) šķirkļi pēc vārda.
  python3 fran.py indekss                    lejupielādē lapas karti (18 faili, ~1 min) -> $D/idx.json (vārds bez diakritikas -> kārtas nr.)
  python3 fran.py ir <vārdi>                 ir/nav bez tīkla, visās Fran vārdnīcās (č=c, š=s, ž=z: rakstību NEpierāda)
  python3 fran.py [--sp] <vārdi>             šķirklis no SSKJ² (--sp = Slovenski pravopis)
  python3 fran.py [--sp] --saraksts f.txt    daudz vārdu; keša mapē $D/lapas, var pārtraukt un turpināt
robots.txt (26.12.2026.) aizliedz /iskanje/ (meklēšanu), šķirkļu lapas /133/…/<id>/<vārds> atļautas: meklēšanu ar skriptu NELIETOT.
Šķirkļa id nav zināms, bet id un lapas kartes kārtas nr. aug kopā alfabētiski: rīks uzmin id, izlasa virsrakstu un precizē.
Vajadzīga ≥1 s pauze. Izvade: vārds TAB virsraksts TAB teksts; „NAV” = nav šajā vārdnīcā (vēl nav kļūda)."""
import sys,re,os,json,html,time,bisect,subprocess,glob,unicodedata,urllib.parse
D=os.environ.get('FRAN','/home/claude/w/sl/fran');os.makedirs(D+'/lapas',exist_ok=True)
V={'133':'sskj2-slovar-slovenskega-knjiznega-jezika-2','134':'slovenski-pravopis'}
SAK={'133':(27128,4486097),'134':(30287,3753073)}   # knjiga
def get(u):
    time.sleep(1);return subprocess.run(['curl','-sL','--compressed','-m','40','-A','Mozilla/5.0',u],capture_output=True).stdout.decode('utf-8','replace')
def slug(w):
    w=unicodedata.normalize('NFD',w.lower());w=''.join(c for c in w if not unicodedata.combining(c));return re.sub(r'[^a-z0-9]+','-',w).strip('-')
def burti(w):  # noņem tikai uzsvara zīmes, č š ž paliek
    w=unicodedata.normalize('NFD',w.lower());return unicodedata.normalize('NFC',''.join(c for c in w if not unicodedata.combining(c) or c=='\u030c'))
def indekss():
    I={}
    for u in re.findall(r'https://[^<\s]+entries\d+\.xml',get('https://fran.si/sitemap.xml')):
        for x in re.findall(r'/slovarji/([^<]+)<',get(u)):
            p=urllib.parse.unquote(x).split('/')
            if len(p)>=3:I.setdefault(p[0],{}).setdefault(slug(p[2]),[]).append(p[1])
    json.dump(I,open(D+'/idx.json','w'));print({k:len(v) for k,v in I.items()})
def lapa(d,i):
    p=f'{D}/lapas/{d}-{i}.json'
    if os.path.exists(p):return json.load(open(p))
    for m in range(3):
        s=get(f'https://fran.si/{d}/{V[d]}/{i}/x');t=re.search(r'<title>([^<]*)',s);k=s.find('entry-content')
        if t and k>0:break
        time.sleep(5)
    else:return None
    b=s[k:];b=b[b.find('>')+1:];b=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style).*?</\1>','',b,flags=re.S)))).strip()
    b=re.split(r' (?:Slovar slovenskega knjižnega jezika, druga|Slovenski pravopis) ?,',b)[0]
    r=[burti(html.unescape(t[1]).strip()),b[:3000]];json.dump(r,open(p,'w'),ensure_ascii=False);return r
class F:
    def __init__(s,d):
        s.d=d;I=json.load(open(D+'/idx.json'))[V[d]];s.I={w:sorted({int(n) for n in v if n.isdigit()}) for w,v in I.items()}
        s.E=[SAK[d]]                                   # enkuri (kārtas nr., id)
        for p in glob.glob(f'{D}/lapas/{d}-*.json'):
            i=int(p.split('-')[-1][:-5]);s.enk(i,json.load(open(p))[0])
    def enk(s,i,h):
        n=s.I.get(slug(h),[])
        if len(n)==1:
            a=(n[0],i);k=bisect.bisect(s.E,a)
            if a not in s.E and (k==0 or s.E[k-1][1]<i) and (k==len(s.E) or s.E[k][1]>i):s.E.insert(k,a)
    def min(s,n):
        k=bisect.bisect(s.E,(n,0));a=s.E[k-1] if k else None;b=s.E[k] if k<len(s.E) else None
        if a and b:return round(a[1]+(n-a[0])*(b[1]-a[1])/max(1,b[0]-a[0]))
        e=a or b;return e[1]+n-e[0]
    def mekle(s,w):
        N=s.I.get(slug(w));sl=slug(w)
        if not N:return []
        O=[];redz=set()
        for n in N:
            i=s.min(n);hit=None
            for _ in range(14):
                if i in redz:break
                redz.add(i);r=lapa(s.d,i)
                if not r:break
                if slug(r[0])==sl:hit=i;break
                s.enk(i,r[0]);m=s.I.get(slug(r[0]));j=s.min(n)
                if j==i or j in redz:j=i+((n-min(m,key=lambda x:abs(x-n))) if m else 1)
                if j in redz:j=next(j+z for z in (1,-1,2,-2,3,-3,4,-4) if j+z not in redz)
                i=j
            if hit:
                for z in (1,-1):                       # homonīmi blakus
                    k=hit
                    while True:
                        r=lapa(s.d,k)
                        if not r or slug(r[0])!=sl:break
                        if k not in [o[0] for o in O]:O.append((k,*r))
                        k+=z
                break
        P=[o for o in O if o[1]==burti(w)];return sorted(P or O)
if __name__=='__main__':
    a=sys.argv[1:]
    if not a:sys.exit(__doc__)
    if a[0]=='indekss':indekss();sys.exit()
    if a[0]=='ir':
        I=json.load(open(D+'/idx.json'))
        for w in a[1:]:print(w,'\t',', '.join(k for k in I if slug(w) in I[k]) or 'NAV')
        sys.exit()
    d='134' if '--sp' in a else '133';a=[x for x in a if x!='--sp']
    W=[x.strip() for x in open(a[1],encoding='utf-8') if x.strip()] if a[0]=='--saraksts' else a
    f=F(d)
    for w in W:
        for o in f.mekle(w) or [(0,'NAV','')]:print(w,o[1]+('' if o[1] in(burti(w),'NAV') else ' (CITA RAKSTĪBA)'),o[2],sep='\t',flush=True)
