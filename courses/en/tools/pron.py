"""Latviešu burtu izruna (KAMing, dhea) -> mērķa valodas burti pēc tools/pron/<l>.json; uzsvērtā zilbe paliek LIELA."""
import json,os,re
D=os.path.dirname(os.path.abspath(__file__))
TOK=['dž','th','dh','ng','ei','ai','oi','au','ou','ea','ia']
WEAK={'e','en','dhe','ez','te','dhen','ev','et','fe','em','es','ken'}   # neuzsvērti vienzilbes vārdi
W=re.compile(r"[A-Za-zÀ-ž]+")
def upper(s,l):
    if l=='tr':s=s.replace('i','İ')
    return s.replace('ß','SS').upper()
class Pron:
    def __init__(s,l):
        s.l=l;s.t=json.load(open(f'{D}/pron/{l}.json'))
    def word(s,w):
        w=re.sub(r'(BRA|GE)DH',r'\1dh',w)   # zilbes robeža kā MAdha
        i=0;u=[];poly=w!=w.lower()
        while i<len(w):
            n=2 if w[i:i+2].lower() in TOK else 1
            u.append((w[i:i+n].lower(),w[i].isupper()));i+=n
        o=''
        for c,up in u:
            if c=='e' and ((poly and not up) or w in WEAK):c='e0'
            if c not in s.t:raise ValueError(f'nav tabulā: {c} ({w})')
            o+=upper(s.t[c],s.l) if up else s.t[c]
        for a,b in s.t.get('rules',[]):o=re.sub(a,b,o)
        return o
    def __call__(s,t):return W.sub(lambda m:s.word(m[0]),t)
if __name__=='__main__':
    import sys
    for l in sys.argv[1].split(','):
        p=Pron(l);print(l,' '.join(p(x) for x in sys.argv[2:]))
