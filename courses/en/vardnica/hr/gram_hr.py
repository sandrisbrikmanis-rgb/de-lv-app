"""Saskaņa, prievārdi, skaitļi, nākotne, enklītikas, ijekavica, komati (classla + srLex)"""
import re,json,collections,hrtok,lemmas_hr as M
from hrskan import F,meet,an,D,ratio,lem
PC={'u':'al','na':'al','po':'al','o':'al','pri':'l','s':'ig','sa':'ig','iz':'g','od':'g','do':'g','za':'ai','pred':'ia','pod':'ia','nad':'ia','među':'ia','kroz':'a','bez':'g','zbog':'g','pored':'g','oko':'g','poslije':'g','nakon':'g','tijekom':'g','prije':'g','unatoč':'d','usprkos':'d','umjesto':'g','kod':'g','između':'g','ispod':'g','iznad':'g','ispred':'g','iza':'g','preko':'g','protiv':'g','uz':'a','niz':'a','prema':'dl','ka':'dl','k':'dl','blizu':'g','tokom':'g','osim':'g','sem':'g','radi':'g','duž':'g','putem':'g','pomoću':'g','usred':'g','uoči':'g','van':'g','izvan':'g','unutar':'g','nakon':'g','dok':'-','nasuprot':'d','kraj':'g','pokraj':'g','zahvaljujući':'d','mimo':'g','širom':'g','povodom':'g','sredinom':'g','početkom':'g','krajem':'g','polovinom':'g'}
out=collections.defaultdict(list)
def rep(k,V,fr,t):out[k].append(f"{V[0]}{'×'+str(len(V)) if len(V)>1 else ''}\t{fr}\t{t[:240]}")
W_=lambda q:re.match(r'[^\W\d_]',q)
ENC1='sam si je smo ste su bih bi bismo biste ću ćeš će ćemo ćete'.split();DAT='mi ti mu joj nam vam im'.split();ACC='me te ga je ju nas vas ih'.split()
if __name__=='__main__':
  for k,V,S,h,ok in M.run():
    for s in S:
        for i,w in enumerate(s):
            f,lw,x,hd,dr=w[0],w[0].lower(),w[2] or 'X',w[3],w[4]
            nx=s[i+1] if i+1<len(s) else None
            if dr in('amod','det') and hd>i+1 and all(q[2] and q[2][0] in 'APM' for q in s[i+1:hd-1]):
                n=s[hd-1]
                if n[2] and n[2][0]=='N':
                    a=F(f,'APM');b=F(n[0],'N')
                    if a and b and not meet(a,b):rep('SASKANA',V,' '.join(q[0] for q in s[i:hd]),k)
            if lw in PC and x[0]=='S' and nx and nx[2] and nx[2][0] in 'NAP' and f!='to':
                b=F(nx[0],'NAP')
                if b and not any(q[2] in PC[lw] for q in b) and nx[0]!='to':rep('PRIEVARDS',V,f+' '+nx[0],k)
                if nx[2][0]!='N':
                    hh=nx[3];n=s[hh-1] if hh else None
                    if n and n[2] and n[2][0]=='N' and hh>i+1:
                        b=F(n[0],'N')
                        if b and not any(q[2] in PC[lw] for q in b):rep('PRIEVARDS',V,' '.join(q[0] for q in s[i:hh]),k)
            if lw=='s' and x[0]=='S' and nx and W_(nx[0]) and re.match('[szšž]|mnom',nx[0].lower()):rep('S-SA',V,f+' '+nx[0],k)
            if lw=='ka' and x[0]=='S' and nx and re.match('[kgh]',nx[0].lower()):pass
            if lw in('dva','dve','oba','obe','tri','četiri') and nx and nx[2] and nx[2][0] in 'NA':
                j=i+1
                while j<len(s) and s[j][2] and s[j][2][0]=='A':j+=1
                n=s[j] if j<len(s) else nx
                if n[2] and n[2][0]=='N':
                    b=F(n[0],'N')
                    if b and not any(q[1:3]=='sg' or q[0]=='f' and q[1:3] in('pn','pa') for q in b):rep('SKAITLIS',V,' '.join(q[0] for q in s[i:j+1]),k)
                    if lw in('dva','oba') and b and all(q[0]=='f' for q in b) or lw in('dve','obe') and b and not any(q[0]=='f' for q in b):rep('SKAITLIS-DZ',V,f+' '+n[0],k)
            if re.fullmatch('pet|šest|sedam|osam|devet|deset|jedanaest|dvanaest|.*naest|.*deset|sto|mnogo|nekoliko|koliko|malo|više|manje|dovoljno|toliko|previše|premalo|puno|par|gomila',lw) and nx and nx[2] and nx[2][:2]=='Nc':
                b=F(nx[0],'N')
                if b and not any(q[2]=='g' for q in b) and not(i and s[i-1][2] and s[i-1][2][0]=='S'):rep('SKAITLIS',V,f+' '+nx[0],k)
            if dr=='obj' and hd and x[:2]=='Nc':
                b=F(f,'N')
                if b and all(q[2] in 'n' for q in b):rep('OBJEKTS',V,s[hd-1][0]+' … '+f,k)
                if b and any(q[:3]=='msa' for q in b)==False and any(q[:3]=='msn' for q in b) and not any(q[2]in'agdi' for q in b):rep('OBJEKTS',V,s[hd-1][0]+' … '+f,k)
            if dr.startswith('nsubj') and hd and x[0] in'NP' and not lw in('to','ko','što','šta','koji','koje','koja','ovo','sve','nešto','ništa','nitko','netko','tko'):
                v=s[hd-1]
                kids=[q for q in s if q[3]==i+1]
                if not any(q[4]in('conj','nummod','nummod:gov','det:numgov') or (q[2]or'X')[0]=='M' for q in kids) and not any(q[0].lower() in('mnogo','nekoliko','koliko','više','malo','par','puno','većina') for q in s[:i]):
                    b={q[:2] for q in F(f,'NP') if q[2]=='n'}
                    vm=[m for l,m,_ in an(v[0])]
                    if v[2] and v[2].startswith('Vmr'):
                        P={m[4] for m in vm if m.startswith('Vmr3')};bb={q[1] for q in b}
                        if P and bb and not P&bb:rep('PRIEKSMETS',V,f+' … '+v[0],k)
                    if v[2] and v[2].startswith('Vmp'):
                        P={m[5]+m[4] for m in vm if m.startswith('Vmp')}
                        if P and b and not P&b and not any(q[0]=='-' for q in b):rep('PRIEKSMETS',V,f+' … '+v[0],k)
                    if v[2] and v[2][0]=='A':
                        P={q[:2] for q in F(v[0],'A') if q[2]=='n'}
                        if P and b and not P&b and not any(q[0]=='-' for q in b):rep('IZTEICEJS',V,f+' … '+v[0],k)
            if nx and lw in ENC1+DAT+ACC+['se']:
                n=nx[0].lower()
                if lw=='se' and n in ENC1+DAT+ACC and n not in('je',) or lw in ACC and lw!='je' and n in ENC1+['mi','ti'] and lw not in('nas','vas') and n!='je' or lw in DAT and lw not in('mi','ti') and n in ENC1 and n!='je' or lw=='se' and n=='je':rep('ENKLITIKAS',V,f+' '+nx[0],k)
            if lw in ENC1+['se','ga','mu','me','te','ih'] and lw not in('je','bi','su','si') and (i==0 and len(s)>1 and len(s)>3 or i and s[i-1][0] in(',',';','(')) and x[0]!='X':rep('ENKLITIKA-SAKUMA',V,' '.join(q[0] for q in s[max(0,i-2):i+3]),k)
        t=' '.join(q[0] for q in s)
        for m in re.finditer(r'\b\w+ti (ću|ćeš|će|ćemo|ćete)\b|\b\w+[aeiu](ću|ćeš|ćemo|ćete)\b|\bne ću\b|\bne(znam|mogu|želim|volim|treba|zna|može|radi|ide)\b|\bni jedan\b|\bne ma\b|\bs toga\b|\bu opće\b|\bna žalost\b|\bod jednom\b|\bje li\b(?=$^)|\bda li\b|\b(želi|želim|želiš|mogu|možeš|može|moram|moraš|mora|treba|trebaš|trebam|volim|voli|pokušava|počeo je|počinje|nastoji) da\b|\b(ko|šta|neko|niko|svako|uopšte|opšti|tačno|hiljad\w+|sedmic\w+|nedelj\w+|voz\w{0,3}|hleb\w*|makaz\w+|kašik\w+|supa|supu|supe|sprat\w*|posle|pre|gde|ovde|lepo?|vreme|mesto|jednostavn\w+j|takođe|upotrebljav\w+|korist\w+ se da|obaveštenj\w+|\w+isa(ti|n|na|no)|\w+ova(ti))\b',t):rep('RAKSTIBA',V,m[0],k)
        if re.match(r'(Ako|Kad|Kada|Dok|Iako|Pošto|Čim|Mada|Premda|Budući|Zato) ',t) and ',' not in t and len(s)>5 and re.search(r'[.!?]$',t):rep('KOMATS-SAKUMA',V,s[0][0],k)
        for m in re.finditer(r'[^\W\d_]+ (ali|nego|već|mada|iako|jer)\b',t):
            if m[1] in('ali','iako','mada','jer') and not re.match('(i|čak|samo|a|ni|ne|upravo|zato|zbog) ',m[0]):rep('KOMATS',V,m[0],k)
        for m in re.finditer(r', (da|koji|koja|koje) ',t):pass
        if re.search(r'[^\W\d_] , (da) ',t) and not re.search(r',.*, da|tako da',t):rep('LIEKS-KOMATS?',V,', da',k)
  for a,b in sorted(out.items()):print(a,len(b))
  open(D+'L5-saskana.txt','w').write('\n'.join(f'{a}\t{l}' for a,b in sorted(out.items()) for l in b))
