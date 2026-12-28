import glob,os,collections,shutil
K='kt/da/';seen={}
for out,ds in(('vard1f',('claude1','vard1')),('vard2f',('claude2','claude3','claude4'))):
    shutil.rmtree(K+out,ignore_errors=True);os.makedirs(K+out);by=collections.defaultdict(list)
    for d in ds:
        for p in sorted(glob.glob(K+d+'/*.tsv')):
            f=os.path.basename(p)[:-4]
            for s in open(p):
                x=s.rstrip('\n').split('\t');assert len(x)==5,(f,x)
                if (f,x[2]) in seen:
                    print('DUBULTI',f,x[2][:70],'vienādi' if seen[f,x[2]]==x[3] else '!!! '+x[3]+' / '+seen[f,x[2]]);continue
                seen[f,x[2]]=x[3];by[f].append('\t'.join(x))
    for f,v in by.items():open(f'{K}{out}/{f}.tsv','w').write('\n'.join(v)+'\n')
    print(out,sum(map(len,by.values())))
