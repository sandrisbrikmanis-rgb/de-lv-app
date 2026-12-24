import re,glob
S=[('k-01',"Mayo İngilizcede *swimsuit* kelimesidir: Orada","Mayo için İngilizcede *swimsuit* denir: Orada"),
('k-01',"Kitaptaki sayfa ise *page* kelimesidir.","Kitaptaki sayfa için ise *page* denir."),
('k-01',"Uçak yolculuğunun kendisi *fly* değil, *flight* kelimesidir","Uçak yolculuğunun kendisine *fly* değil, *flight* denir"),
('k-01',"Çocuk *child* ya da konuşma dilinde *kid* kelimesidir","Çocuk için *child* ya da konuşma dilinde *kid* denir"),
('k-01',"İlacın acı tadı *hot* değil, *bitter* kelimesidir","İlacın acı tadı için *hot* değil, *bitter* denir"),
('k-01',"yetişen tarla *country* değil, *field* kelimesidir","yetişen tarla için *country* değil, *field* denir"),
('k-01',"„Ülke” günlük dilde *land* değil, *country* kelimesidir","„Ülke” için günlük dilde *land* değil, *country* denir"),
('k-01',"Dünya gezegeni *Earth*, saksıdaki toprak ise *soil* ya da *earth* kelimesidir","Dünya gezegeni için *Earth*, saksıdaki toprak için ise *soil* ya da *earth* denir"),
('k-02',"Uyumak *sleep* fiilidir","Uyumak için *sleep* denir"),
('k-02',"Kural *ruler* değil, *rule* kelimesidir","Kural için *ruler* değil, *rule* denir"),
('k-02',"Kutudaki _boya_ *paint*, renk ise *colour* kelimesidir","Kutudaki _boya_ için *paint*, renk için ise *colour* denir"),
('us-k-02',"Kutudaki _boya_ *paint*, renk ise *color* kelimesidir","Kutudaki _boya_ için *paint*, renk için ise *color* denir"),
('k-02',"ayakkabı „numarası” İngilizcede *number* değil, *size* kelimesidir","ayakkabı „numarası” için İngilizcede *number* değil, *size* denir"),
('k-02',"_posta_ ABD’de *post* değil, *mail* kelimesidir","_posta_ için ABD’de *post* değil, *mail* denir"),
('k-02',"_Anahtar_ *key*, anahtarın sokulduğu kilit ise *lock* kelimesidir","_Anahtar_ için *key*, anahtarın sokulduğu kilit için ise *lock* denir"),
('k-02',"tabaksız büyük olanı *mug* kelimesidir","tabaksız büyük olanına *mug* denir"),
('k-02',"Çorba için derin kap genellikle *plate* değil, *bowl* kelimesidir","Çorba içilen derin kaba genellikle *plate* değil, *bowl* denir"),
('k-02',"kullanılan _masa_ *table* değil, *desk* kelimesidir","kullanılan _masa_ için *table* değil, *desk* denir"),
('k-02',"Sarhoş *drunk* kelimesidir","Sarhoş için *drunk* denir"),
('k-02',"Asfalt yol *road* kelimesidir","Asfalt yola *road* denir"),
('k-03',"Amerikan İngilizcesinde _daire_ *apartment* kelimesidir","Amerikan İngilizcesinde _daire_ için *apartment* denir"),
('k-03',"İçeri girilen kapı *admission* değil, *entrance* kelimesidir","İçeri girilen kapıya *admission* değil, *entrance* denir"),
('k-03',"Ayakkabı bağcıkları *strings* değil, *shoelaces* ya da *laces* kelimesidir","Ayakkabı bağcıklarına *strings* değil, *shoelaces* ya da *laces* denir"),
('k-03',"tamir edildiği yer *service* değil, *garage* kelimesidir","tamir edildiği yere *service* değil, *garage* denir"),
('k-03',"_kabuğu_ *bark* değil, *peel* ya da *skin* kelimesidir","_kabuğu_ için *bark* değil, *peel* ya da *skin* denir"),
('k-03',"Kumaş perdeler *blinds* değil, *curtains* kelimesidir","Kumaş perdelere *blinds* değil, *curtains* denir"),
('k-03',"ayağının altındaki yer *floor* değil, *ground* kelimesidir","ayağının altındaki yere *floor* değil, *ground* denir"),
('k-09',"_hassas_ ise *sensitive* kelimesidir","_hassas_ için ise *sensitive* denir"),
('k-09',"_İstikrar_ İngilizcede *stability* kelimesidir","_İstikrar_ için İngilizcede *stability* denir"),
('k-21',"Üniversitedeki ders *economy* değil, *economics* kelimesidir","Üniversitedeki derse *economy* değil, *economics* denir"),
('paraugs',"„zıplamak” genellikle *jump* fiilidir","„zıplamak” için genellikle *jump* denir"),
('paraugs',"parktaki oturma yeri, İngilizcede *bank* değil, *bench* kelimesidir","parktaki oturma yeri için İngilizcede *bank* değil, *bench* denir")]
T={f:open(f).read() for f in glob.glob('*.txt')}
for f,a,b in S:
    k=f+'.txt'
    if T[k].count(a)!=1: print('NAV',f,a); continue
    T[k]=T[k].replace(a,b)
adv=r"(?:aslında|genellikle|çoğu zaman|yalnızca|hem|daha çok|kısaca|daha doğru|genel olarak|İngilizcede|Britanya'da|ABD'de|(?:İngiliz|Amerikan) İngilizcesinde|resmî metinlerde|günlük dilde)"
out=[]
star=r"\*[^*]+\*"; 
chain=rf"(?:„[^”*]+” değil, )?(?:{star}|a |b )(?:[^.;:*]*?{star})*"
for k,t in T.items():
    L=t.split('\n')
    for i,l in enumerate(L):
        if l[:2] not in('X ','T ','I '): continue
        n=l
        def f(m):
            s=m.group(0)
            np=m.group('np')
            if re.match(r'(Temel anlam|Bu |Burada|Kısaltma|İngilizcede$)',np): return s
            return s
        # teikumi
        parts=re.split(r'(?<=[.!?:;]) (?=[A-ZÇĞİÖŞÜ„_*])',l[2:])
        for j,p in enumerate(parts):
            m=re.match(rf"^(?P<np>[^*]*?[^*,: ])(?P<ise> ise)?(?P<adv>(?: {adv})*) (?P<r>(?:„[^”*]+” değil, )?\*.*\*) demektir(?P<e>.*)$",p)
            if not m or ' için' in m['np'] : continue
            r=m['r']
            r=re.sub(rf", ([^*,]*?[^*, ]) ise((?: {adv})*) (?=\*)",r", \1 için ise\2 ",r)
            if re.search(r'\*[^*]*\* [^*]*(ise|demek)',r) and 'için ise' not in r: print('SKIP',p);continue
            parts[j]=f"{m['np']} için{m['ise'] or ''}{m['adv']} {r} denir{m['e']}"
        n=l[:2]+' '.join(parts)
        n=n.replace('sayılamaz bir isim','sayılamayan bir isim')
        if n!=l: out.append(f'{k[:-4]}|{n}'); L[i]=n
    T[k]='\n'.join(L)
for k,t in T.items(): open(k,'w').write(t)
print(len(out)); print('\n'.join(x[:210] for x in out))
