import re,lttok,lt_ord as O
c={}
def L(w):
    if w not in c:c[w]=O.look(w)
    return c[w]
def cs(w):
    a=L(w)
    if not a or any(z[1]=='darb. v.' or not z[4] for z in a):return None
    return {z[4] for z in a}
n=0
print('== A: reiškia … – _vardininkas_')
for x in list(lttok.cards())+list(lttok.lessons()):
    if x[2] not in 'XTIL':continue
    for s in re.split(r'(?<=[.!?])\s',x[4]):
        m=re.search(r'(reiški\w*|reikšti|reiškė)\b',s)
        if not m:continue
        t=s[m.end():]
        for q in re.finditer(r'(?:^|[^*])( – |, o [^_*–]* – |arba |ir )_([^_]+)_',t):
            pre=t[:q.start()+1]
            if re.search(r'\*\s*$',pre) or re.search(r'\b(yra|tai|vadinam\w*|sako\w*)\b[^–]*$',pre+q[1]):continue
            for w in re.findall(r'[^\W\d_]+',q[2]):
                k=cs(w)
                if k and 'G' not in k and 'V' in k:print(f'{x[0]}:{x[1]} [{q[2]}] {s[:240]}');break
print('== B: yra/tai … galininkas')
for x in list(lttok.cards())+list(lttok.lessons()):
    for s in re.split(r'(?<=[.!?;:])\s',x[4]):
        for m in re.finditer(r'\b(yra|buvo|bus|tai|lieka|liktų|tampa|būtų|taps)\b ((?:[^\W\d]+ ?){1,9})',s.replace('_','')):
            ws=m[2].split()
            hit=[w for w in ws if cs(w)=={'G'}]
            tr=[w for w in ws if any(z[1]=='darb. v.' or 'veik' in z[1] or 'pusd' in z[1] for z in L(w)) or w.endswith(('ti','tis','ant','int','damas','dama')) or w.lower() in('į','per','apie','pro','už','pas','prieš','po','kad','ką','kurį','kurią','kuris','kuri')]
            if hit and not tr:print(f'{x[0]}:{x[1]} [{" ".join(hit)}] {s[:200]}')
