"""dalas.py <l> …: sadala d2/rakst.tsv + noz.tsv daļās pa ~330 KB; d2/dalas.txt"""
import sys
for l in sys.argv[1:]:
    O=f'/home/claude/w/esv/{l}/d2/';X=[]
    for f in('rakst','noz'):
        for i,s in enumerate(open(O+f+'.tsv',encoding='utf8'),1):
            if i>1:X.append((f,i,len(s.encode())*(0.75 if any(ord(c)>0x370 for c in s[:200]) else 1)))
    T=sum(x[2] for x in X);n=max(1,round(T/330000));g=T/n;o=[];c=0
    for x in X:
        k=min(n-1,int(c/g));c+=x[2]
        if k==len(o):o.append({})
        a=o[k].setdefault(x[0],[x[1],x[1]]);a[1]=x[1]
    t=[f'{l} {k}: '+', '.join(f'{f}.tsv {a}–{b}' for f,(a,b) in d.items()) for k,d in enumerate(o,1)];open(O+'dalas.txt','w').write('\n'.join(t)+'\n');print('\n'.join(t))
