"""Meksikas slāņa skaidrojošo kartīšu tulkojumi (variants/mx/nozimes-darbs).
  extract <l>            -> /home/claude/w/mxt/in/<l>-1.txt, -2.txt
  check <l> [1|2]        out/<l>-N.txt (nr ⇥ teksts) pārbaude
vienibas.json: nr,id,es,mx,veids(V S E CM CT),lauks,lv(ar zīmēm),lv_bija,es_teikums; F rindas: frazes.json"""
import sys,re,json,os,glob
B=os.path.dirname(os.path.abspath(__file__))+'/..'; os.chdir(B); sys.path.insert(0,'tools')
D='variants/mx/nozimes-darbs/'; W='/home/claude/w/mxt/'; N='cards/nozimes/'
U=json.load(open(D+'vienibas.json'))
def parse(p):
    o={}
    for b in re.split(r'(?m)^@ ',open(p).read())[1:]:
        L=[x.rstrip() for x in b.strip().split('\n') if x.strip()]; h=L[0].split(' | ')
        o[h[0].strip()]=(h,{k:[x[2:].strip() for x in L[1:] if x[0]==k] for k in 'XECTI'})
    return o
def load(l):
    """(id,es)->(h,rindas) ar krāsu zīmēm; id no LV"""
    R={}
    for f in ['paraugs']+[f'k-{i:02d}' for i in range(1,31)]:
        lv=parse(f'{N}txt/{f}.txt'); t=lv if l=='lv' else parse(f'{N}tulk/{l}/{f}.txt')
        for e,(h,r) in lv.items(): R[(h[1].strip(),e)]=t[e]
    return R
def old(T,u):
    h,r=T[(u['id'],u['es'])]; l=u['lauks']
    if u['veids']=='V': return h[1]
    n=int(l[1])
    if u['veids']=='S': return r[{'x':'X','t':'T','i':'I'}[l[0]]][n]
    if u['veids']=='E': return r['E'][n]
    return r['C'][n].split(' = ')[0 if u['veids']=='CM' else 1]
def halves():
    ks=list(dict.fromkeys((u['id'],u['es']) for u in U)); tot=len(U); n=0; A=set()
    for k in ks:
        if n>=tot/2: break
        A.add(k); n+=sum((u['id'],u['es'])==k for u in U)
    return A
def part(p): A=halves(); return [u for u in U if ((u['id'],u['es']) in A)==(str(p)=='1')]
def extract(l):
    T=load(l); os.makedirs(W+'in',exist_ok=True); os.makedirs(W+'out',exist_ok=True)
    for p in '12':
        o=[];k0=None
        for u in part(p):
            k=(u['id'],u['es'])
            if k!=k0:
                k0=k; o.append(f"\n# {u['mx']} | nozīmes Meksikā: {u['noz']} | {l} līdz šim: {T[k][0][1]}"+(f" | Spānijas kartītē vārds bija {u['es']}" if u['es']!=u['mx'] else ''))
            o.append(f"{u['nr']} {u['veids']}"+(f" [{u['esteik']}]" if u['esteik'] else '')); o.append(f"  LV: {u['lv']}"); o.append(f"  LV bija: {u['lv_bija']}"); o.append(f"  {l} bija: {old(T,u)}")
        open(f'{W}in/{l}-{p}.txt','w').write('\n'.join(o)+'\n')
def acc(s): return set(re.findall(r'\*([^*]+)\*',s)),re.findall(r'_([^_]+)_',s),re.sub('[*_]','',s)
def read(l,p):
    R={}
    for x in open(f'{W}out/{l}-{p}.txt',encoding='utf-8'):
        if x.strip():
            a=x.rstrip('\n').split('\t'); R[a[0]]=a[1].strip() if len(a)==2 else None
    return R
