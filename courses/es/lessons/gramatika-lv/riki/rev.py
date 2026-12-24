"""python3 rev.py show <l> | rev.py apply <l> [noraidītie nr,nr]  — pārbaudītāja atradumi /home/claude/w/gt/<l>-rev.txt"""
import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import tulk
c,l=sys.argv[1:3]; K=list(tulk.units()); T=tulk.load(l); R=[]
for x in open(f'{tulk.W}/{l}-rev{os.environ.get("REV","")}.txt'):
    p=[y.strip() for y in x.rstrip('\n').split('|')]
    if len(p)==4 and p[0].isdigit(): R.append((int(p[0]),*p[1:]))
    elif x.strip(): print('?? ',x[:150])
if c=='show':
    for i,n,w,d in R: print(f'{i} {d} LV {K[i-1][0]}'+(f' [{K[i-1][1]}]' if K[i-1][1] else '')+f'\n   - {T[i]}\n   + {n}\n   = {w}')
else:
    no=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 and sys.argv[3] else set(); D=tulk.SRC+f'/../gramatika/{l}'; os.makedirs(D,exist_ok=True)
    with open(D+f'/parbaude{os.environ.get("REV","")}.tsv','w') as g:
        g.write('nr\tbija\tieteikums\tiemesls\tD/S\tlēmums\n')
        for i,n,w,d in R:
            g.write('\t'.join([str(i),T[i],n,w,d,'noraidīts' if i in no else 'ievests'])+'\n')
        for i,n,w,d in R:
            if i not in no: T[i]=n
    open(f'{tulk.W}/{l}.txt','w').write('\n'.join(f'{i}|{T[i]}' for i in sorted(T))); print(l,'ievests',len([r for r in R if r[0] not in no]),'no',len(R))
