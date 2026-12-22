"""Izruna: latviešu burti -> gr. b/d/g: vārda sākumā un aiz m/n (d arī aiz l) μπ/ντ/γκ, citur β/δ/γ; g pirms e, i vienmēr γκ (γε/γι grieķiski skan [j]);
ai/ei/oi -> αϊ/εϊ/οϊ; n-t, n-k, n-č, m-p ar defisi (ντ, γκ, μπ grieķis lasītu d, g, b); ks -> ξ."""
from pron_base import *
def _bdg(u,i):
    c=u[i][0];p=at(u,i-1);n=at(u,i+1)
    if c=='b': return 'μπ' if p in('','m','n') else 'β'
    if c=='d': return 'ντ' if p in('','m','n','l') else 'δ'
    if c=='g': return 'γκ' if p in('','m','n') or n in('e','i','j') else 'γ'
    if c in('t','k','č') and p=='n': return {'t':'-τ','k':'-κ','č':'-τσ'}[c]
    if c=='p' and p=='m': return '-π'
def _j(u,i):
    c=u[i][0];p=at(u,i-1);n=at(u,i+1)
    if c=='j':
        if p and p not in VOW: return 'ι'
        return 'γ' if n=='i' else 'γι'
    if c=='ņ': return 'ν' if n=='i' else 'νι'
    if c=='i' and p and p in 'aeo': return 'ϊ'
pron=make('gr',{'a':'α','b':'β','d':'δ','e':'ε','f':'φ','g':'γ','h':'χ','i':'ι','j':'γι','k':'κ','l':'λ','m':'μ','n':'ν','o':'ο','p':'π','r':'ρ','rr':'ρρ','s':'σ','t':'τ','th':'θ','u':'ου','č':'τσ','ņ':'νι'},
 [_bdg,_j],[(r'σ$','ς'),(r'[κΚ]σ','ξ'),(r'[κΚ]Σ','Ξ')])
