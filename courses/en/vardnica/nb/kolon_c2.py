import re,sys;sys.path.insert(0,'.')
import citi_nb as C
from nkan import *
FV=lambda w:any(a[2] in('vb.pass','vb.imp') for a in an(w))
OLD=lambda w:any(a[2] in('vb.præs','vb.præt') for a in an(w))
def segs():
    for f,i,s in C.lines():
        if 'nozimes-darbs' in f or 'akcenti' in f or f.endswith('labojumi.tsv'):continue
        t=s
        for m in re.finditer(r'(?<=[^\s:"]): (?=([^"].+))',t):
            r=m[1];c=re.split(r'(?<=[.!?]) (?=[A-ZÆØÅ*_«¿¡])|: |"',r)[0]
            k=re.sub('^[_«(*]+','',c)
            if not k[:1].islower():continue
            w=re.findall(r"[^\W\d_]+",c)
            if len(w)<3 or not an(w[0].lower()):continue
            nor=sum(bool(an(q.lower())) for q in w)/len(w)
            j=next((j for j,q in enumerate(w) if FV(q.lower())),None)
            if j is None or nor<.75 or any(OLD(q.lower()) for q in w):continue
            yield f,i,m.start()+2,c,j
if __name__=='__main__':
    import collections
    R=list(segs());print(len(R),collections.Counter(x[0].split('/nb')[0]+('/kart' if '/k-' in x[0] else '') for x in R))
    for f,i,p,c,j in R:print(f'{f}|{i}|{p}|{j}|{c[:110]}')
