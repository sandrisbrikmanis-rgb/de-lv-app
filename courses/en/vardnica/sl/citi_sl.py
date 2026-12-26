import re,glob,os
RX=re.compile(r"(zavreva\w*|jezdkinj\w*|poluž\w*|\bšilt\w*|pastoric\w*|motvoz\w*|\bdavi\b|škrlat\w*|\bmaniere?\b|\bmanier\b|ura \(na steni\)|udarjal\w*)",re.I)
for d in('sv-wt','pv-wt'):
    R='/home/claude/'+d+'/';n=0
    P=set()
    for g in('data/sl/**','courses/es/lang/sl/**','courses/es/cards/nozimes/tulk/sl/**','courses/es/variants/mx/**/sl*','courses/es/variants/mx/**/sl/**','courses/es/lessons/**/sl*','courses/es/lessons/sl/**','courses/es/lessons/**/sl/**','courses/es/cards/sl/**','courses/es/cards/**/sl/**'):P|=set(glob.glob(R+g,recursive=True))
    for p in sorted(P):
        if os.path.isdir(p):continue
        for i,s in enumerate(open(p,errors='replace'),1):
            t=s.replace('_','').replace('*','')
            for m in RX.finditer(t):print(p[len(R):]+f':{i} [{m[1]}]',t.strip()[max(0,m.start()-110):m.end()+90].replace('\t',' | '));n+=1
    print('==',d,n,'faili',len(P))
