import sys,glob,os
# app2.py <mape> : ieliek ieteikumus; ziņo, ja rinda neatrodas
D='/home/claude/de-lv-app/courses/en/cards/tulk/lb/';src=sys.argv[1];skip=set(sys.argv[2:]);n=0
J=D.replace('/lb/','/parbaude/')+'lb-'+os.path.basename(src)+'/';os.makedirs(J,exist_ok=True)
for p in sorted(glob.glob(src+'/*.tsv')):
    f=os.path.basename(p)[:-4];L=open(D+f+'.txt').read().split('\n');o=[]
    for ln in open(p):
        x=ln.rstrip('\n').split('\t')
        if len(x)<4:continue
        i=[k for k,l in enumerate(L) if l==x[2]]
        if not i:print('NAV',f,x[0],x[2][:90],'=>',x[3][:90]);continue
        for k in i:L[k]=x[3]
        n+=1;o.append('\t'.join(x))
    if o:open(D+f+'.txt','w').write('\n'.join(L));open(J+f+'.tsv','w').write('\n'.join(o)+'\n')
print('ielikts',n)
