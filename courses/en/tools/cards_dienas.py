import sys,re,glob
S='/home/claude/de-lv-app/courses/en/cards/tulk/'
for l in sys.argv[1:]:
    for p in sorted(glob.glob(S+'src/*.txt')):
        a=open(p).read().split('\n');q=p.replace('/src/',f'/{l}/');b=open(q).read().split('\n')
        # bloki pa vārdiem
        def bl(L):
            d={};o=[]
            for x in L:
                if x.startswith('@ '):k=x.split('|')[0];o=d.setdefault(k,[])
                if x[:2] in('E ','C '):o.append(x)
            return d
        A,B=bl(a),bl(b)
        for k in A:
            for i,x in enumerate(A[k]):
                if re.search(r'\bon\*? \*?(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days',x) and k in B and i<len(B[k]):print(l,p.split('/')[-1][:-4],k[2:],'|',B[k][i])
