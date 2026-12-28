"""Ieliek 4. posma vārdus bibliotēkā: python3 tools/lang_bib.py <l> <Biblioteka> <izvades mape>
vardi.tsv: jauna rinda katram vārdam+nozīmei, kas vēl nav; esošajām rindām pieliek kursu. parbauditie.tsv: labojumi pret vācu kursa glosu."""
import csv,re,sys,os,html,unicodedata,json,tempfile
l,B,O=sys.argv[1:4]; L=l.upper(); sys.path.insert(0,f'{B}/_riki'); import meklet as m; m.B=B
D='2026-12-28'; K='EN kurss: vārdi'
def rd(p): 
    r=[x.rstrip('\n').split('\t') for x in open(p,encoding='utf-8')]; return [dict(zip(r[0],y+['']*(len(r[0])-len(y)))) for y in r[1:] if y!=['']]
V=rd(f'lang/{l}/vardi.tsv'); LV={r['id']:r['glosa'] for r in rd('lang/lv/vardi.tsv')}; FX=rd(f'lang/{l}/labojumi.tsv')
pos={}
for i in [x for x in range(1,13) if os.path.exists(f'/home/claude/w/{l}/v-{x:02d}.txt')]:
    for x in open(f'/home/claude/w/{l}/v-{i:02d}.txt',encoding='utf-8'):
        x=x.split('|'); pos[x[0]]=x[2]
P={'n':'lietvārds','v':'darbības vārds','adj':'īpašības vārds','adv':'apstākļa vārds','pron':'vietniekvārds','prep':'prievārds','conj':'saiklis','num':'skaitļa vārds','art':'artikuls'}
AR=re.compile(r"^(der/die|der|die|das|ein|eine|el|la|los|las|un|una|de|het|en|ei|et|den|d'|l'|le|les|une|il|lo|o|a|os|as|um|uma|ο|η|το|ένας|μια|μία|ένα) ?(?=\S)",re.I)
bare=lambda s:re.sub(r'\s+',' ',re.sub(r'\([^)]*\)','',s)).strip(' .!?…,')
H=['vards','vardskira','dzimte','formas','nozime','skaidrojums','teikums','kurss','statuss','avots','datums','nozimes_nr']
p=f'{B}/{L}/vardi.tsv'; R=[]
if os.path.exists(p):
    T=[s.split('\t') for s in open(p,encoding='utf-8').read().rstrip('\n').split('\n')]; h=T[0]
    if 'nozimes_nr' not in h: h=h+['nozimes_nr']
    assert h==H,h
    R=[r+['']*(12-len(r)) for r in T[1:]]; R=[r for r in R if not r[7].startswith(K)]
X=m.Val(L) if os.path.isdir(f'{B}/{L}') else None
pons=json.load(open('/home/claude/w/pons-en.json')) if l=='de' else {}
en=lambda s:re.sub(r'^(to be|to|be|a|an|the) ','',bare(s).lower())
seen={}
for r in R: seen.setdefault((r[0].lower(),r[4]),r)
c={'jau':0,'jauni':0}; st={}
VS={a for (a,) in X.V.execute('select distinct v from nozimes')} if X and X.V else set()
FS={a for (a,) in X.F.execute('select distinct f from formas')} if X and X.F else set()
SK={}
if X and X.V:
    for n,sk in X.V.execute("select n,sk from nozimes where a='en'"): SK.setdefault(n,[]).append(sk.lower())
ES={}
if X and X.T:
    for e,t in X.T.execute('select en,es from no_en'): ES.setdefault(e.lower(),set()).add(m.n(re.sub(r"\([^)]*\)",'',t)))
def rakst(w):
    if not X: return False
    for t in re.findall(r"[^\W\d_]+(?:[’'][^\W\d_]+)*",w):
        if t in VS or t.lower() in VS or t in FS or t.lower() in FS: continue
        if any(h.lookup(t) or h.lookup(t.lower()) for h in X.H.values()): continue
        return False
    return True
def noz(w,ens):
    if not X or not X.V: return False
    n=m.n(w); n2=m.n(AR.sub('',w)); 
    for e in ens:
        if ES.get(e,set())&{n,n2}: return True
        for sk in SK.get(n,[])+(SK.get(n2,[]) if n2!=n else []):
            if re.search(r'(^|[;,(:] ?|to |an? |the )'+re.escape(e)+r'($|[;,.:)( ])',sk): return True
    return False
