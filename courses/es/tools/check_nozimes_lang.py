"""python3 tools/check_nozimes_lang.py <l> k-01 [k-02 … | paraugs | visi]
tulk/<l>/k-NN.txt + txt/k-NN.txt (LV, spāņu lauki) → <l>/k-NN.json; pārbauda struktūru, zilos pret LV, violetos, burtus, pēdiņas, pareizrakstību."""
import re,sys,json,os,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');sys.path.insert(0,'tools')
import check_cards_lang as K
N='cards/nozimes/';l=sys.argv[1];cfg=K.LANG[l]
B=sys.argv[2:]
if B==['visi']:B=['paraugs']+[f'k-{i:02d}' for i in range(1,31)]
DASH=l not in('lt','et','hu','pl','cs','sk','nl')
MAIN={'de':'Hauptgedanke:'}.get(l,cfg['main'])
E=W=0
def err(*a):
    global E;E+=1;print('E',*a)
def warn(*a):
    global W;W+=1;print('W',*a)
class _M:
    def __init__(s,d): s.d=d
    def lookup(s,w): return any(x.lookup(w) for x in s.d)
try: SP=_M([K.load_dict(x) for x in cfg['hun'].split('|')]) if '|' in cfg['hun'] else K.load_dict(cfg['hun'])
except Exception as e: SP=None;print('Pareizrakstības vārdnīcas nav:',e)
OKF=f'{N}tulk/{l}/ok.txt';OK=set(open(OKF).read().split()) if os.path.exists(OKF) else set()
def parse(p):
    o=[]
    for b in re.split(r'(?m)^@ ',open(p).read())[1:]:
        L=[x.rstrip() for x in b.strip().split('\n') if x.strip()];o.append((L[0].split(' | '),[x for x in L[1:] if x[0]!='K']))
    return o
def acc(s):
    d={};b=re.findall(r'\*([^*]+)\*',s);p=re.findall(r'_([^_]+)_',s)
    if b:d['blue']=list(dict.fromkeys(b))
    if p:d['purple']=list(dict.fromkeys(p))
    return re.sub(r'[*_]','',s),d
WD=re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*")
sp_cache={}
def known(w):
    if l in('it','fr','lb') and re.search("[’']",w):
        return all(known(x) for x in re.split("[’']",w)[1:] if len(x)>1)
    if w not in sp_cache:
        try: sp_cache[w]=bool(SP.lookup(w) or SP.lookup(w.lower()) or SP.lookup(w.capitalize()) or ('-' in w and all(SP.lookup(x) or SP.lookup(x.capitalize()) or len(x)<2 for x in w.split('-'))))
        except Exception: sp_cache[w]=True
    return sp_cache[w]
