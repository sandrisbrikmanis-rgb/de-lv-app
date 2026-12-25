"""BÍN bez tīkla: formas -> (pamatforma, vārdšķira, bin_id, tagi). ord ar '-' = tikai salikteņa minējums."""
from islenska import Bin
B=Bin()
def look(w):
    o=[]
    for c in dict.fromkeys([w,w.lower(),w[:1].upper()+w[1:].lower()]):
        try:_,r=B.lookup(c)
        except Exception:r=[]
        for m in r:
            if m.bmynd.replace('-','').lower()==w.replace('-','').lower():o.append(m)
    ist=[m for m in o if '-' not in m.ord or '-' in w]
    return ist,[m for m in o if m not in ist]
