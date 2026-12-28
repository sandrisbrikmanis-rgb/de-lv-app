import glob,os
for p in glob.glob('fi/lasit1/*'):os.remove(p)
for n in ('L1a-virsraksti','L1a-nozimes','L1a-nodarbibas','L1b-virsraksti','L1b-nozimes','L1b-nodarbibas','L6-stils-reti'):
    L=open(f'fi/{n}.txt').read().rstrip('\n').split('\n');k=1;b=[];z=0
    for i,s in enumerate(L,1):
        if n[:2]=='L1':s=f'{n[1:3]}{n[4:6] if 0 else {"virsraksti":"v","nozimes":"n","nodarbibas":"d"}[n[4:]]}{i}\t'+s
        s+='\n';l=len(s.encode())
        if z+l>21500:open(f'fi/lasit1/{n}-{k:02d}.txt','w').write(''.join(b));k+=1;b=[];z=0
        b.append(s);z+=l
    open(f'fi/lasit1/{n}-{k:02d}.txt','w').write(''.join(b));print(n,k,len(L))
