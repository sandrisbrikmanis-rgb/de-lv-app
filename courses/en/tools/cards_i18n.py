#!/usr/bin/env python3
"""Angļu skaidrojošo kartīšu tulkošana (GB pamats + USA atšķirības).
  python3 tools/cards_i18n.py src            cards/tulk/src/k-NN.txt (GB, pilnas) un us-NN.txt (USA: tikai rindas, kuru LV teksts atšķiras no GB)
  python3 tools/cards_i18n.py check <l> k-01 us-01 … | visi    tulk/<l>/*.txt pārbaude pret src
  python3 tools/cards_i18n.py build <l>      cards/<l>/kartites-gb.json un kartites-us.json (secība un ids kā LV)
Pirms src: python3 tools/build_us_cards.py <visas partijas> papildus. Avota rinda: E angļu = LV; C vārds = nozīme = angļu – LV.
Tulkojuma rinda: E tulkojums; C nozīme = tulkojums. Valodu iestatījumi: cards_lang_cfg.py (no spāņu kursa)."""
import shutil,subprocess,re,sys,os,glob,json,copy
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');sys.path.insert(0,'tools')
BU='variants/us/cards/build/';T='cards/tulk/'
def parse(p):
    o=[]
    for b in re.split(r'(?m)^@ ',open(p).read())[1:]:
        L=[x.rstrip() for x in b.strip().split('\n') if x.strip()];o.append((L[0].split(' | '),[x for x in L[1:] if x[0]!='K']))
    return o
def lvp(x):
    if x[0]=='E':return 'E '+x.split(' = ',1)[1]
    if x[0]=='C':
        w,m,e=x[2:].split(' = ');return 'C '+m+' = '+e.split(' – ',1)[1]
    return x
shown=lambda v:{c['en']:c for c in json.load(open(f'{BU}kartites-{v}.json'))}
def groups():
    """(partija, GB kartītes, USA kartītes) — tikai lietotnē rādāmās"""
    g,u=shown('gb'),shown('us');B=sorted({os.path.basename(f)[:-4] for f in glob.glob(BU+'*/*.txt')})
    for b in B:
        r=[]
        for v,s in(('gb',g),('us',u)):
            p=f'{BU}{v}/{b}.txt';r.append([(h,L) for h,L in parse(p) if h[0] in s] if os.path.exists(p) else [])
        yield b,*r
def usrows(gb,h,L):
    """USA kartītes rindas, kas jātulko atsevišķi: (virsraksts jauns?, [rindas])"""
    if h[0] not in gb:return True,L
    H,M=gb[h[0]];k={lvp(x) for x in M};return h[3]!=H[3],[x for x in L if lvp(x) not in k]
def src():
    os.makedirs(T+'src',exist_ok=True);n=[0,0,0]
    for b,G,U in groups():
        if G:open(f'{T}src/{b}.txt','w').write('\n'.join('@ '+' | '.join(h)+'\n'+'\n'.join(L)+'\n' for h,L in G));n[0]+=len(G)
        d={h[0]:(h,L) for h,L in G};o=[]
        for h,L in U:
            nh,R=usrows(d,h,L)
            if nh or R:o.append('@ '+' | '.join(h)+'\n'+''.join(x+'\n' for x in R));n[1]+=1;n[2]+=len(R)
        if o:open(f'{T}src/us-{b}.txt','w').write('\n'.join(o))
    print('GB kartītes',n[0],'USA kartītes ar jaunu tekstu',n[1],'rindas',n[2])
def acc(s):
    d={};b=re.findall(r'\*([^*]+)\*',s);p=re.findall(r'_([^_]+)_',s)
    if b:d['blue']=list(dict.fromkeys(b))
    if p:d['purple']=list(dict.fromkeys(p))
    return re.sub(r'[*_]','',s),d
