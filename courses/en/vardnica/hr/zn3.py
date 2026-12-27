import re,glob
from znaci_es import files,NM
from hrskan import *
R='/home/claude/spanu/'
seen=set(re.findall(r'^ZNAČ (\S+) \[',open('hr/es1.txt').read(),re.M))
for p in files(R):
    if 'mx/nozimes/' in p:continue
    for i,s in enumerate(open(p,errors='replace'),1):
        if len(s)>3000:continue
        t=re.sub(r'\*[^*]*\*','§',s)
        for m in re.finditer(r'\b(znači|znače|značiti|značilo|označava\w*)\b',t):
            sen=re.split(r'[.!?](?=\s|$|")',t[m.end():])[0]
            sub=re.split(r'[—–:;,]| ili | i | a | uz ',sen)
            ok=[]
            for k,g in enumerate(sub[1:],1):
                if re.search(r'\b(je|su|to|da|ako|kad|koj\w+|tko|što|nije|nema|ima|stoji|slijedi|bi|se)\b',g):continue
                w=re.findall(r'[^\W\d_]{3,}',g)
                if w and len(w)<=4 and (any(NM(x) for x in w[-3:]) and not re.search(r"\b(el|la|los|las|un|una|de|en|es|der|die|das|ein|eine|ist|und|a|y|con|por|me|te|se)\b",g.replace(" se "," ")) and not re.search(r"^\W*[A-ZÁ]",g.strip())):ok.append(g.strip())
            q=p[len(R):]+f':{i}'
            if ok:print('*' if q in seen else ' ',q,ok,s.strip()[:260]);break
