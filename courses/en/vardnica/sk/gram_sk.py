from skan import *
O=json.load(open(D+'tag.json'));out=collections.defaultdict(list)
def rep(k,V,fr,t):
    if re.search(r'\bto\b',fr) or k=='KOMATS' and re.search(r'\b(než|je ale)$|(ku|vďaka) kt',fr):return
    out[k].append(f"{V[0]}{'×'+str(len(V)) if len(V)>1 else ''}\t{fr}\t{t[:240]}")
PC={'v':'46','vo':'46','na':'46','po':'46','o':'46','pri':'6','s':'7','so':'7','z':'2','zo':'2','k':'3','ku':'3','od':'2','odo':'2','do':'2','bez':'2','za':'472','pred':'47','predo':'47','pod':'47','nad':'47','medzi':'47','cez':'4','okrem':'2','u':'2','podľa':'2','kvôli':'3','vďaka':'3','napriek':'3','proti':'3','voči':'3','oproti':'3','počas':'2','pomocou':'2','namiesto':'2','vedľa':'2','okolo':'2','kolem':'2','blízko':'2','pre':'4','skrz':'4','mimo':'2','uprostred':'2','vnútri':'2','pozdĺž':'2','ohľadom':'2','ohľadne':'2','spod':'2','spred':'2','spoza':'2','znad':'2','spomedzi':'2','prostredníctvom':'2','miesto':'2','popri':'6','následkom':'2','vyše':'2','začiatkom':'2','koncom':'2'}
word=lambda w:re.match(r'[^\W\d_]',w)
CM=set('že aby ktorý ktorá ktoré ktorého ktorej ktorému ktorou ktorým ktorom ktorí ktorých ktorými ktorú keď ak lebo pretože keby hoci kým kde kam čo kto prečo ako či ale než'.split())-{'ako','čo','kto','kde','kam','prečo','či','kým'}
for k,(V,S) in O.items():
    for s in S:
        W=[x[0] for x in s];T=[x[2] for x in s]
        for i,w in enumerate(W):
            l=w.lower();n=W[i+1] if i+1<len(W) else ''
            if word(w) and word(n):
                # īpašības vārds + (īp.v.) + lietvārds
                if T[i][0]=='A' or T[i][:2] in('PD','PS','PL','P4','PW','PZ','Cr') or T[i][:2]=='Cr':
                    j=i+1
                    while j<len(W) and T[j][0]=='A' and word(W[j]):j+=1
                    if j<len(W) and T[j][0]=='N':
                        a=F(w,'APNG');b=F(W[j],'S')
                        if a and b and not meet(a,b):rep('SASKANA',V,' '.join(W[i:j+1]),k)
                if l in PC and T[i][0]=='R':
                    j=i+1;c=None
                    while j<len(W) and word(W[j]) and T[j][0] in 'APC':
                        f=F(W[j],'SAPG')
                        if f and not any(q[2] in PC[l] for q in f):rep('PRIEVARDS',V,' '.join(W[i:j+1]),k)
                        if T[j][0]=='P' or T[j][0]=='C':
                            j+=1;break
                        j+=1
                    if j<len(W) and T[j][0]=='N':
                        f=F(W[j],'S')
                        if f and not any(q[2] in PC[l] for q in f):rep('PRIEVARDS',V,' '.join(W[i:j+1]),k)
                        # lokāls/instrumentālis: visa frāze vienā locījumā
                if l in('s','z','k','v','so','zo','ku','vo'):
                    n0=n.lower();b2=n0[:2]
                    if l=='s' and re.match('[szšž]',n0) or l=='z' and re.match('[szšž]',n0) or l=='k' and re.match('[kg]',n0) or l=='v' and re.match('[vf]',n0):rep('PRIEVARDA-FORMA',V,w+' '+n,k)
                    if l=='so' and not re.match('[szšž]',n0) and n0 not in('mnou',) or l=='zo' and not re.match('[szšž]',n0) or l=='ku' and not re.match('[kg]',n0) and n0 not in('mne',) or l=='vo' and not re.match('[vf]',n0):rep('PRIEVARDA-FORMA',V,w+' '+n,k)
                if l in('dva','tri','štyri','dve','dvaja','traja','štyria') and T[i+1][0]=='N':
                    f=F(n,'S')
                    if f and not any(q[1]=='p' and q[2] in '14' for q in f):rep('SKAITLIS',V,w+' '+n,k)
                    if l in('dva','tri','štyri','dve') and f and not any((q[0]!='m') for q in f if q[1]=='p'):rep('SKAITLIS',V,w+' '+n,k)
                    if l=='dva' and f and not any(q[0] in 'i' for q in f):rep('SKAITLIS-DZ',V,w+' '+n,k)
                    if l=='dve' and f and not any(q[0] in 'fn' for q in f):rep('SKAITLIS-DZ',V,w+' '+n,k)
                if re.fullmatch('päť|šesť|sedem|osem|deväť|desať|.*násť|.*dsať|.*desiat|sto|tisíc|veľa|málo|niekoľko|koľko|viac|menej|toľko|dosť|priveľa|mnoho|pol|väčšina|kopa|pár',l) and T[i+1][0]=='N':
                    f=F(n,'S')
                    if f and not any(q[2]=='2' for q in f) and not (i and T[i-1][0]=='R') :rep('SKAITLIS',V,w+' '+n,k)
                if l in CM and i:
                    p=W[i-1]
                    if word(p) and p.lower() not in 'a aj i ani alebo ale najmä len iba práve hlavne napríklad zvlášť až vtedy nie teda či no predovšetkým to tak tiež už ešte dokonca zvyčajne často niekedy najčastejšie obzvlášť presne okrem namiesto na do v vo s so k o od po pri z zo za pre bez medzi pred cez nad pod u podľa ako niekde'.split():rep('KOMATS',V,p+' '+w,k)
            # nominatīva daudzskaitlis: subjekts–predikāts
        # ritmiskais likums
for x in list(sktok.cards())+list(sktok.lessons()):
    for w in WR.findall(sktok.clean(x[4])):
        if re.search(r'[áéíóúýĺŕô][^aeiouyáéíóúýäôĺŕ]+[áéíóúý]$',w.lower()) or re.search(r'(ia|ie|iu)[^aeiouyáéíóúýäôĺŕ]+[áéíóúý]$',w.lower()):
            if not an(w):rep('RITMISKAIS',[f'{x[0]}:{x[1]}'],w,x[4])
for a,b in sorted(out.items()):print(a,len(b))
open(D+'L5-saskana.txt','w').write('\n'.join(f'{a}\t{l}' for a,b in sorted(out.items()) for l in b))
