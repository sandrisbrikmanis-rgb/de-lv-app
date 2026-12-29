"""python3 kop/citi_rx.py <l>: kt/<l>/citi-rx.tsv (regex TAB aizstājējs TAB iemesls TAB grupa [TAB faila regex]) → <l>/citi-ieteikumi.tsv (fails, rinda, bija, ir, iemesls, grupa; ⇥ = tabulators). NEIELIEK."""
import sys;from pamats import *;import citi
l=sys.argv[1];RX=[x.rstrip('\n').split('\t') for x in open(f'kt/{l}/citi-rx.tsv') if x.strip() and x[0]!='#'];O=[];C=collections.Counter();c1=lambda s:s.strip().replace('\t','⇥')
SKIP=set()
p=f'kt/{l}/citi-nelabot.txt'
if os.path.exists(p):SKIP=set(open(p).read().split('\n'))
ADD=collections.defaultdict(list)
for p in glob.glob(f'kt/{l}/2b/atzimes*.tsv'):
    for x in open(p):
        x=x.rstrip('\n').split('\t')
        if len(x)<5 or '/' not in x[0]:continue
        if 'NELABOT' in x[3]:SKIP.add(x[0])
        else:ADD[x[0]].append(x)
for f,i,s in citi.lines():
    if 'labojumi.tsv' in f or 'nozimes-darbs' in f or f'{f}:{i}' in SKIP:continue
    t=s;w=[];g=[]
    for r in RX:
        if len(r)>4 and r[4] and not re.search(r[4],f):continue
        u=re.sub(r[0],r[1],t)
        if u!=t:t=u;w.append(r[2]);g.append(r[3])
    for x in ADD.get(f'{f}:{i}',[]):
        if x[2] in t:t=t.replace(x[2],x[3],1);w.append(x[4]);g.append('2. palīgs')
        elif x[3] not in t:print('nav rindā',x[:4])
    if t!=s:O.append([f,str(i),c1(s),c1(t),' + '.join(dict.fromkeys(w)),' + '.join(dict.fromkeys(g))]);C['vācu' if f[:4]=='data' or f[:4]=='lang' else 'Meksika' if '/mx/' in f else 'spāņu']+=1
open(f'{l}/citi-ieteikumi.tsv','w').write(''.join('\t'.join(x)+'\n' for x in O));os.makedirs(R+f'vardnica/{l}',exist_ok=True);open(R+f'vardnica/{l}/citi-ieteikumi.tsv','w').write(''.join('\t'.join(x)+'\n' for x in O));print(l,len(O),dict(C))
