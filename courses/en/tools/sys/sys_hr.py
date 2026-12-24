import re,glob,collections,sys
l=sys.argv[1] if len(sys.argv)>1 else 'hr'
D=f'/home/claude/de-lv-app/courses/en/cards/tulk/{l}/';C=collections.Counter()
N='režija rasprodaja velesila šteta konkurencija vožnja kolekcija okupacija zarada željeznica centrifuga slina podrška odjeća štednja ostavka pivovara inauguracija vizija podjela obveza obaveza svađa skupina pljuvačka železnica supersila grupa'.split()
def f(x):
    def s(p,r,n):
        nonlocal x
        y=re.sub(p,r,x)
        if y!=x:C[n]+=1;x=y
    if x[:2] in('X ','T ','I '):
        s(r'(^[XTI] |[.:] )Za ([^*.:,;–—_]{3,60}?) (\*[^*]+\*) (?=znači|je )',r'\1Kad se odnosi na \2, \3 ','Za X *w*')
        s(r'(^[XTI] |[.:] )Za ([^*.:,;–—_]{3,60}?) (?=znači|može značiti)',r'\1Kad se odnosi na \2, ','Za X')
        s(r'(^[XTI] |[.:] )Za ([^*.:,;–—_]{3,60}?) to (?=je _|može)',r'\1Kad se odnosi na \2, to ','Za X')
        s(r'(\*[^*]+\*) za ([^*.:,;–—_]{3,50}?) (?=(?:ne |više )?znači|je )',r'\1, kad se odnosi na \2, ','w za X')
        s(r'znači (i |obično |često )?_('+'|'.join(N)+')_',lambda m:f"znači {m[1] or ''}_{m[2][:-1]}u_",'akuz')
        s(r'znači _(svijetla|čvrsta|svetla)_ (budućnost|ruka)',lambda m:f"znači _{m[1][:-1]}u_ {m[2].replace('ruka','ruku')}",'akuz')
    s(r'^E _(Ne|Nemoj) (muči se)_',r'E \1 _\2_','ne')
    return x
for p in sorted(glob.glob(D+'*.txt')):
    t=open(p).read();u='\n'.join(f(x) for x in t.split('\n'))
    if l=='hr' and p.endswith('/k-22.txt'):
        a=u.index('@ passable');b=u.index('\n\n',a) if '\n\n' in u[a:] else len(u);z=u[a:b]
        z=z.replace('_pristojan_','_podnošljiv_').replace('_pristojna_','_podnošljiva_');u=u[:a]+z+u[b:]
    if u!=t:open(p,'w').write(u)
print(C)
