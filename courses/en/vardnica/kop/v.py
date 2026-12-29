#!/usr/bin/env python3
"""v.py <l> <vārdi>: rakstība (avoti), pamatformas, normas vārdnīca (ja jau nolasīta), Vikivārdnīcu skaidrojumi, biežums.
v.py <l> --en <angļu vārds>: PONS EN–DE un visi tulkojumi avotos (iekavās avotu skaits)
v.py <l> --kur '<regex>': kur kursā; v.py <l> --sk k-05:117: rinda ar kartīti un angļu/latviešu avotu"""
import sys;from pamats import *
l=sys.argv[1];a=sys.argv[2:];V=Val(l)
if a[0]=='--en':
    for w in a[1:]:
        print('=====',w);
        for (x,) in V.K.execute('select x from pons where en=? limit 5',(norm(w),)):print('  PONS EN–DE:',x[:600])
        T=V.tr(w);print('  Tulkojumi:',', '.join(f'{t} ({len(s)})' for t,s in sorted(T.items(),key=lambda x:-len(x[1]))[:40]) or 'nav (rīkā ir tikai kursa angļu vārdi)')
elif a[0]=='--kur':
    X=list(cards(l))+list(lessons(l))
    for r in a[1:]:
        c=re.compile(r,re.I);print('####',r)
        for x in X:
            t=clean(x[4])
            if c.search(t):print(f'{x[0]}:{x[1]} {x[2]} [{x[3][:22]}] {t[:230]}')
elif a[0]=='--sk':
    T=R+'cards/tulk/'
    for q in a[1:]:
        f,n=q.split(':');n=int(n)
        if f=='nod':
            N={x[1]:x for x in lessons(l)}
            for k in range(n-2,n+3):
                if k in N:x=N[k];print('*' if k==n else ' ',k,'|',x[3],'|',x[5],'|',x[4])
            continue
        L=open(T+f'{l}/{f}.txt').read().split('\n');S=open(T+f'src/{f}.txt').read().split('\n');i=n-1
        while L[i][:2]!='@ ':i-=1
        hs=[k for k,s in enumerate(L) if s[:2]=='@ '];h2=[k for k,s in enumerate(S) if s[:2]=='@ '];s0=h2[hs.index(i)];j=i+1
        while j<len(L) and L[j][:2]!='@ ':j+=1
        print('=====',q)
        for k in range(i,j):
            if L[k].strip():print(('>>' if k==n-1 else '  '),L[k]);print('      ##',S[s0+k-i])
else:
    NM=dict(H='Hunspell',F='Vikiv. locījumi',V='Vikiv. šķirklis',M='morfoloģijas vārdnīca',b='lieto subtitros')
    for w in a:
        r=V.rakst(w) or ''.join(k for k,q in(('F',"select 1 from f where f=?"),('V',"select 1 from d where w=?")) if V.K.execute(q,(V.low(w),)).fetchone())
        q=V.web(w);print('=====',w,'| rakstība:',', '.join(NM[c] for c in r) or 'NEVIENĀ bezsaistes avotā','| biežums',V.fq(w),'|',NORM.get(l,'norma')+':',('ir' if q[0] else 'NAV') if q else 'nav vēl meklēts' if l in NORM else '-')
        L=V.lem(w);print('  pamatformas:',', '.join(L[:8]))
        for x in L[:5]:
            t=V.sk(x,700)
            if t:print(f'  [{x}]',t[:1500])
        if l in('es','it','gr','pl','tr') and len(a)<6:print(subprocess.run([sys.executable,'vd/vd.py',l,L[0]],capture_output=True,text=True).stdout[:900])
