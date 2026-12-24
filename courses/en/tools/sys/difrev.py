import sys,glob,os,difflib,re
l=sys.argv[1];n=0
for p in sorted(glob.glob(f'/home/claude/w/kt/{l}/rev/*.tsv')):
    f=os.path.basename(p)[:-4]
    for ln in open(p):
        x=ln.rstrip('\n').split('\t')
        if len(x)<4:continue
        n+=1;a,b=re.findall(r'\S+',x[2]),re.findall(r'\S+',x[3]);o=[]
        S=difflib.SequenceMatcher(None,a,b,autojunk=False)
        ops=[q for q in S.get_opcodes() if q[0]!='equal']
        if S.ratio()<.45 or not ops:o=[x[2],'⇒',x[3]]
        else:
            i0,i1=max(0,ops[0][1]-4),min(len(a),ops[-1][2]+3);cur=i0
            for t,i,j,k,m in ops:o+=a[cur:i]+['['+' '.join(a[i:j])+'→'+' '.join(b[k:m])+']'];cur=j
            o+=a[cur:i1]
        print(f'{n} {f}|{x[0]}|{x[1]} {x[2][:1]} {" ".join(o)} :: {x[4][:45] if len(x)>4 else ""}')
