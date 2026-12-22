"""Izruna: latviešu burti -> pt (Eiropas portugāļu)."""
from pron_base import *
V=VOW+'j'
nx=lambda u,i,s:bool(at(u,i)) and at(u,i) in s
G=lambda u,i:'gu' if u[i][0]=='g' and nx(u,i+1,'eij') else None
U=lambda u,i:'ü' if u[i][0]=='u' and at(u,i-1)=='g' and nx(u,i+1,'eij') else None  # pingüino
S=lambda u,i:'ss' if u[i][0]=='s' and nx(u,i-1,V) and nx(u,i+1,V) else None  # s starp patskaņiem = z
H=lambda u,i:'-h' if u[i][0]=='h' and nx(u,i-1,'nl') else None  # citādi nh/lh lasītu kā ñ/ļ
J=lambda u,i:'y' if u[i][0]=='j' and nx(u,i+1,VOW) and (i==0 or nx(u,i-1,VOW)) else None  # yo, Eya; pēc līdzskaņa paliek i (BIEnes)
pron=make('pt',{'j':'i','ņ':'nh','č':'tch'},[G,U,S,H,J])
