"""Saliek Meksikas kartītes valodā l.  gala <l> -> /home/claude/w/mxt/gala/<l>.txt (kartītes, kur mainās nozīmes, pilnas, lasīšanai)
 buve <l…|visas> -> variants/mx/nozimes/<l>.json (tikai mainītās kartītes pilnas + "nerada")"""
import sys,re,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mx_nozimes as X, mx_frazes as P
D=X.D; W=X.W
G=[r.split('\t') for r in open(D+'g.tsv',encoding='utf-8').read().split('\n') if r]
ESZ=json.load(open(D+'es-zime.json'))
def rd(p): return dict(x.rstrip('\n').split('\t') for x in open(p,encoding='utf-8') if x.strip())
def salikt(l):
    T=X.load(l); R={}
    def c(k):
        if k not in R:
            h,r=T[k]; lv,lr=LV[k]
            es=[x.split(' = ')[0] for x in lr['E']]; C=[x.split(' = ') for x in lr['C']]
            ev=[x.split(' = ')[1] for x in r['E']] if l=='lv' else list(r['E'])
            cc=[(x.split(' = ')[1],x.split(' = ')[2].split(' – ',1)[1]) for x in r['C']] if l=='lv' else [tuple(x.split(' = ')) for x in r['C']]
            R[k]=dict(id=k[0],lvl=lv[2].strip(),es0=k[1],es=k[1],v=(h[3] if l=='lv' else h[1]).strip(),f=lv[4].strip(),x=list(r['X']),t=list(r['T']),i=list(r['I']),e=[[a,b] for a,b in zip(es,ev)],c=[[a[0],b[0],a[2].split(' – ')[0],b[1]] for a,b in zip(C,cc)])
        return R[k]
    LV=X.load('lv')
    # spāņu izmaiņas
    for t,i,e,la,a,b,*_ in G:
        if t=='Z': continue
        q=c((i,e))
        if t=='E':
            if la=='es': q['es']=b
            elif la=='f': q['f']=b
            elif la[0]=='c': q['c'][int(la[1])][0 if la[2]=='w' else 2]=b
        elif t=='N' and la[0]=='c':
            z=b.split(' = '); q['c'][int(la[1])][0]=z[0]; q['c'][int(la[1])][2]=z[2].split(' – ')[0]
    for k,s in ESZ.items():
        i,e,la=k.split('|'); c((i,e))['e'][int(la[1])][0]=s
    S,_=P.apply(l)
    for (i,e,la),s in S.items(): c((i,e))[la[0]][int(la[1])]=s
    out={}
    if l!='lv':
        for p in '12':
            for f in (f'{W}out/{l}-{p}.txt',f'{D}tulk/{l}/{p}.txt'):
                if os.path.exists(f): out.update(rd(f)); break
    for u in X.U:
        s=u['lv'] if l=='lv' else out.get(str(u['nr']))
        if s is None: raise SystemExit(f"{l}: trūkst {u['nr']}")
        if u['veids']=='S' and '_' not in u['lv']: s=s.replace('_','')
        q=c((u['id'],u['es'])); la=u['lauks']
        if u['veids']=='V': q['v']=s
        elif u['veids']=='S': q[la[0]][int(la[1])]=s
        elif u['veids']=='E': q['e'][int(la[1])][1]=s
        elif u['veids']=='CM': q['c'][int(la[1])][1]=s
        else: q['c'][int(la[1])][3]=s
    for x in open(D+'kopeji.tsv',encoding='utf-8'):
        L0,k,la,s=x.rstrip('\n').split('\t')
        if L0!=l: continue
        q=c(tuple(k.split('|')))
        if la[0]=='c': q['c'][int(la[1])][1 if la[2]=='m' else 3]=s
        else: q[la[0]][int(la[1])]=s
    vf=f'{D}tulk/{l}/virsraksti.json'; vi=set()
    if l!='lv' and os.path.exists(vf):
        for w,s in json.load(open(vf)).items():
            m=[q for q in R.values() if w in(q['es'],q['es0'])]
            if len(m)!=1: print(l,'virsraksts neskaidrs',w,len(m)); continue
            m[0]['v']=s; vi.add((m[0]['id'],m[0]['es0']))
    lf=f'{D}tulk/{l}/gala.tsv'
    if os.path.exists(lf):
        for x in open(lf,encoding='utf-8'):
            if not x.strip(): continue
            k,la,s=x.rstrip('\n').split('\t')[:3]; q=c(tuple(k.split('|'))); n=int(la[1]) if la[1:2].isdigit() else 0
            if la=='v': q['v']=s
            elif la[0] in 'xti': q[la[0]][n]=s
            elif la[0]=='e': q['e'][n][1]=s
            else: q['c'][n][1 if la[2]=='m' else 3]=s
    for i,e,la in STRIP: c((i,e))[la[0]][int(la[1])]=c((i,e))[la[0]][int(la[1])].replace('_','')
    return R,vi
