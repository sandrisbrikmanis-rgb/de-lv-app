from fiskan import *
R_=fitok.R;SRC=R_+'cards/tulk/src/';TG=R_+'cards/tulk/fi/'
rd=lambda q:{os.path.basename(p)[:-4]:open(p).read().split('\n') for p in __import__('glob').glob(q+'*.txt')}
FL=rd(SRC);SL=rd(TG)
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
    for f,i,t,en,m,lv in fitok.lessons():
        if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and m==m.lower():add('nodarbibas',f'nod:{i}',en,m,lv)
    for k,v in sorted(o.items()):open(D+k+'.txt','w').write('\n'.join(v)+'\n');print(k,len(v))
    TXT={f'{x[0]}:{x[1]}':x[4] for x in list(fitok.cards())+list(fitok.lessons())}
    r=[]
    MARK=r'\b(ark|slg|alat|vulg|halv|vanh|van|murt|leik|harv|ylät|run|aik|par|kans|last)\.'
    for l,(k,f,d) in sorted(LEM.items()):
        if k=='Np' or len(l)<2:continue
        n=sum(map(len,f.values()));why=[];q=max([FQ.get(w.lower(),0) for w in f]+[FQ.get(l.lower(),0)]);T=KT(l) or []
        ks=kotus(l)
        if not ks and not T:why.append('nav Kotus sarakstā'+(' ('+'+'.join(d)+')' if len(d)>1 else ''))
        elif ks.startswith('salik') and not T and not KG(l) and l not in SW and not wn(l):why.append('saliktenis tikai no daļām ('+'+'.join(d)+')')
        if JK.get(l.lower()):why.append('Joukahainen: '+','.join(JK[l.lower()]))
        M=[re.search(MARK,a+' '+x[:40]) for h,N,F in T for nr,a,x,P in N if x or P]
        if M and M[0]:why.append('KTS atzīme '+M[0][0])
        t=KG(l)
        if t and all(set(x[2].split(','))-{'','literary','formal'} for x in t):why.append('Vikiv.: '+t[0][2])
        if why:
            v=next(iter(f.values()))[0];w=next(iter(f));q_=TXT[v].replace('_','').replace('*','');p=q_.find(w);r.append('\t'.join([l,'; '.join(why),f'×{n}',f'subt. {q}','virsraksts' if l in HEADS else '',sk(l,150),v,q_[max(0,p-60):p+50]]))
    open(D+'L6-stils-reti.txt','w').write('\n'.join(r)+'\n');print('L6',len(r))
