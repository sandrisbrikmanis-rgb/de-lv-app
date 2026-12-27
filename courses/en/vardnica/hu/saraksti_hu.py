from huskan import *
R_=hutok.R;SRC=R_+'cards/tulk/src/';TG=R_+'cards/tulk/hu/'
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
    return max((allhits(en,x) for x in P),key=len,default=())
def expl(m,z=260):
    c=cw(m);L=list(dict.fromkeys(lem(w)[0] for w in c[:4]));f=re.sub(r'\([^)]*\)','',m).strip(' .!?').lower();o=[]
    if len(c)>1 and (H(f) or info(f)):o.append('['+f+'] '+(H(f,z) or '')+' ¦ '+info(f,z//2))
    for l in L:
        h=H(l,z);o.append('HuWN '+l+' = '+('NAV' if h is None else h or '(bez skaidrojuma)')+' ¦ '+(info(l,z//2) or 'Vikiv. NAV'))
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
    for f,i,t,en,m,lv in hutok.lessons():
        if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and m==m.lower():add('nodarbibas',f'nod:{i}',en,m,lv)
    for k,v in sorted(o.items()):open(D+k+'.txt','w').write('\n'.join(v)+'\n');print(k,len(v))
    # L3: ne kaikki, ne HuWN pamatformas
    enw=set()
    for v in FL.values():
        for q in v:enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',q))+' '+(q[2:].split(' = ')[0] if q[:1] in 'EC' else '')+(q[2:].split(' | ')[0] if q[:1]=='@' else ''))}
    U=json.load(open(D+'UNK.json'));Z=set(open('/home/claude/de-lv-app/tools/vardu-parbaude/zinami/hu.txt').read().split())
    TXT={f'{x[0]}:{x[1]}':x[4] for x in list(hutok.cards())+list(hutok.lessons())}
    allf={**{w:v for l,(k,f) in LEM.items() for w,v in f.items()},**U};bad=hunbad(list(allf))
    r=[];cc=collections.Counter()
    for w,v in sorted(allf.items(),key=lambda x:x[0].lower()):
        l=w.lower()
        if w not in U and w not in bad:continue
        if w in U and (l in enw or len(w)<3 or w!=l and w.isupper() or re.search('[A-Z]{2}',w)):cc['angļu/īss']+=1;continue
        h='Hunspell IR' if w not in bad else 'zināms' if w in Z or l in Z else 'Hunspell NAV'
        cc[h]+=1;q=TXT[v[0]].replace('_','').replace('*','');p=q.find(w)
        r.append('\t'.join([w,h,f'×{len(v)}',f'subtitros {FQ.get(l,0)}',(info(lem(w)[0],120) or '-'),v[0],q[max(0,p-60):p+len(w)+50]]))
    open(D+'L3-nav.txt','w').write('\n'.join(r)+'\n');print('L3',len(r),dict(cc))
    r=[]
    for l,(k,f) in sorted(LEM.items()):
        t=[x for x in KG(l)];n=sum(map(len,f.values()));q=max([FQ.get(w.lower(),0) for w in f]+[FQ.get(l.lower(),0)]);why=[]
        tt=[x for x in t if set(x[2].split(','))-{'','literary','formal','informal'}]
        if t and len(tt)==len(t):why.append('Viki: '+tt[0][2])
        if not head(l) and l.islower():why.append('nav ne HuWN, ne kaikki')
        if q<=2 and l.islower():why.append(f'rets (subtitros {q})')
        if not head(l) and q>50:why=[]
        if why:
            v=next(iter(f.values()))[0];w=next(iter(f));q_=TXT[v].replace('_','').replace('*','');p=q_.find(w);r.append('\t'.join([l,'; '.join(why),f'×{n}','virsraksts' if l in HEADS else '',(H(l,90) or '')+' ¦ '+info(l,90),v,q_[max(0,p-60):p+50]]))
    open(D+'L6-stils-reti.txt','w').write('\n'.join(r)+'\n');print('L6',len(r))
