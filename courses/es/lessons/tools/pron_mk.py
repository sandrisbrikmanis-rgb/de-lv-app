"""Izruna: latviešu burti -> mk. ai/ei/oi/mui -> ај/еј/ој/муј; j -> ј, ņ -> њ, th -> θ, h -> х."""
from pron_base import *
def _j(u,i):
    # i aiz patskaņa tajā pašā zilbē (vienāds burtu lielums) -> ј; paIS (hiāts) paliek и
    if u[i][0]!='i' or i==0 or u[i-1][1]!=u[i][1]: return None
    p=at(u,i-1)
    if p in ('a','e','o') and at(u,i+1) not in tuple(VOW): return 'ј'
    if p=='u' and i==len(u)-1: return 'ј'
pron=make('mk',{'a':'а','b':'б','d':'д','e':'е','f':'ф','g':'г','h':'х','i':'и','j':'ј','k':'к','l':'л','m':'м','n':'н','o':'о','p':'п','r':'р','rr':'рр','s':'с','t':'т','th':'θ','u':'у','č':'ч','ņ':'њ'},[_j])
