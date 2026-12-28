"""Claude 3. kārta: lielais burts aiz kola, ja seko pilns teikums (helsetning)"""
import kolon,re
S='''01:64 01:105 01:116 01:200 01:271 01:276 01:659 02:20 02:185 02:251 02:285 02:406 02:424 02:474 02:506 03:3 03:173 03:220 03:240 03:292 03:320 03:342 03:444 03:496 03:752 03:779 03:797
04:292 04:747 07:509 11:326 14:50 14:121 14:564 16:31 16:53 16:89 16:104 16:151 16:203 16:225 16:268 16:361 16:389 16:458 16:479 16:491 16:524 16:694 16:745 16:767
17:2 17:30 17:32 17:99 17:121 17:185 17:206 17:240 17:257 17:259 17:353 17:359 17:370 17:376 17:390 17:405 17:410 17:421 17:472 17:495 17:508 17:509 17:512 17:577 17:591 17:682 17:716 17:730
18:19 18:32 18:47 18:83 18:150 18:169 18:184 18:206 18:219 18:235 18:291 18:387 18:407 18:421 18:423 18:427 18:434 18:444 18:478 18:529 18:594 18:610 18:643 18:648 18:678 18:682 18:694 18:699 18:733
21:37 21:682 22:2 22:13 23:191 24:240 07:785'''.split()
S=['k-'+x for x in S]+['us-k-02:45','us-k-02:58','us-k-07:90','us-k-11:36','us-k-16:61','us-k-17:2','us-k-17:74']
ND=[282,556,826,898,1321,1345,1472,1664,1670,2195,2230,2241,2513]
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
t=T['nod',2241];N[2241]=(t.replace('norsk ø: tungen','norsk ø: Tungen'),W);assert N[2241][0]!=t
print('trūkst',set(S)-set(o),set(ND)-set(N))
R=[]
