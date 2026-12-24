import re,glob,collections
D='/home/claude/de-lv-app/courses/en/cards/tulk/sk/';C=collections.Counter()
Z=r'(?=(?:to )?(?:znamená|znamenajú|môže(?: \*[^*]+\*)? )\b)'
def f(x):
    def s(p,r,n):
        nonlocal x
        y=re.sub(p,r,x)
        if y!=x:C[n]+=1;x=y
    if x[:2] in('X ','T ','I '):
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) (\*[^*]+\*) (?=znamená)',r'\1Keď hovoríme o\2 \3, \4 ','O X *w*')
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) (?=znamená)',r'\1Keď hovoríme o\2 \3, ','O X')
        s(r'X O človeku to môže','X Keď hovoríme o človeku, môže to','O X')
        s(r'(\*[^*]+\*) o človeku znamená',r'\1, keď hovoríme o človeku, znamená','w')
        s(r'^X O(b?) ([^*.:,–—]{3,40}): (?=\*)',lambda m:m[0] if ' sa ' in m[2] else f'X Keď hovoríme o{m[1]} {m[2]}: ','O X:')
        s(r'(^[XTI] |[.] )O(b?) ([^*.,:]{3,45}?) povedz',r'\1Keď hovoríš o\2 \3, povedz','povedz')
        s(r'Po význame (?=_[^_]+_ (?:zvyčajne )?nasleduje)','Vo význame ','po')
        s(r"(používa) s (?=\*)",r'\1 so slovom ','s');s(r'hovorí s \*it\*','používa slovo *it*','s')
        s(r'nepoužíva so slovom \*a\*','nepoužíva s členom *a*','s')
        s(r'znamená _skúšobná doba_','znamená _skúšobnú dobu_','n');s(r'znamená _povaha, nálada_','znamená _povahu, náladu_','n')
        s(r'(Nepomýľ si \*[^*]+\*) a (?=\*)',r'\1 so slovom ','mýliť')
    s(r'\bna poludnie\b','napoludnie','poludnie')
    return x
H=[('je v nedeľu zadarmo','je každú nedeľu zadarmo')]
for p in sorted(glob.glob(D+'*.txt')):
    t=open(p).read();u='\n'.join(f(x) for x in t.split('\n'))
    for a,b in H:u=u.replace(a,b)
    if u!=t:open(p,'w').write(u)
print(C)