N='/home/claude/w/net/'
AP={(i,bare(v).lower()) for i,v in (json.load(open(f'{N}visi/{l}.json')) if os.path.exists(f'{N}visi/{l}.json') else [])}
PO={(i,bare(v).lower()) for i,v in json.load(open(N+'de-apst.json'))} if l=='de' else set()
IN={x.split('|')[0]:x.rstrip('\n').split('|',3) for x in open(f'{N}{l}/spriedumi.txt',encoding='utf-8') if x.count('|')>2} if os.path.exists(f'{N}{l}/spriedumi.txt') else {}
IN={i:a for i,a in IN.items() if a[1] in('OK','LABOT')}
gloss={}
for r in V:
    ens=[en(e) for e in r['en'].split(' • ')]
    for w in r['glosa'].split(' • '):
        w0=w; w=bare(w)
        if not w: continue
        dz=''
        if l=='de':
            a=re.match(r'(der/die|der|die|das) (?=[A-ZÄÖÜ])',w)
            if a: dz=a[1]; w=w[a.end():]
        lv='' if l=='lv' else LV[r['id']]; k=(w.lower(),lv)
        if k in seen:
            q=seen[k]
            if K not in q[7]: q[7]=(q[7]+'; ' if q[7] else '')+f'{K} {r["id"]}'
            c['jau']+=1; continue
        a,b=rakst(w),noz(w,ens); wo=bare(w0).lower(); q=IN.get(r['id']); q=q if q and (q[1]=='OK' or q[2].strip()==r['glosa']) else None
        if l=='lb': s,av='pārbaudīts vārdnīcā','LOD.lu: vārds un nozīme (visas 4. posma glosas)'
        elif (r['id'],wo) in PO: s,av='pārbaudīts vārdnīcā','nozīmi apstiprina PONS EN–DE'
        elif (r['id'],wo) in AP: s,av='pārbaudīts vārdnīcā','nozīmi apstiprina Vikivārdnīcas (12 valodu izdevumi)'+('; DE–IS vārdnīca' if l=='is' else '')
        elif q: s,av='pārbaudīts vārdnīcā','28.12. vārdnīcās, foto vai internetā: '+q[3].replace('\t',' ')[:250]
        elif b: s,av='pārbaudīts vārdnīcā','nozīmi apstiprina angļu Vikivārdnīca'+('; rakstība bibliotēkā' if a else '')
        elif a: s,av='neapstiprināts','rakstība bibliotēkā ir; nozīmi avoti tieši neapstiprina, salīdzinājuši divi palīgi'
        elif l=='de': s,av='neapstiprināts','rakstība vārdnīcā igerman98 nav; salīdzinājuši divi palīgi'
        else: s,av='neapstiprināts','rakstība bibliotēkā nav atrasta; salīdzinājuši divi palīgi'
        st[(s,a)]=st.get((s,a),0)+1; c['jauni']+=1
        q=[w,P.get(pos.get(r['id'],''),''),dz,'',lv,'angļu: '+r['en'],'',f'{K} {r["id"]}',s,av,D,'']; seen[k]=q; R.append(q)
R.sort(key=lambda r:(m.n(r[0]),r[0],r[4]))
os.makedirs(f'{O}/{L}',exist_ok=True); assert all(len(r)==12 and not any('\n' in x or '\t' in x for x in r) for r in R)
open(f'{O}/{L}/vardi.tsv','w',encoding='utf-8',newline='').write('\n'.join('\t'.join(r) for r in [H]+R)+'\n')
pp=f'{B}/{L}/parbauditie.tsv'; old=open(pp,encoding='utf-8').read().rstrip('\n') if os.path.exists(pp) else 'vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums'
G={x['id']:x for x in V}; base={}
for i in [x for x in range(1,13) if os.path.exists(f'/home/claude/w/{l}/v-{x:02d}.txt')]:
    for x in open(f'/home/claude/w/{l}/v-{i:02d}.txt',encoding='utf-8'):
        x=x.rstrip('\n').split('|'); base[x[0]]=x
new=[]
for f in FX:
    i=f['id']; b=next((y for y in base[i] if y.startswith('TAGAD')),None); b=re.sub(r'^TAGAD:? *','',b) if b else ''
    new.append('\t'.join([b,i,f'{K} (angļu: {G[i]["en"]})','labots angļu kursam (salīdzināts ar angļu vārdu; vācu kursā var būt pareizi)',f['glosa'],f['iemesls'].replace('\t',' '),D]))
old='\n'.join(x for x in old.split('\n') if len(x.split('\t'))<3 or not x.split('\t')[2].startswith(K))
if 1: open(f'{O}/{L}/parbauditie.tsv','w',encoding='utf-8',newline='').write(old+'\n'+'\n'.join(new)+'\n')
print(l,len(R),c,{f'{k[0]}/{"rakst" if k[1] else "-"}':v for k,v in st.items()},'labojumi',len(new))
