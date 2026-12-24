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
    return R,vi
FIX={'la llave','la pluma','la fianza','el departamento','la pala','la pastilla','la bolsa','la sesión','el campo','el punto','la tesis','el tratamiento','la consulta','suspender'}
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
    if sys.argv[1]=='gala': [gala(l) for l in sys.argv[2:]]
