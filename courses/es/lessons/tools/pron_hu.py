"""Izruna: latviešu burti -> hu. a->á, s->sz, č->cs, ņ->ny; diftonga beigu i -> j (áj, szejsz, oj, muj); j pēc t, d -> i (ungāri tj, dj lasa kā ty, gy)."""
from pron_base import *
# uzsvērts atsevišķs i (paIS) paliek i
J=lambda u,i:'j' if u[i][0]=='i' and at(u,i-1) in tuple('aeou') and at(u,i+1) not in tuple(VOW) and not(at(u,i-1)=='u' and at(u,i+1)) and not(u[i][1] and not u[i-1][1]) else None
T=lambda u,i:'i' if u[i][0]=='j' and at(u,i-1) in('t','d') else None
pron=make('hu',{'a':'á','s':'sz','č':'cs','ņ':'ny'},[J,T])
