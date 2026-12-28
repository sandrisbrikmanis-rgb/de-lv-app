from nbsk import *
R_=nbtok.R;SRC=R_+'cards/tulk/src/';TG=R_+'cards/tulk/nb/'
rd=lambda q:{os.path.basename(p)[:-4]:open(p).read().split('\n') for p in __import__('glob').glob(q+'*.txt')}
FL=rd(SRC);SL=rd(TG)
ENW=set(re.findall('[a-z]+',' '.join(' '.join(v) for v in FL.values()).lower()))
HEADS=set(json.load(open(D+'heads.json')))
def rows(Q):
    o={};c=None;cnt=None
    for s in Q:
        if s[:2]=='@ ':c=s[2:].split(' | ')[0].strip();cnt=collections.Counter();o[(c,'@',0)]=s
        elif s[:1] in 'XECTI' and s[1:2]==' ':cnt[s[0]]+=1;o[(c,s[0],cnt[s[0]])]=s
    return o
SR={k:rows(v) for k,v in FL.items()}
def best(en,m):
    P=[x for x in re.split('[;,] ',re.sub(r'\([^)]*\)','',m)) if x.strip()]
    return max((hits(en,x) for x in P),key=len,default=())
def expl(m,z=260):
    c=cw(m);L=list(dict.fromkeys(lem(w)[0] for w in c[:4]));o=[]
    f=re.sub(r'\([^)]*\)','',m).strip(' .!?').lower()
    if len(c)>1 and (KG(f) or wn(f) or f in SW):o.append('['+f+'] '+sk(f,z))
    for l in L:
        x=sk(l,z)
        if not x:
            d=daļas(l);x='NAV'+(' (daļas: '+' + '.join(q+' = '+(sk(q,70) or 'NAV') for q in d)+')' if d else '')
        o.append(l+' = '+x)
    return ' ;; '.join(o)
def pons(en):
    return ' / '.join(x[:150] for x in PONS.get(norm(en),[])[:3])
if __name__=='__main__':
    seen=set();o=collections.defaultdict(list)
    def add(t,vieta,en,m,lv):
        if (en,m) in seen:return
        seen.add((en,m));z=best(en,m)
        if len(z)>=2:o['L0-'+t].append('\t'.join([vieta,en,m,lv,'+'.join(z)]))
        else:o[('L1a-' if not z else 'L1b-')+t].append('\t'.join([vieta,en,m,lv,'+'.join(z) or '-',expl(m,240 if len(cw(m))==1 else 130)[:(430 if not z else 330)],'PONS: '+pons(en)[:(130 if not z else 80)]]))
    for b,Q in sorted(SL.items(),key=lambda x:(x[0][:2]=='us',x[0])):
        for i,s in enumerate(Q,1):
            if s[:2]=='@ ':
                en,_,h=s[2:].partition(' | ');en=en.strip();cnt=0
                q=SR[b].get((en,'@',0),'').split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ')
                for j,m in enumerate(h.split(' • ')):add('virsraksti',f'{b}:{i}',en,m,lv[j] if j<len(lv) else str(lv))
            elif s[:2]=='C ':
                cnt+=1;e=SR[b].get((en,'C',cnt),'')[2:].split(' = ');add('nozimes',f'{b}:{i}',e[0],s[2:].split(' = ')[0],e[1] if len(e)>1 else '')
    for f,i,t,en,m,lv in nbtok.lessons():
        if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and m[:1]==m[:1].lower() and '…' not in m:add('nodarbibas',f'nod:{i}',en,m,lv)
    for k,v in sorted(o.items()):open(D+k+'.txt','w').write('\n'.join(v)+'\n');print(k,len(v))
    TXT={f'{x[0]}:{x[1]}':x[4] for x in list(nbtok.cards())+list(nbtok.lessons())}
    r=[]
    for key_,(k,dz_,f,src_) in sorted(LEM.items()):
        l=key_.split('|')[0]
        if k=='Np' or len(l)<2:continue
        n=sum(map(len,f.values()));why=[];q=max([FQ.get(w.lower(),0) for w in f]+[FQ.get(l.lower(),0)])
        if src_.startswith('salikt'):why.append('nav Ordbank ('+src_+')'+(' | ir DA vārdnīcā' if dansk(l) else '')+(' | ir Nynorskordboka' if nyn(l) else '')+(' | šķirklis Bokmålsordboka' if artl(l) else ''))
        d1=dn(l,400)
        m_=re.search(r'\b(foreldet|gammeldags|eldre|muntlig|sjelden|dialekt|nedsettende|vulgær|spøkefull|poetisk|litterær|slang|arkaisk|barnespråk|i dagligspråk|historisk)\w*',d1[:160])
        if m_:why.append('Bokmålsordboka: '+m_[0])
        t=KG(l)
        if t and all(set(x[2].split(','))-{'','literary','formal'} for x in t):why.append('Vikiv.: '+t[0][2])
        if why:
            v=next(iter(f.values()))[0];w=next(iter(f));q_=TXT[v].replace('_','').replace('*','');p=q_.find(w);r.append('\t'.join([l,'; '.join(why),f'×{n}',f'subt. {q}','virsraksts' if key_ in HEADS else '',sk(l,150),v,q_[max(0,p-60):p+50]]))
    for w,v in sorted(json.load(open(D+'UNK.json')).items()):
        x=TXT[v[0]].replace('_','').replace('*','');p=x.find(w)
        if w.lower() not in ENW:r.append('\t'.join([w,'NAV Ordbank'+(' | ir DA vārdnīcā' if dansk(w) else '')+(' | ir Nynorskordboka' if nyn(w) else '')+(' | FORMA Bokmålsordboka' if FORM.get(w.lower()) else ''),f'×{len(v)}',f'subt. {FQ.get(w.lower(),0)}','',sk(w.lower(),150),v[0],x[max(0,p-60):p+50]]))
    open(D+'L6-stils-reti.txt','w').write('\n'.join(r)+'\n');print('L6',len(r))
