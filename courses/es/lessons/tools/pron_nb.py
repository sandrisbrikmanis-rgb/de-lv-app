"""Izruna: latviešu burti -> nb.
[u] = o (kā «bord»), [o] = å, č = tsj, ņ = nj, [x] = h.
j pēc līdzskaņa -> i (KIEro, SIEte, TIEnes), jo kj, gj, sj, tj, dj, hj, lj norvēģiski ir citas skaņas;
pēc b, p, f, v, m paliek j (BJEnes, fjel)."""
from pron_base import *
def J(u,i):
    if u[i][0]=='j':
        p=at(u,i-1)
        if p and p not in VOW and p not in('b','p','f','v','m'): return 'i'
pron=make('nb',{'u':'o','o':'å','č':'tsj','ņ':'nj'},[J])
