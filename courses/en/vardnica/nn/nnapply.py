import sys,glob,os
D='/home/claude/de-lv-app/courses/en/cards/tulk/nn/';src=sys.argv[1];J=D.replace('/nn/','/parbaude/')+'nn-'+os.path.basename(src)+'/';os.makedirs(J,exist_ok=True);n=0
for p in sorted(glob.glob(src+'/*.tsv')):
    f=os.path.basename(p);L=open(D+f[:-4]+'.txt').read().split('\n');o=[]
    for s in open(p):
        x=s.rstrip('\n').split('\t')
        if len(x)<5:print('?',f,x);continue
        i=[k for k,l in enumerate(L) if l==x[2]]
        if not i or x[2][:2]!=x[3][:2]:print('NAV',f,x);continue
        for k in i:L[k]=x[3]
        n+=1;o.append('\t'.join(x))
    open(D+f[:-4]+'.txt','w').write('\n'.join(L));open(J+f,'w').write('\n'.join(o)+'\n')
print('ielikts',n)
