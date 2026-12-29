import sys; sys.path.insert(0,'/home/claude/w/net'); from lapas import *
dic=D('en'); o=[]; n=a=0; good=[]
for i,r in DE.items():
    other=set()
    for e in r[3].split(' • '):
        b=bare(e).lower(); other|={re.sub(r'^(to|a|an|the) ','',b),re.sub(r'^(to be|be) ','',b)}
    other.discard('')
    left=[]
    for v in r[4].split(' • '):
        n+=1
        if ok(dic,'de',v,other): a+=1; good.append([i,v])
        else: left.append(v)
    if left: o.append(f"{i}|{r[3]}|{NZ.get(i,'')}|{r[4]}|{' • '.join(left)}|{r[2]}|")
json.dump(good,open(W+'net/de-apst.json','w'),ensure_ascii=False)
os.makedirs(W+'net/de',exist_ok=True); open(W+'net/de/lapa.txt','w',encoding='utf8').write('id|angļu|nozīme|glosa|PĀRBAUDĀMS|vācu kursa vārds|\n'+'\n'.join(o)+'\n'); print('varianti',n,'apstiprina PONS',a,'rindas paliek',len(o))
import random; random.seed(1); print('\n'.join(random.sample(o,25)))
