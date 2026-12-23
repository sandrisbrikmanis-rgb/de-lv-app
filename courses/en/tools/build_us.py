#!/usr/bin/env python3
"""work/dec/us-*.txt (id|us|veids|avots) → variants/us/vardi.tsv. Avots ar ~ sākumā = drošība B: avots apstiprina, ka pamatvārds ir britu, bet ASV vārdu izvēlējies Claude"""
import glob,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');G={}
for f in glob.glob(R+'/work/out/en-*.tsv'):
    for l in list(open(f,encoding='utf-8'))[1:]: x=l.split('\t');G[x[0]]=(x[2],x[7])
U={}
for f in glob.glob(R+'/work/dec/us-*.txt'):
    for l in open(f,encoding='utf-8'):
        if l.strip():
            x=l.rstrip('\n').split('|',3)
            if len(x)<4: raise SystemExit('slikta rinda '+f+': '+l)
            if x[0] in U: raise SystemExit('divreiz '+x[0])
            U[x[0]]=x
k=lambda i:(i[:2],int(i[3:]))
o=['id\ten\tus\tveids\tdrosiba\tavots']+['\t'.join([i,G[i][0],U[i][1],U[i][2],'B' if U[i][3][0]=='~' else 'A',U[i][3].lstrip('~')]) for i in sorted(U,key=k) if i in G and G[i][1] not in('DUP','R3-SKIP') and G[i][0]!=U[i][1]]
open(R+'/variants/us/vardi.tsv','w',encoding='utf-8').write('\n'.join(o)+'\n');print('US',len(o)-1)