WD=re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*");C_={'E':0,'W':0}
def err(*a):C_['E']+=1;print('E',*a)
def warn(*a):C_['W']+=1;print('W',*a)
def check(l,B):
    import cards_lang_cfg as K
    cfg=K.LANG[l];D=T+l+'/';DASH=l not in('lt','et','hu','pl','cs','sk','nl');SP=EN=None
    HP=[x for x in cfg['hun'].split('|')];FAST=l not in('it','fr') and shutil.which('hunspell') and all(os.path.exists(x+'.dic') and os.path.exists(x+'.aff') for x in HP) and l not in('hu','fi','is','et','lb')
    try:
        if FAST:raise StopIteration
        S=[K.load_dict(x) for x in cfg['hun'].split('|')];SP=lambda w:any(d.lookup(w) for d in S)
        e=K.load_dict(K.CACHE+'/en/en_GB');EN=e.lookup
    except StopIteration:SP=lambda w:False
    except Exception as x:print('Pareizrakstības vārdnīcas nav:',x)
    OK=set(open(D+'ok.txt').read().split()) if os.path.exists(D+'ok.txt') else set();cache={}
    def known(w):
        if l in('it','fr') and re.search("[’']",w):return all(known(x) for x in re.split("[’']",w)[1:] if len(x)>1)
        if w not in cache:
            try:cache[w]=bool(SP(w) or SP(w.lower()) or SP(w.capitalize()) or('-' in w and all(len(x)<2 or SP(x) or SP(x.capitalize()) for x in w.split('-'))))
            except Exception:cache[w]=True
        return cache[w]
    if B==['visi']:B=[os.path.basename(f)[:-4] for f in sorted(glob.glob(T+'src/*.txt'))]
    if FAST:
        ws={w for b in B if os.path.exists(D+b+'.txt') for w in WD.findall(re.sub(r'[*_]','',open(D+b+'.txt').read())) if len(w)>1};V={}
        for w in ws:V[w]={w,w.lower(),w.capitalize()}|({y for x in w.split('-') for y in(x,x.capitalize()) if len(x)>1} if '-' in w else set())
        al=sorted(set().union(*V.values())) if V else [];good=set()
        for x in HP:
            r=subprocess.run(['hunspell','-i','utf-8','-l','-d',x],input='\n'.join('^'+w for w in al),capture_output=True,text=True)
            good|=set(al)-set(r.stdout.split('\n'))
        for w in ws:cache[w]=bool(V[w]&{w,w.lower(),w.capitalize()}&good or('-' in w and all(len(x)<2 or x in good or x.capitalize() in good for x in w.split('-'))))
    for b in B:
        s_=parse(f'{T}src/{b}.txt');p=D+b+'.txt'
        if not os.path.exists(p):err(b,'faila nav');continue
        t_=parse(p);a=[x[0][0] for x in s_];c=[x[0][0].strip() for x in t_]
        if a!=c:err(b,'kartītes/secība: trūkst',[x for x in a if x not in c],'liekas',[x for x in c if x not in a]);continue
        for(h,L),(g,M) in zip(s_,t_):
            n=h[0]
            if len(g)!=2:err(b,n,'@ rindā jābūt „vārds | nozīmes”');continue
            if [x[0] for x in L]!=[x[0] for x in M]:err(b,n,'rindu veidi:',''.join(x[0] for x in M),'jābūt',''.join(x[0] for x in L));continue
            H=g[1].strip();ms=H.split(' • ');txts=[H]
            if len(ms)!=len(h[3].split(' • ')):err(b,n,'nozīmju skaits',H,'|',h[3])
            if len({m.lower() for m in ms})!=len(ms):err(b,n,'virsrakstā divas vienādas nozīmes, vajag precizējumu iekavās:',H)
            for m in ms:
                if m[:1]!=m[:1].upper():warn(b,n,'virsraksta nozīme ar mazo burtu',m)
            enw={w.lower() for x in L for w in WD.findall(x.split(' = ')[0] if x[0]=='E' else ' '.join(re.findall(r'\*([^*]+)\*',x)) if x[0]!='C' else x.rsplit(' – ',1)[0])}|{w.lower() for w in WD.findall(n)}
            enw|={w.lower() for x in L+M if x[0] in'XTI' for q in re.findall(r'[„“«”»]([^”“«»„]*)[”“»«]',x) for w in WD.findall(q)}
            for i,(x,y) in enumerate(zip(L,M)):
                k=x[0];t=y[2:].strip()
                if t.count('*')%2 or t.count('_')%2:err(b,n,'nepāra krāsu zīmes',t);continue
                if not t:err(b,n,'tukša rinda',k);continue
                u,d=acc(t)
                for q in d.get('purple',[])+d.get('blue',[]):
                    if not re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',u):err(b,n,'krāsa vārda daļai',q)
                if k in'XTI':
                    v,w=set(d.get('blue',[])),set(acc(x)[1].get('blue',[]))
                    if re.search('latvi|satversm',x,re.I):warn(b,n,'LV rinda par latviešu valodu, pārbaudi, vai patiesa:',t)
                    elif v!=w:warn(b,n,'zilie atšķiras no LV: trūkst',sorted(w-v),'lieki',sorted(v-w))
                    if k=='X' and 'Galvenā doma' in x and not u.replace('\u00a0',' ').startswith(cfg['main']):err(b,n,'rinda jāsāk ar',cfg['main'])
                    r=u
                    for z in sorted(d.get('blue',[]),key=len,reverse=True):r=re.sub(r'(?<!\w)'+re.escape(z)+r'(?!\w)',' ',r)
                    txts.append(r)
                    if cfg.get('lvname') and re.search(cfg['lvname'],u) and not re.search('Latvij',x):warn(b,n,'pieminēta latviešu valoda',u)
                elif k=='E':
                    if d.get('blue'):err(b,n,'E rindā zils',t)
                    if not d.get('purple'):err(b,n,'E bez violetā',t)
                    if ' = ' in t:err(b,n,'E rindā „ = ”: raksti tikai tulkojumu',t)
                    if u[-1:] not in '.?!…;»”“"\')':warn(b,n,'E bez pieturzīmes beigās',u)
                    txts.append(u)
                else:
                    if len(t.split(' = '))!=2:err(b,n,'C jābūt „nozīme = tulkojums”',t);continue
                    if '*' in t or '_' in t:err(b,n,'C rindā krāsu zīmes',t)
                    txts+=t.split(' = ')
            full=' ¦ '.join(txts)
            if DASH and ' – ' in full:warn(b,n,'domuzīme „ – ”, vajag „ — ”')
            nat=set('čšžČŠŽ') if l in('cs','sk','hr','sr','bs','sl','lt','et') else set()
            if l=='lt':nat|=set('ėįųūĖĮŲŪ')
            for t in txts:
                if any(ch in K.LV_LETTERS and ch not in cfg.get('letters','')+cfg.get('okletters','') and ch not in nat for ch in t):err(b,n,'latviešu burti:',t)
            fq=re.sub(r'(?<=\w)’(?=\w| |$|[\'«„“])','',full) if l in('it','fr','lb','sq') else full
            for ch in cfg.get('badquotes',''):
                if ch in fq:warn(b,n,'pēdiņas',ch)
            if '"' in full:err(b,n,'taisnās pēdiņas "')
            if cfg.get('foreign') and re.search('['+cfg['foreign']+']',re.sub('|'.join(map(re.escape,sorted(enw,key=len,reverse=True))) or '$^',' ',full.lower())):warn(b,n,'svešas valodas burti')
            for m in re.finditer(cfg['badwords'],full) if cfg.get('badwords') else []:
                if m.group().lower() not in enw:warn(b,n,'nevēlams vārds:',m.group(),'|',full[max(0,m.start()-30):m.end()+30])
            for m in re.finditer(r'(?<!\w)([^\W\d_]{2,}) \1(?!\w)',full):warn(b,n,'vārds divreiz',m.group())
            if SP:
                for w in dict.fromkeys(WD.findall(full)):
                    if len(w)>1 and w.lower() not in enw and w not in OK and not known(w):warn(b,n,'rakstība:',w)
        print(b,len(s_),'kartītes')
    print('KĻŪDAS',C_['E'],'BRĪDINĀJUMI',C_['W']);return not C_['E']
