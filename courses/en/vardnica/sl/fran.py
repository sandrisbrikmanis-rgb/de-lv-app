#!/usr/bin/env python3
"""Fran.si (ZRC SAZU): SSKJ² (nozīme + norma) un Slovenski pravopis (rakstība) šķirkļi pēc vārda.
  python3 fran.py indekss                    lejupielādē lapas karti (18 faili, ~1 min) -> $D/idx.json (vārds bez diakritikas -> kārtas nr.)
  python3 fran.py ir <vārdi>                 ir/nav bez tīkla, visās Fran vārdnīcās (č=c, š=s, ž=z: rakstību NEpierāda)
  python3 fran.py [--sp] <vārdi>             šķirklis no SSKJ² (--sp = Slovenski pravopis)
  python3 fran.py [--sp] --saraksts f.txt    daudz vārdu; keša mapē $D/lapas, var pārtraukt un turpināt
robots.txt (26.12.2026.) aizliedz /iskanje/ (meklēšanu), šķirkļu lapas /133/…/<id>/<vārds> atļautas: meklēšanu ar skriptu NELIETOT.
Šķirkļa id nav zināms, bet tie iet alfabēta kārtībā: rīks uzmin id, izlasa virsrakstu un precizē.
Vajadzīga ≥1 s pauze. Izvade: vārds TAB virsraksts TAB teksts; „NAV” = nav šajā vārdnīcā (vēl nav kļūda)."""
import sys,re,os,json,html,time,bisect,subprocess,glob,unicodedata,urllib.parse
D=os.environ.get('FRAN','/home/claude/w/sl/fran');os.makedirs(D+'/lapas',exist_ok=True)
V={'133':'sskj2-slovar-slovenskega-knjiznega-jezika-2','134':'slovenski-pravopis'}
BEIGAS={'133':'Slovar slovenskega knjižnega jezika, druga','134':'Slovenski pravopis ,'}   # id ir kopīgi visām Fran vārdnīcām: lapai jābūt no īstās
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
    z=b.find(' '+BEIGAS[d]);r=[burti(html.unescape(t[1]).strip()),b[:z][:3000]] if z>=0 else ['',''];json.dump(r,open(p,'w'),ensure_ascii=False);return r
def key(w):  # slovēņu alfabēts: č aiz c, š aiz s, ž aiz z; atstarpes un defises neskaita
    return re.sub(r'[^a-z0-9~]','',slug_h(w))
def slug_h(w):
    w=burti(w).replace('č','c~').replace('š','s~').replace('ž','z~');w=unicodedata.normalize('NFD',w)
    return ''.join(c for c in w if not unicodedata.combining(c))
class F:
    """Bisekcija pēc virsrakstiem; pirmo minējumu dod lapas kartes kārtas nr. (SSKJ² jaunie vārdi tur ir atsevišķā blokā no ~97 000)."""
    def __init__(s,d):
        s.d=d;I=json.load(open(D+'/idx.json'))[V[d]];s.I={w:sorted({int(n) for n in v if n.isdigit()}) for w,v in I.items()}
        s.K=[];s.N=[]                                  # visas lasītās lapas (id, atslēga) un enkuri (kārtas nr., id)
        for p in glob.glob(f'{D}/lapas/{d}-*.json'):s.pie(int(p.split('-')[-1][:-5]),json.load(open(p))[0])
        if not s.N:s.N=[SAK[d]]
    def pie(s,i,h):
        k=key(h) if h else ('' if i<SAK[s.d][1] else '\x7f')
        if (i,k) in s.K:return k
        bisect.insort(s.K,(i,k));n=[x for x in s.I.get(slug(h),[]) if x<97000] if h else []
        if len(n)==1:bisect.insort(s.N,(n[0],i))
        return k
    def min(s,n):
        k=bisect.bisect(s.N,(n,0));a=s.N[k-1] if k else None;b=s.N[k] if k<len(s.N) else None
        if a and b:return round(a[1]+(n-a[0])*(b[1]-a[1])/max(1,b[0]-a[0]))
        e=a or b;return e[1]+n-e[0]
    def mekle(s,w):
        sl=slug(w);N=s.I.get(sl)
        if not N:return []
        t=key(w);lo=max([i for i,k in s.K if k<t],default=SAK[s.d][1]-60000);hi=min([i for i,k in s.K if k>t and i>lo],default=SAK[s.d][1]+90000)
        g=[x for x in N if x<97000];i=s.min(g[0]) if g else (lo+hi)//2;O=[];hit=next((i for i,k in s.K if k==t),None)
        for z in range(40):
            if hit or hi-lo<2:break
            if not lo<i<hi:i=lo+1 if i<=lo and z<6 else hi-1 if i>=hi and z<6 else (lo+hi)//2
            r=lapa(s.d,i)
            if not r:break
            k=s.pie(i,r[0])
            if slug(r[0])==sl:hit=i;break
            if k<t:lo=i
            else:hi=i
            i=s.min(g[0]) if g and z<8 else (lo+hi)//2
        for q in ([hit] if hit else range(lo-3,hi+4)):     # blakus: homonīmi un nedaudz cita kārtība
            for z in (1,-1):
                k=q
                while True:
                    r=lapa(s.d,k)
                    if not r or slug(r[0])!=sl:break
                    s.pie(k,r[0])
                    if k not in [o[0] for o in O]:O.append((k,*r))
                    k+=z
        P=[o for o in O if o[1]==burti(w)];return sorted(P or O) or [(0,'IR INDEKSĀ, lapa nav atrasta','')]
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
        for o in f.mekle(w) or [(0,'NAV','')]:print(w,o[1]+('' if o[1]==burti(w) or not o[0] else ' (CITA RAKSTĪBA)'),o[2],sep='\t',flush=True)
