import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
sys.path.insert(0,'/home/claude/w');W=json.load(open(D+'W.json'));P={}
def add(e,ps,pr):
    e=re.sub(r'\([^)]*\)','',e).strip().lower();e=re.sub(r'^(to|a|an|the|be) ','',e).strip(' .!?*')
    if not e or not re.fullmatch(r"[a-z][a-z' -]*",e) or len(e.split())>3:return
    for p in ps:P[(e,p)]=min(P.get((e,p),9),pr)
A=('м','св','прид','прил')
for f in glob.glob(mktok.R+'cards/tulk/src/*.txt'):
    for s in open(f):
        if s[:2]=='@ ':add(s[2:].split(' | ')[0],A,0)
        elif s[:2]=='C ':
            for x in re.split('[;,/]',s[2:].split(' = ')[0]):add(x,A,1)
for x in mktok.lessons():
    if x[3] and len(x[3].split())<=3 and not re.search('[.?!]',x[3]):add(x[3],A[:3],1)
PM={'noun':'м','verb':'св','adj':'прид','adv':'прил'}
ls={l for w in W for l in B.get(w.lower(),K.get(w.lower(),[]))[:1]}
for l in ls:
    for g in G.get(l,[]):
        if g[0] in PM:
            for x in re.split('[;,/]',re.sub(r'\([^)]*\)','',g[1])):add(x,[PM[g[0]]],2)
L=sorted(P,key=lambda k:(P[k],k));open(D+'onto-todo.txt','w').write('\n'.join('\t'.join(k) for k in L));print(len(L),collections.Counter(P.values()))
