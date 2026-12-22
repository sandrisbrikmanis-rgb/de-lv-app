import re
V='aeiouAEIOU'
def conv(tok):
    """latviešu burtu izruna -> angļu; uzsvērtā zilbe lieliem burtiem"""
    if '-' in tok: return '-'.join(conv(p) for p in tok.split('-'))
    s=tok.replace('Č','C').replace('č','c').replace('Ņ','N~').replace('ņ','n~')
    # skaņas: (tips, simbols, uzsvērts)
    u=[];i=0
    while i<len(s):
        c=s[i];l=c.lower();n=s[i+1].lower() if i+1<len(s) else ''
        two=l+n
        if two in('th','rr','n~') : u.append(['C',{'th':'th','rr':'rr','n~':'ny'}[two],c.isupper()]);i+=2;continue
        if l in 'aeiou': u.append(['V',l,c.isupper()])
        else: u.append(['C',{'c':'ch','j':'y'}.get(l,l),c.isupper()])
        i+=1
    # u pirms patskaņa = w; i/u pēc patskaņa = divskanis
    k=0;out=[]
    while k<len(u):
        t,x,st=u[k];nx=u[k+1] if k+1<len(u) else None
        if t=='V' and x=='u' and nx and nx[0]=='V' and not(st and not nx[2]): out.append(['C','w',st]);k+=1;continue
        if t=='V' and x in 'aeo' and nx and nx[0]=='V' and nx[1] in 'iu' and not(nx[2] and not st):
            if x+nx[1]!='eu' : out.append(['V',{'ai':'eye','ei':'ay','oi':'oy','au':'ow'}.get(x+nx[1],x+nx[1]),st]);k+=2;continue
        if t=='V' and x+(nx[1] if nx else '')=='ui' and nx[0]=='V' and not nx[2]: out+= [['C','w',st],['V','i',st]];k+=2;continue
        out.append([t,x,st]);k+=1
    vi=[i for i,o in enumerate(out) if o[0]=='V']
    if not vi: return tok
    # zilbes
    cuts=[0]
    for a,b in zip(vi,vi[1:]):
        cons=out[a+1:b];n=len(cons);sy=[c[1] for c in cons]
        if n==0:c=b
        elif n==1:c=a+1
        else:
            on=1
            if sy[-1] in('w','y'):on=2
            if n>=on and on==2 and n>=3 and sy[-2] in 'rl' and sy[-3] in('b','p','d','t','g','k','f'):on=3
            if on==1 and sy[-1] in('r','l') and sy[-2] in('b','p','d','t','g','k','f') and not(sy[-1]=='l' and sy[-2] in 'dt'):on=2
            c=b-on
        cuts.append(max(c,a+1))
    cuts.append(len(out));r=[]
    for a,b in zip(cuts,cuts[1:]):
        syl=out[a:b];w='';stressed=any(o[2] for o in syl if o[0]=='V')
        vpos=[i for i,o in enumerate(syl) if o[0]=='V'][0]
        for i,o in enumerate(syl):
            x=o[1]
            if o[0]=='V':
                closed=i<len(syl)-1;nxt=syl[i+1][1] if closed else ''
                m={'a':'ah','e':'e' if closed and nxt not in('r','rr') else 'eh','i':'ee','o':'oh' if not closed or nxt in('r','rr','s') else 'o','u':'oo'}
                x=m.get(x,x)
                if o[1]=='o' and closed and nxt not in('r','rr'): x='oh' if nxt in('s',) else 'on'[:1]
            elif x=='s' and i>vpos: x='ss' if (i==len(syl)-1) else 's'
            w+=x
        r.append(w.upper() if stressed else w)
    return '-'.join(r)
def pron(t): return re.sub(r'[A-Za-zČčŅņ]+(?:-[A-Za-z]+)*',lambda m:conv(m.group()),t)