def check(l,ps):
    import check_cards_lang as K
    cfg=K.LANG[l]; MAIN={'de':'Hauptgedanke:'}.get(l,cfg['main']); E=Wn=0
    out=[]
    def er(*a): nonlocal E; E+=1; out.append('E '+' '.join(map(str,a)))
    def wa(*a): nonlocal Wn; Wn+=1; out.append('W '+' '.join(map(str,a)))
    try:
        ds=[K.load_dict(x) for x in cfg['hun'].split('|')]
        look=lambda w:any(d.lookup(v) for d in ds for v in (w,w.lower(),w.capitalize()))
    except Exception as e: look=None; print('vārdnīcas nav',e)
    okf=f'{N}tulk/{l}/ok.txt'; OK=set(open(okf).read().split()) if os.path.exists(okf) else set()
    T=load(l); known=set(w for h,r in T.values() for w in re.findall(r"[^\W\d_]+",h[1]+' '+' '.join(sum(r.values(),[]))))
    DASH=l not in('lt','et','hu','pl','cs','sk','nl'); native=set('čšžČŠŽ') if l in('cs','sk','hr','sr','bs','sl','lt','et') else set()
    if l=='lt': native|=set('ėįųūĖĮŲŪ')
    for p in ps:
        R=read(l,p); V={}
        for u in part(p):
            n=str(u['nr']); w=f"{n} {u['mx']} {u['veids']}{u['lauks']}:"
            t=R.pop(n,None)
            if not t: er(w,'trūkst vai nav divu lauku'); continue
            b,pu,pl=acc(t); lb,lp,ll=acc(u['lv'])
            if t.count('*')%2 or t.count('_')%2: er(w,'nepāra zīmes',t); continue
            if u['veids']=='S':
                miss=[z for z in lb-b if not any(z in y for y in b)]
                if b!=lb: (wa if not miss and b<=lb or re.search('latvi',u['lv'],re.I) else er)(w,'zilie atšķiras: trūkst',sorted(lb-b),'lieki',sorted(b-lb))
                if lp and not pu: wa(w,'nav violetā, LV ir',lp)
                if u['lauks']=='x0' and not pl.replace('\u00a0',' ').startswith(MAIN): er(w,'jāsākas ar',MAIN)
            elif u['veids']=='E':
                if b: er(w,'E rindā zils')
                if not pu: er(w,'E bez violetā')
            elif b or pu: er(w,'te krāsu zīmju nav')
            if u['veids']=='V':
                if len(t.split(' • '))!=len(u['lv'].split(' • ')): er(w,'nozīmju skaits',t)
                if len({x.lower() for x in t.split(' • ')})<len(t.split(' • ')): er(w,'divas vienādas nozīmes, vajag precizējumu iekavās',t)
            for q in pu:
                if not re.search(r'(?<!\w)'+re.escape(q)+r'(?!\w)',pl): er(w,'violets vārda daļai',q)
            if ' = ' in t: er(w,'„ = ” nedrīkst')
            bad=[c for c in set(pl) if c in K.LV_LETTERS and c not in cfg.get('letters','')+cfg.get('okletters','') and c not in native]
            if bad: er(w,'latviešu burti',pl)
            if DASH and ' – ' in pl: wa(w,'domuzīme „ – ”, vajag „ — ”')
            fq=re.sub(r'(?<=\w)’(?=\w| |$|[\'«„“])','',pl) if l in('it','fr','lb','sq') else pl
            for c in cfg.get('badquotes',''):
                if c in fq: wa(w,'pēdiņas',c)
            if '"' in pl: er(w,'taisnās pēdiņas')
            if look:
                r=re.sub(r'\*[^*]*\*',' ',t).replace('_',''); r=re.sub(r'„[^”“]*[”“]',' ',r) if l not in() else r
                esw=set(re.findall(r"[^\W\d_]+",(u['esteik']+' '+u['lv']+' '+u['mx']).lower()))
                for x in dict.fromkeys(re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*",r)):
                    if len(x)>1 and x.lower() not in esw and x not in OK and x not in known and not look(x) and not all(look(y) or y in known or len(y)<3 for y in re.split("[-'’]",x)): wa(w,'rakstība:',x)
        if R: er(p,'lieki numuri',list(R)[:9])
    print('\n'.join(out)); print(l,'KĻŪDAS',E,'BRĪDINĀJUMI',Wn)
if __name__=='__main__':
    if sys.argv[1]=='extract': [extract(l) for l in sys.argv[2:]]
    if sys.argv[1]=='check': check(sys.argv[2],sys.argv[3:] or ['1','2'])
