"""Izruna: latviešu burti -> pl. h->ch, č->cz, ņ->ni/ń; u pirms patskaņa tajā pašā zilbē -> ł (KŁAtro); i pēc patskaņa tajā pašā zilbē -> j (aj, sejs)."""
from pron_base import *
V=lambda u,i:0<=i<len(u) and u[i][0] in VOW
S=lambda u,i,k:u[i][1]==u[k][1]
def dw(u,i):
    c=u[i][0]
    if c=='u' and V(u,i+1) and S(u,i,i+1) and not (at(u,i+1)=='i' and i+2==len(u)): return 'ł'
    if c=='i' and V(u,i-1) and S(u,i,i-1) and not V(u,i+1) and not (at(u,i-1)=='u' and i+1<len(u)): return 'j'
    if c=='ņ' and not V(u,i+1): return 'ń'
    if c=='ņ' and at(u,i+1)=='i': return 'n'
pron=make('pl',{'č':'cz','ņ':'ni','h':'ch'},[dw])
