"""vai mainīts tieši apstiprinātais: git diff (bez būvētajiem) pret sarakstiem"""
import subprocess,collections,re
B='/home/claude/w/ml';ok=set()
n=lambda s:s.strip().replace('\t','⇥')
for l in 'sv ro gr tr cs uk pl nl pt it fr de'.split():
    for x in open(f'/home/claude/w/{l}/citi-ieteikumi.tsv'):
        a=x.rstrip('\n').split('\t');ok.add((a[0],a[3]))
tr={(a[0],a[3]) for a in (x.rstrip('\n').split('\t') for x in open('/home/claude/w/tr/ck/ielikti.tsv'))}
d=subprocess.run(['git','-C',B,'diff','-U0'],capture_output=True,text=True).stdout.split('\n');f='';O=[]
for x in d:
    if x.startswith('+++ '):f=x[6:]
    elif x.startswith('+'):
        if re.search(r'cards/nozimes/[a-z]{2}/|mx/nozimes/|/lessons/[a-z]{2}/',f):continue
        k=(f,n(x[1:]))
        if k not in ok and k not in tr:O.append(k)
print(len(O));[print(a,'|',b[:200]) for a,b in O]
