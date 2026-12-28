"""Claude 3. kārta: lielais burts aiz kola, ja seko pilns teikums (helsetning)"""
import kolon2 as kolon,re
S='k-02:150 k-02:560 k-03:152 k-03:253 k-05:530 k-13:117 k-16:150 k-16:525 k-17:236 us-k-13:18 us-k-16:18'.split()
ND=[2311]
W='Språkrådet („Godt språk i regelverk”): aiz kola pilnu teikumu (helsetning) sāk ar lielo burtu; tā jau ir citur kursā. Pamanīja 2. palīgs, vietas atrada Claude'
P=[];N={};seen=set();o=[]
def cap(t,p):
    m=re.match(r'[_«(*]*',t[p:]);q=p+m.end();return t[:q]+t[q].upper()+t[q+1:]
import nbtok
T={(x[0],x[1]):x[4] for x in list(nbtok.cards())+list(nbtok.lessons())}
for z in kolon.segs():
    k=f'{z[0]}:{z[1]}'
    if k in S:
        t=T[z[0],z[1]];b=cap(t,z[3]);o.append(k)
        if (z[0],z[1]) in seen:print('DUB',k)
        seen.add((z[0],z[1]));P.append((z[0],z[1],[(t[z[3]-2:],b[z[3]-2:])],W))
    elif z[0]=='nod' and z[1] in ND:
        t=N[z[1]][0] if z[1] in N else T['nod',z[1]];N[z[1]]=(cap(t,z[3]),W)
print('trūkst',set(S)-set(o),set(ND)-set(N))
R=[]
