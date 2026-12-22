"""Izruna: latviešu burti -> nl.
u = oe, i = ie, [x] = ch (lachen), č = tsj, ņ = nj, g = gh (g als in „goal”; parastā nl g būtu berzenis).
Neuzsvērts e -> é (citādi lasa kā stomme e [ə]); ue, ua -> we, wa; ai/ei/oi/ui -> aj/éj/oj/oej; au -> auw, eu -> éw;
s + j -> s’j (sj nīderlandiski ir [ʃ]); uzsvērts i patskaņa priekšā -> ie- (DIE-a)."""
from pron_base import *
def V(u,i):
    c,up=u[i];p,n=at(u,i-1),at(u,i+1)
    sp=p and p in VOW and (u[i-1][1] or not up)      # viena zilbe ar iepriekšējo patskani (paIS — divas)
    sn=n and n in VOW and u[i+1][1]==up      # viena zilbe ar nākamo patskani
    if c=='u':
        if sp:
            r='uw' if p=='a' else 'w'
            return r.upper() if u[i-1][1] else r
        if sn and not (n=='i' and i+2==len(u)): return 'w'
        return 'oe'
    if c=='i':
        if sp and not (p=='u' and i+1<len(u)): return 'j'
        return 'ie-' if n and n in VOW else 'ie'
    if c=='e' and not up: return 'é'
    if c=='j' and p=='s': return '’j'
pron=make('nl',{'č':'tsj','ņ':'nj','h':'ch','g':'gh'},[V])
