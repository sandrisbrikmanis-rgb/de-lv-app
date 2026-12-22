"""Izruna: latviešu burti -> sv.
o -> å, u -> o (zviedru o kā vārdā „bo”), č -> tch (kā „match”; tj zviedriski ir [ɕ]), ņ -> nj,
g pirms e, i -> gh (citādi lasa kā j), j pēc līdzskaņa -> i (kj, tj, sj, dj, hj zviedriski lasa citādi),
i pēc a, e, o -> j (aj, ej, åj kā „maj”, „nej”, „oj”)."""
from pron_base import *
def G(u,i):
    if u[i][0]=='g' and at(u,i+1) and at(u,i+1) in 'eij': return 'gh'
def J(u,i):
    p=at(u,i-1)
    if u[i][0]=='j' and p and p not in VOW: return 'i'
    if u[i][0]=='i' and p and p in 'aeo' and not (u[i][1] and not u[i-1][1]) and not (at(u,i+1) and at(u,i+1) in VOW): return 'j'
pron=make('sv',{'u':'o','o':'å','č':'tch','ņ':'nj'},[G,J])
