"""„znači” + nominatīvs un iscrpeti/blještav/dezert vācu, spāņu, Meksikas SR tulkojumos"""
import glob,os,re,sys
from hrskan import *
def NM(w):
    f=F(w,'NA');return bool(f) and any(q[2]=='n' for q in f) and not any(q[2] in 'a' for q in f)
def files(R):
    P=set()
    for g in('data/hr/**','courses/es/lang/hr/**','courses/es/cards/nozimes/tulk/hr/**','courses/es/variants/mx/**/hr*','courses/es/variants/mx/**/hr/**','courses/es/lessons/**/hr*','courses/es/lessons/**/hr/**','courses/es/cards/hr/**'):P|={p for p in glob.glob(R+g,recursive=True) if os.path.isfile(p)}
    return sorted(p for p in P if 'parbaude' not in p)
RX=re.compile(r'\b(xxqq)\b',re.I)
for R in sys.argv[1:]:
    n=0;P=files(R)
    for p in P:
        for i,s in enumerate(open(p,errors='replace'),1):
            for m in RX.finditer(s.replace('_','').replace('*','')):print('VĀRDS',p[len(R):]+f':{i}',m[0],'|',s.strip()[:300]);n+=1
            t=re.sub(r'\*[^*]*\*','§',s)
            for m in re.finditer(r'\b(znači|znače|značiti|značilo|označava\w*)\b',t):
                seg=re.split(r'[.;:!?–—"„“”(\\]|\b(?:je|su|to|da|ali|ako|kad|koj\w+|tko|ko|što|nije|nema|ima|stoji|slijedi)\b',t[m.end():])[0]
                for w in re.findall(r'[^\W\d_]{3,}',seg):
                    if NM(w):print('ZNAČ',p[len(R):]+f':{i} [{w}]',s.strip()[:330]);n+=1;break
    print('==',R,n,'faili',len(P))
