"""python3 kop/net.py <l> [--test vārdi] — normas vārdnīca tīmeklī, pa vienam vārdam ar pauzi, kešs <l>/k.sqlite web(w,ok,t).
Secība: neapstiprinātās nozīmes, vārdi bez rakstības avota, pārējie virsraksti, tad pārējās pamatformas. 401/403/429 → apstājas (neapiet)."""
import sys,time,html,urllib.request,urllib.parse,urllib.error;from pamats import *
l=sys.argv[1];V=Val(l);q=urllib.parse.quote
UA={'User-Agent':'Mozilla/5.0 (vardnicas parbaude; pa vienam vardam)'}
class Stop(Exception):pass
class Vel(Exception):pass
def get(u):
    for k in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read().decode('utf8','replace')
        except urllib.error.HTTPError as e:
            if e.code==404:return ''
            if e.code in(401,403,429):raise Stop(f'{e.code} {u}')
        except Exception as e:pass
        time.sleep(8)
    raise Vel(u)
def txt(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',re.sub(r'<(script|style).*?</\1>','',s,flags=re.S)))).strip()
def ro(w):
    d=json.loads(get(f'https://dexonline.ro/definitie/{q(w)}/json') or '{"definitions":[]}');o=[]
    for x in d['definitions']:
        t=re.sub(r'[@$#*|]','',html.unescape(x['internalRep']));t=re.sub(r"'",'',t)
        o.append((x.get('sourceName',''),t))
    pr=[y for y in o if re.search('DEX|DOOM|MDA|NODEX',y[0])]
    return bool(o),' ¦ '.join(f'{a}: {b[:450]}' for a,b in (sorted(pr,key=lambda y:0 if y[0].startswith("DEX '") else 1 if 'DOOM' in y[0] else 2) or o)[:3])
def gr(w):
    t=txt(get('https://www.greek-language.gr/greekLang/modern_greek/tools/lexica/triantafyllides/search.html?lq='+q(w)));m=re.search(r'(\d+) εγγραφ(?:ή|ές)(?:\s*\[[^]]*\])?(.*?)(?:Μετάβαση στη σελίδα|© 2006|$)',t)
    return (bool(m and m[1]!='0'),re.sub(r'(<< Πρώτο|< Προηγούμενο|Επόμενο >|Τελευταίο >>|\[\d+\])','',m[2]).strip()[:900] if m else '')
def cs(w):
    r=cs_(w)
    if not r[0] and w.endswith('t'):time.sleep(1.5);r=cs_(w+'i')
    return r
def cs_(w):
    t=txt(get(f'https://ssjc.ujc.cas.cz/search.php?hledej=Hledat&heslo={q(w)}&sti=EMPTY&where=hesla&hsubstr=no'));t=t.split('Celá\xa0slova')[-1].split('Celá slova')[-1].strip(' \xa0')
    return 'Nenalezeno' not in t and len(t)>3,'' if 'Nenalezeno' in t else t[:900]
def uk(w):
    s=get('https://goroh.pp.ua/'+q('Тлумачення')+'/'+q(w));t=txt(s);i=t.find('Синонімія');m=re.search(r'Перелік статей|Тлумачення слова|Приклади',t)
    h=re.search(r'<h2[^>]*class="[^"]*page__sub-header[^"]*"[^>]*>(.*?)</h2>',s,re.S)
    b=re.findall(r'<div class="interpret[^"]*"[^>]*>(.*?)</div>',s,re.S)
    return bool(b or h),(txt(h[1]) if h else '')+': '+' | '.join(txt(x)[:220] for x in b[:8])
def nl(w):
    s=get('https://woordenlijst.org/MolexServe/lexicon/find_wordform?database=gig_pro_wrdlst&wordform='+q(w));o=[]
    for b in re.findall(r'<found_lemmata>(.*?)</found_lemmata>',s,re.S):
        f=lambda t:(re.search(f'<{t}>(.*?)</{t}>',b,re.S) or ['',''])[1]
        o.append(f'{f("lemma")} {f("label")} {f("lemma_part_of_speech")}'+(f' {f("gloss")}' if f('gloss') else ''))
    return bool(o),html.unescape('; '.join(dict.fromkeys(o)))[:600]
def fr(w):
    t=txt(get('https://www.cnrtl.fr/definition/academie9/'+q(w)));m=re.search(r'Définition du dictionnaire de l.Académie française, 9 ?e édition \(actuelle\)(.*?)(?:© \d{4} ATILF|$)',t);ac=m[1].strip() if m else ''
    if ac:return True,'Académie 9e: '+ac[:800]
    time.sleep(1.5);t=txt(get('https://www.cnrtl.fr/definition/'+q(w)));m=re.search(r'Définition du Trésor de la Langue Française \(1960-1990\)(.*?)(?:© \d{4} ATILF|$)',t)
    return bool(m),'TLFi: '+m[1].strip()[:700] if m else ''
def sv(w):
    s=get('https://svenska.se/tre/?sok='+q(w));m=re.search(r'"article","(saol|so|saob)","(\d+)"',s)
    k=re.search(r'\{"kind":(\d+)',s);return bool(m or k),(f'ir {m[1].upper()} {m[2]}' if m else 'ir (vairāki šķirkļi)' if k else '')
F=globals()[l];P=dict(ro=2.2,uk=2.2,sv=2,gr=1.5,cs=1.5,nl=1,fr=1.5)[l]
if len(sys.argv)>2:
    for w in sys.argv[3:]:print(w,F(w));time.sleep(P)
    sys.exit()
def order():
    A=[];B=[];C=[]
    for x in list(cards(l))+list(lessons(l)):
        if x[2]=='@':M=x[4].split(' • ')
        elif x[2]=='C':M=[x[4].split(' = ')[0]]
        elif x[2]=='L' and len(x[4].split())<4 and x[3]:M=[x[4]]
        else:continue
        for m in M:
            for p in re.split('[;,] ',m):
                k=V.key(p)
                (A if len(V.hits(x[3],p))<2 else C).extend(y for z in k.split() if z not in V.art for y in V.lem(z)[:2])
    W_=json.load(open(V.D+'W.json'));D_=[]
    for w,v in sorted(W_.items(),key=lambda x:-len(x[1])):
        if not set(V.rakst(w))&set('HFVM'):B.append(V.low(w))
        else:D_.append(V.lem(w)[0])
    return [w for w in dict.fromkeys(A+B+C+D_) if len(w)>1]
if __name__=='__main__':
    O=order()
    if os.path.exists(f'kt/{l}/pirms.txt'):O=open(f'kt/{l}/pirms.txt').read().split('\n')+O   # vispirms šie
    if l=='cs':V.K.execute("delete from web where ok=0 and w like '%t'");V.K.commit()
    done={x[0] for x in V.K.execute('select w from web')};T=[w for w in O if w not in done];print('kopā',len(O),'vēl',len(T),flush=True);t0=time.time();n=k0=0
    try:
        for w in T:
            try:ok,t=F(w);k0=0
            except Vel as e:
                k0+=1;print('neatbild',w,flush=True);time.sleep(60)
                if k0>5:raise Stop('6 reizes neatbild')
                continue
            V.K.execute('insert or replace into web values(?,?,?)',(w,int(ok),t));V.K.commit();n+=1
            if n%200==0:print(n,int(time.time()-t0),flush=True)
            time.sleep(P)
    except Stop as e:print('APSTĀJOS:',e,'pēc',n,flush=True)
    print('beigts',n)
