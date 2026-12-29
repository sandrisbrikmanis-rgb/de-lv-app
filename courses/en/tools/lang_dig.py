import sys; sys.path.insert(0,'/home/claude/w/net'); from lapas import *
for l in ['de','tr','pl','it','es','gr']:
    dic=D('en' if l=='de' else l); M=marked(l); a=b=0; rest=[]
    for i,r,new,why in M:
        if l=='de': other={x for e in r[3].split(' • ') for x in {re.sub(r'^(to|a|an|the) ','',bare(e).lower()),re.sub(r'^(to be|be) ','',bare(e).lower())}}
        else: other={x for v in DE[i][4].split(' • ') for x in forms(v)}|{r[2].lower()}
        left=[v for v in new if not ok(dic,l,v,other)]
        if left: rest.append((i,r[3],r[4],left,DE[i][4],why))
        else: a+=1
    print(l,'atzīmēti',len(M),'apstiprina vārdnīca',a,'paliek',len(rest))
    open(f'/home/claude/w/net/{l}-dig.json','w').write(json.dumps(rest,ensure_ascii=False))
    for x in rest[:12]: print('   ',x[:5])
