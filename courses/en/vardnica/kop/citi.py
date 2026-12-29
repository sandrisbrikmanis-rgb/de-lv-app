"""python3 kop/citi.py <l>: tās pašas kļūdas vācu, spāņu un Meksikas kursā (w/es = zars spanu-valoda). Katra ieliktā labojuma vecā vārdkopa → meklē; rezultāts <l>/citi-kand.tsv (ar rokām izvērtēt).
citi.py <l> '<regex>' meklē tieši"""
import sys,difflib;from pamats import *
l=sys.argv[1];E=W+'es/'
def files():
    F=glob.glob(E+f'data/{l}/*.js')+glob.glob(E+f'courses/es/cards/{l}/*.json')+glob.glob(E+f'courses/es/cards/nozimes/tulk/{l}/*.txt')+glob.glob(E+f'courses/es/lang/{l}/*')+[E+f'courses/es/lessons/i18n/{l}.json',E+f'languages/{l}/ui.js']+glob.glob(E+f'courses/es/variants/mx/**/{l}*',recursive=True)+glob.glob(E+f'courses/es/variants/mx/**/{l}/*',recursive=True)
    return sorted({f for f in F if os.path.isfile(f)})
def lines():
    for f in files():
        for i,s in enumerate(open(f,encoding='utf-8',newline='').read().split('\n'),1):
            if s.strip():yield f[len(E):],i,s
if __name__=='__main__':
    LN=[(f,i,s,re.sub('[*_]','',s)) for f,i,s in lines()]
    if len(sys.argv)>2:
        for r in sys.argv[2:]:
            n=0;c=re.compile(r)
            for f,i,s,t in LN:
                m=c.search(t)
                if m:n+=1;print(f,i,'|',t[max(0,m.start()-60):m.end()+60].strip()) if n<=40 else None
            print('##',r,n)
        sys.exit()
    CR=collections.Counter()
    TX=[clean(x[4]) for x in list(cards(l))+list(lessons(l))]
    seen={};O=[]
    for x in open(f'kt/{l}/ieliktie.tsv'):
        v,s,a,b,w=x.rstrip('\n').split('\t');A=re.findall(r'\w+|[^\w\s]',re.sub('[*_]','',a));B=re.findall(r'\w+|[^\w\s]',re.sub('[*_]','',b));q=difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes()
        ops=[o for o in q if o[0]!='equal']
        if not ops:continue
        i,j=ops[0][1],ops[-1][2];k,m=ops[0][3],ops[-1][4]
        if j-i>7:continue
        # paplašina, līdz angļu kursā vecā vārdkopa vairs nav sastopama
        def ph(i,j,X):return r'\W+'.join(re.escape(t) for t in X[i:j] if re.match(r'\w',t))
        for ex in range(0,4):
            i2,j2=max(0,i-ex),min(len(A),j+ex);r=ph(i2,j2,A)
            if not r:continue
            c=re.compile(r'(?<!\w)'+r+r'(?!\w)')
            if len(re.findall(r'\w+',r.replace(r'\W+',' ')))>=1 and not any(c.search(t) for t in TX):break
        else:continue
        if r in seen:continue
        seen[r]=1
        for f,n,s0,t in LN:
            z=c.search(t)
            if z:O.append([f,str(n),t[max(0,z.start()-70):z.end()+70].strip().replace('\t','⇥'),' '.join(A[i2:j2])+' → '+' '.join(B[max(0,k-(i-i2)):m+(j2-j)]),w[:160]])
    open(f'{l}/citi-kand.tsv','w').write('\n'.join('\t'.join(x) for x in O)+'\n');print(l,'vārdkopas',len(seen),'kandidāti',len(O))
