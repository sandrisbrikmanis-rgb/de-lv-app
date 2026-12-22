"""Izruna: latviešu burti -> sk."""
from pron_base import *
# i pēc d,t,n -> y (lai slovāks nemīkstina)
Y=lambda u,i:'y' if u[i][0]=='i' and at(u,i-1) in('d','t','n') and at(u,i-1) else None
# divskaņa beigu i -> j (ai, ei, oi, ui -> aj, ej, oj, uj); uzsvērts atsevišķs i (paIS, oIDO) paliek i
J=lambda u,i:'j' if u[i][0]=='i' and at(u,i-1) in tuple('aeou') and at(u,i+1) not in tuple(VOW) and not(at(u,i-1)=='u' and at(u,i+1)) and not(u[i][1] and not u[i-1][1]) else None
pron=make('sk',{'ņ':'ň','h':'ch'},[Y,J])
