"""dalas.py <l> …: sadala d2/rakst.tsv + noz.tsv daļās pa ~330 KB; d2/dalas.txt"""
import sys,re
for l in sys.argv[1:]:
    O=f'/home/claude/w/esv/{l}/d2/';X=[]
    Z=open(O+'rakst.tsv',encoding='utf8').read().rstrip('\n').split('\n');A=[z for z in Z[1:] if z[:4]!='2-H\t'];H=[z.split('\t') for z in Z[1:] if z[:4]=='2-H\t'];H.sort(key=lambda q:q[1].lower())
    with open(O+'rakst2.tsv','w',encoding='utf8') as g_:
        g_.write(Z[0]+'\n'+'\n'.join(A)+'\n'+'2-H tikai pareizrakstības rīks (vārds nr, alfabēta secībā):\n')
        for k in range(0,len(H),10):g_.write(' · '.join(f"{q[1]} {re.split(',|…',q[2])[0]}" for q in H[k:k+10])+'\n')
    for f in('rakst2','noz'):
        for i,s in enumerate(open(O+f+'.tsv',encoding='utf8'),1):
            if i>1:X.append((f,i,len(s.encode())*(0.75 if any(ord(c)>0x370 for c in s[:200]) else 1)))
    T=sum(x[2] for x in X);n=max(1,round(T/330000));g=T/n;o=[];c=0
    for x in X:
        k=min(n-1,int(c/g));c+=x[2]
        if k==len(o):o.append({})
        a=o[k].setdefault(x[0],[x[1],x[1]]);a[1]=x[1]
    t=[f'{l} {k}: '+', '.join(f'{f}.tsv {a}–{b}' for f,(a,b) in d.items()) for k,d in enumerate(o,1)];open(O+'dalas.txt','w').write('\n'.join(t)+'\n');print('\n'.join(t))
