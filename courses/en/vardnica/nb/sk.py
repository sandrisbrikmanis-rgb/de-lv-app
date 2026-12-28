"""sk.py vieta… : avota rinda un NB rinda ar kartīti"""
import sys,nbtok,re
R=nbtok.R+'cards/tulk/'
def nodd():
    return {x[1]:x for x in nbtok.lessons()}
for a in sys.argv[1:]:
    f,n=a.split(':');n=int(n)
    if f=='nod':
        N=nodd()
        for k in range(n-2,n+3):
            if k in N:x=N[k];print('*' if k==n else ' ',k,'|',x[3],'|',x[5],'|',x[4])
    else:
        L=open(R+f'nb/{f}.txt').read().split('\n');S=open(R+f'src/{f}.txt').read().split('\n')
        i=n-1
        while L[i][:2]!='@ ':i-=1
        # src blokā tā pati rinda pēc kārtas
        hs=[k for k,s in enumerate(L) if s[:2]=='@ '];h2=[k for k,s in enumerate(S) if s[:2]=='@ '];s0=h2[hs.index(i)]
        j=i+1
        while j<len(L) and L[j][:2]!='@ ':j+=1
        print('=====',a)
        for k in range(i,j):
            if L[k].strip():
                if k==n-1 or k==i:print(('>>' if k==n-1 else '  '),L[k],'\n      ##',S[s0+k-i])
