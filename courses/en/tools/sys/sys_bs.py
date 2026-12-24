import re,glob,collections
D='/home/claude/de-lv-app/courses/en/cards/tulk/bs/';C=collections.Counter()
R=[(r'Nemoj (?:je |ga |ih )?zamijeniti',lambda m:m[0].replace('Nemoj','Ne').replace('zamijeniti','miješaj')),(r'\b([Pp])akiranj',r'\1akovanj'),(r'\b([Pp])romatra',r'\1osmatra'),(r'\b([Pp])rojekt\b',r'\1rojekat'),(r'\b([Oo])bjekt\b',r'\1bjekat'),(r'\b([Pp])onovno\b',r'\1onovo'),(r'\b([Ss])tupanj\b',r'\1tepen'),(r'\b([Ss])tupnj',r'\1tepen'),(r'\b([Kk])ratic(?=[aeiou])',lambda m:('S' if m[1]=='K' else 's')+'kraćenic'),(r'\b([Tt])očan\b',r'\1ačan'),(r'\b([Tt])očn',r'\1ačn'),(r'\b([Dd])upin',r'\1elfin'),(r'\bspremnik',r'kontejner'),(r'\bnekoć\b','nekada'),(r'\bNekoć\b','Nekada'),(r'\bistodobno','istovremeno'),(r'\bvlak(a|om|ovi|ova|ovima)?\b',lambda m:'voz'+(m[1] or '')),(r'\bprihvaća','prihvata'),(r'\bkabel\b','kabl'),(r'\bbiciklist\b','biciklista'),(r'\bobjekt(iv)',r'objekt\1')]
for p in sorted(glob.glob(D+'*.txt')):
    t=u=open(p).read()
    for a,b in R:
        u,n=re.subn(a,b,u);C[a[:16]]+=n
    if u!=t:open(p,'w').write(u)
print(C)
