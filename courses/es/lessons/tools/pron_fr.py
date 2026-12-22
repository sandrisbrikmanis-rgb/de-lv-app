"""Izruna: latviešu burti -> fr. Zilbes ar defisi (kou-TCHI-yo); n, m zilbes beigās dubulto (KANN-ta), lai nebūtu nazāls patskanis; s zilbes beigās = ss."""
import re
from pron_base import tokens,upper
V='aeiou';STOP=('b','p','d','t','g','k','f')
def syl(u):
    vi=[i for i,x in enumerate(u) if x[0] in V];cuts=[0]
    for a,b in zip(vi,vi[1:]):
        c=[x[0] for x in u[a+1:b]];n=len(c)
        if n==0:
            if u[a][1]==u[b][1] and (u[a][0] in 'iu' or u[b][0] in 'iu') or (u[a][1] and u[b][0] in 'iu' and u[a][0] not in 'iu'): continue
            k=0
        elif n==1: k=1
        else:
            k=2 if c[-1]=='j' else 1
            if n>k and c[-k] in('r','l') and c[-k-1] in STOP and not(c[-k]=='l' and c[-k-1] in('d','t')): k+=1
        cuts.append(b-k)
    return [u[a:b] for a,b in zip(cuts,cuts[1:]+[len(u)])]
M={'u':'ou','j':'y','ņ':'gn','č':'tch','h':'kh'}
def conv(tok):
    r=[]
    for s in syl(tokens(tok)):
        up=any(x[1] for x in s if x[0] in V or x[0]=='rr');last=max([i for i,x in enumerate(s) if x[0] in V],default=99);o=''
        for i,(c,_) in enumerate(s):
            p=s[i-1][0] if i else '';n=s[i+1][0] if i+1<len(s) else ''
            if c=='e': x='è' if i==last and n else 'é'
            elif c=='i' and p and p in 'aeo': x='ï'
            elif c=='g' and n and n in 'ei': x='gu'
            elif c in('n','m','s') and i>last: x=c*2
            else: x=M.get(c,c)
            o+=x
        r.append(upper(o,'fr') if up else o)
    return '-'.join(r)
def pron(t): return re.sub(r'[A-Za-zČčŅņ]+(?:-[A-Za-zČčŅņ]+)*',lambda x:'-'.join(conv(p) for p in x.group().split('-')),t)
