"""Kopīgais izrunas pārrakstītājs: latviešu burtu izruna (kuČIjo) -> citas valodas burti; uzsvērtā zilbe paliek LIELA.
pron_<l>.py: from pron_base import make; pron=make(...)."""
import re
def upper(s,l):
    if l=='tr': s=s.replace('i','İ')
    return s.replace('ß','SS').upper()
def tokens(tok):
    s=tok;u=[];i=0
    while i<len(s):
        two=s[i:i+2].lower()
        if two in('th','rr'): u.append([two,s[i].isupper()]);i+=2
        else: u.append([s[i].lower(),s[i].isupper()]);i+=1
    return u
def make(l,m,rules=(),post=()):
    """m: skaņa->burti; rules: funkcijas (tokens, i)->burti vai None (pirms m); post: (regex, aizstājējs) gatavam vārdam"""
    def conv(tok):
        u=tokens(tok);o=''
        for i,(c,up) in enumerate(u):
            r=None
            for f in rules:
                r=f(u,i)
                if r is not None: break
            if r is None: r=m.get(c,c)
            o+=upper(r,l) if up else r
        for a,b in post: o=re.sub(a,b,o)
        return o
    return lambda t:re.sub(r'[A-Za-zČčŅņ]+(?:-[A-Za-zČčŅņ]+)*',lambda x:'-'.join(conv(p) for p in x.group().split('-')),t)
def at(u,i): return u[i][0] if 0<=i<len(u) else ''
VOW='aeiou'
def cyr(joined,soft,e0=None,nj=None):
    """Kirilica: j+patskanis -> joined (vārda sākumā / pēc patskaņa) vai soft (pēc līdzskaņa); nj: ņ+patskanis; e0: e vārda sākumā / pēc patskaņa"""
    def f(u,i):
        c=u[i][0];p=at(u,i-1);n=at(u,i+1)
        if c in VOW and p=='j':
            return '' if False else (soft if at(u,i-2) and at(u,i-2) not in VOW else joined)[c]
        if c=='j' and n in VOW and n: return ''
        if nj and c in VOW and p=='ņ': return nj[c]
        if nj and c=='ņ': return 'н'
        if e0 and c=='e' and (not p or p in VOW): return e0
    return f
