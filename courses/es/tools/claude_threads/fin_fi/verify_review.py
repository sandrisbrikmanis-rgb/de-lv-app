import json,glob,re,sys
tag=sys.argv[1]; C={}
for f in glob.glob('/home/claude/de-lv-app/courses/es/cards/fi/k-*.json'):
    for c in json.load(open(f)): C[c['id']]=(f,c)
def get(c,field):
    m=re.match(r'(\w+)(?:\[(\d+)\])?(?:\.(\w+))?',field); a,i,b=m.groups()
    v=c[a]
    if i is not None: v=v[int(i)]
    if b: v=v[b]
    return v
bad=0
for line in open(f'/home/claude/w/review_{tag}.tsv'):
    p=line.rstrip('\n').split('\t')
    if len(p)<4 or p[0] not in C: continue
    t=get(C[p[0]][1],p[1])
    if p[3] not in t or (p[2] not in p[3] and p[2] in t): print('NAV IEVIESTS',p[0],p[1],'|',p[2],'→',p[3]); bad+=1
print('neieviesti',bad)