for b in B:
    src=parse(f'{N}txt/{b}.txt');p=f'{N}tulk/{l}/{b}.txt'
    if not os.path.exists(p):err(b,'faila nav');continue
    tr=parse(p);out=[]
    a=[x[0][0].strip() for x in src];c=[x[0][0].strip() for x in tr]
    if a!=c:err(b,'kartītes/secība: trūkst',[x for x in a if x not in c],'liekas',[x for x in c if x not in a]);continue
    for (h,L),(g,M) in zip(src,tr):
        n=h[0].strip()
        if len(g)!=2:err(b,n,'@ rindā jābūt „vārds | nozīmes”');continue
        if [x[0] for x in L]!=[x[0] for x in M]:err(b,n,'rindu veidi:',''.join(x[0] for x in M),'jābūt',''.join(x[0] for x in L));continue
        T=g[1].strip();ms=T.split(' • ')
        if len(ms)!=len(h[3].split(' • ')):err(b,n,'nozīmju skaits',T,'|',h[3])
        if len(set(m.lower() for m in ms))!=len(ms):err(b,n,'virsrakstā divas vienādas nozīmes, vajag precizējumu iekavās:',T)
        for m in ms:
            if m[:1]!=m[:1].upper():warn(b,n,'virsraksta nozīme ar mazo burtu',m)
        o=dict(id=h[1].strip(),level=h[2].strip(),es=n,type='POLY',translation=T,forms=[x.strip() for x in h[4].split(',')],explanation=[],examples=[],comparison=[],tip=[],important=[]);A=dict(explanation=[],examples=[],comparison=[],tip=[],important=[]);pur=set();txts=[T]
        for x,y in zip(L,M):
            k=x[0];s=x[2:];t=y[2:].strip()
            if t.count('*')%2 or t.count('_')%2:err(b,n,'nepāra krāsu zīmes',t);continue
            if not t:err(b,n,'tukša rinda',k);continue
            if k in'XTI':
                f={'X':'explanation','T':'tip','I':'important'}[k];u,d=acc(t);_,q=acc(s);o[f].append(u);A[f].append(d)
                v,w=set(d.get('blue',[])),set(q.get('blue',[]))
                if v!=w and not re.search('latvi',s,re.I):warn(b,n,'zilie atšķiras no LV: trūkst',sorted(w-v),'lieki',sorted(v-w))
                if re.search('latvi',s,re.I):warn(b,n,'LV rinda par latviešu valodu, pārbaudi, vai patiesa:',u)
                r=u
                for z in sorted(d.get('blue',[]),key=len,reverse=True):r=re.sub(r'(?<!\w)'+re.escape(z)+r'(?!\w)',' ',r)
                txts.append(r)
            elif k=='E':
                es,lv=s.split(' = ');u,d=acc(t);e1,e2=acc(es)
                if d.get('blue'):err(b,n,'E rindā zils',t)
                if not d.get('purple'):err(b,n,'E bez violetā',t)
                if u[-1:] not in '.?!…;»”“"\')' :warn(b,n,'E bez pieturzīmes beigās',u)
                if ' = ' in t:err(b,n,'E rindā „ = ”: raksti tikai tulkojumu',t)
                o['examples'].append({'es':e1,'lv':u});A['examples'].append({'es':e2,'lv':d});txts.append(u)
            else:
                w,m,ex=s.split(' = ');z=t.split(' = ')
                if len(z)!=2:err(b,n,'C jābūt „nozīme = tulkojums”',t);continue
                if '*' in t or '_' in t:err(b,n,'C rindā krāsu zīmes',t)
                o['comparison'].append(dict(word=w,meaning=z[0].strip(),example=ex.split(' – ')[0]+' – '+z[1].strip()))
                A['comparison'].append({'word':{'green':[w]},'meaning':{'purple':[q for q in re.split(r'[;,] ',re.sub(r' ?\([^)]*\)','',z[0].strip())) if q]}});txts+=[z[0],z[1]]
            for q in acc(t)[1].get('purple',[]) if k!='C' else []:
                if not re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',acc(t)[0]):err(b,n,'violets vārda daļai',q)
        if o['explanation'] and not o['explanation'][0].replace('\u00a0',' ').startswith(MAIN):err(b,n,'1. rinda jāsāk ar',MAIN)
        o['sectionAccents']=A;out.append(o)
        full=' ¦ '.join(txts)
        esw=set(w.lower() for w in WD.findall(' '.join([e['es'] for e in o['examples']]+[q['word']+' '+q['example'].split(' – ')[0] for q in o['comparison']]+o['forms']+[n]+sum([d.get('blue',[]) for f in('explanation','tip','important') for d in A[f]],[]))))
        esw|=set(w.lower() for x in L for q in re.findall(r'„([^”“]*)[”“]',x) for w in WD.findall(q))
        if DASH and ' – ' in ' ¦ '.join(txts):warn(b,n,'domuzīme „ – ”, vajag „ — ”')
        bad=[ch for ch in set(full) if ch in K.LV_LETTERS and ch not in cfg.get('letters','') and ch not in cfg.get('okletters','')]
        native=set('čšžČŠŽ') if l in('cs','sk','hr','sr','bs','sl','lt','et') else set()
        if l=='lt':native|=set('ėįųūĖĮŲŪ')
        bad=[c for c in bad if c not in native]
        if bad:
            for t in txts:
                if any(c in t for c in bad):err(b,n,'latviešu burti:',t)
        if cfg.get('lvname') and re.search(cfg['lvname'],' ¦ '.join(o['explanation']+o['tip']+o['important'])):warn(b,n,'skaidrojumā pieminēta latviešu valoda')
        fq=re.sub(r'(?<=\w)’(?=\w| |$|[\'«„“])','',full) if l in('it','fr','lb','sq') else full
        for ch in cfg.get('badquotes',''):
            if ch in fq:warn(b,n,'pēdiņas',ch)
        if '"' in full:err(b,n,'taisnās pēdiņas "')
        if cfg.get('foreign') and re.search('['+cfg['foreign']+']',re.sub('|'.join(map(re.escape,sorted(esw,key=len,reverse=True))) or '$^',' ',full.lower())):warn(b,n,'svešas valodas burti')
        if cfg.get('badwords'):
            for m in re.finditer(cfg['badwords'],full):
                if m.group().lower() not in esw:warn(b,n,'nevēlams vārds:',m.group(),'|',full[max(0,m.start()-30):m.end()+30])
        for m in re.finditer(r'(?<!\w)([^\W\d_]{2,}) \1(?!\w)',full):warn(b,n,'vārds divreiz',m.group())
        ll=sum(len(x) for x in L);
        if SP:
            for w in dict.fromkeys(WD.findall(full)):
                if len(w)>1 and w.lower() not in esw and w not in OK and not known(w):warn(b,n,'rakstība:',w)
    os.makedirs(N+l,exist_ok=True);json.dump(out,open(f'{N}{l}/{b}.json','w'),ensure_ascii=False,indent=1);print(b,len(out),'kartītes')
print('KĻŪDAS',E,'BRĪDINĀJUMI',W)
