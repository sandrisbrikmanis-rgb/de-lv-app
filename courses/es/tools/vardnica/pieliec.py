"""pieliec.py <fails> <atzīme> <l>…: 5 lauku ieteikumi -> d2/lemumi.tsv kā '+nr' (vienreiz)"""
import sys,os
fn,mk=sys.argv[1:3];E='/home/claude/w/esv/'
SK={('en','49280'):'Sunset • Decline • Collapse',('mk','44089'):'парафразира • повторно пишува'}
for l in sys.argv[3:]:
    d=E+l+'/d2/';p=d+fn;m=d+'.'+mk
    if not os.path.exists(p) or os.path.exists(m):continue
    o=[]
    for s in open(p).read().split('\n'):
        q=s.split('\t')
        if len(q)>=4:o.append(f'+{q[0]}\t{q[2]}\t{SK.get((l,q[0]),q[3])}\t{mk}: {q[4] if len(q)>4 else ""}')
    L=d+'lemumi.tsv';c=open(L).read().rstrip('\n') if os.path.exists(L) else ''
    open(L,'w').write((c+'\n' if c else '')+'\n'.join(o)+'\n');open(m,'w').close();print(l,len(o),end=' ')
