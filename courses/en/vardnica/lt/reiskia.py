import re,lttok,lt_ord as O
seen=set();n=0
B=re.compile(r"(?:reiškia|reiškė|reikšti|reiškiantis|reiškiantį|reiškiant|reikš|reikštų)\b",re.I)
for x in list(lttok.cards())+list(lttok.lessons()):
    if x[2] not in 'XTIL':continue
    t=x[4]
    for m in B.finditer(t):
        seg=t[m.end():]
        seg=re.split(r'[.;:!?–—](?=\s|$)',seg)[0]
        if re.search(r'^\s*,?\s*(kad|ne\s|ką)',seg) and 0:continue
        for ph in re.findall(r'_([^_]+)_',seg):
            ws=re.findall(r'[^\W\d_]+',ph)
            bad=[]
            for w in ws:
                a=[z for z in O.look(w) if z[4]]
                if a and all(z[4]!='G' for z in a) and any(z[4]=='V' for z in a) and not any(z[1]=='darb. v.' for z in O.look(w)):bad.append(w)
            if bad and (x[0],x[1],ph) not in seen:
                seen.add((x[0],x[1],ph));n+=1;print(f'{x[0]}:{x[1]} [{ph}] {t[:230]}')
print(n)
