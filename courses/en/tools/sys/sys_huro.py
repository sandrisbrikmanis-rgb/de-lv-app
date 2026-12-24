import re,glob
B='/home/claude/de-lv-app/courses/en/cards/tulk/'
def R(f,a,b,n=1):
    t=open(B+f).read()
    print('NAV',f,a,t.count(a)) if t.count(a)!=n else open(B+f,'w').write(t.replace(a,b))
R('hu/k-13.txt','Kanyarról vagy változásról szólva _hirtelen_.','Kanyarról szólva is _éles_, változásról szólva _hirtelen_.')
R('hu/k-13.txt','T A *bend*, a *turn*, a *rise* és a *fall* szóval fordítsd úgy: _hirtelen_.','T A *bend* és a *turn* szóval a jelentése _éles_, a *rise* és a *fall* szóval _hirtelen_.')
R('hu/k-24.txt','@ administer | Igazgat •','@ administer | Igazgat, kezel •')
R('hu/k-24.txt','a jelentése _bead_ vagy _nyújt_. Máskor _igazgat_.','a jelentése _bead_ vagy _nyújt_. Máskor _igazgat_ vagy _kezel_.')
R('ro/k-22.txt','Cēsis','Cesis')
R('ro/k-02.txt','Înaintea obiectului nu','Înaintea complementului nu')
c={}
def cnt(k,n,l):
    c[k]=c.get(k,0)+n
    if n and c[k]%8==1:print(k,l[:200])
for f in glob.glob(B+'hu/*.txt'):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if l[:2] in('X ','T ','I '):
            l,n=re.subn(r'azt (jelenti|mondják|jelentik): (?=_)',r'azt \1, hogy ',l);cnt('hogy',n,l)
            if l.startswith('X A lényeg:'):
                m=re.match(r'(X A lényeg: [^.!?]*?): (?!\*)([^.!?]*[.!?].*)$',l)
                if m and '–' not in m[1] and '–' not in re.split(r'[.!?]',m[2])[0]:
                    l=m[1]+' – '+m[2];cnt('kols',1,l)
        l,n=re.subn(r'(?<![\w_])(Meg|meg|Be|be|Ki|ki|Le|le|El|el|Fel|fel|Össze|össze|Vissza|vissza|Át|át) ((?:tud|akar|lehet|kell|szeret|szabad)\w*) _(?=\w+ni_|\w+n[eai]?m_)',r'_\1_ \2 _',l);cnt('pried',n,l)
        L[i]=l
    open(f,'w').write('\n'.join(L))
for f in glob.glob(B+'ro/*.txt'):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        l,n=re.subn(r'(^[XTI] |[.!?] )Despre ([^,.:;*_]{2,70}), (?=\*)',r'\1Când e vorba despre \2, ',l);cnt('despre',n,l)
        L[i]=l
    open(f,'w').write('\n'.join(L))
print(c)
