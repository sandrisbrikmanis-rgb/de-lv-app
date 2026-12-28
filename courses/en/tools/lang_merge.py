#!/usr/bin/env python3
"""python3 lang_merge.py <l> 1   → 1. palīgu ieteikumus ieliek labojumi.tsv/teikumi-labojumi.tsv/verbi.tsv, sameklē jaunos vārdus bibliotēkā, uztaisa lapas 2. palīgam (ar tīšām kļūdām kopijā)
python3 lang_merge.py <l> 2   → parāda 2. palīga atzīmes Claude vērtēšanai (tīšās izņem un saskaita)
python3 lang_merge.py <l> 3   → ieliek 2. palīga atzīmes, izņemot $W/<l>/noraidit.txt (id), un $W/<l>/claude.txt (id|glosa|kods|iemesls; t:idx|teikums|iemesls; v:rindas nr|kolonna|vērtība)"""
import sys,os,csv,glob,json,re,random,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang_sheet import rd,E,W
l,st=sys.argv[1],sys.argv[2]; o=f'{W}/{l}'; D=f'{E}/lang/{l}'; os.makedirs(D,exist_ok=True)
B='/mnt/user-data/uploads/X - Orbiglot/Biblioteka'; col='de_gl' if l=='de' else l
G={r['id']:r[col] for r in rd(f'{W}/glosses.tsv')}
VID={r['id'] for r in rd(f'{E}/lang/lv/vardi.tsv')}
key=lambda i:('a1 a2 b1 b2 c1 c2'.split().index(i.split(':')[0]),int(i.split(':')[1]))
clean=lambda g:re.sub(r'\s*•\s*',' • ',g.strip())
def rows(p,n):
    for f in sorted(glob.glob(p)):
        for x in open(f,encoding='utf-8'):
            q=x.rstrip('\n').split('|')
            if len(q)>=n: yield q
def wl(fix):
    open(f'{D}/labojumi.tsv','w',encoding='utf-8').write('id\tglosa\tkods\tiemesls\n'+''.join('\t'.join([i]+[x.replace('\t',' ') for x in fix[i]])+'\n' for i in sorted(fix,key=key)))
