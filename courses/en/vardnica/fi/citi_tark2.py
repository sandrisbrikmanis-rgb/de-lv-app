import re
import citi_fi as C
from voi import an
n=0
for f,i,s in C.lines():
    if 'nozimes-darbs' in f or 'akcenti' in f:continue
    for m in re.finditer(r'(tarkoitta(?:a|vat|isi)|merkitse[e]|merkitsevät)\b(?!,? että)([^.;—–:]*)',s):
        c=re.split(r'\b(?:on|ovat|voi|joka|jotka|jos|kun|eikä|että|ettei|mikä|mitä)\b',m[2])[0]
        c=re.sub(r"’[^’]*’|”[^”]*”|“[^”]*”|'[^']*'|\([^)]*\)",' ',c)
        b=[]
        if any('A-infinitive' in x[2] for w in re.findall(r'[\wäö-]+',c.replace('_','')) for x in an(w)):continue
        for q in re.split(r', | tai | ja | eli | mutta |sekä | että | — | – ',c):
            W=re.findall(r'[\wäöÄÖ-]+',q.replace('_',''))
            if W and (A:=an(W[-1])) and all(x[1] in('N','A','NA') and 'nimento' in x[2].split() for x in A):b.append(W[-1])
        if b:n+=1;print(f.replace('courses/es/','ES/'),i,b,'|',s[max(0,m.start()-60):m.end()+30].strip()[:260])
print(n)
