import json,re,sys,glob
sys.path.insert(0,'..');import bstok
G=json.load(open('kg.json'));X=json.load(open('lex.json'));K=json.load(open('kf.json'))
def lem(w):
    l=w.lower();return {l}|{k.split('|')[0] for k in X.get(l,{})}|set(K.get(l,[]))
def C(p):
    o=[];cur=None
    for s in open(p):
        if s[:2]=='@ ':cur=s[2:].split(' | ')[0].strip();o.append([cur,[]])
        elif s[:2]=='C ':o[-1][1].append(s[2:].rstrip('\n'))
    return o
seen=set();n=ok=0;out=[]
for f in sorted(glob.glob(bstok.R+'cards/tulk/bs/*.txt')):
    b=f.split('/')[-1]
    a,c=C(f),C(bstok.R+'cards/tulk/src/'+b)
    ac,cc=[x for x in a],[x for x in c]
    for (e1,l1),(e2,l2) in zip(ac,cc):
        if e1!=e2 or len(l1)!=len(l2):print('NESAKRĪT',b,e1,e2,len(l1),len(l2));continue
        for t,s in zip(l1,l2):
            en=s.split(' = ')[0].strip('* ');m=t.split(' = ')[0];n+=1
            g=' '.join(q[1].lower() for w in bstok.WR.findall(m) for l in lem(w) for q in G.get(l,[]))
            k=[x for x in re.findall('[a-z]+',re.sub(r'\(.*?\)','',en.lower())) if x not in('the','a','to','up','of','be','out','off','on','in','someone','something')] or [en.lower()]
            if any(re.search(r'\b'+x[:-1 if x[-1] in'ey' and len(x)>3 else None],g) for x in k):ok+=1;continue
            if (en,m) in seen:continue
            seen.add((en,m));out.append(f'{en}={m}')
print(n,ok,len(out));print(' | '.join(out))
