"""Izruna: latviešu burti -> da."""
from pron_base import *
# kj/hj/sj/tj/thj/nj/rj/lj -> ki/hi/si/…: dāņu hj = j, sj = š, tj = č, kj = k, nj = ñ; bj, fj, pj, dj, mj paliek
J=lambda u,i:'i' if u[i][0]=='j' and at(u,i-1) in('k','g','h','s','t','th','n','r','rr','l','č') else None
# dāņu ei, ej skan kā „aj” -> æi, æj; eu -> æu
E=lambda u,i:'æ' if u[i][0]=='e' and at(u,i+1) in('i','j','u') and not(at(u,i+1)!='j' and u[i+1][1] and not u[i][1]) else None
# g pēc uzsvērta patskaņa dāņiem kļūst mēms („sige”) -> gg
G=lambda u,i:'gg' if u[i][0]=='g' and i and u[i-1][1] and at(u,i-1) in tuple(VOW) and at(u,i+1) in tuple(VOW) and not u[i+1][1] else None
pron=make('da',{'č':'tj','ņ':'nj'},[J,E,G])
