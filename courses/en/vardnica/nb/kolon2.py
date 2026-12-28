import re,sys;sys.path.insert(0,'.')
import nbtok
from nkan import *
FV=lambda w:any(a[2] in('vb.pass','vb.imp') for a in an(w))
OLD=lambda w:any(a[2] in('vb.præs','vb.præt') for a in an(w))
def segs():
    for x in list(nbtok.cards())+list(nbtok.lessons()):
        if x[2]=='@':continue
        t=x[4]
        for m in re.finditer(r'(?<=[^\s:]): (?=(.+))',t):
            r=m[1];s=re.split(r'(?<=[.!?]) (?=[A-ZÆØÅ*_«])|: ',r)[0]
            c=re.sub(r'\{[^}]*\}','',s);k=re.sub('^[_«(*]+','',c)
            if c.startswith('*') or not k[:1].islower():continue
            w=re.findall(r'\w+',re.sub(r'\*[^*]*\*','§',c).replace('_',''))
            i=next((i for i,q in enumerate(w) if FV(q.lower())),None)
            if len(w)<3 or i is None or any(OLD(q.lower()) for q in w):continue
            yield x[0],x[1],x[2],m.start()+2,s,i,len(w)
if __name__=='__main__':
    old=set()
    n=0
    for z in segs():
        n+=1;print(f'{z[0]}:{z[1]}:{z[3]}',z[5],z[4][:120])
    print(n)
