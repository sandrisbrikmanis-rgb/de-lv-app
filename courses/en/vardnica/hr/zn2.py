import re
from znaci import cls
from hrskan import *
import hrtok
for x in list(hrtok.cards())+list(hrtok.lessons()):
    if x[2] not in 'XTIL':continue
    t=re.sub(r'\*[^*]*\*','*',x[4])
    for m in re.finditer(r'\b(znači|znače|značiti|označava|označuje|predstavlja)\b',t,re.I):
        seg=re.split(r'[.;!?](?=\s|$)',t[m.end():])[0]
        a=[w for w in re.findall(r'[^\W\d_]+',re.sub('„[^”]*”','',seg)) if ('NOM' in cls([w]) and w.lower() not in('to','ti','oni','tko','netko','nitko') or not an(w))and not any(t_[0]in'VRCSQ' for _,t_,_ in an(w))]
        if a:print(f'{x[0]}:{x[1]}',a,x[4][:220])
        break
    else:
        # bez znači, „je" + akuzatīvs violetajā
        for v in re.finditer(r'\b(to je|je|su) _([^_]+)_',t):
            c=cls(re.findall(r'[^\W\d_]+',v[2]))
            if c[:1]==['AKUZ'] and x[2] in 'XTIL':print('JE+AKUZ',f'{x[0]}:{x[1]}',v[0],x[4][:200])
