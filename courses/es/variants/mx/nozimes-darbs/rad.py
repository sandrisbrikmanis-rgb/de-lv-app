import sys
from galigi import main
from liek import apply
from parb import C
M,ch,Z=apply(main())
def show(k):
    c=M.get(k) or C[k]; print('##',*k,'|',c['es'],'|',c['translation'],'|',', '.join(c['forms']),'| NERĀDA' if k in Z else '')
    for a,n in(('x','explanation'),('t','tip'),('i','important')):
        for i,x in enumerate(c[n]): print(f'{a}{i}{"" if x==C[k][n][i] else "*"}',x)
    for i,x in enumerate(c['examples']): print(f'e{i}',x['es'],'=',x['lv'])
    for i,x in enumerate(c['comparison']): print(f'c{i}',x['word'],'=',x['meaning'],'=',x['example'])
if __name__=='__main__':
    for k in C:
        if k[1] in sys.argv[1:]: show(k)
