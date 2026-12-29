"""python3 kop/lasit2.py <l> [daļas=4]: lasīšanas kopija 2. palīgiem <l>/lasit2/<daļa>/NN.txt (≤21,5 KB) ar tīšām kļūdām (tikai kopijā; saraksts .t/<l>.json, palīgiem nerāda)."""
import sys,random;from pamats import *;import saraksti as Z
l=sys.argv[1];ND=int(sys.argv[2]) if len(sys.argv)>2 else 4;SR=Z.SR;SEED=int(sys.argv[3]) if len(sys.argv)>3 else 7
from tisas import T as TT
random.seed(SEED);ec=[];xs=[];cnt=None
for b,n,k,en,t in cards(l):
    if k=='@':cnt=collections.Counter();xs.append([None,None,f'## {en} | {t}\n']);continue
    cnt[k]+=1;a=SR[b][en,k,cnt[k]]
    if k in 'EC':
        p=a[2:].split(' = ');e=p[0] if k=='E' else p[0]+' = '+p[2].split(' – ')[0];ec.append([f'{b}:{n}',t,f'{b}:{n} {k} [{en}] {e} → '])
    else:xs.append([f'{b}:{n}',t,f'{b}:{n} {k} '])
ns=[[f'nod:{i}',t,f'nod:{i} | {en} | {lv} | '] for _,i,_,en,t,lv in lessons(l)]
ALL=[('teikumi',ec),('skaidrojumi',xs),('nodarbibas',ns)]
# tīšās kļūdas: ~5 daļai
J=[]
def seed(rows,k):
    c=0;idx=list(range(len(rows)));random.shuffle(idx);rules=TT[l][:]
    for i in idx:
        if c>=k:break
        r=rows[i]
        if not r[0] or len(r[1])<15:continue
        a,b=rules[c%len(rules)];z=re.sub(a,b,r[1],count=1)
        if z!=r[1] and '*' not in z[:0]:J.append([r[0],r[1],z]);r[1]=z;c+=1
import shutil;shutil.rmtree(f'{l}/lasit2',ignore_errors=True)
F=[]
for nm,rows in ALL:
    b=[];z=0
    for r in rows:
        y=len((r[2]+(r[1] or '')).encode())+1
        if z+y>21400:F.append((nm,b));b=[];z=0
        b.append(r);z+=y
    F.append((nm,b))
sz=lambda b:sum(len((r[2]+(r[1] or '')).encode())+1 for r in b)
tot=sum(sz(b) for _,b in F);acc=0;per=[[] for _ in range(ND)]
for nm,x in F:per[min(ND-1,int(acc*ND/tot))].append((nm,x));acc+=sz(x)
D={}
for d,Q in enumerate(per,1):
    n0=len(J);seed([r for _,b in Q for r in b],4 if ND>3 else 5)
    for j in J[n0:]:D[j[0]]=d
os.makedirs('.t',exist_ok=True)
for d,Q in enumerate(per,1):
    os.makedirs(f'{l}/lasit2/{d}')
    for i,(nm,x) in enumerate(Q,1):
        tx=''.join(r[2] if r[0] is None else r[2]+r[1]+'\n' for r in x);open(f'{l}/lasit2/{d}/{i:02d}-{nm}.txt','w').write(tx)
json.dump([[D[j[0]],*j] for j in J],open(f'.t/{l}.json','w'),ensure_ascii=False,indent=0)
print(l,'KB',tot//1000,'faili',[len(q) for q in per],'tīšas',collections.Counter(D.values()))
