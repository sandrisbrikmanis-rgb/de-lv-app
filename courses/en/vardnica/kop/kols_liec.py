"""kols_liec.py <l> 'iemesls': kt/<l>/kols.txt (vieta TAB pirmie vārdi aiz kola) → „+” rindas ar lielo burtu"""
import sys;from pamats import *
l,w=sys.argv[1:3];X={f'{x[0]}:{x[1]}':x[4] for x in list(cards(l))+list(lessons(l))};no=0
up=lambda c:'İ' if l=='tr' and c=='i' else c.upper()
seen=set()
for s in open(f'kt/{l}/kols.txt'):
    v,a=s.rstrip('\n').split('\t')[:2];a=a.replace('¦','').split('X')[0].strip(' .,„“')
    if (v,a) in seen:continue
    seen.add((v,a));t=X.get(v,'');r=re.compile(r': ([_«„“(]*)'+r'[_*]*\W+[_*]*'.join(re.escape(q) for q in re.findall(r"[^\W_]+(?:['’][^\W_]+)*",a)));M=list(r.finditer(t))
    if len(M)!=1:no+=1;print('# NAV',v,a,'|',t[:150],file=sys.stderr);continue
    m=M[0];i=m.start()+2+len(m[1]);c=t[i]
    if not c.islower():continue
    j=min(len(t),i+14);k=max(0,m.start()-3)
    while t.count(t[k:j])>1:k=max(0,k-3);j=min(len(t),j+5)
    o=t[k:j];n=o[:i-k]+up(c)+o[i-k+1:];print(f'+ {v} || {o} || {n} || {w}')
print('nav',no,file=sys.stderr)