def make(b,h,L,R,H,meta):
    """R: LV rinda (ar indeksu) → tulkojums"""
    o=dict(id=meta['id'],level=meta['level'],en=h[0],type='POLY',translation=H,forms=meta['forms'],explanation=[],examples=[],comparison=[],tip=[],important=[]);A=dict(explanation=[],examples=[],comparison=[],tip=[],important=[])
    for x,t in zip(L,R):
        k=x[0]
        if k in'XTI':
            f={'X':'explanation','T':'tip','I':'important'}[k];u,d=acc(t);o[f].append(u);A[f].append(d)
        elif k=='E':
            e1,e2=acc(x[2:].split(' = ')[0]);u,d=acc(t);o['examples'].append({'en':e1,'lv':u});A['examples'].append({'en':e2,'lv':d})
        else:
            w,m,ex=x[2:].split(' = ');z=t.split(' = ');o['comparison'].append(dict(word=w,meaning=z[0].strip(),example=ex.split(' – ')[0]+' – '+z[1].strip()))
            A['comparison'].append({'word':{'green':[w]},'meaning':{'purple':[q for q in re.split(r'[;·] ',z[0].strip()) if q]}})
    o['sectionAccents']=A;o['ids']=meta['ids'];return o
def build(l):
    """atslēga (vārds, id): vienam vārdam var būt divas kartītes"""
    D=T+l+'/';me={v:json.load(open(f'{BU}kartites-{v}.json')) for v in('gb','us')};ix={v:{(c['en'],c['id']):c for c in me[v]} for v in me};out={'gb':{},'us':{}};K=lambda h:(h[0],h[1])
    def rd(n):
        if not os.path.exists(f'{T}src/{n}.txt'):return {}
        a,b=parse(f'{T}src/{n}.txt'),parse(f'{D}{n}.txt');assert [x[0][0] for x in a]==[x[0][0].strip() for x in b],n
        return {K(x[0]):(x[1],y[0][1].strip(),[q[2:].strip() for q in y[1]]) for x,y in zip(a,b)}
    for b,G,U in groups():
        tg,tu=rd(b),rd('us-'+b)
        for h,L in G:
            if K(h) in ix['gb']:out['gb'][K(h)]=make(b,h,L,tg[K(h)][2],tg[K(h)][1],ix['gb'][K(h)])
        for h,L in U:
            k=K(h)
            if k not in ix['us']:continue
            m={}
            if k in tg:m={lvp(x):t for x,t in zip(tg[k][0],tg[k][2])}
            if k in tu:m.update({lvp(x):t for x,t in zip(tu[k][0],tu[k][2])})
            miss=[x for x in L if lvp(x) not in m]
            if miss:print('E',b,k,'nav tulkojuma',miss);C_['E']+=1;continue
            out['us'][k]=make(b,h,L,[m[lvp(x)] for x in L],(tu if k in tu else tg)[k][1],ix['us'][k])
    os.makedirs(f'cards/{l}',exist_ok=True)
    for v in out:
        json.dump([out[v][c['en'],c['id']] for c in me[v] if (c['en'],c['id']) in out[v]],open(f'cards/{l}/kartites-{v}.json','w'),ensure_ascii=False,indent=0);print(l,v,len(out[v]),'no',len(me[v]))
if __name__=='__main__':
    c=sys.argv[1]
    if c=='src':src()
    elif c=='check':sys.exit(not check(sys.argv[2],sys.argv[3:]))
    else:build(sys.argv[2])