def wt(S): open(f'{D}/teikumi-labojumi.tsv','w',encoding='utf-8').write('idx\tteikums\tiemesls\n'+''.join(f'{i}\t{S[i][0]}\t{S[i][1]}\n' for i in sorted(S,key=int)))
rl=lambda:{r['id']:[r['glosa'],r['kods'],r['iemesls']] for r in rd(f'{D}/labojumi.tsv')}
rt=lambda:{r['idx']:[r['teikums'],r['iemesls']] for r in rd(f'{D}/teikumi-labojumi.tsv')}
build=lambda:subprocess.run([sys.executable,f'{E}/tools/lang_build.py',l])
if st=='1':
    fix={};q=[]
    for f in rows(f'{o}/out/f-*.txt',3):
        i=f[0].strip()
        if i not in VID: print('nav id',f[:3]); continue
        k=f[2].strip()
        if k.startswith('?') or k.startswith('EN'): q.append('|'.join(f)); continue
        g=clean(f[1])
        if g!=G[i]: fix[i]=[g,k,'|'.join(f[3:]).replace('|','/')]
    wl(fix); S={f[0]:[f[1].strip(),f[2] if len(f)>2 else ''] for f in rows(f'{o}/out/t.txt',2) if f[0].isdigit() and f[1]!='EN'}; wt(S)
    if os.path.exists(f'{o}/out/verbi.tsv'): open(f'{D}/verbi.tsv','w').write(open(f'{o}/out/verbi.tsv').read())
    open(f'{o}/saubas.txt','w').write('\n'.join(q)+'\n'); print(len(fix),'vārdi,',len(S),'teikumi, šaubas',len(q))
    build()
    # jaunie vārdi bibliotēkā
    L=l.upper(); nav=set()
    old={w.lower() for g in G.values() for w in re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*",g)}
    new={i:[w for w in re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*",re.sub(r'\([^)]*\)','',fix[i][0])) if w.lower() not in old] for i in fix}
    al=sorted({w for x in new.values() for w in x})
    if al and os.path.isdir(f'{B}/{L}'):
        open(f'{o}/jauni.txt','w').write('\n'.join(al)+'\n')
        r=subprocess.run([sys.executable,f'{B}/_riki/meklet.py',L,'--saraksts',f'{o}/jauni.txt'],capture_output=True,text=True)
        for x in r.stdout.split('\n')[1:]:
            q2=x.split('\t')
            if len(q2)>5 and q2[1]=='NAV' and q2[2]=='NAV' and not q2[5]: nav.add(q2[0])
    print('jauni vārdi',len(al),', bibliotēkā un rakstībā nav:',len(nav),' '.join(sorted(nav))[:3000])
    open(f'{o}/nav.txt','w').write('\n'.join(sorted(nav)))
    subprocess.run([sys.executable,f'{E}/tools/lang_review.py',l,o,'8'],check=True)
    random.seed(l); K={}
    for p in sorted(glob.glob(f'{o}/p-0*.txt')):
        X=open(p,encoding='utf-8').read().split('\n')[:-1]
        for j,x in enumerate(X):
            i=x.split('|')[0]
            for z in q:
                if z.split('|')[0].strip()==i: X[j]=x=x+'|ŠAUBA: '+' '.join(z.split('|')[1:]).replace(' ? ',' — ')
            m=[w for w in new.get(i,[]) if w in nav]
            if m: X[j]=X[j]+'|NAV VĀRDNĪCĀ: '+', '.join(m)
        c=[j for j,x in enumerate(X) if '*LABOTS' not in x and 'ŠAUBA' not in x and 'NOZĪME' not in x and x.split('|')[2]=='n' and j>60]
        a,b=random.sample(c,2); A,C=X[a].split('|'),X[b].split('|'); K[A[0]]=A[4]; K[C[0]]=C[4]; A[4],C[4]=C[4],A[4]; X[a],X[b]='|'.join(A),'|'.join(C)
        open(p,'w',encoding='utf-8').write('\n'.join(X)+'\n')
    json.dump(K,open(f'{W}/tisas-{l}.json','w'))
    open(f'{o}/p-teikumi.txt','w').write(''.join(f"{r['idx']}|{r['en']}|{r['teikums']}{'|*LABOTS' if r['avots']=='LAB' else ''}\n" for r in rd(f'{D}/teikumi.tsv')))
elif st=='2':
    K=json.load(open(f'{W}/tisas-{l}.json')); V={r['id']:r for r in rd(f'{D}/vardi.tsv')}; LV={r['id']:r['glosa'] for r in rd(f'{E}/lang/lv/vardi.tsv')}; hit=set()
    for f in rows(f'{o}/rev/r-0*.txt',3):
        if f[0] in K: hit.add(f[0]); continue
        if f[0] in V: print(f"{f[0]} {V[f[0]]['en']} [{LV[f[0]]}] {V[f[0]]['glosa']} → {f[1]} |{f[2]}| {' '.join(f[3:])[:70]}")
    print(f'TĪŠĀS atrastas {len(hit)} no {len(K)}'); T={r['idx']:r for r in rd(f'{D}/teikumi.tsv')}
    for f in rows(f'{o}/rev/r-t.txt',3): print('T',f[0],T[f[0]]['en'],'|',T[f[0]]['teikums'],'→',f[1],'|',f[2],'|',' '.join(f[3:])[:90])
    for f in rows(f'{o}/rev/r-v.txt',4): print('V','|'.join(f)[:200])
    pass
elif st=='3':
    K=json.load(open(f'{W}/tisas-{l}.json')); rj=set(open(f'{o}/noraidit.txt').read().split()) if os.path.exists(f'{o}/noraidit.txt') else set()
    fix,S=rl(),rt(); V=[x.rstrip('\n').split('\t') for x in open(f'{D}/verbi.tsv',encoding='utf-8')]; n=0
    for f in rows(f'{o}/rev/r-0*.txt',3):
        i=f[0]
        if i in K or i in rj or i not in VID or f[1].startswith('NOZĪME') or not f[1].strip(): continue
        g=clean(f[1]); n+=1
        if g==G[i]: fix.pop(i,None)
        else: fix[i]=[g,'2'+f[2].strip(),' '.join(f[3:])]
    for f in rows(f'{o}/rev/r-t.txt',3):
        if 't:'+f[0] not in rj and f[0].isdigit() and f[1].strip(): S[f[0]]=[f[1].strip(),' '.join(f[3:])]; n+=1
    for f in rows(f'{o}/rev/r-v.txt',4):
        if 'v:'+f[0] in rj or f[1].strip() not in V[0]: continue
        R=[r for r in V if r[0]==f[0]]
        if len(R)!=1: print('verbs ar vienādu id, ar roku:',f); continue
        R[0][V[0].index(f[1].strip())]=f[2].strip(); n+=1
    p=f'{o}/claude.txt'
    for f in rows(p,3) if os.path.exists(p) else []:
        if f[0].startswith('t:'): S[f[0][2:]]=[f[1],f[2]]
        elif f[0].startswith('v:'): V[int(f[0][2:])][V[0].index(f[1])]=f[2]
        else: fix[f[0]]=[clean(f[1]),f[2],' '.join(f[3:])]
    fix={i:v for i,v in fix.items() if v[0]!=G[i]}
    wl(fix); wt(S); open(f'{D}/verbi.tsv','w',encoding='utf-8').write('\n'.join('\t'.join(r) for r in V)+'\n'); print('ielikti 2. palīga ieteikumi',n); build()
