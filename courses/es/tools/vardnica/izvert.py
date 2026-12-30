"""izvert.py <l> rada: visi palīgu ieteikumi ar pilnu rindu (tīšās kļūdas atskaitītas) → esv/<l>/saraksts.txt
izvert.py <l> liec: pēc esv/<l>/lemumi.tsv (ID<TAB>N<TAB>iemesls | ID<TAB>R<TAB>veco<TAB>jauno<TAB>iemesls; pārējie pieņemti; papildus rindas +nr<TAB>veco<TAB>jauno<TAB>iemesls) ielabo i18n/<l>.json, check, build, žurnāls parbaude/nod/<l>.tsv"""
import sys;from pam import *
l,c=sys.argv[1:3];O=D+l+'/';R={r[0]:r for r in json.load(open(O+'rindas.json'))};T=json.load(open(D+f'.t/{l}.json'));P=ES+'tools/vardnica/parbaude/nod/';os.makedirs(P,exist_ok=True)
X=[];tis={'A':set(),'B':set()};slikti=[]
for f in [O+'1/ieteikumi.tsv',O+'2/atzimes-A.tsv',O+'2/atzimes-B.tsv']+sorted(glob.glob(O+'3/*.tsv')):
    if not os.path.exists(f):print('NAV',f);continue
    av=os.path.basename(f)[:-4].replace('ieteikumi','1').replace('atzimes-','2')
    for s in open(f,encoding='utf8').read().split('\n'):
        s=s.rstrip('\r');q=s.split('\t')
        if len(q)<4 or not q[0].strip().isdigit():
            if s.strip():slikti.append((av,s[:150]))
            continue
        n=int(q[0]);v,j=[re.sub(r'^\s*\|\s*|\s*\{[^}]*$|\s*\|\s*$','',x) for x in q[2:4]];ie=q[4] if len(q)>4 else ''
        t=[k for k in T if k[0]==n and av[0]=='2']
        if t and (t[0][3] in v or v in t[0][3] or R[n][6].count(v)!=1):
            tis[t[0][1]].add(n)
            if R[n][6].count(v)!=1:continue
            if t[0][3] in v:continue
        if n not in R or R[n][6].count(v)!=1 or v==j:slikti.append((av,f'{n} skaits {R[n][6].count(v) if n in R else "-"}: {v} → {j} || {R[n][6][:150] if n in R else ""}'));continue
        X.append((n,q[1],v,j,ie,av))
def kodols(n,v,j):
    """noņem kopīgo sākumu un beigas līdz vārda robežai, ja atlikums rindā joprojām ir vienreiz"""
    a,b=v.split(' '),j.split(' ');best=(v,j)
    while len(a)>1 and len(b)>1:
        if a[0]==b[0]:a,b=a[1:],b[1:]
        elif a[-1]==b[-1]:a,b=a[:-1],b[:-1]
        else:break
        if R[n][6].count(' '.join(a))==1:best=(' '.join(a),' '.join(b))
    return best
G=collections.OrderedDict()
for x in sorted(X,key=lambda x:x[0]):
    v,j=kodols(x[0],x[2],x[3]);G.setdefault((x[0],v,j),[]).append(x)
GR=collections.OrderedDict()
for (n,v,j),g in G.items():GR.setdefault((v,j),[]).append((n,g))
I=[(i,n,v,j,g) for i,((v,j),L_) in enumerate(GR.items(),1) for n,g in L_]
if c=='rada':
    for i,((v,j),L_) in enumerate(GR.items(),1):
        av=collections.Counter(x[5]+x[1] for _,g in L_ for x in g);r=R[L_[0][0]];ie=list(dict.fromkeys(x[4] for _,g in L_ for x in g if x[4]))
        print(f'{i} [{" ".join(f"{a}×{c}" if c>1 else a for a,c in av.items())}] {",".join(str(n) for n,_ in L_[:12])}{"…"+str(len(L_)) if len(L_)>12 else ""} | {r[4][:110]} | {r[5][:150]}\n   {r[6][:210]}\n   «{v}» → «{j}» // {" // ".join(x[:170] for x in ie[:2])}')
    print('\nSLIKTI ('+str(len(slikti))+'):');[print('  ',*s) for s in slikti]
    for p in 'AB':
        K=[k for k in T if k[1]==p];print('tīšās',p,len(tis[p]),'no',len(K),'neatrastas:',[(k[0],k[2],k[3]) for k in K if k[0] not in tis[p]])
    print('grupas',len(GR),'vietas',len(I))
else:
    L={};plus=[]
    for s in open(O+'lemumi.tsv',encoding='utf8').read().split('\n'):
        q=s.split('\t')
        if not s.strip():continue
        if s[0]=='+':plus.append((int(q[0][1:]),q[1],q[2],q[3] if len(q)>3 else ''))
        else:
            for i_ in q[0].split(','):L[i_.strip()]=q[1:]
    p=f'{M.I18N}/{l}.json';d=json.load(open(p));vecais=dict(d);d.update({r[1]:r[6] for r in R.values()});z=[];C=collections.Counter();dar=set()
    def darit(n,v,j,ie,av,st):
        k=R[n][1]
        if d[k].count(v)!=1 and (j in d[k] or n in dar):
            if j not in d[k]:print('dublis?',n,v,'→',j,'|',d[k][:160])
            C['dublis']+=1;return
        if d[k].count(v)!=1:print('KONFLIKTS',n,v,'→',j,'|',d[k][:200]);C['konflikts']+=1;st='konflikts'
        else:d[k]=d[k].replace(v,j);C[st]+=1;dar.add(n)
        z.append((str(n),R[n][2],st,v,j,ie,av))
    for i,n,v,j,g in I:
        av='+'.join(x[5] for x in g);ie=g[0][4];q=L.get(f'{i}:{n}') or L.get(str(i))
        if q and q[0]=='N':C['noraidīts']+=1;z.append((str(n),R[n][2],'noraidīts',v,j,ie+' || Claude: '+(q[1] if len(q)>1 else ''),av))
        elif q and q[0]=='R':darit(n,q[1],q[2],ie+' || Claude: '+(q[3] if len(q)>3 else ''),av,'pārrakstīts')
        else:darit(n,v,j,ie,av,'pieņemts')
    for n,v,j,ie in plus:darit(n,v,j,ie,'Claude','Claude')
    if '--sauss' not in sys.argv:
        json.dump(d,open(p,'w'),ensure_ascii=False,indent=0,sort_keys=True);h=1
        with open(P+l+'.tsv','w') as f:
            f.write('nr\tvieta\tlēmums\tbija\tir\tiemesls\tkas atzīmēja\n')
            f.write('\n'.join('\t'.join(x) for x in z)+'\n')
        ok=M.check(l);M.build(l) if ok else (json.dump(vecais,open(p,'w'),ensure_ascii=False,indent=0,sort_keys=True),print('!!! check — atjaunots iepriekšējais'))
        open(O+'mainitas.txt','w').write('\n'.join(f'{n} | {R[n][2]} | {R[n][4]} | {R[n][5]}\n   BIJA: {R[n][6]}\n   IR:   {d[R[n][1]]}' for n in sorted(dar))+'\n')
        json.dump([sorted({x[0] for x in z if x[2]!='noraidīts'},key=int)],open(O+'mainitas.json','w'))
    print(l,dict(C),'dažādas rindas',len({x[0] for x in z if x[2] not in('noraidīts','konflikts')}))
