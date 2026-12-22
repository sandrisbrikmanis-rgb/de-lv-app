"""Izruna: latviešu burti -> uk. j+patskanis: я/є/ї/йо/ю; pēc d t z s l n — ь (сє→сьє), pēc b p v m f g k h r θ — apostrofs (б’є), jo → йо; ņ = м’яке н (ня, ньо)."""
from pron_base import *
J={'a':'я','e':'є','i':'ї','o':'йо','u':'ю'}
SOFT={'a':'ья','e':'ьє','i':'ьї','o':'ьо','u':'ью'}
APO={'a':'’я','e':'’є','i':'’ї','o':'йо','u':'’ю'}
NJ={'a':'я','e':'є','i':'і','o':'ьо','u':'ю'}
def jot(u,i):
    c=u[i][0];p=at(u,i-1);n=at(u,i+1);pp=at(u,i-2)
    if c in VOW and p=='j':
        if not pp or pp in VOW: return J[c]
        return (SOFT if pp in('d','t','z','s','l','n') else APO)[c]
    if c=='j' and n and n in VOW: return ''
    if c in VOW and p=='ņ': return NJ[c]
    if c=='ņ': return 'н' if n and n in VOW else 'нь'
def I(u,i):
    # ai, ei, oi, ui vienā zilbē -> й; uzsvērts i pēc neuzsvērta patskaņa (paIS) paliek і
    p=at(u,i-1)
    if u[i][0]=='i' and p and p in VOW and at(u,i+1) not in tuple(VOW) and not (u[i][1] and not u[i-1][1]) and not (p=='u' and at(u,i+1)): return 'й'
pron=make('uk',{'a':'а','b':'б','d':'д','e':'е','f':'ф','g':'ґ','h':'х','i':'і','j':'й','k':'к','l':'л','m':'м','n':'н','o':'о','p':'п','r':'р','rr':'рр','s':'с','t':'т','th':'θ','u':'у','v':'в','z':'з','č':'ч','ņ':'нь'},[jot,I])
