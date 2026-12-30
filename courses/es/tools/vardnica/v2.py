"""v2.py <l> '<regex>' | --r <nr> …: kartītes, Meksika, gramatika, vārdu saraksts (esv/<l>/d2/rindas.json)"""
import sys,json,re
l,*a=sys.argv[1:];R=json.load(open(f'/home/claude/w/esv/{l}/d2/rindas.json'))
def p(r,m='  '):print(m,r[0],r[1],r[2][:40],r[3],'|',r[4],'|',r[5],'|',r[6])
if a[0]=='--r':
    for n in map(int,a[1:]):
        for r in R[max(0,n-4):n+3]:p(r,'>>' if r[0]==n else '  ')
else:
    X=[r for r in R if re.search(a[0],r[6],re.I)];print(len(X),'vietas');[p(r) for r in X[:60]]
