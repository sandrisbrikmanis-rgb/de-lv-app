import re,collections,json,sltok
A=json.load(open('sl/A.json'))
def F(w):
    r=set()
    for l,k,g,m,s in A.get(w.lower(),[]):
        if m.startswith('Sl'):continue
        if m[0]=='S':r.add(m[2:5])
        elif m[0]in'PZK':r.add(m[3:6])
        elif m[0]=='G':r.add('V'+m[3:4])
        else:r.add('x')
    r.discard('')
    return r
CN=collections.Counter();ex=collections.defaultdict(list)
for x in list(sltok.cards())+list(sltok.lessons()):
    if x[2] not in 'XTIL':continue
    for m in re.finditer(r'\b(pomeni|pomenijo|pomenita|pomenil|pomeniti|pomenila|pomenilo)\b',x[4]):
        seg=re.split(r'[.;:!?–—](?=\s|$)',x[4][m.end():])[0]
        for v in re.finditer(r'([»„]?)_([^_]+)_',seg):
            ws=re.findall(r'[^\W\d_]+',v[2])
            if not ws:continue
            f=F(ws[-1])
            if v[1]:k='»'
            elif any(q[:1]=='V' for q in f):k='glag'
            elif any(q[2:]=='t' or q[2:]=='-' for q in f):k='tož' if not any(q[2:]=='i' for q in f) else 'im=tož'
            elif any(q[2:]=='i' for q in f):k='IMEN'
            elif f<={'x'} :k='x'
            else:k='cits'
            CN[k]+=1;ex[k].append(f'{x[0]}:{x[1]} [{v[2]}] {x[4][:200]}')
print(CN)
for k in('IMEN','cits'):print('##',k);print('\n'.join(ex[k]))
print('## »');print('\n'.join(ex['»'][:15]));print('## tož');print('\n'.join(ex['tož'][:8]))
