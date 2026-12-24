import re,glob
NO=set('Rinkis priešais retkarčiais lempas tautas niekas paslaugas dvejones išvadas ankštinius dokumentus drabužius egzempliorius ginklus kerus klavišinius narkotikus santykius verslus įsimylėjėlius šansus išskyrus neramumus grafas'.split())
PH={'bandomasis laikotarpis':'bandomąjį laikotarpį','golfo lazda':'golfo lazdą','mirties bausmės įvykdymas':'mirties bausmės įvykdymą','netikras pavojus':'netikrą pavojų','sutrikęs virškinimas':'sutrikusį virškinimą','tamsiai mėlynas':'tamsiai mėlyną','labai prastas':'labai prastą','beveik visiškas':'beveik visišką','dar nematytas':'dar nematytą','vienas vienintelis':'vieną vienintelį','per brangus':'per brangų','specialiai pritaikytas':'specialiai pritaikytą','labai didelis':'labai didelį','labai blogas':'labai blogą','šis':'šį','pora':'porą','recenzija':'recenziją','atliekos':'atliekas','sankcijos':'sankcijas','antenos':'antenas','amžius':'amžių','grafas':'grafą'}
TIS=set('pilietis priežastis galiojantis negaliojantis nejudantis nuobodžiaujantis akinantis sergantis varginantis įpareigojantis šokiruojantis'.split())
def w(x):
    if x in PH: return PH[x]
    if ' ' in x or x in NO: return x
    if x.endswith('tis'): return x[:-2]+'į' if x in TIS else x
    if x.endswith('asis'): return x[:-4]+'ąjį'
    if re.search('ėse$|(ose|uose|iai)$',x): return x
    if x.endswith('ais') or x.endswith('omis'): return x
    if x.endswith('as'): return x[:-2]+'ą'
    if x.endswith(('is','ys')): return x[:-2]+'į'
    if x.endswith('us'): return x[:-2]+'ų'
    if x in('degalinė','galybė','priešingybė','tikimybė','uogienė','raketė','knyga'): return x[:-1]+('ę' if x[-1]=='ė' else 'ą')
    return x
tot=0;out=[]
for f in sorted(glob.glob('*.txt')):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if l[:2] not in('X ','T ','I '):continue
        def seg(m):
            s=m[0]
            cut=re.search(r'\byra\b|\bbet kas\b',s); a,b=(s[:cut.start()],s[cut.start():]) if cut else (s,'')
            a=re.sub(r'_([^_*]+)_',lambda k:'_'+', '.join(w(x) for x in k[1].split(', '))+'_',a)
            return a+b
        n=re.sub(r'\b(?:reiškia|reikšti)\b[^.:;!?]*',seg,l)
        if n!=l: tot+=1;out.append(f'{f[:-4]}|{n}');L[i]=n
    open(f,'w').write('\n'.join(L))
print(tot)
import random;random.seed(3)
S=[o for o in out if re.search(r'_[ąįųę]?[^_]*_(,| ir| arba) [a-zėšžų]+(as|is|us|i)\b',o)]
print(len(S)); print('\n'.join(x[:230] for x in S[:60])); print('---');print('\n'.join(x[:200] for x in random.sample(out,25)))
