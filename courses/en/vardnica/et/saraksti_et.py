from etan import *
R=ettok.R;SRC=R+'cards/tulk/src/';TG=R+'cards/tulk/et/'
W=json.load(open(D+'W.json'))
rd=lambda q:{os.path.basename(p)[:-4]:open(p).read().split('\n') for p in glob.glob(q+'*.txt')}
FL=rd(SRC);SL=rd(TG)
def rows(Q):
    o={};c=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
seen=set();o0=[];o1=[];o2=[];oc=[];oc0=[];n=collections.Counter();heads={}
ll=lambda w:{x.lower() for x in lem(w)}
def expl(m,k=3,z=430):
    p=m[:1].lower()+m[1:];p=re.sub(r'\s*\([^)]*\)','',p).strip()
    a=(sk(p,z) if ' ' not in p and '-' not in p else '')
    if ' ' in p and ent(p):a='ŠĶIRKLIS '+sk_ph(p,z)
    if not a:a=' ;; '.join(sk(w,z//2) or w+': NAV Sõnaveebā' for w in cw(p)[:k])
    return a[:z]
def sk_ph(p,z):
    e=ent(p);return p+': '+' | '.join(' '.join(m['d'])[:110]+(' {en: '+', '.join(m['en'])+'}' if m['en'] else '') for m in e['m'])[:z]
for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
    en=None
    for i,s in enumerate(Q,1):
        if s[:2]=='@ ':
            en,_,h=s[2:].partition(' | ');en=en.strip();cnt=collections.Counter()
            q=SR[b].get((en,'@',0),'').split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');HL=heads.setdefault(en,set())
            for w in cw(h):HL|=ll(w)
            for j,m in enumerate(h.split(' • ')):
                if (en,m) in seen:continue
                seen.add((en,m));n['virsr']+=1;z=hit(en,m);l=lv[j] if j<len(lv) else str(lv)
                r=f"{b}:{i}\t{en}\t{m}\tLV: {l}\t{expl(m)}"
                if z:n['virsr '+z]+=1;o0.append(f"{b}:{i}\t{en}\t{m}\tLV: {l}\t{z}\t{expl(m,2,170)}")
                else:o1.append(r)
        elif s[:1] in 'XECTI' and s[1:2]==' ':
            cnt[s[0]]+=1;src=SR[b].get((en,s[0],cnt[s[0]]),'')
            if s[0]=='E':
                for v in re.findall('_([^_]+)_',s):
                    ws=cw(v);n['viol']+=1
                    if ws and not any(ll(w)&heads[en] for w in ws) and not hit(en,v):o2.append(f"{b}:{i}\t{en}\t{h}\tVIOLETS: {v}\t{s}\t{src}\t{expl(v,2,260)}")
            if s[0]=='C':
                m=s[2:].split(' = ')[0];e=src[2:].split(' = ')[0];n['C']+=1
                if (e,m) in seen:continue
                seen.add((e,m));P=re.split('[;,] ',re.sub(r'\([^)]*\)','',m))
                if not any(hit(e,x) for x in P):oc.append(f"{b}:{i}\t{e} = {m}\t{s}\t{src}\t{' ;; '.join(expl(x,2,170) for x in P[:3])[:380]}")
                else:n['C ok']+=1;oc0.append(f"{b}:{i}\t{e} = {m}\t{src.split(' = ')[1] if ' = ' in src else ''}")
SN=json.load(open(R+'lessons/i18n/et.json'));sys.path.insert(0,R+'tools');import lesson_i18n as LL
NN={i:SN.get(LL.key(t),'') for i,t,c in LL.order()}
def ctx(v):
    a,b=v.split(':');return (NN[int(b)] if a=='nod' else SL[a][int(b)-1])[:190]
o3=[];o6=[];o7=[];o8=[]
for l,(p,f,r) in sorted(LEM.items()):
    v=[y for x in f.values() for y in x]
    e=ent(l)
    if p=='H' or len(l)<2:continue
    o=SV.get(l)
    if not e or not e.get('eki'):
        st='NAV' if not o else ('forma: '+o['nav'][:90] if 'vorm s' in o.get('nav','') else 'NAV' if not e else 'tikai terminu bāzē '+e['term'][0][0] if e['term'] else 'NAV')
        o3.append(f"{l}\t{p}\t×{len(v)}\t{'saliktenis '+r if '_' in r else r}\t{st}\tformas: {', '.join(list(f)[:5])}\tViki: {'; '.join(x[1][:60] for x in KG.get(l,[])[:2])}\t{' '.join(v[:5])}\t{ctx(v[0])}")
    else:
        rg=[set(m['reg'])|set(e['reg0']) for m in e['m']]
        bad={'kõnekeelne','vananenud','harv','murdeline','vulgaarne','madalkeelne','släng','kõrgstiil','ajalooline','halvustav','luulekeelne','arhailine','rahvapärane','argine','lastekeelne'}
        if rg and all(x&bad for x in rg) and len(e['h'])<2:o6.append(f"{l}\t{'+'.join(sorted(set().union(*rg)))}\t{sk(l,260)}\tsin.: {', '.join(e['m'][0]['syn'][:6])}\t{' '.join(v[:6])}\t{ctx(v[0])}")
        if e.get('selg'):o7.append(f"{l}\t{e['selg'][:420]}\t×{len(v)} {' '.join(v[:5])}\t{ctx(v[0])}")
for fn,o in(('L0-virsraksti-ok',o0),('L1-virsraksti',o1),('L2-violetie',o2),('L2c-nozimes',oc),('L2c0-nozimes-ok',oc0),('L3-nav-sonaveeb',o3),('L6-stils',o6),('L7-eki-iesaka',o7)):
    open(D+fn+'.txt','w').write('\n'.join(o));print(fn,len(o))
print(dict(n))
