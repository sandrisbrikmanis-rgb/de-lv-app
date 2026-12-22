"""Izruna: latviešu burti -> bg. Bulgāru ь lieto tikai pirms o, tāpēc līdzskanis + je -> ие (сиЕте/БИЕнес), ņe -> нье (kā Нуньес)."""
from pron_base import *
def I(u,i):
    """i aiz patskaņa (vārda beigās / līdzskaņa priekšā) -> й; ja uzsvērts ir tikai pats i (paIS), paliek и; ui vārda vidū -> уи (pingüino)"""
    if u[i][0]=='i' and at(u,i-1)=='u' and at(u,i+1): return None
    if u[i][0]=='i' and at(u,i-1) in tuple(VOW) and at(u,i+1) not in tuple(VOW) and not (u[i][1] and not u[i-1][1]): return 'й'
pron=make('bg',{'a':'а','b':'б','d':'д','e':'е','f':'ф','g':'г','h':'х','i':'и','j':'й','k':'к','l':'л','m':'м','n':'н','o':'о','p':'п','r':'р','rr':'рр','s':'с','t':'т','th':'θ','u':'у','č':'ч','ņ':'нь'},[cyr({'a':'я','e':'йе','i':'йи','o':'йо','u':'ю'},{'a':'я','e':'ие','i':'и','o':'ьо','u':'ю'},None,{'a':'я','e':'ье','i':'ьи','o':'ьо','u':'ю'}),I])