FIX={'el curso','la fiesta','cargar','la oposición','la cuota','el lugar','el pastel','la llave','la pluma','la fianza','el departamento','la pala','la pastilla','la bolsa','la sesión','el campo','el punto','la tesis','el tratamiento','la consulta','suspender'}
STRIP={('a2:1505','el platillo','t1'),('b2:802','la aleta','x2'),('a2:1379','el sello','i0'),('a1:513','malo','i0'),('b1:40','suspender','i1')}   # violets izņemtai nozīmei
def kartite(q):
    '''gala JSON kartīte ar akcentiem (kā cards/nozimes/<l>)'''
    def ac(s):
        d={};b=re.findall(r'\*([^*]+)\*',s);p=re.findall(r'_([^_]+)_',s)
        if b:d['blue']=list(dict.fromkeys(b))
        if p:d['purple']=list(dict.fromkeys(p))
        return re.sub(r'[*_]','',s),d
    A={};o=dict(id=q['id'],level=q['lvl'],es=q['es0'],type='POLY',translation=q['v'],forms=[x.strip() for x in q['f'].split(',')])
    if q['es']!=q['es0']: o['mx']=q['es']
    for a,n in (('x','explanation'),): z=[ac(s) for s in q[a]]; o[n]=[u for u,_ in z]; A[n]=[d for _,d in z]
    z=[(ac(a),ac(b)) for a,b in q['e']]; o['examples']=[{'es':a[0],'lv':b[0]} for a,b in z]; A['examples']=[{'es':a[1],'lv':b[1]} for a,b in z]
    o['comparison']=[dict(word=a,meaning=b,example=d+' – '+s) for a,b,d,s in q['c']]
    A['comparison']=[{'word':{'green':[a]},'meaning':{'purple':[y for y in re.split(r'[;,] ',re.sub(r' ?\([^)]*\)','',b)) if y]}} for a,b,d,s in q['c']]
    for a,n in (('t','tip'),('i','important')): z=[ac(s) for s in q[a]]; o[n]=[u for u,_ in z]; A[n]=[d for _,d in z]
    o['sectionAccents']=A; return o
def parb(l):
    '''gala pārbaude: struktūra pret LV, krāsas, pieturzīmes'''
    L,_=salikt('lv'); R,_=salikt(l); E=0
    def er(*a):
        nonlocal E; E+=1; print('E',l,*a)
    if set(L)!=set(R): er('kartīšu kopa atšķiras')
    for k,q in R.items():
        v=L[k]
        if len(q['v'].split(' • '))!=len(v['v'].split(' • ')): er(k,'nozīmju skaits',q['v'],'|',v['v'])
        if len({x.lower() for x in q['v'].split(' • ')})<len(q['v'].split(' • ')): er(k,'vienādas nozīmes',q['v'])
        for a in 'xti':
            if len(q[a])!=len(v[a]): er(k,'rindu skaits',a)
            for j,(s,r) in enumerate(zip(q[a],v[a])):
                if s.count('*')%2 or s.count('_')%2 or not s.strip(): er(k,a,j,'krāsu zīmes',s)
        for j,((a,b),(a2,_)) in enumerate(zip(q['e'],v['e'])):
            if a!=a2: er(k,'e',j,'spāņu teksts',a,a2)
            if '*' not in a or b.count('_')<2 or b.count('_')%2 or '*' in b: er(k,'e',j,'krāsas',a,'=',b)
        for j,(a,b) in enumerate(zip(q['c'],v['c'])):
            if (a[0],a[2])!=(b[0],b[2]): er(k,'c',j,'spāņu teksts')
            if re.search('[*_]',a[1]+a[3]) or not a[1].strip() or not a[3].strip(): er(k,'c',j,'krāsas vai tukšs',a)
    print(l,'gala pārbaude: kartītes',len(R),'KĻŪDAS',E); return E
def buve(l):
    if parb(l): return
    R,_=salikt(l); Z=[f'{r[1]}|{r[2]}' for r in G if r[0]=='Z']; os.makedirs('variants/mx/nozimes',exist_ok=True)
    json.dump({'nerada':Z,'kartites':[kartite(q) for q in R.values()]},open(f'variants/mx/nozimes/{l}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(l,'uzbūvēts',len(R),len(Z))
def gala(l):
    R,vi=salikt(l); V={(r[1],r[2]) for r in G if r[0]=='V' or (r[0]=='E' and r[3]=='es')}; o=[];n=0
    for k,q in R.items():
        if not(k in V or k in vi or k[1] in FIX): continue
        n+=1; o.append(f"\n## {k[0]}|{k[1]} → {q['es']}\nv: {q['v']}")
        for a in 'x': o+=[f'x{j}: {s}' for j,s in enumerate(q['x'])]
        o+=[f"e{j}: {a} = {b}" for j,(a,b) in enumerate(q['e'])]; o+=[f"c{j}: {a} = m: {b} = {d} – t: {s}" for j,(a,b,d,s) in enumerate(q['c'])]
        for a in 'ti': o+=[f'{a}{j}: {s}' for j,s in enumerate(q[a])]
    os.makedirs(W+'gala',exist_ok=True); open(f'{W}gala/{l}.txt','w').write('\n'.join(o)+'\n'); print(l,n,'kartītes',sum(map(len,o)))
if __name__=='__main__':
    if sys.argv[1]=='parb': [parb(l) for l in sys.argv[2:]]
    if sys.argv[1]=='buve': [buve(l) for l in sys.argv[2:]]
    if sys.argv[1]=='gala': [gala(l) for l in sys.argv[2:]]
