import json,glob
def lab(L):
    ok=0
    for f,a,b in L:
        p=glob.glob(f'/home/claude/w/lapas/{f}-*.json')[0]; s=open(p).read(); d=json.dumps(json.loads(s),ensure_ascii=False)
        a2=json.dumps(a,ensure_ascii=False)[1:-1]; b2=json.dumps(b,ensure_ascii=False)[1:-1]
        c=d.count(a2)
        if c!=1: print('!!',f,c,a[:80])
        if c>=1: json.dump(json.loads(d.replace(a2,b2)),open(p,'w'),ensure_ascii=False,indent=1); ok+=1
    print('ievests',ok,'no',len(L))
def vards(f,es,lv):
    p=glob.glob(f'/home/claude/w/lapas/{f}-*.json')[0]; d=json.load(open(p))
    v=[s for s in d['sections'] if s['title']=='Vārdiņi'][0]
    r=[b for b in v['b'] if b['t']=='list'][-1]['rows']
    if es not in [x[0].strip('*') for x in r]: r.append([es,lv]); json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
