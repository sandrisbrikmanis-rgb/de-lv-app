"""Izruna: latviešu burti -> lb.
[x] = ch (wéi a „Buch“), č = tsch, ņ = nj, [s] pirms patskaņa = ss (s tur būtu balsīgs),
e -> é (īss, skaidrs e: neuzsvērtu e lb lasītu kā ë; ue/ie citādi lasa kā divskani [uə]/[iə]; éi = [ei])."""
from pron_base import *
def S(u,i):
    if u[i][0]=='s' and at(u,i+1) and at(u,i+1) in 'aeiouj' and not (at(u,i-1)=='k' and not u[i][1]): return 'ss'
def E(u,i):
    if u[i][0]=='e': return '-é' if at(u,i-1)=='e' else 'é'
pron=make('lb',{'č':'tsch','ņ':'nj','h':'ch'},[S,E])
