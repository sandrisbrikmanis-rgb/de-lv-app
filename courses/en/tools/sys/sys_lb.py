import re,glob
B='/home/claude/de-lv-app/courses/en/cards/tulk/'
c={}
def W(p,s):open(p,'w').write(s)
CONS=r'(?=[bcfgjklmpqrsvwx])'
R=[(r'\bDen Adverb',r'D’Adverb'),(r'\bden Adverb','d’Adverb'),(r'\bbrittesche Englesch(en)?\b(?=[^.]*)',None),
 (r'\bwährend\b','wärend'),(r'\bWährend\b','Wärend'),(r'(?<![A-Za-zäëé])zréck','zeréck'),(r'\bgrousszunn\b','groussgezunn'),(r'\bBananen\b','Banannen'),
 (r'\b(on)?gülteg',lambda m:(m[1] or '')+'gëlteg'),(r'\b(On)gülteg',r'\1gëlteg'),(r'\bGülteg','Gëlteg'),
 (r'\bverwandt','verwannt'),(r'\bekeleg','eekeleg'),(r'\bNotizen\b','Notizzen'),(r'\bStir\b','Stier'),(r'\bonangenehm','onangeneem'),
 (r'\bd’Sujet','de Sujet'),(r'\bD’Sujet','De Sujet'),(r'\bRosen\b','Rousen'),
 (r'\b([Kk])ann '+CONS,r'\1a '),(r'\bstinn '+CONS,'sti '),(r'\bhunn '+CONS+r'(?!w\.e\.g)','hu '),
 (r'\b(Been|Steen|Reen|Zeen|Schäin|Schwäin) '+CONS,lambda m:m[1][:-1]+' '),(r'\ben verdächtegen','e verdächtegen')]
for f in glob.glob(B+'lb/*.txt'):
    if 'NOTEIK' in f:continue
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        ps=re.split(r'(\*[^*]+\*)',l)
        for k in range(0,len(ps),2):
            for a,b in R:
                if b is None:
                    n=re.subn(r'\b([Aa]m) brittesche (Englesch)',r'\1 britteschen \2',ps[k])
                else:n=re.subn(a,b,ps[k])
                if n[1]:
                    c[a]=c.get(a,0)+n[1]
                    if c[a]<=2 and n[0]!=ps[k]:print(a,'|',''.join(ps[:k])[-20:]+n[0][:110])
                    ps[k]=n[0]
        L[i]=''.join(ps)
    W(f,'\n'.join(L))
def S(f,prs):
    t=open(B+f).read()
    for a,b in prs:
        if t.count(a)!=1:print('NAV',f,a,t.count(a))
        t=t.replace(a,b)
    W(B+f,t)
S('lb/k-10.txt',[('oder Planze _vermeieren_','oder Planze _multiplizéieren_'),('duerch Ofleeër _vermeieren_','duerch Ofleeër _multiplizéieren_'),('am Waasser _vermeieren_','am Waasser _multiplizéieren_'),('_vermeiert_ hir','_multiplizéiert_ hir'),('ze _vermeieren_.','ze _multiplizéieren_.'),('bedeit et _vermeieren_;','bedeit et _multiplizéieren_;')])
S('lb/k-20.txt',[('D’_Foussgängersträife_ sinn *pedestrian','De _Foussgängersträifen_ ass *pedestrian'),('Mat wäisse Sträifen heeschen se am','Mat wäisse Sträifen heescht en am')])
S('fr/k-07.txt',[('C offrir, donner la possibilité = On','C offrir, proposer = On')])
S('sq/us-k-25.txt',[('C monedhë një cent = Gjeta në trotuar një monedhë një cent.','C monedhë njëcentëshe = Gjeta në trotuar një monedhë njëcentëshe.')])
for f in glob.glob(B+'fr/*.txt'):
    t=open(f).read();o=t
    t=re.sub(r'(Les formes (?:correctes|de comparaison|du premier)) se disent \*',r'\1 sont *',t).replace('forme correcte se dit *','forme correcte est *').replace('Un tout autre mot se dit *file*','Un tout autre mot est *file*').replace('Le conseil contraire se dit *','Le conseil contraire est *')
    if t!=o:W(f,t)
print(c)
