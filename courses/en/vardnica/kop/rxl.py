"""python3 kop/rxl.py <l> '<regex>' '<aizstājējs>' 'iemesls' [izņēmuma vietas,…]: vienveidīgs labojums → „+” rindas lemumi failam (izdruka)"""
import sys;from pamats import *
l,a,b,w=sys.argv[1:5];SK=set(sys.argv[5].split(',')) if len(sys.argv)>5 else set();r=re.compile(a)
for x in list(cards(l))+list(lessons(l)):
    v=f'{x[0]}:{x[1]}';t=x[4]
    if v in SK:continue
    M=list(r.finditer(t));sh=0
    for m in M:
        i,j=m.span();c=0
        while t.count(t[i:j])>1 and (i>0 or j<len(t)):i=max(0,i-4);j=min(len(t),j+4)
        n=r.sub(b,m[0],count=1) if m[0]==t[m.start():m.end()] else m[0]
        n=m.expand(b.replace('$','\\')) if '\\' in b else n
        print(f'+ {v} || {t[i:j]} || {t[i:m.start()]}{n}{t[m.end():j]} || {w}')
