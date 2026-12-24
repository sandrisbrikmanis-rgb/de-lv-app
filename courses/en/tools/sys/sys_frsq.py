import re,glob,os
B='/home/claude/de-lv-app/courses/en/cards/tulk/'
c={}
def show(k,l):
    c[k]=c.get(k,0)+1
    if c[k]%5==1:print(k,'|',l[:170])
SK=r'(?:verbe|nom|noms|adjectif|adjectifs|adverbe|pluriel|singulier|passé|participe|comparatif|contraire|superlatif|négation|abréviation|forme|forme correcte|gérondif|préposition|mot|sens|passif|sujet|substantif|différence|expression|bon ordre|question|réponse|orthographe|prononciation|racine|pronom|article|ordre)'
for f in glob.glob(B+'fr/*.txt'):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        o=l
        if l[:2] in('X ','T ','I '):
            def r(m):
                if re.match(r'\W*(?:[LUDS]\w*|Son|Leur)[ ’]\s?'+SK+r'\b',m[1]) : return m[0]
                v={'n’est pas':'ne se dit pas','est':'se dit','ne sont pas':'ne se disent pas','sont':'se disent'}[m[2]]
                return m[1]+' '+v+' '+m[3]
            l=re.sub(r"((?:Une?|Les?|La|Des) [^*.;:!?]{3,90}?|L’[^*.;:!?]{3,90}?) (n’est pas|ne sont pas|est|sont) ((?:a |an )?\*)",r,l)
            if l!=o:show('dit',l)
            p=l
            l=re.sub(r'\bmot( très| plus| trop)? officiel\b',r'mot\1 soutenu',l)
            l=re.sub(r'\b(plus|très|trop) officiel\b',r'\1 soutenu',l)
            l=re.sub(r'(\*[^*]+\* est) officiel\b',r'\1 soutenu',l)
            l=re.sub(r'(sens de _[^_]+_ est) officiel\b',r'\1 soutenu',l)
            l=re.sub(r'\blangue officielle\b','langue formelle',l).replace('un style officiel','un style formel')
            l=l.replace('mot médical et officiel','mot médical et soutenu')
            if l!=p:show('off',l)
        L[i]=l
    open(f,'w').write('\n'.join(L))
def rows(p): return [x for x in open(p).read().split('\n') if re.match(r'[@XECTI] ',x)]
for f in glob.glob(B+'sq/*.txt'):
    s=B+'src/'+os.path.basename(f)
    if not os.path.exists(s):continue
    S=rows(s);L=open(f).read().split('\n');idx=[i for i,x in enumerate(L) if re.match(r'[@XECTI] ',x)]
    if len(S)!=len(idx):print('rindas',f);continue
    for x,i in zip(S,idx):
        l=o=L[i]
        if 'isbiežāk' in x: 
            l=re.sub(r'\b([Mm])ë shpesh\b',r'\1ë së shpeshti',l)
            if l!=o:show('shpesh',l)
        p=l;l=re.sub(r',? dhe edhe ',', si dhe ',l)
        if l!=p:show('dheedhe',l)
        p=l
        if l.startswith('C '):
            a,_,b=l.partition(' = ')
            a=re.sub(r'\((britanike|amerikane)\)',r'(në anglishten \1)',a);l=a+' = '+b
            if l!=p:show('brit',l)
        L[i]=l
    t='\n'.join(L)
    if f.endswith('k-08.txt'): t=t.replace('gishtash','gishti')
    open(f,'w').write(t)
print(c)
