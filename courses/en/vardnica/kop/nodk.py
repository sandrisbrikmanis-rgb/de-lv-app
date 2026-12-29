"""nodk.py [nr…]: nodarbības atslēgas VISAS angļu vietas (viena LV atslēga var būt vairākiem angļu vārdiem)"""
import sys;from pamats import *
M=LSN();C=collections.defaultdict(list)
for p,_ in M.files():
    n=('USA ' if 'variants' in p else '')+os.path.basename(p)[:-5]
    def f(t,ipa,en):
        if not ipa and en not in C[t]:C[t].append(en)
        return t
    M.walk(json.load(open(p)),f)
O={i:t for i,t,_ in M.order()}
def ctx(n):return [e for e in C[O[int(n)]] if e]
if __name__=='__main__':
    for n in sys.argv[1:]:print(n,O[int(n)],'|',ctx(n))
