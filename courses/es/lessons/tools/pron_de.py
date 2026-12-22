"""Izruna: latviešu burti -> de.
[x] = ch (wie in „Bach“), č = tsch, ņ = nj, [s] pirms patskaņa = ss (vācu s tur būtu balsīgs),
ue -> ué (citādi lasa kā ü), ei -> ej un eu -> éu (citādi lasa kā vācu ei/eu), ee -> e-e (citādi garš e)."""
from pron_base import *
def S(u,i):
    if u[i][0]=='s' and at(u,i+1) and at(u,i+1) in 'aeiouj' and not (at(u,i-1)=='k' and not u[i][1]): return 'ss'
def EI(u,i):
    c,p,n=u[i][0],at(u,i-1),at(u,i+1)
    if c=='i' and p=='e': return 'j'
    if c=='e':
        if p=='u' or n=='u': return 'é'
        if p=='e': return '-e'
pron=make('de',{'č':'tsch','ņ':'nj','h':'ch'},[S,EI])
