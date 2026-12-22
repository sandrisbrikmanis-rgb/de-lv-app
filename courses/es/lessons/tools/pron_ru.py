"""Izruna: latviešu burti -> ru."""
from pron_base import *
def I(u,i):
    """i aiz patskaņa (vārda beigās / līdzskaņa priekšā) -> й; ja uzsvērts ir tikai pats i (paIS), paliek и"""
    if u[i][0]=='i' and at(u,i-1) in tuple(VOW) and at(u,i+1) not in tuple(VOW) and not (u[i][1] and not u[i-1][1]): return 'й'
pron=make('ru',{'a':'а','b':'б','d':'д','e':'е','f':'ф','g':'г','h':'х','i':'и','j':'й','k':'к','l':'л','m':'м','n':'н','o':'о','p':'п','r':'р','rr':'рр','s':'с','t':'т','th':'θ','u':'у','č':'ч','ņ':'нь'},[cyr({'a':'я','e':'е','i':'йи','o':'йо','u':'ю'},{'a':'ья','e':'ье','i':'ьи','o':'ьо','u':'ью'},'э',{'a':'ья','e':'ье','i':'ьи','o':'ьо','u':'ью'}),I])
