"""Saskaņa, prievārdi, skaitļi, noliegums, s/z, k/h, komati, „pomeni” (classla atkarības + Sloleks visas analīzes)"""
import re,json,collections,sltok,lemmas_sl as M
A=json.load(open('sl/A.json'))
def an(w):return A.get(w.lower(),[])
def feat(w,P='SPZK',proper=True):
    r=set()
    for l,k,g,m,s in an(w):
        if m[0] not in P:continue
        if m.startswith('Sl') and not proper:continue
        t=m[2:5] if m[0]=='S' else m[3:6]
        if len(t)==3:r.add(t)
    return r
def meet(a,b):
    return {x for x in a for y in b if all(p==q or p=='-' or q=='-' for p,q in zip(x,y))}
PC={'v':'tm','na':'tm','po':'mt','o':'m','pri':'m','ob':'mt','s':'or','z':'or','k':'d','h':'d','iz':'r','od':'r','do':'r','za':'tor','pred':'to','pod':'to','nad':'to','med':'to','čez':'t','skozi':'t','brez':'r','zaradi':'r','poleg':'r','okoli':'r','okrog':'r','sredi':'r','razen':'r','namesto':'r','znotraj':'r','zunaj':'r','izven':'r','vzdolž':'r','mimo':'r','izmed':'r','izpod':'r','iznad':'r','izza':'r','zraven':'r','prek':'r','preko':'r','proti':'d','kljub':'d','nasproti':'d','blizu':'r','glede':'r','zoper':'t','skoz':'t','onkraj':'r'}
out=collections.defaultdict(list)
def rep(k,V,fr,t):out[k].append(f"{V[0]}{'×'+str(len(V)) if len(V)>1 else ''}\t{fr}\t{t[:230]}")
for k,V,S,h,ok in M.run():
    for s in S:
        for i,w in enumerate(s):
            f,lw,x,hd,dr=w[0],w[0].lower(),w[2] or 'X',w[3],w[4]
            nx=s[i+1] if i+1<len(s) else None
            if dr in('amod','det') and hd>i+1 and all(q[2] and q[2][0] in 'APM' for q in s[i+1:hd-1]):
                n=s[hd-1]
                if n[2] and n[2][0]=='N':
                    a=feat(f,'PZK');b=feat(n[0],'S')
                    if a and b and not meet(a,b):rep('SASKANA',V,f+' … '+n[0],k)
            if lw in PC and x[0]=='S' and nx and nx[2] and nx[2][0] in 'NAP':
                b=feat(nx[0],'SPZ')
                if b and not any(q[2] in PC[lw] or q[2]=='-' for q in b):rep('PRIEVARDS',V,f+' '+nx[0],k)
                if nx[2][0]!='N':
                    # visa frāze
                    hh=nx[3];n=s[hh-1] if hh else None
                    if n and n[2] and n[2][0]=='N' and hh>i+1:
                        b=feat(n[0],'S')
                        if b and not any(q[2] in PC[lw] for q in b):rep('PRIEVARDS',V,f+' … '+n[0],k)
            if x[0]=='S' and lw in('s','z') and nx and re.match(r'[^\W\d_]',nx[0]):
                g='s' if nx[0][0].lower() in 'cčfhkpsšt' else 'z'
                if g!=lw:rep('S/Z',V,f+' '+nx[0],k)
            if x[0]=='S' and lw in('k','h') and nx and re.match(r'[^\W\d_]',nx[0]):
                g='h' if nx[0][0].lower() in 'kg' else 'k'
                if g!=lw:rep('K/H',V,f+' '+nx[0],k)
            if lw in('dva','dve','oba','obe','dveh','dvema') and nx and nx[2] and nx[2][0]=='N':
                b=feat(nx[0],'S')
                if b and not any(q[1]=='d' or (lw=='dveh' and q[1:]in('mr','mm')) for q in b):rep('SKAITLIS',V,f+' '+nx[0],k)
            if lw in('tri','trije','štiri','štirje') and nx and nx[2] and nx[2][0]=='N':
                b=feat(nx[0],'S')
                if b and not any(q[1]=='m' and q[2] in 'it' for q in b):rep('SKAITLIS',V,f+' '+nx[0],k)
            if re.fullmatch('pet|šest|sedem|osem|devet|deset|enajst|dvanajst|.*najst|.*deset|sto|tisoč|veliko|nekaj|koliko|malo|več|dovolj|toliko|manj|preveč|premalo|par|kup|mnogo|največ',lw) and nx and nx[2] and nx[2][0]=='N' and nx[2][1]=='c':
                b=feat(nx[0],'S')
                if b and not any(q[2]=='r' for q in b) and not (i and s[i-1][2] and s[i-1][2][0]=='S'):rep('SKAITLIS',V,f+' '+nx[0],k)
            if dr=='obj' and hd and x[0]in 'N':
                v=s[hd-1]
                neg=any(q[3]==hd and q[0].lower() in('ne','ni','nisem','nisi','nismo','niste','niso','nista','nisva','naj ne') for q in s) or re.match('nima|noče|nočem|ne$',v[0].lower())
                if neg:
                    b=feat(f,'S')
                    if b and not any(q[2]in'rdo' for q in b):rep('NOLIEGUMS',V,v[0]+' … '+f,k)
            if dr.startswith('nsubj') and hd and x[0]=='N':
                v=s[hd-1]
                if not any(q[3]==i+1 and q[4]=='conj' for q in s) and not any(q[3]==i+1 and q[4]in('nummod','det:numgov','nummod:gov','det') for q in s):
                    c=[m for l,kk,g,m,_ in an(v[0]) if m.startswith('G') and len(m)>=7 and m[3]=='d']
                    P={m[6]+m[5] for m in c}
                    b={q[:2] for q in feat(f,'S') if q[2]=='i'}
                    if v[2] and v[2].startswith('Vm') and v[2][3:4]=='p' and P and b and not P&b:rep('TEIKUMA PRIEKŠMETS',V,f+' … '+v[0],k)
                    if v[2] and v[2][0]=='A' :
                        a={q[:2] for q in feat(v[0],'P') if q[2]=='i'}
                        if a and b and not a&b:rep('IZTEICĒJS',V,f+' … '+v[0],k)
            if lw in('da','ki','ker','če','ko','kadar','čeprav','kjer','kdor','dokler','medtem') and i:
                p=s[i-1][0]
                if not (re.match(r'[,;:.!?()»«„“—–"-]',p) or p.lower() in('in','ali','pa','a','toda','ampak','šele','samo','tudi','kot','le','prav','zlasti','posebno','posebej','ne','razen','namesto','tako','zato','še','vendar','kakor','ter','oziroma','medtem','to','celo','predvsem','običajno','pogosto','niti','takrat','potem','kljub','natanko','točno','ravno','kaj')):rep('KOMATS',V,p+' '+f,k)
if __name__=='__main__':
    for a,b in out.items():print(a,len(b))
    open('sl/L5-saskana.txt','w').write('\n'.join(f'{a}\t{l}' for a,b in sorted(out.items()) for l in b))
