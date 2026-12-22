"""Izruna: latviešu burti -> nn.
u = o (som i «bok»), o = å, č = tsj, ņ = nj. j aiz līdzskaņa -> i (citādi norvēģu kj/gj/tj/sj/dj lasa kā ķ, j, š, j):
KJEro -> KIErå, TJEnes -> TIEnes, himNAsja -> himNAsia. k un g vienmēr cieti (paskaidrots 41. rindā)."""
from pron_base import *
def J(u,i):
    p=at(u,i-1)
    if u[i][0]=='j' and p and p not in VOW: return 'i'
pron=make('nn',{'u':'o','o':'å','č':'tsj','ņ':'nj'},[J])
