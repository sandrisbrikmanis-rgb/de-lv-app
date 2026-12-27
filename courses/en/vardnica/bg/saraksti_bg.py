from bgskan import *
R_=bgtok.R;SRC=R_+'cards/tulk/src/';TG=R_+'cards/tulk/bg/'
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
    c=cw(m);i=info(re.sub(r'\([^)]*\)','',m).strip(' .!?'),z) if len(c)>1 else ''
    L=list(dict.fromkeys(lem(w)[0] for w in c[:4]))
    return ' ;; '.join('Речко '+l+' = '+({None:'NAV','':'(ir, bez skaidrojuma)'}.get(H(l),0) or H(l,z)) for l in L)+' ¦ '+((i+' ;; ') if i else '')+(info(L[0],90) if len(L)==1 else '')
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
    for f,i,t,en,m,lv in bgtok.lessons():
        if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=→]',m) and m==m.lower():add('nodarbibas',f'nod:{i}',en,m,lv)
    for k,v in sorted(o.items()):open(D+k+'.txt','w').write('\n'.join(v)+'\n');print(k,len(v))
    # L3
    enw=set()
    for v in FL.values():
        for s in v:enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1] in 'EC' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
    from subprocess import run
    U=json.load(open(D+'UNK.json'));Z=set(open('/home/claude/de-lv-app/tools/vardu-parbaude/zinami/bg.txt').read().split()) if os.path.exists('/home/claude/de-lv-app/tools/vardu-parbaude/zinami/bg.txt') else set()
    ws=[w for w in U];bad=set(run(['hunspell','-d',D+'bg_BG','-l','-i','utf-8'],input='\n'.join(ws),capture_output=True,text=True).stdout.split('\n'))
    TXT={f'{x[0]}:{x[1]}':x[4] for x in list(bgtok.cards())+list(bgtok.lessons())}
    r=[];c=collections.Counter()
    for w,v in sorted(U.items(),key=lambda x:x[0].lower()):
        l=w.lower()
        if l in enw or w.isupper() and len(w)<5 or len(w)<3:c['angļu/īss']+=1;continue
        h='Hunspell IR' if w not in bad else 'zināms' if w in Z or l in Z else 'NAV'
        if w[0].isupper() and h!='NAV' and w not in('',):c['īpašvārds?']+=0
        c[h]+=1;s=TXT[v[0]];p=s.replace('_','').replace('*','').find(w);s=s.replace('_','').replace('*','')
        r.append('\t'.join([w,h,f'×{len(v)}',f'subtitros {FQ.get(l,0)}',info(l,120) or '-',v[0],s[max(0,p-60):p+len(w)+50]]))
    open(D+'L3-nav.txt','w').write('\n'.join(r)+'\n');print('L3',len(r),dict(c))
    HB=hunbad([l for l in LEM])
    r=[]
    for l,(k,f) in sorted(LEM.items()):
        t=[x for x in KG.get(l.lower(),[]) if x[2]];n=sum(map(len,f.values()));q=max([FQ.get(w.lower(),0) for w in f]+[FQ.get(l.lower(),0)])
        why=[]
        if t and len(t)==len(KG[l.lower()]):why.append('Viki: '+t[0][2])
        M=[strip(m) for m, in DB.execute('select meaning from w where name=?',(l,))]
        if l[0].islower() and M and all(not m for m in M) and not KG.get(l.lower()) and l in HB:why.append('Речко bez skaidrojuma, Hunspell NAV, Vikiv. NAV')
        g=[re.search(r'\+?(Разг|Остар|Диал|Жарг|Грубо|Вулг|Нар|Истор|Рус|Пренебр|Ирон|Книж|Спец|Простонар|Обл|Поет)\w*\.',m[:170]) for m in M if m]
        if g and all(g):why.append('Речко: '+g[0][0]+' → '+M[0][:150])
        if q<=2 and k in 'NAVR' and l[0].islower():why.append(f'rets (subtitros {q})')
        if DB.execute('select 1 from k where form=?',(l.lower(),)).fetchone():why.append('ir arī kļūdaino rakstību sarakstā')
        if why:v=next(iter(f.values()))[0];w=next(iter(f));s=TXT[v].replace('_','').replace('*','');p=s.find(w);r.append('\t'.join([l,'; '.join(why),f'×{n}','virsraksts' if l in HEADS else '',info(l,140) or '-',v,s[max(0,p-60):p+50]]))
    open(D+'L6-stils-reti.txt','w').write('\n'.join(r)+'\n');print('L6',len(r))
